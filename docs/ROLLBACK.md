# ROLLBACK do CBS Na Nota API

Procedimento para voltar a versao anterior quando uma publicacao da
demo ou da API quebra o veredito, o titulo esperado ou o security.txt.

## Procedimento passo a passo

1. Confirmar a quebra pelo run do workflow Uptime da demo ou pelo
   GET /health da API publicada, anotando o commit defeituoso.
2. Republicar a versao anterior: reverter o commit defeituoso com um
   commit novo de reversao no main, sem reescrever historico, para o
   Pages republicar o artefato anterior de demo/ automaticamente.
3. Se a quebra for so da regra, reverter apenas
   src/cbs_na_nota_api/core/dados.py para a versao anterior conhecida
   boa e rodar `python scripts/frescor_check.py` antes de publicar.
4. Comando de conferencia apos o rollback:
   `curl -fsS https://manoelvictord.github.io/cbs-na-nota-api/` e
   conferir o titulo CBS e IBS estao na nota, mais o security.txt
   respondendo 200.
5. Rodar `python scripts/drill_rollback.py` para provar que o caminho
   de volta segue exercitado, com RTO medido em segundos.
6. Registrar causa, commit revertido e tempo de recuperacao no
   CHANGELOG e fechar a issue de uptime somente com run verde.

Deploy anterior conhecido bom e sempre o ultimo commit com CI verde
e uptime verde; nunca se volta para versao sem esse registro.
