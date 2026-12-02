"""
tabla_simbolos.py - tabla de simbolos y validacion semantica de ArduinoEspanol.

El parser dice si una frase esta bien CONSTRUIDA. Este modulo dice si TIENE
SENTIDO: que los pines esten configurados antes de usarse, que el modo
coincida con la operacion, que las variables existan.

No depende de ANTLR. El visitor lo llena llamando a declarar_* y usar_*,
pero se puede probar solo (ver el bloque __main__ al final).

Ambito: UNICO Y GLOBAL. ArduinoEspanol no tiene funciones ni variables
locales, asi que una variable declarada dentro de un 'repetir' o un 'si'
sigue existiendo despues. Si algun dia agregas funciones, esto se convierte
en una pila de ambitos.
"""

from dataclasses import dataclass, field
from typing import Optional, Dict, List


# Pines que Arduino Uno puede usar. Cambia estos rangos si el destino
# es otra placa (Mega llega a D53, Nano tiene A0-A7).
MAX_PIN_DIGITAL = 13
MAX_PIN_ANALOGICO = 5

# Rango fisico de un servo estandar.
MIN_GRADOS = 0
MAX_GRADOS = 180

# La pantalla se asume LCD por I2C, que en Arduino Uno ocupa A4 (SDA) y
# A5 (SCL). Por eso 'escribir pantalla' no pide pin en la gramatica.
# La contra es que esos dos pines quedan reservados, y eso se valida.
PINES_I2C = ('A4', 'A5')
DIRECCION_I2C = '0x27'
COLUMNAS_LCD = 16
FILAS_LCD = 2

MODOS_ESCRITURA = {'salida'}
MODOS_LECTURA = {'entrada', 'entrada_pullup'}


@dataclass
class SimboloPin:
    clave: str                          # 'D13', 'A0'  (forma normalizada)
    numero: int
    tipo: str                           # 'digital' | 'analogico'
    modo: str                           # 'salida' | 'entrada' | 'entrada_pullup'
    linea: int
    componente: Optional[str] = None    # 'led', 'servo', ... (del primer uso)
    usado: bool = False

    def a_arduino(self) -> str:
        """Como se escribe este pin en el .ino generado."""
        return self.clave if self.tipo == 'analogico' else str(self.numero)

    def modo_arduino(self) -> str:
        return {'salida': 'OUTPUT',
                'entrada': 'INPUT',
                'entrada_pullup': 'INPUT_PULLUP'}[self.modo]


@dataclass
class SimboloVariable:
    nombre: str
    tipo: str                           # 'entero' (unico tipo por ahora)
    pin_origen: str
    linea: int
    usado: bool = False


