/**
 * ArduinoEspanolParser.g4
 * Gramatica SINTACTICA de ArduinoEspanol (ANTLR 4.13+, target Python3).
 *
 * Generar (el lexer debe generarse primero, produce el .tokens):
 *   antlr4 -Dlanguage=Python3 -o ../src/generated ArduinoEspanolLexer.g4
 *   antlr4 -Dlanguage=Python3 -visitor -no-listener \
 *          -lib ../src/generated -o ../src/generated ArduinoEspanolParser.g4
 *
 * -visitor -no-listener: para un traductor conviene el Visitor. Cada regla
 * devuelve el fragmento de codigo Arduino de su subarbol y se compone hacia
 * arriba; con Listener terminas acumulando estado en variables de instancia.
 */

parser grammar ArduinoEspanolParser;

options { tokenVocab = ArduinoEspanolLexer; }


// ══════════════════════════════════════════════════════════════════
//  ESTRUCTURA
// ══════════════════════════════════════════════════════════════════

programa
    : listaInstrucciones EOF
    ;

// El separador es OBLIGATORIO entre instrucciones y OPCIONAL al inicio y
// al final. Por eso 'sep? (instr (sep instr)* sep?)?' y no '(instr sep?)*':
// la segunda forma aceptaria 'encender led 13 apagar led 13' en una sola
// linea, que es justo lo que queremos rechazar.
listaInstrucciones
    : sep? ( instruccion ( sep instruccion )* sep? )?
    ;

// Se acepta ';' ademas del salto de linea. Permite 'encender led 13; esperar 500 ms'
// y le da uso al token PUNTO_COMA.
sep
    : ( NUEVA_LINEA | PUNTO_COMA )+
    ;

instruccion
    : instrConfigPin
    | instrEncender
    | instrApagar
    | instrEsperar
    | instrMoverServo
    | instrLeer
    | instrEscribir
    | instrRepetir
    | instrSi
    ;


// ══════════════════════════════════════════════════════════════════
//  INSTRUCCIONES SIMPLES
// ══════════════════════════════════════════════════════════════════

//  configurar pin 13 como salida        -> pinMode(13, OUTPUT);
instrConfigPin
    : CONFIGURAR PIN pin COMO modo
    ;

//  encender led 13                      -> digitalWrite(13, HIGH);
//  encender led 13 durante 500 ms       -> digitalWrite(13,HIGH); delay(500);
//                                          digitalWrite(13,LOW);
instrEncender
    : ENCENDER componente pin duracion?
    ;

//  apagar led 13                        -> digitalWrite(13, LOW);
instrApagar
    : APAGAR componente pin
    ;

//  esperar 500 ms                       -> delay(500);
//  esperar 2 segundos                   -> delay(2000);
instrEsperar
    : ESPERAR NUMERO unidadTiempo
    ;

//  mover servo D9 a 90 grados           -> servo_D9.write(90);
instrMoverServo
    : MOVER SERVO pin A NUMERO GRADOS
    ;

//  leer sensor en A0 como luz           -> int luz = analogRead(A0);
//
//  El 'como <variable>' es obligatorio a proposito: sin destino la
//  instruccion no genera nada utilizable, y es la unica forma de que
//  existan los IDENTIFICADOR que 'condicion' ya aceptaba.
instrLeer
    : LEER SENSOR EN pin COMO IDENTIFICADOR
    ;

//  escribir pantalla "Hola"             -> lcd.print("Hola");
//  escribir pantalla luz                -> lcd.print(luz);
//  escribir buzzer D6 alto              -> digitalWrite(D6, HIGH);
//
//  Las dos formas se distinguen en el tercer token (CADENA/IDENTIFICADOR
//  contra un pin), asi que ALL(*) las resuelve sin ambiguedad.
instrEscribir
    : ESCRIBIR PANTALLA ( CADENA | IDENTIFICADOR )   # escribirTexto
    | ESCRIBIR componente pin valorDigital           # escribirDigital
    ;

//  encender led 13 durante 500 ms
duracion
    : DURANTE NUMERO unidadTiempo
    ;


// ══════════════════════════════════════════════════════════════════
//  BLOQUES
// ══════════════════════════════════════════════════════════════════

//  repetir 3 veces
//      encender led 13
//  fin_repetir                          -> for (int i=0;i<3;i++) { ... }
instrRepetir
    : REPETIR NUMERO VECES listaInstrucciones FIN_REPETIR
    ;

//  si luz > 512 entonces ... sino ... fin_si
//
//  FIN_SI cierra explicitamente, asi que no hay dangling-else.
instrSi
    : SI condicion ENTONCES listaInstrucciones
      ( SINO listaInstrucciones )?
      FIN_SI
    ;


// ══════════════════════════════════════════════════════════════════
//  AUXILIARES
// ══════════════════════════════════════════════════════════════════

condicion
    : operando operadorRelacional operando
    ;

// Un pin como operando se traduce a la lectura del pin
// (analogRead / digitalRead), no al numero del pin.
operando
    : NUMERO
    | PIN_ANALOGICO
    | PIN_DIGITAL
    | IDENTIFICADOR
    ;

operadorRelacional
    : MAYOR_IGUAL | MENOR_IGUAL | IGUAL | DIFERENTE | MAYOR | MENOR
    ;

pin
    : NUMERO
    | PIN_DIGITAL
    | PIN_ANALOGICO
    ;

modo
    : ENTRADA | SALIDA | ENTRADA_PULLUP
    ;

componente
    : LED | SENSOR | SERVO | BUZZER | MOTOR | BOTON | PANTALLA
    ;

valorDigital
    : ALTO | BAJO
    ;

// GRADOS ya no vive aqui: solo tiene sentido en 'mover servo', donde esta
// escrito literal. Antes 'esperar 500 grados' era sintacticamente valido.
unidadTiempo
    : MS | SEGUNDOS
    ;
