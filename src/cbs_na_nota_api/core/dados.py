"""Fatos, fontes e frescor da validacao CBS e IBS na nota."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

FRESCOR = {"atualizado_em": "2026-12-31", "valido_ate": "2027-01-31"}
FONTES = [
    {
        "regra": "virada-simples",
        "fonte": "NFS-e do Simples passa a informar IBS e CBS em 01/01/2027, "
        "configuracao pronta ate 31/12/2026, guias de 14 a 21/12/2026 com base "
        "nos Atos Conjuntos RFB/CGIBS numero 4/2026 e numero 7/2026",
        "data_fonte": "2026-12-21",
    },
    {
        "regra": "indicios",
        "fonte": "Receita apontou cerca de 72 mil empresas com indicios de ausencia "
        "ou preenchimento parcial de CBS e IBS nas notas ate 15/11/2026",
        "data_fonte": "2026-12-21",
    },
    {
        "regra": "destaque-regular",
        "fonte": "Destaque de CBS e IBS obrigatorio em NF-e 55 e NFC-e 65 do regime "
        "regular desde 03/08/2026, Ato Conjunto RFB/CGIBS numero 4/2026 alterado "
        "pelo numero 7/2026; em 2026 a Sefaz ainda nao rejeita sem os campos",
        "data_fonte": "2026-12-22",
    },
]


def carregar_frescor() -> dict:
    caminho = Path(__file__).resolve().parents[3] / "data" / "frescor.json"
    if caminho.exists():
        return json.loads(caminho.read_text(encoding="utf-8"))
    return dict(FRESCOR)


def frescor_vencido(hoje: date | None = None) -> bool:
    hoje = hoje or date.today()
    return hoje.isoformat() > carregar_frescor()["valido_ate"]
