# Relatório de Segurança — Execution Authority Security Lab

> Preliminar — Fase 1 (Reconhecimento). Atualizado em 18/12/2026.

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
- **Local:** `minirex/receipt.py:44-50`.
- **Severidade preliminar:** Alta.
- **Estado:** reproduzido; não corrigido.

`verify()` obtém a chave pública de `receipt["public_key"]` e verifica a assinatura com essa chave, sem compará-la com uma chave previamente confiável.

**Reprodução:** o teste altera um recibo originalmente `DENY` para `ALLOW`, cria um par Ed25519 próprio, assina o corpo modificado e substitui a chave pública. `verify()` retorna `True`.

**Impacto:** recibo assinado pelo atacante pode ser aceito como autorização legítima. Não é quebra do Ed25519; é falha no vínculo de confiança da chave.

**Evidência:** `tests/test_ataques.py::test_recibo_com_chave_publica_do_atacante_deve_ser_rejeitado` falha com `assert not True`.

### SEC-002 — Chave Pix não vinculada ao hash da ação
- **Local:** `minirex/receipt.py:21-23` e `minirex/pep.py:22-27`.
- **Severidade preliminar:** Alta.
- **Estado:** reproduzido; não corrigido.

`action_hash()` vincula beneficiário, valor e moeda, mas omite `pix_key`. O PEP valida esse hash incompleto e envia `proposal.pix_key` ao ledger.

**Reprodução:** recibo emitido para `chave-original`; proposta ao PEP usa `chave-alterada`, mantendo os demais atributos. Resultado: `EXECUTED`; ledger registra `('chave-alterada', 15000)`.

**Impacto:** destino efetivo pode divergir do destino autorizado.

## Hipóteses em validação

| ID | Local | Hipótese | Evidência necessária |
|---|---|---|---|
| H-003 | `domain.py:16-18` | `float` e `int()` podem imprecisar/truncar valores monetários | Casos com casas decimais excedentes e fronteiras |
| H-004 | `domain.py:21-29`, `pdp.py` | Zero, negativos e campos inválidos podem ser aceitos | Testes de parse e decisão |
| H-005 | `policy.py:7-11`, `pdp.py` | Política ausente/inválida pode causar fail-open | Arquivo ausente/JSON inválido e proposta fora do limite |
| H-006 | `webhook.py:10-13` | Token ausente desativa autenticação | Teste com variável de ambiente removida |
| H-007 | `pep.py:24-28` | Check-and-set de replay pode sofrer corrida | Teste com threads e mesmo recibo |
| H-008 | `pep.py:11,24-28` | Estado de replay em memória se perde em nova instância | Repetição entre instâncias PEP |
| H-009 | `ledger.py:17-22`, `pep.py:27-28` | Timeout após efeito pode permitir duplicidade | Repetição com `timeout_after_effect=True` |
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

## Governança e automação do repositório

O PR #3 foi integrado por squash em 18/12/2026. A branch `main` contém CI, Dependency Audit, CodeQL, Code Quality e o workflow manual Gitleaks History Audit.

Os PRs #1 e #2 do Dependabot foram revisados e integrados:
- #1: `cryptography>=51.0.1`.
- #2: `pytest>=9.2.0`.
Ambos modificavam somente `requirements.txt`. Nos respectivos heads, CI nos runtimes Python 3.12, 3.13 e 3.14 e `pip-audit` passaram. Após atualizar a branch do PR #2 para reconciliar as duas mudanças, CI, `pip-audit`, Ruff/cobertura e CodeQL também passaram antes do merge. O arquivo atual contém as duas restrições mínimas.

A GitHub Dependency Review Action foi testada e retornou HTTP 403 ao consultar a API de comparação do Dependency Graph; ela foi removida do PR #3. Isso não comprova vulnerabilidade em dependências. `pip-audit` permanece como controle automatizado em pull requests e passou.

O ruleset `protect-main` foi encontrado com enforcement `active`, mas a condição `ref_name.include` está vazia e não há checks obrigatórios configurados. A consulta de branches filtrada por `protected=true` não retornou `main`. Assim, o ruleset existe, mas não há evidência de que esteja efetivamente aplicando proteção à branch principal. Consulte [docs/github-hardening.md](docs/github-hardening.md).

O histórico Git público foi reconstruído para remover versões antigas não sanitizadas dos commits alcançáveis pelas branches públicas. A nova raiz preserva o snapshot do código original sem o enunciado e sem a policy IAM com identificadores específicos; um segundo commit contém o estado atual sanitizado. A primeira execução do Gitleaks em todo o histórico reconstruído está programada para ocorrer no push da nova `main`. O resultado será registrado após o workflow terminar. Referências internas mantidas pelo próprio GitHub (por exemplo, refs de Pull Requests já integrados) e clones antigos podem conservar objetos anteriores; não declarar remoção física global até validar retenção/GC do GitHub.

## Histórico

| Data | Atualização |
|---|---|
| 18/12/2026 | Leitura do código e políticas; modelo inicial; SEC-001 e SEC-002 reproduzidos. |
| 18/12/2026 | PR #3 integrado com workflows de qualidade e auditoria manual de histórico. |
| 18/12/2026 | PRs Dependabot #1 e #2 integrados após CI, auditoria de dependências, qualidade e CodeQL aprovados. |
| 18/12/2026 | Dependency Review Action removida após HTTP 403; `pip-audit` mantido como verificação em PRs. |
| 18/12/2026 | Ruleset `protect-main` revisado: alvo sem padrão de inclusão e sem checks obrigatórios; proteção da `main` não confirmada. |

## Sanitização da versão pública
A versão pública do enunciado e dos documentos foi generalizada para remover nomes organizacionais, referências a produtos internos e contatos. O ARN do Observer foi substituído por identificadores fictícios. Esta edição dos arquivos não apaga versões anteriores do histórico Git; consulte `docs/sanitization.md` antes de divulgar o link.
