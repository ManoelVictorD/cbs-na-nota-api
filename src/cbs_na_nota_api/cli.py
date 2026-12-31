"""CLI de validacao: le JSON de arquivo ou stdin e imprime o veredito."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from .core.validacao import ErroDeEntrada, consultar


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="cbs-na-nota-api")
    parser.add_argument("arquivo", nargs="?", help="JSON de entrada; sem arquivo le stdin")
    args = parser.parse_args(argv)
    texto = open(args.arquivo, encoding="utf-8").read() if args.arquivo else sys.stdin.read()
    try:
        dados: Any = json.loads(texto[:100000])
        resultado = consultar(dados)
    except (json.JSONDecodeError, ErroDeEntrada) as exc:
        print(json.dumps({"erro": "entrada-invalida", "mensagem": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    return 1 if resultado["veredito"] == "irregular" else 0


if __name__ == "__main__":
    raise SystemExit(main())
