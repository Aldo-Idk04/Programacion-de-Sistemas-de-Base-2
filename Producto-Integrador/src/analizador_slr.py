"""
analizador_slr.py - analizador sintactico ASCENDENTE SLR(1).

Implementa el algoritmo completo de desplazamiento-reduccion:

    1. Lectura de la gramatica en BNF
    2. Conjuntos PRIMERO y SIGUIENTE
    3. Coleccion canonica de elementos LR(0)  (cerradura e ir_a)
    4. Tablas ACCION e IR_A, con deteccion de conflictos
    5. Analisis con pila, produciendo la traza paso a paso

Es un modulo INDEPENDIENTE de ANTLR. ANTLR es descendente (ALL(*)) y
sigue siendo el motor del traductor; esto demuestra el algoritmo
ascendente sobre la misma gramatica.

Uso directo:
    python src/analizador_slr.py                    # tablas y conjuntos
    python src/analizador_slr.py --estados          # coleccion canonica
"""

from pathlib import Path
from typing import Dict, List, Set, Tuple, FrozenSet
import sys

FIN = '$'          # marcador de fin de entrada
VACIO = 'vacio'    # como se escribe epsilon en el archivo de gramatica
EPSILON = 'ε'


# ═════════════════════════════════════════════════════════════════
#  1. GRAMATICA
# ═════════════════════════════════════════════════════════════════

class Produccion:
    __slots__ = ('izq', 'der', 'indice')

    def __init__(self, izq: str, der: Tuple[str, ...], indice: int):
        self.izq = izq
        self.der = der
        self.indice = indice

    def __repr__(self) -> str:
        cuerpo = ' '.join(self.der) if self.der else EPSILON
        return f"{self.izq} -> {cuerpo}"

    def con_punto(self, pos: int) -> str:
        partes = list(self.der)
        partes.insert(pos, '.')
        return f"{self.izq} -> {' '.join(partes) if partes else '.'}"


class Gramatica:

    def __init__(self, texto: str):
        self.producciones: List[Produccion] = []
        self.no_terminales: List[str] = []
        self.terminales: List[str] = []

        self._leer(texto)

        self.inicio = self.producciones[0].izq

        # Gramatica aumentada: S' -> inicio. Le da al analizador un
        # unico estado de aceptacion.
        self.inicio_aumentado = self.inicio + "'"
        self.producciones.insert(
            0, Produccion(self.inicio_aumentado, (self.inicio,), 0))
        for i, p in enumerate(self.producciones):
            p.indice = i
        self.no_terminales.insert(0, self.inicio_aumentado)

        self._clasificar_simbolos()
        self.PRIMERO = self._calcular_primero()
        self.SIGUIENTE = self._calcular_siguiente()

    # ── lectura ──────────────────────────────────────────────────

    def _leer(self, texto: str) -> None:
        for cruda in texto.splitlines():
            linea = cruda.split('#')[0].strip()
            if not linea or '->' not in linea:
                continue

            izq, derecha = linea.split('->', 1)
            izq = izq.strip()

            if izq not in self.no_terminales:
                self.no_terminales.append(izq)

            for alternativa in derecha.split('|'):
                simbolos = alternativa.split()
                if simbolos == [VACIO]:
                    simbolos = []
                self.producciones.append(
                    Produccion(izq, tuple(simbolos), len(self.producciones)))

    def _clasificar_simbolos(self) -> None:
        """Todo simbolo que no aparece a la izquierda de alguna produccion
        es terminal."""
        vistos = []
        for p in self.producciones:
            for s in p.der:
                if s not in self.no_terminales and s not in vistos:
                    vistos.append(s)
        self.terminales = vistos + [FIN]

    def es_terminal(self, simbolo: str) -> bool:
        return simbolo in self.terminales

    def producciones_de(self, no_terminal: str) -> List[Produccion]:
        return [p for p in self.producciones if p.izq == no_terminal]

    # ── 2. PRIMERO ───────────────────────────────────────────────

    def _calcular_primero(self) -> Dict[str, Set[str]]:
        """
        PRIMERO(X) = terminales con los que puede empezar una cadena
        derivada de X. Se calcula por punto fijo: repetir hasta que
        ningun conjunto crezca.
        """
        primero: Dict[str, Set[str]] = {t: {t} for t in self.terminales}
        for nt in self.no_terminales:
            primero[nt] = set()

        cambio = True
        while cambio:
            cambio = False
            for p in self.producciones:
                antes = len(primero[p.izq])

                if not p.der:                      # X -> ε
                    primero[p.izq].add(EPSILON)
                else:
                    for simbolo in p.der:
                        primero[p.izq] |= (primero[simbolo] - {EPSILON})
                        if EPSILON not in primero[simbolo]:
                            break
                    else:
                        # todos los simbolos derivan ε
                        primero[p.izq].add(EPSILON)

                if len(primero[p.izq]) != antes:
                    cambio = True

        return primero

    def primero_de_cadena(self, cadena: Tuple[str, ...]) -> Set[str]:
        resultado: Set[str] = set()
        for simbolo in cadena:
            resultado |= (self.PRIMERO[simbolo] - {EPSILON})
            if EPSILON not in self.PRIMERO[simbolo]:
                return resultado
        resultado.add(EPSILON)
        return resultado

    # ── 3. SIGUIENTE ─────────────────────────────────────────────

    def _calcular_siguiente(self) -> Dict[str, Set[str]]:
        """
        SIGUIENTE(A) = terminales que pueden aparecer inmediatamente
        despues de A. Es lo que SLR(1) usa para decidir CUANDO reducir,
        y es justo lo que lo distingue de LR(0).
        """
        siguiente: Dict[str, Set[str]] = {nt: set() for nt in self.no_terminales}
        siguiente[self.inicio_aumentado].add(FIN)

        cambio = True
        while cambio:
            cambio = False
            for p in self.producciones:
                for i, simbolo in enumerate(p.der):
                    if simbolo not in self.no_terminales:
                        continue

                    antes = len(siguiente[simbolo])
                    resto = p.der[i + 1:]
                    prim = self.primero_de_cadena(resto) if resto else {EPSILON}

                    siguiente[simbolo] |= (prim - {EPSILON})
                    if EPSILON in prim:
                        siguiente[simbolo] |= siguiente[p.izq]

                    if len(siguiente[simbolo]) != antes:
                        cambio = True

        return siguiente


