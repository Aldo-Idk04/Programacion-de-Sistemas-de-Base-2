# Arduino a Español — Compilador Completo

Compilador educativo que traduce **Arduino a Español**, un lenguaje en
español para controlar placas Arduino, a código `.ino` listo para el
Arduino IDE.

Incluye las cuatro fases: analizador léxico, analizador sintáctico,
analizador semántico con tabla de símbolos, y generación de código. Como
extra, un analizador sintáctico **ascendente SLR(1)** implementado desde
cero.

## Información del Curso

| Campo       | Valor                              |
| ----------- | ---------------------------------- |
| Materia     | Programación de Sistemas de Base 2 |
| Institución | Universidad Autónoma de Tamaulipas |
| Semestre    | 9.º semestre (periodo 2026-3)      |
| Profesor    | Muñoz Quintero Dante Adolfo        |

## Integrantes del Equipo

| Nombre                         | Matrícula   |
| ------------------------------ | ----------- |
| Gomez Rubio Iram Said          | a2223330159 |
| Reyes Avalos Joshua Emmanuel   | a2223330185 |
| Contreras Morales Ricardo Axel | a2223330147 |
| Serrano Vargas Aldo Antonio    | a2223330198 |

## Qué hace

Entrada — `tests/valid/programa1.ard`:

```
# programa 1 de prueba
configurar pin 13 como salida
configurar pin A0 como entrada

encender led 13
esperar 500 ms
apagar led 13

leer sensor en A0 como luz
si luz > 512 entonces
    encender led 13
sino
    apagar led 13
fin_si
```

Salida — `examples/programa1.ino`:

```cpp
// Generado automaticamente por ArduinoEspanol
// Fuente: programa1.ard

int luz = 0;

void setup() {
  pinMode(13, OUTPUT);
  pinMode(A0, INPUT);
}

void loop() {
  digitalWrite(13, HIGH);
  delay(500);
  digitalWrite(13, LOW);
  luz = analogRead(A0);
  if (luz > 512) {
    digitalWrite(13, HIGH);
  } else {
    digitalWrite(13, LOW);
  }
}
```

## Arquitectura

![Arquitectura del compilador](docs/arquitectura.png)

| Fase | Entrada | Salida | Responsabilidad |
|---|---|---|---|
| 1 · Léxico | archivo `.ard` | lista de tokens | Tokenización (ANTLR) |
| 2 · Sintáctico | tokens | árbol de parseo | Validar estructura (ANTLR) |
| 3 · Semántico | árbol | tabla de símbolos | Pines, variables, rangos |
| 4 · Generación | árbol + tabla | archivo `.ino` | Traducir a Arduino |

**No hay fase de código intermedio.** Del árbol se pasa directo al código
producto. Sí hay **dos recorridos** del árbol: el primero llena la tabla
de símbolos, el segundo genera el código consultándola. Esto es necesario
porque los `#include` y las declaraciones globales van al principio del
`.ino`, pero solo se conocen después de haber leído todo el programa.

### Gramática

![Árbol de producciones de la gramática](docs/diagrama_gramatica.png)

Las reglas completas están en `grammar/ArduinoEspanolParser.g4`; su
versión BNF, en `grammar/gramatica_slr.txt`.

## Instalación

Requisitos: **Python 3.12 o superior** (probado con Python 3.12 y 3.13 en
Windows).

```powershell
pip install -r requirements.txt
```

`src/generated/` viene incluido en el repositorio a propósito, para que el
proyecto se ejecute sin instalar Java ni ANTLR. Solo hace falta regenerar
si se modifican los `.g4`:

```powershell
antlr4 -Dlanguage=Python3 -Xexact-output-dir -o src/generated grammar/ArduinoEspanolLexer.g4
antlr4 -Dlanguage=Python3 -Xexact-output-dir -visitor -no-listener -lib src/generated -o src/generated grammar/ArduinoEspanolParser.g4
```

## Cómo Ejecutar

```powershell
# pipeline completo: léxico → sintáctico → semántico → .ino
python src/main.py tests/valid/programa1.ard

# además escribe el archivo generado
python src/main.py tests/valid/programa1.ard -o salida.ino

# detenerse en una fase
python src/main.py tests/valid/programa1.ard --solo-lexico
python src/main.py tests/valid/programa1.ard --hasta-semantico

# mostrar el árbol de parseo
python src/main.py tests/valid/programa1.ard --arbol

# agregar el análisis ascendente SLR(1)
python src/main.py tests/valid/programa1.ard --slr
```

Programas con errores:

```powershell
python src/main.py tests/invalid/lexico/errores1.ard
python src/main.py tests/invalid/sintactico/si_sin_fin.ard
python src/main.py tests/invalid/semantico/pin_no_configurado.ard
```

### Herramientas

```powershell
python tools/pruebas.py                 # batería completa (23 casos)
python tools/pruebas.py -v              # con el detalle de cada error
python tools/probar_parser.py tests/valid/programa3.ard
python tools/probar_descendente.py tests/valid/programa1.ard
python src/analizador_slr.py            # tablas SLR
python src/analizador_slr.py --estados  # colección canónica LR(0)
python tools/probar_slr.py tests/valid/programa1.ard
```

## El Lenguaje

La extensión de los archivos fuente es `.ard`.

| Categoría | Palabras |
|---|---|
| Acciones | `configurar` `encender` `apagar` `leer` `escribir` `esperar` `mover` `repetir` |
| Componentes | `led` `sensor` `servo` `buzzer` `motor` `boton` `pantalla` |
| Palabras clave | `pin` `como` `en` `a` `durante` `veces` |
| Modos | `entrada` `salida` `entrada_pullup` |
| Valores digitales | `alto` `bajo` |
| Control | `si` `entonces` `sino` `fin_si` `fin_repetir` |
| Operadores | `>` `<` `>=` `<=` `==` `!=` |
| Unidades | `ms` `segundos` `grados` |
| Pines | `A0`–`A5`, `D0`–`D13`, o el número suelto |
| Literales | números, cadenas entre comillas |
| Separadores | salto de línea, `;` |
| Comentarios | `# …` `// …` `/* … */` |

