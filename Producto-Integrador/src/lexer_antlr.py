"""
lexer_antlr.py - lexer de ArduinoEspanol respaldado por ANTLR 4.

Expone la MISMA interfaz publica que lexer.Lexer:

    lexer  = LexerAntlr(fuente)
    tokens = lexer.escanear_tokens()   -> List[Token]
    lexer.errores                      -> List[str]

Asi que errors.py y main.py no necesitan cambios: basta con cambiar el
import en main.py.

Requiere:
    pip install antlr4-python3-runtime==4.13.2
    antlr4 -Dlanguage=Python3 -o src/generated grammar/ArduinoEspanolLexer.g4
"""

from typing import List, Any
import os
import sys

from antlr4 import InputStream, Token as AntlrToken
from antlr4.error.ErrorListener import ErrorListener

from tokens import TokenTypes, Token

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'generated'))
from ArduinoEspanolLexer import ArduinoEspanolLexer  # noqa: E402


# Nombre simbolico en el .g4  ->  miembro de TokenTypes.
# Esta tabla es el unico punto de acoplamiento entre la gramatica y el
# resto del proyecto. Si agregas un token al .g4, agregalo aqui tambien;
# tools/verificar_mapeo.py falla si se desincronizan.
MAPEO = {
    'CONFIGURAR': TokenTypes.Configurar,
    'ENCENDER': TokenTypes.Encender,
    'APAGAR': TokenTypes.Apagar,
    'LEER': TokenTypes.Leer,
    'ESCRIBIR': TokenTypes.Escribir,
    'ESPERAR': TokenTypes.Esperar,
    'MOVER': TokenTypes.Mover,
    'REPETIR': TokenTypes.Repetir,

    'LED': TokenTypes.Led,
    'SENSOR': TokenTypes.Sensor,
    'SERVO': TokenTypes.Servo,
    'BUZZER': TokenTypes.Buzzer,
    'MOTOR': TokenTypes.Motor,
    'BOTON': TokenTypes.Boton,
    'PANTALLA': TokenTypes.Pantalla,

    'PIN': TokenTypes.Pin,
    'COMO': TokenTypes.Como,
    'EN': TokenTypes.En,
    'A': TokenTypes.A,
    'DURANTE': TokenTypes.Durante,
    'VECES': TokenTypes.Veces,

    'ENTRADA': TokenTypes.Entrada,
    'SALIDA': TokenTypes.Salida,
    'ENTRADA_PULLUP': TokenTypes.EntradaPullup,

    'ALTO': TokenTypes.Alto,
    'BAJO': TokenTypes.Bajo,

    'SI': TokenTypes.Si,
    'ENTONCES': TokenTypes.Entonces,
    'SINO': TokenTypes.SiNo,
    'FIN_SI': TokenTypes.FinSi,
    'FIN_REPETIR': TokenTypes.FinRepetir,

    'MAYOR_IGUAL': TokenTypes.MayorIgualQ,
    'MENOR_IGUAL': TokenTypes.MenorIgualQ,
    'IGUAL': TokenTypes.Igual,
    'DIFERENTE': TokenTypes.Diferente,
    'MAYOR': TokenTypes.MayorQ,
    'MENOR': TokenTypes.MenorQ,

    'MS': TokenTypes.Ms,
    'SEGUNDOS': TokenTypes.Segundos,
    'GRADOS': TokenTypes.Grados,

    'PIN_ANALOGICO': TokenTypes.PinAnalogico,
    'PIN_DIGITAL': TokenTypes.PinDigital,
    'NUMERO': TokenTypes.Numero,
    'CADENA': TokenTypes.Cadena,
    'IDENTIFICADOR': TokenTypes.Identificador,

    'PUNTO_COMA': TokenTypes.PuntoYComa,
    'LPAREN': TokenTypes.ParentesisI,
    'RPAREN': TokenTypes.ParentesisD,
    'LBRACE': TokenTypes.LlaveApertura,
    'RBRACE': TokenTypes.LlaveCierre,

    'NUEVA_LINEA': TokenTypes.NuevaLinea,

    # reglas de error -> todas colapsan a Error
    'CADENA_NO_CERRADA': TokenTypes.Error,
    'IGUAL_SUELTO': TokenTypes.Error,
    'ADMIRACION': TokenTypes.Error,
    'BARRA_SUELTA': TokenTypes.Error,
    'CARACTER_INVALIDO': TokenTypes.Error,
}

# Trivia que no llega a la lista de tokens.
DESCARTADOS = {'WS', 'COMENTARIO_BLOQUE', 'COMENTARIO_NUMERAL', 'COMENTARIO_LINEA'}


class _EscuchaErrores(ErrorListener):
    """Sustituye el reporte a stderr de ANTLR por la lista de errores en espanol."""

    def __init__(self, destino: List[str]) -> None:
        super().__init__()
        self.destino = destino

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.destino.append(
            f"Error lexico en linea {line}, col {column + 1}: {msg}"
        )


class LexerAntlr:

    def __init__(self, fuente: str) -> None:
        self.fuente: str = fuente
        self.tokens: List[Token] = []
        self.errores: List[str] = []

    def escanear_tokens(self) -> List[Token]:
        lexer = ArduinoEspanolLexer(InputStream(self.fuente))
        lexer.removeErrorListeners()
        lexer.addErrorListener(_EscuchaErrores(self.errores))

        nombres = lexer.symbolicNames

        while True:
            t = lexer.nextToken()

            if t.type == AntlrToken.EOF:
                self.tokens.append(
                    Token(TokenTypes.FinalCodigo, '', t.line, t.column + 1, t.start)
                )
                break

            nombre = nombres[t.type] if t.type < len(nombres) else '<INVALID>'

            if nombre == 'COMENTARIO_BLOQUE':
                # La regla acepta '/*' ... EOF, asi que aqui se valida el cierre.
                if not t.text.endswith('*/'):
                    self.errores.append(
                        f"Comentario de bloque sin cerrar, inicio en linea {t.line}."
                    )
                continue

            if nombre in DESCARTADOS:
                continue

            tipo = MAPEO.get(nombre, TokenTypes.Error)

            if tipo is TokenTypes.Error:
                self.errores.append(self._mensaje_error(nombre, t))

            self.tokens.append(
                Token(tipo, self._valor(tipo, nombre, t.text),
                      t.line, t.column + 1, t.start)
            )

        return self.tokens

    @staticmethod
    def _valor(tipo: TokenTypes, nombre: str, texto: str) -> Any:
        """Reproduce la normalizacion de valores que hacia lexer.py."""
        if tipo is TokenTypes.Numero:
            return float(texto) if '.' in texto else int(texto)
        if tipo is TokenTypes.Cadena:
            return texto[1:-1]          # sin las comillas
        return texto                     # keywords conservan su casing original

    @staticmethod
    def _mensaje_error(nombre: str, t) -> str:
        col = t.column + 1
        if nombre == 'IGUAL_SUELTO':
            return (f"Simbolo '=' suelto en linea {t.line}, col {col}: "
                    "use '==' para comparar.")
        if nombre == 'ADMIRACION':
            return f"Caracter inesperado '!' en linea {t.line}, col {col}."
        if nombre == 'BARRA_SUELTA':
            return f"Caracter '/' no reconocido en linea {t.line}, col {col}."
        if nombre == 'CADENA_NO_CERRADA':
            return (f"Cadena sin cerrar en linea {t.line}: "
                    "las cadenas no pueden ocupar varias lineas.")
        return f"Caracter desconocido '{t.text}' en linea {t.line}, col {col}."
