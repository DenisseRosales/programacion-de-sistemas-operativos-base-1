# ==============================================================================
# TokenTypes.py - Catalogo de tipos de token del lenguaje
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A2: Extension de Validadores Lexicos en Token (sesion 10 de septiembre)
# ==============================================================================
from enum import Enum, auto


class TokenType(Enum):
    """Catalogo de todos los tipos de token que reconoce el analizador lexico."""

    # --- Palabras clave de control de flujo (apertura) ---
    SI = auto()
    SINO = auto()
    MIENTRAS = auto()
    PARA = auto()
    REPETIR = auto()

    # --- Palabras clave de cierre (cada estructura tiene su propio cierre) ---
    FIN_SI = auto()
    FIN_MIENTRAS = auto()
    FIN_PARA = auto()
    FIN_REPETIR = auto()

    # --- Operadores aritmeticos ---
    SUMA = auto()            # +
    RESTA = auto()           # -
    MULTIPLICACION = auto()  # *
    DIVISION = auto()        # /
    MODULO = auto()          # %

    # --- Operadores de comparacion ---
    IGUAL_IGUAL = auto()     # ==
    DIFERENTE = auto()       # !=
    MENOR = auto()           # <
    MAYOR = auto()           # >
    MENOR_IGUAL = auto()     # <=
    MAYOR_IGUAL = auto()     # >=

    # --- Operadores logicos ---
    Y = auto()               # y
    O = auto()               # o
    NO = auto()              # !

    # --- Asignacion ---
    ASIGNACION = auto()      # =

    # --- Delimitadores ---
    DOS_PUNTOS = auto()      # :
    COMA = auto()            # ,
    PUNTO = auto()           # .
    PUNTO_COMA = auto()      # ;

    # --- Simbolos de agrupacion ---
    PAREN_IZQ = auto()       # (
    PAREN_DER = auto()       # )
    LLAVE_IZQ = auto()       # {
    LLAVE_DER = auto()       # }
    CORCHETE_IZQ = auto()    # [
    CORCHETE_DER = auto()    # ]

    # --- Otros elementos del lenguaje ---
    COLOR = auto()
    DIRECCION = auto()
    ID = auto()
    NUMERO = auto()
    CADENA = auto()
    COMENTARIO = auto()
    EOF = auto()
    ERROR = auto()


# Palabras reservadas: lexema -> TokenType.
# Las cuatro palabras clave de cierre estan registradas y vinculadas aqui.
PALABRAS_RESERVADAS = {
    "si": TokenType.SI,
    "sino": TokenType.SINO,
    "mientras": TokenType.MIENTRAS,
    "para": TokenType.PARA,
    "repetir": TokenType.REPETIR,
    "fin_si": TokenType.FIN_SI,
    "fin_mientras": TokenType.FIN_MIENTRAS,
    "fin_para": TokenType.FIN_PARA,
    "fin_repetir": TokenType.FIN_REPETIR,
    "y": TokenType.Y,
    "o": TokenType.O,
    "rojo": TokenType.COLOR,
    "verde": TokenType.COLOR,
    "azul": TokenType.COLOR,
    "amarillo": TokenType.COLOR,
    "arriba": TokenType.DIRECCION,
    "abajo": TokenType.DIRECCION,
    "izquierda": TokenType.DIRECCION,
    "derecha": TokenType.DIRECCION,
}
