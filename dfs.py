# ==========================================
# ARCHIVO: dfs.py
# ==========================================
# -*- coding: utf-8 -*-
"""
dfs.py
------
Búsqueda en Profundidad (DFS - Depth First Search) aplicada al laberinto.

DFS explora tan profundo como sea posible por cada rama antes de
retroceder, usando una pila (LIFO). NO garantiza el camino más corto
ni el de menor costo; su ventaja es un uso de memoria potencialmente
menor en laberintos muy grandes.
"""

import time
from typing import Dict, List, Optional
from maze import Coordenada, vecinos_validos, reconstruir_camino, costo_total_camino


def dfs(grilla: List[List[int]], inicio: Coordenada, meta: Coordenada) -> dict:
    """
    Ejecuta DFS sobre la grilla desde 'inicio' hasta 'meta'.

    Retorna un diccionario con:
        algoritmo, camino, nodos_explorados, tiempo,
        costo_total, longitud_ruta
    """
    inicio_reloj = time.perf_counter()

    visitados = {inicio}
    pila = [inicio]
    padres: Dict[Coordenada, Coordenada] = {}
    nodos_explorados = 0
    camino: Optional[List[Coordenada]] = None

    while pila:
        nodo = pila.pop()
        nodos_explorados += 1

        if nodo == meta:
            camino = reconstruir_camino(padres, inicio, nodo)
            break

        for vecino, _costo in vecinos_validos(grilla, nodo):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = nodo
                pila.append(vecino)

    tiempo_total = time.perf_counter() - inicio_reloj

    return {
        "algoritmo": "DFS",
        "camino": camino,
        "nodos_explorados": nodos_explorados,
        "tiempo": tiempo_total,
        "costo_total": costo_total_camino(camino),
        "longitud_ruta": len(camino) if camino else None,
    }


if __name__ == "__main__":
    from maze import cargar_laberinto, LABERINTO_EJEMPLO, graficar_camino_individual

    grilla, inicio, meta = cargar_laberinto(LABERINTO_EJEMPLO)
    resultado = dfs(grilla, inicio, meta)

    print("Recorrido DFS")
    print("-" * 40)
    print(f"Camino encontrado : {resultado['camino']}")
    print(f"Nodos explorados  : {resultado['nodos_explorados']}")
    print(f"Longitud de ruta  : {resultado['longitud_ruta']}")
    print(f"Costo total       : {resultado['costo_total']}")
    print(f"Tiempo (ms)       : {resultado['tiempo']*1000:.3f}")

    # Solo VISUALIZA el gráfico (no descarga archivo).
    graficar_camino_individual(grilla, resultado, inicio, meta)
