"""Teste metamorfico da validacao CBS e IBS (tecnica antecipatoria).

Relacao metamorfica: mantidos regime, documento e data, acrescentar um
campo presente com valor positivo nunca piora o veredito. A ordem de
gravidade e regular, depois preparar-antes-da-virada, depois irregular;
nao-se-aplica fica fora da ordem e precisa permanecer igual.
"""

import itertools

from cbs_na_nota_api.core.validacao import DOCUMENTOS, REGIMES, consultar

GRAVIDADE = {"regular": 0, "preparar-antes-da-virada": 1, "irregular": 2}
DATAS = ("2026-01-10", "2026-08-02", "2026-08-03", "2026-12-31", "2027-01-01", "2027-06-15")


def _corpo(regime, documento, data, cbs, ibs):
    corpo = {
        "regime": regime,
        "documento": documento,
        "data_emissao": data,
        "cbs_presente": cbs,
        "ibs_presente": ibs,
    }
    if cbs:
        corpo["valor_cbs"] = 10.4
    if ibs:
        corpo["valor_ibs"] = 0.1
    return corpo


def test_acrescentar_campo_nunca_piora_o_veredito():
    combinacoes = itertools.product(REGIMES, DOCUMENTOS, DATAS)
    for regime, documento, data in combinacoes:
        base = consultar(_corpo(regime, documento, data, False, False))
        so_cbs = consultar(_corpo(regime, documento, data, True, False))
        so_ibs = consultar(_corpo(regime, documento, data, False, True))
        ambos = consultar(_corpo(regime, documento, data, True, True))
        if base["veredito"] == "nao-se-aplica":
            assert so_cbs["veredito"] == so_ibs["veredito"] == ambos["veredito"] == "nao-se-aplica"
            continue
        assert GRAVIDADE[so_cbs["veredito"]] <= GRAVIDADE[base["veredito"]]
        assert GRAVIDADE[so_ibs["veredito"]] <= GRAVIDADE[base["veredito"]]
        assert GRAVIDADE[ambos["veredito"]] <= GRAVIDADE[so_cbs["veredito"]]
        assert GRAVIDADE[ambos["veredito"]] <= GRAVIDADE[so_ibs["veredito"]]
        assert ambos["veredito"] == "regular"


def test_data_posterior_nunca_afrouxa_a_obrigacao():
    # Segunda relacao: avancar a data de emissao nunca volta a situacao
    # de obrigatorio para preparar ou ainda-nao-vigente no mesmo par.
    ordem = {"ainda-nao-vigente": 0, "preparar": 1, "obrigatorio": 2}
    for regime, documento in itertools.product(REGIMES, DOCUMENTOS):
        situacoes = [
            consultar(_corpo(regime, documento, data, False, False))["situacao_obrigacao"]
            for data in DATAS
        ]
        if "nao-se-aplica" in situacoes:
            assert set(situacoes) == {"nao-se-aplica"}
            continue
        niveis = [ordem[s] for s in situacoes]
        assert niveis == sorted(niveis), (regime, documento, situacoes)
