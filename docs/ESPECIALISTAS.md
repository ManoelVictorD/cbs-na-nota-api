# Especialistas - CBS Na Nota API

Validacao de CBS e IBS no documento por regime, documento e data, com fundamento, fonte e frescor ate 2027-01-31. Recorte, limites e uso no README. Ameacas em THREAT-MODEL.md.

## Arsenal aplicado (referencia, decisao, evidencia)

Arsenal de 851 referencias, incluindo a varredura de 31/12/2026 e a fila A108. Referencia pertinente sem aplicacao reprova.

| Referencia estudada | Decisao sustentada | Evidencia no produto |
|---|---|---|
| fastapi/fastapi (arsenal, APIs) | API Python com validacao por type hints e OpenAPI automatico | src/cbs_na_nota_api/app.py e /docs |
| apache/apisix (A108, 31/12) | contrato de entrada fechado e erro generico na borda | modelos Pydantic e handler de erro em app.py |
| phpstan/phpstan (A108, 31/12) | analise estatica como gate, nao como enfeite | ruff e mypy no CI, scripts de contrato e mutacao |
