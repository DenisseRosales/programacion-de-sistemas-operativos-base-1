# ==============================================================================
# Scanner.py - Analizador lexico con gestion de errores integrada
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A3: Integracion del Modulo de Gestion de Errores en un Scanner
#
# Cambio principal: el Scanner YA NO lanza excepciones de Python ante caracteres
# desconocidos, cadenas sin terminar o numeros mal formados. En su lugar invoca
# los metodos report_* del ErrorHandler y continua escaneando (recuperacion).
# ==============================================================================
from typing import Any, List, Optional

from TokenTypes import TokenType, PALABRAS_CLAVE
from Token import Token
from error_handler import ErrorHandler

LIMITE_IDENTIFICADOR = 31


class Scanner:
    def __init__(self, fuente: str, error_handler: Optional[ErrorHandler] = None):
        self.fuente = fuente
        self.tokens: List[Token] = []
        self.inicio = 0
        self.actual = 0
        self.linea = 1
        self.columna = 1
        self.posicion = 0

        # Inyeccion del manejador de errores
        self.error_handler = error_handler if error_handler is not None else ErrorHandler()

        # Posicion de inicio del lexema actual (para asignarla a cada token)
        self._linea_inicio = 1
        self._col_inicio = 1

    # ------------------------------------------------------------------
    # Utilidades de lectura
    # ------------------------------------------------------------------
    def is_at_end(self) -> bool:
        return self.actual >= len(self.fuente)

    def advance(self) -> str:
        c = self.fuente[self.actual]
        self.actual += 1
        self.posicion = self.actual
        self.columna += 1
        return c

    def peek(self) -> str:
        return "\0" if self.is_at_end() else self.fuente[self.actual]

    def peek_next(self) -> str:
        return "\0" if self.actual + 1 >= len(self.fuente) else self.fuente[self.actual + 1]

    def match(self, esperado: str) -> bool:
        if self.is_at_end() or self.fuente[self.actual] != esperado:
            return False
        self.advance()
        return True

    def add_token(self, tipo: TokenType, literal: Any = None) -> None:
        lexema = self.fuente[self.inicio:self.actual]
        self.tokens.append(Token(tipo, lexema, literal, self._linea_inicio,
                                 self._col_inicio, self.inicio))

    # ------------------------------------------------------------------
    # Escaneo principal
    # ------------------------------------------------------------------
    def scan_tokens(self) -> List[Token]:
        while not self.is_at_end():
            # Un error fatal detiene el analisis de inmediato
            if self.error_handler.has_fatal:
                break
            self.inicio = self.actual
            self._linea_inicio = self.linea
            self._col_inicio = self.columna
            self.scan_token()
        self.tokens.append(Token(TokenType.EOF, "", None, self.linea, self.columna, self.actual))
        return self.tokens

    def scan_token(self) -> None:
        c = self.advance()

        if c == '(': self.add_token(TokenType.PAREN_IZQ)
        elif c == ')': self.add_token(TokenType.PAREN_DER)
        elif c == '{': self.add_token(TokenType.LLAVE_IZQ)
        elif c == '}': self.add_token(TokenType.LLAVE_DER)
        elif c == '[': self.add_token(TokenType.CORCHETE_IZQ)
        elif c == ']': self.add_token(TokenType.CORCHETE_DER)
        elif c == ',': self.add_token(TokenType.COMA)
        elif c == '.': self.add_token(TokenType.PUNTO)
        elif c == ';': self.add_token(TokenType.PUNTO_COMA)
        elif c == ':': self.add_token(TokenType.DOS_PUNTOS)
        elif c == '=':
            self.add_token(TokenType.IGUAL if self.match('=') else TokenType.ASIGNACION)
        elif c == '!':
            self.add_token(TokenType.DIFERENTE if self.match('=') else TokenType.NOT)
        elif c == '<':
            self.add_token(TokenType.MENOR_IGUAL if self.match('=') else TokenType.MENOR)
        elif c == '>':
            self.add_token(TokenType.MAYOR_IGUAL if self.match('=') else TokenType.MAYOR)
        elif c == '+': self.add_token(TokenType.SUMA)
        elif c == '-': self.add_token(TokenType.RESTA)
        elif c == '*': self.add_token(TokenType.MULTIPLICACION)
        elif c == '/':
            if self.match('/'):
                # Comentario de una linea: se ignora hasta el final de la linea
                while self.peek() != '\n' and not self.is_at_end():
                    self.advance()
            else:
                self.add_token(TokenType.DIVISION)
        elif c == '%': self.add_token(TokenType.MODULO)
        elif c in ' \t\r':
            pass
        elif c == '\n':
            self.add_token(TokenType.NUEVA_LINEA)
            self.linea += 1
            self.columna = 1
        elif c == '"':
            self.string()
        elif c.isdigit():
            self.number()
        elif c.isalpha() or c == '_':
            self.identifier()
        else:
            # En lugar de lanzar una excepcion, se reporta al error_handler
            col_error = max(1, self.columna - 1)
            self.error_handler.report_unknown_char(c, self.linea, col_error, self.inicio)

    # ------------------------------------------------------------------
    # Cadenas
    # ------------------------------------------------------------------
    def string(self) -> None:
        # 1. Capturar la posicion exacta de la comilla de apertura (")
        linea_inicio = self.linea
        col_inicio = max(1, self.columna - 1)
        pos_inicio = self.inicio

        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.linea += 1
                self.columna = 0  # advance() lo deja en 1 para el siguiente caracter
            self.advance()

        if self.is_at_end():
            # Se pasa la linea y columna donde se abrio la cadena
            self.error_handler.report_unterminated_string(
                linea=linea_inicio,
                columna=col_inicio,
                posicion=pos_inicio,
            )
            return

        self.advance()  # comilla de cierre
        value = self.fuente[self.inicio + 1:self.actual - 1]
        self.add_token(TokenType.CADENA, value)

    # ------------------------------------------------------------------
    # Numeros
    # ------------------------------------------------------------------
    def number(self) -> None:
        col_inicio = max(1, self.columna - 1)
        while self.peek().isdigit():
            self.advance()
        if self.peek() == '.' and self.peek_next().isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()

        # Un numero pegado a letras (por ejemplo 12abc) es un numero mal formado
        if self.peek().isalpha() or self.peek() == '_':
            while self.peek().isalnum() or self.peek() == '_':
                self.advance()
            lexema = self.fuente[self.inicio:self.actual]
            self.error_handler.report_malformed_number(lexema, self.linea, col_inicio, self.inicio)
            return

        texto = self.fuente[self.inicio:self.actual]
        self.add_token(TokenType.NUMERO, float(texto) if '.' in texto else int(texto))

    # ------------------------------------------------------------------
    # Identificadores y palabras clave
    # ------------------------------------------------------------------
    def identifier(self) -> None:
        col_inicio = max(1, self.columna - 1)
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()
        texto = self.fuente[self.inicio:self.actual]
        tipo = PALABRAS_CLAVE.get(texto.lower(), TokenType.ID)
        if tipo == TokenType.ID and len(texto) > LIMITE_IDENTIFICADOR:
            self.error_handler.report_long_identifier(texto, self.linea, col_inicio,
                                                      self.inicio, LIMITE_IDENTIFICADOR)
        self.add_token(tipo)
