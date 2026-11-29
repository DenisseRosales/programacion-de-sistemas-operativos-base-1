# ==============================================================================
# error_handler.py - Manejador central de errores y advertencias
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A3: Integracion del Modulo de Gestion de Errores en un Scanner
# ==============================================================================
from typing import List, Optional

from error_types import (
    ALL_ERRORS,
    CompilerError,
    NivelError,
)


class ErrorHandler:
    """Almacena errores y advertencias en lugar de lanzar excepciones de Python.

    El Scanner (y mas adelante el Parser) invocan sus metodos report_*; al final,
    main.py consulta las banderas de estado para decidir si continua la compilacion.
    """

    def __init__(self, max_errores: int = 50):
        self.errores: List[CompilerError] = []
        self.warnings: List[CompilerError] = []
        self.max_errores = max_errores
        self._fatal = False  # bandera de error fatal

    # ------------------------------------------------------------------
    # Banderas de estado
    # ------------------------------------------------------------------
    @property
    def has_errores(self) -> bool:
        return len(self.errores) > 0

    @property
    def has_warnings(self) -> bool:
        return len(self.warnings) > 0

    @property
    def has_fatal(self) -> bool:
        """True si ocurrio un error fatal: el analisis debe detenerse de inmediato."""
        return self._fatal

    def clear(self) -> None:
        self.errores.clear()
        self.warnings.clear()
        self._fatal = False

    # ------------------------------------------------------------------
    # Reporte generico
    # ------------------------------------------------------------------
    def report(self, codigo: str, linea: int, columna: int, posicion: int,
               detalle: str = "", nivel: Optional[NivelError] = None) -> CompilerError:
        """Registra un problema a partir de su codigo del catalogo."""
        if codigo not in ALL_ERRORS:
            raise KeyError(f"Codigo de error no registrado: {codigo}")
        definicion = ALL_ERRORS[codigo]
        nivel_final = nivel if nivel is not None else definicion.nivel
        error = CompilerError(definicion, linea, columna, posicion, detalle, nivel_final)

        if nivel_final == NivelError.ADVERTENCIA:
            self.warnings.append(error)
            return error

        self.errores.append(error)
        if nivel_final == NivelError.FATAL:
            self._fatal = True
        elif len(self.errores) >= self.max_errores and not self._fatal:
            # Mecanismo de seguridad: demasiados errores -> se vuelve fatal
            self._fatal = True
            self.errores.append(
                CompilerError(ALL_ERRORS["E004"], linea, columna, posicion,
                              f"limite de {self.max_errores} errores alcanzado", NivelError.FATAL)
            )
        return error

    def report_fatal(self, codigo: str, linea: int, columna: int, posicion: int,
                     detalle: str = "") -> CompilerError:
        """Registra un error y marca el analisis como fatal."""
        return self.report(codigo, linea, columna, posicion, detalle, NivelError.FATAL)

    def report_warning(self, codigo: str, linea: int, columna: int, posicion: int,
                       detalle: str = "") -> CompilerError:
        return self.report(codigo, linea, columna, posicion, detalle, NivelError.ADVERTENCIA)

    # ------------------------------------------------------------------
    # Metodos utilitarios para errores lexicos frecuentes
    # ------------------------------------------------------------------
    def report_unknown_char(self, caracter: str, linea: int, columna: int,
                            posicion: int) -> CompilerError:
        return self.report("E001", linea, columna, posicion, f"'{caracter}'")

    def report_unterminated_string(self, linea: int, columna: int,
                                   posicion: int) -> CompilerError:
        return self.report("E002", linea, columna, posicion,
                           "falta la comilla de cierre")

    def report_malformed_number(self, lexema: str, linea: int, columna: int,
                                posicion: int) -> CompilerError:
        return self.report("E003", linea, columna, posicion, f"'{lexema}'")

    def report_long_identifier(self, lexema: str, linea: int, columna: int,
                               posicion: int, limite: int = 31) -> CompilerError:
        return self.report_warning("W001", linea, columna, posicion,
                                   f"'{lexema[:12]}...' tiene {len(lexema)} caracteres (maximo {limite})")
