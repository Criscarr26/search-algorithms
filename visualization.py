"""Module that displays search results."""

from typing import List, Dict, Tuple, Optional, Set
from datetime import datetime


class VisualizadorBusqueda:
    """Displays search results in a structured way."""
    
    def __init__(self):
        """Initialize the visualizer."""
        self.colores = {
            'rojo': '\033[91m',
            'verde': '\033[92m',
            'amarillo': '\033[93m',
            'azul': '\033[94m',
            'magenta': '\033[95m',
            'cian': '\033[96m',
            'blanco': '\033[97m',
            'reset': '\033[0m',
            'negrita': '\033[1m',
        }
    
    def _colorear(self, texto: str, color: str = 'blanco', negrita: bool = False) -> str:
        """Apply a color to text."""
        color_code = self.colores.get(color, '')
        negrita_code = self.colores['negrita'] if negrita else ''
        reset_code = self.colores['reset']
        return f"{negrita_code}{color_code}{texto}{reset_code}"
    
    def mostrar_titulo(self, titulo: str):
        """Show a highlighted title."""
        barra = "=" * (len(titulo) + 4)
        print(f"\n{self._colorear(barra, 'azul', negrita=True)}")
        print(self._colorear(f"  {titulo}  ", 'azul', negrita=True))
        print(f"{self._colorear(barra, 'azul', negrita=True)}\n")
    
    def mostrar_resultado_busqueda(self, nombre_algoritmo: str, camino: Optional[List[str]], 
                                   nodos_explorados: Set[str], num_explorados: int, 
                                   costo: Optional[float] = None, tiempo: Optional[float] = None):
        """
        Show the result of one search.
        
        Args:
            nombre_algoritmo: Name of the algorithm used
            camino: List of nodes in the path found
            nodos_explorados: Set of explored nodes
            num_explorados: Number of explored nodes
            costo: Total cost (if it applies)
            tiempo: Run time in seconds
        """
        print(self._colorear(f"\n▶ {nombre_algoritmo}:", 'magenta', negrita=True))
        
        if camino:
            print(self._colorear("✓ Path found:", 'verde'))
            camino_str = " → ".join(camino)
            print(f"  {self._colorear(camino_str, 'verde')}")
            print(f"  Path length: {self._colorear(str(len(camino)), 'verde')}")
            
            if costo is not None:
                print(f"  Total cost: {self._colorear(f'{costo:.2f}', 'verde')}")
        else:
            print(self._colorear("✗ No path found", 'rojo'))
        
        print(f"  Explored nodes: {self._colorear(str(num_explorados), 'amarillo')}")
        
        if tiempo is not None:
            print(f"  Run time: {self._colorear(f'{tiempo*1000:.4f}ms', 'cian')}")
        
        # Show the list of explored nodes
        nodos_lista = sorted(list(nodos_explorados))
        print(f"  Explored nodes: {', '.join(nodos_lista)}")
    
    def mostrar_comparativa(self, resultados: Dict[str, Dict]):
        """
        Show a comparison of every algorithm.
        
        Args:
            resultados: Dictionary with each algorithm's results
        """
        print(self._colorear("\n" + "="*80, 'amarillo', negrita=True))
        print(self._colorear("ALGORITHM COMPARISON", 'amarillo', negrita=True))
        print(self._colorear("="*80 + "\n", 'amarillo', negrita=True))
        
        # Headers
        ancho_algoritmo = 25
        ancho_camino = 12
        ancho_explorados = 12
        ancho_costo = 12
        ancho_tiempo = 12
        
        encabezado = (
            f"{'Algorithm':<{ancho_algoritmo}} | "
            f"{'Path found':<{ancho_camino}} | "
            f"{'Explored nodes':<{ancho_explorados}} | "
            f"{'Cost':<{ancho_costo}} | "
            f"{'Time (ms)':<{ancho_tiempo}}"
        )
        
        print(self._colorear(encabezado, 'azul', negrita=True))
        print(self._colorear("-" * len(encabezado), 'azul'))
        
        # Rows
        for algoritmo, datos in resultados.items():
            camino_encontrado = "Yes" if datos['camino'] else "No"
            nodos = datos['nodos_explorados']
            costo_str = f"{datos['costo']:.2f}" if datos['costo'] is not None else "N/A"
            tiempo_str = f"{datos['tiempo']*1000:.4f}" if datos['tiempo'] is not None else "N/A"
            
            # Color by result
            color_resultado = 'verde' if datos['camino'] else 'rojo'
            
            linea = (
                f"{algoritmo:<{ancho_algoritmo}} | "
                f"{self._colorear(camino_encontrado, color_resultado):<{ancho_camino}} | "
                f"{str(nodos):<{ancho_explorados}} | "
                f"{costo_str:<{ancho_costo}} | "
                f"{tiempo_str:<{ancho_tiempo}}"
            )
            print(linea)
        
        print()
    
    def mostrar_grafo_info(self, nombre: str, nodos: List[str], cantidad_aristas: int):
        """Show information about the graph."""
        print(self._colorear(f"\n📊 Graph information: {nombre}", 'cian', negrita=True))
        print(f"   Nodes: {', '.join(nodos)}")
        print(f"   Total nodes: {len(nodos)}")
        print(f"   Total edges: {cantidad_aristas}\n")


