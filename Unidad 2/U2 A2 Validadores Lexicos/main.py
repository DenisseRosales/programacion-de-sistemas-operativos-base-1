# ==============================================================================
# main.py - Punto de entrada y script de pruebas del analizador lexico
# Alumna: Rosales Denisse | Matricula: a2223330189
# Practica U2 A2: Extension de Validadores Lexicos en Token (sesion 10 de septiembre)
#
# Ejecucion:  python main.py
# ==============================================================================
from Scanner import Scanner
from Token import Token
from TokenTypes import TokenType, PALABRAS_RESERVADAS

CODIGO_PRUEBA = """# Programa de prueba del analizador lexico
contador = 10;
total = (contador + 5) * 2 - 3 / 1 % 4;

si contador >= 10 y total != 0:
    mover(arriba, rojo);
sino
    mover(abajo, azul);
fin_si

mientras contador > 0 o !listo:
    contador = contador - 1;
fin_mientras

para i = 0; i <= 3; i = i + 1:
    lista[i] = i;
fin_para

repetir 3:
    pintar{verde}, "hola";
fin_repetir
"""

# Metodo validador -> tipos de token que deben cumplirlo
VALIDADORES = {
    "is_plus": [TokenType.SUMA],
    "is_minus": [TokenType.RESTA],
    "is_multiply": [TokenType.MULTIPLICACION],
    "is_divide": [TokenType.DIVISION],
    "is_modulo": [TokenType.MODULO],
    "is_equal": [TokenType.IGUAL_IGUAL],
    "is_not_equal": [TokenType.DIFERENTE],
    "is_less": [TokenType.MENOR],
    "is_greater": [TokenType.MAYOR],
    "is_less_equal": [TokenType.MENOR_IGUAL],
    "is_greater_equal": [TokenType.MAYOR_IGUAL],
    "is_and": [TokenType.Y],
    "is_or": [TokenType.O],
    "is_not": [TokenType.NO],
    "is_colon": [TokenType.DOS_PUNTOS],
    "is_comma": [TokenType.COMA],
    "is_dot": [TokenType.PUNTO],
    "is_semicolon": [TokenType.PUNTO_COMA],
    "is_left_paren": [TokenType.PAREN_IZQ],
    "is_right_paren": [TokenType.PAREN_DER],
    "is_left_brace": [TokenType.LLAVE_IZQ],
    "is_right_brace": [TokenType.LLAVE_DER],
    "is_left_bracket": [TokenType.CORCHETE_IZQ],
    "is_right_bracket": [TokenType.CORCHETE_DER],
    "is_endif": [TokenType.FIN_SI],
    "is_endwhile": [TokenType.FIN_MIENTRAS],
    "is_endfor": [TokenType.FIN_PARA],
    "is_endrepeat": [TokenType.FIN_REPETIR],
}


def mostrar_tokens(tokens):
    print(f"{'Linea':<6} | {'Col':<4} | {'Tipo de Token':<16} | Lexema")
    print("-" * 52)
    for t in tokens:
        if t.is_eof():
            lexema = "(fin de archivo)"
        else:
            lexema = t.lexeme
        print(f"{t.line:<6} | {t.column:<4} | {t.type.name:<16} | {lexema}")


def prueba_escaneo():
    print("=== 1. ESCANEO DEL CODIGO FUENTE DE PRUEBA ===")
    tokens = Scanner(CODIGO_PRUEBA).scan_tokens()
    mostrar_tokens(tokens)
    errores = [t for t in tokens if t.type == TokenType.ERROR]
    print(f"\nTotal de tokens: {len(tokens)} | Errores lexicos: {len(errores)}")
    return tokens


