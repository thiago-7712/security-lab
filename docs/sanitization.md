# Sanitização e privacidade da versão pública

## Objetivo
Manter o repositório útil como demonstração técnica sem expor nomes, identificadores, dados ou arquitetura de qualquer ambiente não público.

## Tratamento aplicado
- O enunciado público foi reescrito para preservar os requisitos técnicos e retirar nomes organizacionais, nomes de pessoas avaliadoras e descrições específicas de produto.
- README, relatório, avisos, exemplos e orientações de perfil foram generalizados.
- A policy IAM pública usa identificadores fictícios, sem região, número de conta ou nome de fila identificável.
- Beneficiários e chaves usados nos testes são sintéticos.
- O código-fonte e as políticas de laboratório não contêm integração com sistemas externos ou credenciais funcionais.
- Nenhum endpoint, domínio, token, chave privada, log real ou dado de cliente deve ser adicionado.

## Histórico Git reconstruído
Em 18/12/2026, a história alcançável pelas branches públicas foi substituída por uma linha curta e sanitizada:
1. Commit raiz com o snapshot do código original e dos testes originais; o enunciado e a policy IAM de exemplo com identificadores específicos foram excluídos dessa raiz.
2. Commit filho com o estado público atual, incluindo a documentação e a policy IAM generalizadas.

Os hashes antigos foram substituídos nas referências de branches públicas. Clones locais anteriores podem manter os objetos antigos: descarte-os e clone o repositório novamente. Não use `git pull` sobre um clone antigo, pois isso pode reintroduzir a história anterior.

## Limites da remoção
A atualização das branches não garante que o GitHub tenha apagado imediatamente todos os objetos antigos. Refs internas de Pull Requests já integrados, caches e objetos não alcançáveis podem permanecer retidos até coleta interna. A integração não permite alterar refs internas do GitHub nem solicitar coleta de objetos. Se uma credencial real for encontrada, revogue/rotacione-a e peça ao suporte do GitHub para remover dados retidos. A reescrita do histórico não substitui a rotação de segredos.

## Verificação
- A branch atual foi revisada para procurar nomes e identificadores específicos do contexto de origem.
- O histórico das branches públicas foi reconstruído.
- O workflow Gitleaks executa com histórico completo (`fetch-depth: 0`) em cada push de `main` e por acionamento manual.
- A primeira execução pós-reescrita está pendente; o resultado será registrado em `docs/gitleaks-report.md`.
- Secret Scanning, Push Protection e alertas do Dependabot devem ser verificados nas configurações nativas do GitHub.

## Declaração
Sanitização reduz a exposição, mas não garante anonimato, remoção imediata de todo objeto interno do provedor nem autorização de terceiros para publicação. O mantenedor continua responsável por confirmar a permissão para publicar o conteúdo.
