# ==============================================================================
# error_reporter.py - Formateador visual de errores con contexto de codigo
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A3: Integracion del Modulo de Gestion de Errores en un Scanner
# ==============================================================================
from typing import List

from error_types import CompilerError, NivelError


class ErrorReporter:
    """Presenta cada error con la linea de codigo y un puntero (^) en la columna exacta."""

    @staticmethod
    def get_source_line(source_code: str, linea: int) -> str:
        """Devuelve la linea de codigo indicada (base 1) sin el salto de linea final."""
        lineas = source_code.split("\n")
        if 1 <= linea <= len(lineas):
            return lineas[linea - 1].rstrip("\r")
        return ""

    @staticmethod
    def build_pointer(linea_texto: str, columna: int) -> str:
        """Construye la linea del puntero.

        Se copian los tabuladores tal cual (y los demas caracteres se cambian por
        espacios) para que el '^' quede alineado con la columna aunque la linea
        original use tabuladores.
        """
        prefijo = "".join("\t" if ch == "\t" else " " for ch in linea_texto[:max(0, columna - 1)])
        # Si la columna cae mas alla del final de la linea, se completa con espacios
        faltan = (columna - 1) - len(linea_texto)
        if faltan > 0:
            prefijo += " " * faltan
        return prefijo + "^"

    @staticmethod
    def format_error(error: CompilerError, source_code: str) -> str:
        """Devuelve el texto completo de un error: encabezado, linea de codigo y puntero."""
        etiqueta = {
            NivelError.ADVERTENCIA: "ADVERTENCIA",
            NivelError.ERROR: "ERROR",
            NivelError.FATAL: "ERROR FATAL",
        }[error.nivel]
        tipo = "Fase" if error.nivel == NivelError.ADVERTENCIA else "Error"
        encabezado = (f"[{etiqueta} {error.codigo.codigo}] {tipo} {error.fase.value} "
                      f"en linea {error.linea}, columna {error.columna}: {error.mensaje}")

        texto = ErrorReporter.get_source_line(source_code, error.linea)
        numero = f"{error.linea:>4} | "
        relleno = " " * (len(numero) - 2) + "| "
        puntero = ErrorReporter.build_pointer(texto, error.columna)
        return "\n".join([encabezado, numero + texto, relleno + puntero])

    @staticmethod
    def print_errors(errores: List[CompilerError], warnings: List[CompilerError],
                     source_code: str) -> None:
        """Imprime todos los errores y luego las advertencias, con su contexto."""
        if errores:
            print(f"\n=== ERRORES ({len(errores)}) ===")
            for e in errores:
                print(ErrorReporter.format_error(e, source_code))
                print()
        if warnings:
            print(f"=== ADVERTENCIAS ({len(warnings)}) ===")
            for w in warnings:
                print(ErrorReporter.format_error(w, source_code))
                print()
        if not errores and not warnings:
            print("\n(Sin errores ni advertencias)")
