from enum import Enum, auto
from dataclasses import dataclass
from typing import Any


# --- TIPOS DE TOKEN ---

class TokenTypes(Enum):
    # acciones
    Configurar     = auto()   # configurar
    Encender       = auto()   # encender
    Apagar         = auto()   # apagar
    Leer           = auto()   # leer
    Escribir       = auto()   # escribir
    Esperar        = auto()   # esperar
    Mover          = auto()   # mover
    Repetir        = auto()   # repetir

    # componentes
    Led            = auto()   # led
    Sensor         = auto()   # sensor
    Servo          = auto()   # servo
    Buzzer         = auto()   # buzzer
    Motor          = auto()   # motor
    Boton          = auto()   # boton
    Pantalla       = auto()   # pantalla

    # palabras clave de sintaxis
    Pin            = auto()   # pin
    Como           = auto()   # como
    En             = auto()   # en
    A              = auto()   # a
    Durante        = auto()   # durante
    Veces          = auto()   # veces

    # modos de pin
    Entrada        = auto()   # entrada
    Salida         = auto()   # salida
    EntradaPullup  = auto()   # entrada_pullup

    # valores digitales
    Alto           = auto()   # alto  (HIGH)
    Bajo           = auto()   # bajo  (LOW)

    # control de flujo
    Si             = auto()   # si
    Entonces       = auto()   # entonces
    SiNo           = auto()   # sino
    FinSi          = auto()   # fin_si
    FinRepetir     = auto()   # fin_repetir

    # operadores relacionales
    MayorIgualQ    = auto()   # >=
    MenorIgualQ    = auto()   # <=
    Igual          = auto()   # ==
    Diferente      = auto()   # !=
    MayorQ         = auto()   # >
    MenorQ         = auto()   # <

    # unidades
    Ms             = auto()   # ms
    Segundos       = auto()   # segundos
    Grados         = auto()   # grados

    # literales
    PinAnalogico   = auto()   # A0 … A5
    PinDigital     = auto()   # D0 … D13
    Numero         = auto()   # entero o flotante: 100, 3.3
    Cadena         = auto()   # "Hola Arduino"
    Identificador  = auto()   # nombre de variable del usuario

    # delimitadores
    PuntoYComa     = auto()   # ;
    ParentesisI    = auto()   # (
    ParentesisD    = auto()   # )
    LlaveApertura  = auto()   # {
    LlaveCierre    = auto()   # }

    # especiales
    NuevaLinea     = auto()   # \n  (separador de instrucciones)
    Error          = auto()   # carácter no reconocido
    FinalCodigo    = auto()   # EOF


# --- CLASE TOKEN ---

@dataclass
class Token:
    tipo: TokenTypes
    valor: Any
    linea: int
    columna: int
    posicion: int

    def __str__(self) -> str:
        return (
            f"Token({self.tipo.name:<18} {repr(self.valor):<20} "
            f"linea={self.linea}, col={self.columna})"
        )

    def __repr__(self) -> str:
        return (
            f"Token(tipo={self.tipo.name}, valor={self.valor!r}, "
            f"linea={self.linea}, columna={self.columna}, posicion={self.posicion})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Token):
            return False
        return self.tipo == other.tipo and self.valor == other.valor

    # genericos

    def es_tipo(self, tipo: TokenTypes) -> bool:
        """checa si el token es de este tipo"""
        return self.tipo == tipo

    def tiene_valor(self, valor_esperado: Any) -> bool:
        return self.valor == valor_esperado

    def coincide(self, tipo: TokenTypes, valor: Any = None) -> bool:
        if valor is None:
            return self.es_tipo(tipo)
        return self.es_tipo(tipo) and self.tiene_valor(valor)

    # Nota: aqui habia ~54 metodos es_configurar(), es_led(), es_pin()...
    # Eran para un parser de descenso recursivo escrito a mano. Con ANTLR
    # el parser generado hace el match por tipo de token en su propio
    # automata y nunca los llama, asi que se eliminaron.

