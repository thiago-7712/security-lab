# Hardening do repositório GitHub

> Procedimento administrativo. Este arquivo não ativa sozinho regras remotas.

## Proteger a branch main
Em **Settings → Rules → Rulesets → New branch ruleset**:
- Nome: `protect-main`.
- Enforcement: `Active`.
- Target: branch `main`.
- Bypass: vazio, salvo exceção documentada.

Ativar:
- Require a pull request before merging.
- Require status checks to pass.
- Require conversation resolution.
- Require linear history.
- Block force pushes.
- Block deletions.

Para um mantenedor individual, não exija aprovação obrigatória de outra pessoa até haver revisor disponível.

## Status checks
Após os workflows executarem, selecionar os checks exatos publicados pelo GitHub:
- `CI / pytest (3.12)`
- `CI / pytest (3.13)`
- `CI / pytest (3.14)`
- `Dependency Audit / pip-audit`
- `CodeQL / Analyze Python`

Durante a Fase 1, a CI roda os sete testes originais porque o teste adversarial de SEC-001 ainda reproduz uma falha. Após a Fase 2, alterar a CI para executar `python -m pytest -q`.

## Actions e segredos
- Usar `GITHUB_TOKEN` com `contents: read` nos workflows de validação.
- Fixar Actions por SHA completo.
- Usar `persist-credentials: false` quando não houver push.
- Não usar `pull_request_target` para executar código não confiável.
- Ativar Dependabot alerts/security updates e secret scanning/push protection quando disponíveis.
- Nunca commitar tokens, chaves privadas, credenciais cloud ou dados reais.

## Limite
Rulesets e proteção de branch exigem configuração administrativa no GitHub. Só declarar a proteção ativa após verificar a configuração remota.

## Scanners adicionais
- CodeQL analisa padrões de vulnerabilidade no código Python.
- Secret scanning e push protection devem ser ativados nas configurações de segurança do repositório, quando disponíveis.
- Um scanner de segredos no histórico ainda é necessário; CodeQL não substitui essa verificação.

## Workflows complementares

- **Dependency Review**: executa em pull requests e bloqueia alterações que introduzam dependências com severidade moderada ou superior. Requer o Dependency Graph habilitado no repositório.
- **Code Quality**: executa Ruff com regras essenciais de erros e problemas prováveis (E4, E7, E9, F) e publica no log o relatório de cobertura dos sete testes originais. A cobertura é informativa, sem percentual mínimo, enquanto a suíte adversarial ainda está em evolução.
- **Gitleaks History Audit**: workflow manual (workflow_dispatch) que clona o histórico completo. Execute somente depois da decisão e conclusão da reescrita do histórico público. Até lá, o histórico antigo ainda contém versões pré-sanitização; não interprete um resultado de scan como autorização para manter esse histórico.

## Configurações nativas que não são workflows

Em **Settings → Code security and analysis**, habilitar, quando disponíveis:
- Dependency graph.
- Dependabot alerts e Dependabot security updates.
- Secret scanning.
- Push protection.

Esses controles são configurações do GitHub e não podem ser ativados por um arquivo YAML de Actions. Confirme o estado na interface após habilitar.