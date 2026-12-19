# Execution Authority Security Lab

**Status:** Fase 1 concluída documentalmente; Fase 2 pendente · **Progresso estimado:** 31% · **Escopo:** laboratório local · **Linguagem:** Python

> Avaliação de segurança de uma arquitetura didática de autoridade de execução: modelagem de ameaças, testes adversariais, recibos assinados, validação monetária, prevenção de replay, concorrência, conciliação e menor privilégio.

## Visão geral

Este laboratório demonstra a separação entre **propor**, **autorizar** e **executar** uma ação. Um componente de IA pode produzir uma proposta, mas não deve conceder autoridade. Uma decisão determinística baseada em política é representada por um recibo, que deve ser validado pelo ponto de execução antes de qualquer efeito.

O repositório registra uma análise educacional e independente de uma implementação sintética. O escopo é exclusivamente local: o ledger é simulado e não movimenta dinheiro real. O projeto não é uma auditoria de sistemas de produção nem descreve arquitetura, serviços ou controles de qualquer organização.

## Estado atual — 18/12/2026

| Atividade | Situação |
|---|---|
| Leitura dos módulos e políticas | Concluída |
| Modelo de ameaças | Concluído documentalmente; cenários ainda precisam de testes |
| SEC-001 — chave pública do recibo não ancorada | Reproduzido |
| SEC-002 — chave Pix fora do hash da ação | Reproduzido |
| Demais hipóteses | Em validação |
| Correções da Fase 2 | Ainda não iniciadas |
| Workflows complementares | Integrados à `main` |
| Atualizações Dependabot | PRs #1 e #2 integrados após checks aprovados |
| Sanitização do histórico público | Branches públicas reconstruídas |
| Gitleaks — histórico completo | 39 commits analisados; 0 achados |
| Proteção da branch principal | Ativa; `main` protegida, mas sem checks obrigatórios configurados |

### Evidências reproduzidas

1. Um recibo originalmente `DENY` foi alterado para `ALLOW`, assinado com uma chave Ed25519 controlada pelo atacante e aceito por `verify()`. A falha está no vínculo de confiança da chave, não no algoritmo Ed25519.
2. Um recibo emitido para `chave-original` foi aceito pelo PEP com uma proposta contendo `chave-alterada`; o ledger registrou a chave alterada. O hash da ação não inclui `pix_key`, embora o PEP use esse campo na execução.

Detalhes: [registro de achados](docs/findings.md) e [relatório](RELATORIO.md).

## Arquitetura

```mermaid
flowchart TD
  A["Entrada não confiável"] --> B["Proposer"]
  B --> C["PDP + policy.json"]
  C --> D["Receipt assinado"]
  D --> E["PEP"]
  E --> F["SandboxLedger"]
  F --> G["Webhook / conciliação"]
  H["Observer"] -.-> I["Eventos e evidências"]
```

Autorização, execução e evidência são estados independentes. Um timeout após o efeito não prova que a operação deixou de ocorrer. Veja [arquitetura e invariantes](docs/architecture.md).

## Escopo, privacidade e ética

- Somente código e dados sintéticos locais.
- Nenhum teste contra sistemas, APIs, contas ou infraestrutura real.
- Identificadores de recursos, contas e nomes específicos foram generalizados na versão pública.
- Não adicionar segredos, chaves privadas, tokens ou dados pessoais ao repositório.
- Achados só são promovidos a confirmados após evidência reproduzível.
- O conteúdo não deve ser interpretado como descrição de implementação de produção.

Consulte [SECURITY.md](SECURITY.md), [NOTICE.md](NOTICE.md) e [política de sanitização](docs/sanitization.md).

## Como executar

Requisitos: Python 3.12+.

Linux / Kali / WSL:
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Windows PowerShell:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Durante a Fase 1, o teste adversarial de SEC-001 deve falhar enquanto a vulnerabilidade existir. Para executar a baseline original:
```bash
python -m pytest -q tests/test_fluxo_feliz.py
```

Para reproduzir também o ataque:
```bash
python -m pytest -q
```

Estado observado na baseline inicial: 7 testes originais aprovados e 1 teste adversarial falhando intencionalmente. Isso não é aprovação de segurança. Após as correções da Fase 2, a CI deverá executar a suíte completa sem exclusões.

## Estrutura

- `minirex/` — pacote didático fornecido no starter code.
- `tests/` — testes originais e adversariais.
- `infra/` — política IAM de exemplo sanitizada.
- `docs/` — arquitetura, ameaças, achados e hardening do GitHub.
- `RELATORIO.md` — registro de evidências, severidade e estado das correções.
- `DESAFIO.md` — resumo público sanitizado dos requisitos técnicos.

## Automação e governança

- GitHub Actions CI: baseline dos sete testes originais durante a Fase 1, em Python 3.12, 3.13 e 3.14.
- Dependency Audit: `pip-audit` em pull requests, pushes na `main`, agenda semanal e execução manual.
- GitHub CodeQL: análise estática de segurança para Python.
- Code Quality: Ruff e cobertura informativa da baseline.
- Gitleaks History Audit: executa em cada push para `main` e também manualmente. A validação pós-PR #8 analisou 39 commits/refs alcançáveis (aprox. 197,20 KB) e encontrou 0 segredos; veja docs/gitleaks-report.md.
- Dependabot: atualizações semanais; PRs #1 (`cryptography`) e #2 (`pytest`) foram integrados após CI, auditoria de dependências, qualidade e CodeQL aprovados.
- A Dependency Review Action foi testada, mas removida após HTTP 403 na API Dependency Graph; `pip-audit` continua como controle de dependências em pull requests.

Os PRs #4 a #7 consolidaram correções e registros de hardening/documentação; a execução Gitleaks mais recente analisou 39 commits e encontrou 0 achados. O ruleset `protect-main` está ativo e o GitHub confirma `main` como protegida; a lista de checks obrigatórios ainda está vazia. O histórico público das branches foi reconstruído; clones antigos devem ser descartados e recriados. Consulte [estado completo](docs/project-status.md), [resultado do Gitleaks](docs/gitleaks-report.md), [sanitização](docs/sanitization.md) e [hardening do GitHub](docs/github-hardening.md).

## Progresso e roadmap

**Estimativa atual: 31%** (estimativa de andamento, não previsão de nota).

- [x] Ler módulos Python, testes e políticas relevantes.
- [x] Documentar ativos, atores e fronteiras de confiança.
- [x] Identificar SEC-001/SEC-002 e catalogar hipóteses H-003 a H-010.
- [ ] Criar testes pytest permanentes para todos os achados/candidatos.
- [ ] Corrigir pelo menos quatro problemas, incluindo assinatura confiável e validação monetária.
- [ ] Manter os sete testes originais e fazer toda a suíte passar após as correções.
- [ ] Implementar pelo menos três dos quatro desafios avançados.
- [ ] Criar `docs/ADR-001.md`, relatório final, apresentação e mnemônica de revisão.

A CI atual executa somente os sete testes originais; o teste adversarial SEC-001 ainda falha intencionalmente e SEC-002 ainda não tem teste pytest permanente.

## English summary

An educational, local-only security assessment of a synthetic execution-authority architecture. The project explores threat modeling, adversarial tests, signed authorization receipts, monetary validation, replay resistance, concurrency, ambiguous provider timeouts, webhook reconciliation, and IAM least privilege. Two issues have been reproduced; fixes and remaining tests are still in progress.

**Maintainer:** Thiago · **Status:** Educational security lab — work in progress.
