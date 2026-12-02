# Generated from grammar/ArduinoEspanolParser.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,60,163,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,1,0,1,0,1,0,1,1,3,1,49,8,1,1,1,1,1,1,1,1,1,5,1,55,
        8,1,10,1,12,1,58,9,1,1,1,3,1,61,8,1,3,1,63,8,1,1,2,4,2,66,8,2,11,
        2,12,2,67,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,3,3,79,8,3,1,4,1,4,
        1,4,1,4,1,4,1,4,1,5,1,5,1,5,1,5,3,5,91,8,5,1,6,1,6,1,6,1,6,1,7,1,
        7,1,7,1,7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,9,1,9,1,9,1,9,1,9,1,9,1,
        9,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,10,3,10,123,8,10,1,11,1,11,
        1,11,1,11,1,12,1,12,1,12,1,12,1,12,1,12,1,13,1,13,1,13,1,13,1,13,
        1,13,3,13,141,8,13,1,13,1,13,1,14,1,14,1,14,1,14,1,15,1,15,1,16,
        1,16,1,17,1,17,1,18,1,18,1,19,1,19,1,20,1,20,1,21,1,21,1,21,0,0,
        22,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,
        0,9,2,0,46,46,51,51,1,0,44,45,2,0,41,43,45,45,1,0,35,40,1,0,41,43,
        1,0,21,23,1,0,9,15,1,0,24,25,1,0,31,32,156,0,44,1,0,0,0,2,48,1,0,
        0,0,4,65,1,0,0,0,6,78,1,0,0,0,8,80,1,0,0,0,10,86,1,0,0,0,12,92,1,
        0,0,0,14,96,1,0,0,0,16,100,1,0,0,0,18,107,1,0,0,0,20,122,1,0,0,0,
        22,124,1,0,0,0,24,128,1,0,0,0,26,134,1,0,0,0,28,144,1,0,0,0,30,148,
        1,0,0,0,32,150,1,0,0,0,34,152,1,0,0,0,36,154,1,0,0,0,38,156,1,0,
        0,0,40,158,1,0,0,0,42,160,1,0,0,0,44,45,3,2,1,0,45,46,5,0,0,1,46,
        1,1,0,0,0,47,49,3,4,2,0,48,47,1,0,0,0,48,49,1,0,0,0,49,62,1,0,0,
        0,50,56,3,6,3,0,51,52,3,4,2,0,52,53,3,6,3,0,53,55,1,0,0,0,54,51,
        1,0,0,0,55,58,1,0,0,0,56,54,1,0,0,0,56,57,1,0,0,0,57,60,1,0,0,0,
        58,56,1,0,0,0,59,61,3,4,2,0,60,59,1,0,0,0,60,61,1,0,0,0,61,63,1,
        0,0,0,62,50,1,0,0,0,62,63,1,0,0,0,63,3,1,0,0,0,64,66,7,0,0,0,65,
        64,1,0,0,0,66,67,1,0,0,0,67,65,1,0,0,0,67,68,1,0,0,0,68,5,1,0,0,
        0,69,79,3,8,4,0,70,79,3,10,5,0,71,79,3,12,6,0,72,79,3,14,7,0,73,
        79,3,16,8,0,74,79,3,18,9,0,75,79,3,20,10,0,76,79,3,24,12,0,77,79,
        3,26,13,0,78,69,1,0,0,0,78,70,1,0,0,0,78,71,1,0,0,0,78,72,1,0,0,
        0,78,73,1,0,0,0,78,74,1,0,0,0,78,75,1,0,0,0,78,76,1,0,0,0,78,77,
        1,0,0,0,79,7,1,0,0,0,80,81,5,1,0,0,81,82,5,16,0,0,82,83,3,34,17,
        0,83,84,5,17,0,0,84,85,3,36,18,0,85,9,1,0,0,0,86,87,5,2,0,0,87,88,
        3,38,19,0,88,90,3,34,17,0,89,91,3,22,11,0,90,89,1,0,0,0,90,91,1,
        0,0,0,91,11,1,0,0,0,92,93,5,3,0,0,93,94,3,38,19,0,94,95,3,34,17,
        0,95,13,1,0,0,0,96,97,5,6,0,0,97,98,5,43,0,0,98,99,3,42,21,0,99,
        15,1,0,0,0,100,101,5,7,0,0,101,102,5,11,0,0,102,103,3,34,17,0,103,
        104,5,34,0,0,104,105,5,43,0,0,105,106,5,33,0,0,106,17,1,0,0,0,107,
        108,5,4,0,0,108,109,5,10,0,0,109,110,5,18,0,0,110,111,3,34,17,0,
        111,112,5,17,0,0,112,113,5,45,0,0,113,19,1,0,0,0,114,115,5,5,0,0,
        115,116,5,15,0,0,116,123,7,1,0,0,117,118,5,5,0,0,118,119,3,38,19,
        0,119,120,3,34,17,0,120,121,3,40,20,0,121,123,1,0,0,0,122,114,1,
        0,0,0,122,117,1,0,0,0,123,21,1,0,0,0,124,125,5,19,0,0,125,126,5,
        43,0,0,126,127,3,42,21,0,127,23,1,0,0,0,128,129,5,8,0,0,129,130,
        5,43,0,0,130,131,5,20,0,0,131,132,3,2,1,0,132,133,5,30,0,0,133,25,
        1,0,0,0,134,135,5,26,0,0,135,136,3,28,14,0,136,137,5,27,0,0,137,
        140,3,2,1,0,138,139,5,28,0,0,139,141,3,2,1,0,140,138,1,0,0,0,140,
        141,1,0,0,0,141,142,1,0,0,0,142,143,5,29,0,0,143,27,1,0,0,0,144,
        145,3,30,15,0,145,146,3,32,16,0,146,147,3,30,15,0,147,29,1,0,0,0,
        148,149,7,2,0,0,149,31,1,0,0,0,150,151,7,3,0,0,151,33,1,0,0,0,152,
        153,7,4,0,0,153,35,1,0,0,0,154,155,7,5,0,0,155,37,1,0,0,0,156,157,
        7,6,0,0,157,39,1,0,0,0,158,159,7,7,0,0,159,41,1,0,0,0,160,161,7,
        8,0,0,161,43,1,0,0,0,9,48,56,60,62,67,78,90,122,140
    ]

