"""Bloques de código reutilizados en las prácticas (se insertan dentro del código de cada práctica)."""

SETUP = """
> **Entorno:** el código de cada práctica se ejecuta aquí mismo con el botón «▶ Ejecutar este código en el campus». Usamos bases reales incluidas en Python (salarios y vivienda de Wooldridge, CO₂ de Mauna Loa y datos macroeconómicos de Estados Unidos en statsmodels) y los datos de **Tienda Caribe**, una cadena simulada con semilla fija para que todos obtengan los mismos resultados. Si prefieres tu computador o Google Colab: `pip install pandas numpy matplotlib statsmodels wooldridge openpyxl pyarrow`
"""

# Datos simulados de una cadena de tiendas: clientes, productos y ventas de 2025.
TIENDA = '''import numpy as np
import pandas as pd

rng = np.random.default_rng(2025)
ciudades = ["Barranquilla", "Bogotá", "Medellín", "Cali", "Cartagena", "Santa Marta"]
clientes = pd.DataFrame({
    "cliente_id": [f"C{i:04d}" for i in range(1, 401)],
    "ciudad": rng.choice(ciudades, 400, p=[0.30, 0.25, 0.15, 0.12, 0.10, 0.08]),
    "segmento": rng.choice(["Hogar", "Empresa"], 400, p=[0.8, 0.2]),
    "fecha_registro": pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 366, 400), unit="D"),
})
filas = []
for cat, (precio, k) in {"Café": (18000, 6), "Snacks": (6500, 10), "Bebidas": (4500, 10), "Aseo": (12000, 8), "Lácteos": (5200, 6)}.items():
    for _ in range(k):
        filas.append({"producto_id": f"P{len(filas) + 1:03d}", "categoria": cat, "precio": round(precio * rng.uniform(0.6, 1.6), -2)})
productos = pd.DataFrame(filas)
dias = pd.date_range("2025-01-01", "2025-12-31")
peso_dia = 1 + 0.6 * (dias.month == 12) + 0.3 * (dias.month == 6) + 0.25 * (dias.dayofweek >= 5)
peso_cliente = rng.lognormal(0, 1.2, 400)
n = 6000
ventas = pd.DataFrame({
    "venta_id": np.arange(1, n + 1),
    "fecha": rng.choice(dias, n, p=peso_dia / peso_dia.sum()),
    "cliente_id": rng.choice(clientes["cliente_id"], n, p=peso_cliente / peso_cliente.sum()),
    "producto_id": rng.choice(productos["producto_id"], n),
    "cantidad": rng.integers(1, 6, n),
    "canal": rng.choice(["Tienda", "Web", "WhatsApp"], n, p=[0.55, 0.30, 0.15]),
})
'''
