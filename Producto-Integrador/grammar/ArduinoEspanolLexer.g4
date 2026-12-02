/**
 * ArduinoEspanolLexer.g4
 * Gramatica LEXICA de ArduinoEspanol (ANTLR 4.13+, target Python3).
 *
 * Se separo del parser a proposito: asi puedes generar y validar SOLO el
 * lexer en esta fase, y el parser reusa el vocabulario via tokenVocab.
 *
 * Generar:
 *   antlr4 -Dlanguage=Python3 -o ../src/generated ArduinoEspanolLexer.g4
 */

lexer grammar ArduinoEspanolLexer;

// Palabras clave insensibles a mayusculas, igual que PALABRAS_CLAVE.get(texto.lower())
// en lexer.py. Se desactiva por regla en PIN_ANALOGICO / PIN_DIGITAL para que
// 'A0' sea pin pero 'a0' siga siendo identificador.
options { caseInsensitive = true; }


// ── ACCIONES ─────────────────────────────────────────────────────

CONFIGURAR : 'configurar';
ENCENDER   : 'encender';
APAGAR     : 'apagar';
LEER       : 'leer';
ESCRIBIR   : 'escribir';
ESPERAR    : 'esperar';
MOVER      : 'mover';
REPETIR    : 'repetir';

// ── COMPONENTES ──────────────────────────────────────────────────

LED      : 'led';
SENSOR   : 'sensor';
SERVO    : 'servo';
BUZZER   : 'buzzer';
MOTOR    : 'motor';
BOTON    : 'boton';
PANTALLA : 'pantalla';

// ── PALABRAS CLAVE DE SINTAXIS ───────────────────────────────────

PIN     : 'pin';
COMO    : 'como';
EN      : 'en';
DURANTE : 'durante';
VECES   : 'veces';

// ── MODOS DE PIN ─────────────────────────────────────────────────
// ENTRADA_PULLUP va antes que ENTRADA por claridad; el maximal munch
// ya lo resolveria igual, pero el orden explicito documenta la intencion.

ENTRADA_PULLUP : 'entrada_pullup';
ENTRADA        : 'entrada';
SALIDA         : 'salida';

// ── VALORES DIGITALES ────────────────────────────────────────────

ALTO : 'alto';
BAJO : 'bajo';

// ── CONTROL DE FLUJO ─────────────────────────────────────────────

SI          : 'si';
ENTONCES    : 'entonces';
SINO        : 'sino';
FIN_SI      : 'fin_si';
FIN_REPETIR : 'fin_repetir';

// ── UNIDADES ─────────────────────────────────────────────────────

MS       : 'ms';
SEGUNDOS : 'segundos';
GRADOS   : 'grados';

// ── PREPOSICION 'a' ──────────────────────────────────────────────
// IMPORTANTE: va DESPUES de APAGAR/ALTO/etc. Con maximal munch da igual,
// pero se declara aqui para que quede claro que es la regla mas corta.

A : 'a';

// ── OPERADORES RELACIONALES ──────────────────────────────────────

MAYOR_IGUAL : '>=';
MENOR_IGUAL : '<=';
IGUAL       : '==';
DIFERENTE   : '!=';
MAYOR       : '>';
MENOR       : '<';

// ── PINES ────────────────────────────────────────────────────────
// caseInsensitive=false: solo 'A0'/'D9' mayusculas son pines.
// Deben ir ANTES de IDENTIFICADOR para ganar el desempate de longitud igual.
//
// Paridad con lexer.py verificada:
//   A0  -> PIN_ANALOGICO   (empate de 2 chars, gana el declarado primero)
//   A7  -> IDENTIFICADOR   (PIN_ANALOGICO no matchea)
//   a0  -> IDENTIFICADOR   (caseInsensitive=false)
//   D13 -> PIN_DIGITAL     (empate de 3 chars)
//   D14 -> IDENTIFICADOR   (PIN_DIGITAL solo matchea 'D1', ident matchea 3)
//   D63 -> IDENTIFICADOR   (PIN_DIGITAL solo matchea 'D6')

PIN_ANALOGICO options { caseInsensitive = false; } : 'A' [0-5];

PIN_DIGITAL   options { caseInsensitive = false; } : 'D' ('1' [0-3] | [0-9]);

// ── LITERALES ────────────────────────────────────────────────────

NUMERO : [0-9]+ ('.' [0-9]+)?;

CADENA : '"' ~["\r\n]* '"';

IDENTIFICADOR : [a-z_] [a-z0-9_]*;   // caseInsensitive=true cubre A-Z

// ── DELIMITADORES ────────────────────────────────────────────────

PUNTO_COMA : ';';
LPAREN     : '(';
RPAREN     : ')';
LBRACE     : '{';
RBRACE     : '}';

// ── TRIVIA ───────────────────────────────────────────────────────
// NUEVA_LINEA va al canal POR DEFECTO: el salto de linea es separador
// obligatorio de instrucciones. Esto le da al parser un punto de
// resincronizacion por linea cuando hay un error de sintaxis, en vez de
// tragarse la linea siguiente.
//
// Ojo: un comentario de bloque multilinea se lleva los saltos que contiene.
//   esperar 100 ms /* nota
//   */ apagar led 13
// pierde el separador entre las dos instrucciones. Caso raro, pero existe.

NUEVA_LINEA : '\r'? '\n';

WS : [ \t\r]+ -> channel(HIDDEN);

// Comentario de bloque cerrado o SIN cerrar en una sola regla.
// Si no termina en '*/', el adaptador reporta el error. Definirlo asi evita
// que una regla '/*' .*? EOF le gane por longitud a la version bien formada.
COMENTARIO_BLOQUE : '/*' .*? ('*/' | EOF) -> channel(HIDDEN);

COMENTARIO_NUMERAL : '#'  ~[\r\n]* -> channel(HIDDEN);
COMENTARIO_LINEA   : '//' ~[\r\n]* -> channel(HIDDEN);

// ── REGLAS DE ERROR ──────────────────────────────────────────────
// Al capturar los errores como tokens (en vez de dejar que ANTLR los
// descarte) se conserva el token 'Error' del reporte y la alineacion del
// flujo, igual que hace lexer.py.

CADENA_NO_CERRADA : '"' ~["\r\n]*;   // llego a fin de linea o EOF sin cerrar

IGUAL_SUELTO : '=';   // mensaje: use '==' para comparar
ADMIRACION   : '!';   // '!' sin '='
BARRA_SUELTA : '/';   // '/' que no abre comentario

CARACTER_INVALIDO : . ;   // catch-all: @ $ % & etc.
