import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def test_canario_plantado_e_identico():
    padrao = re.compile(r"https://[A-Za-z0-9.-]*canarytokens\.[A-Za-z]+/?")
    a = padrao.search((RAIZ / "README.md").read_text(encoding="utf-8"))
    b = padrao.search((RAIZ / "THREAT-MODEL.md").read_text(encoding="utf-8"))
    assert a and b and a.group(0) == b.group(0)


def test_sem_travessao_e_sem_residuo():
    for nome in ("README.md", "THREAT-MODEL.md"):
        texto = (RAIZ / nome).read_text(encoding="utf-8")
        assert "\u2014" not in texto
        assert "aliquota-api" not in texto
