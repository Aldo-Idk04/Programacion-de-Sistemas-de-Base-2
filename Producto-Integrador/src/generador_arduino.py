"""
generador_arduino.py - PASADA 2 sobre el arbol de parseo.

Recorre el mismo arbol que ya analizo el semantico y escribe el archivo
.ino. Consulta la TablaSimbolos para lo que no se puede saber mirando una
sola instruccion:

    #include <Servo.h>      <- solo si hubo algun servo en TODO el programa
    Servo servo_D9;
    void setup() {
      pinMode(13, OUTPUT);  <- todos los pines configurados
      servo_D9.attach(9);
    }

Esas lineas van ARRIBA del archivo pero solo se conocen despues de haber
leido el programa entero. Por eso hacen falta dos pasadas: la primera
(analizador_semantico.py) llena la tabla, esta la consulta.

No hay codigo intermedio: del arbol se pasa directo al codigo producto.

Uso directo:
    python src/generador_arduino.py tests/valid/programa1.ard
    python src/generador_arduino.py tests/valid/programa1.ard -o salida.ino
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                'generated'))

from ArduinoEspanolParserVisitor import ArduinoEspanolParserVisitor  # noqa: E402
from tabla_simbolos import (TablaSimbolos, DIRECCION_I2C,            # noqa: E402
                            COLUMNAS_LCD, FILAS_LCD)

VALORES = {'alto': 'HIGH', 'bajo': 'LOW'}


class GeneradorArduino(ArduinoEspanolParserVisitor):
    """
    Cada metodo escribe las lineas de su instruccion en self.cuerpo. La
    sangria se lleva en self.nivel para que los bloques salgan anidados.
    """

    def __init__(self, tabla: TablaSimbolos) -> None:
        self.tabla = tabla
        self.cuerpo = []
        self.nivel = 1          # el cuerpo vive dentro de loop()
        self.contador_repetir = 0

    # ── utilidades ───────────────────────────────────────────────

    def emitir(self, codigo: str) -> None:
        self.cuerpo.append('  ' * self.nivel + codigo)

    def pin_arduino(self, texto_pin: str) -> str:
        """
        '13' y 'D13' -> '13'  (los digitales van con el numero pelon)
        'A0'         -> 'A0'  (los analogicos conservan su nombre)
        """
        dato = self.tabla.normalizar_pin(texto_pin)
        if dato is None:
            return texto_pin
        clave, numero, tipo = dato
        return clave if tipo == 'analogico' else str(numero)

    @staticmethod
    def _texto(nodo) -> str:
        return nodo.getText().lower()

    def _milisegundos(self, ctx_numero, ctx_unidad) -> int:
        n = float(ctx_numero.getText())
        if self._texto(ctx_unidad) == 'segundos':
            n *= 1000
        return int(n)

    def _operando(self, ctx) -> str:
        """
        Un pin dentro de una condicion se traduce a LEERLO, no a su
        numero: 'si A0 > 512' es 'if (analogRead(A0) > 512)'.
        """
        if ctx.NUMERO() is not None or ctx.IDENTIFICADOR() is not None:
            return ctx.getText()
        pin = self.pin_arduino(ctx.getText())
        lectura = 'analogRead' if ctx.PIN_ANALOGICO() is not None \
            else 'digitalRead'
        return f"{lectura}({pin})"

    # ── instrucciones simples ────────────────────────────────────

    def visitInstrConfigPin(self, ctx):
        # El pinMode() no va aqui: va en setup(), y lo arma la tabla.
        return None

    def visitInstrEncender(self, ctx):
        pin = self.pin_arduino(ctx.pin().getText())
        self.emitir(f"digitalWrite({pin}, HIGH);")
        if ctx.duracion() is not None:
            ms = self._milisegundos(ctx.duracion().NUMERO(),
                                    ctx.duracion().unidadTiempo())
            self.emitir(f"delay({ms});")
            self.emitir(f"digitalWrite({pin}, LOW);")
        return None

    def visitInstrApagar(self, ctx):
        self.emitir(f"digitalWrite({self.pin_arduino(ctx.pin().getText())}, LOW);")
        return None

    def visitInstrEsperar(self, ctx):
        self.emitir(f"delay({self._milisegundos(ctx.NUMERO(), ctx.unidadTiempo())});")
        return None

    def visitInstrMoverServo(self, ctx):
        clave = self.tabla.normalizar_pin(ctx.pin().getText())[0]
        grados = int(float(ctx.NUMERO().getText()))
        self.emitir(f"servo_{clave}.write({grados});")
        return None

    def visitInstrLeer(self, ctx):
        var = ctx.IDENTIFICADOR().getText()
        simbolo = self.tabla.variables.get(var)
        pin = self.pin_arduino(ctx.pin().getText())
        lectura = 'analogRead' if simbolo and simbolo.pin_origen.startswith('A') \
            else 'digitalRead'
        self.emitir(f"{var} = {lectura}({pin});")
        return None

    def visitEscribirDigital(self, ctx):
        pin = self.pin_arduino(ctx.pin().getText())
        self.emitir(f"digitalWrite({pin}, {VALORES[self._texto(ctx.valorDigital())]});")
        return None

    def visitEscribirTexto(self, ctx):
        if ctx.CADENA() is not None:
            self.emitir("lcd.clear();")
            self.emitir("lcd.setCursor(0, 0);")
            self.emitir(f"lcd.print({ctx.CADENA().getText()});")
        else:
            self.emitir("lcd.setCursor(0, 1);")
            self.emitir(f"lcd.print({ctx.IDENTIFICADOR().getText()});")
        return None

    # ── bloques ──────────────────────────────────────────────────

    def visitInstrRepetir(self, ctx):
        veces = int(float(ctx.NUMERO().getText()))
        # Cada 'repetir' necesita su propia variable de control; si se
        # anidan dos con el mismo nombre, el .ino no compila.
        self.contador_repetir += 1
        i = f"i{self.contador_repetir}"

        self.emitir(f"for (int {i} = 0; {i} < {veces}; {i}++) {{")
        self.nivel += 1
        self.visit(ctx.listaInstrucciones())
        self.nivel -= 1
        self.emitir("}")
        return None

    def visitInstrSi(self, ctx):
        c = ctx.condicion()
        izq = self._operando(c.operando(0))
        op = c.operadorRelacional().getText()
        der = self._operando(c.operando(1))

        self.emitir(f"if ({izq} {op} {der}) {{")
        bloques = ctx.listaInstrucciones()
        self.nivel += 1
        self.visit(bloques[0])
        self.nivel -= 1

        if len(bloques) > 1:
            self.emitir("} else {")
            self.nivel += 1
            self.visit(bloques[1])
            self.nivel -= 1

        self.emitir("}")
        return None

    # ── ensamblado del archivo ───────────────────────────────────

    def generar(self, arbol, nombre_origen: str = 'programa.ard') -> str:
        self.visit(arbol)

        servos = self.tabla.servos()
        pantalla = self.tabla.usa_pantalla()

        L = [
            "// Generado automaticamente por ArduinoEspanol",
            f"// Fuente: {nombre_origen}",
            "",
        ]

        if servos:
            L.append("#include <Servo.h>")
        if pantalla:
            L.append("#include <Wire.h>")
            L.append("#include <LiquidCrystal_I2C.h>")
        if servos or pantalla:
            L.append("")

        for s in servos:
            L.append(f"Servo servo_{s.clave};")
        if pantalla:
            L.append(f"LiquidCrystal_I2C lcd({DIRECCION_I2C}, "
                     f"{COLUMNAS_LCD}, {FILAS_LCD});")
        if servos or pantalla:
            L.append("")

        # Las variables de 'leer sensor ... como' se declaran globales:
        # en ArduinoEspanol el ambito es unico, no hay variables locales.
        if self.tabla.variables:
            for v in sorted(self.tabla.variables.values(),
                            key=lambda x: x.linea):
                L.append(f"int {v.nombre} = 0;")
            L.append("")

        L.append("void setup() {")
        for linea in self.tabla.lineas_pinmode():
            L.append(f"  {linea}")
        for s in servos:
            L.append(f"  servo_{s.clave}.attach({s.numero});")
        if pantalla:
            L.append("  lcd.init();")
            L.append("  lcd.backlight();")
        L.append("}")
        L.append("")

        L.append("void loop() {")
        L.extend(self.cuerpo if self.cuerpo else ["  // sin instrucciones"])
        L.append("}")

        return "\n".join(L) + "\n"


# ── driver de prueba ─────────────────────────────────────────────

def _main() -> None:
    from pathlib import Path
    from antlr4 import InputStream, CommonTokenStream
    from antlr4.error.ErrorListener import ErrorListener
    from ArduinoEspanolLexer import ArduinoEspanolLexer
    from ArduinoEspanolParser import ArduinoEspanolParser
    from analizador_semantico import AnalizadorSemantico

    argumentos = [a for a in sys.argv[1:] if not a.startswith('-')]
    if not argumentos:
        print("\n  Uso: python src/generador_arduino.py <archivo.ard> "
              "[-o salida.ino]\n")
        sys.exit(1)

    ruta = argumentos[0]
    salida = argumentos[1] if '-o' in sys.argv and len(argumentos) > 1 else None
    fuente = Path(ruta).read_text(encoding='utf-8')

    class Silencio(ErrorListener):
        def __init__(self):
            super().__init__()
            self.errores = []

        def syntaxError(self, recognizer, sym, line, col, msg, e):
            self.errores.append(f"Linea {line}, col {col + 1}: {msg}")

    escucha = Silencio()
    lexer = ArduinoEspanolLexer(InputStream(fuente))
    lexer.removeErrorListeners()
    lexer.addErrorListener(escucha)
    parser = ArduinoEspanolParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(escucha)
    arbol = parser.programa()

    if escucha.errores:
        print("\n  Errores sintacticos; no se genera codigo:")
        for e in escucha.errores:
            print(f"    [!] {e}")
        sys.exit(1)

    tabla = AnalizadorSemantico().analizar(arbol)
    if tabla.hay_errores:
        print("\n  Errores semanticos; no se genera codigo:")
        for e in tabla.errores:
            print(f"    [!] {e}")
        sys.exit(1)

    codigo = GeneradorArduino(tabla).generar(arbol, os.path.basename(ruta))

    if salida:
        Path(salida).write_text(codigo, encoding='utf-8')
        print(f"\n  Escrito: {salida}\n")
    else:
        print()
        print(codigo)


if __name__ == '__main__':
    _main()
