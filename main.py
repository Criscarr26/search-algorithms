#!/usr/bin/env python3
"""
Main program: comparing uninformed search algorithms

This program shows the implementation and comparison of five uninformed
search algorithms on different kinds of problems.

Structure:
- Algorithms: BFS, DFS, DLS, IDS, UCS
- Problems: Cities, Cost map, Maze
"""

from algorithms import (
    busqueda_amplitud,
    busqueda_profundidad,
    busqueda_profundidad_limitada,
    busqueda_profundizacion_iterativa,
    busqueda_costo_uniforme
)
from problems import obtener_grafo_ciudades, obtener_mapa_costos, obtener_laberinto, obtener_grafo_simple
from visualization import ejecutar_comparacion_algoritmos, VisualizadorBusqueda


def main():
    """Program entry point."""
    
    visualizador = VisualizadorBusqueda()
    
    # Dictionary with every algorithm function
    algoritmos = {
        'bfs': busqueda_amplitud,
        'dfs': busqueda_profundidad,
        'dls': busqueda_profundidad_limitada,
        'ids': busqueda_profundizacion_iterativa,
        'ucs': busqueda_costo_uniforme
    }
    
    # Show the menu
    while True:
        visualizador.mostrar_titulo("UNINFORMED SEARCH ALGORITHMS")
        
        print("\nChoose a test problem:\n")
        print("1. Simple Graph (for quick tests)")
        print("2. City Route (route search with distances)")
        print("3. Cost Map (tree with varying weights)")
        print("4. Maze (grid maze)")
        print("5. Exit\n")
        
        opcion = input("Enter your choice (1-5): ").strip()
        
        if opcion == '1':
            visualizador.mostrar_titulo("SIMPLE GRAPH")
            grafo, inicio, objetivo = obtener_grafo_simple()
            print(grafo)
            print(f"📍 Searching for a route: {inicio} → {objetivo}\n")
            ejecutar_comparacion_algoritmos(grafo, inicio, objetivo, algoritmos)
            
        elif opcion == '2':
            visualizador.mostrar_titulo("CITY ROUTE")
            grafo, inicio, objetivo = obtener_grafo_ciudades()
            print(grafo)
            print(f"📍 Searching for a route: {inicio} → {objetivo}\n")
            ejecutar_comparacion_algoritmos(grafo, inicio, objetivo, algoritmos)
            
        elif opcion == '3':
            visualizador.mostrar_titulo("COST MAP")
            grafo, inicio, objetivo = obtener_mapa_costos()
            print(grafo)
            print(f"📍 Searching for a path: {inicio} → {objetivo}\n")
            ejecutar_comparacion_algoritmos(grafo, inicio, objetivo, algoritmos)
            
        elif opcion == '4':
            visualizador.mostrar_titulo("MAZE")
            grafo, inicio, objetivo = obtener_laberinto()
            print(grafo)
            print(f"📍 Searching for the exit: {inicio} → {objetivo}\n")
            ejecutar_comparacion_algoritmos(grafo, inicio, objetivo, algoritmos)
            
        elif opcion == '5':
            visualizador.mostrar_titulo("Goodbye!")
            break
        
        else:
            print("\n❌ Invalid choice. Try again.\n")
            continue
        
        # Ask whether to continue
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
