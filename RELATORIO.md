# Relatório de Segurança — Execution Authority Security Lab

> Relatório parcial — Fase 1 concluída documentalmente; Fases 2 e 3 pendentes. Atualizado em 18/12/2026.

## Progresso estimado

**31% de conclusão do desafio** (estimativa de andamento, não previsão de nota). Pesos internos: Fase 1 25% × 100%; Fase 2 45% × 5%; Fase 3 20% × 0%; entrega/apresentação 10% × 40%. Total ponderado: aproximadamente 31,25%.

- Fase 1: leitura, modelo de ameaças e catálogo de dez questões (dois problemas reproduzidos e oito candidatos por inspeção) documentados.
- Fase 2: SEC-001 possui teste permanente; SEC-002 foi reproduzido manualmente, mas ainda não possui teste permanente; correções ainda não iniciadas.
- Fase 3: nenhum dos quatro tópicos foi concluído; o enunciado exige pelo menos três e ADR-001 ainda não existe.
- A apresentação/portfólio e o hardening do GitHub são complementares; não substituem as correções técnicas.

## Resumo executivo
A análise inicial encontrou duas falhas reproduzíveis:
- O verificador aceita assinatura feita com chave pública fornecida no próprio recibo, sem ancorar a chave em fonte confiável.
- O hash da ação não inclui a chave Pix, embora o PEP execute usando esse campo. Uma proposta alterada para outra chave foi executada no ledger de laboratório.

Os demais cenários são hipóteses em validação, não achados confirmados.

## Escopo e limitações
**Em escopo:** `minirex/*.py`, `policy.json`, `infra/observer-role-policy.json` e testes locais com pytest.
**Fora de escopo:** sistemas/API reais, contas cloud, credenciais, dados de clientes, implantação IAM em AWS e movimentação financeira. O ledger é simulado.

## Modelo de ameaças

### Ativos
1. Integridade da decisão (`ALLOW`, `DENY`, `ESCALATE`).
2. Autenticidade dos recibos e proteção da chave de assinatura.
3. Beneficiário, chave Pix, valor e moeda da ação.
4. Consumo único e estado de execução dos recibos.
5. Estado de conciliação, eventos e evidências.
6. Política de autorização e permissões do Observer.

### Atores
- Modelo de linguagem e conteúdo documental não confiável.
- Solicitante que envia propostas manipuladas.
- Atacante que tenta adulterar recibos, repetir operações ou forjar eventos.
- Chamador de webhook sem autenticação válida.
- Threads/processos concorrentes ou instâncias reiniciadas.
- Identidade de serviço com permissões IAM além do necessário.

### Fronteiras de confiança
1. Saída do modelo/documento → Proposer.
2. Proposta → PDP e política.
3. Decisão → emissão do recibo e chave confiável.
4. Recibo + proposta → PEP.
5. PEP → provedor/ledger.
6. Provedor → webhook.
7. Observer → fila, armazenamento, KMS e logs.

Premissa: o modelo pode propor, mas não concede autoridade. O PEP deve executar exatamente a ação autorizada, uma única vez, dentro do prazo, com recibo autenticado.

## Achados confirmados

### SEC-001 — Chave pública do recibo não é ancorada em fonte confiável
- **Local:** `minirex/receipt.py:40-46`.
- **Severidade preliminar:** Alta.
- **Estado:** reproduzido; não corrigido.

`verify()` obtém a chave pública de `receipt["public_key"]` e verifica a assinatura com essa chave, sem compará-la com uma chave previamente confiável.

**Reprodução:** o teste altera um recibo originalmente `DENY` para `ALLOW`, cria um par Ed25519 próprio, assina o corpo modificado e substitui a chave pública. `verify()` retorna `True`.

**Impacto:** recibo assinado pelo atacante pode ser aceito como autorização legítima. Não é quebra do Ed25519; é falha no vínculo de confiança da chave.

**Evidência:** `tests/test_ataques.py::test_recibo_com_chave_publica_do_atacante_deve_ser_rejeitado` falha com `assert not True`.

### SEC-002 — Chave Pix não vinculada ao hash da ação
- **Local:** `minirex/receipt.py:19-21` e `minirex/pep.py:21-27`.
- **Severidade preliminar:** Alta.
- **Estado:** reproduzido; não corrigido.

`action_hash()` vincula beneficiário, valor e moeda, mas omite `pix_key`. O PEP valida esse hash incompleto e envia `proposal.pix_key` ao ledger.

