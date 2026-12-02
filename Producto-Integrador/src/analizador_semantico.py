"""
analizador_semantico.py - PASADA 1 sobre el arbol de parseo.

Recorre el arbol que produjo ANTLR y llena la TablaSimbolos. No genera
codigo: solo acumula informacion y detecta errores de SENTIDO, los que la
gramatica no puede ver porque no tiene memoria de lo ya leido:

    encender led 13     <- sintacticamente perfecto, pero si nunca hubo
                           'configurar pin 13 como salida' el .ino no
                           funcionaria en la placa.

La PASADA 2 (generador_arduino.py) vuelve a recorrer el mismo arbol y ya
escribe el .ino, consultando la tabla que quedo aqui. Se hacen dos pasadas
porque los #include y las declaraciones globales van al principio del
archivo, pero solo se saben despues de haber leido todo el programa.

Uso directo:
    python src/analizador_semantico.py tests/valid/programa1.ard
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                'generated'))

from ArduinoEspanolParserVisitor import ArduinoEspanolParserVisitor  # noqa: E402
from tabla_simbolos import TablaSimbolos                              # noqa: E402


class AnalizadorSemantico(ArduinoEspanolParserVisitor):
    """
    Un metodo por cada regla de la gramatica que aporte algo. Las reglas
    que no se sobreescriben usan el visitChildren() heredado, que
    simplemente sigue bajando por el arbol.

    REGLA DE ORO: si una regla tiene instrucciones adentro (instrRepetir,
    instrSi), su metodo TIENE que terminar con visitChildren(ctx). Si no,
    el recorrido se corta ahi y todo lo que este dentro del bloque queda
    sin analizar, en silencio.
    """

    def __init__(self) -> None:
        self.tabla = TablaSimbolos()

    # ── utilidades ───────────────────────────────────────────────

    @staticmethod
    def _numero(nodo):
        """El token NUMERO llega como texto; puede ser entero o decimal."""
        texto = nodo.getText()
        return float(texto) if '.' in texto else int(texto)

    @staticmethod
    def _texto(nodo) -> str:
        """
        Las palabras clave son insensibles a mayusculas, asi que 'SALIDA'
        llega tal cual y la tabla espera 'salida'. Sin este .lower() los
        modos y componentes no casan.
        """
        return nodo.getText().lower()

    # ── declaracion de pines ─────────────────────────────────────

    def visitInstrConfigPin(self, ctx):
        # configurar pin 13 como salida
        self.tabla.declarar_pin(
            ctx.pin().getText(),
            self._texto(ctx.modo()),
            ctx.start.line,
        )
        return None

    # ── escritura sobre pines ────────────────────────────────────

    def visitInstrEncender(self, ctx):
        # encender led 13 [durante 500 ms]
        linea = ctx.start.line
        self.tabla.usar_pin(
            ctx.pin().getText(), 'escribir', linea,
            componente=self._texto(ctx.componente()),
        )
        if ctx.duracion() is not None:
            self._revisar_espera(self._numero(ctx.duracion().NUMERO()), linea)
        return None

    def visitInstrApagar(self, ctx):
        # apagar led 13
        self.tabla.usar_pin(
            ctx.pin().getText(), 'escribir', ctx.start.line,
            componente=self._texto(ctx.componente()),
        )
        return None

    def visitEscribirDigital(self, ctx):
        # escribir buzzer D6 alto
        # (el nombre viene de la etiqueta '# escribirDigital' de la gramatica)
        self.tabla.usar_pin(
            ctx.pin().getText(), 'escribir', ctx.start.line,
            componente=self._texto(ctx.componente()),
        )
        return None

    def visitInstrMoverServo(self, ctx):
        # mover servo D9 a 90 grados
        linea = ctx.start.line
        self.tabla.usar_pin(ctx.pin().getText(), 'escribir', linea,
                            componente='servo')
        self.tabla.validar_grados(self._numero(ctx.NUMERO()), linea)
        return None

    # ── pantalla ─────────────────────────────────────────────────

    def visitEscribirTexto(self, ctx):
        # escribir pantalla "Hola"   /   escribir pantalla temperatura
        #
        # No lleva pin: se asume LCD por I2C en el bus estandar (A4/A5 en
        # Uno). Por eso aqui no se llama usar_pin sino marcar_pantalla.
        linea = ctx.start.line
        self.tabla.marcar_pantalla(linea)
        if ctx.IDENTIFICADOR() is not None:
            self.tabla.usar_variable(ctx.IDENTIFICADOR().getText(), linea)
        return None

    # ── lectura y variables ──────────────────────────────────────

    def visitInstrLeer(self, ctx):
        # leer sensor en A0 como luz
        linea = ctx.start.line
        texto_pin = ctx.pin().getText()

        # El orden importa: primero se valida el pin, y solo se declara la
        # variable si el pin existe. Si no, un pin malo generaria dos
        # errores en cascada por la misma linea.
        simbolo = self.tabla.usar_pin(texto_pin, 'leer', linea,
                                      componente='sensor')
        if simbolo is not None:
            self.tabla.declarar_variable(
                ctx.IDENTIFICADOR().getText(), texto_pin, linea)
        return None

    def visitOperando(self, ctx):
        # Un lado de una comparacion: NUMERO | PIN_ANALOGICO |
        # PIN_DIGITAL | IDENTIFICADOR. Solo los dos ultimos importan aqui.
        linea = ctx.start.line
        if ctx.IDENTIFICADOR() is not None:
            self.tabla.usar_variable(ctx.IDENTIFICADOR().getText(), linea)
        elif ctx.PIN_ANALOGICO() is not None or ctx.PIN_DIGITAL() is not None:
            # Un pin en una condicion se traduce a leerlo, no a su numero.
            self.tabla.usar_pin(ctx.getText(), 'leer', linea)
        return None

    # ── tiempos ──────────────────────────────────────────────────

    def visitInstrEsperar(self, ctx):
        # esperar 500 ms
        self._revisar_espera(self._numero(ctx.NUMERO()), ctx.start.line)
        return None

    def _revisar_espera(self, cantidad, linea: int) -> None:
        if cantidad <= 0:
            self.tabla.advertencias.append(
                f"Linea {linea}: esperar {cantidad} no hace nada.")

    # ── bloques ──────────────────────────────────────────────────

    def visitInstrRepetir(self, ctx):
        # repetir 3 veces ... fin_repetir
        veces = self._numero(ctx.NUMERO())
        if veces <= 0:
            self.tabla.advertencias.append(
                f"Linea {ctx.start.line}: 'repetir {veces} veces' nunca "
                f"se ejecuta.")
        # OBLIGATORIO: sin esto, las instrucciones del bloque no se analizan.
        return self.visitChildren(ctx)

    # instrSi NO se sobreescribe a proposito: no aporta nada por si misma,
    # y el visitChildren() heredado ya recorre la condicion y las dos ramas.

    # ── entrada ──────────────────────────────────────────────────

    def analizar(self, arbol) -> TablaSimbolos:
        self.visit(arbol)
        self.tabla.finalizar()
        return self.tabla


# ── driver de prueba ─────────────────────────────────────────────

def _main() -> None:
    from pathlib import Path
    from antlr4 import InputStream, CommonTokenStream
    from antlr4.error.ErrorListener import ErrorListener
    from ArduinoEspanolLexer import ArduinoEspanolLexer
    from ArduinoEspanolParser import ArduinoEspanolParser

    if len(sys.argv) < 2:
        print("\n  Uso: python src/analizador_semantico.py <archivo.ard>\n")
        sys.exit(1)

    class Silencio(ErrorListener):
        def __init__(self):
            super().__init__()
            self.errores = []

        def syntaxError(self, recognizer, sym, line, col, msg, e):
            self.errores.append(f"Linea {line}, col {col + 1}: {msg}")

    ruta = sys.argv[1]
    fuente = Path(ruta).read_text(encoding='utf-8')

    escucha = Silencio()
    lexer = ArduinoEspanolLexer(InputStream(fuente))
    lexer.removeErrorListeners()
    lexer.addErrorListener(escucha)
    parser = ArduinoEspanolParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(escucha)

    arbol = parser.programa()
    print(f"\n  Archivo: {ruta}")

    if escucha.errores:
        print("  Hay errores sintacticos; el analisis semantico no corre.")
        for e in escucha.errores:
            print(f"    [!] {e}")
        sys.exit(1)

    tabla = AnalizadorSemantico().analizar(arbol)
    print()
    print(tabla.reporte())
    sys.exit(1 if tabla.hay_errores else 0)


if __name__ == '__main__':
    _main()
