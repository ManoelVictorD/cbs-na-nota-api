import pytest

from cbs_na_nota_api.core.validacao import ErroDeEntrada, consultar, entrada_de_dict

BASE = {
    "regime": "simples",
    "documento": "nfse",
    "data_emissao": "2027-01-10",
    "cbs_presente": False,
    "ibs_presente": False,
}


def test_nfse_simples_sem_campos_em_janeiro_e_irregular():
    r = consultar(BASE)
    assert r["veredito"] == "irregular"
    assert r["situacao_obrigacao"] == "obrigatorio"
    assert all(c["veredito"] == "ausente-obrigatorio" for c in r["campos"])


def test_nfse_simples_com_campos_e_regular():
    r = consultar(
        {**BASE, "cbs_presente": True, "ibs_presente": True, "valor_cbs": 10.4, "valor_ibs": 0.1}
    )
    assert r["veredito"] == "regular"


def test_antes_da_virada_e_preparar():
    r = consultar({**BASE, "data_emissao": "2026-12-27"})
    assert r["veredito"] == "preparar-antes-da-virada"


def test_mei_nao_se_aplica():
    assert consultar({**BASE, "regime": "mei"})["veredito"] == "nao-se-aplica"


def test_regular_nfe_desde_agosto():
    r = consultar(
        {
            "regime": "regular",
            "documento": "nfe-55",
            "data_emissao": "2026-09-01",
            "cbs_presente": True,
            "ibs_presente": False,
        }
    )
    assert r["veredito"] == "irregular"


def test_presente_sem_valor_e_problema():
    r = consultar({**BASE, "cbs_presente": True, "ibs_presente": True})
    assert r["veredito"] == "irregular"


def test_entrada_invalida():
    with pytest.raises(ErroDeEntrada):
        entrada_de_dict({"regime": "x"})
    with pytest.raises(ErroDeEntrada):
        entrada_de_dict({**BASE, "data_emissao": "2027-02-30"})
    with pytest.raises(ErroDeEntrada):
        entrada_de_dict("lixo")
    with pytest.raises(ErroDeEntrada):
        entrada_de_dict({**BASE, "valor_cbs": -1})


def test_fontes_com_data():
    r = consultar(BASE)
    assert all(f["data_fonte"] for f in r["fontes"])


def test_config_e_frescor():
    from datetime import date

    from cbs_na_nota_api.config import Config
    from cbs_na_nota_api.core.dados import frescor_vencido

    assert Config.do_ambiente().porta > 0
    assert frescor_vencido(date(2026, 12, 31)) is False
    assert frescor_vencido(date(2028, 1, 1)) is True


def test_ramos_restantes():
    assert consultar({**BASE, "regime": "regular", "documento": "nfse"})["veredito"]
    assert (
        consultar(
            {
                "regime": "regular",
                "documento": "nfe-55",
                "data_emissao": "2026-01-10",
                "cbs_presente": False,
                "ibs_presente": False,
            }
        )["situacao_obrigacao"]
        == "ainda-nao-vigente"
    )
    r = consultar(
        {
            **BASE,
            "base": 0,
            "cbs_presente": True,
            "ibs_presente": True,
            "valor_cbs": 1,
            "valor_ibs": 1,
        }
    )
    assert any("Base zero" in a for a in r["avisos"])
    with pytest.raises(ErroDeEntrada):
        entrada_de_dict({**BASE, "cbs_presente": "sim"})
    with pytest.raises(ErroDeEntrada):
        entrada_de_dict({**BASE, "valor_cbs": "x"})
