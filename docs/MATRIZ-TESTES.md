# Matriz de testes A65 do CBS Na Nota API

Cada camada tem ferramenta real e comando; camada sem superficie neste
produto entra como N/A nomeado, nunca como lacuna silenciosa. A API
valida CBS e IBS por regime, documento e data, sem guardar XML, e a
demo estatica em demo/ mostra o mesmo veredito no navegador.

| Camada | O que prova aqui | Comando ou gate |
|---|---|---|
| Unidade do nucleo | Obrigacao por regime, documento e data, campo a campo | `python -m pytest tests/test_validacao.py -q` |
| Contrato HTTP e CLI | GET /health, /v1/fontes, /v1/metodologia, POST e GET /v1/validar, CLI por arquivo | `python -m pytest tests/test_api_cli.py -q` |
| Metamorfico | Acrescentar campo presente com valor nunca piora o veredito, em todas as combinacoes de regime, documento e data | `python -m pytest tests/test_metamorfico.py -q` |
| Falha de rede | Proxy local equivalente ao toxiproxy injeta latencia e corte; cliente com timeout e retry limitado degrada com erro visivel e volta quando o corte sai | `python -m pytest tests/test_falha_rede.py -q` |
| Fuzz | Parser de entrada com corpus e seed fixo nao quebra nem vaza detalhe | `python fuzz/fuzz_target.py` |
| Mutacao dirigida | Trocar a data da virada ou o regime quebra teste nomeado | `python scripts/mutation_check.py` |
| Cobertura | Cobertura de ramo do pacote src com piso de 90 por cento | `coverage run -m pytest -q && coverage report` |
| Performance | Orcamento de tempo da validacao e da demo medido | `python scripts/perf_budget.py` e tests/carga.k6.js |
| Frescor da regra | Fonte vencida reprova antes de virar veredito errado | `python scripts/frescor_check.py` |
| Contrato de dados | Fontes com data e validade coerentes em core/dados.py | `python scripts/contrato_dados.py` |
| QA visual, axe e console | Demo em 3 viewports, axe sem critical ou serious, console silencioso | `python scripts/qa_visual.py` e `python scripts/console_check.py` |
| Lint, tipos e design | Ruff, mypy e tokens da demo | `ruff check .`, `mypy src`, `node scripts/design-lint.mjs` |
| SAST e segredos | CodeQL, Semgrep ERROR, Gitleaks e TruffleHog | jobs do CI e .github/workflows/secret-scan.yml |
| Dependencias e SBOM | pip-audit nas versoes fixadas e SBOM CycloneDX | job dependencias e job sbom do CI |
| DAST | ZAP baseline contra a demo publicada | .github/workflows/zap.yml |
| Uptime e rollback | Health-check horario do Pages e drill de rollback com RTO medido | .github/workflows/uptime.yml e `python scripts/drill_rollback.py` |
| Mobile, desktop, IoT e firmware | N/A superficie: nao ha app instalado nem embarcado, so API local e pagina estatica | revisitar se surgir app |
| Banco de dados e migracao | N/A superficie: nenhum dado e guardado, regra vive em codigo versionado | revisitar se surgir persistencia |
