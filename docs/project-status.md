# Estado canônico do projeto

> Última revisão: 18/12/2026. Fonte de contexto para a próxima sessão; confirme branches, PRs e Actions no GitHub antes de declarar mudanças posteriores.

## Identificação e escopo

- Repositório técnico: https://github.com/thiago-7712/security-lab
- Projeto educacional e local, com dados sintéticos.
- O ledger é simulado; não há integração com dinheiro real, sistemas de produção ou contas cloud.
- A cópia pública foi sanitizada. Não inserir nomes, contatos, endpoints, contas, tokens, chaves ou identificadores não públicos.

## Objetivo técnico

Avaliar a separação entre proposta, decisão, recibo assinado, execução e conciliação. O modelo pode propor; o PDP decide por política determinística; o PEP deve executar somente a ação integralmente autorizada, autenticada, válida e ainda não consumida.

## Progresso estimado do desafio

**31% de conclusão estimada**

**Estimativa de trabalho, não previsão de nota nem garantia de aprovação.** O percentual considera as fases e entregáveis do enunciado, com pesos internos para dar visibilidade ao que falta:

| Bloco | Peso adotado | Progresso do bloco | Contribuição |
|---|---:|---:|---:|
| Fase 1 — reconhecimento | 25% | 100% | 25,00 p.p. |
| Fase 2 — testes e correções | 45% | 5% | 2,25 p.p. |
| Fase 3 — desafios avançados | 20% | 0% | 0,00 p.p. |
| Entrega, CI e apresentação | 10% | 40% | 4,00 p.p. |
| **Total aproximado** | **100%** |  | **31,25% ≈ 31%** |

### Fase 1 — Reconhecimento: concluída documentalmente

- Leitura dos módulos Python, testes e arquivos de política relevantes.
- Modelo de ameaças com ativos, atores, fronteiras de confiança e cenários.
- Dois problemas reproduzidos: SEC-001 e SEC-002.
- Oito hipóteses/candidatos adicionais catalogados com localização, cenário, severidade preliminar e evidência que falta.
- As hipóteses não devem ser apresentadas como reproduzidas. A documentação distingue inspeção estática, reprodução manual e teste automatizado.

### Fase 2 — Prova e correção: praticamente pendente

- SEC-001 tem um teste adversarial permanente em `tests/test_ataques.py`; atualmente ele falha porque a vulnerabilidade ainda existe.
- SEC-002 foi reproduzido em execução local, mas ainda não há teste pytest permanente correspondente.
- H-003 a H-010 ainda precisam de testes automatizados.
- Nenhuma correção da Fase 2 foi integrada.
- São obrigatórias pelo menos quatro correções, incluindo validação monetária e verificação confiável da assinatura.
- Depois das correções, todos os testes de ataque e os sete testes originais devem passar; nenhum teste pode ser removido ou enfraquecido.

### Fase 3 — Desafios avançados: não iniciada

O enunciado exige pelo menos três dos quatro tópicos. Planejamento recomendado, ainda não executado:

- A — Concorrência e consumo atômico do recibo.
- C — Timeout após o efeito, idempotência e conciliação.
- D — Observer, menor privilégio e prova de não interferência.

O tópico B — entrada não confiável/instruções maliciosas — permanece uma alternativa relevante. Registrar a escolha final e seus motivos no ADR. O arquivo `docs/ADR-001.md` ainda não existe.

### Entrega e apresentação

- README técnico, relatório preliminar, modelo de ameaças, registro de achados e histórico de sessão existem.
- Histórico público das branches foi reconstruído e a sanitização foi documentada.
- Workflows de CI, CodeQL, Ruff, `pip-audit` e Gitleaks estão integrados e passaram no último push.
- A CI executa somente os sete testes originais enquanto a Fase 2 não estiver concluída.
- ADR, suíte completa de testes de ataque, relatório final, apresentação técnica e mnemônica final de revisão continuam pendentes.

## Achados técnicos atuais

### Reproduzidos

- **SEC-001 — Alta preliminar:** `verify()` aceita a chave pública fornecida pelo próprio recibo, sem ancorá-la em uma fonte confiável. O teste adversarial consegue transformar um recibo DENY em ALLOW e obter `verify() == True`.
- **SEC-002 — Alta preliminar:** `action_hash()` omite `pix_key`, embora o PEP use esse campo no efeito. A reprodução manual executou a chave alterada no ledger simulado.

### Candidatos identificados por inspeção, ainda sem teste de confirmação

- **H-003:** conversão monetária usa `float` e `int()`, com risco de truncamento de centavos.
- **H-004:** zero e valores negativos não são rejeitados explicitamente pelo fluxo de validação.
- **H-005:** política ausente ou JSON inválido resulta em dicionário vazio; em conjunto com o PDP, isso pode produzir ALLOW sem as restrições esperadas.
- **H-006:** ausência de `MINIREX_WEBHOOK_TOKEN` faz a validação condicional do token ser ignorada.
- **H-007:** verificação e gravação do recibo consumido não são atômicas entre threads.
- **H-008:** o conjunto de recibos usados vive apenas na instância do PEP e não é compartilhado entre instâncias/reinícios.
- **H-009:** o ledger pode registrar o efeito e depois lançar timeout; como o PEP não marca o recibo como usado após a exceção, uma repetição pode gerar novo efeito.
- **H-010:** o PDP não compara a moeda da proposta com a moeda BRL da política.