class TablaSimbolos:

    def __init__(self) -> None:
        self.pines: Dict[str, SimboloPin] = {}
        self.variables: Dict[str, SimboloVariable] = {}
        self.errores: List[str] = []
        self.advertencias: List[str] = []

        # La pantalla no vive en self.pines: no se declara con
        # 'configurar pin', se activa sola al primer 'escribir pantalla'.
        self.pantalla_usada: bool = False
        self.linea_pantalla: Optional[int] = None

    # ── normalizacion ────────────────────────────────────────────

    @staticmethod
    def normalizar_pin(texto: str):
        """
        '13' -> ('D13', 13, 'digital')
        'D9' -> ('D9',   9, 'digital')
        'A0' -> ('A0',   0, 'analogico')

        Unifica '13' y 'D13' bajo la misma clave: son el mismo pin fisico,
        asi que 'configurar pin 13' + 'encender led D13' debe funcionar.
        Devuelve None si el pin esta fuera de rango.
        """
        texto = texto.strip()

        if texto.upper().startswith('A'):
            numero = int(texto[1:])
            if numero > MAX_PIN_ANALOGICO:
                return None
            return (f'A{numero}', numero, 'analogico')

        numero = int(texto[1:]) if texto.upper().startswith('D') else int(texto)
        if numero > MAX_PIN_DIGITAL:
            return None
        return (f'D{numero}', numero, 'digital')

    # ── declaracion ──────────────────────────────────────────────

    def declarar_pin(self, texto_pin: str, modo: str, linea: int) -> Optional[SimboloPin]:
        """configurar pin 13 como salida"""
        dato = self.normalizar_pin(texto_pin)
        if dato is None:
            self.errores.append(
                f"Linea {linea}: el pin '{texto_pin}' no existe. "
                f"Los digitales van de D0 a D{MAX_PIN_DIGITAL} y los "
                f"analogicos de A0 a A{MAX_PIN_ANALOGICO}."
            )
            return None

        clave, numero, tipo = dato

        previo = self.pines.get(clave)
        if previo is not None:
            if previo.modo != modo:
                self.errores.append(
                    f"Linea {linea}: el pin {clave} ya se configuro como "
                    f"'{previo.modo}' en la linea {previo.linea}; "
                    f"no puede ser '{modo}' tambien."
                )
            else:
                self.advertencias.append(
                    f"Linea {linea}: el pin {clave} ya estaba configurado "
                    f"en la linea {previo.linea}. La repeticion sobra."
                )
            return previo

        simbolo = SimboloPin(clave, numero, tipo, modo, linea)
        self.pines[clave] = simbolo
        return simbolo

    def declarar_variable(self, nombre: str, texto_pin: str,
                          linea: int) -> Optional[SimboloVariable]:
        """leer sensor en A0 como luz"""
        previa = self.variables.get(nombre)
        if previa is not None:
            self.advertencias.append(
                f"Linea {linea}: la variable '{nombre}' ya existia "
                f"(linea {previa.linea}); se sobreescribe su valor."
            )

        dato = self.normalizar_pin(texto_pin)
        clave = dato[0] if dato else texto_pin

        simbolo = SimboloVariable(nombre, 'entero', clave, linea)
        self.variables[nombre] = simbolo
        return simbolo

    # ── uso ──────────────────────────────────────────────────────

    def usar_pin(self, texto_pin: str, operacion: str, linea: int,
                 componente: Optional[str] = None) -> Optional[SimboloPin]:
        """
        operacion: 'escribir' (encender/apagar/escribir/mover)
                   'leer'     (leer sensor)
        """
        dato = self.normalizar_pin(texto_pin)
        if dato is None:
            self.errores.append(
                f"Linea {linea}: el pin '{texto_pin}' no existe."
            )
            return None

        clave = dato[0]
        simbolo = self.pines.get(clave)

        if simbolo is None:
            self.errores.append(
                f"Linea {linea}: el pin {clave} no se configuro. "
                f"Agrega 'configurar pin {clave} como "
                f"{'salida' if operacion == 'escribir' else 'entrada'}' antes."
            )
            return None

        simbolo.usado = True

        if operacion == 'escribir' and simbolo.modo not in MODOS_ESCRITURA:
            self.errores.append(
                f"Linea {linea}: no se puede escribir en el pin {clave}, "
                f"que se configuro como '{simbolo.modo}' en la "
                f"linea {simbolo.linea}."
            )
        elif operacion == 'leer' and simbolo.modo not in MODOS_LECTURA:
            self.errores.append(
                f"Linea {linea}: no se puede leer del pin {clave}, "
                f"que se configuro como '{simbolo.modo}' en la "
                f"linea {simbolo.linea}."
            )

        if componente is not None:
            if simbolo.componente is None:
                simbolo.componente = componente
            elif simbolo.componente != componente:
                self.advertencias.append(
                    f"Linea {linea}: al pin {clave} ya se le habia conectado "
                    f"un '{simbolo.componente}'; ahora aparece como "
                    f"'{componente}'. Revisa que sea intencional."
                )

        return simbolo

    def usar_variable(self, nombre: str, linea: int) -> Optional[SimboloVariable]:
        simbolo = self.variables.get(nombre)
        if simbolo is None:
            self.errores.append(
                f"Linea {linea}: la variable '{nombre}' no existe. "
                f"Creala con 'leer sensor en <pin> como {nombre}'."
            )
            return None
        simbolo.usado = True
        return simbolo

    def marcar_pantalla(self, linea: int) -> None:
        """escribir pantalla "Hola"  ->  activa el LCD I2C."""
        if not self.pantalla_usada:
            self.pantalla_usada = True
            self.linea_pantalla = linea

    # ── validaciones puntuales ───────────────────────────────────

    def validar_grados(self, grados, linea: int) -> bool:
        if not (MIN_GRADOS <= grados <= MAX_GRADOS):
            self.errores.append(
                f"Linea {linea}: {grados} grados esta fuera del rango de un "
                f"servo ({MIN_GRADOS} a {MAX_GRADOS})."
            )
            return False
        return True

    # ── cierre ───────────────────────────────────────────────────

    def finalizar(self) -> None:
        """Avisos que solo se pueden dar al terminar de recorrer el arbol."""
        # El LCD I2C se apodera de A4 y A5. Si el programa tambien los
        # configura, los dos usos se pisan en la placa.
        if self.pantalla_usada:
            for clave in PINES_I2C:
                p = self.pines.get(clave)
                if p is not None:
                    self.errores.append(
                        f"Linea {p.linea}: el pin {clave} esta configurado, "
                        f"pero la pantalla I2C (linea {self.linea_pantalla}) "
                        f"ya ocupa {' y '.join(PINES_I2C)}. Usa otro pin."
                    )

        for p in self.pines.values():
            if not p.usado:
                self.advertencias.append(
                    f"Linea {p.linea}: el pin {p.clave} se configuro "
                    f"pero nunca se usa."
                )
        for v in self.variables.values():
            if not v.usado:
                self.advertencias.append(
                    f"Linea {v.linea}: la variable '{v.nombre}' se lee "
                    f"del sensor pero nunca se consulta."
                )

    # ── consultas para el generador de codigo ────────────────────

    def servos(self) -> List[SimboloPin]:
        """Pines con servo: definen '#include <Servo.h>' y los 'attach()'."""
        return [p for p in self.pines.values() if p.componente == 'servo']

    def usa_pantalla(self) -> bool:
        """Define si el .ino lleva Wire y LiquidCrystal_I2C."""
        return self.pantalla_usada

    def lineas_pinmode(self) -> List[str]:
        """El cuerpo del setup() de Arduino."""
        return [f"pinMode({p.a_arduino()}, {p.modo_arduino()});"
                for p in sorted(self.pines.values(), key=lambda x: x.linea)]

    @property
    def hay_errores(self) -> bool:
        return len(self.errores) > 0

    # ── reporte ──────────────────────────────────────────────────

    def reporte(self) -> str:
        L = []
        ancho = 60
        L.append("=" * ancho)
        L.append("  TABLA DE SIMBOLOS")
        L.append("=" * ancho)

        L.append("\n  PINES")
        if not self.pines:
            L.append("    (ninguno)")
        else:
            L.append(f"    {'PIN':<6}{'TIPO':<12}{'MODO':<16}"
                     f"{'COMPONENTE':<12}{'LINEA':<7}{'USADO'}")
            L.append("    " + "-" * (ancho - 4))
            for p in sorted(self.pines.values(), key=lambda x: x.linea):
                L.append(f"    {p.clave:<6}{p.tipo:<12}{p.modo:<16}"
                         f"{str(p.componente or '-'):<12}{p.linea:<7}"
                         f"{'si' if p.usado else 'NO'}")

        L.append("\n  VARIABLES")
        if not self.variables:
            L.append("    (ninguna)")
        else:
            L.append(f"    {'NOMBRE':<16}{'TIPO':<10}{'ORIGEN':<10}"
                     f"{'LINEA':<7}{'USADA'}")
            L.append("    " + "-" * (ancho - 4))
            for v in sorted(self.variables.values(), key=lambda x: x.linea):
                L.append(f"    {v.nombre:<16}{v.tipo:<10}{v.pin_origen:<10}"
                         f"{v.linea:<7}{'si' if v.usado else 'NO'}")

        L.append("\n  PANTALLA")
        if self.pantalla_usada:
            L.append(f"    LCD I2C en {' y '.join(PINES_I2C)} "
                     f"({DIRECCION_I2C}, {COLUMNAS_LCD}x{FILAS_LCD}), "
                     f"primer uso en la linea {self.linea_pantalla}")
        else:
            L.append("    (no se usa)")

        if self.errores:
            L.append("\n  ERRORES SEMANTICOS")
            for e in self.errores:
                L.append(f"    [!] {e}")

        if self.advertencias:
            L.append("\n  ADVERTENCIAS")
            for a in self.advertencias:
                L.append(f"    [i] {a}")

        if not self.errores and not self.advertencias:
            L.append("\n  [OK] Sin errores ni advertencias semanticas.")

        L.append("")
        return "\n".join(L)


