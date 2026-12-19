# Hardening do repositório GitHub

> Estado verificado em 18/12/2026. Este documento separa configuração observada, resultados de execução e limitações administrativas.

## Proteção da branch principal

O ruleset `protect-main` está com enforcement `active` e inclui `~DEFAULT_BRANCH`. O endpoint de branches retorna `main` com `protected: true`.

Regras observadas:
- Require a pull request before merging, sem aprovação obrigatória adicional.
- Require conversation resolution.
- Require linear history.
- Bloquear exclusão e non-fast-forward (inclui force push).
- Não há bypass actors.

**Limite:** `required_status_checks.required_status_checks` está vazio. Portanto a branch está protegida, mas o ruleset ainda não exige checks específicos antes do merge. Na interface GitHub, adicionar como checks obrigatórios os nomes publicados pelo Actions:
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
- **Gitleaks History Audit**: executa em cada push para `main` e manualmente, com `fetch-depth: 0` e modo Git.

A GitHub Dependency Review Action foi testada, mas retornou HTTP 403 ao consultar a API de comparação do Dependency Graph. Foi removida para não deixar um check permanentemente vermelho enquanto a API não está acessível. Isso não é evidência de uma dependência vulnerável. A auditoria `pip-audit` permanece como verificação automatizada de dependências.

## Resultado da revisão do PR #4

O PR #4 integrou a correção da execução de Gitleaks no container. CI (Python 3.12/3.13/3.14), Dependency Audit, Code Quality e CodeQL passaram no PR.

Após o merge, o push para `main` executou CI, Code Quality, Dependency Audit, Gitleaks e CodeQL com sucesso.

## Configurações nativas de segurança

Em **Settings → Code security and analysis**, habilitar e verificar, quando disponíveis:
- Dependency graph.
- Dependabot alerts e Dependabot security updates.
- Secret scanning.
- Push protection.

Essas funções são configurações do GitHub, não arquivos YAML de Actions. A integração usada nesta revisão não oferece uma operação para ativá-las nem ler com segurança todos os detalhes administrativos. O estado de Secret Scanning, Push Protection e alertas/updates do Dependabot permanece **não verificado**; não declarar que estão ativos sem confirmação na interface.

## Gitleaks e histórico Git

A história alcançável pelas branches públicas foi reconstruída em commits sanitizados. Duas execuções válidas do Gitleaks concluíram sem achados: a inicial analisou 6 commits; a mais recente, após o PR #6, analisou 22 commits (aproximadamente 122,63 KB). [Abrir execução mais recente](https://github.com/thiago-7712/security-lab/actions/runs/50417387825).

O workflow usa:
- `fetch-depth: 0`;
- CLI Gitleaks em container;
- modo Git para analisar o histórico alcançável;
- `--redact`;
- relatório JSON local, usado para contar achados e apagado durante o job;
- impressão somente da contagem agregada.

As tentativas anteriores falharam antes de concluir por problemas de comparação após reescrita e de diretório seguro no container; não foram tratadas como resultados limpos.

Clones antigos devem ser descartados e recriados. Refs internas de Pull Requests já integrados, caches e objetos não alcançáveis podem continuar retidos pelo GitHub; a integração não permite apagá-los nem solicitar coleta de objetos. Gitleaks verifica segredos em histórico Git, não nomes de organizações, contatos ou autorização de divulgação. A varredura válida não encontrou segredos nas refs e commits que foram baixados.

## Boas práticas de Actions

- Usar `GITHUB_TOKEN` com permissões mínimas.
- Fixar Actions por SHA completo.
- Usar `persist-credentials: false` quando não houver push.
- Não usar `pull_request_target` para executar código não confiável.
- Não commitar tokens, chaves privadas, credenciais cloud ou dados reais.
- Manter scanners de conteúdo e de histórico separados; CodeQL não substitui Gitleaks.

## Limites administrativos

A integração pode ler arquivos, PRs, commits, checks e rulesets, mas não expõe operações para editar rulesets nem para ativar os controles nativos do repositório. A ausência dessa função não significa que a configuração esteja desabilitada; significa que precisa ser verificada ou alterada na interface do GitHub.
