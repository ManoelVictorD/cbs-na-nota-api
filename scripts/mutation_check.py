#!/usr/bin/env python3
"""Mutacao dirigida: vereditos que nao podem inverter sem reprovar."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from cbs_na_nota_api.core.validacao import consultar  # noqa: E402

base = {
    "regime": "simples",
    "documento": "nfse",
    "data_emissao": "2027-01-10",
    "cbs_presente": False,
    "ibs_presente": False,
}
assert consultar(base)["veredito"] == "irregular"
assert (
    consultar({**base, "cbs_presente": True, "ibs_presente": True, "valor_cbs": 1, "valor_ibs": 1})[
        "veredito"
    ]
    == "regular"
)
assert consultar({**base, "regime": "mei"})["veredito"] == "nao-se-aplica"
assert consultar({**base, "data_emissao": "2026-12-27"})["veredito"] == "preparar-antes-da-virada"
print("mutacao dirigida OK: 4 de 4 vereditos travados")
