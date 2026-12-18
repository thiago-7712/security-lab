# Hardening do repositório GitHub

> Estado verificado em 18/12/2026. Este documento separa configuração observada, falhas de integração e passos administrativos ainda necessários.

## Proteção da branch principal

Foi encontrado um ruleset chamado `protect-main` com enforcement `active`. Porém, a leitura da configuração retornou:
- `conditions.ref_name.include` e `exclude` vazios;
- `required_status_checks.required_status_checks` vazio;
- o endpoint de branch informou `protected: false` para `main`;
- o endpoint de proteção clássica retornou 403 para a integração.

Conclusão: existe um ruleset ativo, mas **não há evidência suficiente de que ele esteja efetivamente protegendo a branch `main`**. Não declarar a branch protegida até a validação.

Na interface GitHub, editar `protect-main` e confirmar:
1. Target específico: branch `main` (ou `refs/heads/main`).
2. Require a pull request before merging.
3. Require conversation resolution.
4. Require linear history.
5. Block force pushes e deletions.
6. Require status checks to pass e selecionar checks reais após a execução.

Para um mantenedor individual, manter zero aprovações obrigatórias enquanto não houver outro revisor disponível. Não habilitar bypass amplo.

## Checks recomendados para a regra

Selecionar os nomes que aparecem no GitHub Actions para a branch protegida:
- `pytest (3.12)`
- `pytest (3.13)`
- `pytest (3.14)`
- `pip-audit`
- `Analyze Python`
- `Ruff lint`
- `Review dependency changes` somente depois de corrigido o erro 403 descrito abaixo.

O relatório `Baseline test coverage` é informativo neste estágio e não precisa bloquear merge. O check `CodeQL` também apareceu como resultado de segurança sem novos alertas na revisão do PR.

## Estado dos workflows

O PR #3 (`chore/security-workflows-2026-12`) adiciona:
- **Dependency Review**: compara dependências em pull requests e falha a partir de severidade moderada.
- **Code Quality**: Ruff com regras essenciais e cobertura informativa da baseline.
- **Gitleaks History Audit**: análise manual do histórico completo, acionada por `workflow_dispatch`.

Na última verificação do PR #3:
- CI: `pytest (3.12)`, `pytest (3.13)`, `pytest (3.14)` — sucesso.
- Dependency Audit / `pip-audit` — sucesso.
- CodeQL / `Analyze Python` — sucesso.
- Ruff lint — sucesso.
- Baseline test coverage — sucesso.
- CodeQL (resultado de segurança do PR) — sucesso, sem novos alertas no diff.
- Dependency Review — falhou com HTTP 403 ao consultar a API de comparação do Dependency Graph.

A falha de Dependency Review **não comprova uma vulnerabilidade em dependência**. O job não conseguiu consultar a API. A causa pode ser Dependency Graph desativado ou permissão insuficiente para a integração. Habilitar Dependency Graph em **Settings → Code security and analysis** e executar novamente; se persistir, revisar as permissões da integração/token.

## Configurações nativas de segurança

Em **Settings → Code security and analysis**, habilitar e verificar, quando disponíveis:
- Dependency graph.
- Dependabot alerts e Dependabot security updates.
- Secret scanning.
- Push protection.

Essas funções são configurações do GitHub, não arquivos YAML de Actions. A integração usada nesta revisão não oferece uma operação para ativá-las nem ler com segurança todos os detalhes administrativos. O estado de Secret Scanning e Push Protection permanece **não verificado**; não declarar que estão ativos sem confirmação na interface.

## Gitleaks e histórico Git

O workflow Gitleaks foi incluído como execução manual, mas **não foi executado**. O histórico público ainda contém versões antigas de documentos anteriores à sanitização. Executar um scan integral antes de resolver esse histórico pode produzir logs públicos com material que se deseja retirar.

A sanitização da branch atual não remove os blobs dos commits antigos. A reescrita completa exige criar uma nova raiz de histórico com o conteúdo sanitizado, atualizar a branch com force-with-lease e orientar clones existentes a sincronizar novamente. A integração disponível permite atualizar referências existentes, mas não expõe a criação de um commit raiz sem pai; portanto, não é possível concluir essa reescrita por esta integração. Não force-push um commit descendente do histórico antigo esperando remover os blobs.

## Boas práticas de Actions

- Usar `GITHUB_TOKEN` com permissões mínimas.
- Fixar Actions por SHA completo.
- Usar `persist-credentials: false` quando não houver push.
- Não usar `pull_request_target` para executar código não confiável.
- Não commitar tokens, chaves privadas, credenciais cloud ou dados reais.
- Manter scanners de conteúdo e de histórico separados; CodeQL não substitui Gitleaks.

## Limites administrativos

A integração pode ler arquivos, PRs, commits, checks e rulesets, mas não expõe operações para editar regrasets nem para ativar os controles nativos de segurança do repositório. A ausência dessa função não significa que a configuração esteja desabilitada; significa que precisa ser verificada ou alterada na interface do GitHub.
