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
3. Commits posteriores contêm somente ajustes de workflow e documentação sanitizados.

Os hashes antigos foram substituídos nas referências de branches públicas. Clones locais anteriores podem manter os objetos antigos: descarte-os e clone o repositório novamente. Não use `git pull` sobre um clone antigo, pois isso pode reintroduzir a história anterior.

## Verificação do conteúdo e do histórico
- A branch atual foi revisada à procura de nomes e identificadores específicos do contexto de origem.
- O histórico alcançável pelas branches públicas foi reconstruído.
- O Gitleaks executou com checkout completo (`fetch-depth: 0`). A execução mais recente examinou 22 commits e aproximadamente 122,63 KB.
- Resultado mais recente: 0 achados de segredo; job concluído com sucesso em 18/12/2026. Evidência: [execução Gitleaks](https://github.com/thiago-7712/security-lab/actions/runs/50417387825) e [relatório agregado](gitleaks-report.md).
- Secret Scanning, Push Protection e alertas do Dependabot ainda precisam ser verificados nas configurações nativas do GitHub.

## Limites da remoção
A atualização das branches não garante que o GitHub tenha apagado imediatamente todos os objetos antigos. Refs internas de Pull Requests já integrados, caches e objetos não alcançáveis podem permanecer retidos até coleta interna. A execução do Gitleaks não examina necessariamente todos esses objetos internos ou clones antigos; ela analisa as refs e o histórico que foram baixados pelo workflow. A integração não permite alterar refs internas do GitHub nem solicitar coleta de objetos. Se uma credencial real for encontrada em outra fonte, revogue/rotacione-a e peça ao suporte do GitHub para remover dados retidos. A reescrita do histórico não substitui a rotação de segredos.

Gitleaks é um scanner de segredos, não uma ferramenta para detectar nomes de organizações, contatos, informação confidencial contextual ou permissões de divulgação. A revisão manual do conteúdo público é complementar e não constitui garantia de anonimato ou autorização de publicação.

## Declaração
Sanitização reduz a exposição, mas não garante anonimato, remoção imediata de todo objeto interno do provedor nem autorização de terceiros para publicação. O mantenedor continua responsável por confirmar a permissão para publicar o conteúdo.

## Metadados de autoria dos commits
A revisão dos objetos Git identificou que os commits criados por operações web da integração usam o endereço de autoria configurado na conta GitHub. Esse valor fica visível nos metadados públicos dos commits, mesmo quando não aparece em arquivos do repositório. O Gitleaks não é um scanner de dados pessoais e não avalia essa exposição.

Para novos commits, habilite **Settings → Emails → Keep my email addresses private** e configure o Git local para usar o endereço `noreply` fornecido pelo GitHub. A documentação oficial informa que commits anteriores continuam associados ao endereço antigo após a alteração da preferência: https://docs.github.com/en/account-and-profile/concepts/email-addresses.

A integração usada nesta revisão não permite definir author/committer customizados na criação de commits; por isso, os metadados históricos não foram reescritos. A alteração desses campos exigiria uma reescrita adicional com uma ferramenta que aceite autor e committer personalizados. Não declarar essa exposição como removida.
