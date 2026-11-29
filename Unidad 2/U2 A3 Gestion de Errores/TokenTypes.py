# ==============================================================================
# TokenTypes.py - Catalogo de tipos de token
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A3: Integracion del Modulo de Gestion de Errores en un Scanner
# ==============================================================================
from enum import Enum, auto


class TokenType(Enum):
    # Agrupacion y delimitadores
    PAREN_IZQ = auto()
    PAREN_DER = auto()
    LLAVE_IZQ = auto()
    LLAVE_DER = auto()
    CORCHETE_IZQ = auto()
    CORCHETE_DER = auto()
    COMA = auto()
    PUNTO = auto()
    PUNTO_COMA = auto()
    DOS_PUNTOS = auto()

    # Operadores
    ASIGNACION = auto()
    IGUAL = auto()
    DIFERENTE = auto()
    NOT = auto()
    MENOR = auto()
    MENOR_IGUAL = auto()
    MAYOR = auto()
    MAYOR_IGUAL = auto()
    SUMA = auto()
    RESTA = auto()
    MULTIPLICACION = auto()
    DIVISION = auto()
    MODULO = auto()
    Y = auto()
    O = auto()

    # Literales e identificadores
    ID = auto()
    NUMERO = auto()
    CADENA = auto()

    # Palabras clave
    SI = auto()
    SINO = auto()
    MIENTRAS = auto()
    PARA = auto()
    REPETIR = auto()
    FIN_SI = auto()
    FIN_MIENTRAS = auto()
    FIN_PARA = auto()
    FIN_REPETIR = auto()

    # Control
    NUEVA_LINEA = auto()
    EOF = auto()


PALABRAS_CLAVE = {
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
}
