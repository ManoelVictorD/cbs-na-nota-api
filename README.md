# CBS Na Nota API

API livre que valida CBS e IBS no documento emitido: regime, documento, data e campos presentes entram, sai o veredito campo a campo com fundamento, fonte e data, distinguindo obrigatorio, preparar e nao se aplica, sem guardar XML.

**Demo:** https://manoelvictord.github.io/cbs-na-nota-api/
**Repositorio:** https://github.com/ManoelVictorD/cbs-na-nota-api

## A dor

Cerca de 72 mil empresas tinham indicios de ausencia ou preenchimento parcial de CBS e IBS nas notas ate 15/11/2026. Em 01/01/2027 a NFS-e do Simples passa a informar IBS e CBS, e a nota parcial de hoje vira irregularidade na virada, com data diferente por regime e tipo de nota.

## Uso

```bash
pip install -e .
uvicorn cbs_na_nota_api.app:app --host 127.0.0.1 --port 8000
curl -X POST http://127.0.0.1:8000/v1/validar -H 'content-type: application/json' -d '{"regime":"simples","documento":"nfse","data_emissao":"2027-01-10","cbs_presente":false,"ibs_presente":false}'
echo '{"regime":"simples","documento":"nfse","data_emissao":"2027-01-10","cbs_presente":true,"ibs_presente":true,"valor_cbs":10.4,"valor_ibs":0.1}' | cbs-na-nota-api
```

Endpoints: `GET /health`, `GET /v1/fontes`, `GET /v1/metodologia`, `POST /v1/validar`, `GET /v1/validar`. OpenAPI em `/docs`.

## Recorte e limites

Valida presenca e coerencia dos campos informados por quem chama. Nao guarda XML, nao classifica produto nem NCM e nao substitui orientacao fiscal nem a conferencia no emissor. MEI aparece como nao se aplica neste recorte, com confirmacao no municipio.

## Fontes e datas

- NFS-e do Simples informa IBS e CBS em 01/01/2027, configuracao ate 31/12/2026, guias de 14 a 21/12/2026 com base nos Atos Conjuntos RFB/CGIBS numero 4/2026 e numero 7/2026.
- Cerca de 72 mil empresas com indicios de destaque ausente ou parcial ate 15/11/2026.
- Destaque obrigatorio em NF-e 55 e NFC-e 65 do regime regular desde 03/08/2026.

Frescor: conferido em 2026-12-31, valido ate 2027-01-31, com gate que falha ao vencer.

## Seguranca

- Sem guardar documento, corpo com contrato fechado, erro generico de entrada.
- **Canary token (A49) plantado em 31/12/2026:** URL - https://canarytokens.com/terms/a0e626ifnmg9hngolfxpwhzzt/payments.js
- Detalhes em [THREAT-MODEL.md](THREAT-MODEL.md).

## Licenca

MIT.

## Testes e operacao

Matriz de testes A65 em docs/MATRIZ-TESTES.md, catalogo de ameacas
A57 a A64 em THREAT-MODEL.md, operacao em docs/RUNBOOK.md, alvo de
disponibilidade em docs/SLO.md e volta de versao em docs/ROLLBACK.md.
