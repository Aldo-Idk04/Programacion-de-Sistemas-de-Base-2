# Decisiones de Diseño — Arduino a Español

Este documento resume las decisiones técnicas tomadas durante el diseño e implementación del compilador completo **Arduino a Español** (`src/` y `grammar/`).

---

## 1. Separación de gramáticas ANTLR e inclusión de `src/generated/`

- **Decisión:** Separar la definición en `grammar/ArduinoEspanolLexer.g4` y `grammar/ArduinoEspanolParser.g4`, e incluir los archivos generados por ANTLR 4 en `src/generated/`.
- **Motivo:** Separar el lexer del parser (`tokenVocab = ArduinoEspanolLexer`) permite validar el análisis léxico de forma independiente. Además, incluir `src/generated/` garantiza que el compilador pueda ejecutarse instalando únicamente `antlr4-python3-runtime==4.13.2`, sin exigir Java ni `antlr4-tools` al usuario final.

---

## 2. `NUEVA_LINEA` como separador obligatorio y punto de resincronización

- **Decisión:** Enviar espacios (`WS`) y comentarios (`#`, `//`, `/* ... */`) al canal oculto (`channel(HIDDEN)`), pero mantener `NUEVA_LINEA` en el canal por defecto junto con `PUNTO_COMA` (`sep : (NUEVA_LINEA | PUNTO_COMA)+`).
- **Motivo:** Cada instrucción del lenguaje se escribe en su propia línea (o separada por `;`), evitando que dos instrucciones seguidas en la misma línea sin separador se acepten por error. Además, esto le da al parser un punto natural de resincronización por línea cuando ocurre un error sintáctico.

---

## 3. Insensibilidad a mayúsculas selectiva en pines y palabras clave

- **Decisión:** Activar `options { caseInsensitive = true; }` a nivel global en `ArduinoEspanolLexer.g4`, pero desactivarla explícitamente en `PIN_ANALOGICO` (`A0`–`A5`) y `PIN_DIGITAL` (`D0`–`D13`).
- **Motivo:** Permite escribir palabras clave en cualquier combinación (`si`, `Si`, `SI`), pero obliga a distinguir pines de hardware (`A0`, `D9`) de posibles nombres de variable en minúscula (`a0`). También se declaran antes que `IDENTIFICADOR` para ganar el desempate de longitud igual.

---

## 4. Bloques con cierre explícito (`fin_si` y `fin_repetir`)

- **Decisión:** Usar delimitadores explícitos de cierre (`fin_si` y `fin_repetir`) en lugar de llaves `{ }` o indentación significativa.
- **Motivo:** Hace la sintaxis más cercana al español estructurado y elimina por completo la ambigüedad del *dangling-else* al anidar condicionales `si ... sino ... fin_si`.

---

## 5. Traducción directa en dos pasadas (sin código intermedio)

- **Decisión:** No generar bytecode ni código de tres direcciones; en su lugar, recorrer el árbol de parseo de ANTLR dos veces con el patrón *Visitor*:
  1. **Pasada 1 (`src/analizador_semantico.py`):** Llena `TablaSimbolos` (`src/tabla_simbolos.py`) y reporta errores y advertencias semánticas.
  2. **Pasada 2 (`src/generador_arduino.py`):** Emite el archivo `.ino` final consultando la tabla.
- **Motivo:** En C/C++ para Arduino, las cabeceras (`#include <Servo.h>`, `#include <Wire.h>`, `#include <LiquidCrystal_I2C.h>`), los objetos globales (`Servo`, `lcd`), las variables y el bloque `setup()` con los `pinMode()` van al principio del archivo, pero solo se conocen después de haber recorrido todo el programa.

---

## 6. Ámbito global único, normalización de pines y conflicto I2C

- **Decisión:**
  - Usar un ámbito global único en `TablaSimbolos` (el lenguaje no tiene subrutinas ni variables locales aún).
  - Normalizar pines digitales equivalentes (`13` y `D13` → `'D13'`).
  - Validar rangos de Arduino Uno (`D0`–`D13`, `A0`–`A5`, servomotor `0`–`180` grados) y modos compatibles (`entrada` / `entrada_pullup` vs. `salida`).
  - Reservar automáticamente `A4` (SDA) y `A5` (SCL) cuando el programa utiliza `escribir pantalla` (LCD I2C), rechazando configurarlos para otro componente.
  - Asignar contadores secuenciales (`i1`, `i2`, ...) en `visitInstrRepetir` para evitar colisiones de variable en bucles anidados.

---

## 7. Analizador ascendente SLR(1) complementario

- **Decisión:** Mantener `src/analizador_slr.py` con la gramática en BNF pura (`grammar/gramatica_slr.txt`) como alternativa ascendente independiente de ANTLR (`--slr` y `tools/probar_slr.py`).
- **Motivo:** Demuestra que dos algoritmos opuestos (descendente ALL(\*) y ascendente SLR(1)) reconocen el mismo lenguaje. En la gramática BNF el separador se modela como terminador obligatorio para evitar conflictos desplazar/reducir, obteniendo una tabla SLR(1) sin conflictos con **47 producciones y 89 estados LR(0)**.

---

## 8. Manejo tolerante de errores léxicos y detención por fase

- **Decisión:** Capturar tokens de error explícitos (`CARACTER_INVALIDO`, `IGUAL_SUELTO`, `ADMIRACION`, `BARRA_SUELTA`, `CADENA_NO_CERRADA`) en `ArduinoEspanolLexer.g4` para acumular todos los errores léxicos de la entrada, mientras que en `src/main.py` el pipeline se detiene al concluir cualquier fase que haya registrado errores.
- **Motivo:** En la fase léxica conviene informar todos los caracteres inválidos en una sola corrida; en cambio, continuar al análisis semántico o a la generación de código con un árbol sintácticamente roto produciría errores en cascada sin valor útil.
