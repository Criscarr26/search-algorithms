"""
Iterative Deepening Search (IDS)

Combines the strengths of BFS and DFS: it runs searches with increasing depth
limits (1, 2, 3, ...) until it finds the solution.

Properties:
- Complete: it finds a solution if one exists
- Optimal: it finds the optimal solution (in number of edges)
- Space complexity: O(b*d), better than BFS
"""

from typing import List, Tuple, Dict, Set, Optional


def busqueda_profundizacion_iterativa(grafo: Dict, inicio: str, objetivo: str, 
                                       max_profundidad: int = None) -> Tuple[Optional[List[str]], Set[str], int]:
    """
    Runs Iterative Deepening Search (IDS).
    
    Args:
        grafo: Dictionary shaped {node: [neighbor_nodes]}
        inicio: Start node
        objetivo: Goal node to reach
        max_profundidad: Maximum depth to explore (None for no limit)
    
    Returns:
        Tuple with:
        - List of nodes that form the path (None if there is none)
        - Set of explored nodes (across ALL iterations)
        - Number of explored nodes (across ALL iterations)
    """
    
    if max_profundidad is not None and (
        not isinstance(max_profundidad, int)
        or isinstance(max_profundidad, bool)
        or max_profundidad < 0
    ):
        raise ValueError("Maximum depth must be a non-negative integer or None.")

    todos_nodos_explorados = set()
    
    def dls_recursivo(nodo: str, profundidad: int, visitados: Set[str], 
                      padres: Dict) -> Optional[List[str]]:
        """
        Internal depth-limited search.
        """
        todos_nodos_explorados.add(nodo)
        visitados.add(nodo)
        
        if nodo == objetivo:
            # Rebuild the path
            camino = []
            n = objetivo
            while n is not None:
                camino.append(n)
                n = padres[n]
            camino.reverse()
            return camino
        
        if profundidad == 0:
            return None
        
        if nodo in grafo:
            for vecino in grafo[nodo]:
                if vecino not in visitados:
                    padres[vecino] = nodo
                    resultado = dls_recursivo(vecino, profundidad - 1, visitados, padres)
                    if resultado is not None:
                        return resultado
        
        return None
    
    # Work out the maximum depth
    if max_profundidad is None:
        max_profundidad = len(grafo)
    
    # Iteration: raise the depth limit step by step
    for limite_actual in range(max_profundidad + 1):
        visitados = set()
        padres = {inicio: None}
        resultado = dls_recursivo(inicio, limite_actual, visitados, padres)
        
        if resultado is not None:
            return resultado, todos_nodos_explorados, len(todos_nodos_explorados)
    
    # No path found
    return None, todos_nodos_explorados, len(todos_nodos_explorados)
