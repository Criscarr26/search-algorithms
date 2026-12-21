"""
Depth-First Search (DFS)

Explores the graph going as deep as possible before backtracking.
It uses a stack to keep track of the nodes.

Properties:
- Complete: it finds a solution if one exists (in finite graphs)
- NOT optimal: it can find non-optimal solutions
- Space complexity: O(b*d), where b is the branching factor
"""

from typing import List, Tuple, Dict, Set, Optional


def busqueda_profundidad(grafo: Dict, inicio: str, objetivo: str) -> Tuple[Optional[List[str]], Set[str], int]:
    """
    Runs Depth-First Search (DFS) iteratively with an explicit stack.
    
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
    pila = [inicio]  # Stack for LIFO order
    visitados = {inicio}
    padres = {inicio: None}
    nodos_explorados = set()
    
    while pila:
        nodo_actual = pila.pop()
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
        
        # Explore neighbors (in reverse so the order stays consistent)
        if nodo_actual in grafo:
            for vecino in reversed(grafo[nodo_actual]):
                if vecino not in visitados:
                    visitados.add(vecino)
                    padres[vecino] = nodo_actual
                    pila.append(vecino)
    
    # No path found
    return None, nodos_explorados, len(nodos_explorados)


def busqueda_profundidad_recursiva(grafo: Dict, nodo: str, objetivo: str, 
                                    visitados: Set[str], padres: Dict,
                                    nodos_explorados: Set[str]) -> bool:
    """
    Recursive version of DFS (alternative use).
    
    Args:
        grafo: Dictionary with the graph structure
        nodo: Node currently being explored
        objetivo: Goal node
        visitados: Set of nodes already visited
        padres: Dictionary to trace the path
        nodos_explorados: Set of explored nodes
    
    Returns:
        True if it found the goal, False otherwise
    """
    visitados.add(nodo)
    nodos_explorados.add(nodo)
    
    if nodo == objetivo:
        return True
    
    if nodo in grafo:
        for vecino in grafo[nodo]:
            if vecino not in visitados:
                padres[vecino] = nodo
                if busqueda_profundidad_recursiva(grafo, vecino, objetivo, 
                                                  visitados, padres, nodos_explorados):
                    return True
    
    return False
