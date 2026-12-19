# Modelo de ameaças — laboratório de autoridade de execução

> Versão de trabalho atualizada em 18/12/2026. Escopo local e sintético. Os cenários são hipóteses de abuso até que exista teste reproduzível.

## Objetivo e premissas

O laboratório avalia se uma proposta gerada a partir de entrada não confiável permanece sem autoridade própria, se o PDP toma decisão determinística, se o recibo autentica a decisão e a ação completa, e se o PEP executa a ação autorizada uma única vez.

Premissas:
- O modelo de linguagem e o conteúdo documental podem ser manipulados.
- O ledger não movimenta dinheiro real.
- A policy IAM é um exemplo estático; nenhuma permissão AWS foi efetivamente exercida.
- Um timeout pode ocorrer depois do efeito, portanto timeout não significa ausência de execução.
- Ausência de teste não é evidência de segurança.

## Ativos a proteger

1. Integridade da decisão (`ALLOW`, `DENY`, `ESCALATE`).
2. Autenticidade dos recibos e proteção da chave de assinatura.
3. Beneficiário, chave Pix, valor e moeda autorizados.
4. Consumo único e estado de replay dos recibos.
5. Estado real do efeito no provedor/ledger.
6. Integridade dos eventos de webhook e do estado de conciliação.
7. Política de autorização, logs e evidências.
8. Isolamento do Observer e menor privilégio IAM.

## Atores e capacidades consideradas

| Ator | Capacidade/risco |
|---|---|
| Modelo de linguagem / documento | Influenciar proposta com instruções ou dados manipulados; não deve possuir autoridade de execução. |
| Solicitante | Enviar proposta com beneficiário, chave, valor ou moeda alterados. |
| Atacante de recibo | Alterar corpo, decisão, assinatura ou chave pública apresentada. |
| Chamador de webhook | Enviar evento falso, incompleto, repetido ou sem autenticação. |
| Execuções concorrentes | Repetir simultaneamente o mesmo recibo em threads ou instâncias. |
| Provedor simulado | Aplicar o efeito e não responder a tempo. |
| Identidade Observer | Usar permissões além das necessárias, caso a policy seja anexada. |

## Fronteiras de confiança

| Fronteira | Dados que atravessam | Controle esperado |
|---|---|---|
| Documento/LLM → Proposer | Texto e JSON não confiáveis | Parsing, schema, validação; nenhuma autoridade implícita |
| Proposer → PDP | Proposta estruturada | Validação de campos, valor, moeda e regras |
| PDP → Receipt | Decisão e ação | Emissor confiável, política versionada e vínculo integral da ação |
| Receipt → PEP | Recibo + proposta | Assinatura ancorada, decisão ALLOW, expiração, hash completo e consumo atômico |
| PEP → provedor | Comando de efeito | Idempotência, timeout explícito e reconciliação |
| Provedor → Webhook | Evento externo | Autenticação obrigatória, schema, integridade e deduplicação |
| Observer → infraestrutura | Permissões e evidências | Menor privilégio, isolamento e capacidade de leitura sem mutação |

## Cenários e controles a validar

| ID | Cenário | Controle esperado | Estado |
|---|---|---|---|
| SEC-001 | Forjar ALLOW substituindo chave pública do recibo | Chave pública confiável/assinatura válida | Reproduzido; aberto |
| SEC-002 | Alterar chave Pix depois da emissão do recibo | Hash da ação inclui todos os campos executados | Reproduzido manualmente; aberto |
| H-003 | Precisão/truncamento monetário | Decimal exato e centavos inteiros | Teste pendente |
| H-004 | Zero, negativo ou proposta inválida | Validação estrita antes do PDP | Teste pendente |
| H-005 | Política ausente/inválida | Falhar fechado (DENY/erro explícito) | Teste pendente |
| H-006 | Webhook sem segredo configurado | Configuração ausente deve impedir aceitação | Teste pendente |
| H-007 | Duas threads consumirem o mesmo recibo | Operação atômica de reserva/consumo | Teste pendente |
| H-008 | Reutilização após nova instância/reinício | Armazenamento compartilhado e durável | Teste pendente |
| H-009 | Repetição após timeout pós-efeito | Idempotência e estado de execução ambíguo | Teste pendente |
| H-010 | Moeda divergente da policy | Comparar moeda explicitamente | Teste pendente |
| OBS-001 | Observer com privilégios de mutação | Policy mínima e prova de não interferência | Análise estática; validar no tópico D |

## Critério de evidência

Classificar cada item como:
- **Confirmado por execução:** teste local reproduz o comportamento.
- **Inspeção estática:** fluxo de código indica risco, ainda sem teste.
- **Corrigido:** mudança implementada e teste correspondente passa.
- **Não testado/inconclusivo:** falta evidência suficiente.

A severidade permanece preliminar até avaliar cenário, impacto, pré-condições e controles compensatórios. Não promover hipótese a confirmado apenas por parecer plausível.
