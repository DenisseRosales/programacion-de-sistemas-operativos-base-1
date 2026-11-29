# ==============================================================================
# error_types.py - Catalogo y estructuras del modulo de gestion de errores
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A3: Integracion del Modulo de Gestion de Errores en un Scanner
# ==============================================================================
from dataclasses import dataclass
from enum import Enum
from typing import Dict


class NivelError(Enum):
    """Severidad del problema detectado."""
    ADVERTENCIA = "ADVERTENCIA"
    ERROR = "ERROR"
    FATAL = "FATAL"


class FaseError(Enum):
    """Fase de compilacion en la que se detecto el problema."""
    LEXICA = "LEXICO"
    SINTACTICA = "SINTACTICO"
    SEMANTICA = "SEMANTICO"


@dataclass(frozen=True)
class ErrorCode:
    """Entrada del catalogo: codigo unico, descripcion, fase y nivel por defecto."""
    codigo: str
    mensaje: str
    fase: FaseError
    nivel: NivelError = NivelError.ERROR


@dataclass
class CompilerError:
    """Instancia concreta de un problema encontrado en el codigo fuente."""
    codigo: ErrorCode
    linea: int
    columna: int
    posicion: int
    detalle: str = ""
    nivel: NivelError = NivelError.ERROR

    @property
    def fase(self) -> FaseError:
        return self.codigo.fase

    @property
    def mensaje(self) -> str:
        if self.detalle:
            return f"{self.codigo.mensaje}: {self.detalle}"
        return self.codigo.mensaje


# ------------------------------------------------------------------------------
# Diccionarios de codigos de error
# ------------------------------------------------------------------------------
LEXICAL_ERRORS: Dict[str, ErrorCode] = {
    "E001": ErrorCode("E001", "Caracter desconocido", FaseError.LEXICA),
    "E002": ErrorCode("E002", "Cadena sin terminar", FaseError.LEXICA),
    "E003": ErrorCode("E003", "Numero mal formado", FaseError.LEXICA),
    "E004": ErrorCode("E004", "Demasiados errores, se aborta el analisis", FaseError.LEXICA, NivelError.FATAL),
    "W001": ErrorCode("W001", "Identificador demasiado largo", FaseError.LEXICA, NivelError.ADVERTENCIA),
}

SYNTAX_ERRORS: Dict[str, ErrorCode] = {
    "S001": ErrorCode("S001", "Token inesperado", FaseError.SINTACTICA),
    "S002": ErrorCode("S002", "Se esperaba un punto y coma", FaseError.SINTACTICA),
    "S003": ErrorCode("S003", "Parentesis o llave sin cerrar", FaseError.SINTACTICA),
    "S004": ErrorCode("S004", "Falta la palabra clave de cierre de la estructura", FaseError.SINTACTICA),
}

SEMANTIC_ERRORS: Dict[str, ErrorCode] = {
    "M001": ErrorCode("M001", "Variable no declarada", FaseError.SEMANTICA),
    "M002": ErrorCode("M002", "Tipos incompatibles", FaseError.SEMANTICA),
    "M003": ErrorCode("M003", "Variable declarada mas de una vez", FaseError.SEMANTICA),
    "M004": ErrorCode("M004", "Variable declarada pero no utilizada", FaseError.SEMANTICA, NivelError.ADVERTENCIA),
}

# Catalogo unificado para buscar cualquier codigo
ALL_ERRORS: Dict[str, ErrorCode] = {**LEXICAL_ERRORS, **SYNTAX_ERRORS, **SEMANTIC_ERRORS}
