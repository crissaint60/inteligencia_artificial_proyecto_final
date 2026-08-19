# ==========================================
# ARCHIVO: greedy.py
# ==========================================
# -*- coding: utf-8 -*-
"""
greedy.py
---------
Búsqueda Greedy Best-First Search aplicada al laberinto.

Greedy expande siempre el nodo que parece más cercano a la meta según
la heurística Manhattan h(n), SIN considerar el costo real recorrido
g(n). Suele ser rápida y explorar pocos nodos, pero NO garantiza el
camino de menor costo (puede "engañarse" por la heurística).
"""

import heapq
import time
from typing import Dict, List, Optional
from maze import Coordenada, vecinos_validos, heuristica_manhattan, reconstruir_camino, costo_total_camino


def greedy(grilla: List[List[int]], inicio: Coordenada, meta: Coordenada) -> dict:
    """
    Ejecuta Greedy Best-First Search sobre la grilla desde 'inicio'
    hasta 'meta'.

    Retorna un diccionario con:
        algoritmo, camino, nodos_explorados, tiempo,
        costo_total, longitud_ruta
    """
    inicio_reloj = time.perf_counter()

    contador = 0  # Desempate estable en el heap
    cola_prioridad = [(heuristica_manhattan(inicio, meta), contador, inicio)]
    visitados = {inicio}
    padres: Dict[Coordenada, Coordenada] = {}
    nodos_explorados = 0
    camino: Optional[List[Coordenada]] = None

    while cola_prioridad:
        _, _, nodo = heapq.heappop(cola_prioridad)
        nodos_explorados += 1

        if nodo == meta:
            camino = reconstruir_camino(padres, inicio, nodo)
            break

        for vecino, _costo in vecinos_validos(grilla, nodo):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = nodo
                contador += 1
                heapq.heappush(cola_prioridad, (heuristica_manhattan(vecino, meta), contador, vecino))

    tiempo_total = time.perf_counter() - inicio_reloj

    return {
        "algoritmo": "Greedy",
        "camino": camino,
        "nodos_explorados": nodos_explorados,
        "tiempo": tiempo_total,
        "costo_total": costo_total_camino(camino),
        "longitud_ruta": len(camino) if camino else None,
    }


if __name__ == "__main__":
    from maze import cargar_laberinto, LABERINTO_EJEMPLO, graficar_camino_individual

    grilla, inicio, meta = cargar_laberinto(LABERINTO_EJEMPLO)
    resultado = greedy(grilla, inicio, meta)

    print("Búsqueda Greedy (heurística Manhattan)")
    print("-" * 40)
    print(f"Camino encontrado : {resultado['camino']}")
    print(f"Nodos explorados  : {resultado['nodos_explorados']}")
    print(f"Longitud de ruta  : {resultado['longitud_ruta']}")
    print(f"Costo total       : {resultado['costo_total']}")
    print(f"Tiempo (ms)       : {resultado['tiempo']*1000:.3f}")

    # Solo VISUALIZA el gráfico (no descarga archivo).
    graficar_camino_individual(grilla, resultado, inicio, meta)