**Reprodução:** recibo emitido para `chave-original`; proposta ao PEP usa `chave-alterada`, mantendo os demais atributos. Resultado: `EXECUTED`; ledger registra `('chave-alterada', 15000)`.

**Impacto:** destino efetivo pode divergir do destino autorizado.

## Hipóteses em validação

| ID | Local | Hipótese | Evidência necessária |
|---|---|---|---|
| H-003 | `domain.py:15-17` | `float` e `int()` podem imprecisar/truncar valores monetários | Casos com casas decimais excedentes e fronteiras |
| H-004 | `domain.py:19-28`, `pdp.py` | Zero, negativos e campos inválidos podem ser aceitos | Testes de parse e decisão |
| H-005 | `policy.py:6-10`, `pdp.py` | Política ausente/inválida pode causar fail-open | Arquivo ausente/JSON inválido e proposta fora do limite |
| H-006 | `webhook.py:10-13` | Token ausente desativa autenticação | Teste com variável de ambiente removida |
| H-007 | `pep.py:24-28` | Check-and-set de replay pode sofrer corrida | Teste com threads e mesmo recibo |
| H-008 | `pep.py:11,24-28` | Estado de replay em memória se perde em nova instância | Repetição entre instâncias PEP |
| H-009 | `ledger.py:17-20`, `pep.py:27-28` | Timeout após efeito pode permitir duplicidade | Repetição com `timeout_after_effect=True` |
| H-010 | `pdp.py:5-16`, `policy.json:3` | Moeda da proposta pode divergir da moeda da política | Proposta em moeda diferente de BRL |

## Política IAM do Observer
A policy contém permissões que parecem exceder a função de observar eventos e gravar evidências: `s3:*`, ações KMS amplas (`Decrypt`, `CreateGrant`), exclusão de grupos de logs e operações de delegação/alteração de Lambda (`iam:PassRole`, `lambda:UpdateFunctionConfiguration`). Também usa `Resource: "*"` em várias declarações.

A análise final deve detalhar cada ação e propor uma policy mínima. A policy IAM isolada não prova acesso efetivo: trust policy, permission boundaries, SCPs e políticas de recurso também influenciam a autorização.

## Testes observados
Em 18/12/2026, `python -m pytest -q` retornou:

```text
F....... [100%]
1 failed, 7 passed in 0.60s
```

A falha é o teste adversarial de SEC-001, que demonstra o comportamento vulnerável atual. Os sete testes originais passaram. Isso não constitui aprovação de segurança.

## Correções e reteste
Ainda não iniciados. A Fase 2 deve corrigir pelo menos quatro problemas, incluindo obrigatoriamente validação monetária e verificação de assinatura. Para cada correção, registrar teste de ataque, mudança, resultado após correção e risco residual. Nenhum teste deve ser removido ou enfraquecido.

## Governança, workflows e histórico público

- PR #3 integrou os workflows de Code Quality e Gitleaks History Audit.
- PRs #1 e #2 do Dependabot integraram `cryptography>=51.0.1` e `pytest>=9.2.0`, respectivamente, após checks aprovados.
- PR #4 integrou a correção do Gitleaks: diretório seguro no container, checkout completo, relatório com redaction e publicação somente da contagem agregada.
- A Dependency Review Action foi testada e retornou HTTP 403 ao consultar a API de comparação do Dependency Graph; foi removida. Isso não comprova vulnerabilidade em dependências. `pip-audit` permanece como controle automatizado.

### Checks do push após o PR #4

| Workflow | Resultado |
|---|---|
| CI — Python 3.12/3.13/3.14 | Sucesso |
| Code Quality — Ruff/cobertura | Sucesso |
| Dependency Audit — pip-audit | Sucesso |
| Gitleaks History Audit | Sucesso |
| CodeQL | Sucesso |

### Resultado Gitleaks — 18/12/2026

A sequência válida de varreduras analisou 6 commits inicialmente, 20 após o PR #5, 22 após o PR #6, 24 após o PR #7 e, após o merge do PR #8, 39 commits/refs alcançáveis. Todas as execuções válidas encontraram zero achados e usaram `fetch-depth: 0`.

| Métrica | Resultado |
|---|---:|
| Commits/refs alcançáveis examinados | 39 |
| Volume | Aproximadamente 197,20 KB |
| Achados de segredo | **0** |
| Job | Sucesso |

