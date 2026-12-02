# Decisiones de diseño — Arduino a Español

Registro de las decisiones que dan forma al compilador: qué se decidió,
por qué, y qué consecuencia tiene. Están agrupadas por fase.

---

## Generales

### 1. ANTLR 4 como base única del análisis léxico y sintáctico

**Decisión.** El analizador léxico escrito a mano (`lexer.py`) se reemplazó
por uno generado con ANTLR 4.13.2 a partir de `grammar/*.g4`.

**Motivo.** Existían dos versiones del léxico que no describían el mismo
lenguaje: el borrador `.g4` aceptaba pines inexistentes como `D63` y no
reconocía mayúsculas. Mantener dos implementaciones obligaba a
sincronizarlas a mano.

**Consecuencia.** Se mantiene solo la descripción del lenguaje; el código
del analizador se regenera. `src/generated/` no se edita nunca a mano.

### 2. Gramática separada en lexer y parser

**Decisión.** `ArduinoEspanolLexer.g4` define las palabras y
`ArduinoEspanolParser.g4` el orden, enlazados con `tokenVocab`.

**Motivo.** Permitió validar el léxico de forma aislada antes de escribir
una sola regla sintáctica.

### 3. `src/generated/` incluido en el repositorio

**Decisión.** El código que genera ANTLR se versiona junto con el resto.

**Motivo.** El proyecto se ejecuta recién descargado, sin instalar Java ni
la herramienta de ANTLR. Solo hace falta regenerar si cambia un `.g4`.

### 4. El pipeline se detiene en la primera fase con errores

**Decisión.** Si el léxico falla, no se parsea; si el sintáctico falla, no
se analiza la semántica; si la semántica falla, no se genera código.

**Motivo.** Analizar algo que ya se sabe incorrecto produce errores en
cascada que ocultan el problema real.

---

## Fase léxica

### 5. Palabras clave insensibles a mayúsculas; pines sensibles

**Decisión.** `CONFIGURAR` y `configurar` son la misma palabra, pero `A0`
es un pin y `a0` un identificador.

**Motivo.** Es un lenguaje educativo: no debe fallar por mayúsculas. Los
pines conservan la distinción porque `a0` es un nombre de variable
plausible.

**Implementación.** `options { caseInsensitive = true; }` a nivel de
gramática y `caseInsensitive = false` en las reglas de pines.

### 6. Rango de pines por coincidencia más larga

**Decisión.** `PIN_DIGITAL : 'D' ('1' [0-3] | [0-9])`, declarada antes de
`IDENTIFICADOR`.

**Motivo.** ANTLR elige la coincidencia más larga y desempata por orden de
declaración. Así `D13` es pin, y `D14` o `D63` caen en identificador, sin
escribir acciones semánticas en la gramática.

### 7. Los errores léxicos son tokens

**Decisión.** Caracteres inválidos, `=` suelto y cadenas sin cerrar tienen
reglas propias en lugar de dejar que ANTLR los descarte.

**Motivo.** ANTLR por defecto descarta el carácter y avisa en inglés. Con
reglas explícitas los mensajes quedan en español y el flujo de tokens no
se desalinea.

---

## Fase sintáctica

### 8. El salto de línea es separador obligatorio

**Decisión.** Cada instrucción va en su línea; `;` sirve como alternativa.
`encender led 13 apagar led 13` se rechaza.

**Motivo.** Da un punto de resincronización por línea: un error no
contamina la instrucción siguiente y el mensaje señala la línea correcta.

### 9. Bloques con cierre explícito

**Decisión.** `si … fin_si` y `repetir … fin_repetir`.

**Motivo.** Elimina la ambigüedad del *dangling else* y hace evidente
dónde termina cada bloque anidado.

### 10. Unidades de tiempo separadas de los grados

**Decisión.** `unidadTiempo → MS | SEGUNDOS`; `GRADOS` solo aparece dentro
de `mover servo`.

**Motivo.** Con una sola regla de unidades, `esperar 500 grados` era
sintácticamente válido.

### 11. Las palabras clave son reservadas

**Decisión.** `led`, `sensor`, `boton`, `pantalla`, etc. no pueden usarse
como nombres de variable.

**Motivo.** El lexer las convierte en su token propio, nunca en
`IDENTIFICADOR`. Se detectó con un caso real (`leer sensor en A1 como
boton`) que se conserva como prueba en `palabra_reservada.ard`.

### 12. Mensajes de error del parser en español