### Reglas

- **Cada instrucción va en su propia línea.** El salto de línea es
  separador obligatorio; `;` también sirve.
- **`leer sensor` exige destino:** `leer sensor en A0 como luz`.
- **Las palabras clave son reservadas:** `boton`, `led`, `motor` no
  pueden ser nombres de variable.
- **Las mayúsculas no importan** en palabras clave. Los pines sí
  distinguen: `A0` es un pin, `a0` un identificador.
- **La pantalla usa el bus I2C**, que en Arduino Uno ocupa A4 y A5. Por
  eso `escribir pantalla` no pide pin, y configurar A4 o A5 para otra
  cosa es un error semántico.

## Qué valida cada fase

**Léxica** — caracteres inválidos, cadenas sin cerrar, comentarios de
bloque sin cerrar.

**Sintáctica** — estructura: un `si` sin su `fin_si`, instrucciones sin
separador, una condición incompleta.

**Semántica** — lo que la gramática no puede ver porque no tiene memoria:

| Validación | Ejemplo que se rechaza |
|---|---|
| Pin no configurado | `encender led 7` sin su `configurar` |
| Modo incorrecto | escribir en un pin de entrada |
| Variable no declarada | `si temperatura > 30` sin `leer … como temperatura` |
| Rango de pin | `configurar pin 99 como salida` |
| Rango de servo | `mover servo D9 a 400 grados` |
| Conflicto I2C | usar pantalla y configurar A4 |

También emite advertencias: pines configurados que nunca se usan,
variables que se leen pero nunca se consultan, `repetir 0 veces`.

## Analizador Ascendente SLR(1)

Además del descendente de ANTLR, `src/analizador_slr.py` implementa un
analizador **ascendente** desde cero, sin depender de ANTLR: lee la
gramática BNF, calcula PRIMERO y SIGUIENTE, construye la colección
canónica de elementos LR(0), arma las tablas ACCIÓN e IR_A y analiza con
pila.

La gramática resultó **SLR(1) sin conflictos**: 47 producciones, 89
estados.

Los dos analizadores coinciden en los 23 casos de prueba. Dos algoritmos
que recorren el árbol en direcciones opuestas reconocen el mismo lenguaje.

La gramática BNF (`grammar/gramatica_slr.txt`) trata el separador como
*terminador* en lugar de separador opcional, porque la forma EBNF de
ANTLR genera conflictos desplazar/reducir en SLR(1). No es un defecto:
es la diferencia de poder entre ALL(\*) y SLR(1).

## Pruebas

```powershell
python tools/pruebas.py
```

23 casos en cuatro grupos, cada uno con su expectativa. Lo que se verifica
no es solo que un caso inválido falle, sino que **falle en la fase
correcta**.

| Grupo | Casos | Expectativa |
|---|---|---|
| `tests/valid/` | 5 | pasan las 4 fases y generan código |
| `tests/invalid/lexico/` | 2 | fallan en la fase 1 |
| `tests/invalid/sintactico/` | 10 | fallan en la fase 2 |
| `tests/invalid/semantico/` | 6 | fallan en la fase 3 |

## Documentación

| Archivo | Contenido |
|---|---|
| `docs/entregable_final.pdf` | Especificación, implementación y demostración funcional |
| `docs/arquitectura.png` | Diagrama de las cuatro fases del compilador |
| `docs/diagrama_gramatica.png` | Árbol de producciones de la gramática |
| `docs/design_decisions.md` | Decisiones de diseño y su justificación |

## Estructura del Proyecto

```
ArduinoEspanol/
├── grammar/
│   ├── ArduinoEspanolLexer.g4     definición léxica (ANTLR)
│   ├── ArduinoEspanolParser.g4    definición sintáctica (ANTLR)
│   └── gramatica_slr.txt          la misma gramática en BNF, para SLR(1)
├── src/
│   ├── generated/                 código generado por ANTLR (no editar)
│   ├── main.py                    pipeline de las 4 fases
│   ├── lexer_antlr.py             fase 1 — léxico
│   ├── analizador_semantico.py    fase 3 — visitor que llena la tabla
│   ├── tabla_simbolos.py          tabla de símbolos y validaciones
│   ├── generador_arduino.py       fase 4 — visitor que emite el .ino
│   ├── analizador_slr.py          analizador ascendente SLR(1)
│   ├── tokens.py                  tipos de token
│   └── errors.py                  reporte de errores
├── tools/
│   ├── pruebas.py                 batería de regresión (23 casos)
│   ├── probar_parser.py           árbol de parseo
│   ├── probar_descendente.py      traza del descendente
│   └── probar_slr.py              traza del ascendente
├── tests/
│   ├── valid/                     5 programas correctos
│   └── invalid/{lexico,sintactico,semantico}/
├── examples/                      los .ard con su .ino generado
├── docs/
│   ├── entregable_final.pdf       documento entregable
│   ├── arquitectura.png           diagrama de arquitectura
│   ├── diagrama_gramatica.png     árbol de producciones
│   └── design_decisions.md        decisiones de diseño
├── capturas/
└── requirements.txt
```

## Trabajo Futuro

- Expresiones aritméticas (`luz * 2`, `temperatura - 10`)
- Variables asignables además de las que crea `leer sensor`
- Más componentes: ultrasónico, DHT, matriz de LEDs
- Optimización del código generado (eliminar escrituras redundantes)
