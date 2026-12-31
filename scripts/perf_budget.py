#!/usr/bin/env python3
"""Orcamento de performance do nucleo puro."""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from cbs_na_nota_api.core.validacao import consultar  # noqa: E402

base = {
    "regime": "simples",
    "documento": "nfse",
    "data_emissao": "2027-01-10",
    "cbs_presente": True,
    "ibs_presente": True,
    "valor_cbs": 10.4,
    "valor_ibs": 0.1,
}
inicio = time.perf_counter()
for _ in range(2000):
    consultar(base)
ms = (time.perf_counter() - inicio) / 2000 * 1000
print(f"nucleo p95 aproximado: {ms:.3f} ms por validacao (teto 5 ms)")
assert ms < 5
