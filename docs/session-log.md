# Registro de sessões e alterações

## 18/12/2026 — Hardening e revisão do PR de workflows
- Revisado PR #3: https://github.com/thiago-7712/security-lab/pull/3.
- Confirmados sucessos de CI em Python 3.12, 3.13 e 3.14; pip-audit; CodeQL; Ruff; cobertura baseline.
- Dependency Review falhou com HTTP 403 ao consultar a API do Dependency Graph. Sem conclusão sobre vulnerabilidades de dependências.
- Encontrado ruleset `protect-main` ativo, mas a configuração retornada não lista refs incluídas nem checks obrigatórios; a consulta de branch informou `protected: false`.
- Secret Scanning, Push Protection, Dependabot alerts/security updates não puderam ser confirmados pela integração.
- Gitleaks não executado: histórico contém versões antigas pré-sanitização.
- Reescrita do histórico não executada: integração sem operação para criar commit raiz sem pai.
- Atualizados README, RELATORIO e docs/github-hardening; criado este registro e o estado canônico em docs/project-status.md.
- O PR permaneceu aberto porque Dependency Review ainda está vermelho e a regra de checks obrigatórios não foi comprovada.

## Convenções
Cada entrada deve registrar data, escopo, comandos/testes ou checks observados, arquivos alterados, resultados, limitações e próximos passos. Não registrar segredos nem dados internos.
