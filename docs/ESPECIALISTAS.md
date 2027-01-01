# Especialistas - CBS Na Nota API

Validacao de CBS e IBS no documento por regime, documento e data, com fundamento, fonte e frescor ate 2027-01-31. Recorte, limites e uso no README. Ameacas em THREAT-MODEL.md.

## Arsenal aplicado (referencia, decisao, evidencia)

Arsenal de 851 referencias, incluindo a varredura de 31/12/2026 e a fila A108. Referencia pertinente sem aplicacao reprova.

| Referencia estudada | Decisao sustentada | Evidencia no produto |
|---|---|---|
| fastapi/fastapi (arsenal, APIs) | API Python com validacao por type hints e OpenAPI automatico | src/cbs_na_nota_api/app.py e /docs |
| apache/apisix (A108, 31/12) | contrato de entrada fechado e erro generico na borda | modelos Pydantic e handler de erro em app.py |
| phpstan/phpstan (A108, 31/12) | analise estatica como gate, nao como enfeite | ruff e mypy no CI, scripts de contrato e mutacao |

## Vereditos por disciplina em 31/12/2026

Referencia, decisao e evidencia por departamento; N/A somente por
superficie inexistente neste produto, nomeada na propria linha.

- ESP-01 Produto PASSA: dor das notas parciais de CBS e IBS nomeada no README com fonte e data, recorte sem guardar XML.
- ESP-02 Arquitetura PASSA: nucleo puro em core/validacao.py e core/dados.py, bordas HTTP e CLI finas em app.py e cli.py.
- ESP-03 UX, UI e design system PASSA: ficha com carimbo, tokens em demo/styles.css e design-lint no CI.
- ESP-04 Front-end PASSA: demo sem framework, console silencioso e estados conferidos por scripts/console_check.py.
- ESP-05 Back-end e API PASSA: FastAPI com contrato fechado, OpenAPI em /docs e erro generico 422.
- ESP-06 Dados e BI PASSA: regra como dado versionado com fonte, data e frescor em core/dados.py, contrato em scripts/contrato_dados.py.
- ESP-07 Mobile N/A superficie: nao ha app movel, a demo responsiva cobre o navegador do celular.
- ESP-08 Desktop N/A superficie: nao ha aplicativo desktop nem Electron neste repositorio.
- ESP-09 IoT e embarcado N/A superficie: nao ha firmware nem aparelho envolvido.
- ESP-10 Cloud, DevOps e SRE PASSA: Pages para a demo, uptime horario, SLO em docs/SLO.md e rollback exercitado em scripts/drill_rollback.py.
- ESP-11 Seguranca ofensiva PASSA: fuzz do parser, ZAP baseline na demo e teste adversario de entrada malformada.
- ESP-12 Defensiva e AppSec PASSA: CodeQL, Semgrep, Gitleaks, TruffleHog, pip-audit e canario A49 nunca acessado.
- ESP-13 Privacidade, LGPD e governanca de IA PASSA: nenhum XML guardado, nenhuma credencial pedida, PRIVACY.md declara o nao tratamento; sem IA no produto.
- ESP-14 QA todas as camadas PASSA: matriz A65 em docs/MATRIZ-TESTES.md sem lacuna aberta, mutacao e cobertura com piso.
- ESP-15 Performance PASSA: orcamento medido em scripts/perf_budget.py e carga em tests/carga.k6.js.
- ESP-16 Acessibilidade PASSA: axe no CI, foco visivel, alvo de toque de 56px e bloco forced-colors na demo.
- ESP-17 Codigo limpo PASSA: ruff e mypy como gate, nucleo pequeno e sem monolito acima do teto.
- ESP-18 Documentacao e DX PASSA: README com uso real por curl e CLI, OpenAPI navegavel e llms.txt descrevendo a API.
- ESP-19 Release e supply chain PASSA: versoes fixadas com hash, SBOM CycloneDX, actions por SHA e actions.lock.
- ESP-20 Observabilidade e incidente PASSA: uptime abre issue ao cair, runbook em docs/RUNBOOK.md e drill com RTO medido.
- ESP-21 Dados, ML e IA N/A superficie: nao ha modelo nem treinamento, a regra e deterministica e auditavel.
