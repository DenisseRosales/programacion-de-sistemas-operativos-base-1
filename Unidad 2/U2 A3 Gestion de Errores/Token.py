# ==============================================================================
# Token.py - Clase Token (con posicion para el reporte de errores)
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A3: Integracion del Modulo de Gestion de Errores en un Scanner
# ==============================================================================
from typing import Any

from TokenTypes import TokenType


class Token:
    """Unidad lexica con tipo, lexema, valor literal y su posicion en el fuente."""

    def __init__(self, tipo: TokenType, lexema: str, literal: Any = None,
                 linea: int = 1, columna: int = 1, posicion: int = 0):
        self.tipo = tipo
        self.lexema = lexema
        self.literal = literal
        self.linea = linea
        self.columna = columna
        # Indice absoluto del primer caracter del token en el codigo fuente
        self.posicion = posicion

    def __str__(self) -> str:
        valor = f" literal={self.literal!r}" if self.literal is not None else ""
        lexema = self.lexema.replace("\n", "\\n")
        return (f"Token({self.tipo.name}, '{lexema}'{valor}, "
                f"linea={self.linea}, col={self.columna})")

    __repr__ = __str__

    # --- Validadores auxiliares ---
    def is_type(self, tipo: TokenType) -> bool:
        return self.tipo == tipo

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    def is_identifier(self) -> bool:
        return self.is_type(TokenType.ID)

    def is_end_keyword(self) -> bool:
        return self.tipo in (TokenType.FIN_SI, TokenType.FIN_MIENTRAS,
                             TokenType.FIN_PARA, TokenType.FIN_REPETIR)
