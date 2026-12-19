# Registro de sessões e alterações

## 18/12/2026 — Hardening, workflows e atualizações de dependências
- Revisado PR #3: https://github.com/thiago-7712/security-lab/pull/3.
- PR #3 integrado por squash; workflows de Code Quality e Gitleaks History Audit manual agora estão na `main`.
- PR #1 Dependabot (cryptography) integrado; CI Python 3.12/3.13/3.14 e `pip-audit` passaram.
- PR #2 Dependabot (pytest) encontrou conflito em `requirements.txt` após merge do PR #1. A branch foi atualizada com a versão atual da `main` e as duas restrições mínimas foram preservadas: `cryptography>=51.0.1` e `pytest>=9.2.0`.
- No head reconciliado do PR #2, CI, `pip-audit`, Ruff/cobertura e CodeQL passaram; PR #2 integrado por squash.
- `requirements.txt` na `main` contém as duas atualizações; última consulta retornou zero PRs abertos.
- Dependency Review Action foi testada e falhou com HTTP 403 ao consultar a API do Dependency Graph. A falha não demonstrou vulnerabilidade em dependências. Foi removida do PR #3; `dependency-audit.yml` executa `pip-audit` em pull requests.
- Push pós-merge do PR #1: CI, Dependency Audit, Code Quality e CodeQL passaram.
- Push da última `main` (commit `3e3b4e23858506f56f1777dc3a1779fb82807554`) tinha quatro workflows em fila na última consulta.
- Ruleset `protect-main` está ativo, porém sem padrão em `ref_name.include`, sem checks obrigatórios, e `GET /branches?protected=true` não retornou branches. O alvo da `main` precisa ser corrigido manualmente.
- Secret Scanning, Push Protection, Dependabot alerts/security updates e Dependency Graph não puderam ser ativados ou confirmados pela integração.
- Gitleaks não executado: histórico contém versões antigas pré-sanitização.
- Reescrita do histórico não executada: integração sem operação para criar commit raiz sem pai.
- Atualizados README, RELATORIO, docs/github-hardening, docs/project-status e este registro.

## Convenções
Cada entrada deve registrar data, escopo, comandos/testes ou checks observados, arquivos alterados, resultados, limitações e próximos passos. Não registrar segredos nem dados internos.


## 18/12/2026 — Revisão de exposição histórica e reconstrução do Git
- Revisados os documentos atuais e os snapshots antigos que continham identificadores não sanitizados.
- A exposição histórica encontrada estava concentrada no brief de desafio, em trechos de apresentação/atribuição e na policy IAM de exemplo; os nomes e identificadores específicos foram removidos do histórico alcançável pelas branches públicas.
- Criada nova raiz contendo o snapshot original de código e testes, sem o brief e sem a policy IAM com identificadores; o estado atual sanitizado foi preservado em commit filho.
- As branches públicas foram realinhadas ao novo estado; clones antigos precisam ser recriados.
- O workflow Gitleaks foi configurado para executar em todo push para `main`, com histórico completo, além de acionamento manual. Comentários, artefatos e sumário de achados permanecem desativados.
- Resultado do Gitleaks: pendente até conclusão do job disparado pelo push. Registrar somente status e contagem agregada, sem copiar valores detectados para documentação pública.


## 18/12/2026 — Ajuste do Gitleaks para full-history
- A tentativa inicial com Gitleaks Action em evento de push falhou antes de concluir porque o force-push invalidou o SHA anterior usado no range de comparação; o scanner reportou somente uma varredura parcial sem achados, portanto isso não foi considerado um resultado completo.
- O workflow foi alterado para executar diretamente o CLI Gitleaks em container, usando o modo Git e `fetch-depth: 0`, sem limitar o scan ao diff do push.
- O relatório é gerado com redaction, lido apenas para obter a contagem agregada e removido no job; não são publicados valores nem detalhes dos achados.
- A nova execução full-history está pendente.

## 18/12/2026 — Correção do contexto Git no container Gitleaks
- A execução via CLI em container falhou antes de concluir porque o Git considerou o workspace um diretório não seguro (mensagem genérica `stderr is not empty`).
- O workflow agora injeta `safe.directory=/github/workspace` via variáveis de configuração Git para o container.
- A etapa de resumo só publica a contagem agregada se o scanner terminar com sucesso; em caso de falha de execução, não publica `0` como se fosse resultado válido.
- O comando usa `--redact` e `--exit-code 0`; uma etapa separada falha o job se a contagem reportada for maior que zero.

## 18/12/2026 — Resultado validado do Gitleaks e proteção da main
- PR #4 integrou a correção do workflow Gitleaks após CI nos três runtimes Python, Code Quality, Dependency Audit e CodeQL aprovados.
- A execução pós-merge do Gitleaks History Audit concluiu com sucesso: 6 commits analisados, aproximadamente 76,32 KB e zero achados.
- O job publicou apenas a contagem agregada; o relatório detalhado foi apagado durante a execução.
- No push após o PR #4, CI, Code Quality, Dependency Audit, Gitleaks e CodeQL passaram.
- O ruleset protect-main inclui ~DEFAULT_BRANCH e a API confirma main como protegida. A lista de status checks obrigatórios continua vazia.
- Documentados os limites: Gitleaks não detecta nomes/segredos contextuais não estruturados; refs internas de PR, caches e clones antigos podem reter objetos.
- Criado docs/gitleaks-report.md e atualizados README, RELATORIO, github-hardening, sanitization e project-status.

## 18/12/2026 — Revisão dos metadados de autoria
- A revisão dos objetos Git identificou que os commits criados pela integração carregam o e-mail de autoria configurado na conta GitHub.
- Esse dado está nos metadados públicos dos commits, não no conteúdo dos arquivos; Gitleaks não é um scanner de dados pessoais e não o sinalizou.
- A integração disponível não expõe campos author/committer customizados para reescrever essa informação nos commits existentes.
- Para commits futuros, habilitar Settings → Emails → Keep my email addresses private e configurar o Git local para usar o endereço `noreply` fornecido pelo GitHub. Commits antigos mantêm o e-mail anterior, mesmo após alterar a preferência.
- A mudança dos metadados históricos exigiria nova reescrita do histórico com ferramenta/credencial que permita definir author e committer; não foi executada por esta integração.

## 18/12/2026 — Segunda varredura Gitleaks após atualização documental
- Após o merge do PR #5, o push para `main` disparou novamente todos os workflows.
- Gitleaks History Audit concluiu com sucesso na execução https://github.com/thiago-7712/security-lab/actions/runs/50416998637.
- A execução analisou 20 commits e aproximadamente 114,84 KB; resultado: zero achados.
- CI, Code Quality, Dependency Audit e CodeQL também passaram no push final da `main`.
- O relatório `docs/gitleaks-report.md` foi atualizado para registrar a primeira e a segunda varreduras válidas, com a segunda como resultado mais recente.

## 18/12/2026 — Terceira varredura Gitleaks após merge do PR #6
- A execução https://github.com/thiago-7712/security-lab/actions/runs/50417387825 concluiu com sucesso.
- Foram examinados 22 commits e aproximadamente 122,63 KB; resultado: zero achados.
- Atualizado o relatório para manter as três execuções válidas como histórico, com a terceira como resultado mais recente.
