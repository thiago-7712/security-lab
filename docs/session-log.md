# Registro de sessões e alterações

## 18/12/2026 — Hardening e integração dos workflows
- Revisado PR #3: https://github.com/thiago-7712/security-lab/pull/3.
- CI nos três runtimes Python (3.12, 3.13 e 3.14), pip-audit, CodeQL, Ruff e cobertura baseline passaram no commit do PR antes do merge.
- Dependency Review Action foi testada e falhou com HTTP 403 ao consultar a API do Dependency Graph. A falha não demonstrou vulnerabilidade em dependências.
- A ação Dependency Review foi removida; `dependency-audit.yml` já executa `pip-audit` em pull requests e passou.
- PR #3 foi integrado por squash à `main`; merge commit: `31bbbf6e98ef1ec634d710185fe618780da88268`.
- Workflows publicados em `main`: CI, CodeQL, Dependency Audit, Code Quality e Gitleaks History Audit manual.
- Encontrado ruleset `protect-main` ativo, mas a configuração retornada não lista refs incluídas nem checks obrigatórios; a consulta de branch informou `protected: false`.
- Secret Scanning, Push Protection, Dependabot alerts/security updates não puderam ser confirmados pela integração.
- Gitleaks não executado: histórico contém versões antigas pré-sanitização.
- Reescrita do histórico não executada: integração sem operação para criar commit raiz sem pai.
- Criados/atualizados README, RELATORIO, docs/github-hardening, docs/project-status e este registro.
- Runs de push pós-merge iniciaram para CI, Dependency Audit, Code Quality e CodeQL; conclusão ainda precisa ser verificada.

## Convenções
Cada entrada deve registrar data, escopo, comandos/testes ou checks observados, arquivos alterados, resultados, limitações e próximos passos. Não registrar segredos nem dados internos.