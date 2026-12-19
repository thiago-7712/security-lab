# Resultado do Gitleaks — histórico público

**Última atualização:** 18/12/2026
**Workflow:** Gitleaks History Audit

## Execução mais recente

- Execução: https://github.com/thiago-7712/security-lab/actions/runs/50417387825
- Branch: `main`
- Commit examinado: merge do PR #6 na branch `main`.

| Métrica | Resultado |
|---|---:|
| Commits examinados | 22 |
| Volume examinado | Aproximadamente 122,63 KB |
| Achados de segredo | **0** |
| Conclusão do job | Sucesso |

O workflow usou checkout completo (`fetch-depth: 0`), Gitleaks v8.24.3 em modo Git e redaction. O relatório detalhado foi usado apenas para calcular a contagem agregada e apagado durante o próprio job. Nenhum valor correspondente foi publicado nos logs ou em artefatos.

## Histórico de execuções válidas

| Execução | Commits | Volume | Achados | Resultado |
|---|---:|---:|---:|---|
| https://github.com/thiago-7712/security-lab/actions/runs/50416252571 | 6 | ~76,32 KB | 0 | Sucesso |
| https://github.com/thiago-7712/security-lab/actions/runs/50416998637 | 20 | ~114,84 KB | 0 | Sucesso |
| https://github.com/thiago-7712/security-lab/actions/runs/50417387825 | 22 | ~122,63 KB | 0 | Sucesso |

## Interpretação

As três execuções válidas não identificaram padrões de segredos no histórico e nas refs que foram baixados pelo workflow. Tentativas anteriores falharam antes de concluir e não foram consideradas scans válidos.

Gitleaks é um scanner de segredos. Ele não identifica necessariamente nomes de organizações, nomes de produtos, contatos, arquitetura confidencial ou autorização para publicar um documento.

## Limitações

- O GitHub pode manter refs internas de Pull Requests já integrados, caches e objetos não alcançáveis por branches públicas.
- Clones antigos podem conservar o histórico anterior; descarte-os e clone novamente o repositório.
- A integração não permite apagar refs internas do provedor nem solicitar coleta de objetos.
- Se uma credencial real for descoberta em outra fonte, revogue/rotacione-a. Reescrever o histórico não substitui rotação de segredos.

O resultado não deve ser interpretado como garantia de anonimato ou como aprovação para publicar material de terceiros.
