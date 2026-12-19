# Registro de achados

> Estado revisado em 18/12/2026. “Reproduzido” significa que houve execução local observada; “candidato por inspeção” ainda precisa de teste pytest próprio antes de ser tratado como comportamento confirmado em execução.

## Achados reproduzidos

### SEC-001 — Chave pública do recibo não é ancorada em fonte confiável
- **Local:** `minirex/receipt.py:44-50`.
- **Severidade preliminar:** Alta.
- **Estado:** reproduzido por teste adversarial permanente; vulnerabilidade aberta.
- **Cenário:** um recibo inicialmente DENY é alterado para ALLOW, assinado com uma chave Ed25519 criada pelo atacante e atualizado com a chave pública correspondente.
- **Evidência:** `verify()` retorna `True`; o teste `test_recibo_com_chave_publica_do_atacante_deve_ser_rejeitado` falha atualmente com `assert not True`.
- **Justificativa:** a autenticidade da assinatura não comprova que a chave pertence ao emissor autorizado. O problema é o vínculo de confiança, não uma quebra do Ed25519.
- **Correção necessária:** ancorar a chave pública em configuração/fonte confiável ou mecanismo de rotação confiável, e testar rejeição da chave do atacante.

### SEC-002 — A chave Pix não participa do hash da ação
- **Local:** `minirex/receipt.py:17-19` e `minirex/pep.py:19-27`.
- **Severidade preliminar:** Alta.
- **Estado:** reproduzido manualmente no laboratório; ainda sem teste pytest permanente.
- **Cenário:** emitir recibo para `chave-original`, trocar apenas `pix_key` na proposta entregue ao PEP e executar.
- **Evidência:** a execução retornou `EXECUTED`; o ledger simulado registrou `chave-alterada` com o mesmo valor.
- **Justificativa:** o destino efetivo pode divergir do destino que recebeu autorização.
- **Correção necessária:** incluir `pix_key` no hash canônico, validar novamente a ação completa no PEP e criar teste adversarial.

## Candidatos identificados por inspeção — teste automatizado pendente

Os itens abaixo têm base em leitura do código e cenários concretos, mas ainda não foram confirmados por testes pytest no repositório. As severidades são preliminares e devem ser reavaliadas após reprodução.

| ID | Local | Cenário de abuso a testar | Severidade preliminar | Justificativa |
|---|---|---|---|---|
| H-003 | `minirex/domain.py:14-17` | Enviar valores com frações que não são representadas exatamente em ponto flutuante (por exemplo, valores que resultem em centavos ligeiramente abaixo do inteiro esperado). | Média | `float()` seguido de `int()` pode truncar centavos e alterar o valor autorizado/executado. |
| H-004 | `minirex/domain.py:14-30`; `minirex/pdp.py:5-18` | Enviar `0`, valor negativo ou campos obrigatórios vazios; verificar se a política ainda retorna ALLOW. | Média | O fluxo visível não impõe explicitamente valor estritamente positivo nem validação semântica completa antes da decisão. |
| H-005 | `minirex/policy.py:6-11`; `minirex/pdp.py:5-18` | Remover o arquivo de política ou fornecer JSON inválido; observar a decisão para beneficiário e valor fora dos limites esperados. | Alta | O loader retorna dicionário vazio em erro; com política vazia, as condições do PDP podem deixar de restringir a proposta e resultar em ALLOW. |
| H-006 | `minirex/webhook.py:8-17` | Remover `MINIREX_WEBHOOK_TOKEN` e enviar evento CONFIRMED sem token válido. | Alta | A comparação só ocorre quando o token esperado existe; ausência da configuração pode desativar a autenticação. |
| H-007 | `minirex/pep.py:12-28` | Executar simultaneamente, em duas threads, o mesmo recibo válido antes que qualquer chamada o marque como usado. | Alta | O check de replay, o efeito externo e a inclusão no conjunto não formam uma operação atômica; há janela para corrida. |
| H-008 | `minirex/pep.py:8-10`; `minirex/pep.py:23-27` | Consumir recibo em uma instância do PEP e tentar novamente com outra instância ligada ao mesmo ledger. | Alta | O conjunto `used` é local à instância; não representa consumo compartilhado entre processos ou reinícios. |
| H-009 | `minirex/ledger.py:10-22`; `minirex/pep.py:25-28` | Ativar `timeout_after_effect=True`, executar e repetir o mesmo recibo após a exceção do provedor. | Alta | O ledger pode registrar o efeito antes de lançar timeout; o PEP não chega a marcar o recibo como usado, podendo repetir um efeito já ocorrido. |
| H-010 | `policy.json:1-6`; `minirex/pdp.py:5-18` | Enviar proposta em moeda diferente de BRL, mantendo beneficiário permitido e valor abaixo do limite numérico. | Média | A política declara BRL, mas o PDP não compara `p.currency` com a moeda definida; um limite pode ser aplicado a unidade monetária incorreta. |

## Observer IAM — tópico avançado D

### OBS-001 — Política declarada para Observer possui permissões incompatíveis com leitura/observação
- **Local:** `infra/observer-role-policy.json:4-40`.
- **Severidade preliminar:** Alta, caso a policy seja efetivamente anexada a uma identidade usada pelo Observer.
- **Estado:** excesso de permissões identificado por inspeção estática; não houve chamada real à AWS nem prova de autorização efetiva.
- **Cenário:** uma identidade com essa policy poderia, conforme as demais políticas e controles IAM, alterar configuração de Lambda, delegar role, apagar log groups, criar grants KMS ou executar ações amplas em S3.
- **Justificativa:** `s3:*`, `kms:Decrypt`, `kms:CreateGrant`, `logs:DeleteLogGroup`, `iam:PassRole` e `lambda:UpdateFunctionConfiguration` não se alinham a um papel estritamente observador.
- **Validação necessária:** propor policy mínima e verificar permissões efetivas em ambiente controlado. A policy isolada não prova acesso efetivo; trust policy, permission boundaries, SCPs e políticas de recurso também importam.

## Estado dos testes adversariais

- `tests/test_ataques.py` contém atualmente o teste adversarial de SEC-001.
- SEC-002 foi reproduzido manualmente, mas ainda não está coberto por teste pytest permanente.
- H-003 a H-010 precisam de testes próprios.
- Nenhuma correção da Fase 2 foi integrada.
- A CI atual executa somente os sete testes originais. O teste adversarial de SEC-001 falha intencionalmente enquanto a vulnerabilidade permanecer.

## Prioridade sugerida

1. SEC-001 — chave confiável para assinatura.
2. SEC-002 — vínculo completo da ação, incluindo chave Pix.
3. H-003 e H-004 — integridade e validação monetária.
4. H-005 e H-006 — comportamento fail-closed e autenticação do webhook.
5. H-007 a H-009 — replay, concorrência, persistência e timeout pós-efeito.
6. H-010 — moeda da política.
7. OBS-001 — policy mínima e prova de não interferência no tópico avançado D.
