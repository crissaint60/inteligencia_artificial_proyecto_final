# ==========================================
# ARCHIVO: maze.py
# ==========================================
# -*- coding: utf-8 -*-
"""
maze.py
--------
Módulo compartido para el proyecto "Sistema Inteligente de Búsqueda y
Navegación en Laberintos".

Centraliza:
    - La carga del laberinto (matriz 'S'/'G'/0/1 -> grilla numérica).
    - El cálculo de vecinos válidos y sus costos de movimiento.
    - La heurística Manhattan (usada por A* y Greedy).
    - La reconstrucción del camino final a partir de los padres.
    - El cálculo del costo real de un camino.
    - La VISUALIZACIÓN GRÁFICA de resultados (individual y comparativa).

COMPATIBILIDAD VS CODE / GOOGLE COLAB
--------------------------------------
Las funciones de graficado usan matplotlib.pyplot.show(), que:
    * En VS Code: abre una ventana interactiva (o se muestra dentro del
      panel "Interactive Window" si se ejecuta como celda de Jupyter),
      sin generar ningún archivo en disco.
    * En Google Colab: renderiza la figura directamente debajo de la
      celda que la generó (comportamiento "inline" nativo de Colab).

Por defecto, las funciones de graficado NO GUARDAN NINGÚN ARCHIVO en
disco: solo VISUALIZAN el resultado. Si en algún momento se desea
conservar la imagen como archivo .png, se puede activar explícitamente
pasando guardar_archivo=True (o indicando una ruta en archivo_salida).
"""

from typing import List, Tuple, Dict, Optional, Union
import sys

Coordenada = Tuple[int, int]

# Costos de movimiento definidos por la consigna:
# Horizontal = 1, Vertical = 2
COSTO_HORIZONTAL = 1
COSTO_VERTICAL = 2


# ------------------------------------------------------------------
# Utilidades de entorno
# ------------------------------------------------------------------
def entorno_es_colab() -> bool:
    """
    Detecta si el script se está ejecutando dentro de Google Colab.

    Retorna:
        True  -> si el módulo 'google.colab' está disponible (Colab).
        False -> en cualquier otro entorno (VS Code, terminal, Jupyter local, etc.).

    Esto permite adaptar automáticamente el comportamiento del backend
    de matplotlib sin que el usuario tenga que modificar nada a mano.
    """
    return "google.colab" in sys.modules


def _preparar_matplotlib():
    """
    Configura matplotlib según el entorno de ejecución para asegurar
    que las figuras se VISUALICEN correctamente:

        - Google Colab: matplotlib ya usa un backend inline por defecto,
          no requiere configuración adicional.
        - VS Code (ejecutando el .py como script normal): se intenta
          usar un backend interactivo (TkAgg) para que se abra una
          ventana con el gráfico. Si no está disponible, se deja el
          backend por defecto (por ejemplo, al correr dentro de la
          "Interactive Window"/Jupyter de VS Code, donde ya funciona
          el modo inline automáticamente).
    """
    import matplotlib

    if entorno_es_colab():
        # Colab gestiona su propio backend inline; no tocar nada.
        return

    backend_actual = matplotlib.get_backend().lower()
    # Si ya hay un backend interactivo o "inline" (VS Code Jupyter),
    # no lo sobreescribimos.
    if "inline" in backend_actual or "module://" in backend_actual:
        return

    try:
        matplotlib.use("TkAgg")
    except Exception:
        # Si TkAgg no está disponible (por ejemplo, en un servidor sin
        # entorno gráfico), matplotlib mantiene su backend por defecto.
        pass


def cargar_laberinto(
    matriz: List[List[Union[str, int]]]
) -> Tuple[List[List[int]], Coordenada, Coordenada]:
    """
    Convierte la matriz de entrada (con 'S' de inicio, 'G' de meta,
    0 = celda libre y 1 = obstáculo) a una grilla puramente numérica,
    junto con las coordenadas de inicio y meta.

    Parámetros:
        matriz: lista de listas con los símbolos 'S', 'G', 0 y 1.

    Retorna:
        (grilla, inicio, meta)
            grilla: List[List[int]] solo con 0 (libre) y 1 (obstáculo).
            inicio: coordenada (fila, columna) de 'S'.
            meta:   coordenada (fila, columna) de 'G'.

    Lanza:
        ValueError si no se encuentra exactamente un 'S' y un 'G'.
    """
    inicio = None
    meta = None
    grilla: List[List[int]] = []

    for f, fila in enumerate(matriz):
        fila_numerica = []
        for c, valor in enumerate(fila):
            if valor == 'S':
                inicio = (f, c)
                fila_numerica.append(0)
            elif valor == 'G':
                meta = (f, c)
                fila_numerica.append(0)
            else:
                fila_numerica.append(int(valor))
        grilla.append(fila_numerica)

    if inicio is None or meta is None:
        raise ValueError("El laberinto debe tener exactamente un inicio 'S' y una meta 'G'.")

    return grilla, inicio, meta


