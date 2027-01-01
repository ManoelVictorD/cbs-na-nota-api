#!/usr/bin/env python3
"""Inventário de endpoints contra API sombra (A132).

Extrai os endpoints declarados no código (decoradores @app.<método>)
por AST, sem importar a aplicação, e reconcilia com o inventário
versionado em docs/inventario-endpoints.json. Endpoint no código fora
do inventário (API sombra) ou inventário sem código reprova o CI.
Uso: python scripts/inventario_api_sombra.py [--atualizar]
"""

import ast
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
APP = RAIZ / "src/cbs_na_nota_api/app.py"
INVENTARIO = RAIZ / "docs/inventario-endpoints.json"
METODOS = {"get", "post", "put", "patch", "delete", "head", "options"}


def endpoints_do_codigo() -> list[dict]:
    arvore = ast.parse(APP.read_text(encoding="utf-8"))
    achados = []
    for no in ast.walk(arvore):
        if not isinstance(no, ast.FunctionDef):
            continue
        for dec in no.decorator_list:
            if not isinstance(dec, ast.Call) or not isinstance(dec.func, ast.Attribute):
                continue
            metodo = dec.func.attr
            if metodo not in METODOS or not dec.args:
                continue
            rota = dec.args[0]
            if isinstance(rota, ast.Constant) and isinstance(rota.value, str):
                achados.append(
                    {"metodo": metodo.upper(), "rota": rota.value, "handler": no.name}
                )
    return sorted(achados, key=lambda e: (e["rota"], e["metodo"]))


def main() -> int:
    atuais = endpoints_do_codigo()
    if "--atualizar" in sys.argv:
        INVENTARIO.write_text(
            json.dumps({"endpoints": atuais}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"inventário de endpoints atualizado: {len(atuais)} endpoints")
        return 0
    registrados = json.loads(INVENTARIO.read_text(encoding="utf-8"))["endpoints"]
    chave = lambda e: (e["metodo"], e["rota"], e["handler"])  # noqa: E731
    sombra = sorted(set(map(chave, atuais)) - set(map(chave, registrados)))
    orfaos = sorted(set(map(chave, registrados)) - set(map(chave, atuais)))
    assert not sombra, f"API sombra, endpoint fora do inventário: {sombra}"
    assert not orfaos, f"inventário sem código correspondente: {orfaos}"
    print(
        f"inventário de endpoints OK: {len(atuais)} endpoints reconciliados, "
        "nenhuma API sombra"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
