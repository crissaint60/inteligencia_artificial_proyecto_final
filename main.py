# ==========================================
# ARCHIVO: main.py
# ==========================================
# -*- coding: utf-8 -*-
"""
main.py
-------
Punto de entrada del Sistema Inteligente de Búsqueda y Navegación en
Laberintos. Ejecuta y compara los 5 algoritmos de búsqueda:

    BFS, DFS, UCS (BCU), Greedy Best-First Search y A*

CÓMO EJECUTAR EN VS CODE
-------------------------
1. Colocar todos los archivos (.py) del proyecto en la misma carpeta.
2. Instalar las dependencias una sola vez:
       pip install matplotlib numpy
3. Ejecutar este archivo (botón "Run" o F5, o desde la terminal):
       python main.py
   El gráfico comparativo se abrirá en una ventana interactiva; no se
   genera ningún archivo de imagen en disco (a menos que se active
   guardar_archivo=True más abajo).

CÓMO EJECUTAR EN GOOGLE COLAB
-------------------------------
1. Subir todos los archivos .py del proyecto al entorno de Colab
   (panel izquierdo -> carpeta -> ícono de subir archivo), o clonarlos
   desde un repositorio con !git clone ...
2. En la primera celda, asegurarse de tener las dependencias:
       !pip install matplotlib numpy
3. Ejecutar en una celda:
       %run main.py
   o simplemente:
       !python main.py
   El gráfico comparativo se mostrará automáticamente debajo de la
   celda (Colab usa un backend de matplotlib "inline" por defecto).
"""

from maze import cargar_laberinto, LABERINTO_EJEMPLO, graficar_comparacion
from bfs import bfs
from dfs import dfs
from BCU import ucs
from greedy import greedy
from algoritmoa import a_estrella


def ejecutar_todos(grilla, inicio, meta):
    """
    Ejecuta los 5 algoritmos de búsqueda sobre el mismo laberinto y
    devuelve la lista de resultados (uno por algoritmo), en el orden:
    BFS, DFS, UCS, Greedy, A*.
    """
    algoritmos = [bfs, dfs, ucs, greedy, a_estrella]
    return [algoritmo(grilla, inicio, meta) for algoritmo in algoritmos]


def imprimir_tabla_comparativa(resultados):
    """
    Imprime por consola una tabla comparativa con las métricas de
    cada algoritmo: nodos explorados, tiempo de ejecución (ms),
    costo total del camino y longitud de la ruta.
    """
    encabezado = f"{'Métrica':<18}" + "".join(f"{r['algoritmo']:>10}" for r in resultados)
    print(encabezado)
    print("-" * len(encabezado))

    filas = [
        ("Nodos explorados", "nodos_explorados", "{}"),
        ("Tiempo ejec. (ms)", "tiempo_ms", "{:.3f}"),
        ("Costo total", "costo_total", "{}"),
        ("Longitud ruta", "longitud_ruta", "{}"),
    ]
    for nombre, clave, formato in filas:
        fila = f"{nombre:<18}"
        for r in resultados:
            valor = r["tiempo"] * 1000 if clave == "tiempo_ms" else r[clave]
            fila += f"{formato.format(valor) if valor is not None else '-':>10}"
        print(fila)


if __name__ == "__main__":
    grilla, inicio, meta = cargar_laberinto(LABERINTO_EJEMPLO)

    resultados = ejecutar_todos(grilla, inicio, meta)

    print("\n=== COMPARACIÓN DE ALGORITMOS DE BÚSQUEDA ===\n")
    imprimir_tabla_comparativa(resultados)

    # Solo VISUALIZA el gráfico comparativo (no descarga archivo).
    # Para guardar además una imagen .png, usar:
    #   graficar_comparacion(grilla, resultados, inicio, meta,
    #                         archivo_salida="comparacion_algoritmos.png",
    #                         guardar_archivo=True)
    graficar_comparacion(grilla, resultados, inicio, meta)
