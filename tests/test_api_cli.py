import json

from fastapi.testclient import TestClient

from cbs_na_nota_api.app import criar_app
from cbs_na_nota_api.cli import main

CORPO = {
    "regime": "simples",
    "documento": "nfse",
    "data_emissao": "2027-01-10",
    "cbs_presente": True,
    "ibs_presente": True,
    "valor_cbs": 10.4,
    "valor_ibs": 0.1,
}


def test_api_fluxo_completo():
    cliente = TestClient(criar_app())
    assert cliente.get("/health").json()["ok"] is True
    r = cliente.post("/v1/validar", json=CORPO)
    assert r.status_code == 200
    assert r.json()["veredito"] == "regular"
    assert cliente.get("/v1/fontes").status_code == 200
    assert cliente.get("/v1/metodologia").status_code == 200
    assert cliente.post("/v1/validar", json={"regime": "x"}).status_code == 422
    g = cliente.get(
        "/v1/validar",
        params={
            "regime": "mei",
            "documento": "nfse",
            "data_emissao": "2027-01-10",
            "cbs_presente": False,
            "ibs_presente": False,
        },
    )
    assert g.json()["veredito"] == "nao-se-aplica"


def test_cli(tmp_path, capsys):
    arquivo = tmp_path / "entrada.json"
    arquivo.write_text(json.dumps(CORPO), encoding="utf-8")
    assert main([str(arquivo)]) == 0
    assert "regular" in capsys.readouterr().out
    arquivo.write_text("lixo", encoding="utf-8")
    assert main([str(arquivo)]) == 2