def ejecutar_comparacion_algoritmos(grafo, inicio: str, objetivo: str, 
                                    algoritmos_importados: Dict):
    """
    Run every algorithm and show the comparison.
    
    Args:
        grafo: Grafo object
        inicio: Start node
        objetivo: Goal node
        algoritmos_importados: Dictionary with the algorithm functions
    
    Returns:
        Dictionary with the results
    """
    import time
    
    visualizador = VisualizadorBusqueda()
    resultados = {}
    
    # Graph information
    nodos = grafo.obtener_nodos()
    aristas = len(grafo.costos) // 2  # Undirected edges count twice
    visualizador.mostrar_grafo_info(grafo.nombre, nodos, aristas)
    
    # BFS
    inicio_tiempo = time.time()
    camino_bfs, explorados_bfs, num_exp_bfs = algoritmos_importados['bfs'](
        grafo.adyacencia, inicio, objetivo
    )
    tiempo_bfs = time.time() - inicio_tiempo
    
    visualizador.mostrar_resultado_busqueda(
        "BFS (Breadth-First Search)", camino_bfs, explorados_bfs, num_exp_bfs,
        tiempo=tiempo_bfs
    )
    resultados['BFS'] = {
        'camino': camino_bfs,
        'nodos_explorados': num_exp_bfs,
        'costo': None,
        'tiempo': tiempo_bfs
    }
    
    # DFS
    inicio_tiempo = time.time()
    camino_dfs, explorados_dfs, num_exp_dfs = algoritmos_importados['dfs'](
        grafo.adyacencia, inicio, objetivo
    )
    tiempo_dfs = time.time() - inicio_tiempo
    
    visualizador.mostrar_resultado_busqueda(
        "DFS (Depth-First Search)", camino_dfs, explorados_dfs, num_exp_dfs,
        tiempo=tiempo_dfs
    )
    resultados['DFS'] = {
        'camino': camino_dfs,
        'nodos_explorados': num_exp_dfs,
        'costo': None,
        'tiempo': tiempo_dfs
    }
    
    # DLS
    limite = len(nodos) - 1
    inicio_tiempo = time.time()
    camino_dls, explorados_dls, num_exp_dls = algoritmos_importados['dls'](
        grafo.adyacencia, inicio, objetivo, limite
    )
    tiempo_dls = time.time() - inicio_tiempo
    
    visualizador.mostrar_resultado_busqueda(
        f"DLS (Depth-Limited Search, limit={limite})",
        camino_dls, explorados_dls, num_exp_dls,
        tiempo=tiempo_dls
    )
    resultados['DLS'] = {
        'camino': camino_dls,
        'nodos_explorados': num_exp_dls,
        'costo': None,
        'tiempo': tiempo_dls
    }
    
    # IDS
    inicio_tiempo = time.time()
    camino_ids, explorados_ids, num_exp_ids = algoritmos_importados['ids'](
        grafo.adyacencia, inicio, objetivo
    )
    tiempo_ids = time.time() - inicio_tiempo
    
    visualizador.mostrar_resultado_busqueda(
        "IDS (Iterative Deepening)", camino_ids, explorados_ids, num_exp_ids,
        tiempo=tiempo_ids
    )
    resultados['IDS'] = {
        'camino': camino_ids,
        'nodos_explorados': num_exp_ids,
        'costo': None,
        'tiempo': tiempo_ids
    }
    
    # UCS
    inicio_tiempo = time.time()
    camino_ucs, explorados_ucs, num_exp_ucs, costo_ucs = algoritmos_importados['ucs'](
        grafo.adyacencia, grafo.costos, inicio, objetivo
    )
    tiempo_ucs = time.time() - inicio_tiempo
    
    visualizador.mostrar_resultado_busqueda(
        "UCS (Uniform Cost)", camino_ucs, explorados_ucs, num_exp_ucs,
        costo=costo_ucs, tiempo=tiempo_ucs
    )
    resultados['UCS'] = {
        'camino': camino_ucs,
        'nodos_explorados': num_exp_ucs,
        'costo': costo_ucs,
        'tiempo': tiempo_ucs
    }
    
    # Show the comparison
    visualizador.mostrar_comparativa(resultados)
    
    return resultados
