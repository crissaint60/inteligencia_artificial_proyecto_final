# ==========================================
# ARCHIVO: bfs.py
# ==========================================
# -*- coding: utf-8 -*-
"""
bfs.py
------
Búsqueda en Anchura (BFS - Breadth First Search) aplicada al laberinto.

BFS explora nivel por nivel usando una cola FIFO. Garantiza encontrar
el camino con MENOR NÚMERO DE PASOS (menor cantidad de celdas), pero
NO garantiza el menor costo real, ya que en este laberinto los
movimientos verticales cuestan más que los horizontales.
"""

from collections import deque
import time
from typing import Dict, List, Optional
from maze import Coordenada, vecinos_validos, reconstruir_camino, costo_total_camino


def bfs(grilla: List[List[int]], inicio: Coordenada, meta: Coordenada) -> dict:
    """
    Ejecuta BFS sobre la grilla desde 'inicio' hasta 'meta'.

    Retorna un diccionario con:
        algoritmo, camino, nodos_explorados, tiempo,
        costo_total, longitud_ruta
    """
    inicio_reloj = time.perf_counter()

    visitados = {inicio}
    cola = deque([inicio])
    padres: Dict[Coordenada, Coordenada] = {}
    nodos_explorados = 0
    camino: Optional[List[Coordenada]] = None

    while cola:
        nodo = cola.popleft()
        nodos_explorados += 1

        if nodo == meta:
            camino = reconstruir_camino(padres, inicio, nodo)
            break

        for vecino, _costo in vecinos_validos(grilla, nodo):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = nodo
                cola.append(vecino)

    tiempo_total = time.perf_counter() - inicio_reloj

    return {
        "algoritmo": "BFS",
        "camino": camino,
        "nodos_explorados": nodos_explorados,
        "tiempo": tiempo_total,
        "costo_total": costo_total_camino(camino),
        "longitud_ruta": len(camino) if camino else None,
    }


if __name__ == "__main__":
    from maze import cargar_laberinto, LABERINTO_EJEMPLO, graficar_camino_individual

    grilla, inicio, meta = cargar_laberinto(LABERINTO_EJEMPLO)
    resultado = bfs(grilla, inicio, meta)

    print("Recorrido BFS")
    print("-" * 40)
    print(f"Camino encontrado : {resultado['camino']}")
    print(f"Nodos explorados  : {resultado['nodos_explorados']}")
    print(f"Longitud de ruta  : {resultado['longitud_ruta']}")
    print(f"Costo total       : {resultado['costo_total']}")
    print(f"Tiempo (ms)       : {resultado['tiempo']*1000:.3f}")

    # Solo VISUALIZA el gráfico (no descarga archivo).
    graficar_camino_individual(grilla, resultado, inicio, meta)