Evidência mais recente: [execução Gitleaks History Audit](https://github.com/thiago-7712/security-lab/actions/runs/50426719399). O workflow examinou 39 commits/refs alcançáveis, aproximadamente 197,20 KB, encontrou 0 achados e publicou apenas a contagem agregada; o relatório detalhado foi removido durante o job.

**Interpretação e limite:** não foram detectados padrões de segredos no histórico e nas refs que foram baixados pelo workflow. Gitleaks é um scanner de segredos; não detecta necessariamente nomes de organizações, contatos, arquitetura confidencial ou autorização para publicar documentos. Refs internas de PRs já integrados, caches e clones antigos podem conservar objetos anteriores fora do histórico baixado. Clones antigos devem ser descartados e recriados. A reconstrução das branches públicas não garante coleta imediata dos objetos internos do GitHub.

### Proteção da branch principal

O ruleset `protect-main` está ativo e inclui `~DEFAULT_BRANCH`. A API confirma `main` como protegida. As regras observadas exigem Pull Request, resolução de conversas e histórico linear, e bloqueiam exclusão e non-fast-forward. Entretanto, a lista `required_status_checks` está vazia; portanto, os checks passam nos PRs, mas ainda não estão configurados como checks obrigatórios da regra. Consulte [docs/github-hardening.md](docs/github-hardening.md).

### Metadados de autoria dos commits

A revisão dos objetos Git identificou que os commits criados por operações web da integração usam o e-mail de autoria configurado na conta GitHub. Esse endereço fica visível nos metadados públicos dos commits; não aparece no conteúdo dos arquivos e não foi sinalizado pelo Gitleaks, que é um scanner de segredos e não de dados pessoais.

Para novos commits, habilitar **Settings → Emails → Keep my email addresses private** e configurar o Git local para usar o endereço `noreply` fornecido pelo GitHub. Os commits anteriores mantêm o e-mail usado originalmente. A integração atual não permite definir author/committer customizados na criação de commits; a alteração dos metadados históricos exige reescrita adicional por uma ferramenta que suporte esses campos. Referência: https://docs.github.com/en/account-and-profile/concepts/email-addresses.
### Checks do push após o merge do PR #8 (execuções verificadas)

| Workflow | Execução | Resultado |
|---|---|---|
| CI — pytest original em Python 3.12/3.13/3.14 | [50417760369](https://github.com/thiago-7712/security-lab/actions/runs/50417760369) | Sucesso |
| CodeQL | [50417760329](https://github.com/thiago-7712/security-lab/actions/runs/50417760329) | Sucesso |
| Code Quality — Ruff e cobertura baseline | [50417760319](https://github.com/thiago-7712/security-lab/actions/runs/50417760319) | Sucesso |
| Dependency Audit — pip-audit | [50417760309](https://github.com/thiago-7712/security-lab/actions/runs/50417760309) | Sucesso |
| Gitleaks History Audit | [50417760229](https://github.com/thiago-7712/security-lab/actions/runs/50417760229) | Sucesso |

**Limite:** a CI executou somente os sete testes originais, não toda a suíte adversarial. O sucesso dos workflows não representa correção de SEC-001/SEC-002.

### Controles nativos ainda não verificados

Secret Scanning, Push Protection, Dependabot alerts/security updates e Dependency Graph precisam ser conferidos em Settings → Code security and analysis. A integração não confirmou o estado. `pip-audit` segue como controle automatizado de dependências.

## Histórico

| 18/12/2026 | Fase 1 documentada como concluída; percentual estimado de 31%; Gitleaks atualizado para 39 commits/refs alcançáveis/0 achados; README de perfil publicado em repositório separado. |

| Data | Atualização |
|---|---|
| 18/12/2026 | Leitura do código e políticas; modelo inicial; SEC-001 e SEC-002 reproduzidos. |
| 18/12/2026 | PR #3 integrado com workflows de qualidade e auditoria manual de histórico. |
| 18/12/2026 | PRs Dependabot #1 e #2 integrados após CI, auditoria de dependências, qualidade e CodeQL aprovados. |
| 18/12/2026 | Dependency Review Action removida após HTTP 403; `pip-audit` mantido como verificação em PRs. |
| 18/12/2026 | Ruleset `protect-main` revisado: alvo sem padrão de inclusão e sem checks obrigatórios; proteção da `main` não confirmada. |

## Sanitização da versão pública
A versão pública do enunciado e dos documentos foi generalizada para remover nomes organizacionais, referências a produtos internos e contatos. O ARN do Observer foi substituído por identificadores fictícios. Esta edição dos arquivos não apaga versões anteriores do histórico Git; consulte `docs/sanitization.md` antes de divulgar o link.
