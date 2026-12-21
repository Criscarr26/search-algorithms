"""
Uniform Cost Search (UCS)

A generalization of BFS that explores nodes in order of their accumulated cost.
It uses a priority queue to always expand the cheapest node.

Properties:
- Complete: it finds a solution if one exists
- Optimal: it finds the lowest-cost solution
- Space and time complexity: depend on the cost function
"""

import heapq
import math
from numbers import Real
from typing import List, Tuple, Dict, Set, Optional


def busqueda_costo_uniforme(grafo: Dict, costos: Dict, inicio: str, 
                             objetivo: str) -> Tuple[Optional[List[str]], Set[str], int, Optional[float]]:
    """
    Runs Uniform Cost Search (UCS).
    
    Args:
        grafo: Dictionary shaped {node: [neighbor_nodes]}
        costos: Dictionary shaped {(node_a, node_b): cost}
        inicio: Start node
        objetivo: Goal node to reach
    
    Returns:
        Tuple with:
        - List of nodes that form the path (None if there is none)
        - Set of explored nodes
        - Number of explored nodes
        - Total path cost (None if there is none)
    """
    
    # UCS relies on non-negative finite edge costs (Dijkstra's invariant).
    for origen, vecinos in grafo.items():
        for destino in vecinos:
            costo_arista = costos.get((origen, destino), 1)
            if (
                isinstance(costo_arista, bool)
                or not isinstance(costo_arista, Real)
                or not math.isfinite(costo_arista)
                or costo_arista < 0
            ):
                raise ValueError(
                    f"Edge cost for {origen!r} -> {destino!r} must be a finite, non-negative number."
                )

    # Initialize structures
    # Heap: (accumulated_cost, node)
    heap = [(0, inicio)]
    costo_g = {inicio: 0}  # Cost from the start
    padres = {inicio: None}
    nodos_explorados = set()
    visitados = set()
    
    while heap:
        costo_actual, nodo_actual = heapq.heappop(heap)
        
        # Skip it if it was already visited
        if nodo_actual in visitados:
            continue
        
        visitados.add(nodo_actual)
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
            
            costo_final = costo_g[objetivo]
            return camino, nodos_explorados, len(nodos_explorados), costo_final
        
        # Explore neighbors
        if nodo_actual in grafo:
            for vecino in grafo[nodo_actual]:
                if vecino not in visitados:
                    # Compute the edge cost
                    arista = (nodo_actual, vecino)
                    costo_arista = costos.get(arista, 1)  # Por defecto costo 1
                    
                    nuevo_costo = costo_actual + costo_arista
                    
                    # If we found a better path to the neighbor
                    if vecino not in costo_g or nuevo_costo < costo_g[vecino]:
                        costo_g[vecino] = nuevo_costo
                        padres[vecino] = nodo_actual
                        heapq.heappush(heap, (nuevo_costo, vecino))
    
    # No path found
    return None, nodos_explorados, len(nodos_explorados), None
