# Desafio técnico — Execution Authority Security Lab

> Versão pública sanitizada. Identificadores organizacionais, nomes de produtos, contatos, contas e recursos específicos foram removidos ou generalizados.

## Objetivo

Avaliar uma implementação didática e reduzida de uma arquitetura de autoridade de execução. Um agente de IA pode propor uma ação, mas a autorização e a execução devem permanecer sob controles determinísticos e verificáveis.

O laboratório separa:

1. **Proposta:** um componente transforma entrada não confiável em uma proposta estruturada.
2. **Decisão (PDP):** um motor determinístico compara a proposta com uma política versionada e decide `ALLOW`, `DENY` ou `ESCALATE`.
3. **Recibo:** a decisão é representada por um recibo assinado, vinculado à ação autorizada e com prazo de validade.
4. **Execução (PEP):** o ponto de execução valida o recibo, o prazo, o vínculo da ação e o uso único.
5. **Conciliação:** eventos do provedor simulado atualizam o estado de conciliação.

Os estados de **autorização**, **execução** e **evidência** são independentes. Valores monetários são representados em centavos inteiros. O ledger é simulado e não movimenta dinheiro real.

## Fase 1 — Reconhecimento

1. Leia todo o código e os arquivos de política.
2. Escreva um modelo de ameaças curto, com ativos, atores e fronteiras de confiança.
3. Liste pelo menos seis problemas de segurança. Para cada um, informe:
   - arquivo e linha;
   - cenário concreto;
   - severidade (alta, média ou baixa) e justificativa.

## Fase 2 — Prova e correção

1. Para cada problema, escreva um teste pytest que demonstre o comportamento vulnerável. Coloque os testes em `tests/test_ataques.py`.
2. Corrija pelo menos quatro problemas. São obrigatórios:
   - validação de valores monetários;
   - verificação da assinatura do recibo.
3. Após a correção, os testes de ataque devem demonstrar que os ataques são bloqueados. Os sete testes originais devem continuar passando.
4. Não remova nem enfraqueça testes para obter aprovação.

## Fase 3 — Desafios avançados

Escolha pelo menos três dos quatro tópicos:

- **A. Concorrência:** teste com threads se o mesmo recibo pode gerar mais de um efeito. Corrija o problema e explique a diferença entre processo único e múltiplas instâncias.
- **B. Entrada não confiável e IA:** demonstre como instruções maliciosas em um documento podem influenciar uma proposta. Corrija na fronteira de confiança adequada, sem depender apenas de instruções ao modelo.
- **C. Falha após o efeito:** simule um provedor que recebe a operação, mas não responde a tempo. Teste a repetição e proponha comportamento correto preservando os estados independentes.
- **D. Observer e menor privilégio:** analise a política IAM de exemplo, identifique permissões excessivas, proponha uma política mínima e descreva como provar que o Observer não interfere no sistema observado.

Finalize com um ADR em `docs/ADR-001.md`, registrando contexto, decisão, alternativas descartadas e consequências.

## Entrega técnica

O repositório público deve conter:

- `README.md` com visão geral, execução, estado atual e resultados.
- `RELATORIO.md` com modelo de ameaças, achados, estado das correções e saída dos testes.
- Testes adversariais em `tests/test_ataques.py`.
- ADR em `docs/ADR-001.md`.
- Histórico de commits pequenos, claros e coerentes.
- Workflow de CI que execute a suíte completa após as correções.

A apresentação técnica deve explicar os achados, as evidências, as decisões e os riscos residuais. O autor deve conseguir explicar cada linha entregue.

## Regras de segurança

- Execute tudo localmente, em ambiente controlado.
- Não teste sistemas, domínios, APIs ou contas reais.
- Não utilize dados reais, credenciais, tokens ou chaves privadas.
- Diferencie fatos, hipóteses, falsos positivos e itens não testados.
- Se algo não puder ser concluído, registre o limite e o próximo passo. Não declare uma correção sem evidência reproduzível.

## Sanitização desta cópia pública

Esta versão não contém nomes de organizações, avaliadores, produtos internos, contas reais, endpoints, domínios ou identificadores operacionais. A política IAM em `infra/` usa identificadores fictícios. Consulte [docs/sanitization.md](docs/sanitization.md).
