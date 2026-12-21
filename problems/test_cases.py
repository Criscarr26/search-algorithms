"""Synthetic example graphs for the search algorithms."""

from .graph import Grafo


def obtener_grafo_ciudades() -> tuple:
    """
    Builds a graph of connected cities.
    
    Structure:
        Madrid ---200--- Barcelona
          |                |
         310             180
          |                |
        Valencia ---260--- Tarragona
          |
         250
          |
        Alicante
    
    Returns:
        (Graph, start, goal)
    """
    grafo = Grafo("City Route")
    
    # Add the cities (nodes)
    ciudades = ["Madrid", "Barcelona", "Valencia", "Alicante", "Tarragona"]
    for ciudad in ciudades:
        grafo.adyacencia[ciudad] = []
    
    # Add the connections (edges) with distances
    conexiones = [
        ("Madrid", "Barcelona", 630),
        ("Madrid", "Valencia", 310),
        ("Barcelona", "Tarragona", 180),
        ("Valencia", "Tarragona", 260),
        ("Valencia", "Alicante", 250),
    ]
    
    for origen, destino, distancia in conexiones:
        grafo.agregar_arista(origen, destino, distancia, dirigido=False)
    
    return grafo, "Madrid", "Alicante"


def obtener_mapa_costos() -> tuple:
    """
    Builds a graph with nodes and varying costs.
    
    Weighted tree-like structure:
            A
           / \
          B   C
         /|   |\
        D E   F G
    
    Returns:
        (Graph, start, goal)
    """
    grafo = Grafo("Cost Map")
    
    # Define the edges with costs
    aristas = [
        ("A", "B", 2),
        ("A", "C", 3),
        ("B", "D", 4),
        ("B", "E", 1),
        ("C", "F", 2),
        ("C", "G", 5),
        ("D", "H", 1),
        ("E", "H", 2),
        ("F", "I", 3),
    ]
    
    for origen, destino, costo in aristas:
        grafo.agregar_arista(origen, destino, costo, dirigido=False)
    
    return grafo, "A", "H"


def obtener_laberinto() -> tuple:
    """
    Builds a graph that represents a maze as a 3x4 grid.
    
    Open cell (1), wall (0):
    
        1 1 0 1
        0 1 1 1
        1 1 0 1
    
    The graph connects adjacent open cells (4 directions).
    
    Returns:
        (Graph, start, goal)
    """
    grafo = Grafo("Maze 3x4")
    
    # Maze grid: 1 = path, 0 = wall
    laberinto = [
        [1, 1, 0, 1],
        [0, 1, 1, 1],
        [1, 1, 0, 1]
    ]
    
    # Create the nodes as (row, column) coordinates
    nodos_validos = []
    for i in range(len(laberinto)):
        for j in range(len(laberinto[i])):
            if laberinto[i][j] == 1:
                nodo = f"({i},{j})"
                nodos_validos.append((i, j, nodo))
                grafo.adyacencia[nodo] = []
    
    # Connect adjacent nodes
    # Directions: up, down, left, right
    direcciones = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for i, j, nodo_actual in nodos_validos:
        for di, dj in direcciones:
            ni, nj = i + di, j + dj
            
            # Check whether the neighbor cell is open
            if (0 <= ni < len(laberinto) and 
                0 <= nj < len(laberinto[0]) and 
                laberinto[ni][nj] == 1):
                
                nodo_vecino = f"({ni},{nj})"
                if nodo_vecino not in grafo.adyacencia[nodo_actual]:
                    grafo.agregar_arista(nodo_actual, nodo_vecino, costo=1, dirigido=False)
    
    return grafo, "(0,0)", "(2,3)"


def obtener_grafo_simple() -> tuple:
    """
    Builds a simple graph for quick tests.
    
    Structure:
        A --- B --- D
        |     |     |
        C --- E --- F
    
    Returns:
        (Graph, start, goal)
    """
    grafo = Grafo("Simple Graph")
    
    aristas = [
        ("A", "B", 1),
        ("A", "C", 2),
        ("B", "D", 1),
        ("B", "E", 3),
        ("C", "E", 1),
        ("D", "F", 2),
        ("E", "F", 1),
    ]
    
    for origen, destino, costo in aristas:
        grafo.agregar_arista(origen, destino, costo, dirigido=False)
    
    return grafo, "A", "F"
