"""
probar_parser.py - driver del analizador sintactico.

Uso:
    python tools/probar_parser.py tests/valid/programa1.ard
    python tools/probar_parser.py tests/valid/*.ard

Parsea el archivo con la gramatica generada por ANTLR y muestra el arbol
de parseo indentado, o los errores de sintaxis en espanol.

Codigo de salida 0 si todo parsea, 1 si hubo errores. Asi lo puedes meter
en un script o en CI.
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'src'))
sys.path.insert(0, str(RAIZ / 'src' / 'generated'))

from antlr4 import InputStream, CommonTokenStream          # noqa: E402
from antlr4.error.ErrorListener import ErrorListener        # noqa: E402
from antlr4.tree.Trees import Trees                         # noqa: E402

from ArduinoEspanolLexer import ArduinoEspanolLexer         # noqa: E402
from ArduinoEspanolParser import ArduinoEspanolParser       # noqa: E402


class EscuchaSintactica(ErrorListener):
    """Reemplaza el reporte a stderr de ANTLR por mensajes en espanol."""

    def __init__(self) -> None:
        super().__init__()
        self.errores = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        texto = offendingSymbol.text if offendingSymbol else '?'
        if texto == '\n':
            texto = 'fin de linea'
        elif texto == '<EOF>':
            texto = 'fin de archivo'
        self.errores.append(
            f"Linea {line}, col {column + 1}: no se esperaba '{texto}'. ({msg})"
        )


def arbol_indentado(nodo, parser, nivel: int = 0) -> str:
    """Arbol legible. toStringTree() de ANTLR sale en una sola linea ilegible."""
    sangria = '  ' * nivel
    etiqueta = Trees.getNodeText(nodo, recog=parser)

    if nodo.getChildCount() == 0:
        if etiqueta == '\n':
            etiqueta = "'\\n'"
        return f"{sangria}{etiqueta}\n"

    salida = f"{sangria}{etiqueta}\n"
    for i in range(nodo.getChildCount()):
        salida += arbol_indentado(nodo.getChild(i), parser, nivel + 1)
    return salida


def parsear(ruta: str, mostrar_arbol: bool = True) -> bool:
    fuente = Path(ruta).read_text(encoding='utf-8')

    escucha = EscuchaSintactica()

    lexer = ArduinoEspanolLexer(InputStream(fuente))
    lexer.removeErrorListeners()
    lexer.addErrorListener(escucha)

    parser = ArduinoEspanolParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(escucha)

    arbol = parser.programa()

    print(f"\n  Archivo: {ruta}")

    if escucha.errores:
        print("  " + "=" * 58)
        print("  ERRORES SINTACTICOS")
        print("  " + "=" * 58)
        for e in escucha.errores:
            print(f"  [!] {e}")
        print(f"\n  Total: {len(escucha.errores)} error(es)")
        return False

    print("  [OK] Sin errores sintacticos.")
    if mostrar_arbol:
        print("  " + "=" * 58)
        print("  ARBOL DE PARSEO")
        print("  " + "=" * 58)
        print(arbol_indentado(arbol, parser, nivel=1))
    return True


def main() -> None:
    if len(sys.argv) < 2:
        print("\n  Uso: python tools/probar_parser.py <archivo.ard> [...]")
        print("  Ejemplo: python tools/probar_parser.py tests/valid/programa1.ard\n")
        sys.exit(1)

    sin_arbol = '--sin-arbol' in sys.argv
    archivos = [a for a in sys.argv[1:] if not a.startswith('--')]

    ok = True
    for ruta in archivos:
        ok = parsear(ruta, mostrar_arbol=not sin_arbol) and ok

    print()
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
