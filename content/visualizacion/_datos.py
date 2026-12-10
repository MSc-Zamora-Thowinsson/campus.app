"""Bloques de datos que comparten las prácticas del curso de Visualización de Datos."""
from content.analisis._datos import TIENDA  # noqa: F401  (Tienda Caribe: ventas simuladas de 2025)

SETUP = """
> **Cómo trabajar las prácticas:** el código en Python se ejecuta aquí mismo con «▶ Ejecutar este código en el campus» y produce los gráficos y las cifras de los retos. Cuando el módulo trabaja R (ggplot2) o Power BI, el enunciado trae el código o los pasos para esa herramienta y la solución en Python sirve para comparar los resultados. Para trabajar en tu computador o en Google Colab: `pip install pandas numpy matplotlib seaborn altair statsmodels wooldridge`
"""

# Cuarteto de Anscombe (Anscombe, 1973): cuatro conjuntos con las mismas estadísticas y formas muy distintas.
ANSCOMBE = '''import numpy as np
import pandas as pd
x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
anscombe = pd.DataFrame({
    "conjunto": ["I"] * 11 + ["II"] * 11 + ["III"] * 11 + ["IV"] * 11,
    "x": x + x + x + [8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8],
    "y": [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68,
          9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74,
          7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73,
          6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]})
'''

# Coordenadas aproximadas de las seis ciudades de Tienda Caribe (grados decimales).
CIUDADES = '''ciudades_geo = pd.DataFrame({
    "ciudad": ["Barranquilla", "Bogotá", "Medellín", "Cali", "Cartagena", "Santa Marta"],
    "lat": [10.96, 4.71, 6.24, 3.45, 10.39, 11.24],
    "lon": [-74.80, -74.07, -75.58, -76.53, -75.51, -74.21]})
'''
