"""Configuracao por ambiente, sem segredo no codigo."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    host: str = "127.0.0.1"
    porta: int = 8000

    @classmethod
    def do_ambiente(cls) -> "Config":
        return cls(
            host=os.environ.get("HOST", "127.0.0.1"), porta=int(os.environ.get("PORT", "8000"))
        )
