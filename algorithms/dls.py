"""
Depth-Limited Search (DLS)

A DFS variant that caps the maximum search depth.
Useful when an upper bound on the solution depth is known.

Properties:
- Complete: ONLY if the solution lies within the depth limit
- NOT optimal: it can find non-optimal solutions
- Space complexity: O(b*l), where l is the depth limit
"""

from typing import List, Tuple, Dict, Set, Optional


def busqueda_profundidad_limitada(grafo: Dict, inicio: str, objetivo: str, 
                                   limite: int) -> Tuple[Optional[List[str]], Set[str], int]:
    """
    Runs Depth-Limited Search (DLS).
    
    Args:
        grafo: Dictionary shaped {node: [neighbor_nodes]}
        inicio: Start node
        objetivo: Goal node to reach
        limite: Maximum depth allowed
    
    Returns:
        Tuple with:
        - List of nodes that form the path (None if there is none)
        - Set of explored nodes
        - Number of explored nodes
    """
    
    if not isinstance(limite, int) or isinstance(limite, bool) or limite < 0:
        raise ValueError("Depth limit must be a non-negative integer.")

    nodos_explorados = set()
    
    def dls_recursivo(nodo: str, profundidad: int, padres: Dict) -> Optional[List[str]]:
        """
        Recursive helper for DLS.
        
        Args:
            nodo: Current node
            profundidad: Current depth
            padres: Dictionary to trace parents
        
        Returns:
            The path if the goal is found, None otherwise
        """
        nodos_explorados.add(nodo)
        
        if nodo == objetivo:
            # Rebuild the path
            camino = []
            n = objetivo
            while n is not None:
                camino.append(n)
                n = padres[n]
            camino.reverse()
            return camino
        
        # If we reached the depth limit, return
        if profundidad == 0:
            return None
        
        # Explore neighbors
        if nodo in grafo:
            for vecino in grafo[nodo]:
                if vecino not in padres:  # Para evitar ciclos
                    padres[vecino] = nodo
                    resultado = dls_recursivo(vecino, profundidad - 1, padres)
                    if resultado is not None:
                        return resultado
                    # Clean up so other paths can explore it
                    del padres[vecino]
        
        return None
    
    # Start the search
    padres = {inicio: None}
    camino = dls_recursivo(inicio, limite, padres)
    
    return camino, nodos_explorados, len(nodos_explorados)
