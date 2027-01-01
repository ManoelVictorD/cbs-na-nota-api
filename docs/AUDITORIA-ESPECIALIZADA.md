# Auditoria especializada do CBS Na Nota API

Vereditos de 31/12/2026 sobre a arvore publicada: API FastAPI em
src/cbs_na_nota_api, demo estatica em demo/, testes em tests/ e gates
no CI. Cada linha traz a disciplina e a evidencia conferida.

- AUD-01 PASSA design e personalidade: ficha de papel pautado com carimbo de veredito em demo/styles.css, identidade propria de documento fiscal conferida contra a demo, sem gemeo generico de dashboard.
- AUD-02 PASSA layout visual: screenshot desktop, tablet e mobile da demo olhado na rubrica do scripts/qa_visual.py, sem overflow, sem sobreposicao e sem corte do veredito nos 3 viewports.
- AUD-03 PASSA UX e navegacao: percurso exercitado de preencher regime, documento e data e ler o veredito, foco visivel em demo/styles.css, estados de erro e de resultado nomeados, botoes com alvo de 56px.
- AUD-04 PASSA acessibilidade e performance: axe sem critical ou serious no job visual, contraste do carimbo verde sobre papel conferido, budget de performance em scripts/perf_budget.py e CLS da ficha sem fonte externa.
- AUD-05 PASSA front-end codigo e console: console silencioso provado por scripts/console_check.py, demo/app.js sem innerHTML com dado de fora, estado unico do formulario e lint de design em scripts/design-lint.mjs.
- AUD-06 PASSA back-end, API e seguranca: validacao no servidor com contrato Pydantic fechado, erro 422 generico, faixa de valor e data no calendario em core/validacao.py, CodeQL e Semgrep no CI, nenhum XML guardado.
- AUD-07 PASSA full-stack e contratos: ponta a ponta do formulario da demo ao POST /v1/validar e a CLI, contrato OpenAPI em /docs, E2E de fluxo principal e de entrada invalida em tests/test_api_cli.py.
- AUD-08 PASSA arsenal aplicado: referencia FastAPI sustentou OpenAPI automatico, referencia de gateway sustentou contrato fechado na borda e referencia de analise estatica sustentou ruff e mypy como gate, cadeia registrada em docs/ESPECIALISTAS.md.
- AUD-09 PASSA cetico independente: segunda verificacao tentou refutar cada PASSA relendo diff, workflows e testes; a refutacao achou a frase errada do uptime e o cache .mypy_cache versionado, ambos corrigidos nesta passada com teste e evidencia.
