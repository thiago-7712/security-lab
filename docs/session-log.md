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


## 18/12/2026 — Revisão consolidada, percentual e perfil público
- Reconsultada a branch `main`; estado observado antes desta atualização documental: commit `f8532c970c69a43b059ad9488bb8d4d37c5cfc41`, sem Pull Requests abertos.
- Verificada a execução mais recente do Gitleaks após o PR #7: https://github.com/thiago-7712/security-lab/actions/runs/50417760229. O job examinou 24 commits (aprox. 127,72 KB), informou “no leaks found” e publicou 0 achados agregados.
- Verificados no mesmo push: CI (pytest original em Python 3.12/3.13/3.14), CodeQL, Ruff/Code Quality, `pip-audit` e Gitleaks — todos com conclusão success.
- Limite importante da CI: os três jobs pytest executaram somente os sete testes originais; não executaram a suíte adversarial completa. O arquivo `tests/test_ataques.py` contém atualmente apenas o teste SEC-001, que falha intencionalmente enquanto a falha existir.
- SEC-001 permanece reproduzido no teste permanente. SEC-002 foi reproduzido manualmente no laboratório, mas ainda precisa de teste pytest permanente. H-003 a H-010 permanecem como candidatos por inspeção, sem testes de confirmação.
- Reorganizado o plano por fase. Fase 1 marcada concluída documentalmente após a revisão do código/políticas, modelo de ameaças e catálogo de problemas com localização, cenário e severidade preliminar.
- Registrada estimativa interna de andamento de 31%: Fase 1 (25% de peso, 100%); Fase 2 (45% de peso, 5%); Fase 3 (20% de peso, 0%); entrega/apresentação (10% de peso, 40%). É uma medida de andamento, não previsão de nota nem garantia de aprovação.
- Perfil público: README profissional publicado em https://github.com/thiago-7712/Thiago-7712. O commit foi verificado com endereço GitHub `noreply`, evidenciando que a preferência de privacidade do e-mail já está aplicada para novos commits.
- Os metadados históricos antigos em `security-lab` não são reescritos pela alteração da preferência; a limitação já está documentada.
- A apresentação pública do GitHub é um entregável de portfólio complementar e não aumenta o percentual técnico do desafio.
- Próximas etapas: testes de todos os achados, pelo menos quatro correções obrigatórias (incluindo assinatura e dinheiro), suíte completa na CI, pelo menos três desafios avançados, ADR-001, relatório final/apresentação e mnemônica de revisão após a conclusão técnica.

## Atualização documental desta sessão
Esta revisão atualiza o estado canônico, o README técnico, o relatório, o registro de achados, o modelo de ameaças, o relatório Gitleaks e a documentação do perfil. As mudanças serão integradas por Pull Request, respeitando a proteção de `main`.


## 18/12/2026 — Pós-merge do PR #8 e verificação final de Actions
- PR #8 foi integrado por squash; merge commit: `395bbc6c4aff0131c4e9f415fb82b7441419dc8a`.
- O PR alterou somente documentação: README, relatório, status do projeto, registro de achados, modelo de ameaças, relatório Gitleaks, documentação do perfil e este log. Nenhum código de aplicação, teste ou workflow foi alterado.
- Após o merge, todos os workflows do push para `main` concluíram com sucesso: CI (pytest original em Python 3.12/3.13/3.14), CodeQL, Ruff/Code Quality, `pip-audit` e Gitleaks History Audit.
- Execução Gitleaks pós-merge: https://github.com/thiago-7712/security-lab/actions/runs/50426719399. Resultado: 39 commits/refs alcançáveis, aproximadamente 197,20 KB, zero achados.
- O workflow usa `git log --all`; a contagem considera commits alcançáveis pelas refs baixadas, incluindo branches ainda presentes, e não apenas a cadeia linear de `main`.
- Limite da CI permanece: pytest executa somente os sete testes originais. A aprovação dos workflows não significa que SEC-001/SEC-002 foram corrigidos nem que a suíte adversarial esteja completa.
- O percentual estimado do desafio permanece em 31%; o merge foi documental, sem alteração das vulnerabilidades do mini-REX.
