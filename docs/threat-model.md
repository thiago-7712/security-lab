# Modelo de ameaças — laboratório de autoridade de execução

> Versão preliminar; atualizar ao concluir a Fase 1.

## Ativos
- Integridade da decisão e da política.
- Autenticidade dos recibos e proteção das chaves.
- Beneficiário, chave Pix, valor e moeda.
- Estado de replay/consumo dos recibos.
- Estado de execução no provedor.
- Eventos, logs e evidências.
- Permissões IAM do Observer.

## Atores
- Modelo de linguagem e conteúdo documental malicioso.
- Solicitante que envia proposta manipulada.
- Atacante que altera recibos, repete operações ou envia eventos.
- Chamador de webhook não autenticado.
- Threads/processos concorrentes ou instâncias reiniciadas.
- Identidade de serviço com privilégios excessivos.

## Fronteiras de confiança

| Fronteira | Dado | Controle esperado |
|---|---|---|
| Modelo/documento → Proposer | Texto/JSON | Parse e schema; sem autoridade implícita |
| Proposer → PDP | Proposta | Validação de campos e regras |
| PDP → Receipt | Decisão | Emissor confiável e ação completa |
| Receipt → PEP | Recibo + proposta | Assinatura confiável, prazo, ação e replay |
| PEP → provedor | Comando | Idempotência e estado ambíguo |
| Provedor → Webhook | Evento externo | Autenticação, integridade, schema e deduplicação |
| Observer → infraestrutura | Permissões | Menor privilégio e não interferência |

## Cenários em análise
- Forjar ALLOW substituindo a chave pública.
- Alterar chave Pix sem invalidar hash da ação.
- Fornecer valores negativos, zero ou precisão indevida.
- Forçar fail-open com política ausente/inválida.
- Enviar CONFIRMED sem autenticação.
- Reutilizar recibo em threads/instâncias.
- Repetir após timeout pós-efeito.
- Usar permissões IAM do Observer para alterar/apagar/delegar recursos.

## Critério de evidência
Um cenário só será confirmado com teste local reproduzível ou evidência verificável. Ausência de teste deve ser declarada como limitação, não como prova de segurança.
