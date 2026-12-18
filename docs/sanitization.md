# Sanitização e privacidade da versão pública

## Objetivo
Manter o repositório útil como demonstração técnica sem expor nomes, identificadores, dados ou arquitetura de qualquer ambiente não público.

## Tratamento aplicado
- O enunciado foi reescrito para preservar os requisitos técnicos e retirar nomes de organizações, pessoas avaliadoras e descrições de produtos internos.
- A descrição e os documentos de apresentação usam linguagem genérica e deixam claro que o laboratório é sintético.
- A política IAM de exemplo usa ARN fictício: `region`, `account-id` e `example-events-queue`.
- Beneficiários e chaves usados nos testes são dados sintéticos.
- Nenhum endpoint, domínio, token, chave privada, log real ou dado de cliente deve ser adicionado.

## Limite importante: histórico Git
Editar um arquivo na branch atual não apaga suas versões anteriores. O histórico público ainda pode conter versões antigas de `DESAFIO.md`, `README.md` e da política IAM que antecederam esta sanitização.

Antes de divulgar amplamente, é necessário decidir se o histórico público será reescrito para remover essas versões. Isso altera hashes de commits e exige force-push; clones existentes precisarão ser sincronizados novamente. Não execute essa operação sem backup e confirmação explícita.

## Checklist de revisão antes de publicar
- [ ] Revisar todos os arquivos rastreados, inclusive documentação antiga.
- [ ] Revisar histórico Git e branches/tags públicas.
- [ ] Executar scanner de segredos no conteúdo e no histórico.
- [ ] Confirmar que o enunciado público pode ser compartilhado.
- [ ] Confirmar que todos os identificadores de infraestrutura são fictícios.
- [ ] Revalidar sanitização após cada novo commit.

## Declaração
A sanitização é uma medida de redução de exposição, não uma garantia de anonimato nem uma auditoria de autorização para divulgação. O mantenedor continua responsável por confirmar que possui permissão para publicar o conteúdo.
