"""Datos compartidos por las prácticas (código que se ejecuta) y por los libros .xlsx descargables."""
from content.analisis._datos import TIENDA  # noqa: F401  (misma cadena Tienda Caribe del curso de Análisis de Datos)

SETUP = """
> **Cómo trabajar esta práctica:** descarga el libro con el botón **«📥 Descargar el libro de práctica»**, resuélvelo en Excel siguiendo los pasos y escribe tus resultados en los retos. La solución en Python reproduce exactamente los mismos datos y calcula las respuestas, para que puedas comparar. Las fórmulas están escritas para Excel en español con **punto y coma** como separador (la configuración habitual en Colombia, con coma decimal). Si tu Excel usa coma decimal y no acepta el punto y coma, o está en inglés, el nombre en inglés aparece entre paréntesis la primera vez.
"""

# Nómina simulada de 40 empleados de una empresa con sedes en tres ciudades.
NOMINA = '''import numpy as np
import pandas as pd

rng = np.random.default_rng(9)
nombres = ["Ana", "Luis", "María", "Carlos", "Sofía", "Jorge", "Valentina", "Andrés", "Camila", "Diego",
           "Laura", "Felipe", "Daniela", "Julián", "Paula", "Sebastián", "Natalia", "Mateo", "Juliana", "Santiago"]
apellidos = ["Pérez", "Gómez", "Rodríguez", "Martínez", "Díaz", "Hernández", "Torres", "Ramírez", "Castro", "Vargas",
             "Rojas", "Moreno", "Jiménez", "Ortiz", "Suárez", "Mendoza", "Herrera", "Charris", "Barrios", "Polo"]
niveles = {"Auxiliar": 1_900_000, "Analista": 3_200_000, "Coordinador": 5_400_000, "Director": 9_800_000}
n = 40
nivel = rng.choice(list(niveles), n, p=[0.35, 0.35, 0.2, 0.1])
nomina = pd.DataFrame({
    "id": [f"E{i:03d}" for i in range(1, n + 1)],
    "nombre": [f"{rng.choice(nombres)} {rng.choice(apellidos)} {rng.choice(apellidos)}" for _ in range(n)],
    "area": rng.choice(["Ventas", "Operaciones", "Administración", "Tecnología", "Talento Humano"], n),
    "cargo": nivel,
    "ciudad": rng.choice(["Barranquilla", "Bogotá", "Medellín"], n, p=[0.5, 0.3, 0.2]),
    "fecha_ingreso": pd.Timestamp("2015-01-01") + pd.to_timedelta(rng.integers(0, 3900, n), unit="D"),
    "salario": [int(round(niveles[x] * rng.uniform(0.9, 1.25), -3)) for x in nivel],
    "desempeno": rng.integers(1, 6, n),
    "horas_extra": rng.poisson(6, n),
})
SMMLV, AUXILIO = 1_750_905, 249_095   # salario mínimo y auxilio de transporte de 2026; actualizar cada año
'''

# Informes mensuales "para humanos" de seis sucursales (formato ancho, títulos, totales y nombres inconsistentes).
INFORMES = '''import numpy as np
import pandas as pd

rng = np.random.default_rng(26)
sucursales = {"Enero": [" barranquilla", "BOGOTA", "Medellín", "cali ", "Cartagena", "Santa Marta"],
              "Febrero": ["Barranquilla", "Bogotá", "medellin", "Cali", "CARTAGENA", "Santa Marta "],
              "Marzo": ["Barranquilla ", "Bogota", "Medellín", "Cali", "Cartagena", "santa marta"]}
cats = {"Enero": ["Café", "Snacks", "Bebidas", "Aseo", "Lácteos"],
        "Febrero": ["Café", "Bebidas", "Snacks", "Lacteos", "Aseo"],      # otro orden y sin tilde
        "Marzo": ["Café", "Snacks", "Bebidas", "Aseo", "Lácteos"]}
base = {"Barranquilla": 1.0, "Bogotá": 1.1, "Medellín": 0.6, "Cali": 0.25, "Cartagena": 0.45, "Santa Marta": 0.4}
peso = {"Café": 5.0, "Snacks": 3.0, "Bebidas": 2.0, "Aseo": 4.0, "Lácteos": 1.5, "Lacteos": 1.5}
informes = {}
for k, (mes, sucs) in enumerate(sucursales.items()):
    filas = []
    for s in sucs:
        clave = s.strip().title().replace("Bogota", "Bogotá").replace("Medellin", "Medellín")
        filas.append([s] + [int(round(base[clave] * peso[c] * 1_000_000 * (1 + 0.08 * k) * rng.uniform(0.85, 1.15), -3)) for c in cats[mes]])
    df = pd.DataFrame(filas, columns=["Sucursal"] + cats[mes])
    df["Total"] = df[cats[mes]].sum(axis=1)
    total = ["TOTAL"] + df[cats[mes] + ["Total"]].sum().tolist()
    informes[mes] = pd.concat([df, pd.DataFrame([total], columns=df.columns)], ignore_index=True)
'''

# Modelo de liquidación con cinco errores plantados (Módulo 16). Lo usan la práctica y el libro descargable.
AUDITORIA = NOMINA + '''
HORAS_OK, HORAS_LIBRO = 210, 240                    # error 1: el libro conserva el divisor de la jornada de 48 horas
redondear = lambda x: np.floor(np.asarray(x, dtype=float) + 0.5)   # REDONDEAR de Excel: los ,5 suben (round de Python los lleva al par)
liq = nomina[["id", "nombre", "cargo", "salario", "horas_extra"]].copy()
liq["auxilio"] = np.where(liq["salario"] <= 2 * SMMLV, AUXILIO, 0)
liq["valor_extras"] = redondear(liq["salario"] / HORAS_OK * 1.25 * liq["horas_extra"])
liq["devengado"] = liq["salario"] + liq["auxilio"] + liq["valor_extras"]

con_aux = liq.index[liq["auxilio"] > 0]
e_aux = int(con_aux[3])                             # error 2: auxilio escrito a mano (200.000) dentro de la fórmula
e_ref = 17                                          # error 3: horas extra con la referencia corrida una fila
e_val = 24                                          # error 4: devengado sobrescrito con un número
filas_total = 37                                    # error 5: el total suma solo las primeras 37 filas

lib = liq.copy()
lib["valor_extras"] = redondear(lib["salario"] / HORAS_LIBRO * 1.25 * lib["horas_extra"])
lib.loc[e_ref, "valor_extras"] = float(redondear(lib.loc[e_ref - 1, "salario"] / HORAS_LIBRO * 1.25 * lib.loc[e_ref - 1, "horas_extra"]))
lib.loc[e_aux, "auxilio"] = 200_000
lib["devengado"] = lib["salario"] + lib["auxilio"] + lib["valor_extras"]
valor_tecleado = float(round(liq.loc[e_val, "devengado"] - 350_000, -3))
lib.loc[e_val, "devengado"] = valor_tecleado
total_libro = lib["devengado"].iloc[:filas_total].sum()
'''
