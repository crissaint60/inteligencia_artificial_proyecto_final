# ==========================================
# ARCHIVO: BCU.py
# ==========================================
# -*- coding: utf-8 -*-
"""
BCU.py
------
Búsqueda de Costo Uniforme (UCS - Uniform Cost Search) aplicada al laberinto.

UCS expande siempre el nodo con menor costo acumulado g(n) desde el
inicio (sin usar ninguna heurística). Es una búsqueda "no informada"
que garantiza encontrar el camino de costo mínimo, equivalente al
algoritmo de Dijkstra sobre un grafo con pesos no negativos.
"""

import heapq
import time
from typing import Dict, List, Optional
from maze import Coordenada, vecinos_validos, reconstruir_camino


def ucs(grilla: List[List[int]], inicio: Coordenada, meta: Coordenada) -> dict:
    """
    Ejecuta UCS sobre la grilla desde 'inicio' hasta 'meta'.

    Retorna un diccionario con:
        algoritmo, camino, nodos_explorados, tiempo,
        costo_total, longitud_ruta
    """
    inicio_reloj = time.perf_counter()

    contador = 0  # Desempate estable en el heap
    cola_prioridad = [(0, contador, inicio)]
    costo_acumulado = {inicio: 0}
    padres: Dict[Coordenada, Coordenada] = {}
    visitados = set()
    nodos_explorados = 0

    camino: Optional[List[Coordenada]] = None
    costo_final = None

    while cola_prioridad:
        costo, _, nodo = heapq.heappop(cola_prioridad)

        if nodo in visitados:
            continue
        visitados.add(nodo)
        nodos_explorados += 1

        if nodo == meta:
            camino = reconstruir_camino(padres, inicio, nodo)
            costo_final = costo
            break

        for vecino, peso in vecinos_validos(grilla, nodo):
            nuevo_costo = costo + peso
            if vecino not in costo_acumulado or nuevo_costo < costo_acumulado[vecino]:
                costo_acumulado[vecino] = nuevo_costo
                padres[vecino] = nodo
                contador += 1
                heapq.heappush(cola_prioridad, (nuevo_costo, contador, vecino))

    tiempo_total = time.perf_counter() - inicio_reloj

    return {
        "algoritmo": "UCS",
        "camino": camino,
        "nodos_explorados": nodos_explorados,
        "tiempo": tiempo_total,
        "costo_total": costo_final,
        "longitud_ruta": len(camino) if camino else None,
    }


if __name__ == "__main__":
    from maze import cargar_laberinto, LABERINTO_EJEMPLO, graficar_camino_individual

    grilla, inicio, meta = cargar_laberinto(LABERINTO_EJEMPLO)
    resultado = ucs(grilla, inicio, meta)

    print("Búsqueda de Costo Uniforme (UCS)")
    print("-" * 40)
    print(f"Camino encontrado : {resultado['camino']}")
    print(f"Nodos explorados  : {resultado['nodos_explorados']}")
    print(f"Longitud de ruta  : {resultado['longitud_ruta']}")
    print(f"Costo total       : {resultado['costo_total']}")
    print(f"Tiempo (ms)       : {resultado['tiempo']*1000:.3f}")

    # Solo VISUALIZA el gráfico (no descarga archivo).
    graficar_camino_individual(grilla, resultado, inicio, meta)
