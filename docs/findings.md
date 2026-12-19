# Registro de achados

## Confirmados

### SEC-001 — Chave pública não ancorada em fonte confiável
- Local: `minirex/receipt.py:44-50`.
- Evidência: teste da chave pública do atacante falha porque `verify()` retorna `True`.
- Causa: chave pública aceita do próprio recibo sem comparação com chave confiável.
- Impacto: assinatura do atacante pode ser tratada como autorização legítima.
- Severidade preliminar: alta.
- Estado: aberto; correção obrigatória na Fase 2.

### SEC-002 — `pix_key` fora do hash da ação
- Local: `minirex/receipt.py:21-23`, `minirex/pep.py:22-27`.
- Evidência: recibo de `chave-original` executado com proposta `chave-alterada`; ledger registrou a chave alterada.
- Causa: o destino não participa do hash.
- Impacto: destino efetivo diverge do destino autorizado.
- Severidade preliminar: alta.
- Estado: aberto.

## Em validação

| ID | Local | Hipótese | Estado |
|---|---|---|---|
| H-003 | domain.py:16-18 | float/int imprecisão ou truncamento monetário | Não testado |
| H-004 | domain.py:21-29 / pdp.py | zero/negativo não rejeitado | Não testado |
| H-005 | policy.py:7-11 / pdp.py | política ausente/inválida falha aberto | Não testado |
| H-006 | webhook.py:10-13 | token ausente desativa autenticação | Não testado |
| H-007 | pep.py:24-28 | corrida no consumo do recibo | Não testado |
| H-008 | pep.py:11,24-28 | replay após nova instância | Não testado |
| H-009 | ledger.py:17-22 / pep.py:27-28 | timeout pós-efeito permite repetição | Não testado |
| H-010 | pdp.py:5-16 | moeda da proposta diverge da policy | Não testado |

## Observer IAM
A política contém permissões amplas e ações de mutação incompatíveis, em princípio, com o papel somente observador. A análise completa e a policy mínima serão registradas após validação do item Hardcore D. A policy isolada não determina sozinha o acesso efetivo na AWS.
