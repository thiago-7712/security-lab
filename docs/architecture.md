# Arquitetura do laboratório de autoridade de execução

## Objetivo
Demonstrar a separação entre proposta, decisão, execução e conciliação em um fluxo com efeito financeiro simulado.

## Componentes

| Componente | Responsabilidade |
|---|---|
| Proposer | Converte saída do modelo em proposta |
| PDP | Avalia a proposta contra política determinística |
| Receipt | Representa a decisão em recibo assinado |
| PEP | Valida recibo, validade, vínculo da ação e replay |
| SandboxLedger | Simula envio Pix e timeout do provedor |
| Webhook | Recebe evento e atualiza conciliação |
| Observer | Papel de observação e gravação de evidências |

## Fluxo
```mermaid
flowchart TD
 A["Modelo / documento não confiável"] --> B["Proposer"]
 B --> C["PDP + policy.json"]
 C --> D["Receipt"]
 D --> E["PEP"]
 E --> F["SandboxLedger"]
 F --> G["Webhook / conciliação"]
 H["Observer"] -.-> I["Eventos e evidências"]
```

## Invariantes avaliados
1. A proposta do modelo não concede autoridade.
2. A decisão é determinística e baseada em política.
3. O recibo deve ser autenticado por chave confiável.
4. O recibo deve vincular todos os atributos relevantes da ação.
5. O PEP rejeita recibo inválido, negado, expirado, incompatível ou reutilizado.
6. Timeout após efeito não significa ausência de execução.
7. A conciliação exige evento autenticado e validado.
8. O Observer não deve possuir permissões para alterar o sistema observado.

## Estados independentes
- **Autorização:** o que foi decidido.
- **Execução:** o efeito que realmente ocorreu.
- **Evidência:** o que é possível demonstrar.

Um timeout pode deixar a execução desconhecida até conciliação. Não se deve reescrever a autorização para resolver essa ambiguidade.