def vecinos_validos(grilla: List[List[int]], nodo: Coordenada) -> List[Tuple[Coordenada, int]]:
    """
    Calcula los vecinos alcanzables (arriba, abajo, izquierda, derecha)
    desde 'nodo', respetando los límites de la grilla y evitando
    obstáculos (celdas con valor distinto de 0).

    Costo de movimiento:
        - Vertical (arriba/abajo)   -> COSTO_VERTICAL   (2)
        - Horizontal (izq./derecha) -> COSTO_HORIZONTAL (1)

    Retorna:
        Lista de tuplas (vecino, costo) para cada movimiento válido.
    """
    filas, columnas = len(grilla), len(grilla[0])
    f, c = nodo

    movimientos = [
        ((-1, 0), COSTO_VERTICAL),    # Arriba
        ((1, 0), COSTO_VERTICAL),     # Abajo
        ((0, -1), COSTO_HORIZONTAL),  # Izquierda
        ((0, 1), COSTO_HORIZONTAL),   # Derecha
    ]

    vecinos = []
    for (df, dc), costo in movimientos:
        nf, nc = f + df, c + dc
        if 0 <= nf < filas and 0 <= nc < columnas and grilla[nf][nc] == 0:
            vecinos.append(((nf, nc), costo))
    return vecinos


def heuristica_manhattan(a: Coordenada, b: Coordenada) -> int:
    """
    Heurística Manhattan: h(n) = |x1 - x2| + |y1 - y2|.
    Utilizada por A* (combinada con el costo real g) y por Greedy
    Best-First Search (usada sola, sin considerar el costo g).
    """
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruir_camino(
    padres: Dict[Coordenada, Coordenada], inicio: Coordenada, actual: Coordenada
) -> List[Coordenada]:
    """
    Reconstruye el camino completo desde 'inicio' hasta 'actual',
    recorriendo el diccionario de padres desde la meta hacia atrás
    y luego invirtiendo el resultado.
    """
    camino = [actual]
    while actual != inicio:
        actual = padres[actual]
        camino.append(actual)
    camino.reverse()
    return camino


def costo_total_camino(camino: Optional[List[Coordenada]]) -> Optional[int]:
    """
    Calcula el costo real acumulado de un camino ya encontrado,
    sumando COSTO_VERTICAL u COSTO_HORIZONTAL según corresponda
    a cada paso. Retorna None si el camino es vacío o inexistente.
    """
    if not camino:
        return None
    costo = 0
    for i in range(1, len(camino)):
        f1, c1 = camino[i - 1]
        f2, c2 = camino[i]
        costo += COSTO_VERTICAL if f1 != f2 else COSTO_HORIZONTAL
    return costo


# ------------------------------------------------------------------
# Visualización
# ------------------------------------------------------------------
def _construir_matriz_visual(grilla, camino, inicio, meta):
    """
    Construye la matriz numérica de visualización a partir de la
    grilla original, marcando:
        0 = celda libre       1 = obstáculo
        2 = celda del camino  3 = inicio   4 = meta
    """
    import numpy as np

    matriz = np.array(grilla, dtype=float)
    if camino:
        for (f, c) in camino:
            matriz[f][c] = 2
    matriz[inicio[0]][inicio[1]] = 3
    matriz[meta[0]][meta[1]] = 4
    return matriz