# ═════════════════════════════════════════════════════════════════
#  4. COLECCION CANONICA LR(0) Y TABLAS
# ═════════════════════════════════════════════════════════════════

# Un elemento LR(0) es (indice_de_produccion, posicion_del_punto)
Elemento = Tuple[int, int]


class TablaSLR:

    def __init__(self, g: Gramatica):
        self.g = g
        self.estados: List[FrozenSet[Elemento]] = []
        self.accion: Dict[Tuple[int, str], Tuple] = {}
        self.ir_a: Dict[Tuple[int, str], int] = {}
        self.conflictos: List[str] = []

        self._construir_estados()
        self._construir_tablas()

    # ── cerradura e ir_a ─────────────────────────────────────────

    def cerradura(self, elementos: Set[Elemento]) -> FrozenSet[Elemento]:
        """
        Si un elemento tiene el punto justo antes de un no terminal A,
        hay que agregar todos los elementos A -> . algo, porque en ese
        punto el analizador podria estar empezando a reconocer una A.
        """
        cerrado = set(elementos)
        pendientes = list(elementos)

        while pendientes:
            indice, punto = pendientes.pop()
            p = self.g.producciones[indice]

            if punto >= len(p.der):
                continue
            siguiente = p.der[punto]
            if siguiente not in self.g.no_terminales:
                continue

            for q in self.g.producciones_de(siguiente):
                nuevo = (q.indice, 0)
                if nuevo not in cerrado:
                    cerrado.add(nuevo)
                    pendientes.append(nuevo)

        return frozenset(cerrado)

    def transicion(self, estado: FrozenSet[Elemento],
                   simbolo: str) -> FrozenSet[Elemento]:
        """ir_a(I, X): avanzar el punto sobre X en todos los elementos."""
        movidos = {
            (indice, punto + 1)
            for indice, punto in estado
            if punto < len(self.g.producciones[indice].der)
            and self.g.producciones[indice].der[punto] == simbolo
        }
        return self.cerradura(movidos) if movidos else frozenset()

    def _construir_estados(self) -> None:
        inicial = self.cerradura({(0, 0)})
        self.estados = [inicial]
        indices = {inicial: 0}

        pendientes = [inicial]
        simbolos = self.g.no_terminales + self.g.terminales

        while pendientes:
            estado = pendientes.pop(0)
            for simbolo in simbolos:
                destino = self.transicion(estado, simbolo)
                if not destino:
                    continue
                if destino not in indices:
                    indices[destino] = len(self.estados)
                    self.estados.append(destino)
                    pendientes.append(destino)

        self._indices = indices

    # ── ACCION e IR_A ────────────────────────────────────────────

    def _registrar(self, i: int, terminal: str, accion: Tuple) -> None:
        clave = (i, terminal)
        previa = self.accion.get(clave)

        if previa is not None and previa != accion:
            tipo = ('desplazar/reducir'
                    if {previa[0], accion[0]} == {'d', 'r'}
                    else 'reducir/reducir')
            self.conflictos.append(
                f"Estado {i}, terminal '{terminal}': conflicto {tipo} "
                f"entre {self._texto_accion(previa)} y "
                f"{self._texto_accion(accion)}"
            )
            return          # se conserva la primera, como hace yacc

        self.accion[clave] = accion

    def _construir_tablas(self) -> None:
        for i, estado in enumerate(self.estados):
            for indice, punto in estado:
                p = self.g.producciones[indice]

                if punto < len(p.der):
                    simbolo = p.der[punto]
                    destino = self.transicion(estado, simbolo)
                    if not destino:
                        continue
                    j = self._indices[destino]

                    if self.g.es_terminal(simbolo):
                        self._registrar(i, simbolo, ('d', j))   # desplazar
                    else:
                        self.ir_a[(i, simbolo)] = j
                else:
                    # punto al final: toca reducir
                    if p.izq == self.g.inicio_aumentado:
                        self._registrar(i, FIN, ('a',))         # aceptar
                    else:
                        # SLR(1): solo se reduce con los terminales de
                        # SIGUIENTE(izquierda), no con todos.
                        for terminal in sorted(self.g.SIGUIENTE[p.izq]):
                            self._registrar(i, terminal, ('r', indice))

    def _texto_accion(self, a: Tuple) -> str:
        if a[0] == 'd':
            return f"d{a[1]}"
        if a[0] == 'r':
            return f"r{a[1]}"
        return "acc"

    @property
    def hay_conflictos(self) -> bool:
        return len(self.conflictos) > 0


