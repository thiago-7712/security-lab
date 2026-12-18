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
- O PR propõe `.github/workflows/quality.yml`, `.github/workflows/gitleaks-history.yml` e atualizações de documentação.
- A auditoria `pip-audit` já existente executa em pull requests e passou na revisão.
- A GitHub Dependency Review Action foi testada e retornou HTTP 403 ao consultar o Dependency Graph. Foi retirada do PR para evitar um check permanentemente vermelho; `pip-audit` permanece como verificação automatizada de dependências.
- O PR só deve ser integrado após a nova rodada de checks terminar e ficar verde.

## Resultado dos checks observados no PR #3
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
| Review dependency changes | Falha na execução inicial | HTTP 403 no Dependency Graph; ação removida do PR depois |

## Proteção de branch
- Ruleset `protect-main`: encontrado com enforcement `active`.
- A API retornou arrays de inclusão/exclusão de referências vazios e nenhum status check obrigatório.
- A leitura de `/branches/main` retornou `protected: false`.
- A leitura da proteção clássica retornou 403 para a integração.
- Conclusão: não afirmar que a regra protege efetivamente `main`. Ajustar o alvo para `refs/heads/main` e adicionar checks obrigatórios na interface GitHub. A integração atual não expõe escrita de rulesets.

## Controles nativos do GitHub
- Dependency Review recebeu 403 ao consultar a comparação do Dependency Graph. A ação foi removida do PR enquanto a configuração/permissão não for resolvida.
- `pip-audit` executa nos pull requests e substitui a verificação automatizada de vulnerabilidades dos requisitos no fluxo atual.
- Dependabot alerts/security updates: estado não confirmado nesta revisão.
- Secret scanning e push protection: estado não confirmado; a integração não oferece a ativação desses controles.
- Configuração administrativa deve ser verificada diretamente na interface GitHub.

## Histórico e Gitleaks
- A branch atual foi sanitizada, mas commits antigos ainda contêm versões pré-sanitização.
- Gitleaks full-history foi adicionado como workflow manual, mas não foi executado.
- A reescrita do histórico exige criar uma nova raiz sanitizada e atualizar a referência pública. A integração disponível não expõe criação de commit raiz sem pai. Não force-push um commit que continue descendente do histórico antigo.
- Não divulgar a branch pública como totalmente sanitizada até que o histórico e refs sejam resolvidos e verificados.

## Prioridades
1. Ajustar o ruleset para que a API confirme que `main` está protegida e que os checks necessários são obrigatórios.
2. Habilitar e verificar Secret Scanning, Push Protection, Dependabot alerts/updates e Dependency Graph.
3. Resolver a reescrita do histórico Git; só então executar Gitleaks integral.
4. Revisar a nova rodada de checks do PR #3 e integrar após todos os checks relevantes estarem verdes.
5. Retomar Fase 2: teste e correção de SEC-001/SEC-002 e validação monetária.
6. Atualizar `RELATORIO.md`, `docs/findings.md`, `README.md` e este arquivo com os resultados reais após cada sessão.

## Regras para futuras sessões
- Leia este arquivo integralmente e depois leia o README, DESAFIO, RELATORIO, docs/findings, threat-model, architecture, sanitization, github-hardening, todos os ADRs, testes, políticas e workflows relevantes.
- Trate o estado do GitHub como fonte da verdade para branches, commits, PRs, checks e alertas; este documento é contexto, não substitui verificação ao vivo.
- Diferencie fato confirmado, hipótese, resultado de teste, limitação de integração e ação manual necessária.
- Nunca invente uma correção, teste verde, merge, configuração ou alerta.
- Nunca publique dados internos, credenciais, tokens, chaves, contatos ou identificadores de infraestrutura.
- Não execute force-push ou reescrita de histórico sem backup e confirmação explícita; não tente simular uma limpeza removendo apenas arquivos da branch atual.