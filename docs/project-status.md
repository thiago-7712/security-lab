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
- PR #3: https://github.com/thiago-7712/security-lab/pull/3 — merged.
- PR #1 Dependabot: `cryptography>=51.0.1` — merged após CI nos três runtimes e `pip-audit` aprovados.
- PR #2 Dependabot: `pytest>=9.2.0` — merged após reconciliar conflito com a atualização #1; CI, `pip-audit`, Code Quality e CodeQL passaram.
- `requirements.txt` na `main`: `cryptography>=51.0.1` e `pytest>=9.2.0`.
- Workflows ativos em `.github/workflows/`: CI, CodeQL, Dependency Audit, Code Quality e Gitleaks History Audit manual.
- Não há PRs abertos na última consulta.

## Checks verificados
- PR #3: CI Python 3.12/3.13/3.14, `pip-audit`, CodeQL, Ruff lint e cobertura baseline passaram.
- PR #1: CI Python 3.12/3.13/3.14 e `pip-audit` passaram.
- PR #2 após reconciliar as duas atualizações: CI Python 3.12/3.13/3.14, `pip-audit`, Ruff/cobertura e CodeQL passaram.
- Push pós-merge do PR #1: CI, Dependency Audit, Code Quality e CodeQL passaram.
- Push da última atualização da `main` (commit `3e3b4e23858506f56f1777dc3a1779fb82807554`) foi disparado; os quatro workflows estavam em fila no momento da última consulta. Verificar runs atuais antes de declarar green pós-merge.

## Proteção de branch
- Ruleset `protect-main`: encontrado com enforcement `active`.
- `conditions.ref_name.include` e `exclude` estavam vazios.
- `required_status_checks.required_status_checks` estava vazio.
- `GET /branches?protected=true` retornou lista vazia, sem `main`.
- A leitura da proteção clássica retornou 403 para a integração.
- Conclusão: o ruleset existe, mas precisa incluir explicitamente `~DEFAULT_BRANCH` ou `refs/heads/main` e selecionar checks obrigatórios. A integração atual não expõe escrita de rulesets.

## Controles nativos do GitHub
- Dependency Review recebeu 403 ao consultar a comparação do Dependency Graph e foi removida do PR #3.
- `pip-audit` executa nos pull requests e passou.
- Dependabot alerts/security updates: estado não confirmado nesta revisão.
- Secret scanning e push protection: estado não confirmado; a integração não oferece a ativação desses controles.
- Configuração administrativa deve ser verificada diretamente na interface GitHub.

## Histórico e Gitleaks
- O histórico alcançável pelas branches públicas foi reconstruído em dois commits: raiz com o snapshot do código original sem o enunciado/identificadores; commit filho com o estado atual sanitizado.
- As branches públicas foram realinhadas ao estado novo. Clones antigos precisam ser descartados e recriados.
- Gitleaks usa `fetch-depth: 0` e `gitleaks git` em container. Duas tentativas falharam antes de concluir: a primeira por range inválido após force-push; a segunda por bloqueio `safe.directory`. Nenhuma delas é um scan válido. Workflow corrigido para configurar diretório seguro e suprimir detalhes; nova execução pendente.
- Refs internas de PRs integrados e objetos não alcançáveis podem permanecer retidos pelo GitHub até coleta interna; integração não permite editá-los ou solicitar GC.

## Prioridades
1. Corrigir o alvo do ruleset e adicionar checks obrigatórios em Settings → Rules → Rulesets.
2. Habilitar e verificar Secret Scanning, Push Protection, Dependabot alerts/updates e Dependency Graph.
3. Confirmar o resultado do primeiro Gitleaks pós-reescrita em `docs/gitleaks-report.md`.
4. Ajustar manualmente o ruleset `protect-main` para incluir `~DEFAULT_BRANCH` e checks obrigatórios; a API ainda retorna `protected: false`.
5. Habilitar/verificar Secret Scanning, Push Protection e Dependabot alerts/security updates na interface.
6. Retomar Fase 2: teste e correção de SEC-001/SEC-002 e validação monetária.
7. Criar ADR-001 e concluir os três tópicos da Fase 3 escolhidos.

## Regras para futuras sessões
- Leia este arquivo integralmente e depois leia o README, DESAFIO, RELATORIO, docs/findings, threat-model, architecture, sanitization, github-hardening, todos os ADRs, testes, políticas e workflows relevantes.
- Trate o estado do GitHub como fonte da verdade para branches, commits, PRs, checks e alertas; este documento é contexto, não substitui verificação ao vivo.
- Diferencie fato confirmado, hipótese, resultado de teste, limitação de integração e ação manual necessária.
- Nunca invente uma correção, teste verde, merge, configuração ou alerta.
- Nunca publique dados internos, credenciais, tokens, chaves, contatos ou identificadores de infraestrutura.
- Não execute force-push ou reescrita de histórico sem backup e confirmação explícita; não tente simular uma limpeza removendo apenas arquivos da branch atual.