**Decisión.** Un `ErrorListener` propio reemplaza al de ANTLR y reporta
línea, columna y token inesperado en español.

### 13. Analizador ascendente SLR(1) como complemento

**Decisión.** Además del parser descendente de ANTLR, `analizador_slr.py`
implementa desde cero un analizador ascendente SLR(1).

**Motivo.** ANTLR usa ALL(\*), que es descendente; la materia requiere el
algoritmo ascendente. El SLR no reemplaza a ANTLR: demuestra el algoritmo
sobre la misma gramática.

**Consecuencia.** La gramática BNF (`grammar/gramatica_slr.txt`) trata el
separador como *terminador* (`linea → instruccion SEP`). La forma EBNF de
ANTLR, con separador opcional al inicio y al final, produce conflictos
desplazar/reducir en SLR(1). Con el cambio, la gramática es SLR(1) sin
conflictos: 47 producciones y 89 estados. Ambos analizadores coinciden en
los 23 casos de prueba.

---

## Fase semántica

### 14. `leer sensor` exige destino

**Decisión.** `leer sensor en A0 como luz`.

**Motivo.** La forma anterior, `leer sensor en A0`, leía el valor y lo
descartaba. Además era la única forma de crear los identificadores que
las condiciones ya aceptaban.

### 15. Ámbito único global y un solo tipo

**Decisión.** Toda variable es global y entera; no hay funciones ni
variables locales.

**Motivo.** Es un lenguaje de propósito específico para hardware, diseñado
en la etapa anterior, sin subrutinas. Una variable creada dentro de un
`repetir` sigue existiendo después; no hace falta una pila de ámbitos.

**Consecuencia.** Las validaciones de "tipo" se expresan como
compatibilidad eléctrica: escribir en un pin de entrada o leer de uno de
salida es error semántico.

### 16. Pines normalizados

**Decisión.** `13` y `D13` se registran bajo la misma clave, `D13`.

**Motivo.** Son el mismo pin físico; `configurar pin 13` seguido de
`encender led D13` debe ser válido.

### 17. Pantalla LCD por I2C, sin pin

**Decisión.** `escribir pantalla "Hola"` no pide pin: se asume LCD I2C en
el bus estándar (A4 y A5 en Arduino Uno, dirección `0x27`, 16×2).

**Motivo.** Es la conexión habitual de un LCD y evita una regla de
gramática con un pin que siempre sería el mismo.

**Consecuencia.** A4 y A5 quedan reservados. Configurarlos para otra cosa
en un programa que usa pantalla es error semántico (`conflicto_i2c.ard`).

### 18. Rangos físicos de Arduino Uno

**Decisión.** Pines digitales D0–D13, analógicos A0–A5, servo 0–180°.
Las constantes están al inicio de `tabla_simbolos.py`.

**Motivo.** Un `.ino` que compila pero usa un pin inexistente falla en la
placa, no en el compilador.

---

## Generación de código

### 19. Del árbol al `.ino`, sin código intermedio

**Decisión.** No se genera código de tres direcciones ni bytecode: el
árbol se traduce directamente a código Arduino.

**Motivo.** Es un traductor de un lenguaje fuente a un solo destino, sin
fase de optimización; una representación intermedia no aportaría nada.

### 20. Dos recorridos del árbol

**Decisión.** La primera pasada (`analizador_semantico.py`) llena la tabla
de símbolos; la segunda (`generador_arduino.py`) genera el código
consultándola.

**Motivo.** Los `#include <Servo.h>`, los objetos globales y los
`pinMode()` van al principio del archivo, pero solo se conocen después de
leer todo el programa.

### 21. Patrón Visitor en lugar de Listener

**Decisión.** El parser se genera con `-visitor -no-listener`.

**Motivo.** Con Visitor cada método controla el orden en que visita a sus
hijos. El generador lo necesita para escribir `if (…) {`, visitar la rama,
escribir `} else {` y visitar la otra.

### 22. Contador propio por cada `repetir`

**Decisión.** Cada bucle usa su variable: `i1`, `i2`, …

**Motivo.** Dos `repetir` anidados con la misma variable de control
generarían un `.ino` incorrecto.

---

## Pruebas

### 23. Cada caso inválido debe fallar en su fase exacta

**Decisión.** `tools/pruebas.py` no solo verifica que un caso inválido
falle, sino que falle en la fase que le corresponde.

**Motivo.** Un caso semántico que fallara en el parser no estaría probando
lo que dice probar.