class ArduinoEspanolParser ( Parser ):

    grammarFileName = "ArduinoEspanolParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'configurar'", "'encender'", "'apagar'", 
                     "'leer'", "'escribir'", "'esperar'", "'mover'", "'repetir'", 
                     "'led'", "'sensor'", "'servo'", "'buzzer'", "'motor'", 
                     "'boton'", "'pantalla'", "'pin'", "'como'", "'en'", 
                     "'durante'", "'veces'", "'entrada_pullup'", "'entrada'", 
                     "'salida'", "'alto'", "'bajo'", "'si'", "'entonces'", 
                     "'sino'", "'fin_si'", "'fin_repetir'", "'ms'", "'segundos'", 
                     "'grados'", "'a'", "'>='", "'<='", "'=='", "'!='", 
                     "'>'", "'<'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "';'", "'('", "')'", "'{'", 
                     "'}'", "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'='", "'!'", "'/'" ]

    symbolicNames = [ "<INVALID>", "CONFIGURAR", "ENCENDER", "APAGAR", "LEER", 
                      "ESCRIBIR", "ESPERAR", "MOVER", "REPETIR", "LED", 
                      "SENSOR", "SERVO", "BUZZER", "MOTOR", "BOTON", "PANTALLA", 
                      "PIN", "COMO", "EN", "DURANTE", "VECES", "ENTRADA_PULLUP", 
                      "ENTRADA", "SALIDA", "ALTO", "BAJO", "SI", "ENTONCES", 
                      "SINO", "FIN_SI", "FIN_REPETIR", "MS", "SEGUNDOS", 
                      "GRADOS", "A", "MAYOR_IGUAL", "MENOR_IGUAL", "IGUAL", 
                      "DIFERENTE", "MAYOR", "MENOR", "PIN_ANALOGICO", "PIN_DIGITAL", 
                      "NUMERO", "CADENA", "IDENTIFICADOR", "PUNTO_COMA", 
                      "LPAREN", "RPAREN", "LBRACE", "RBRACE", "NUEVA_LINEA", 
                      "WS", "COMENTARIO_BLOQUE", "COMENTARIO_NUMERAL", "COMENTARIO_LINEA", 
                      "CADENA_NO_CERRADA", "IGUAL_SUELTO", "ADMIRACION", 
                      "BARRA_SUELTA", "CARACTER_INVALIDO" ]

    RULE_programa = 0
    RULE_listaInstrucciones = 1
    RULE_sep = 2
    RULE_instruccion = 3
    RULE_instrConfigPin = 4
    RULE_instrEncender = 5
    RULE_instrApagar = 6
    RULE_instrEsperar = 7
    RULE_instrMoverServo = 8
    RULE_instrLeer = 9
    RULE_instrEscribir = 10
    RULE_duracion = 11
    RULE_instrRepetir = 12
    RULE_instrSi = 13
    RULE_condicion = 14
    RULE_operando = 15
    RULE_operadorRelacional = 16
    RULE_pin = 17
    RULE_modo = 18
    RULE_componente = 19
    RULE_valorDigital = 20
    RULE_unidadTiempo = 21

    ruleNames =  [ "programa", "listaInstrucciones", "sep", "instruccion", 
                   "instrConfigPin", "instrEncender", "instrApagar", "instrEsperar", 
                   "instrMoverServo", "instrLeer", "instrEscribir", "duracion", 
                   "instrRepetir", "instrSi", "condicion", "operando", "operadorRelacional", 
                   "pin", "modo", "componente", "valorDigital", "unidadTiempo" ]

    EOF = Token.EOF
    CONFIGURAR=1
    ENCENDER=2
    APAGAR=3
    LEER=4
    ESCRIBIR=5
    ESPERAR=6
    MOVER=7
    REPETIR=8
    LED=9
    SENSOR=10
    SERVO=11
    BUZZER=12
    MOTOR=13
    BOTON=14
    PANTALLA=15
    PIN=16
    COMO=17
    EN=18
    DURANTE=19
    VECES=20
    ENTRADA_PULLUP=21
    ENTRADA=22
    SALIDA=23
    ALTO=24
    BAJO=25
    SI=26
    ENTONCES=27
    SINO=28
    FIN_SI=29
    FIN_REPETIR=30
    MS=31
    SEGUNDOS=32
    GRADOS=33
    A=34
    MAYOR_IGUAL=35
    MENOR_IGUAL=36
    IGUAL=37
    DIFERENTE=38
    MAYOR=39
    MENOR=40
    PIN_ANALOGICO=41
    PIN_DIGITAL=42
    NUMERO=43
    CADENA=44
    IDENTIFICADOR=45
    PUNTO_COMA=46
    LPAREN=47
    RPAREN=48
    LBRACE=49
    RBRACE=50
    NUEVA_LINEA=51
    WS=52
    COMENTARIO_BLOQUE=53
    COMENTARIO_NUMERAL=54
    COMENTARIO_LINEA=55
    CADENA_NO_CERRADA=56
    IGUAL_SUELTO=57
    ADMIRACION=58
    BARRA_SUELTA=59
    CARACTER_INVALIDO=60

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def listaInstrucciones(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.ListaInstruccionesContext,0)


        def EOF(self):
            return self.getToken(ArduinoEspanolParser.EOF, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_programa

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = ArduinoEspanolParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 44
            self.listaInstrucciones()
            self.state = 45
            self.match(ArduinoEspanolParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListaInstruccionesContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def sep(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoEspanolParser.SepContext)
            else:
                return self.getTypedRuleContext(ArduinoEspanolParser.SepContext,i)


        def instruccion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoEspanolParser.InstruccionContext)
            else:
                return self.getTypedRuleContext(ArduinoEspanolParser.InstruccionContext,i)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_listaInstrucciones

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitListaInstrucciones" ):
                return visitor.visitListaInstrucciones(self)
            else:
                return visitor.visitChildren(self)




    def listaInstrucciones(self):

        localctx = ArduinoEspanolParser.ListaInstruccionesContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_listaInstrucciones)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 48
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==46 or _la==51:
                self.state = 47
                self.sep()


            self.state = 62
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 67109374) != 0):
                self.state = 50
                self.instruccion()
                self.state = 56
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,1,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 51
                        self.sep()
                        self.state = 52
                        self.instruccion() 
                    self.state = 58
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,1,self._ctx)

                self.state = 60
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==46 or _la==51:
                    self.state = 59
                    self.sep()




        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SepContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUEVA_LINEA(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoEspanolParser.NUEVA_LINEA)
            else:
                return self.getToken(ArduinoEspanolParser.NUEVA_LINEA, i)

        def PUNTO_COMA(self, i:int=None):
            if i is None:
                return self.getTokens(ArduinoEspanolParser.PUNTO_COMA)
            else:
                return self.getToken(ArduinoEspanolParser.PUNTO_COMA, i)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_sep

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSep" ):
                return visitor.visitSep(self)
            else:
                return visitor.visitChildren(self)




    def sep(self):

        localctx = ArduinoEspanolParser.SepContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_sep)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 65 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 64
                _la = self._input.LA(1)
                if not(_la==46 or _la==51):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 67 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==46 or _la==51):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstruccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def instrConfigPin(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrConfigPinContext,0)


        def instrEncender(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrEncenderContext,0)


        def instrApagar(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrApagarContext,0)


        def instrEsperar(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrEsperarContext,0)


        def instrMoverServo(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrMoverServoContext,0)


        def instrLeer(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrLeerContext,0)


        def instrEscribir(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrEscribirContext,0)


        def instrRepetir(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrRepetirContext,0)


        def instrSi(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.InstrSiContext,0)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instruccion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstruccion" ):
                return visitor.visitInstruccion(self)
            else:
                return visitor.visitChildren(self)




    def instruccion(self):

        localctx = ArduinoEspanolParser.InstruccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_instruccion)
        try:
            self.state = 78
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 69
                self.instrConfigPin()
                pass
            elif token in [2]:
                self.enterOuterAlt(localctx, 2)
                self.state = 70
                self.instrEncender()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 3)
                self.state = 71
                self.instrApagar()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 4)
                self.state = 72
                self.instrEsperar()
                pass
            elif token in [7]:
                self.enterOuterAlt(localctx, 5)
                self.state = 73
                self.instrMoverServo()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 6)
                self.state = 74
                self.instrLeer()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 7)
                self.state = 75
                self.instrEscribir()
                pass
            elif token in [8]:
                self.enterOuterAlt(localctx, 8)
                self.state = 76
                self.instrRepetir()
                pass
            elif token in [26]:
                self.enterOuterAlt(localctx, 9)
                self.state = 77
                self.instrSi()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrConfigPinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONFIGURAR(self):
            return self.getToken(ArduinoEspanolParser.CONFIGURAR, 0)

        def PIN(self):
            return self.getToken(ArduinoEspanolParser.PIN, 0)

        def pin(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.PinContext,0)


        def COMO(self):
            return self.getToken(ArduinoEspanolParser.COMO, 0)

        def modo(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.ModoContext,0)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrConfigPin

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrConfigPin" ):
                return visitor.visitInstrConfigPin(self)
            else:
                return visitor.visitChildren(self)




    def instrConfigPin(self):

        localctx = ArduinoEspanolParser.InstrConfigPinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_instrConfigPin)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 80
            self.match(ArduinoEspanolParser.CONFIGURAR)
            self.state = 81
            self.match(ArduinoEspanolParser.PIN)
            self.state = 82
            self.pin()
            self.state = 83
            self.match(ArduinoEspanolParser.COMO)
            self.state = 84
            self.modo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrEncenderContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ENCENDER(self):
            return self.getToken(ArduinoEspanolParser.ENCENDER, 0)

        def componente(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.ComponenteContext,0)


        def pin(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.PinContext,0)


        def duracion(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.DuracionContext,0)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrEncender

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrEncender" ):
                return visitor.visitInstrEncender(self)
            else:
                return visitor.visitChildren(self)




    def instrEncender(self):

        localctx = ArduinoEspanolParser.InstrEncenderContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_instrEncender)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 86
            self.match(ArduinoEspanolParser.ENCENDER)
            self.state = 87
            self.componente()
            self.state = 88
            self.pin()
            self.state = 90
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 89
                self.duracion()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrApagarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def APAGAR(self):
            return self.getToken(ArduinoEspanolParser.APAGAR, 0)

        def componente(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.ComponenteContext,0)


        def pin(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.PinContext,0)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrApagar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrApagar" ):
                return visitor.visitInstrApagar(self)
            else:
                return visitor.visitChildren(self)




    def instrApagar(self):

        localctx = ArduinoEspanolParser.InstrApagarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_instrApagar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 92
            self.match(ArduinoEspanolParser.APAGAR)
            self.state = 93
            self.componente()
            self.state = 94
            self.pin()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrEsperarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ESPERAR(self):
            return self.getToken(ArduinoEspanolParser.ESPERAR, 0)

        def NUMERO(self):
            return self.getToken(ArduinoEspanolParser.NUMERO, 0)

        def unidadTiempo(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.UnidadTiempoContext,0)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrEsperar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrEsperar" ):
                return visitor.visitInstrEsperar(self)
            else:
                return visitor.visitChildren(self)




    def instrEsperar(self):

        localctx = ArduinoEspanolParser.InstrEsperarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_instrEsperar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 96
            self.match(ArduinoEspanolParser.ESPERAR)
            self.state = 97
            self.match(ArduinoEspanolParser.NUMERO)
            self.state = 98
            self.unidadTiempo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrMoverServoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MOVER(self):
            return self.getToken(ArduinoEspanolParser.MOVER, 0)

        def SERVO(self):
            return self.getToken(ArduinoEspanolParser.SERVO, 0)

        def pin(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.PinContext,0)


        def A(self):
            return self.getToken(ArduinoEspanolParser.A, 0)

        def NUMERO(self):
            return self.getToken(ArduinoEspanolParser.NUMERO, 0)

        def GRADOS(self):
            return self.getToken(ArduinoEspanolParser.GRADOS, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrMoverServo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrMoverServo" ):
                return visitor.visitInstrMoverServo(self)
            else:
                return visitor.visitChildren(self)




    def instrMoverServo(self):

        localctx = ArduinoEspanolParser.InstrMoverServoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_instrMoverServo)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 100
            self.match(ArduinoEspanolParser.MOVER)
            self.state = 101
            self.match(ArduinoEspanolParser.SERVO)
            self.state = 102
            self.pin()
            self.state = 103
            self.match(ArduinoEspanolParser.A)
            self.state = 104
            self.match(ArduinoEspanolParser.NUMERO)
            self.state = 105
            self.match(ArduinoEspanolParser.GRADOS)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrLeerContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LEER(self):
            return self.getToken(ArduinoEspanolParser.LEER, 0)

        def SENSOR(self):
            return self.getToken(ArduinoEspanolParser.SENSOR, 0)

        def EN(self):
            return self.getToken(ArduinoEspanolParser.EN, 0)

        def pin(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.PinContext,0)


        def COMO(self):
            return self.getToken(ArduinoEspanolParser.COMO, 0)

        def IDENTIFICADOR(self):
            return self.getToken(ArduinoEspanolParser.IDENTIFICADOR, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrLeer

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrLeer" ):
                return visitor.visitInstrLeer(self)
            else:
                return visitor.visitChildren(self)




    def instrLeer(self):

        localctx = ArduinoEspanolParser.InstrLeerContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_instrLeer)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 107
            self.match(ArduinoEspanolParser.LEER)
            self.state = 108
            self.match(ArduinoEspanolParser.SENSOR)
            self.state = 109
            self.match(ArduinoEspanolParser.EN)
            self.state = 110
            self.pin()
            self.state = 111
            self.match(ArduinoEspanolParser.COMO)
            self.state = 112
            self.match(ArduinoEspanolParser.IDENTIFICADOR)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrEscribirContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrEscribir

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class EscribirDigitalContext(InstrEscribirContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ArduinoEspanolParser.InstrEscribirContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ESCRIBIR(self):
            return self.getToken(ArduinoEspanolParser.ESCRIBIR, 0)
        def componente(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.ComponenteContext,0)

        def pin(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.PinContext,0)

        def valorDigital(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.ValorDigitalContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEscribirDigital" ):
                return visitor.visitEscribirDigital(self)
            else:
                return visitor.visitChildren(self)


    class EscribirTextoContext(InstrEscribirContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ArduinoEspanolParser.InstrEscribirContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ESCRIBIR(self):
            return self.getToken(ArduinoEspanolParser.ESCRIBIR, 0)
        def PANTALLA(self):
            return self.getToken(ArduinoEspanolParser.PANTALLA, 0)
        def CADENA(self):
            return self.getToken(ArduinoEspanolParser.CADENA, 0)
        def IDENTIFICADOR(self):
            return self.getToken(ArduinoEspanolParser.IDENTIFICADOR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEscribirTexto" ):
                return visitor.visitEscribirTexto(self)
            else:
                return visitor.visitChildren(self)



    def instrEscribir(self):

        localctx = ArduinoEspanolParser.InstrEscribirContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_instrEscribir)
        self._la = 0 # Token type
        try:
            self.state = 122
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                localctx = ArduinoEspanolParser.EscribirTextoContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 114
                self.match(ArduinoEspanolParser.ESCRIBIR)
                self.state = 115
                self.match(ArduinoEspanolParser.PANTALLA)
                self.state = 116
                _la = self._input.LA(1)
                if not(_la==44 or _la==45):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 2:
                localctx = ArduinoEspanolParser.EscribirDigitalContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 117
                self.match(ArduinoEspanolParser.ESCRIBIR)
                self.state = 118
                self.componente()
                self.state = 119
                self.pin()
                self.state = 120
                self.valorDigital()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DuracionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DURANTE(self):
            return self.getToken(ArduinoEspanolParser.DURANTE, 0)

        def NUMERO(self):
            return self.getToken(ArduinoEspanolParser.NUMERO, 0)

        def unidadTiempo(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.UnidadTiempoContext,0)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_duracion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDuracion" ):
                return visitor.visitDuracion(self)
            else:
                return visitor.visitChildren(self)




    def duracion(self):

        localctx = ArduinoEspanolParser.DuracionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_duracion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 124
            self.match(ArduinoEspanolParser.DURANTE)
            self.state = 125
            self.match(ArduinoEspanolParser.NUMERO)
            self.state = 126
            self.unidadTiempo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrRepetirContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def REPETIR(self):
            return self.getToken(ArduinoEspanolParser.REPETIR, 0)

        def NUMERO(self):
            return self.getToken(ArduinoEspanolParser.NUMERO, 0)

        def VECES(self):
            return self.getToken(ArduinoEspanolParser.VECES, 0)

        def listaInstrucciones(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.ListaInstruccionesContext,0)


        def FIN_REPETIR(self):
            return self.getToken(ArduinoEspanolParser.FIN_REPETIR, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrRepetir

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrRepetir" ):
                return visitor.visitInstrRepetir(self)
            else:
                return visitor.visitChildren(self)




    def instrRepetir(self):

        localctx = ArduinoEspanolParser.InstrRepetirContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_instrRepetir)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 128
            self.match(ArduinoEspanolParser.REPETIR)
            self.state = 129
            self.match(ArduinoEspanolParser.NUMERO)
            self.state = 130
            self.match(ArduinoEspanolParser.VECES)
            self.state = 131
            self.listaInstrucciones()
            self.state = 132
            self.match(ArduinoEspanolParser.FIN_REPETIR)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrSiContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SI(self):
            return self.getToken(ArduinoEspanolParser.SI, 0)

        def condicion(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.CondicionContext,0)


        def ENTONCES(self):
            return self.getToken(ArduinoEspanolParser.ENTONCES, 0)

        def listaInstrucciones(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoEspanolParser.ListaInstruccionesContext)
            else:
                return self.getTypedRuleContext(ArduinoEspanolParser.ListaInstruccionesContext,i)


        def FIN_SI(self):
            return self.getToken(ArduinoEspanolParser.FIN_SI, 0)

        def SINO(self):
            return self.getToken(ArduinoEspanolParser.SINO, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_instrSi

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrSi" ):
                return visitor.visitInstrSi(self)
            else:
                return visitor.visitChildren(self)




    def instrSi(self):

        localctx = ArduinoEspanolParser.InstrSiContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_instrSi)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 134
            self.match(ArduinoEspanolParser.SI)
            self.state = 135
            self.condicion()
            self.state = 136
            self.match(ArduinoEspanolParser.ENTONCES)
            self.state = 137
            self.listaInstrucciones()
            self.state = 140
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==28:
                self.state = 138
                self.match(ArduinoEspanolParser.SINO)
                self.state = 139
                self.listaInstrucciones()


            self.state = 142
            self.match(ArduinoEspanolParser.FIN_SI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CondicionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def operando(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ArduinoEspanolParser.OperandoContext)
            else:
                return self.getTypedRuleContext(ArduinoEspanolParser.OperandoContext,i)


        def operadorRelacional(self):
            return self.getTypedRuleContext(ArduinoEspanolParser.OperadorRelacionalContext,0)


        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_condicion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicion" ):
                return visitor.visitCondicion(self)
            else:
                return visitor.visitChildren(self)




    def condicion(self):

        localctx = ArduinoEspanolParser.CondicionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_condicion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 144
            self.operando()
            self.state = 145
            self.operadorRelacional()
            self.state = 146
            self.operando()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperandoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(ArduinoEspanolParser.NUMERO, 0)

        def PIN_ANALOGICO(self):
            return self.getToken(ArduinoEspanolParser.PIN_ANALOGICO, 0)

        def PIN_DIGITAL(self):
            return self.getToken(ArduinoEspanolParser.PIN_DIGITAL, 0)

        def IDENTIFICADOR(self):
            return self.getToken(ArduinoEspanolParser.IDENTIFICADOR, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_operando

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperando" ):
                return visitor.visitOperando(self)
            else:
                return visitor.visitChildren(self)




    def operando(self):

        localctx = ArduinoEspanolParser.OperandoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_operando)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 148
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 50577534877696) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperadorRelacionalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MAYOR_IGUAL(self):
            return self.getToken(ArduinoEspanolParser.MAYOR_IGUAL, 0)

        def MENOR_IGUAL(self):
            return self.getToken(ArduinoEspanolParser.MENOR_IGUAL, 0)

        def IGUAL(self):
            return self.getToken(ArduinoEspanolParser.IGUAL, 0)

        def DIFERENTE(self):
            return self.getToken(ArduinoEspanolParser.DIFERENTE, 0)

        def MAYOR(self):
            return self.getToken(ArduinoEspanolParser.MAYOR, 0)

        def MENOR(self):
            return self.getToken(ArduinoEspanolParser.MENOR, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_operadorRelacional

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperadorRelacional" ):
                return visitor.visitOperadorRelacional(self)
            else:
                return visitor.visitChildren(self)




    def operadorRelacional(self):

        localctx = ArduinoEspanolParser.OperadorRelacionalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_operadorRelacional)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 150
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2164663517184) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(ArduinoEspanolParser.NUMERO, 0)

        def PIN_DIGITAL(self):
            return self.getToken(ArduinoEspanolParser.PIN_DIGITAL, 0)

        def PIN_ANALOGICO(self):
            return self.getToken(ArduinoEspanolParser.PIN_ANALOGICO, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_pin

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPin" ):
                return visitor.visitPin(self)
            else:
                return visitor.visitChildren(self)




    def pin(self):

        localctx = ArduinoEspanolParser.PinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_pin)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 152
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 15393162788864) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ModoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ENTRADA(self):
            return self.getToken(ArduinoEspanolParser.ENTRADA, 0)

        def SALIDA(self):
            return self.getToken(ArduinoEspanolParser.SALIDA, 0)

        def ENTRADA_PULLUP(self):
            return self.getToken(ArduinoEspanolParser.ENTRADA_PULLUP, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_modo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitModo" ):
                return visitor.visitModo(self)
            else:
                return visitor.visitChildren(self)




    def modo(self):

        localctx = ArduinoEspanolParser.ModoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_modo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 154
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 14680064) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComponenteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LED(self):
            return self.getToken(ArduinoEspanolParser.LED, 0)

        def SENSOR(self):
            return self.getToken(ArduinoEspanolParser.SENSOR, 0)

        def SERVO(self):
            return self.getToken(ArduinoEspanolParser.SERVO, 0)

        def BUZZER(self):
            return self.getToken(ArduinoEspanolParser.BUZZER, 0)

        def MOTOR(self):
            return self.getToken(ArduinoEspanolParser.MOTOR, 0)

        def BOTON(self):
            return self.getToken(ArduinoEspanolParser.BOTON, 0)

        def PANTALLA(self):
            return self.getToken(ArduinoEspanolParser.PANTALLA, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_componente

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComponente" ):
                return visitor.visitComponente(self)
            else:
                return visitor.visitChildren(self)




    def componente(self):

        localctx = ArduinoEspanolParser.ComponenteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_componente)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 156
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 65024) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValorDigitalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ALTO(self):
            return self.getToken(ArduinoEspanolParser.ALTO, 0)

        def BAJO(self):
            return self.getToken(ArduinoEspanolParser.BAJO, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_valorDigital

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValorDigital" ):
                return visitor.visitValorDigital(self)
            else:
                return visitor.visitChildren(self)




    def valorDigital(self):

        localctx = ArduinoEspanolParser.ValorDigitalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_valorDigital)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 158
            _la = self._input.LA(1)
            if not(_la==24 or _la==25):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnidadTiempoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MS(self):
            return self.getToken(ArduinoEspanolParser.MS, 0)

        def SEGUNDOS(self):
            return self.getToken(ArduinoEspanolParser.SEGUNDOS, 0)

        def getRuleIndex(self):
            return ArduinoEspanolParser.RULE_unidadTiempo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnidadTiempo" ):
                return visitor.visitUnidadTiempo(self)
            else:
                return visitor.visitChildren(self)




    def unidadTiempo(self):

        localctx = ArduinoEspanolParser.UnidadTiempoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_unidadTiempo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 160
            _la = self._input.LA(1)
            if not(_la==31 or _la==32):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





