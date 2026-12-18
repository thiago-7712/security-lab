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

## Pull request de workflows
- PR: https://github.com/thiago-7712/security-lab/pull/3
- Branch: `chore/security-workflows-2026-12`
- Head verificado na revisão: `cd0c861acdebf0ac41ed5385a8a8703bdba1e26a`
- Arquivos: `.github/workflows/dependency-review.yml`, `.github/workflows/quality.yml`, `.github/workflows/gitleaks-history.yml`, `docs/github-hardening.md`.
- O PR continuava aberto durante a revisão; não foi integrado.

## Resultado dos checks no PR #3
| Check | Resultado | Observação |
|---|---|---|
| pytest (3.12) | Sucesso | Baseline original |
| pytest (3.13) | Sucesso | Baseline original |
| pytest (3.14) | Sucesso | Baseline original |
| pip-audit | Sucesso | Auditoria de dependências |
| Analyze Python | Sucesso | Job CodeQL |
| CodeQL | Sucesso | Sem novos alertas no diff do PR |
| Ruff lint | Sucesso | Regras essenciais |
| Baseline test coverage | Sucesso | Relatório informativo |
| Review dependency changes | Falha | HTTP 403 na API Dependency Graph; não é evidência de dependência vulnerável |

## Proteção de branch
- Ruleset `protect-main`: encontrado com enforcement `active`.
- A API retornou arrays de inclusão/exclusão de referências vazios e nenhum status check obrigatório.
- A leitura de `/branches/main` retornou `protected: false`.
- A leitura da proteção clássica retornou 403 para a integração.
- Conclusão: não afirmar que a regra protege efetivamente `main`. Ajustar o alvo para `refs/heads/main` e adicionar checks obrigatórios na interface GitHub. A integração atual não expõe escrita de rulesets.

## Controles nativos do GitHub
- Dependency Review recebeu 403 ao consultar a comparação do Dependency Graph. Habilitar/validar Dependency Graph em Settings → Code security and analysis e repetir o workflow.
- Dependabot alerts/security updates: estado não confirmado nesta revisão.
- Secret scanning e push protection: estado não confirmado; a integração não oferece a ativação desses controles.
- Configuração administrativa deve ser verificada diretamente na interface GitHub.

## Histórico e Gitleaks
- A branch atual foi sanitizada, mas commits antigos ainda contêm versões pré-sanitização.
- Gitleaks full-history foi adicionado como workflow manual, mas não foi executado.
- A reescrita do histórico exige criar uma nova raiz sanitizada e atualizar a referência pública. A integração disponível não expõe criação de commit raiz sem pai. Não force-push um commit que continue descendente do histórico antigo.
- Não divulgar a branch pública como totalmente sanitizada até que o histórico e refs sejam resolvidos e verificados.

## Prioridades
1. Corrigir configuração de Dependency Graph/Dependency Review e repetir os checks.
2. Ajustar ruleset para que a API confirme que `main` está protegida e que os checks necessários são obrigatórios.
3. Habilitar e verificar Secret Scanning, Push Protection, Dependabot alerts e updates.
4. Resolver reescrita do histórico Git; só então executar Gitleaks integral.
5. Revisar e integrar PR #3 após checks relevantes verdes.
6. Retomar Fase 2: teste e correção de SEC-001/SEC-002 e validação monetária.
7. Atualizar `RELATORIO.md`, `docs/findings.md`, `README.md` e este arquivo com os resultados reais após cada sessão.

## Regras para futuras sessões
- Leia este arquivo integralmente e depois leia o README, DESAFIO, RELATORIO, docs/findings, threat-model, architecture, sanitization, github-hardening, todos os ADRs, testes, políticas e workflows relevantes.
- Trate o estado do GitHub como fonte da verdade para branches, commits, PRs, checks e alertas; este documento é contexto, não substitui verificação ao vivo.
- Diferencie fato confirmado, hipótese, resultado de teste, limitação de integração e ação manual necessária.
- Nunca invente uma correção, teste verde, merge, configuração ou alerta.
- Nunca publique dados internos, credenciais, tokens, chaves, contatos ou identificadores de infraestrutura.
- Não execute force-push ou reescrita de histórico sem backup e confirmação explícita; não tente simular uma limpeza removendo apenas arquivos da branch atual.
