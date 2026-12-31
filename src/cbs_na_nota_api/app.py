"""API FastAPI de validacao CBS e IBS na nota."""

from __future__ import annotations

from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from .config import Config
from .core.dados import FONTES, FRESCOR, frescor_vencido
from .core.validacao import ErroDeEntrada, consultar


class ValidacaoEntrada(BaseModel):
    regime: str = Field(examples=["simples"])
    documento: str = Field(examples=["nfse"])
    data_emissao: str = Field(examples=["2027-01-10"])
    cbs_presente: bool
    ibs_presente: bool
    base: float | None = None
    valor_cbs: float | None = None
    valor_ibs: float | None = None


def _erro(status: int, codigo: str, mensagem: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"erro": codigo, "mensagem": mensagem})


def criar_app(config: Config | None = None) -> FastAPI:
    app = FastAPI(
        title="CBS Na Nota API",
        version="1.0.0",
        description="Valida CBS e IBS no documento emitido, por regime, documento e data.",
    )

    @app.middleware("http")
    async def cabecalhos(request: Request, call_next: Any) -> Any:
        resposta = await call_next(request)
        resposta.headers["X-Content-Type-Options"] = "nosniff"
        resposta.headers["Cache-Control"] = "no-store"
        return resposta

    @app.exception_handler(ErroDeEntrada)
    async def erro_entrada(_: Request, exc: ErroDeEntrada) -> JSONResponse:
        return _erro(422, "entrada-invalida", str(exc))

    @app.exception_handler(RequestValidationError)
    async def erro_validacao(_: Request, __: RequestValidationError) -> JSONResponse:
        return _erro(422, "entrada-invalida", "corpo fora do contrato")

    @app.get("/health", tags=["operacao"])
    def health() -> dict[str, Any]:
        return {"ok": True, "frescor_vencido": frescor_vencido()}

    @app.get("/v1/fontes", tags=["regra"])
    def fontes() -> dict[str, Any]:
        return {"fontes": FONTES, "frescor": FRESCOR}

    @app.get("/v1/metodologia", tags=["regra"])
    def metodologia() -> dict[str, Any]:
        return {
            "recorte": "presenca e coerencia dos campos por regime, documento e data",
            "nao_faz": [
                "guardar XML",
                "classificar produto ou NCM",
                "substituir orientacao fiscal",
            ],
            "frescor": FRESCOR,
        }

    @app.post("/v1/validar", tags=["validacao"])
    def validar(entrada: ValidacaoEntrada) -> dict[str, Any]:
        return consultar(entrada.model_dump())

    @app.get("/v1/validar", tags=["validacao"])
    def validar_get(
        regime: str, documento: str, data_emissao: str, cbs_presente: bool, ibs_presente: bool
    ) -> dict[str, Any]:
        return consultar(
            {
                "regime": regime,
                "documento": documento,
                "data_emissao": data_emissao,
                "cbs_presente": cbs_presente,
                "ibs_presente": ibs_presente,
            }
        )

    return app


app = criar_app()
