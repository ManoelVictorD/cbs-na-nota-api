"""Fuzz do parser de entrada, seed fixo."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from cbs_na_nota_api.core.validacao import ErroDeEntrada, consultar  # noqa: E402

rng = random.Random(20261231)
lixo = [None, "", "x", 42, {}, [], True, "2027-02-30"]
for _ in range(4000):
    dados = {
        "regime": rng.choice(["simples", "regular", "mei", *lixo]),
        "documento": rng.choice(["nfse", "nfe-55", *lixo]),
        "data_emissao": rng.choice(["2027-01-10", "2026-12-27", *lixo]),
        "cbs_presente": rng.choice([True, False, *lixo]),
        "ibs_presente": rng.choice([True, False, *lixo]),
        "valor_cbs": rng.choice([None, 0, 10.4, -1, "x"]),
    }
    try:
        r = consultar(dados)
        assert r["veredito"] in (
            "regular",
            "irregular",
            "preparar-antes-da-virada",
            "nao-se-aplica",
        )
    except ErroDeEntrada:
        pass
print("fuzz OK: 4000 entradas")