Detalhes, cenários, severidades preliminares e testes pendentes: [docs/findings.md](findings.md). Modelo: [docs/threat-model.md](threat-model.md).

## GitHub, hardening e histórico

- Branch atual principal verificada: `main`, commit `395bbc6c4aff0131c4e9f415fb82b7441419dc8a` (após o merge do PR #8).
- PRs documentais #5, #6, #7 e #8 integrados; sem PRs abertos na consulta anterior à abertura desta atualização documental.
- Ruleset `protect-main` ativo; `main` protegida. Exige PR, resolução de conversas e histórico linear, mas `required_status_checks` continua vazio.
- Secret Scanning, Push Protection, Dependabot alerts/security updates e Dependency Graph: estado não confirmado pela integração.
- Dependency Review Action foi removida após HTTP 403; isso não demonstra vulnerabilidade. `pip-audit` permanece no workflow.
- Clones antigos devem ser descartados e recriados após a reconstrução do histórico público.

### Gitleaks — resultado mais recente validado

- Execução: https://github.com/thiago-7712/security-lab/actions/runs/50426719399
- Histórico analisado: **39 commits/refs alcançáveis**, aproximadamente **197,20 KB**.
- Resultado: **0 achados**, job concluído com sucesso.
- O relatório detalhado foi usado apenas localmente para contar achados e removido; o job publica a contagem agregada.
- Limite: o scan cobre o histórico/ref alcançável baixado pelo workflow, não garante remoção de refs internas, caches ou clones antigos. Gitleaks detecta padrões de segredos, não dados pessoais ou autorização para divulgação.

### Workflows no push após o merge do PR #8

| Controle | Execução | Resultado |
|---|---|---|
| CI — pytest 3.12, 3.13 e 3.14 (baseline original) | [50426719419](https://github.com/thiago-7712/security-lab/actions/runs/50426719419) | Sucesso |
| CodeQL — Analyze Python | [50426719412](https://github.com/thiago-7712/security-lab/actions/runs/50426719412) | Sucesso |
| Code Quality — Ruff e cobertura baseline | [50426719425](https://github.com/thiago-7712/security-lab/actions/runs/50426719425) | Sucesso |
| Dependency Audit — pip-audit | [50426719364](https://github.com/thiago-7712/security-lab/actions/runs/50426719364) | Sucesso |
| Gitleaks History Audit | [50426719399](https://github.com/thiago-7712/security-lab/actions/runs/50426719399) | Sucesso |

**Atenção:** sucesso da CI significa que os sete testes originais da baseline passaram. Não significa que os ataques já foram corrigidos ou que a suíte adversarial completa passou.

## Perfil GitHub e portfólio

- README de apresentação publicado em https://github.com/thiago-7712/Thiago-7712.
- O README direciona para o perfil https://github.com/thiago-7712 e para o projeto técnico `security-lab`.
- A preferência de e-mail privado foi habilitada pelo usuário. O commit do README de perfil foi verificado com endereço GitHub `noreply`.
- Commits históricos anteriores em `security-lab` ainda podem conservar metadados de autoria antigos; a preferência não reescreve commits passados.
- Bio, foto, localização, LinkedIn e repositórios fixados: não foram confirmados nesta revisão.

A construção do portfólio é complementar e **não aumenta o percentual técnico do desafio** por si só.

## Próximas ações em ordem

1. Criar testes pytest para SEC-002 e H-003 a H-010; manter SEC-001 como teste de regressão.
2. Corrigir pelo menos quatro problemas, obrigatoriamente assinatura confiável e validação monetária. Não enfraquecer os testes.
3. Reexecutar os sete testes originais e toda a suíte adversarial; atualizar a CI para executar a suíte completa.
4. Implementar e documentar pelo menos três desafios da Fase 3; recomendação inicial: A, C e D.
5. Criar `docs/ADR-001.md` com contexto, decisão, alternativas descartadas e consequências.
6. Atualizar `RELATORIO.md` com evidências antes/depois, riscos residuais, resultados dos testes e limites.
7. Preparar apresentação e, somente após a conclusão técnica, a mnemônica final com perguntas e respostas curtas para revisão.

## Regras para futuras sessões

- Ler este arquivo, `DESAFIO.md`, README, `RELATORIO.md`, findings, threat-model, architecture, testes, políticas e workflows.
- Separar fato confirmado, reprodução manual, teste automatizado, hipótese, falso positivo e item não testado.
- Nunca afirmar correção sem teste de regressão reproduzível.
- Nunca declarar aprovação garantida; o percentual aqui é estimativa de andamento.
- Não publicar credenciais, dados reais ou informações internas.
- Não reescrever histórico nem executar force-push sem backup e autorização explícita.

## Privacidade dos metadados de autoria

- A preferência de privacidade de e-mail foi ativada; um commit novo no repositório de perfil confirma uso do endereço `noreply`.
- Commits anteriores de `security-lab` permanecem com seus metadados originais; a alteração da preferência não os modifica.
- Gitleaks não é scanner de dados pessoais.
- Referência: https://docs.github.com/en/account-and-profile/concepts/email-addresses.