def graficar_camino_individual(
    grilla,
    resultado,
    inicio,
    meta,
    archivo_salida: Optional[str] = None,
    guardar_archivo: bool = False,
):
    """
    Genera y VISUALIZA (no descarga) el gráfico del camino encontrado
    por un único algoritmo.

    Parámetros:
        grilla:          grilla numérica del laberinto (0/1).
        resultado:       diccionario devuelto por el algoritmo de búsqueda
                          (debe contener 'camino', 'algoritmo',
                          'nodos_explorados' y 'costo_total').
        inicio, meta:     coordenadas de inicio y meta.
        archivo_salida:   nombre de archivo .png (opcional). Solo se
                          usa si guardar_archivo=True.
        guardar_archivo:  si es True, además de visualizar, guarda el
                          gráfico en disco con el nombre indicado en
                          archivo_salida. Por defecto es False: la
                          función SOLO MUESTRA el gráfico en pantalla
                          (ventana en VS Code / celda inline en Colab).
    """
    import matplotlib.pyplot as plt

    _preparar_matplotlib()

    matriz = _construir_matriz_visual(grilla, resultado["camino"], inicio, meta)

    # 0=libre, 1=obstáculo, 2=camino, 3=inicio, 4=meta
    colores = ['#FFFFF4', '#2C3E50', '#2ECC71', '#3498DB', '#E74C3C']
    cmap = plt.cm.colors.ListedColormap(colores)

    fig, ax = plt.subplots(figsize=(5, 5))
    ax.imshow(matriz, cmap=cmap, vmin=0, vmax=4)

    ax.set_xticks([x - 0.5 for x in range(len(grilla[0]) + 1)], minor=True)
    ax.set_yticks([y - 0.5 for y in range(len(grilla) + 1)], minor=True)
    ax.grid(which='minor', color='#BDC3C7', linewidth=1)
    ax.tick_params(which='both', bottom=False, left=False, labelbottom=False, labelleft=False)

    titulo = (
        f"Algoritmo: {resultado['algoritmo']}\n"
        f"Nodos explorados: {resultado['nodos_explorados']} | Costo: {resultado['costo_total']}"
    )
    ax.set_title(titulo, fontsize=11)
    plt.tight_layout()

    if guardar_archivo and archivo_salida:
        plt.savefig(archivo_salida, dpi=150, bbox_inches='tight')
        print(f"Gráfico individual guardado como: {archivo_salida}")

    # Visualización en pantalla (VS Code: ventana / inline; Colab: inline)
    plt.show()
    plt.close(fig)


def graficar_comparacion(
    grilla,
    resultados,
    inicio,
    meta,
    archivo_salida: str = "comparacion_algoritmos.png",
    guardar_archivo: bool = False,
):
    """
    Genera y VISUALIZA (no descarga) una comparación lado a lado de
    los caminos encontrados por varios algoritmos.

    Parámetros:
        grilla:          grilla numérica del laberinto (0/1).
        resultados:      lista de diccionarios (uno por algoritmo).
        inicio, meta:     coordenadas de inicio y meta.
        archivo_salida:   nombre de archivo .png (opcional).
        guardar_archivo:  si es True, además de visualizar, guarda el
                          gráfico comparativo en disco. Por defecto es
                          False: SOLO se muestra en pantalla.
    """
    import matplotlib.pyplot as plt

    _preparar_matplotlib()

    fig, ejes = plt.subplots(1, len(resultados), figsize=(4 * len(resultados), 4.5))
    if len(resultados) == 1:
        ejes = [ejes]

    colores = ['#FFFFF4', '#2C3E50', '#2ECC71', '#3498DB', '#E74C3C']
    cmap = plt.cm.colors.ListedColormap(colores)

    for eje, resultado in zip(ejes, resultados):
        matriz = _construir_matriz_visual(grilla, resultado["camino"], inicio, meta)
        eje.imshow(matriz, cmap=cmap, vmin=0, vmax=4)

        eje.set_xticks([x - 0.5 for x in range(len(grilla[0]) + 1)], minor=True)
        eje.set_yticks([y - 0.5 for y in range(len(grilla) + 1)], minor=True)
        eje.grid(which='minor', color='#BDC3C7', linewidth=1)
        eje.tick_params(which='both', bottom=False, left=False, labelbottom=False, labelleft=False)

        titulo = f"{resultado['algoritmo']}\nnodos={resultado['nodos_explorados']}  costo={resultado['costo_total']}"
        eje.set_title(titulo, fontsize=10)

    plt.suptitle("Comparación de algoritmos de búsqueda en el laberinto", fontsize=14)
    plt.tight_layout()

    if guardar_archivo:
        plt.savefig(archivo_salida, dpi=150)
        print(f"Gráfico comparativo guardado como: {archivo_salida}")

    # Visualización en pantalla (VS Code: ventana / inline; Colab: inline)
    plt.show()
    plt.close(fig)


# ------------------------------------------------------------------
# Laberinto de ejemplo usado por defecto en todos los scripts
# ------------------------------------------------------------------
LABERINTO_EJEMPLO = [
    ['S', 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 'G', 0],
]
