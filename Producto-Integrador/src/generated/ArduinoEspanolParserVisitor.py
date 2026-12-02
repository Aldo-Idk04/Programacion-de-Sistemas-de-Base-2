# Generated from grammar/ArduinoEspanolParser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ArduinoEspanolParser import ArduinoEspanolParser
else:
    from ArduinoEspanolParser import ArduinoEspanolParser

# This class defines a complete generic visitor for a parse tree produced by ArduinoEspanolParser.

class ArduinoEspanolParserVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ArduinoEspanolParser#programa.
    def visitPrograma(self, ctx:ArduinoEspanolParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#listaInstrucciones.
    def visitListaInstrucciones(self, ctx:ArduinoEspanolParser.ListaInstruccionesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#sep.
    def visitSep(self, ctx:ArduinoEspanolParser.SepContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instruccion.
    def visitInstruccion(self, ctx:ArduinoEspanolParser.InstruccionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrConfigPin.
    def visitInstrConfigPin(self, ctx:ArduinoEspanolParser.InstrConfigPinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrEncender.
    def visitInstrEncender(self, ctx:ArduinoEspanolParser.InstrEncenderContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrApagar.
    def visitInstrApagar(self, ctx:ArduinoEspanolParser.InstrApagarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrEsperar.
    def visitInstrEsperar(self, ctx:ArduinoEspanolParser.InstrEsperarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrMoverServo.
    def visitInstrMoverServo(self, ctx:ArduinoEspanolParser.InstrMoverServoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrLeer.
    def visitInstrLeer(self, ctx:ArduinoEspanolParser.InstrLeerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#escribirTexto.
    def visitEscribirTexto(self, ctx:ArduinoEspanolParser.EscribirTextoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#escribirDigital.
    def visitEscribirDigital(self, ctx:ArduinoEspanolParser.EscribirDigitalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#duracion.
    def visitDuracion(self, ctx:ArduinoEspanolParser.DuracionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrRepetir.
    def visitInstrRepetir(self, ctx:ArduinoEspanolParser.InstrRepetirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#instrSi.
    def visitInstrSi(self, ctx:ArduinoEspanolParser.InstrSiContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#condicion.
    def visitCondicion(self, ctx:ArduinoEspanolParser.CondicionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#operando.
    def visitOperando(self, ctx:ArduinoEspanolParser.OperandoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#operadorRelacional.
    def visitOperadorRelacional(self, ctx:ArduinoEspanolParser.OperadorRelacionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#pin.
    def visitPin(self, ctx:ArduinoEspanolParser.PinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#modo.
    def visitModo(self, ctx:ArduinoEspanolParser.ModoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#componente.
    def visitComponente(self, ctx:ArduinoEspanolParser.ComponenteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#valorDigital.
    def visitValorDigital(self, ctx:ArduinoEspanolParser.ValorDigitalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ArduinoEspanolParser#unidadTiempo.
    def visitUnidadTiempo(self, ctx:ArduinoEspanolParser.UnidadTiempoContext):
        return self.visitChildren(ctx)



del ArduinoEspanolParser