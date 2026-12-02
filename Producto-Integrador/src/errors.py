"""
errors.py - para mostrar los errores que encuentre el lexer
"""

from typing import List
from tokens import Token, TokenTypes


# variables para el formato
ANCHO: int = 60
SEPARADOR: str = "=" * ANCHO


def imprimir_encabezado(titulo: str) -> None:
    """pone una rayita arriba y abajo del titulo"""
    print(SEPARADOR)
    print(f"  {titulo}")
    print(SEPARADOR)


def reportar_tokens(tokens: List[Token]) -> None:
    """imprime los tokens uno por uno con su numero"""
    imprimir_encabezado("ARDUINOESPAÑOL — TOKENS GENERADOS")
    for i, token in enumerate(tokens, start=1):
        print(f"  [{i:>3}] {token}")


def reportar_errores(errores: List[str]) -> None:
    """
    muestra la lista de errores que encontro el lexer
    si no hay, dice que todo esta ok
    """
    if errores:
        print()
        imprimir_encabezado("ERRORES LÉXICOS DETECTADOS")
        for error in errores:
            print(f"  [!] {error}")
        print()
        print(f"  Total de errores: {len(errores)}")
    else:
        print()
        print("  [OK] Sin errores léxicos.")


def resumen_tokens(tokens: List[Token]) -> None:
    """
    cuenta cuantos tokens hay de cada tipo para hacer el resumen al final
    """
    conteo: dict = {}
    for token in tokens:
        if token.tipo in (TokenTypes.NuevaLinea, TokenTypes.FinalCodigo):
            continue
        nombre = token.tipo.name
        conteo[nombre] = conteo.get(nombre, 0) + 1

    print()
    imprimir_encabezado("RESUMEN POR CATEGORÍA")
    for tipo, cantidad in sorted(conteo.items(), key=lambda x: -x[1]):
        print(f"  {tipo:<20} {cantidad:>3} ocurrencia(s)")
    total = sum(conteo.values())
    print(f"  {'─' * 28}")
    print(f"  {'TOTAL':<20} {total:>3} token(s)")