# ═════════════════════════════════════════════════════════════════
#  5. ANALIZADOR (desplazamiento-reduccion)
# ═════════════════════════════════════════════════════════════════

class AnalizadorSLR:

    def __init__(self, tabla: TablaSLR):
        self.tabla = tabla
        self.g = tabla.g

    def analizar(self, entrada: List[str], max_pasos: int = 5000):
        """
        entrada: lista de nombres de terminal, SIN el '$' final.
        Devuelve (exito, traza, errores). La traza es la tabla de pasos
        que se entrega en el reporte.
        """
        simbolos = list(entrada) + [FIN]
        pila_estados: List[int] = [0]
        pila_simbolos: List[str] = []
        traza: List[Dict] = []
        errores: List[str] = []

        pos = 0
        paso = 0

        while paso < max_pasos:
            paso += 1
            estado = pila_estados[-1]
            actual = simbolos[pos]
            accion = self.tabla.accion.get((estado, actual))

            fila = {
                'paso': paso,
                'pila': ' '.join(
                    f"{s}{e}" for s, e in
                    zip([''] + pila_simbolos, pila_estados)),
                'entrada': ' '.join(simbolos[pos:pos + 6])
                           + (' ...' if len(simbolos) - pos > 6 else ''),
            }

            if accion is None:
                esperados = sorted(
                    t for (i, t) in self.tabla.accion if i == estado)
                fila['accion'] = 'ERROR'
                traza.append(fila)
                errores.append(
                    f"Paso {paso}: no se esperaba '{actual}' en el estado "
                    f"{estado}. Se esperaba alguno de: "
                    f"{', '.join(esperados[:8])}"
                    + (' ...' if len(esperados) > 8 else '')
                )
                return False, traza, errores

            if accion[0] == 'd':
                fila['accion'] = f"desplazar a {accion[1]}"
                traza.append(fila)
                pila_simbolos.append(actual)
                pila_estados.append(accion[1])
                pos += 1

            elif accion[0] == 'r':
                p = self.g.producciones[accion[1]]
                fila['accion'] = f"reducir por {p}"
                traza.append(fila)

                for _ in range(len(p.der)):
                    pila_estados.pop()
                    pila_simbolos.pop()

                destino = self.tabla.ir_a.get((pila_estados[-1], p.izq))
                if destino is None:
                    errores.append(
                        f"Paso {paso}: no hay IR_A para "
                        f"({pila_estados[-1]}, {p.izq})")
                    return False, traza, errores

                pila_simbolos.append(p.izq)
                pila_estados.append(destino)

            else:
                fila['accion'] = 'ACEPTAR'
                traza.append(fila)
                return True, traza, errores

        errores.append("Se excedio el limite de pasos.")
        return False, traza, errores


# ═════════════════════════════════════════════════════════════════
#  REPORTES
# ═════════════════════════════════════════════════════════════════

def cargar(ruta: Path = None) -> Tuple[Gramatica, TablaSLR]:
    if ruta is None:
        ruta = (Path(__file__).resolve().parent.parent
                / 'grammar' / 'gramatica_slr.txt')
    g = Gramatica(ruta.read_text(encoding='utf-8'))
    return g, TablaSLR(g)


def reporte_gramatica(g: Gramatica) -> str:
    L = ["=" * 70, "  GRAMATICA AUMENTADA", "=" * 70, ""]
    for p in g.producciones:
        L.append(f"  ({p.indice:>2})  {p}")
    L.append("")
    L.append(f"  No terminales ({len(g.no_terminales)}): "
             f"{', '.join(g.no_terminales)}")
    L.append("")
    L.append(f"  Terminales ({len(g.terminales)}): "
             f"{', '.join(g.terminales)}")
    return "\n".join(L) + "\n"


