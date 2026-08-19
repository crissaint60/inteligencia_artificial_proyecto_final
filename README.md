# Sistema Inteligente de Búsqueda y Navegación en Laberintos

Proyecto para la asignatura *Introducción a la Inteligencia Artificial*.
Implementa y compara 5 algoritmos de búsqueda sobre un laberinto en grilla:

| Archivo         | Algoritmo                          | Garantiza costo mínimo |
|-----------------|-------------------------------------|:-----------------------:|
| `bfs.py`        | Búsqueda en Anchura (BFS)           | No (garantiza menos pasos, no menor costo) |
| `dfs.py`        | Búsqueda en Profundidad (DFS)       | No |
| `BCU.py`        | Búsqueda de Costo Uniforme (UCS)    | Sí |
| `greedy.py`     | Greedy Best-First Search            | No |
| `algoritmoa.py` | A* (A estrella)                     | Sí |
| `maze.py`       | Módulo compartido (grilla, vecinos, heurística, visualización) | — |
| `main.py`       | Ejecuta y compara los 5 algoritmos  | — |

Costos de movimiento: horizontal = 1, vertical = 2.

## Visualización

Todas las funciones de graficado (`graficar_camino_individual` y
`graficar_comparacion` en `maze.py`) **solo muestran el gráfico en
pantalla** (`plt.show()`); **no generan ningún archivo .png** salvo que
se active explícitamente `guardar_archivo=True`.

## Cómo ejecutar en VS Code

1. Instalar las dependencias (una sola vez):
   ```bash
   pip install matplotlib numpy
   ```
2. Abrir la carpeta del proyecto en VS Code (todos los `.py` deben
   estar en la misma carpeta).
3. Ejecutar cualquier archivo con el botón **Run ▶** o desde la
   terminal:
   ```bash
   python main.py
   ```
   Se abrirá una ventana con el gráfico comparativo. También se puede
   ejecutar cada algoritmo por separado, por ejemplo:
   ```bash
   python bfs.py
   ```

   > Si VS Code no abre ninguna ventana (por ejemplo, en un entorno sin
   > interfaz gráfica), usar la extensión "Jupyter" de VS Code y correr
   > el archivo como celdas interactivas: el gráfico se mostrará
   > embebido en el panel "Interactive Window".

## Cómo ejecutar en Google Colab

1. Subir los 7 archivos `.py` del proyecto a la sesión de Colab
   (panel izquierdo → ícono de carpeta → subir archivos), o clonarlos
   desde un repositorio.
2. En la primera celda, instalar dependencias:
   ```python
   !pip install matplotlib numpy
   ```
3. Ejecutar el proyecto completo:
   ```python
   %run main.py
   ```
   o un algoritmo individual:
   ```python
   %run bfs.py
   ```
   El gráfico se mostrará automáticamente debajo de la celda (Colab
   usa un backend "inline" por defecto), sin descargar ningún archivo.

## Estructura de resultados

Cada algoritmo retorna un diccionario:
```python
{
    "algoritmo": "A*",
    "camino": [(0,0), (0,1), ...],   # lista de coordenadas o None
    "nodos_explorados": 12,
    "tiempo": 0.000512,               # segundos
    "costo_total": 13,
    "longitud_ruta": 10,
}
```

## Personalizar el laberinto

El laberinto de ejemplo está definido en `maze.py` (`LABERINTO_EJEMPLO`)
usando `'S'` (inicio), `'G'` (meta), `0` (celda libre) y `1` (obstáculo).
Para usar otro laberinto, basta con crear una matriz con el mismo
formato y pasarla a `cargar_laberinto(...)`.
