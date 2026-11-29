# ==============================================================================
# main.py - Punto de entrada: Scanner + gestion de errores
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A3: Integracion del Modulo de Gestion de Errores en un Scanner
#
# Ejecucion:  python main.py
# Codigo de salida: 0 si el analisis es correcto, 1 si hubo errores lexicos.
# ==============================================================================
import sys

from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter

CODIGO_CORRECTO = """// Programa sin errores
contador = 10;
si contador >= 5 y contador != 8:
    mensaje = "listo";
fin_si
"""

# Contiene: caracter desconocido, numero mal formado, tabulador con error,
# identificador muy largo (advertencia) y una cadena sin terminar.
CODIGO_CON_ERRORES = (
    "contador = 10 @ 5;\n"
    "total = 12abc + 4;\n"
    "\tvalor = contador # 2;\n"
    "mi_variable_con_un_nombre_extremadamente_largo = 1;\n"
    "mensaje = \"hola mundo\n"
    "x = 1;\n"
)


def analizar(titulo: str, code: str) -> bool:
    """Ejecuta el analisis lexico completo. Devuelve True si no hubo errores."""
    print(f"\n--- INICIANDO ANALISIS LEXICO: {titulo} ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = scanner.scan_tokens()

    # 4. Mostrar tokens reconocidos (sin los saltos de linea para no saturar la salida)
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        if token.tipo.name != "NUEVA_LINEA":
            print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de codigo
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code,
    )

    # 6. Resumen de estado
    if error_handler.has_errores:
        print(f"[ERROR] El analisis lexico encontro {len(error_handler.errores)} error(es) "
              f"y {len(error_handler.warnings)} advertencia(s). "
              "La ejecucion posterior se ha detenido.")
        return False
    print(f"[OK] Analisis lexico completado sin errores "
          f"({len(error_handler.warnings)} advertencia(s)).")
    return True


def main() -> int:
    ok_correcto = analizar("programa correcto", CODIGO_CORRECTO)
    if ok_correcto:
        print("[OK] Siguiente fase (analisis sintactico) habilitada.")

    ok_errores = analizar("programa con errores", CODIGO_CON_ERRORES)
    if not ok_errores:
        # Se detiene la ejecucion: no se pasa a la siguiente fase del compilador
        return 1
    print("[OK] Siguiente fase (analisis sintactico) habilitada.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
