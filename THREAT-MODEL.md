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

- **Canary token (A49) plantado em 31/12/2026:** URL - https://canarytokens.com/feedback/terms/a0e626ifnmg9hngolfxpwhzzt/payments.jsfeedback/terms/a0e626ifnmg9hngolfxpwhzzt/payments.js

## Fora de escopo

Nao classifica produto, nao emite nota e nao substitui orientacao fiscal.
