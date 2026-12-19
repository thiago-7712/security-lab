# Hardening do repositório GitHub

> Estado verificado em 18/12/2026. Este documento separa configuração observada, falhas de integração e passos administrativos ainda necessários.

## Proteção da branch principal

Foi encontrado um ruleset chamado `protect-main` com enforcement `active`. A leitura da regra retornou:
- `conditions.ref_name.include` vazio;
- `conditions.ref_name.exclude` vazio;
- `required_status_checks.required_status_checks` vazio.

Além disso, a consulta `GET /branches?protected=true` não retornou a branch `main`. O endpoint clássico de proteção retornou 403 para a integração.

Conclusão: **o ruleset foi criado, mas não está configurado para incluir explicitamente a branch principal**; não há checks obrigatórios definidos. A documentação do GitHub especifica que pelo menos um padrão em `ref_name.include` deve corresponder para a condição passar, e aceita `~DEFAULT_BRANCH` para a branch padrão. Consulte [REST API — rulesets](https://docs.github.com/en/rest/repos/rules).

Na interface GitHub, editar `protect-main`:
1. Em target branches, incluir `~DEFAULT_BRANCH` ou o padrão exato `refs/heads/main`.
2. Manter enforcement `Active`.
3. Require a pull request before merging.
4. Require conversation resolution.
5. Require linear history.
6. Block force pushes e deletions.
7. Require status checks to pass e selecionar checks reais abaixo.

Para um mantenedor individual, manter zero aprovações obrigatórias enquanto não houver outro revisor disponível. Não habilitar bypass amplo.

## Checks recomendados para a regra

Selecionar os nomes que aparecem no GitHub Actions:
- `pytest (3.12)`
- `pytest (3.13)`
- `pytest (3.14)`
- `pip-audit`
- `Analyze Python`
- `Ruff lint`

O relatório `Baseline test coverage` é informativo neste estágio e não precisa bloquear merge.

## Workflows integrados à main

A branch principal contém:
- **CI**: executa os sete testes originais na matriz Python 3.12, 3.13 e 3.14 durante a Fase 1.
- **Dependency Audit**: executa `pip-audit` em pull requests, pushes para `main`, agenda semanal e execução manual.
- **CodeQL**: análise estática de segurança para Python.
- **Code Quality**: Ruff com regras essenciais e cobertura informativa da baseline.
- **Gitleaks History Audit**: análise manual do histórico completo, acionada por `workflow_dispatch`.

A GitHub Dependency Review Action foi testada, mas retornou HTTP 403 ao consultar a API de comparação do Dependency Graph. Foi removida do PR #3 para não deixar um check permanentemente vermelho enquanto a API não está acessível. Isso não é evidência de uma dependência vulnerável. A auditoria `pip-audit` permanece como verificação automatizada de dependências.

No PR #3, CI nos três runtimes, `pip-audit`, CodeQL, Ruff e cobertura baseline passaram. Nos PRs Dependabot #1 e #2, CI nos três runtimes e `pip-audit` passaram; após reconciliar a mudança conflitante em `requirements.txt`, Code Quality e CodeQL também passaram no PR #2. Os três PRs foram integrados.

## Configurações nativas de segurança

Em **Settings → Code security and analysis**, habilitar e verificar, quando disponíveis:
- Dependency graph.
- Dependabot alerts e Dependabot security updates.
- Secret scanning.
- Push protection.

Essas funções são configurações do GitHub, não arquivos YAML de Actions. A integração usada nesta revisão não oferece uma operação para ativá-las nem ler com segurança todos os detalhes administrativos. O estado de Secret Scanning, Push Protection e alertas/updates do Dependabot permanece **não verificado**; não declarar que estão ativos sem confirmação na interface.

## Gitleaks e histórico Git

O histórico alcançável pelas branches públicas foi reconstruído em uma linha de dois commits: uma raiz contendo o snapshot do código original sem o enunciado e sem a policy IAM com identificadores específicos; e um commit filho com o estado atual sanitizado. As branches públicas existentes foram realinhadas para esse novo estado. Os hashes antigos deixam de fazer parte da história das branches, e clones antigos devem ser descartados e recriados.

O workflow Gitleaks usa `fetch-depth: 0` e o comando `gitleaks git` para analisar todo o histórico Git alcançável. O relatório JSON é marcado com `--redact`, usado apenas para contar achados e apagado durante o próprio job; somente a contagem agregada é impressa. O workflow executa em cada push para `main` e também manualmente. As duas primeiras tentativas foram consideradas inválidas: a ação original não conseguiu calcular o range após a force-push; o CLI em container também foi bloqueado por `safe.directory`, portanto a contagem apresentada não é evidência de scan concluído. O workflow agora configura explicitamente o diretório seguro no ambiente Git do container e só publica a contagem quando o scanner termina com sucesso.

Limite: refs internas de Pull Requests já integrados e objetos não alcançáveis podem continuar retidos pelo GitHub por algum tempo. A integração não permite apagar refs internas nem solicitar coleta de objetos. Se o Gitleaks detectar uma credencial real, revogue/rotacione-a imediatamente e solicite ao suporte do GitHub a remoção dos dados retidos; reescrever Git não substitui a rotação de segredos.

## Boas práticas de Actions

- Usar `GITHUB_TOKEN` com permissões mínimas.
- Fixar Actions por SHA completo.
- Usar `persist-credentials: false` quando não houver push.
- Não usar `pull_request_target` para executar código não confiável.
- Não commitar tokens, chaves privadas, credenciais cloud ou dados reais.
- Manter scanners de conteúdo e de histórico separados; CodeQL não substitui Gitleaks.

## Limites administrativos

A integração pode ler arquivos, PRs, commits, checks e rulesets, mas não expõe operações para editar rulesets nem para ativar os controles nativos de segurança do repositório. A ausência dessa função não significa que a configuração esteja desabilitada; significa que precisa ser verificada ou alterada na interface do GitHub.
