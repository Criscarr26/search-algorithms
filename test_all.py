#!/usr/bin/env python3
"""
Non-interactive test script that checks every algorithm.

Runs the five algorithms on the four test cases and checks that the
returned paths are valid. It exits with code 1 if any check fails, so it
can be used in continuous integration.

    python test_all.py            # run and check
    python test_all.py --pause    # stop between cases (demo mode)
"""

import sys

from algorithms import (
    busqueda_amplitud,
    busqueda_profundidad,
    busqueda_profundidad_limitada,
    busqueda_profundizacion_iterativa,
    busqueda_costo_uniforme
)
from problems import obtener_grafo_ciudades, obtener_mapa_costos, obtener_laberinto, obtener_grafo_simple
from visualization import ejecutar_comparacion_algoritmos, VisualizadorBusqueda

ALGORITMOS = {
    'bfs': busqueda_amplitud,
    'dfs': busqueda_profundidad,
    'dls': busqueda_profundidad_limitada,
    'ids': busqueda_profundizacion_iterativa,
    'ucs': busqueda_costo_uniforme
}


def pausar(activada: bool) -> None:
    """Waits for the user only if a pause was requested and someone is listening.

    Without the `isatty` check, running the script from another script or
    from CI aborted with EOFError, the exact opposite of what the file
    name promises.
    """
    if activada and sys.stdin is not None and sys.stdin.isatty():
        input("\nPress Enter to continue...\n")


def camino_es_valido(camino, grafo, inicio, objetivo) -> str:
    """Returns an empty string if the path is correct, or the reason it failed."""
    if camino is None:
        return "found no path"
    if not camino:
        return "returned an empty path"
    if camino[0] != inicio:
        return f"starts at {camino[0]}, not at {inicio}"
    if camino[-1] != objetivo:
        return f"ends at {camino[-1]}, not at {objetivo}"
    for origen, destino in zip(camino, camino[1:]):
        if destino not in grafo.obtener_vecinos(origen):
            return f"jumps from {origen} to {destino}, which are not neighbors"
    if len(set(camino)) != len(camino):
        return "repeats nodes: not a simple path"
    return ""


def costo_del_camino(camino, grafo) -> float:
    return sum(
        grafo.obtener_costo(origen, destino)
        for origen, destino in zip(camino, camino[1:])
    )


def probar_caso(nombre_caso, grafo, inicio, objetivo, pausa: bool) -> list:
    """Runs the case and returns the list of failures found."""
    visualizador = VisualizadorBusqueda()
    visualizador.mostrar_titulo(nombre_caso)
    print(f"Goal: {inicio} -> {objetivo}\n")

    resultados = ejecutar_comparacion_algoritmos(grafo, inicio, objetivo, ALGORITMOS)
    fallos = []

    for nombre, datos in resultados.items():
        motivo = camino_es_valido(datos['camino'], grafo, inicio, objetivo)
        if motivo:
            fallos.append(f"{nombre_caso} / {nombre}: {motivo}")

    validos = {
        nombre: datos['camino']
        for nombre, datos in resultados.items()
        if not camino_es_valido(datos['camino'], grafo, inicio, objetivo)
    }

    # BFS and IDS are optimal in number of edges: their lengths must match.
    if 'BFS' in validos and 'IDS' in validos:
        if len(validos['BFS']) != len(validos['IDS']):
            fallos.append(
                f"{nombre_caso}: BFS ({len(validos['BFS'])} nodes) and IDS "
                f"({len(validos['IDS'])} nodes) should give equally short paths"
            )

    # UCS is cost-optimal: no other path can be cheaper.
    if 'UCS' in validos:
        costo_ucs = costo_del_camino(validos['UCS'], grafo)
        for nombre, camino in validos.items():
            if nombre != 'UCS' and costo_del_camino(camino, grafo) < costo_ucs - 1e-9:
                fallos.append(
                    f"{nombre_caso}: {nombre} found a cheaper path "
                    f"({costo_del_camino(camino, grafo)}) than UCS ({costo_ucs})"
                )

    pausar(pausa)
    return fallos


def main() -> int:
    pausa = "--pause" in sys.argv or "--pausar" in sys.argv

    print("=" * 80)
    print("FULL TEST OF THE UNINFORMED SEARCH ALGORITHMS")
    print("=" * 80)
    pausar(pausa)

    casos = [
        ("1. SIMPLE GRAPH", obtener_grafo_simple),
        ("2. CITY ROUTE", obtener_grafo_ciudades),
        ("3. COST MAP", obtener_mapa_costos),
        ("4. MAZE", obtener_laberinto),
    ]

    fallos = []
    for nombre, obtener in casos:
        grafo, inicio, objetivo = obtener()
        fallos.extend(probar_caso(nombre, grafo, inicio, objetivo, pausa))

    print("\n" + "=" * 80)
    if fallos:
        print(f"{len(fallos)} CHECKS FAILED")
        for fallo in fallos:
            print(f"  - {fallo}")
        print("=" * 80 + "\n")
        return 1

    print(f"TESTS COMPLETE: {len(casos)} cases x {len(ALGORITMOS)} algorithms, "
          "every path checked")
    print("=" * 80 + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
