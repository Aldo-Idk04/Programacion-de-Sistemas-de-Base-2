"""
main.py - punto de entrada del compilador ArduinoEspanol.

Pipeline completo sobre un archivo .ard:

    FASE 1  Analisis lexico       (ANTLR)   -> tokens
    FASE 2  Analisis sintactico   (ANTLR)   -> arbol de parseo
    FASE 3  Analisis semantico    (visitor) -> tabla de simbolos
    FASE 4  Generacion de codigo  (visitor) -> archivo .ino

No hay fase de codigo intermedio: del arbol se pasa directo al codigo
producto. Cada fase se detiene si la anterior encontro errores, porque
analizar algo que ya se sabe mal no aporta informacion util.

Uso:
    python src/main.py archivo.ard                 pipeline completo
    python src/main.py archivo.ard -o salida.ino   ademas escribe el .ino
    python src/main.py archivo.ard --solo-lexico
    python src/main.py archivo.ard --hasta-semantico
    python src/main.py archivo.ard --arbol         muestra el arbol
    python src/main.py archivo.ard --slr           analisis ascendente

Codigo de salida 0 si el programa es valido, 1 si tiene errores.
"""

import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, 'generated'))

from lexer_antlr import LexerAntlr as Lexer
from errors import (reportar_tokens, reportar_errores, resumen_tokens,
                    imprimir_encabezado)


def leer_archivo(ruta: str) -> str:
    with open(ruta, 'r', encoding='utf-8') as f:
        return f.read()


# ── FASE 1: LEXICO ───────────────────────────────────────────────

def fase_lexica(fuente: str):
    """Devuelve (tokens, errores). Reutiliza los reportes de errors.py."""
    lexer = Lexer(fuente)
    tokens = lexer.escanear_tokens()

    reportar_tokens(tokens)
    reportar_errores(lexer.errores)
    resumen_tokens(tokens)

    return tokens, lexer.errores


# ── FASE 2: SINTACTICO ───────────────────────────────────────────

class _EscuchaSintactica:
    """
    Recolecta los errores del parser en espanol, en vez de dejar que
    ANTLR los escupa a stderr en ingles.
    """

    def __init__(self):
        self.errores = []

    def syntaxError(self, recognizer, sym, line, column, msg, e):
        texto = sym.text if sym is not None else '?'
        if texto == '\n':
            texto = 'fin de linea'
        elif texto == '<EOF>':
            texto = 'fin de archivo'
        self.errores.append(
            f"Linea {line}, col {column + 1}: no se esperaba '{texto}'. ({msg})")

    # resto del contrato de ErrorListener, sin uso aqui
    def reportAmbiguity(self, *a):
        pass

    def reportAttemptingFullContext(self, *a):
        pass

    def reportContextSensitivity(self, *a):
        pass


def fase_sintactica(fuente: str, mostrar_arbol: bool = False):
    """Devuelve (arbol, errores). El arbol es None si hubo errores."""
    from antlr4 import InputStream, CommonTokenStream
    from antlr4.tree.Trees import Trees
    from ArduinoEspanolLexer import ArduinoEspanolLexer
    from ArduinoEspanolParser import ArduinoEspanolParser

    imprimir_encabezado("FASE 2 - ANALISIS SINTACTICO")

    escucha = _EscuchaSintactica()

    lexer = ArduinoEspanolLexer(InputStream(fuente))
    lexer.removeErrorListeners()
    lexer.addErrorListener(escucha)

    parser = ArduinoEspanolParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(escucha)

    arbol = parser.programa()

    if escucha.errores:
        print(f"\n  Se encontraron {len(escucha.errores)} error(es):\n")
        for e in escucha.errores:
            print(f"  [!] {e}")
        print()
        return None, escucha.errores

    print("\n  [OK] Sin errores sintacticos. Arbol construido.\n")

    if mostrar_arbol:
        imprimir_encabezado("ARBOL DE PARSEO")
        print()
        print(_arbol_indentado(arbol, parser, Trees, nivel=1))

    return arbol, []


def _arbol_indentado(nodo, parser, Trees, nivel: int = 0) -> str:
    """toStringTree() de ANTLR sale en una sola linea ilegible."""
    sangria = '  ' * nivel
    etiqueta = Trees.getNodeText(nodo, recog=parser)

    if nodo.getChildCount() == 0:
        if etiqueta == '\n':
            etiqueta = "'\\n'"
        return f"{sangria}{etiqueta}\n"

    salida = f"{sangria}{etiqueta}\n"
    for i in range(nodo.getChildCount()):
        salida += _arbol_indentado(nodo.getChild(i), parser, Trees, nivel + 1)
    return salida


# ── FASE 3: SEMANTICO ────────────────────────────────────────────

