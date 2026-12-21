"""Graph class to represent graphs in a structured way."""

from typing import Dict, List, Tuple, Optional


class Grafo:
    """
    Represents an undirected graph with optional costs.
    """
    
    def __init__(self, nombre: str = "Graph"):
        """
        Initialize the graph.
        
        Args:
            nombre: Descriptive name of the graph
        """
        self.nombre = nombre
        self.adyacencia: Dict[str, List[str]] = {}
        self.costos: Dict[Tuple[str, str], float] = {}
    
    def agregar_arista(self, origen: str, destino: str, costo: float = 1, 
                       dirigido: bool = False):
        """
        Add an edge between two nodes.
        
        Args:
            origen: Source node
            destino: Target node
            costo: Weight/cost of the edge
            dirigido: If False, adds a two-way edge
        """
        # Add the nodes if they do not exist
        if origen not in self.adyacencia:
            self.adyacencia[origen] = []
        if destino not in self.adyacencia:
            self.adyacencia[destino] = []
        
        # Add the edge
        if destino not in self.adyacencia[origen]:
            self.adyacencia[origen].append(destino)
        self.costos[(origen, destino)] = costo
        
        # Add the reverse edge if it is undirected
        if not dirigido:
            if origen not in self.adyacencia[destino]:
                self.adyacencia[destino].append(origen)
            self.costos[(destino, origen)] = costo
    
    def obtener_vecinos(self, nodo: str) -> List[str]:
        """Get the list of neighbors of a node."""
        return self.adyacencia.get(nodo, [])
    
    def obtener_costo(self, origen: str, destino: str) -> float:
        """Get the cost of an edge."""
        return self.costos.get((origen, destino), 1)
    
    def contiene_nodo(self, nodo: str) -> bool:
        """Check whether a node exists in the graph."""
        return nodo in self.adyacencia
    
    def obtener_nodos(self) -> List[str]:
        """Get the list of all nodes."""
        return list(self.adyacencia.keys())
    
    def __str__(self) -> str:
        """String representation of the graph."""
        lineas = [f"\n{'='*50}"]
        lineas.append(f"Graph: {self.nombre}")
        lineas.append(f"Nodes: {', '.join(self.obtener_nodos())}")
        lineas.append(f"Number of nodes: {len(self.adyacencia)}")
        lineas.append(f"{'='*50}\n")
        
        for nodo in sorted(self.adyacencia.keys()):
            vecinos = []
            for vecino in self.adyacencia[nodo]:
                costo = self.obtener_costo(nodo, vecino)
                vecinos.append(f"{vecino}({costo})")
            lineas.append(f"{nodo:15} -> {', '.join(vecinos)}")
        
        return '\n'.join(lineas)
