#!/usr/bin/env python3
"""Simple script that checks every module imports correctly."""

try:
    from algorithms import (
        busqueda_amplitud,
        busqueda_profundidad,
        busqueda_profundidad_limitada,
        busqueda_profundizacion_iterativa,
        busqueda_costo_uniforme
    )
    print("✓ Algorithms imported")
    
    from problems import obtener_grafo_ciudades, obtener_mapa_costos, obtener_laberinto, obtener_grafo_simple
    print("✓ Test cases imported")
    
    from visualization import VisualizadorBusqueda
    print("✓ Visualizer imported")
    
    # Quick test of one algorithm
    grafo, inicio, objetivo = obtener_grafo_simple()
    camino, explorados, num_explorados = busqueda_amplitud(grafo.adyacencia, inicio, objetivo)
    
    print("\n" + "="*50)
    print("QUICK TEST: BFS on the Simple Graph")
    print("="*50)
    print(f"Start: {inicio}")
    print(f"Goal: {objetivo}")
    print(f"Path found: {camino}")
    print(f"Explored nodes: {sorted(list(explorados))}")
    print(f"Total explored nodes: {num_explorados}")
    print("\n✓ Everything works!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
