# ==============================================================================
# Token.py - Clase Token con metodos auxiliares de validacion
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A2: Extension de Validadores Lexicos en Token (sesion 10 de septiembre)
# ==============================================================================
from TokenTypes import TokenType


class Token:
    """Unidad lexica: tipo, lexema y posicion (linea y columna) en el codigo fuente."""

    def __init__(self, type: TokenType, lexeme: str, line: int = 1, column: int = 1):
        self.type = type
        self.lexeme = lexeme
        self.line = line
        self.column = column

    def __repr__(self) -> str:
        return f"Token({self.type.name}, {self.lexeme!r}, linea={self.line}, col={self.column})"

    # ------------------------------------------------------------------
    # Metodos base
    # ------------------------------------------------------------------
    def is_type(self, token_type: TokenType) -> bool:
        """True si el token es del tipo indicado."""
        return self.type == token_type

    def matches(self, token_type: TokenType, lexeme: str) -> bool:
        """True si coinciden el tipo y el lexema (insensible a mayusculas)."""
        return self.type == token_type and self.lexeme.lower() == lexeme.lower()

    # ------------------------------------------------------------------
    # OPERADORES ARITMETICOS: +  -  *  /  %
    # ------------------------------------------------------------------
    def is_plus(self) -> bool:
        return self.is_type(TokenType.SUMA)

    def is_minus(self) -> bool:
        return self.is_type(TokenType.RESTA)

    def is_multiply(self) -> bool:
        return self.is_type(TokenType.MULTIPLICACION)

    def is_divide(self) -> bool:
        return self.is_type(TokenType.DIVISION)

    def is_modulo(self) -> bool:
        return self.is_type(TokenType.MODULO)

    def is_arithmetic_operator(self) -> bool:
        return self.type in [
            TokenType.SUMA,
            TokenType.RESTA,
            TokenType.MULTIPLICACION,
            TokenType.DIVISION,
            TokenType.MODULO,
        ]

    # ------------------------------------------------------------------
    # OPERADORES DE COMPARACION: ==  !=  <  >  <=  >=
    # ------------------------------------------------------------------
    def is_equal(self) -> bool:
        return self.is_type(TokenType.IGUAL_IGUAL)

    def is_not_equal(self) -> bool:
        return self.is_type(TokenType.DIFERENTE)

    def is_less(self) -> bool:
        return self.is_type(TokenType.MENOR)

    def is_greater(self) -> bool:
        return self.is_type(TokenType.MAYOR)

    def is_less_equal(self) -> bool:
        return self.is_type(TokenType.MENOR_IGUAL)

    def is_greater_equal(self) -> bool:
        return self.is_type(TokenType.MAYOR_IGUAL)

    def is_comparison_operator(self) -> bool:
        return self.type in [
            TokenType.IGUAL_IGUAL,
            TokenType.DIFERENTE,
            TokenType.MENOR,
            TokenType.MAYOR,
            TokenType.MENOR_IGUAL,
            TokenType.MAYOR_IGUAL,
        ]

    # ------------------------------------------------------------------
    # OPERADORES LOGICOS: y  o  !
    # ------------------------------------------------------------------
    def is_and(self) -> bool:
        return self.is_type(TokenType.Y)

    def is_or(self) -> bool:
        return self.is_type(TokenType.O)

    def is_not(self) -> bool:
        return self.is_type(TokenType.NO)

    def is_logical_operator(self) -> bool:
        return self.type in [TokenType.Y, TokenType.O, TokenType.NO]

    def is_operator(self) -> bool:
        """True para cualquier operador (aritmetico, de comparacion o logico)."""
        return (
            self.is_arithmetic_operator()
            or self.is_comparison_operator()
            or self.is_logical_operator()
        )

    # ------------------------------------------------------------------
    # DELIMITADORES: :  ,  .  ;
    # ------------------------------------------------------------------
    def is_colon(self) -> bool:
        return self.is_type(TokenType.DOS_PUNTOS)

    def is_comma(self) -> bool:
        return self.is_type(TokenType.COMA)

    def is_dot(self) -> bool:
        return self.is_type(TokenType.PUNTO)

    def is_semicolon(self) -> bool:
        return self.is_type(TokenType.PUNTO_COMA)

    def is_delimiter(self) -> bool:
        return self.type in [
            TokenType.DOS_PUNTOS,
            TokenType.COMA,
            TokenType.PUNTO,
            TokenType.PUNTO_COMA,
        ]

    # ------------------------------------------------------------------
    # SIMBOLOS DE AGRUPACION: ( )  { }  [ ]
    # ------------------------------------------------------------------
    def is_left_paren(self) -> bool:
        return self.is_type(TokenType.PAREN_IZQ)

    def is_right_paren(self) -> bool:
        return self.is_type(TokenType.PAREN_DER)

    def is_left_brace(self) -> bool:
        return self.is_type(TokenType.LLAVE_IZQ)

    def is_right_brace(self) -> bool:
        return self.is_type(TokenType.LLAVE_DER)

    def is_left_bracket(self) -> bool:
        return self.is_type(TokenType.CORCHETE_IZQ)

    def is_right_bracket(self) -> bool:
        return self.is_type(TokenType.CORCHETE_DER)

    def is_grouping(self) -> bool:
        return self.type in [
            TokenType.CORCHETE_IZQ,
            TokenType.CORCHETE_DER,
            TokenType.PAREN_IZQ,
            TokenType.PAREN_DER,
            TokenType.LLAVE_IZQ,
            TokenType.LLAVE_DER,
        ]

    # ------------------------------------------------------------------
    # Otros tipos de token
    # ------------------------------------------------------------------
    def is_color(self) -> bool:
        return self.is_type(TokenType.COLOR)

    def is_direction(self) -> bool:
        return self.is_type(TokenType.DIRECCION)

    def is_identifier(self) -> bool:
        return self.is_type(TokenType.ID)

    def is_number(self) -> bool:
        return self.is_type(TokenType.NUMERO)

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    def is_comment(self) -> bool:
        return self.is_type(TokenType.COMENTARIO)

    # ------------------------------------------------------------------
    # PALABRAS CLAVE de estructuras de control (apertura)
    # ------------------------------------------------------------------
    def is_if(self) -> bool:
        return self.matches(TokenType.SI, "si")

    def is_else(self) -> bool:
        return self.matches(TokenType.SINO, "sino")

    def is_while(self) -> bool:
        return self.matches(TokenType.MIENTRAS, "mientras")

    def is_for(self) -> bool:
        return self.matches(TokenType.PARA, "para")

    def is_repeat(self) -> bool:
        return self.matches(TokenType.REPETIR, "repetir")

    # ------------------------------------------------------------------
    # PALABRAS CLAVE DE CIERRE: fin_si, fin_mientras, fin_para, fin_repetir
    # ------------------------------------------------------------------
    def is_endif(self) -> bool:
        return self.matches(TokenType.FIN_SI, "fin_si")

    def is_endwhile(self) -> bool:
        return self.matches(TokenType.FIN_MIENTRAS, "fin_mientras")

    def is_endfor(self) -> bool:
        return self.matches(TokenType.FIN_PARA, "fin_para")

    def is_endrepeat(self) -> bool:
        return self.matches(TokenType.FIN_REPETIR, "fin_repetir")

    def is_end_keyword(self) -> bool:
        """True si es cualquiera de las cuatro palabras clave de cierre."""
        return (
            self.is_endif()
            or self.is_endwhile()
            or self.is_endfor()
            or self.is_endrepeat()
        )
