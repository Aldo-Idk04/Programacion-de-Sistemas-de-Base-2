"""
pruebas.py - bateria de regresion del compilador completo.

Uso:
    python tools/pruebas.py
    python tools/pruebas.py -v      # muestra los errores de cada caso

Corre cuatro grupos, cada uno con su expectativa:

    tests/valid/                debe pasar las 4 fases y generar codigo
    tests/invalid/lexico/       debe fallar en la FASE 1
    tests/invalid/sintactico/   debe pasar la 1 y fallar en la FASE 2
    tests/invalid/semantico/    debe pasar la 1 y 2, y fallar en la FASE 3

Lo importante no es solo que un caso invalido falle, sino que falle en la
FASE CORRECTA. Si un archivo de semantico/ fallara en la fase sintactica,
no estaria probando lo que dice probar.

Codigo de salida 0 si todo cumple su expectativa, 1 si algo no.
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'src'))
sys.path.insert(0, str(RAIZ / 'src' / 'generated'))

from antlr4 import InputStream, CommonTokenStream                  # noqa: E402
from antlr4.error.ErrorListener import ErrorListener                # noqa: E402

from ArduinoEspanolLexer import ArduinoEspanolLexer                 # noqa: E402
from ArduinoEspanolParser import ArduinoEspanolParser               # noqa: E402
from lexer_antlr import LexerAntlr                                  # noqa: E402
from analizador_semantico import AnalizadorSemantico                # noqa: E402
from generador_arduino import GeneradorArduino                      # noqa: E402


class Recolector(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errores = []

    def syntaxError(self, recognizer, sym, line, col, msg, e):
        self.errores.append(f"linea {line}, col {col + 1}: {msg}")


def analizar(ruta: Path):
    """
    Corre el pipeline y devuelve (fase_que_fallo, errores).
    fase_que_fallo es 'lexico', 'sintactico', 'semantico' o None.
    """
    fuente = ruta.read_text(encoding='utf-8')

    # FASE 1
    lexer_propio = LexerAntlr(fuente)
    lexer_propio.escanear_tokens()
    if lexer_propio.errores:
        return 'lexico', lexer_propio.errores

    # FASE 2
    recolector = Recolector()
    lexer = ArduinoEspanolLexer(InputStream(fuente))
    lexer.removeErrorListeners()
    lexer.addErrorListener(recolector)
    parser = ArduinoEspanolParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(recolector)
    arbol = parser.programa()
    if recolector.errores:
        return 'sintactico', recolector.errores

    # FASE 3
    tabla = AnalizadorSemantico().analizar(arbol)
    if tabla.hay_errores:
        return 'semantico', tabla.errores

    # FASE 4 - se genera para comprobar que no truena
    GeneradorArduino(tabla).generar(arbol, ruta.name)
    return None, []


def correr_grupo(carpeta: Path, fase_esperada, verboso: bool):
    """fase_esperada None significa 'debe pasar todas las fases'."""
    if not carpeta.is_dir():
        print(f"  [!] no existe la carpeta {carpeta}")
        return 0, 1

    archivos = sorted(carpeta.glob('*.ard'))
    if not archivos:
        print(f"  (sin archivos en {carpeta})")
        return 0, 0

    bien = mal = 0
    for ruta in archivos:
        fase, errores = analizar(ruta)

        if fase == fase_esperada:
            bien += 1
            detalle = ("pasa las 4 fases" if fase is None
                       else f"falla en {fase} ({len(errores)})")
            print(f"  [OK]    {ruta.name:<30} {detalle}")
        else:
            mal += 1
            if fase_esperada is None:
                motivo = f"deberia pasar, pero falla en {fase}"
            elif fase is None:
                motivo = f"deberia fallar en {fase_esperada}, pero pasa limpio"
            else:
                motivo = f"deberia fallar en {fase_esperada}, falla en {fase}"
            print(f"  [FALLA] {ruta.name:<30} {motivo}")

        if verboso and errores:
            for e in errores:
                print(f"            - {e}")

    return bien, mal


def main() -> None:
    verboso = '-v' in sys.argv or '--verboso' in sys.argv
    ancho = 72

    print("\n" + "=" * ancho)
    print("  BATERIA DEL COMPILADOR ARDUINOESPANOL")
    print("=" * ancho)

    grupos = [
        ("VALIDOS  (deben pasar las 4 fases)",
         RAIZ / 'tests' / 'valid', None),
        ("INVALIDOS LEXICOS  (deben fallar en la fase 1)",
         RAIZ / 'tests' / 'invalid' / 'lexico', 'lexico'),
        ("INVALIDOS SINTACTICOS  (deben fallar en la fase 2)",
         RAIZ / 'tests' / 'invalid' / 'sintactico', 'sintactico'),
        ("INVALIDOS SEMANTICOS  (deben fallar en la fase 3)",
         RAIZ / 'tests' / 'invalid' / 'semantico', 'semantico'),
    ]

    bien = mal = 0
    for titulo, carpeta, esperada in grupos:
        print(f"\n  {titulo}")
        b, m = correr_grupo(carpeta, esperada, verboso)
        bien += b
        mal += m

    print("\n" + "=" * ancho)
    print(f"  {bien} de {bien + mal} pruebas cumplen su expectativa.")
    if mal:
        print(f"  {mal} fallo(s). Corre con -v para ver el detalle.")
    print("=" * ancho + "\n")

    sys.exit(0 if mal == 0 else 1)


if __name__ == '__main__':
    main()
