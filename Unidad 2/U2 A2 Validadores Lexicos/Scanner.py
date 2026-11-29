# ==============================================================================
# Scanner.py - Motor de escaneo (analizador lexico manual)
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A2: Extension de Validadores Lexicos en Token (sesion 10 de septiembre)
# ==============================================================================
from typing import List

from Token import Token
from TokenTypes import TokenType, PALABRAS_RESERVADAS


class Scanner:
    """Recorre el codigo fuente caracter por caracter y produce una lista de Token."""

    # Simbolos de un solo caracter: delimitadores, agrupacion y operadores simples
    SIMBOLOS_SIMPLES = {
        "+": TokenType.SUMA,
        "-": TokenType.RESTA,
        "*": TokenType.MULTIPLICACION,
        "/": TokenType.DIVISION,
        "%": TokenType.MODULO,
        "(": TokenType.PAREN_IZQ,
        ")": TokenType.PAREN_DER,
        "{": TokenType.LLAVE_IZQ,
        "}": TokenType.LLAVE_DER,
        "[": TokenType.CORCHETE_IZQ,
        "]": TokenType.CORCHETE_DER,
        ",": TokenType.COMA,
        ".": TokenType.PUNTO,
        ";": TokenType.PUNTO_COMA,
        ":": TokenType.DOS_PUNTOS,
    }

    def __init__(self, source: str):
        self.source = source
        self.tokens: List[Token] = []
        self.pos = 0
        self.line = 1
        self.column = 1

    # ------------------------------------------------------------------
    # Utilidades de lectura
    # ------------------------------------------------------------------
    def _at_end(self) -> bool:
        return self.pos >= len(self.source)

    def _peek(self, offset: int = 0) -> str:
        i = self.pos + offset
        return self.source[i] if i < len(self.source) else "\0"

    def _advance(self) -> str:
        ch = self.source[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        return ch

    def _add(self, type: TokenType, lexeme: str, line: int, column: int) -> None:
        self.tokens.append(Token(type, lexeme, line, column))

    # ------------------------------------------------------------------
    # Escaneo principal
    # ------------------------------------------------------------------
    def scan_tokens(self) -> List[Token]:
        while not self._at_end():
            self._scan_token()
        self._add(TokenType.EOF, "", self.line, self.column)
        return self.tokens

    def _scan_token(self) -> None:
        line, col = self.line, self.column
        ch = self._peek()

        # Espacios en blanco y saltos de linea (se ignoran)
        if ch in " \t\r\n":
            self._advance()
            return

        # Comentarios de una linea: # ...
        if ch == "#":
            texto = ""
            while not self._at_end() and self._peek() != "\n":
                texto += self._advance()
            self._add(TokenType.COMENTARIO, texto, line, col)
            return

        # Operadores de dos caracteres (se revisan antes que los de uno)
        doble = ch + self._peek(1)
        dobles = {
            "==": TokenType.IGUAL_IGUAL,
            "!=": TokenType.DIFERENTE,
            "<=": TokenType.MENOR_IGUAL,
            ">=": TokenType.MAYOR_IGUAL,
        }
        if doble in dobles:
            self._advance()
            self._advance()
            self._add(dobles[doble], doble, line, col)
            return

        # Operadores de un caracter que pueden formar parte de uno doble
        if ch in "<>=!":
            self._advance()
            tipos = {
                "<": TokenType.MENOR,
                ">": TokenType.MAYOR,
                "=": TokenType.ASIGNACION,
                "!": TokenType.NO,
            }
            self._add(tipos[ch], ch, line, col)
            return

        # Delimitadores, agrupacion y operadores aritmeticos
        if ch in self.SIMBOLOS_SIMPLES:
            self._advance()
            self._add(self.SIMBOLOS_SIMPLES[ch], ch, line, col)
            return

        # Numeros
        if ch.isdigit():
            self._scan_number(line, col)
            return

        # Cadenas entre comillas dobles
        if ch == '"':
            self._scan_string(line, col)
            return

        # Identificadores y palabras reservadas
        if ch.isalpha() or ch == "_":
            self._scan_word(line, col)
            return

        # Cualquier otro caracter es un error lexico
        self._advance()
        self._add(TokenType.ERROR, ch, line, col)

    def _scan_number(self, line: int, col: int) -> None:
        lex = ""
        while self._peek().isdigit():
            lex += self._advance()
        # Parte decimal: solo si despues del punto viene un digito
        if self._peek() == "." and self._peek(1).isdigit():
            lex += self._advance()
            while self._peek().isdigit():
                lex += self._advance()
        self._add(TokenType.NUMERO, lex, line, col)

    def _scan_string(self, line: int, col: int) -> None:
        lex = self._advance()  # comilla de apertura
        while not self._at_end() and self._peek() not in '"\n':
            lex += self._advance()
        if self._peek() == '"':
            lex += self._advance()
            self._add(TokenType.CADENA, lex, line, col)
        else:
            # Cadena sin cerrar
            self._add(TokenType.ERROR, lex, line, col)

    def _scan_word(self, line: int, col: int) -> None:
        lex = ""
        while self._peek().isalnum() or self._peek() == "_":
            lex += self._advance()
        # Se consulta la tabla de palabras reservadas (incluye fin_si, fin_mientras,
        # fin_para y fin_repetir); si no esta, es un identificador.
        tipo = PALABRAS_RESERVADAS.get(lex.lower(), TokenType.ID)
        self._add(tipo, lex, line, col)