def prueba_clasificacion(tokens):
    print("\n=== 2. CLASIFICACION CON LOS METODOS AUXILIARES ===")
    print(f"{'Lexema':<14} | {'Operador':<22} | {'Delimitador/Agrupacion':<22} | Cierre")
    print("-" * 74)
    for t in tokens:
        if t.is_eof() or t.is_comment():
            continue
        if t.is_arithmetic_operator():
            op = "aritmetico"
        elif t.is_comparison_operator():
            op = "comparacion"
        elif t.is_logical_operator():
            op = "logico"
        else:
            op = "-"
        if t.is_delimiter():
            sep = "delimitador"
        elif t.is_grouping():
            sep = "agrupacion"
        else:
            sep = "-"
        cierre = "fin de estructura" if t.is_end_keyword() else "-"
        if (op, sep, cierre) != ("-", "-", "-"):
            print(f"{t.lexeme:<14} | {op:<22} | {sep:<22} | {cierre}")


def prueba_validadores():
    print("\n=== 3. PRUEBA UNITARIA DE CADA VALIDADOR ===")
    todos = [t for tipos in VALIDADORES.values() for t in tipos]
    fallos = 0
    for metodo, tipos in VALIDADORES.items():
        for tipo in TokenType:
            token = Token(tipo, "x")
            esperado = tipo in tipos
            obtenido = getattr(token, metodo)()
            # Los validadores de palabras clave comparan tambien el lexema,
            # por eso se prueba con el lexema correcto para esos casos.
            if metodo in ("is_endif", "is_endwhile", "is_endfor", "is_endrepeat"):
                lexema = {"is_endif": "fin_si", "is_endwhile": "fin_mientras",
                          "is_endfor": "fin_para", "is_endrepeat": "fin_repetir"}[metodo]
                token = Token(tipo, lexema)
                obtenido = getattr(token, metodo)()
            if obtenido != esperado:
                fallos += 1
                print(f"[ERROR] {metodo}() con {tipo.name}: esperado={esperado}, obtenido={obtenido}")
    estado = "[OK]" if fallos == 0 else "[ERROR]"
    print(f"{estado} {len(VALIDADORES)} validadores probados contra {len(TokenType)} tipos "
          f"de token ({fallos} fallos).")
    return fallos


def prueba_palabras_cierre():
    print("\n=== 4. PALABRAS CLAVE DE CIERRE REGISTRADAS EN TokenType ===")
    cierres = {
        "fin_si": TokenType.FIN_SI,
        "fin_mientras": TokenType.FIN_MIENTRAS,
        "fin_para": TokenType.FIN_PARA,
        "fin_repetir": TokenType.FIN_REPETIR,
    }
    fallos = 0
    for lexema, esperado in cierres.items():
        registrado = PALABRAS_RESERVADAS.get(lexema)
        tokens = Scanner(lexema).scan_tokens()
        escaneado = tokens[0].type
        ok = registrado == esperado and escaneado == esperado
        fallos += 0 if ok else 1
        print(f"{'[OK]' if ok else '[ERROR]'} '{lexema}' -> {escaneado.name}")
    return fallos


def prueba_errores():
    print("\n=== 5. CARACTERES ILEGALES Y CADENAS SIN CERRAR ===")
    tokens = Scanner('x = 5 @ "abierta').scan_tokens()
    errores = [t for t in tokens if t.type == TokenType.ERROR]
    for e in errores:
        print(f"[ERROR] Linea {e.line}, columna {e.column}: {e.lexeme!r}")
    ok = len(errores) == 2
    print(f"{'[OK]' if ok else '[ERROR]'} Se detectaron {len(errores)} errores lexicos (se esperaban 2).")
    return 0 if ok else 1


if __name__ == "__main__":
    tokens = prueba_escaneo()
    prueba_clasificacion(tokens)
    total_fallos = prueba_validadores()
    total_fallos += prueba_palabras_cierre()
    total_fallos += prueba_errores()
    print("\n=== RESULTADO FINAL ===")
    print("[OK] Todas las pruebas pasaron." if total_fallos == 0
          else f"[ERROR] {total_fallos} pruebas fallaron.")
