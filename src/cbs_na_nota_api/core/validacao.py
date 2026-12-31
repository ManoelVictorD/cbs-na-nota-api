"""Validacao campo a campo de CBS e IBS no documento emitido.

Recorte declarado: valida presenca e coerencia dos campos informados por
quem chama, por regime, documento e data. Nao guarda XML, nao classifica
produto nem NCM e nao substitui orientacao fiscal.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Any

from .dados import FONTES

REGIMES = ("regular", "simples", "simples-hibrido", "mei")
DOCUMENTOS = ("nfe-55", "nfce-65", "nfse")


class ErroDeEntrada(ValueError):
    pass


@dataclass(frozen=True)
class Entrada:
    regime: str
    documento: str
    data_emissao: date
    cbs_presente: bool
    ibs_presente: bool
    base: Decimal | None
    valor_cbs: Decimal | None
    valor_ibs: Decimal | None


def _opcao(dados: dict[str, Any], campo: str, opcoes: tuple[str, ...]) -> str:
    valor = dados.get(campo)
    if valor not in opcoes:
        raise ErroDeEntrada(f"{campo} deve ser um de: {', '.join(opcoes)}")
    return str(valor)


def _bool(dados: dict[str, Any], campo: str) -> bool:
    valor = dados.get(campo)
    if not isinstance(valor, bool):
        raise ErroDeEntrada(f"{campo} deve ser verdadeiro ou falso")
    return valor


def _decimal_opcional(dados: dict[str, Any], campo: str) -> Decimal | None:
    valor = dados.get(campo)
    if valor is None:
        return None
    try:
        numero = Decimal(str(valor))
    except InvalidOperation as exc:
        raise ErroDeEntrada(f"{campo} deve ser numero") from exc
    if numero < 0 or numero > Decimal("1000000000"):
        raise ErroDeEntrada(f"{campo} fora da faixa aceita")
    return numero


def entrada_de_dict(dados: object) -> Entrada:
    if not isinstance(dados, dict):
        raise ErroDeEntrada("corpo deve ser um objeto JSON")
    bruto = dados.get("data_emissao")
    if not isinstance(bruto, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", bruto):
        raise ErroDeEntrada("data_emissao deve ser AAAA-MM-DD")
    try:
        emissao = date.fromisoformat(bruto)
    except ValueError as exc:
        raise ErroDeEntrada("data_emissao invalida no calendario") from exc
    return Entrada(
        regime=_opcao(dados, "regime", REGIMES),
        documento=_opcao(dados, "documento", DOCUMENTOS),
        data_emissao=emissao,
        cbs_presente=_bool(dados, "cbs_presente"),
        ibs_presente=_bool(dados, "ibs_presente"),
        base=_decimal_opcional(dados, "base"),
        valor_cbs=_decimal_opcional(dados, "valor_cbs"),
        valor_ibs=_decimal_opcional(dados, "valor_ibs"),
    )


def obrigacao(entrada: Entrada) -> tuple[str, str]:
    """Devolve (situacao, fundamento) da obrigacao de informar."""
    if entrada.regime == "mei":
        return "nao-se-aplica", "MEI fora desta obrigacao no recorte; confirmar no municipio."
    if entrada.documento == "nfse" and entrada.regime in ("simples", "simples-hibrido"):
        if entrada.data_emissao >= date(2027, 1, 1):
            return "obrigatorio", "NFS-e do Simples informa IBS e CBS a partir de 01/01/2027."
        return "preparar", "Configuracao pronta ate 31/12/2026 para a virada de 01/01/2027."
    if entrada.documento in ("nfe-55", "nfce-65") and entrada.regime == "regular":
        if entrada.data_emissao >= date(2026, 8, 3):
            return "obrigatorio", "Destaque obrigatorio desde 03/08/2026 no regime regular."
        return "ainda-nao-vigente", "Antes de 03/08/2026 o destaque ainda nao era obrigatorio."
    if entrada.data_emissao >= date(2027, 1, 1):
        return "obrigatorio", "Virada de 2027: conferir a regra do regime e do documento."
    return "preparar", "Preparar a configuracao antes da virada de 2027."


def _campo(nome: str, presente: bool, valor: Decimal | None, situacao: str) -> dict[str, Any]:
    if situacao == "nao-se-aplica":
        veredito = "nao-se-aplica"
    elif presente and valor is not None and valor > 0:
        veredito = "presente-com-valor"
    elif presente:
        veredito = "presente-sem-valor"
    elif situacao == "obrigatorio":
        veredito = "ausente-obrigatorio"
    else:
        veredito = "ausente-a-preparar"
    return {
        "campo": nome,
        "presente": presente,
        "valor": str(valor) if valor is not None else None,
        "veredito": veredito,
    }


def validar(entrada: Entrada) -> dict[str, Any]:
    situacao, fundamento = obrigacao(entrada)
    campos = [
        _campo("cbs", entrada.cbs_presente, entrada.valor_cbs, situacao),
        _campo("ibs", entrada.ibs_presente, entrada.valor_ibs, situacao),
    ]
    problemas = [
        c
        for c in campos
        if c["veredito"] in ("ausente-obrigatorio", "ausente-a-preparar", "presente-sem-valor")
    ]
    if situacao == "nao-se-aplica":
        veredito = "nao-se-aplica"
    elif problemas and situacao == "obrigatorio":
        veredito = "irregular"
    elif problemas:
        veredito = "preparar-antes-da-virada"
    else:
        veredito = "regular"
    avisos = [
        "Validacao de presenca e coerencia no recorte declarado; nao guarda XML.",
        "Nao substitui orientacao fiscal nem a conferencia no emissor.",
        "Cerca de 72 mil empresas tinham indicios de destaque ausente ou parcial ate 15/11/2026.",
    ]
    if entrada.base is not None and entrada.base == 0 and (entrada.valor_cbs or entrada.valor_ibs):
        avisos.append("Base zero com valor de CBS ou IBS: conferir a coerencia do documento.")
    return {
        "veredito": veredito,
        "situacao_obrigacao": situacao,
        "fundamento": fundamento,
        "regime": entrada.regime,
        "documento": entrada.documento,
        "data_emissao": entrada.data_emissao.isoformat(),
        "campos": campos,
        "avisos": avisos,
        "fontes": FONTES,
    }


def consultar(dados: object) -> dict[str, Any]:
    return validar(entrada_de_dict(dados))
