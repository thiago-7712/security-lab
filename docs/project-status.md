# Estado canônico do projeto

> Última revisão: 18/12/2026. Use este documento como ponto de partida para qualquer sessão ou revisão automatizada. Ele resume o estado observado; confirme tudo contra o GitHub antes de afirmar que algo mudou.

## Identificação e escopo
- Repositório: https://github.com/thiago-7712/security-lab
- Projeto público e educacional, executado localmente com dados sintéticos.
- O ledger é simulado; não há integração com dinheiro real, sistemas de produção ou contas cloud.
- Manter nomes, contatos, endpoints, contas, tokens, chaves e identificadores não públicos fora da versão pública.

## Objetivo técnico
Avaliar a separação entre proposta, decisão, recibo assinado, execução e conciliação. O modelo pode propor; a política determinística decide; o PEP só deve executar a ação completa e autenticada aprovada pelo PDP.

## Estado da entrega
- Fase 1: leitura e análise inicial realizadas; modelo de ameaças em consolidação.
- SEC-001: confirmado por reprodução. A chave pública fornecida no recibo não está ancorada em fonte confiável.
- SEC-002: confirmado por reprodução. `pix_key` não está incluída no hash da ação, permitindo divergência entre destino autorizado e executado.
- H-003 a H-010: hipóteses ainda não promovidas a achados confirmados.
- Fase 2: correções ainda não iniciadas.
- Fase 3: concorrência, IA/entrada não confiável, timeout pós-efeito e Observer ainda precisam de testes/decisão; criar `docs/ADR-001.md`.
- Testes locais conhecidos: 7 testes originais passaram; 1 teste adversarial de SEC-001 falha intencionalmente na Fase 1. Não declarar a suíte completa verde.

## Workflows e atualizações de dependências integrados à main
- PR #3: workflows complementares integrados.
- PR #1 Dependabot: `cryptography>=51.0.1` — integrado após CI e `pip-audit` aprovados.
- PR #2 Dependabot: `pytest>=9.2.0` — integrado após reconciliar conflito; CI, `pip-audit`, Code Quality e CodeQL passaram.
- PR #4: correção do workflow Gitleaks integrada após CI, Dependency Audit, Code Quality e CodeQL aprovados.
- PR #5: atualização documental do resultado Gitleaks, da sanitização, da proteção de `main` e da privacidade dos metadados de autoria — integrado.
- PR #6: atualização do relatório Gitleaks para a segunda varredura completa — integrado.
- `requirements.txt` na `main`: `cryptography>=51.0.1` e `pytest>=9.2.0`.
- Workflows ativos: CI, CodeQL, Dependency Audit, Code Quality e Gitleaks History Audit.
- Dependency Review Action foi removida após HTTP 403 no Dependency Graph; `pip-audit` permanece como auditoria de dependências em PRs.
- PRs #1 a #4 estão fechados; PR #4 foi integrado por squash.

## Checks no push após o PR #4
| Workflow | Resultado |
|---|---|
| CI — Python 3.12/3.13/3.14 | Sucesso |
| Code Quality — Ruff/cobertura | Sucesso |
| Dependency Audit — pip-audit | Sucesso |
| Gitleaks History Audit | Sucesso |
| CodeQL | Sucesso |

Evidências:
- CI: https://github.com/thiago-7712/security-lab/actions/runs/50416252573
- Code Quality: https://github.com/thiago-7712/security-lab/actions/runs/50416252556
- Dependency Audit: https://github.com/thiago-7712/security-lab/actions/runs/50416252565
- Gitleaks: https://github.com/thiago-7712/security-lab/actions/runs/50416252571
- CodeQL: https://github.com/thiago-7712/security-lab/actions/runs/50416252619

