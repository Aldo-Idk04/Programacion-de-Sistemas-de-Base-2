"""
probar_descendente.py - muestra el ANALISIS DESCENDENTE de ANTLR paso a paso.

Es la contraparte de tools/probar_slr.py. Mientras aquel muestra como el
SLR construye el arbol de las hojas hacia la raiz (ascendente), este
muestra como ANTLR lo construye de la raiz hacia las hojas (descendente).

Uso:
    python tools/probar_descendente.py tests/valid/programa1.ard
    python tools/probar_descendente.py tests/valid/programa1.ard --arbol
    python tools/probar_descendente.py tests/valid/programa1.ard --resumen

Que se ve en la traza:

    entra   -> ANTLR apuesta a que lo que sigue es esa regla y "baja"
               un nivel para comprobarlo
    consume -> la apuesta se confirmo: se traga el token
    sale    -> la regla quedo completa y se "sube" al nivel anterior

La sangria es la profundidad del arbol. La columna SIGUIENTE es el token
que el analizador esta mirando SIN haberlo consumido: eso es lo que lo
hace predictivo.
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'src'))
sys.path.insert(0, str(RAIZ / 'src' / 'generated'))

from antlr4 import InputStream, CommonTokenStream                 # noqa: E402
from antlr4.error.ErrorListener import ErrorListener               # noqa: E402
from antlr4.tree.Tree import ParseTreeListener                     # noqa: E402
from antlr4.tree.Trees import Trees                                # noqa: E402

from ArduinoEspanolLexer import ArduinoEspanolLexer                # noqa: E402
from ArduinoEspanolParser import ArduinoEspanolParser              # noqa: E402


def _visible(texto: str) -> str:
    """Los saltos de linea son tokens del lenguaje; hay que poder verlos."""
    if texto in ('\n', '\r\n'):
        return "'\\n'"
    if texto == '<EOF>':
        return 'FIN'
    return f"'{texto}'"


class TrazaDescendente(ParseTreeListener):
    """ANTLR avisa cada vez que entra y sale de una regla."""

    def __init__(self, parser):
        self.parser = parser
        self.filas = []
        self.profundidad = 0
        self.prof_maxima = 0
        self.reglas = 0
        self.tokens = 0

    def _anotar(self, accion, nombre, prof):
        try:
            siguiente = _visible(self.parser.getCurrentToken().text)
        except Exception:
            siguiente = '?'
        self.filas.append({
            'paso': len(self.filas) + 1,
            'prof': prof,
            'accion': accion,
            'nombre': nombre,
            'siguiente': siguiente,
        })

    def enterEveryRule(self, ctx):
        self._anotar('entra', self.parser.ruleNames[ctx.getRuleIndex()],
                     self.profundidad)
        self.profundidad += 1
        self.prof_maxima = max(self.prof_maxima, self.profundidad)
        self.reglas += 1

    def exitEveryRule(self, ctx):
        self.profundidad -= 1
        self._anotar('sale', self.parser.ruleNames[ctx.getRuleIndex()],
                     self.profundidad)

    def visitTerminal(self, nodo):
        self._anotar('consume', _visible(nodo.getText()), self.profundidad)
        self.tokens += 1

    def visitErrorNode(self, nodo):
        self._anotar('ERROR', _visible(nodo.getText()), self.profundidad)


class Recolector(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errores = []

    def syntaxError(self, recognizer, sym, line, col, msg, e):
        texto = sym.text if sym is not None else '?'
        if texto == '\n':
            texto = 'fin de linea'
        elif texto == '<EOF>':
            texto = 'fin de archivo'
        self.errores.append(
            f"Linea {line}, col {col + 1}: no se esperaba '{texto}'. ({msg})")


def arbol_indentado(nodo, parser, nivel=0) -> str:
    sangria = '  ' * nivel
    etiqueta = Trees.getNodeText(nodo, recog=parser)
    if nodo.getChildCount() == 0:
        return f"{sangria}{_visible(etiqueta)}\n"
    salida = f"{sangria}{etiqueta}\n"
    for i in range(nodo.getChildCount()):
        salida += arbol_indentado(nodo.getChild(i), parser, nivel + 1)
    return salida


def analizar(ruta: str, mostrar_arbol: bool, solo_resumen: bool) -> bool:
    fuente = Path(ruta).read_text(encoding='utf-8')

    recolector = Recolector()
    lexer = ArduinoEspanolLexer(InputStream(fuente))
    lexer.removeErrorListeners()
    lexer.addErrorListener(recolector)

    parser = ArduinoEspanolParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(recolector)

    traza = TrazaDescendente(parser)
    parser.addParseListener(traza)

    arbol = parser.programa()

    ancho = 92
    print(f"\n  Archivo: {ruta}")

    if recolector.errores:
        print("\n  " + "=" * ancho)
        print("  ERRORES SINTACTICOS")
        print("  " + "=" * ancho)
        for e in recolector.errores:
            print(f"  [!] {e}")
        print()
        return False

    if not solo_resumen:
        print("\n  " + "=" * ancho)
        print("  TRAZA DE ANALISIS DESCENDENTE  (ANTLR, de la raiz a las hojas)")
        print("  " + "=" * ancho)
        print(f"\n  {'PASO':<7}{'PROF':<6}{'ACCION / REGLA':<48}SIGUIENTE")
        print("  " + "-" * ancho)
        for f in traza.filas:
            etiqueta = '  ' * f['prof'] + f"{f['accion']} {f['nombre']}"
            print(f"  {f['paso']:<7}{f['prof']:<6}{etiqueta[:46]:<48}"
                  f"{f['siguiente']}")
        print()

    print("  " + "-" * ancho)
    print(f"  Pasos: {len(traza.filas)}   "
          f"Reglas aplicadas: {traza.reglas}   "
          f"Tokens consumidos: {traza.tokens}   "
          f"Profundidad maxima: {traza.prof_maxima}")
    print("  [OK] Cadena ACEPTADA por el analizador descendente.\n")

    if mostrar_arbol:
        print("  " + "=" * ancho)
        print("  ARBOL DE PARSEO RESULTANTE")
        print("  " + "=" * ancho)
        print()
        print(arbol_indentado(arbol, parser, nivel=1))

    return True


def main() -> None:
    banderas = {a for a in sys.argv[1:] if a.startswith('--')}
    archivos = [a for a in sys.argv[1:] if not a.startswith('--')]

    if not archivos:
        print("\n  Uso: python tools/probar_descendente.py <archivo.ard> "
              "[--arbol] [--resumen]\n")
        sys.exit(1)

    ok = True
    for ruta in archivos:
        ok = analizar(ruta, '--arbol' in banderas,
                      '--resumen' in banderas) and ok
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
