# ==========================================
# ARCHIVO: algoritmoa.py
# ==========================================
# -*- coding: utf-8 -*-
"""
algoritmoa.py
-------------
Algoritmo A* (A estrella) aplicado al laberinto.

A* combina:
    - g(n): costo real acumulado desde el inicio hasta el nodo n.
    - h(n): heurística Manhattan, estimación optimista del costo
            restante desde n hasta la meta.
    - f(n) = g(n) + h(n): valor usado para priorizar la exploración.

Al usar una heurística admisible (Manhattan, que nunca sobreestima el
costo real en una grilla con movimientos ortogonales), A* garantiza
encontrar el camino de costo mínimo, igual que UCS, pero explorando
generalmente muchos menos nodos gracias a la guía de la heurística.
"""

import heapq
import time
from typing import Dict, List, Optional
from maze import Coordenada, vecinos_validos, heuristica_manhattan, reconstruir_camino


def a_estrella(grilla: List[List[int]], inicio: Coordenada, meta: Coordenada) -> dict:
    """
    Ejecuta A* sobre la grilla desde 'inicio' hasta 'meta'.

    Retorna un diccionario con:
        algoritmo, camino, nodos_explorados, tiempo,
        costo_total, longitud_ruta
    """
    inicio_reloj = time.perf_counter()

    # 'contador' actúa como desempate estable en el heap cuando dos
    # nodos tienen el mismo valor f, evitando comparar tuplas de
    # coordenadas directamente (lo cual podría fallar o ser ambiguo).
    contador = 0
    cola_abierta = [(heuristica_manhattan(inicio, meta), contador, inicio)]
    g_costos = {inicio: 0}
    padres: Dict[Coordenada, Coordenada] = {}
    visitados = set()
    nodos_explorados = 0

    camino: Optional[List[Coordenada]] = None
    costo_final = None

    while cola_abierta:
        _, _, nodo = heapq.heappop(cola_abierta)

        if nodo in visitados:
            continue
        visitados.add(nodo)
        nodos_explorados += 1

        if nodo == meta:
            camino = reconstruir_camino(padres, inicio, nodo)
            costo_final = g_costos[nodo]
            break

        for vecino, peso in vecinos_validos(grilla, nodo):
            nuevo_g = g_costos[nodo] + peso
            if vecino not in g_costos or nuevo_g < g_costos[vecino]:
                g_costos[vecino] = nuevo_g
                padres[vecino] = nodo
                f = nuevo_g + heuristica_manhattan(vecino, meta)
                contador += 1
                heapq.heappush(cola_abierta, (f, contador, vecino))

    tiempo_total = time.perf_counter() - inicio_reloj

    return {
        "algoritmo": "A*",
        "camino": camino,
        "nodos_explorados": nodos_explorados,
        "tiempo": tiempo_total,
        "costo_total": costo_final,
        "longitud_ruta": len(camino) if camino else None,
    }


if __name__ == "__main__":
    # Ejecución independiente: corre A* sobre el laberinto de ejemplo
    # y muestra el resultado por consola + gráfico en pantalla.
    from maze import cargar_laberinto, LABERINTO_EJEMPLO, graficar_camino_individual

    grilla, inicio, meta = cargar_laberinto(LABERINTO_EJEMPLO)
    resultado = a_estrella(grilla, inicio, meta)

    print("Algoritmo A*")
    print("-" * 40)
    print(f"Camino encontrado : {resultado['camino']}")
    print(f"Nodos explorados  : {resultado['nodos_explorados']}")
    print(f"Longitud de ruta  : {resultado['longitud_ruta']}")
    print(f"Costo total       : {resultado['costo_total']}")
    print(f"Tiempo (ms)       : {resultado['tiempo']*1000:.3f}")

    # Solo VISUALIZA el gráfico (no descarga archivo).
    # Para guardar además una imagen .png, usar:
    #   graficar_camino_individual(grilla, resultado, inicio, meta,
    #                               archivo_salida="a_estrella_resultado.png",
    #                               guardar_archivo=True)
    graficar_camino_individual(grilla, resultado, inicio, meta)
