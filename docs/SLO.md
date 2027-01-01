# SLO do CBS Na Nota API

Servico medido: demo estatica publicada no GitHub Pages e API local
que quem chama opera. O alvo abaixo vale para a demo, que e a parte
operada neste repositorio; a API local herda o mesmo criterio de
saude quando publicada por quem a hospeda.

## Alvo

- SLO de disponibilidade da demo: 99.5% das verificacoes horarias do
  workflow Uptime da demo com sucesso numa janela movel de 30 dias.
- Error budget: 0.5% da janela, cerca de 3 verificacoes horarias
  falhas em 30 dias; estourado o orcamento de erro, congela-se
  mudanca nova na demo ate a causa ser corrigida e o uptime voltar.
- SLO de frescor da regra: 100% dos dias com fonte dentro da
  validade declarada em core/dados.py; o gate scripts/frescor_check.py
  reprova o CI ao vencer, antes de qualquer veredito com regra velha.
- Latencia da validacao local: p95 abaixo do orcamento medido em
  scripts/perf_budget.py, rodado a cada push.

## Medicao

O workflow .github/workflows/uptime.yml confere de hora em hora o
titulo da demo e o security.txt, e abre issue de alerta ao falhar.
A contagem de sucessos e falhas dos runs e a fonte do SLO; issue de
uptime aberta conta como consumo do error budget ate fechar com a
demo de volta e o run verde registrado.
