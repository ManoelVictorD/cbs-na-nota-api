#!/usr/bin/env python3
"""Contrato de dados: fonte e data em cada regra, frescor declarado."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from cbs_na_nota_api.core.dados import FONTES, FRESCOR  # noqa: E402

problemas = [f["regra"] for f in FONTES if not f["fonte"] or not f["data_fonte"]]
assert not problemas, problemas
assert FRESCOR["valido_ate"] >= "2026-12-31"
print(f"contrato de dados OK: {len(FONTES)} regras com fonte e data")