def reporte_conjuntos(g: Gramatica) -> str:
    L = ["=" * 70, "  CONJUNTOS PRIMERO Y SIGUIENTE", "=" * 70, ""]
    L.append(f"  {'NO TERMINAL':<16}{'PRIMERO':<32}SIGUIENTE")
    L.append("  " + "-" * 66)
    for nt in g.no_terminales:
        prim = ', '.join(sorted(g.PRIMERO[nt])) or '-'
        sig = ', '.join(sorted(g.SIGUIENTE[nt])) or '-'
        L.append(f"  {nt:<16}{prim[:30]:<32}{sig[:40]}")
    return "\n".join(L) + "\n"


def reporte_estados(t: TablaSLR) -> str:
    L = ["=" * 70, "  COLECCION CANONICA DE ELEMENTOS LR(0)", "=" * 70, ""]
    for i, estado in enumerate(t.estados):
        L.append(f"  Estado {i}")
        for indice, punto in sorted(estado):
            L.append(f"      {t.g.producciones[indice].con_punto(punto)}")
        L.append("")
    return "\n".join(L)


def reporte_tabla(t: TablaSLR) -> str:
    L = ["=" * 70, "  TABLAS ACCION E IR_A", "=" * 70, ""]
    L.append("  d=desplazar  r=reducir  acc=aceptar   (celda vacia = error)")
    L.append("")

    usados_t = [x for x in t.g.terminales
                if any((i, x) in t.accion for i in range(len(t.estados)))]
    usados_n = [x for x in t.g.no_terminales
                if any((i, x) in t.ir_a for i in range(len(t.estados)))]

    # La tabla completa mide miles de caracteres de ancho. Se parte en
    # bloques de columnas y se omiten las filas totalmente vacias del
    # bloque, que si no son ruido puro.
    POR_BLOQUE = 9

    def bloque(titulo, columnas, obtener):
        for inicio in range(0, len(columnas), POR_BLOQUE):
            grupo = columnas[inicio:inicio + POR_BLOQUE]
            L.append(f"  {titulo}  (columnas {inicio + 1}-"
                     f"{inicio + len(grupo)} de {len(columnas)})")
            enc = "  EST |" + "".join(f"{x[:8]:>9}" for x in grupo)
            L.append(enc)
            L.append("  " + "-" * (len(enc) - 2))
            for i in range(len(t.estados)):
                celdas = [obtener(i, x) for x in grupo]
                if not any(celdas):
                    continue
                L.append(f"  {i:>3} |" + "".join(f"{c:>9}" for c in celdas))
            L.append("")

    def celda_accion(i, x):
        a = t.accion.get((i, x))
        return t._texto_accion(a) if a else ''

    def celda_ir_a(i, x):
        j = t.ir_a.get((i, x))
        return str(j) if j is not None else ''

    bloque("ACCION", usados_t, celda_accion)
    bloque("IR_A", usados_n, celda_ir_a)
    if t.hay_conflictos:
        L.append(f"  [!] {len(t.conflictos)} CONFLICTO(S):")
        for c in t.conflictos:
            L.append(f"      {c}")
    else:
        L.append("  [OK] Sin conflictos: la gramatica ES SLR(1).")
    return "\n".join(L) + "\n"


def reporte_traza(traza: List[Dict], errores: List[str],
                  exito: bool) -> str:
    L = ["=" * 100, "  TRAZA DE ANALISIS (desplazamiento-reduccion)",
         "=" * 100, ""]
    L.append(f"  {'PASO':<6}{'PILA':<34}{'ENTRADA':<30}ACCION")
    L.append("  " + "-" * 96)
    for f in traza:
        L.append(f"  {f['paso']:<6}{f['pila'][:32]:<34}"
                 f"{f['entrada'][:28]:<30}{f['accion']}")
    L.append("")
    if exito:
        L.append("  [OK] Cadena ACEPTADA por la gramatica.")
    else:
        L.append("  [!] Cadena RECHAZADA.")
        for e in errores:
            L.append(f"      {e}")
    return "\n".join(L) + "\n"


def _main() -> None:
    g, t = cargar()
    print()
    print(reporte_gramatica(g))
    print(reporte_conjuntos(g))
    if '--estados' in sys.argv:
        print(reporte_estados(t))
    print(reporte_tabla(t))
    print(f"  Estados en la coleccion canonica: {len(t.estados)}")
    print(f"  Producciones: {len(g.producciones)}\n")
    sys.exit(1 if t.hay_conflictos else 0)


if __name__ == '__main__':
    _main()