## Resultado Gitleaks — execução válida
- Data: 18/12/2026.
- Execução: https://github.com/thiago-7712/security-lab/actions/runs/50417387825
- Histórico analisado na execução mais recente: 22 commits, aproximadamente 122,63 KB.
- Achados: 0.
- Resultado: job concluído com sucesso.
- Relatório: [docs/gitleaks-report.md](gitleaks-report.md).
- Tentativas anteriores falharam antes de concluir e não foram contabilizadas como scans válidos.

## Proteção de branch
- Ruleset `protect-main`: enforcement `active`.
- Padrão de inclusão: `~DEFAULT_BRANCH`.
- O endpoint de branches retorna `main` com `protected: true`.
- Regras observadas: Pull Request antes de merge, resolução de conversas, histórico linear, bloqueio de exclusão e non-fast-forward.
- A lista `required_status_checks` continua vazia. A branch está protegida, mas nenhum check específico está configurado como obrigatório.
- A integração não expõe edição administrativa do ruleset.

## Controles nativos do GitHub
- Secret Scanning: não verificado nesta revisão.
- Push Protection: não verificado nesta revisão.
- Dependabot alerts/security updates: não verificado nesta revisão.
- Dependency Graph: não verificado; Dependency Review retornou HTTP 403 e foi removida.
- `pip-audit` segue como controle automatizado de dependências.

## Histórico e limites da sanitização
- Histórico alcançável pelas branches públicas reconstruído com raiz de código original sem documentos e identificadores antigos, seguido pelo snapshot público sanitizado e commits posteriores de hardening.
- Branches públicas foram realinhadas; clones antigos devem ser descartados e recriados.
- Gitleaks analisou as refs e o histórico baixados pelo workflow com `fetch-depth: 0`; a execução mais recente examinou 20 commits e não detectou segredos.
- Refs internas de PRs integrados, caches e clones antigos podem conservar objetos antigos. A integração não permite apagar refs internas ou solicitar coleta de objetos. Não declarar remoção global garantida.

## Prioridades
1. Retomar Fase 2: testes e correções de SEC-001/SEC-002 e validação monetária.
2. Confirmar Secret Scanning, Push Protection e Dependabot alerts/security updates nas configurações do GitHub.
3. Adicionar checks de CI, `pip-audit`, CodeQL e Ruff à lista `required_status_checks` do ruleset.
4. Promover hipóteses H-003 a H-010 somente após testes reproduzíveis.
5. Criar ADR-001 e concluir pelo menos três itens da Fase 3.

## Regras para futuras sessões
- Leia este arquivo integralmente e depois leia README, DESAFIO, RELATORIO, docs/findings, threat-model, architecture, sanitization, github-hardening, gitleaks-report, todos os ADRs, testes, políticas e workflows relevantes.
- Trate o estado do GitHub como fonte da verdade para branches, commits, PRs, checks e alertas; este documento é contexto, não substitui verificação ao vivo.
- Diferencie fato confirmado, hipótese, resultado de teste, limitação de integração e ação manual necessária.
- Nunca invente uma correção, teste verde, merge, configuração ou alerta.
- Nunca publique dados internos, credenciais, tokens, chaves, contatos ou identificadores de infraestrutura.
- Não execute force-push ou reescrita de histórico sem backup e confirmação explícita; não tente simular uma limpeza removendo apenas arquivos da branch atual.

## Privacidade dos metadados de autoria
- Os commits criados pela integração foram publicados com o e-mail de autoria configurado na conta GitHub. O endereço fica visível nos metadados dos commits, mesmo sem aparecer nos arquivos.
- Gitleaks não detecta essa classe de dado pessoal; a varredura de 0 achados se refere a padrões de segredos.
- Para novos commits, habilitar Settings → Emails → Keep my email addresses private e configurar `git config user.email` com o endereço `noreply` fornecido pelo GitHub.
- Commits anteriores mantêm o endereço utilizado originalmente. A integração não permite definir author/committer customizados para reescrever os commits existentes; portanto, essa exposição permanece pendente de reescrita manual apropriada.
- Referência oficial: https://docs.github.com/en/account-and-profile/concepts/email-addresses.
