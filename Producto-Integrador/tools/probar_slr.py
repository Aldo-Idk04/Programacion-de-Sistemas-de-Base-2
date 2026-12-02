"""
probar_slr.py - corre el analizador ASCENDENTE SLR(1) sobre un .ard.

Uso:
    python tools/probar_slr.py tests/valid/programa1.ard
    python tools/probar_slr.py tests/valid/programa1.ard --tokens
    python tools/probar_slr.py --tablas

Usa el lexer de ANTLR para obtener los tokens y despues los analiza con
el SLR propio, que es independiente de ANTLR. El parser descendente de
ANTLR no interviene: aqui el arbol se reconoce de abajo hacia arriba.
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'src'))
sys.path.insert(0, str(RAIZ / 'src' / 'generated'))

from antlr4 import InputStream, Token as AntlrToken          # noqa: E402
from ArduinoEspanolLexer import ArduinoEspanolLexer           # noqa: E402

from analizador_slr import (cargar, AnalizadorSLR,            # noqa: E402
                            reporte_gramatica, reporte_conjuntos,
                            reporte_tabla, reporte_traza)

# Trivia que no llega al analizador sintactico.
IGNORADOS = {'WS', 'COMENTARIO_BLOQUE', 'COMENTARIO_NUMERAL',
             'COMENTARIO_LINEA'}

# Se colapsan en el terminal sintetico SEP.
SEPARADORES = {'NUEVA_LINEA', 'PUNTO_COMA'}


def terminales_desde(fuente: str):
    """
    Convierte el texto en la lista de terminales que espera la gramatica
    BNF. Tres normalizaciones:

      1. saltos de linea y ';' consecutivos -> un solo SEP
      2. se quitan los SEP iniciales (lineas en blanco al principio)
      3. se agrega un SEP final si el archivo no termina con salto

    Eso es lo que convierte el separador en terminador y deja la
    gramatica libre de conflictos.
    """
    lexer = ArduinoEspanolLexer(InputStream(fuente))
    nombres = lexer.symbolicNames

    salida = []
    while True:
        t = lexer.nextToken()
        if t.type == AntlrToken.EOF:
            break
        nombre = nombres[t.type] if t.type < len(nombres) else '<INVALID>'

        if nombre in IGNORADOS:
            continue
        if nombre in SEPARADORES:
            if salida and salida[-1] != 'SEP':
                salida.append('SEP')
            continue
        salida.append(nombre)

    while salida and salida[0] == 'SEP':
        salida.pop(0)
    if salida and salida[-1] != 'SEP':
        salida.append('SEP')

    return salida


def main() -> None:
    g, tabla = cargar()

    if '--tablas' in sys.argv:
        print()
        print(reporte_gramatica(g))
        print(reporte_conjuntos(g))
        print(reporte_tabla(tabla))
        sys.exit(1 if tabla.hay_conflictos else 0)

    archivos = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not archivos:
        print("\n  Uso: python tools/probar_slr.py <archivo.ard>")
        print("       python tools/probar_slr.py --tablas\n")
        sys.exit(1)

    if tabla.hay_conflictos:
        print("\n  [!] La gramatica tiene conflictos; revisa --tablas.\n")
        sys.exit(1)

    todo_bien = True
    for ruta in archivos:
        fuente = Path(ruta).read_text(encoding='utf-8')
        entrada = terminales_desde(fuente)

        print(f"\n  Archivo: {ruta}")
        print(f"  Terminales: {len(entrada)}")

        if '--tokens' in sys.argv:
            print(f"\n  {' '.join(entrada)}\n")

        exito, traza, errores = AnalizadorSLR(tabla).analizar(entrada)
        print()
        print(reporte_traza(traza, errores, exito))
        todo_bien = todo_bien and exito

    sys.exit(0 if todo_bien else 1)


if __name__ == '__main__':
    main()