def fase_semantica(arbol):
    """Devuelve la tabla de simbolos ya llena y validada."""
    from analizador_semantico import AnalizadorSemantico

    imprimir_encabezado("FASE 3 - ANALISIS SEMANTICO")

    tabla = AnalizadorSemantico().analizar(arbol)
    print()
    print(tabla.reporte())
    return tabla


# ── FASE 4: GENERACION DE CODIGO ─────────────────────────────────

def fase_generacion(arbol, tabla, nombre_origen: str, salida: str = None):
    """Escribe el .ino. Devuelve el codigo generado."""
    from generador_arduino import GeneradorArduino

    imprimir_encabezado("FASE 4 - GENERACION DE CODIGO")

    codigo = GeneradorArduino(tabla).generar(arbol, nombre_origen)

    if salida:
        with open(salida, 'w', encoding='utf-8') as f:
            f.write(codigo)
        print(f"\n  [OK] Codigo escrito en: {salida}")
        print(f"  {len(codigo.splitlines())} lineas de Arduino (.ino)\n")

    print()
    for linea in codigo.splitlines():
        print(f"  {linea}")
    print()
    return codigo


# ── ORQUESTACION ─────────────────────────────────────────────────

def ejecutar(ruta_archivo: str, solo_lexico: bool, hasta_semantico: bool,
             mostrar_arbol: bool, con_slr: bool, salida: str) -> int:
    if not os.path.isfile(ruta_archivo):
        print(f"\n  [ERROR] No se encontró el archivo: {ruta_archivo}")
        print("  Uso: python src/main.py <archivo.ard>\n")
        return 1

    print()
    print(f"  Archivo : {os.path.abspath(ruta_archivo)}")
    print()

    fuente = leer_archivo(ruta_archivo)

    # FASE 1
    tokens, errores_lexicos = fase_lexica(fuente)
    if errores_lexicos:
        print("\n  Se detuvo tras la fase lexica: hay caracteres invalidos.\n")
        return 1
    if solo_lexico:
        print()
        return 0

    # FASE 2
    arbol, errores_sintacticos = fase_sintactica(fuente, mostrar_arbol)
    if errores_sintacticos:
        print("  Se detuvo tras la fase sintactica.\n")
        return 1

    if con_slr and not fase_slr(fuente):
        return 1

    # FASE 3
    tabla = fase_semantica(arbol)
    if tabla.hay_errores:
        print("  Se detuvo tras la fase semantica: no se genera codigo.\n")
        return 1
    if hasta_semantico:
        return 0

    # FASE 4
    fase_generacion(arbol, tabla, os.path.basename(ruta_archivo), salida)
    return 0


# ── EXTRA: analisis ascendente SLR(1) ────────────────────────────

def fase_slr(fuente: str) -> bool:
    """
    Analiza la misma entrada con el SLR propio, que es ASCENDENTE e
    independiente de ANTLR. No produce arbol: produce la traza de
    desplazamiento-reduccion.
    """
    sys.path.insert(0, os.path.join(os.path.dirname(AQUI), 'tools'))
    from analizador_slr import cargar, AnalizadorSLR, reporte_traza
    from probar_slr import terminales_desde

    imprimir_encabezado("EXTRA - ANALISIS ASCENDENTE SLR(1)")

    g, tabla = cargar()
    if tabla.hay_conflictos:
        print(f"\n  [!] La gramatica tiene {len(tabla.conflictos)} "
              f"conflicto(s).\n")
        return False

    entrada = terminales_desde(fuente)
    print(f"\n  Terminales: {len(entrada)}   Estados: {len(tabla.estados)}   "
          f"Producciones: {len(g.producciones)}\n")

    exito, traza, errores = AnalizadorSLR(tabla).analizar(entrada)
    print(reporte_traza(traza, errores, exito))
    return exito


def main() -> None:
    banderas = {a for a in sys.argv[1:] if a.startswith('-')}
    sueltos = [a for a in sys.argv[1:] if not a.startswith('-')]

    salida = None
    if '-o' in sys.argv:
        i = sys.argv.index('-o')
        if i + 1 < len(sys.argv):
            salida = sys.argv[i + 1]
            if salida in sueltos:
                sueltos.remove(salida)

    if not sueltos:
        print("\n  [ERROR] Debes especificar un archivo .ard")
        print("  Uso: python src/main.py <archivo.ard> [-o salida.ino]")
        print("       [--solo-lexico] [--hasta-semantico] [--arbol] [--slr]")
        print("  Ejemplo: python src/main.py tests/valid/programa1.ard\n")
        sys.exit(1)

    sys.exit(ejecutar(
        sueltos[0],
        solo_lexico='--solo-lexico' in banderas,
        hasta_semantico='--hasta-semantico' in banderas,
        mostrar_arbol='--arbol' in banderas,
        con_slr='--slr' in banderas,
        salida=salida,
    ))


if __name__ == '__main__':
    main()