# ── prueba rapida, no requiere ANTLR ─────────────────────────────
# python src/tabla_simbolos.py

if __name__ == '__main__':
    print("\n### Caso 1: programa correcto ###")
    t = TablaSimbolos()
    t.declarar_pin('13', 'salida', 2)
    t.declarar_pin('A0', 'entrada', 3)
    t.usar_pin('13', 'escribir', 5, componente='led')
    t.declarar_variable('luz', 'A0', 6)
    t.usar_pin('A0', 'leer', 6)
    t.usar_variable('luz', 7)
    t.finalizar()
    print(t.reporte())

    print("\n### Caso 2: programa con errores ###")
    t = TablaSimbolos()
    t.usar_pin('7', 'escribir', 1, componente='led')      # nunca configurado
    t.declarar_pin('A1', 'entrada', 2)
    t.usar_pin('A1', 'escribir', 3)                       # entrada, no salida
    t.usar_variable('temperatura', 4)                     # no existe
    t.declarar_pin('D9', 'salida', 5)
    t.usar_pin('D9', 'escribir', 6, componente='servo')
    t.validar_grados(400, 6)                              # fuera de rango
    t.declarar_pin('99', 'salida', 7)                     # pin inexistente
    t.finalizar()
    print(t.reporte())

    print("\n### Lo que consumira el generador de codigo ###")
    print("  setup():")
    for linea in t.lineas_pinmode():
        print(f"    {linea}")
    print(f"  servos detectados: {[p.clave for p in t.servos()]}")
    print(f"  usa pantalla: {t.usa_pantalla()}\n")
