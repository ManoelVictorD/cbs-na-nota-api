# Runbook de operacao do CBS Na Nota API

Operacao da demo estatica no Pages e da API FastAPI que valida CBS e
IBS na nota. Quem opera usa este roteiro sem precisar ler o codigo
inteiro: cada secao diz o sinal, o comando e o criterio de pronto.

## Subida e publicacao

A demo sobe sozinha a cada push no main pelo workflow pages.yml, que
publica a pasta demo/. A API sobe local com
`uvicorn cbs_na_nota_api.app:app --host 127.0.0.1 --port 8000` apos
`pip install -e .`. Antes de publicar mudanca de regra, rodar
`python scripts/frescor_check.py` e `python -m pytest -q`; publicacao
com teste vermelho nao sobe, corrige-se na mesma passada.

## Saude e sinais

Saude da demo e o workflow Uptime da demo de hora em hora conferindo
o titulo e o security.txt; saude da API e `GET /health` devolvendo ok
e frescor_vencido falso. O SLO de 99.5% e o error budget vivem em
docs/SLO.md. Issue de uptime aberta e o alerta principal; CI vermelho
no HEAD e o segundo sinal, nunca ignorado por ser so documentacao.

## Diagnostico de incidente

Titulo da demo sumiu: comparar demo/index.html com a frase que o
uptime procura e com o marcador de scripts/drill_rollback.py, os tres
precisam dizer o mesmo. Veredito estranho: reproduzir com o corpo
exato no POST /v1/validar e conferir regime, documento e data contra
core/validacao.py. Regra vencida: scripts/frescor_check.py nomeia a
fonte e a validade em core/dados.py. Erro 422 em massa: contrato de
entrada mudou, conferir o modelo em app.py contra quem chama.

## Rollback

Voltar a versao anterior e reverter o commit defeituoso com commit
novo de reversao, esperar o Pages republicar demo/ e conferir com
`curl -fsS https://manoelvictord.github.io/cbs-na-nota-api/`. O
procedimento completo, com drill exercitado e RTO medido, esta em
docs/ROLLBACK.md e roda em `python scripts/drill_rollback.py`.

## Escalacao e contatos

Mantenedor unico: Manoel Victor Duarte, pelo repositorio
ManoelVictorD/cbs-na-nota-api. Relato de seguranca pelo canal privado
descrito em SECURITY.md, nunca em issue publica com dado fiscal.
Incidente de regra fiscal errada escala na hora para o mantenedor com
o corpo de entrada que reproduz, a fonte esperada e a data; correcao
de regra sem fonte datada nao entra. Postmortem curto no CHANGELOG
com causa e trava nova quando o defeito puder repetir.
