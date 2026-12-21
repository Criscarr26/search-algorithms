"""
Breadth-First Search (BFS)

Explores the graph level by level, visiting every node at distance k
before visiting nodes at distance k+1.

Properties:
- Complete: it finds a solution if one exists
- Optimal: it finds the solution with the fewest edges (if all costs are equal)
- Space complexity: O(b^d), where b is the branching factor and d is the depth
"""

from collections import deque
from typing import List, Tuple, Dict, Set, Optional


def busqueda_amplitud(grafo: Dict, inicio: str, objetivo: str) -> Tuple[Optional[List[str]], Set[str], int]:
    """
    Runs Breadth-First Search (BFS).
    
    Args:
        grafo: Dictionary shaped {node: [neighbor_nodes]}
        inicio: Start node
        objetivo: Goal node to reach
    
    Returns:
        Tuple with:
        - List of nodes that form the path (None if there is none)
        - Set of explored nodes
        - Number of explored nodes
    """
    
    # Initialize structures
    cola = deque([inicio])  # Queue for FIFO order
    visitados = {inicio}
    padres = {inicio: None}
    nodos_explorados = set()
    
    while cola:
        nodo_actual = cola.popleft()
        nodos_explorados.add(nodo_actual)
        
        # Check whether we reached the goal
        if nodo_actual == objetivo:
            # Rebuild the path
            camino = []
            nodo = objetivo
            while nodo is not None:
                camino.append(nodo)
                nodo = padres[nodo]
            camino.reverse()
            return camino, nodos_explorados, len(nodos_explorados)
        
        # Explore neighbors
        if nodo_actual in grafo:
            for vecino in grafo[nodo_actual]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    padres[vecino] = nodo_actual
                    cola.append(vecino)
    
    # No path found
    return None, nodos_explorados, len(nodos_explorados)
