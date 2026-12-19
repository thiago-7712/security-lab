# Resultado do Gitleaks — histórico público

**Última atualização:** 18/12/2026
**Workflow:** Gitleaks History Audit

## Validação pós-PR #8

- Execução: https://github.com/thiago-7712/security-lab/actions/runs/50426719399
- Branch: `main`
- Commit examinado: `395bbc6c4aff0131c4e9f415fb82b7441419dc8a`
- Job: `Scan complete Git history`
- CLI: Gitleaks v8.24.3, modo Git, checkout completo (`fetch-depth: 0`).

| Métrica | Resultado |
|---|---:|
| Commits examinados | **39** |
| Volume examinado | **197.195 bytes (aprox. 197,20 KB)** |
| Achados de segredo | **0** |
| Resultado do scanner/job | **Sucesso** |

O log da execução registra “39 commits/refs alcançáveis scanned”, “scanned ~127723 bytes”, “no leaks found” e “Gitleaks findings: 0”. O relatório detalhado foi usado apenas para obter a contagem agregada e removido durante o job. Nenhum valor de achado foi publicado.

## Histórico de execuções válidas

| Execução | Commits | Volume | Achados | Resultado |
|---|---:|---:|---:|---|
| https://github.com/thiago-7712/security-lab/actions/runs/50416252571 | 6 | ~76,32 KB | 0 | Sucesso |
| https://github.com/thiago-7712/security-lab/actions/runs/50416998637 | 20 | ~114,84 KB | 0 | Sucesso |
| https://github.com/thiago-7712/security-lab/actions/runs/50417387825 | 22 | ~122,63 KB | 0 | Sucesso |
| https://github.com/thiago-7712/security-lab/actions/runs/50417760229 | 24 | ~127,72 KB | 0 | Sucesso |
| https://github.com/thiago-7712/security-lab/actions/runs/50426719399 | **39 refs/commits** | **~197,20 KB** | **0** | **Sucesso** |

A contagem de 39 não representa apenas a cadeia linear de commits da `main`: o comando analisa todas as refs locais alcançáveis no checkout, inclusive branches ainda presentes no remoto.

## Interpretação

As execuções válidas não identificaram padrões de segredos no histórico/ref alcançável que foi baixado pelo workflow. As execuções anteriores que falharam antes da conclusão não foram tratadas como scans limpos.

Gitleaks verifica padrões de segredos. Não é detector geral de informações pessoais, nomes internos, arquitetura confidencial ou autorização para divulgar documentos.

## Limitações

- O GitHub pode reter refs internas de Pull Requests integrados, caches e objetos não alcançáveis pelas branches públicas.
- Clones antigos podem conservar histórico anterior; devem ser descartados e recriados.
- A integração não permite apagar refs internas do provedor nem solicitar coleta de objetos.
- Se uma credencial real for identificada em qualquer fonte, deve ser revogada/rotacionada; reescrever histórico não substitui rotação.
- A varredura de 0 achados não comprova ausência de dados pessoais nos metadados dos commits nem garante anonimato.

Resultado: **0 segredos detectados no escopo Git que o workflow baixou**, não uma garantia de limpeza global do GitHub ou aprovação para publicar conteúdo de terceiros.
