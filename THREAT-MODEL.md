# Modelo de ameacas - CBS Na Nota API

## Superficie

API local e demo estatica. Nenhum XML e guardado, nenhuma credencial e pedida, nenhum dado fiscal sai da maquina de quem chama.

| Ameaca | Prevencao | Deteccao | Teste |
|---|---|---|---|
| Entrada malformada ou gigante | Contrato fechado, faixa de valor, data conferida no calendario | Fuzz com seed fixo | tests e fuzz |
| Veredito forjado por parametro | Regra so no nucleo, fonte e data na resposta | Mutacao dirigida | scripts/mutation_check.py |
| Regra vencida como atual | Frescor com validade e gate diario | Workflow de frescor | scripts/frescor_check.py |
| Dependencia comprometida | Lock de versoes, auditoria, Dependabot, SBOM | CI de seguranca | workflows |
| Copia nao autorizada | Canary token A49 plantado, nunca acessado | Alerta do canario | workflow canary-trava |

- **Canary token (A49) plantado em 31/12/2026:** URL - https://canarytokens.com/terms/a0e626ifnmg9hngolfxpwhzzt/payments.js

## Fora de escopo

Nao classifica produto, nao emite nota e nao substitui orientacao fiscal.

## Catalogo de ameacas A57 a A64 aplicado a esta API

| Item | Leitura para o CBS Na Nota API | Controle e evidencia |
|---|---|---|
| A57 catalogo autoritativo | Matriz viva acima: entrada malformada, veredito forjado, regra vencida, dependencia comprometida e copia nao autorizada | THREAT-MODEL.md revisado a cada mudanca de regra em src/cbs_na_nota_api/core/dados.py |
| A58 ASVS por risco | API sem conta e sem dado guardado: nivel de entrada e de erro generico | Contrato fechado Pydantic em src/cbs_na_nota_api/app.py, handler 422 sem detalhe interno |
| A59 LLM, agente e MCP | Sem IA, sem agente e sem MCP neste produto: superficie inexistente | Nenhuma chamada de modelo no codigo; llms.txt so descreve a API |
| A60 KEV e inventario | Dependencias Python inventariadas e auditadas contra vulnerabilidade conhecida | pip-audit no job dependencias e SBOM CycloneDX no CI |
| A61 SLSA e proveniencia | Release com SBOM e artefato da demo publicado pelo workflow Pages | .github/workflows/release.yml e pages.yml com actions fixadas por SHA |
| A62 cloud, K8s, IoT, mobile, desktop | Sem nuvem operada, sem cluster e sem app instalado: superficie inexistente | API local via uvicorn e demo estatica; Dockerfile apenas empacota o servico local |
| A63 humano, social e insider | Ninguem pede credencial nem XML em nome do projeto; canario detecta copia | Canary token A49 plantado e nunca acessado, workflow canary-trava |
| A64 deteccao e resposta exercitada | Uptime horario da demo, frescor da regra e drill de rollback exercitado | .github/workflows/uptime.yml, scripts/frescor_check.py e scripts/drill_rollback.py |

## Matriz de testes A65

A matriz de testes por camadas esta em docs/MATRIZ-TESTES.md: unidade,
contrato HTTP e CLI, metamorfico, falha de rede com latencia e corte,
fuzz, mutacao, cobertura, performance, QA visual com axe e console,
SAST, segredos, dependencias, SBOM e drill de rollback, cada camada
com comando real no CI ou N/A por superficie inexistente.
