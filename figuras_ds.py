"""Figuras didácticas del curso de Análisis de Datos.

Diagramas en SVG y gráficas paso a paso con el motor de figuras del campus.
Los datos de Tienda Caribe se generan con la misma semilla de las prácticas.
"""
import functools
import math

import numpy as np
import pandas as pd

from figuras import Fig, F, FIGURAS, AZUL, ROJO, VERDE, NARANJA, MORADO, TEAL, GRIS, NEGRO
from figuras_est import FigCat, npdf
from figuras_ia import _svg, _box, _arr, _t, _circ, _svgfig
from figuras_bio import FigF


def _co(v, d=2):
    return f"{v:,.{d}f}".replace(",", "|").replace(".", ",").replace("|", ".")


@functools.lru_cache(maxsize=1)
def _tienda():
    from content.analisis._datos import TIENDA
    ns = {}
    exec(TIENDA, ns)
    v = ns["ventas"].merge(ns["productos"], on="producto_id").merge(ns["clientes"][["cliente_id", "ciudad"]], on="cliente_id")
    v["valor"] = v["cantidad"] * v["precio"]
    return v


def _celda(x, y, w, h, txt, fill="#fff", stroke="#9ca3af", color="#111827", size=12, bold=False):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
            + _t(x + w / 2, y + h / 2 + size * 0.35, txt, size, color, bold))


def _tabla(x0, y0, filas, anchos, h=26, header_fill="#1e3a8a", resaltar=None, size=12):
    """filas[0] es el encabezado. resaltar: {(i, j): color}."""
    out, resaltar = "", resaltar or {}
    for i, fila in enumerate(filas):
        x = x0
        for j, (val, w) in enumerate(zip(fila, anchos)):
            if i == 0:
                out += _celda(x, y0, w, h, val, header_fill, header_fill, "#fff", size, True)
            else:
                out += _celda(x, y0 + i * h, w, h, val, resaltar.get((i, j), "#fff"), size=size)
            x += w
    return out


# =============================================================================
# MÓDULO 1
# =============================================================================
def ds_tipos_analisis():
    pasos = [("Descriptivo", "¿Qué pasó?", "#dbeafe", "#2563eb"), ("Diagnóstico", "¿Por qué pasó?", "#ccfbf1", "#0d9488"),
             ("Predictivo", "¿Qué pasará?", "#fef3c7", "#d97706"), ("Prescriptivo", "¿Qué hacer?", "#fee2e2", "#dc2626")]
    body = ""
    for k, (t, q, fill, st) in enumerate(pasos):
        x, y = 40 + k * 160, 230 - k * 55
        body += _box(x, y, 150, 60, [t, q], fill, st, st, 14)
    body += _arr(30, 300, 680, 300) + _t(355, 322, "Dificultad y valor para la decisión", 13, "#374151", True)
    body += _t(355, 30, "La mayor parte del trabajo diario es descriptivo y diagnóstico", 13, NEGRO, True)
    return _svgfig("Cuatro tipos de análisis", _svg(700, 335, body),
                   "Cada escalón se apoya en el anterior: un pronóstico construido sobre datos mal entendidos no sirve para decidir.")


def ds_crisp():
    cx, cy, r = 350, 190, 125
    fases = ["Entender el negocio", "Entender los datos", "Preparar los datos", "Modelar", "Evaluar", "Desplegar"]
    colores = [("#dbeafe", "#2563eb"), ("#ccfbf1", "#0d9488"), ("#dcfce7", "#16a34a"), ("#fef3c7", "#d97706"), ("#fee2e2", "#dc2626"), ("#ede9fe", "#7c3aed")]
    body = _circ(cx, cy, 52, "#f3f4f6", "#6b7280") + _t(cx, cy + 5, "DATOS", 15, NEGRO, True)
    pos = []
    for k, (f, (fill, st)) in enumerate(zip(fases, colores)):
        a = -math.pi / 2 + k * 2 * math.pi / 6
        x, y = cx + r * 1.45 * math.cos(a), cy + r * math.sin(a)
        pos.append((x, y))
        body += _box(x - 80, y - 22, 160, 44, [f], fill, st, st, 13)
    for k in range(6):
        (x1, y1), (x2, y2) = pos[k], pos[(k + 1) % 6]
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy)
        body += _arr(x1 + dx / d * 62, y1 + dy / d * 30, x2 - dx / d * 62, y2 - dy / d * 30, "#6b7280")
    body += f'<path d="M {pos[1][0] - 40} {pos[1][1] - 24} Q {cx + 40} {cy - 150} {pos[0][0] + 82} {pos[0][1] + 5}" fill="none" stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#ahr)"/>'
    body += _t(cx + 150, 62, "se vuelve atrás", 12, "#991b1b", True)
    return _svgfig("El ciclo CRISP-DM", _svg(700, 380, body),
                   "Las seis fases se recorren en ciclos. La flecha roja muestra un regreso típico: al conocer los datos, se replantea la pregunta.")


def ds_kpi_arbol():
    body = (
        _box(260, 15, 180, 50, ["Ventas", "170,2 millones"], "#1e3a8a", "#1e3a8a", "#ffffff", 14)
        + _arr(300, 67, 120, 120) + _arr(350, 67, 350, 120) + _arr(400, 67, 580, 120)
        + _box(30, 122, 180, 54, ["Clientes activos", "380"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _box(260, 122, 180, 54, ["Frecuencia", "15,8 compras por cliente"], "#ccfbf1", "#0d9488", "#115e59", 12)
        + _box(490, 122, 180, 54, ["Ticket medio", "28.400 pesos"], "#fef3c7", "#d97706", "#92400e", 13)
        + _t(235, 154, "×", 22, NEGRO, True) + _t(465, 154, "×", 22, NEGRO, True)
        + _box(30, 200, 180, 70, ["Palancas", "adquisición,", "reactivación"], "#f8fafc", "#9ca3af", "#374151", 12)
        + _box(260, 200, 180, 70, ["Palancas", "fidelización,", "recordatorios"], "#f8fafc", "#9ca3af", "#374151", 12)
        + _box(490, 200, 180, 70, ["Palancas", "venta cruzada,", "precios, combos"], "#f8fafc", "#9ca3af", "#374151", 12)
    )
    return _svgfig("Un árbol de indicadores", _svg(700, 285, body),
                   "Valores de Tienda Caribe en 2025. Descomponer el indicador principal muestra qué palanca mover cuando cambia.")


# =============================================================================
# MÓDULO 2
# =============================================================================
def ds_numpy_memoria():
    body = _t(175, 25, "Lista de Python", 14, NEGRO, True) + _t(525, 25, "Arreglo de NumPy", 14, NEGRO, True)
    for k in range(5):
        body += _box(40, 45 + k * 46, 50, 34, ["•"], "#f3f4f6", "#6b7280", NEGRO, 16)
        body += _arr(92, 62 + k * 46, 168, 62 + k * 46 + (k - 2) * 6, "#9ca3af")
        body += _box(170, 45 + k * 46 + (k - 2) * 6, 130, 34, [f"objeto: {[18000, 6500, 4500, 12000, 5200][k]}"], "#fff", "#9ca3af", "#374151", 12, False)
    for k, v in enumerate([18000, 6500, 4500, 12000, 5200]):
        body += _celda(400 + k * 52, 110, 52, 44, str(v), "#dbeafe", "#2563eb", "#1e3a8a", 12, True)
    body += _t(530, 180, "un solo bloque de memoria,", 12, "#374151") + _t(530, 197, "todos del mismo tipo (int64)", 12, "#374151")
    body += _t(530, 240, "precios * 1.19 opera sobre todo el bloque", 13, "#1e3a8a", True)
    return _svgfig("Por qué NumPy es más rápido", _svg(700, 290, body),
                   "La lista guarda referencias a objetos dispersos; el arreglo guarda los números juntos y los procesa en código compilado.")


def ds_ejes():
    datos = [[120, 135, 150], [80, 90, 70], [200, 210, 260], [60, 65, 75]]
    body = _t(310, 22, "ventas: 4 tiendas (filas) × 3 meses (columnas)", 13, NEGRO, True)
    for i, fila in enumerate(datos):
        for j, v in enumerate(fila):
            body += _celda(220 + j * 60, 40 + i * 38, 60, 38, str(v), "#fff", "#9ca3af", NEGRO, 13)
        body += _celda(420, 40 + i * 38, 70, 38, str(sum(fila)), "#fee2e2", "#dc2626", "#991b1b", 13, True)
    for j in range(3):
        body += _celda(220 + j * 60, 200, 60, 34, str(sum(r[j] for r in datos)), "#dbeafe", "#2563eb", "#1e3a8a", 13, True)
    body += _arr(200, 45, 200, 225, "#2563eb") + _t(120, 135, "sum(axis=0)", 13, "#1e3a8a", True) + _t(120, 152, "total por mes", 12, "#1e3a8a")
    body += _arr(225, 30, 405, 30, "#dc2626") + _t(560, 100, "sum(axis=1)", 13, "#991b1b", True) + _t(560, 117, "total por tienda", 12, "#991b1b")
    return _svgfig("Los ejes de un arreglo", _svg(700, 250, body),
                   "axis=0 recorre las filas y deja un resultado por columna; axis=1 recorre las columnas y deja uno por fila.")


def ds_broadcasting():
    X = [[1, 200], [2, 400], [3, 600]]
    body = _t(350, 22, "X − X.mean(axis=0)", 15, NEGRO, True)
    for i, f in enumerate(X):
        for j, v in enumerate(f):
            body += _celda(60 + j * 60, 45 + i * 34, 60, 34, str(v), "#fff", "#9ca3af", NEGRO, 13)
            body += _celda(290 + j * 60, 45 + i * 34, 60, 34, ["2", "400"][j], "#dbeafe" if i == 0 else "#eff6ff", "#2563eb", "#1e3a8a", 13, i == 0)
            body += _celda(520 + j * 60, 45 + i * 34, 60, 34, str(v - [2, 400][j]), "#dcfce7", "#16a34a", "#14532d", 13, True)
    body += _t(240, 100, "−", 26, NEGRO, True) + _t(470, 100, "=", 26, NEGRO, True)
    body += _t(350, 175, "la media (forma 2) se 'estira' a las 3 filas", 12, "#1e3a8a")
    body += _t(120, 175, "forma (3, 2)", 12, "#374151") + _t(580, 175, "forma (3, 2)", 12, "#374151")
    return _svgfig("Broadcasting", _svg(700, 190, body),
                   "NumPy repite la fila de medias (en azul claro) sin copiarla en memoria, para operar con cada fila de X.")


def ds_montecarlo():
    rng = np.random.default_rng(7)
    dem = rng.poisson(40, size=(10_000, 30)).sum(axis=1)
    fg = Fig("Demanda mensual simulada (unidades)", "Meses simulados", (1060, 1340), (0, 1300), w=620, h=280, x_raw=True)
    c, e = np.histogram(dem, bins=np.arange(1060, 1342, 10))
    for k in range(len(c)):
        fg.rect(e[k], e[k + 1], 0, c[k], color=ROJO if e[k] >= 1300 else (NARANJA if e[k] >= np.percentile(dem, 95) else AZUL), op=0.75)
    p95 = np.percentile(dem, 95)
    fg.seg(p95, 0, p95, 1250, color=NEGRO, dash=True).txt(p95, 1260, f"percentil 95: {p95:.0f}", bold=True, dx=-4, align="right")
    fg.seg(1300, 0, 1300, 1250, color=ROJO, dash=False, w=2).txt(1300, 1180, "inventario: 1.300", color=ROJO, bold=True, dx=4, align="left")
    return F("Una simulación de Monte Carlo", [("", fg,
             f"10.000 meses simulados de la práctica 2.5. Solo {_co(100 * (dem > 1300).mean(), 1)}% de los meses superan las 1.300 unidades (barras rojas); con {p95:.0f} unidades el riesgo de agotarse sería de 5%.".replace("1258", "1.258").replace("1257", "1.257"))])


# =============================================================================
# MÓDULO 3
# =============================================================================
def ds_dataframe():
    filas = [["", "producto", "precio", "categoria"], ["0", "Café", "18000", "Café"], ["1", "Leche", "5200", "Lácteos"], ["2", "Galletas", "6500", "Snacks"]]
    body = _tabla(170, 50, filas, [60, 130, 110, 130], h=34, resaltar={(1, 0): "#f3f4f6", (2, 0): "#f3f4f6", (3, 0): "#f3f4f6", (1, 2): "#dbeafe", (2, 2): "#dbeafe", (3, 2): "#dbeafe"})
    body += _t(90, 135, "índice", 13, "#374151", True) + _arr(120, 130, 168, 130, "#6b7280")
    body += _t(455, 30, "columnas (con nombre y tipo)", 13, "#374151", True)
    body += f'<rect x="358" y="46" width="114" height="144" fill="none" stroke="#2563eb" stroke-width="3" rx="4"/>'
    body += _t(415, 215, "una Series: df['precio']", 13, "#1e3a8a", True)
    body += _t(415, 232, "dtype: int64", 12, "#1e3a8a")
    return _svgfig("Anatomía de un DataFrame", _svg(700, 245, body),
                   "Un DataFrame es un conjunto de Series que comparten el índice. Cada columna tiene un solo tipo de dato.")


def ds_loc_iloc():
    filas = [["índice", "ciudad", "ventas"], ["10", "Cali", "120"], ["11", "Bogotá", "480"], ["12", "Medellín", "260"], ["13", "Cartagena", "205"]]
    l = _tabla(40, 50, filas, [70, 110, 80], h=32, resaltar={(2, 1): "#dcfce7", (2, 2): "#dcfce7", (3, 1): "#dcfce7", (3, 2): "#dcfce7", (4, 1): "#dcfce7", (4, 2): "#dcfce7"})
    r = _tabla(390, 50, filas, [70, 110, 80], h=32, resaltar={(2, 1): "#fee2e2", (2, 2): "#fee2e2", (3, 1): "#fee2e2", (3, 2): "#fee2e2"})
    body = l + r
    body += _t(170, 30, "df.loc[11:13]", 14, "#14532d", True) + _t(520, 30, "df.iloc[1:3]", 14, "#991b1b", True)
    body += _t(170, 230, "etiquetas 11, 12 y 13: incluye el final", 12, "#14532d") + _t(520, 230, "posiciones 1 y 2: excluye el final", 12, "#991b1b")
    return _svgfig("loc usa etiquetas; iloc, posiciones", _svg(700, 245, body),
                   "Con el mismo DataFrame, loc[11:13] trae tres filas y iloc[1:3] trae dos. Es una de las confusiones más frecuentes al empezar.")


def ds_cut_qcut():
    rng = np.random.default_rng(3)
    x = np.sort(np.round(rng.lognormal(2.5, 0.6, 40), 1))
    a = FigF("Valor", "", (0, x.max() + 2), (0, 3), title="cut: límites fijos (0, 10, 20, 40, ∞)", w=620, h=150)
    b = FigF("Valor", "", (0, x.max() + 2), (0, 3), title="qcut: cuatro grupos de 10 valores", w=620, h=150)
    cols = [AZUL, TEAL, NARANJA, ROJO]
    lim = [0, 10, 20, 40, 1e9]
    for k in range(4):
        sel = (x > lim[k]) & (x <= lim[k + 1])
        a.scatter(x[sel], np.full(sel.sum(), 1.5), color=cols[k], size=70, op=0.9)
        b.scatter(x[k * 10:(k + 1) * 10], np.full(10, 1.5), color=cols[k], size=70, op=0.9)
    for v in (10, 20, 40):
        a.seg(v, 0.5, v, 2.5, color=NEGRO, dash=True)
    for q in np.quantile(x, [0.25, 0.5, 0.75]):
        b.seg(q, 0.5, q, 2.5, color=NEGRO, dash=True)
    na = [int(((x > lim[k]) & (x <= lim[k + 1])).sum()) for k in range(4)]
    return F("cut frente a qcut", [("Límites fijos", a, f"Con límites definidos por el negocio, los grupos tienen tamaños muy distintos: {na[0]}, {na[1]}, {na[2]} y {na[3]} valores."),
                                   ("Cuantiles", b, "Con qcut cada grupo tiene la misma cantidad de valores; los límites (líneas) los decide la distribución.")])


def ds_cow():
    body = (
        _box(30, 30, 300, 46, ["df[df.ciudad == 'Cali']['precio'] = 0"], "#fee2e2", "#dc2626", "#991b1b", 12)
        + _arr(180, 78, 180, 108, "#dc2626")
        + _box(60, 110, 240, 44, ["copia temporal (se modifica)"], "#fff", "#9ca3af", "#374151", 12)
        + _box(60, 180, 240, 44, ["df original: sin cambios"], "#f3f4f6", "#6b7280", NEGRO, 13)
        + _t(180, 250, "No hay error, pero tampoco efecto", 12, "#991b1b", True)
        + _box(380, 30, 300, 46, ["df.loc[df.ciudad == 'Cali', 'precio'] = 0"], "#dcfce7", "#16a34a", "#14532d", 12)
        + _arr(530, 78, 530, 178, "#16a34a")
        + _box(410, 180, 240, 44, ["df original: modificado"], "#dcfce7", "#16a34a", "#14532d", 13)
        + _t(530, 250, "Un solo loc con fila y columna", 12, "#14532d", True)
    )
    return _svgfig("Copy-on-Write en pandas 3", _svg(710, 265, body),
                   "Desde pandas 3.0, cualquier selección se comporta como una copia: la asignación encadenada modifica esa copia y se pierde.")


# =============================================================================
# MÓDULO 4
# =============================================================================
def ds_csv_trampas():
    tokens = [("08001", "#7c3aed", "#ede9fe"), (";", "#374151", "#f3f4f6"), ("Barranquilla", "#9ca3af", "#fff"), (";", "#374151", "#f3f4f6"),
              ("31/01/2025", "#d97706", "#fef3c7"), (";", "#374151", "#f3f4f6"), ("1.326.588", "#2563eb", "#dbeafe"), (";", "#374151", "#f3f4f6"),
              ("1.845.300,50", "#dc2626", "#fee2e2")]
    anchos = [70, 22, 120, 22, 110, 22, 110, 22, 130]
    body, x = "", 20
    centros = []
    for (t, st, fill), w in zip(tokens, anchos):
        body += f'<rect x="{x}" y="40" width="{w}" height="34" rx="4" fill="{fill}" stroke="{st}" stroke-width="2"/>' + _t(x + w / 2, 62, t, 13, NEGRO, True)
        centros.append(x + w / 2)
        x += w + 4
    notas = [(0, "ceros a la izquierda", "dtype={'codigo_mpio': str}", "#7c3aed", 105), (4, "día/mes/año", "dayfirst=True", "#d97706", 105),
             (6, "puntos de miles", "thousands='.'", "#2563eb", 150), (8, "coma decimal", "decimal=','", "#dc2626", 105), (1, "separador", "sep=';'", "#374151", 150)]
    for i, t1, t2, c, y in notas:
        body += f'<line x1="{centros[i]}" y1="76" x2="{centros[i]}" y2="{y - 14}" stroke="{c}" stroke-width="1.5"/>'
        xt, anc = (12, "start") if i == 0 else (centros[i], "middle")
        body += _t(xt, y, t1, 12, c, True, anc) + _t(xt, y + 16, t2, 11, c, False, anc)
    body += _t(20, 25, "Una fila del archivo, campo por campo:", 13, NEGRO, True, "start")
    return _svgfig("Las trampas de un CSV colombiano", _svg(700, 185, body),
                   "Una sola línea puede traer cinco decisiones de lectura. Si se omiten, pandas no falla: produce datos equivocados.")


def ds_json_normalize():
    body = (
        _box(20, 30, 270, 150, ["{ 'pedido': 101,", "  'cliente': {'id': 'C01',", "     'ciudad': 'Cali'},", "  'items': [ {...}, {...} ] }"], "#f8fafc", "#6b7280", NEGRO, 12, False)
        + _arr(295, 105, 355, 105) + _t(325, 140, "json_", 11, "#1e3a8a", True) + _t(325, 154, "normalize", 11, "#1e3a8a", True)
        + _tabla(360, 40, [["sku", "cant", "pedido", "cliente.ciudad"], ["P01", "2", "101", "Cali"], ["P07", "1", "101", "Cali"]], [55, 50, 70, 120], h=30)
        + _t(508, 150, "record_path='items' → una fila por ítem", 12, "#1e3a8a", True)
        + _t(508, 168, "meta=['pedido', ['cliente', 'ciudad']]", 11, "#374151")
    )
    return _svgfig("Aplanar un JSON anidado", _svg(700, 190, body),
                   "Los objetos anidados se convierten en columnas con punto (cliente.ciudad) y las listas en filas.")


def ds_fecha_ambigua():
    body = (
        _box(255, 20, 190, 50, ["03/05/2025"], "#f3f4f6", "#6b7280", NEGRO, 20)
        + _arr(300, 72, 160, 120) + _arr(400, 72, 540, 120)
        + _box(40, 122, 240, 60, ["día/mes/año (Colombia)", "5 de marzo de 2025"], "#dcfce7", "#16a34a", "#14532d", 13)
        + _box(420, 122, 240, 60, ["mes/día/año (EE. UU.)", "3 de mayo de 2025"], "#fee2e2", "#dc2626", "#991b1b", 13)
        + _t(350, 215, "ISO 8601 no es ambiguo: 2025-03-05", 14, "#1e3a8a", True)
    )
    return _svgfig("Una fecha, dos lecturas", _svg(700, 230, body),
                   "Las fechas con día menor o igual a 12 se leen sin error en cualquiera de los dos formatos. Indique siempre el formato y verifique.")


# =============================================================================
# MÓDULO 5
# =============================================================================
def ds_calidad():
    dims = [("Completitud", "¿falta algo?", "#2563eb", "#dbeafe"), ("Unicidad", "¿hay repetidos?", "#0d9488", "#ccfbf1"),
            ("Validez", "¿formato y rango?", "#16a34a", "#dcfce7"), ("Consistencia", "¿coincide entre sí?", "#d97706", "#fef3c7"),
            ("Exactitud", "¿refleja la realidad?", "#dc2626", "#fee2e2"), ("Oportunidad", "¿llega a tiempo?", "#7c3aed", "#ede9fe")]
    body = ""
    for k, (t, q, st, fill) in enumerate(dims):
        x, y = 25 + (k % 3) * 225, 25 + (k // 3) * 90
        body += _box(x, y, 205, 70, [t, q], fill, st, st, 14)
    return _svgfig("Seis dimensiones de la calidad de los datos", _svg(700, 205, body),
                   "Cada problema que se encuentra al perfilar una base cae en alguna de estas dimensiones; el informe de limpieza las recorre una por una.")


def ds_faltantes_mapa():
    rng = np.random.default_rng(5)
    n = 60
    cols = ["id", "ciudad", "canal", "ingreso", "correo", "edad"]
    falta = np.zeros((n, 6), bool)
    falta[:, 1] = rng.random(n) < 0.05
    falta[:, 3] = rng.random(n) < 0.30
    falta[:, 4] = rng.random(n) < 0.15
    falta[40:, 4] = True
    falta[:, 5] = rng.random(n) < 0.08
    fg = FigF("", "", (-0.5, 5.5), (-1, n + 4), w=620, h=300, hx=True)
    for j in range(6):
        fg.rect(j - 0.42, j + 0.42, 0, n, color=AZUL, op=0.2)
        yy = np.where(falta[:, j])[0]
        if len(yy):
            fg.scatter(np.full(len(yy), j), n - yy - 0.5, color=ROJO, size=60, op=0.9)
        fg.txt(j, n + 2.5, f"{cols[j]} ({falta[:, j].mean():.0%})", bold=True, size=11)
    return F("Mapa de datos faltantes", [("", fg,
             "Cada fila es un registro y cada punto rojo un dato faltante (datos ilustrativos). El ingreso falta disperso; el correo falta en un bloque, lo que sugiere una causa sistemática que conviene investigar.")])


def ds_imputar_media():
    rng = np.random.default_rng(9)
    x = rng.normal(50, 12, 400)
    faltan = rng.random(400) < 0.3
    imp = np.where(faltan, x[~faltan].mean(), x)
    a = Fig("Valor", "Frecuencia", (10, 90), (0, 140), title="Datos completos", w=300, h=260, x_raw=True)
    b = Fig("Valor", "Frecuencia", (10, 90), (0, 140), title="30% imputado con la media", w=300, h=260, x_raw=True)
    edges = np.arange(10, 92, 4)
    for fg, d, c in [(a, x, AZUL), (b, imp, ROJO)]:
        cc, e = np.histogram(d, edges)
        for k in range(len(cc)):
            fg.rect(e[k], e[k + 1], 0, cc[k], color=c, op=0.7)
    return F("Lo que hace la imputación con la media", [("", [a, b],
             f"Ilustrativo. La media se conserva, pero aparece un pico artificial y la desviación estándar baja de {_co(x.std(), 1)} a {_co(imp.std(), 1)}: los análisis posteriores creerán que hay menos variabilidad de la real.")])


def ds_tukey_asim():
    v = _tienda()
    g = v.groupby("cliente_id")["valor"].sum() / 1000
    q1, q3 = np.percentile(g, [25, 75])
    lim = q3 + 1.5 * (q3 - q1)
    fg = Fig("Gasto anual por cliente (miles de pesos)", "Clientes", (0, 3000), (0, 140), w=620, h=280, x_raw=True)
    cc, e = np.histogram(g.clip(upper=2999), np.arange(0, 3001, 100))
    for k in range(len(cc)):
        fg.rect(e[k], e[k + 1], 0, cc[k], color=ROJO if e[k] >= lim else AZUL, op=0.75)
    fg.seg(lim, 0, lim, 135, color=NEGRO, dash=True).txt(lim, 132, f"límite de Tukey: {lim:,.0f}".replace(",", "."), dx=6, align="left", bold=True)
    fg.txt(2400, 40, f"{(g > lim).sum()} clientes 'atípicos'", color=ROJO, bold=True)
    fg.txt(2400, 28, "(el último intervalo agrupa a los", size=11).txt(2400, 18, "que gastan 3 millones o más)", size=11)
    return F("La regla de Tukey en una distribución asimétrica", [("", fg,
             "Clientes de Tienda Caribe. Con datos muy asimétricos, la regla marca como atípicos a decenas de clientes reales y valiosos: son los mejores clientes, no errores.")])


# =============================================================================
# MÓDULO 6
# =============================================================================
def ds_split_apply():
    body = _t(85, 22, "1. Dividir", 14, NEGRO, True) + _t(365, 22, "2. Aplicar (sum)", 14, NEGRO, True) + _t(600, 22, "3. Combinar", 14, NEGRO, True)
    grupos = [("Cali", [120, 80], "#dbeafe", "#2563eb"), ("Bogotá", [300, 180, 90], "#ccfbf1", "#0d9488"), ("Medellín", [150], "#fef3c7", "#d97706")]
    y = 40
    for nombre, vals, fill, st in grupos:
        for k, val in enumerate(vals):
            body += _celda(20, y + k * 26, 90, 26, nombre, fill, st, NEGRO, 12) + _celda(110, y + k * 26, 60, 26, str(val), fill, st, NEGRO, 12)
        h = 26 * len(vals)
        body += _arr(178, y + h / 2, 300, y + h / 2, "#9ca3af")
        body += _celda(305, y + h / 2 - 15, 120, 30, f"{nombre}: {sum(vals)}", fill, st, st, 12, True)
        body += _arr(430, y + h / 2, 540, 70 + grupos.index((nombre, vals, fill, st)) * 30 + 15, "#9ca3af")
        y += h + 16
    for k, (nombre, vals, fill, st) in enumerate(grupos):
        body += _celda(545, 70 + k * 30, 90, 30, nombre, fill, st, NEGRO, 12) + _celda(635, 70 + k * 30, 55, 30, str(sum(vals)), fill, st, NEGRO, 12, True)
    return _svgfig("Dividir, aplicar y combinar", _svg(700, 235, body),
                   "groupby('ciudad')['ventas'].sum(): las filas se separan por ciudad, se suma cada grupo y los resultados se juntan en una tabla.")


def ds_transform():
    filas = [["ciudad", "ventas"], ["Cali", "120"], ["Cali", "80"], ["Bogotá", "300"], ["Bogotá", "180"]]
    body = _tabla(20, 40, filas, [90, 70], h=28)
    body += _t(250, 30, ".agg('sum')", 13, "#1e3a8a", True) + _arr(185, 100, 245, 80)
    body += _tabla(250, 45, [["ciudad", "total"], ["Cali", "200"], ["Bogotá", "480"]], [80, 60], h=28)
    body += _t(250, 145, "una fila por grupo", 12, "#374151", anchor="start")
    body += _t(520, 30, ".transform('sum')", 13, "#14532d", True) + _arr(185, 168, 420, 168)
    body += _tabla(425, 40, [["ciudad", "ventas", "total"], ["Cali", "120", "200"], ["Cali", "80", "200"], ["Bogotá", "300", "480"], ["Bogotá", "180", "480"]], [80, 65, 65], h=28,
                   resaltar={(i, 2): "#dcfce7" for i in range(1, 5)})
    body += _t(530, 195, "un valor por fila original", 12, "#14532d", True)
    return _svgfig("agg frente a transform", _svg(700, 215, body),
                   "transform devuelve el resultado del grupo alineado con cada fila: sirve para calcular participaciones, desviaciones frente al grupo o imputar por grupo.")


def ds_ancho_largo():
    body = _tabla(20, 50, [["ciudad", "ene", "feb", "mar"], ["Cali", "120", "135", "150"], ["Bogotá", "480", "455", "510"]], [80, 55, 55, 55], h=30)
    body += _t(145, 30, "Formato ancho", 14, NEGRO, True)
    body += _arr(290, 80, 380, 80, "#16a34a") + _t(335, 70, "melt", 13, "#14532d", True)
    body += _arr(380, 115, 290, 115, "#2563eb") + _t(335, 135, "pivot", 13, "#1e3a8a", True)
    body += _t(510, 30, "Formato largo", 14, NEGRO, True)
    filas = [["ciudad", "mes", "ventas"], ["Cali", "ene", "120"], ["Cali", "feb", "135"], ["Cali", "mar", "150"], ["Bogotá", "ene", "480"], ["Bogotá", "feb", "455"], ["Bogotá", "mar", "510"]]
    body += _tabla(400, 40, filas, [80, 60, 70], h=26)
    return _svgfig("Formato ancho y formato largo", _svg(700, 235, body),
                   "En el formato largo cada variable (ciudad, mes, ventas) es una columna: es el que necesitan groupby, las gráficas por grupos y las herramientas de BI.")


# =============================================================================
# MÓDULO 7
# =============================================================================
def ds_estrella():
    body = (
        _box(260, 125, 180, 80, ["ventas (hechos)", "venta_id, fecha,", "cliente_id, producto_id,", "cantidad"], "#1e3a8a", "#1e3a8a", "#ffffff", 12)
        + _box(30, 20, 180, 60, ["clientes", "ciudad, segmento"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _box(490, 20, 180, 60, ["productos", "categoría, precio"], "#dcfce7", "#16a34a", "#14532d", 13)
        + _box(30, 250, 180, 60, ["calendario", "mes, festivo, trimestre"], "#fef3c7", "#d97706", "#92400e", 13)
        + _box(490, 250, 180, 60, ["canales", "tienda, web, WhatsApp"], "#ede9fe", "#7c3aed", "#5b21b6", 13)
        + _arr(258, 140, 160, 84) + _arr(442, 140, 540, 84) + _arr(258, 195, 160, 248) + _arr(442, 195, 540, 248)
        + _t(195, 115, "cliente_id", 11, "#374151") + _t(505, 115, "producto_id", 11, "#374151")
        + _t(195, 230, "fecha", 11, "#374151") + _t(505, 230, "canal", 11, "#374151")
    )
    return _svgfig("Un esquema en estrella", _svg(700, 325, body),
                   "La tabla de hechos guarda las transacciones con sus claves; las dimensiones guardan los atributos. Es la estructura que esperan Power BI y la mayoría de herramientas de BI.")


def ds_joins():
    def venn(cx, titulo, izq, inter, der):
        out = (f'<circle cx="{cx - 30}" cy="110" r="52" fill="{"#93c5fd" if izq else "#fff"}" fill-opacity="0.8" stroke="#2563eb" stroke-width="2"/>'
               + f'<circle cx="{cx + 30}" cy="110" r="52" fill="{"#86efac" if der else "#fff"}" fill-opacity="0.8" stroke="#16a34a" stroke-width="2"/>')
        if inter:
            out += f'<path d="M {cx} 66 A 52 52 0 0 1 {cx} 154 A 52 52 0 0 1 {cx} 66 Z" fill="#1e3a8a" fill-opacity="0.75"/>'
        return out + _t(cx, 28, titulo, 15, NEGRO, True)
    body = venn(90, "inner", False, True, False) + venn(260, "left", True, True, False) + venn(430, "outer", True, True, True)
    body += (f'<circle cx="570" cy="110" r="52" fill="#93c5fd" fill-opacity="0.8" stroke="#2563eb" stroke-width="2"/>'
             + f'<circle cx="630" cy="110" r="52" fill="#fff" fill-opacity="0.8" stroke="#16a34a" stroke-width="2"/>'
             + f'<path d="M 600 66 A 52 52 0 0 1 600 154 A 52 52 0 0 0 600 66 Z" fill="#fff"/>' + _t(600, 28, "anti-join", 15, NEGRO, True))
    body += _t(90, 190, "solo lo que cruza", 12, "#374151") + _t(260, 190, "toda la izquierda", 12, "#374151")
    body += _t(430, 190, "todo, de ambos lados", 12, "#374151") + _t(600, 190, "izquierda sin pareja", 12, "#374151")
    body += _t(350, 215, "A (izquierda) = ventas · B (derecha) = clientes", 12, "#1e3a8a", True)
    return _svgfig("Tipos de unión", _svg(700, 230, body),
                   "La zona coloreada es lo que conserva cada unión. El anti-join (clientes registrados sin compras, ventas sin producto) se obtiene con indicator=True o con isin.")


def ds_explosion():
    body = _t(120, 22, "ventas", 13, NEGRO, True) + _t(350, 22, "clientes (clave repetida)", 13, NEGRO, True) + _t(585, 22, "resultado", 13, NEGRO, True)
    body += _tabla(40, 35, [["cliente", "valor"], ["C0101", "50"], ["C0101", "30"], ["C0202", "40"]], [80, 80], h=28)
    body += _tabla(270, 35, [["cliente", "ciudad"], ["C0101", "Cali"], ["C0101", "Palmira"], ["C0202", "Cali"]], [80, 80], h=28, resaltar={(1, 0): "#fee2e2", (2, 0): "#fee2e2"})
    filas = [["cliente", "valor", "ciudad"], ["C0101", "50", "Cali"], ["C0101", "50", "Palmira"], ["C0101", "30", "Cali"], ["C0101", "30", "Palmira"], ["C0202", "40", "Cali"]]
    body += _tabla(490, 35, filas, [70, 55, 70], h=28, resaltar={(2, 1): "#fee2e2", (4, 1): "#fee2e2"})
    body += _t(120, 170, "3 filas · total 120", 13, "#14532d", True) + _t(585, 222, "5 filas · total 200", 13, "#991b1b", True)
    body += _arr(430, 90, 485, 90)
    return _svgfig("La explosión de filas", _svg(700, 235, body),
                   "Si la tabla de clientes repite una clave, cada venta de ese cliente se duplica y el total sube sin aviso. validate='many_to_one' lo convierte en un error visible.")


def ds_merge_asof():
    fg = Fig("2025", "TRM (pesos por dólar)", (0, 365), (3850, 4400), w=620, h=270, x_raw=True)
    cortes, trm = [0, 90, 181, 273], [4320.5, 4180.2, 4050.8, 3910.4]
    for k in range(4):
        fin = cortes[k + 1] if k < 3 else 365
        fg.line([cortes[k], fin], [trm[k], trm[k]], color=AZUL, w=3)
        fg.pt(cortes[k], trm[k], f"{_co(trm[k], 1)}", color=AZUL, dx=4, dy=-12)
    rng = np.random.default_rng(4)
    dias = np.sort(rng.integers(0, 365, 14))
    for d in dias:
        k = max(i for i in range(4) if cortes[i] <= d)
        fg.seg(d, 3860, d, trm[k], color=GRIS).pt(d, 3860, color=NARANJA, size=50)
    fg.txt(182, 4380, "ventas (naranja): cada una toma la última tasa conocida antes de su fecha", bold=True, size=11)
    return F("merge_asof: unir con el valor vigente", [("", fg,
             "Tasas ilustrativas de la práctica 7.5. Con direction='backward', ninguna venta usa una tasa publicada después de su fecha.")])


# =============================================================================
# MÓDULO 8
# =============================================================================
def ds_sql_orden():
    pasos = ["FROM / JOIN", "WHERE", "GROUP BY", "HAVING", "SELECT", "ORDER BY", "LIMIT"]
    body = _t(350, 22, "Orden lógico de ejecución de una consulta", 14, NEGRO, True)
    for k, p in enumerate(pasos):
        x = 15 + k * 97
        body += _box(x, 50, 80, 44, [p], "#dbeafe" if p != "SELECT" else "#fef3c7", "#2563eb" if p != "SELECT" else "#d97706", NEGRO, 11)
        if k < 6:
            body += _arr(x + 81, 72, x + 95, 72)
    body += _t(350, 125, "Un alias creado en SELECT no existe todavía en WHERE, pero sí en ORDER BY.", 12, "#374151", True)
    return _svgfig("El orden en que SQL ejecuta una consulta", _svg(700, 140, body),
                   "Se escribe empezando por SELECT, pero la base de datos empieza por FROM. Conocer este orden explica muchos errores de principiante.")


def ds_where_having():
    body = (
        _box(20, 60, 140, 80, ["todas las", "ventas"], "#f3f4f6", "#6b7280", NEGRO, 13)
        + _arr(162, 100, 200, 100) + _box(202, 70, 120, 60, ["WHERE", "canal = 'Web'"], "#dbeafe", "#2563eb", "#1e3a8a", 12)
        + _arr(324, 100, 362, 100) + _box(364, 70, 130, 60, ["GROUP BY", "cliente_id"], "#ccfbf1", "#0d9488", "#115e59", 12)
        + _arr(496, 100, 534, 100) + _box(536, 70, 150, 60, ["HAVING", "SUM(valor) > 1 M"], "#fee2e2", "#dc2626", "#991b1b", 12)
        + _t(262, 160, "filtra filas", 12, "#1e3a8a", True) + _t(611, 160, "filtra grupos", 12, "#991b1b", True)
    )
    return _svgfig("WHERE filtra filas; HAVING filtra grupos", _svg(700, 180, body),
                   "La condición sobre la suma solo puede evaluarse después de agrupar, por eso va en HAVING.")


def ds_ventana():
    filas = [["cliente", "fecha", "valor", "n_compra", "acumulado", "anterior"],
             ["C01", "05-ene", "50", "1", "50", "—"], ["C01", "20-feb", "30", "2", "80", "05-ene"], ["C01", "11-mar", "40", "3", "120", "20-feb"],
             ["C02", "08-ene", "70", "1", "70", "—"], ["C02", "15-mar", "20", "2", "90", "08-ene"]]
    res = {(i, j): ("#dbeafe" if i <= 3 else "#dcfce7") for i in range(1, 6) for j in range(3, 6)}
    body = _tabla(40, 40, filas, [80, 90, 70, 110, 110, 110], h=30, resaltar=res)
    body += _t(310, 25, "PARTITION BY cliente ORDER BY fecha", 13, "#1e3a8a", True)
    body += _t(350, 240, "ROW_NUMBER()  ·  SUM(valor) OVER (...)  ·  LAG(fecha) OVER (...)", 12, "#374151", True)
    return _svgfig("Funciones de ventana", _svg(700, 255, body),
                   "Cada cliente es una partición (azul y verde). Las columnas nuevas se calculan dentro de su partición sin colapsar las filas, como transform en pandas.")


# =============================================================================
# MÓDULO 9
# =============================================================================
def ds_media_mediana():
    g = _tienda().groupby("cliente_id")["valor"].sum() / 1000
    fg = Fig("Gasto anual por cliente (miles de pesos)", "Clientes", (0, 2000), (0, 110), w=620, h=280, x_raw=True)
    cc, e = np.histogram(g.clip(upper=1999), np.arange(0, 2001, 50))
    for k in range(len(cc)):
        fg.rect(e[k], e[k + 1], 0, cc[k], color=AZUL, op=0.7)
    fg.seg(g.median(), 0, g.median(), 100, color=VERDE, dash=False, w=3).txt(g.median(), 104, f"mediana {g.median():.0f}", color=VERDE, bold=True, dx=-4, align="right")
    fg.seg(g.mean(), 0, g.mean(), 100, color=ROJO, dash=False, w=3).txt(g.mean(), 104, f"media {g.mean():.0f}", color=ROJO, bold=True, dx=4, align="left")
    return F("Media y mediana en una distribución asimétrica", [("", fg,
             "Gasto de los clientes de Tienda Caribe (el último intervalo agrupa a quienes gastan 2 millones o más). Unos pocos clientes grandes llevan la media al doble de la mediana: el cliente típico gasta alrededor de 223.000 pesos al año.")])


def ds_anscombe():
    x = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5])
    sets = {"I": (x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
            "II": (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
            "III": (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
            "IV": (np.array([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8]), [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])}
    figs = []
    for k, (xs, ys) in sets.items():
        fg = Fig("x", "y", (2, 20), (2, 14), title=f"Conjunto {k}", w=145, h=170, x_raw=True)
        fg.line([2, 20], [4, 13], color=ROJO, w=2).scatter(xs, ys, color=AZUL, size=45, op=0.9)
        figs.append(fg)
    return F("El cuarteto de Anscombe", [("", figs,
             "Los cuatro conjuntos tienen la misma media de x (9) y de y (7,5), la misma varianza, la misma correlación (0,82) y la misma recta (y = 3 + 0,5x). Solo la gráfica revela que son completamente distintos.")])


def ds_correlacion_curva():
    rng = np.random.default_rng(2)
    x = rng.uniform(-3, 3, 120)
    y = x ** 2 + rng.normal(0, 0.8, 120)
    r = np.corrcoef(x, y)[0, 1]
    fg = Fig("Temperatura respecto a la ideal", "Consumo", (-3.2, 3.2), (-2, 11), w=620, h=270)
    fg.scatter(x, y, color=AZUL, size=35, op=0.7).txt(0, 10, f"correlación de Pearson = {_co(r)}", bold=True, color=ROJO, size=14)
    return F("Correlación cercana a cero no significa 'no hay relación'", [("", fg,
             "Datos ilustrativos con una relación fuerte en forma de U. La correlación lineal casi no la detecta: por eso siempre se grafica.")])


# =============================================================================
# MÓDULO 10
# =============================================================================
def ds_resample():
    v = _tienda()
    d = v.set_index("fecha")["valor"].resample("D").sum() / 1e6
    m = v.set_index("fecha")["valor"].resample("MS").sum() / 1e6
    a = Fig("Día del año", "Millones por día", (0, 365), (0, 1.6), title="Diaria: 365 puntos con mucho ruido", w=620, h=200, x_raw=True)
    a.line(np.arange(365), d.values, color=GRIS, w=1.2)
    b = FigCat("", "Millones por mes", (0.4, 12.6), (0, 24), title="resample('MS').sum(): 12 puntos", w=620, h=200)
    meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    for k, val in enumerate(m.values):
        b.rect(k + 0.6, k + 1.4, 0, val, color=ROJO if k in (5, 11) else AZUL, op=0.8).txt(k + 1, 0, meses[k], dy=12)
    return F("Cambiar la frecuencia de una serie", [("Datos diarios", a, "Ventas diarias de Tienda Caribe: el patrón queda escondido entre el ruido."),
                                                    ("Datos mensuales", b, "Al sumar por mes aparecen los picos de junio y diciembre (en rojo). Las ventas son un flujo: se suman, no se promedian.")])


def ds_rolling():
    v = _tienda()
    d = v.set_index("fecha")["valor"].resample("D").sum() / 1e6
    fg = Fig("Día del año", "Millones de pesos", (0, 365), (0, 1.6), w=620, h=270, x_raw=True)
    fg.line(np.arange(365), d.values, color=GRIS, w=1)
    fg.line(np.arange(365), d.rolling(7).mean().values, color=ROJO, w=3)
    fg.line(np.arange(365), d.rolling(30).mean().values, color=AZUL, w=3)
    fg.txt(8, 1.52, "— diario", color="#6b7280", bold=True, align="left").txt(8, 1.40, "— promedio móvil de 7 días", color=ROJO, bold=True, align="left").txt(8, 1.28, "— promedio móvil de 30 días", color=AZUL, bold=True, align="left")
    return F("Ventanas móviles", [("", fg,
             "El promedio de 7 días elimina el efecto del día de la semana; el de 30 días muestra la tendencia mensual. Ambos usan solo días pasados, por eso arrancan después.")])


def ds_descomposicion():
    import statsmodels.api as sm
    from statsmodels.tsa.seasonal import seasonal_decompose
    m = sm.datasets.co2.load_pandas().data["co2"].resample("MS").mean().interpolate()
    d = seasonal_decompose(m, model="additive", period=12)
    t = m.index.year + (m.index.month - 1) / 12
    a = Fig("Año", "ppm", (1958, 2002), (310, 375), w=620, h=210, x_raw=True)
    a.line(t, m.values, color=GRIS, w=1.2).line(t, d.trend.values, color=ROJO, w=3).txt(1985, 360, "tendencia (rojo)", color=ROJO, bold=True)
    b = Fig("Mes", "ppm", (1, 12), (-3.6, 3.6), w=620, h=210, x_raw=True)
    s = d.seasonal.groupby(d.seasonal.index.month).mean()
    b.line(np.arange(1, 13), s.values, color=AZUL).scatter(np.arange(1, 13), s.values, color=AZUL, size=50, op=1)
    b.line([1, 12], [0, 0], color=GRIS, w=1)
    b.pt(int(s.values.argmax()) + 1, s.max(), "máximo en mayo", color=AZUL, dx=8).pt(int(s.values.argmin()) + 1, s.min(), "mínimo en octubre", color=AZUL, dx=8, dy=-12)
    r = Fig("Año", "ppm", (1958, 2002), (-1.5, 1.5), w=620, h=180, x_raw=True)
    r.line(t, d.resid.values, color=GRIS, w=1).line([1958, 2002], [0, 0], color=NEGRO, w=1)
    return F("Descomposición de la curva de Keeling", [
        ("Serie y tendencia", a, "CO₂ mensual en Mauna Loa (statsmodels, 1958–2001). La tendencia sube unos 1,3 ppm por año."),
        ("Componente estacional", b, "Lo que se repite cada año: la vegetación del hemisferio norte absorbe CO₂ en verano."),
        ("Residuo", r, "Lo que queda: pequeñas fluctuaciones de menos de 1 ppm, sin patrón evidente.")])


def ds_validacion_temporal():
    body = _t(350, 22, "Validación temporal", 14, NEGRO, True)
    for k in range(4):
        y = 45 + k * 38
        ent = 300 + k * 80
        body += f'<rect x="40" y="{y}" width="{ent - 40}" height="26" fill="#dbeafe" stroke="#2563eb"/>'
        body += f'<rect x="{ent}" y="{y}" width="80" height="26" fill="#fee2e2" stroke="#dc2626"/>'
        body += _t(ent + 40, y + 18, "prueba", 11, "#991b1b", True)
    body += _t(150, 205, "ajustar con el pasado", 12, "#1e3a8a", True) + _t(560, 205, "evaluar en el futuro inmediato", 12, "#991b1b", True)
    body += _arr(40, 225, 670, 225) + _t(355, 245, "tiempo", 12, "#374151")
    return _svgfig("Evaluar un pronóstico sin mirar el futuro", _svg(700, 255, body),
                   "La ventana de ajuste crece y siempre se evalúa en el periodo siguiente. Una partición aleatoria mezclaría futuro y pasado.")


# =============================================================================
# MÓDULO 11
# =============================================================================
def ds_eje_cero():
    vals = {"Bogotá": 48.6, "Barranquilla": 45.1}
    a = FigCat("", "Millones de pesos", (0, 3), (44, 49.5), title="Eje desde 44: Bogotá parece el doble", w=300, h=260)
    b = FigCat("", "Millones de pesos", (0, 3), (0, 55), title="Eje desde cero: diferencia de 8%", w=300, h=260)
    for fg in (a, b):
        for k, (c, v) in enumerate(vals.items()):
            x = 0.9 + k * 1.2
            fg.rect(x - 0.4, x + 0.4, fg.yd[0], v, color=AZUL, op=0.85).txt(x, v, _co(v, 1), dy=-8, bold=True).txt(x, fg.yd[0], c, dy=12, bold=True)
    return F("Las barras empiezan en cero", [("", [a, b],
             "Ventas de 2025 de las dos ciudades principales de Tienda Caribe. En las barras se compara la longitud: si se corta el eje, la diferencia se exagera.")])


def ds_dos_ejes():
    v = _tienda()
    m = v.pivot_table(index=v["fecha"].dt.month, columns="ciudad", values="valor", aggfunc="sum") / 1e6
    a = Fig("Mes", "Bogotá (millones)", (1, 12), (2, 7), title="Dos ejes: el cruce depende de la escala elegida", w=300, h=260, x_raw=True)
    a.line(m.index, m["Bogotá"], color=AZUL).txt(1.3, 6.7, "Bogotá (eje izquierdo)", color=AZUL, bold=True, align="left")
    escala = (m["Cali"] - m["Cali"].min()) / (m["Cali"].max() - m["Cali"].min()) * 4 + 2.5
    a.line(m.index, escala, color=ROJO).txt(1.3, 6.3, "Cali (otro eje, otra escala)", color=ROJO, bold=True, align="left")
    b = Fig("Mes", "Índice (enero = 100)", (1, 12), (60, 240), title="Índice base 100: una sola escala", w=300, h=260, x_raw=True)
    b.line(m.index, 100 * m["Bogotá"] / m["Bogotá"].iloc[0], color=AZUL).line(m.index, 100 * m["Cali"] / m["Cali"].iloc[0], color=ROJO)
    b.txt(1.3, 230, "Bogotá", color=AZUL, bold=True, align="left").txt(1.3, 215, "Cali", color=ROJO, bold=True, align="left")
    b.line([1, 12], [100, 100], color=GRIS, w=1)
    return F("Evitar los dos ejes verticales", [("", [a, b],
             "Ventas mensuales de Tienda Caribe. Con dos ejes, el cruce de las líneas es un artificio de las escalas. Con índices base 100, ambas ciudades se comparan en crecimiento con la misma escala.")])


def ds_small_multiples():
    v = _tienda()
    m = v.pivot_table(index=v["fecha"].dt.month, columns="ciudad", values="valor", aggfunc="sum") / 1e6
    figs = []
    for c in m.sum().sort_values(ascending=False).index:
        fg = Fig("", "", (1, 12), (0, 7), title=c, w=190, h=130, x_raw=True)
        fg.area(m.index, 0, m[c].values, color=AZUL, op=0.25).line(m.index, m[c].values, color=AZUL, w=2)
        figs.append(fg)
    return F("Paneles pequeños con la misma escala", [("Las tres ciudades más grandes", figs[:3], "Ventas mensuales en millones de pesos, eje de 0 a 7 en todos los paneles."),
                                                      ("Las otras tres", figs[3:], "Con la misma escala se ve la diferencia de tamaño y, a la vez, que todas comparten los picos de junio y diciembre.")])


# =============================================================================
# MÓDULO 12
# =============================================================================
def ds_pareto():
    g = _tienda().groupby("cliente_id")["valor"].sum().sort_values(ascending=False)
    acum = (g.cumsum() / g.sum()).values
    x = np.arange(1, len(g) + 1) / len(g)
    fg = Fig("% acumulado de clientes", "% acumulado de ventas", (0, 1), (0, 1.02), w=440, h=360)
    fg.area(x, x, acum, color=AZUL, op=0.12).line(x, acum, color=AZUL).seg(0, 0, 1, 1, color=GRIS)
    i20 = int(0.2 * len(g)) - 1
    fg.guide(0.2, acum[i20], "20%", f"{acum[i20]:.0%}")
    i80 = int(np.searchsorted(acum, 0.8))
    fg.pt(x[i80], 0.8, f"80% de las ventas con {x[i80]:.0%} de los clientes", color=ROJO, dx=10, dy=12)
    return F("La curva de Pareto de los clientes", [("", fg,
             "Clientes de Tienda Caribe ordenados de mayor a menor compra. La concentración es fuerte, pero no llega al 80/20: hay que medirla en cada negocio.")])


def ds_rfm():
    body = _t(350, 20, "Recencia (R) frente a frecuencia (F), puntajes de 1 a 5", 13, NEGRO, True)
    seg = {(5, 5): "Campeones", (5, 4): "Campeones", (4, 5): "Campeones", (4, 4): "Campeones",
           (3, 4): "Leales", (3, 5): "Leales", (2, 4): "En riesgo", (2, 5): "En riesgo", (1, 4): "En riesgo", (1, 5): "En riesgo",
           (2, 3): "En riesgo", (1, 3): "En riesgo", (5, 1): "Nuevos", (5, 2): "Nuevos", (4, 1): "Nuevos", (4, 2): "Nuevos",
           (1, 1): "Perdidos", (1, 2): "Perdidos", (2, 1): "Perdidos", (2, 2): "Perdidos"}
    col = {"Campeones": "#bbf7d0", "Leales": "#bfdbfe", "En riesgo": "#fed7aa", "Nuevos": "#fef08a", "Perdidos": "#fecaca", "Intermedios": "#f3f4f6"}
    for r in range(1, 6):
        for f in range(1, 6):
            s = seg.get((r, f), "Intermedios")
            x, y = 150 + (r - 1) * 90, 40 + (5 - f) * 50
            body += f'<rect x="{x}" y="{y}" width="90" height="50" fill="{col[s]}" stroke="#fff" stroke-width="2"/>'
    for s, (r, f) in {"Campeones": (4.5, 4.5), "Leales": (3, 4.5), "En riesgo": (1.5, 3.7), "Nuevos": (4.5, 1.5), "Perdidos": (1.5, 1.5), "Intermedios": (3, 2.5)}.items():
        body += _t(150 + (r - 0.5) * 90, 40 + (5.5 - f) * 50 + 5, s, 13, NEGRO, True)
    for k in range(1, 6):
        body += _t(150 + (k - 0.5) * 90, 308, str(k), 12, "#374151") + _t(135, 40 + (5.5 - k) * 50 + 4, str(k), 12, "#374151")
    body += _t(375, 330, "R: 5 = compró hace poco", 12, "#374151", True) + _t(70, 170, "F: 5 =", 12, "#374151", True) + _t(70, 186, "compra mucho", 12, "#374151", True)
    return _svgfig("Segmentos RFM", _svg(700, 340, body),
                   "Una versión simplificada del mapa de segmentos. Los clientes 'en riesgo' compraban seguido pero no han vuelto: son la prioridad de una campaña de reactivación.")


def ds_cohortes():
    rng = np.random.default_rng(12)
    n = 9
    fg = FigF("Meses desde la primera compra", "", (-0.5, n - 0.5), (-0.5, n + 0.3), w=560, h=360, hx=True)
    for i in range(n):
        base = 0.42 + 0.02 * i
        for j in range(n - i):
            val = 1.0 if j == 0 else base * (0.88 ** (j - 1)) + rng.normal(0, 0.015)
            fg.rect(j - 0.48, j + 0.48, n - i - 1 - 0.48, n - i - 1 + 0.48, color=AZUL, op=float(max(0.08, val * 0.9)))
            fg.txt(j, n - i - 1, f"{val:.0%}", size=10, color="#fff" if val > 0.55 else NEGRO)
        fg.txt(-0.5, n - i - 1, ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep"][i], align="right", dx=-4, size=11, bold=True)
    for j in range(n):
        fg.txt(j, n - 0.1, str(j), size=11, bold=True)
    return F("Una matriz de retención por cohortes", [("", fg,
             "Ilustrativa. Cada fila es la cohorte de un mes de primera compra; cada celda, el porcentaje que volvió a comprar k meses después. Leyendo la columna del mes 1 de arriba abajo se ve que la retención temprana mejora en las cohortes recientes.")])


def ds_embudo():
    etapas = [("Visitas", 10000), ("Ven producto", 6200), ("Agregan al carrito", 1300), ("Inician pago", 650), ("Compran", 390)]
    fg = FigF("", "", (-5300, 6000), (-0.5, 5), w=620, h=280, hx=True)
    for k, (e, n) in enumerate(etapas):
        y = 4 - k
        fg.rect(-2600 - n / 4, -2600 + n / 4, y - 0.38, y + 0.38, color=AZUL, op=0.3 + 0.15 * k)
        txt = f"{e}: {n:,}".replace(",", ".")
        if k:
            txt += f"  ({n / etapas[k - 1][1]:.0%} de la anterior)"
        fg.txt(300, y, txt, bold=True, color=ROJO if k == 2 else NEGRO, size=12, align="left")
    return F("Un embudo de conversión", [("", fg,
             "Ilustrativo. La mayor pérdida relativa está entre ver un producto y agregarlo al carrito (solo 21% avanza): es el primer candidato para investigar y experimentar.")])


# =============================================================================
# MÓDULO 13
# =============================================================================
def ds_ab_flujo():
    body = (
        _box(260, 15, 180, 46, ["Usuarios que llegan"], "#f3f4f6", "#6b7280", NEGRO, 13)
        + _arr(350, 63, 350, 93) + _circ(350, 115, 22, "#fff", "#111827", "azar", 11)
        + _arr(330, 128, 180, 168) + _arr(370, 128, 520, 168)
        + _box(80, 170, 200, 60, ["Grupo A (control)", "botón actual"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _box(420, 170, 200, 60, ["Grupo B (tratamiento)", "botón nuevo"], "#fee2e2", "#dc2626", "#991b1b", 13)
        + _arr(180, 232, 180, 262) + _arr(520, 232, 520, 262)
        + _box(80, 264, 200, 40, ["conversión 4,06%"], "#fff", "#2563eb", "#1e3a8a", 13)
        + _box(420, 264, 200, 40, ["conversión 4,80%"], "#fff", "#dc2626", "#991b1b", 13)
        + _t(350, 290, "vs.", 14, NEGRO, True)
    )
    return _svgfig("Un experimento A/B", _svg(700, 315, body),
                   "Resultados de la práctica 13.5. El azar hace que los grupos sean comparables en todo; la diferencia en la conversión se puede atribuir al botón.")


def ds_mde_n():
    base = 0.04
    rel = np.linspace(0.05, 0.4, 200)
    z = (1.96 + 0.8416) ** 2
    n = z * (base * (1 - base) + base * (1 + rel) * (1 - base * (1 + rel))) / (base * rel) ** 2
    fg = Fig("Mejora relativa que se quiere detectar", "Usuarios por grupo (miles)", (0.05, 0.4), (0, 160), w=620, h=280)
    fg.line(rel, n / 1000, color=AZUL)
    for r in (0.10, 0.15, 0.25):
        nn = z * (base * (1 - base) + base * (1 + r) * (1 - base * (1 + r))) / (base * r) ** 2
        fg.pt(r, nn / 1000, f"+{int(100 * r)}%: {nn / 1000:,.1f} mil".replace(".", ","), color=ROJO, dx=10)
    return F("El tamaño de muestra según el efecto mínimo detectable", [("", fg,
             "Conversión base de 4%, α = 0,05 y potencia de 80%. Detectar una mejora de 10% (de 4,0% a 4,4%) exige unos 39.500 usuarios por grupo; una de 25%, alrededor de 6.700.")])


def ds_ab_ic():
    nA, nB, pA, pB = 18043, 17957, 0.0406, 0.0480
    x = np.linspace(0.034, 0.055, 300)
    sA, sB = math.sqrt(pA * (1 - pA) / nA), math.sqrt(pB * (1 - pB) / nB)
    fg = Fig("Tasa de conversión", "Densidad", (0.034, 0.055), (0, 300), w=620, h=270)
    fg.area(x, 0, npdf(x, pA, sA), color=AZUL, op=0.25).line(x, npdf(x, pA, sA), "A: 4,06%", color=AZUL, at=60, dx=-6, align="right")
    fg.area(x, 0, npdf(x, pB, sB), color=ROJO, op=0.25).line(x, npdf(x, pB, sB), "B: 4,80%", color=ROJO, at=230, dx=6)
    return F("La incertidumbre de cada grupo", [("", fg,
             "Distribución aproximada de la conversión estimada en cada grupo (práctica 13.5). Casi no se superponen: la diferencia de 0,74 puntos tiene un IC del 95% de +0,32 a +1,17.")])


def ds_peeking():
    rng = np.random.default_rng(31)
    dias = np.arange(1, 31)
    fg = Fig("Día del experimento", "Valor p acumulado", (1, 30), (0, 1), w=620, h=280, x_raw=True)
    fg.rect(1, 30, 0, 0.05, color=ROJO, op=0.15).txt(29.5, 0.025, "p < 0,05", color=ROJO, bold=True, align="right")
    from statistics import NormalDist
    for k, c in enumerate([AZUL, TEAL, NARANJA, MORADO, GRIS]):
        a = rng.random((30, 1200)) < 0.04
        b = rng.random((30, 1200)) < 0.04
        ca, cb = a.sum(1).cumsum(), b.sum(1).cumsum()
        nn = 1200 * dias
        pp = (ca + cb) / (2 * nn)
        zz = (cb - ca) / nn / np.sqrt(pp * (1 - pp) * 2 / nn)
        pv = np.array([2 * (1 - NormalDist().cdf(abs(v))) for v in zz])
        fg.line(dias, pv, color=c, w=2)
    fg.txt(15, 0.95, "Cinco experimentos A/A, sin ningún efecto real", bold=True)
    return F("El peligro de mirar todos los días", [("", fg,
             "El valor p de un experimento sin efecto sube y baja al azar. Si se detiene el experimento la primera vez que entra en la zona roja, se declaran ganadores falsos con mucha más frecuencia que el 5% prometido.")])


# =============================================================================
# MÓDULO 14
# =============================================================================
def ds_texto_pipeline():
    body = (
        _box(15, 30, 200, 60, ["'¡No llegó el pedido", "completo!'"], "#f3f4f6", "#6b7280", NEGRO, 12)
        + _arr(217, 60, 247, 60) + _box(250, 30, 190, 60, ["normalizar", "'no llego el pedido completo'"], "#dbeafe", "#2563eb", "#1e3a8a", 11)
        + _arr(442, 60, 472, 60) + _box(475, 30, 210, 60, ["tokenizar", "[no, llego, el, pedido, completo]"], "#ccfbf1", "#0d9488", "#115e59", 11)
        + _arr(580, 92, 580, 122) + _box(475, 125, 210, 60, ["quitar palabras vacías", "[no, llego, pedido, completo]"], "#dcfce7", "#16a34a", "#14532d", 11)
        + _arr(473, 155, 443, 155) + _box(250, 125, 190, 60, ["contar", "no: 1, llego: 1, …"], "#fef3c7", "#d97706", "#92400e", 11)
        + _arr(248, 155, 218, 155) + _box(15, 125, 200, 60, ["matriz documento-término", "o puntaje de sentimiento"], "#ede9fe", "#7c3aed", "#5b21b6", 11)
        + _t(350, 215, "Ojo: 'no' es una palabra vacía en muchas listas, pero para el sentimiento es clave.", 12, "#991b1b", True)
    )
    return _svgfig("Del texto a números", _svg(700, 230, body),
                   "Cada paso es una decisión que cambia el resultado; conviene revisarlo con ejemplos reales del negocio.")


def ds_negacion():
    body = (
        _t(350, 22, "Léxico con manejo de negaciones", 14, NEGRO, True)
        + "".join(_box(60 + k * 120, 45, 105, 40, [w], "#fff", "#9ca3af", NEGRO, 13) for k, w in enumerate(["no", "fue", "buena", "la", "atención"]))
        + _t(352, 108, "+1", 14, "#16a34a", True) + _arr(310, 120, 310, 150, "#dc2626")
        + _box(220, 152, 180, 40, ["precedida de 'no' → −1"], "#fee2e2", "#dc2626", "#991b1b", 12)
        + _t(350, 225, "'No me gustó': entre 'no' y 'gustó' hay otra palabra; una ventana de 1 no la detecta.", 12, "#374151", True)
    )
    return _svgfig("Negaciones en el análisis de sentimiento", _svg(700, 240, body),
                   "Una regla simple corrige muchos errores, pero no todos. Por eso el clasificador se evalúa contra comentarios leídos por personas.")


# =============================================================================
# MÓDULO 15
# =============================================================================
def ds_estructura():
    lineas = [("proyecto_ventas/", 0, NEGRO, True), ("datos/", 1, NEGRO, True), ("crudos/  · nunca se editan", 2, "#991b1b", False),
              ("procesados/  · Parquet generado por el código", 2, "#1e3a8a", False), ("notebooks/  · exploración", 1, "#374151", False),
              ("src/  · funciones reutilizables (.py)", 1, "#14532d", False), ("informes/  · gráficas, Excel, PDF", 1, "#374151", False),
              ("requirements.txt  · bibliotecas y versiones", 1, "#374151", False), ("README.md  · qué es y cómo se ejecuta", 1, "#374151", False),
              (".gitignore  · excluye datos personales y claves", 1, "#92400e", False)]
    body = ""
    for k, (t, nivel, c, b) in enumerate(lineas):
        y = 30 + k * 26
        x = 60 + nivel * 34
        if nivel:
            body += f'<line x1="{x - 22}" y1="{y - 5}" x2="{x - 6}" y2="{y - 5}" stroke="#9ca3af"/>'
        body += _t(x, y, ("📁 " if t.endswith("/") or "/  " in t else "📄 ") + t, 13, c, b, "start")
    body += '<line x1="72" y1="33" x2="72" y2="264" stroke="#9ca3af"/>' + '<line x1="106" y1="59" x2="106" y2="103" stroke="#9ca3af"/>'
    return _svgfig("Estructura de un proyecto reproducible", _svg(700, 290, body),
                   "Separar datos crudos, procesados, código y resultados permite regenerar todo desde el principio con un solo comando.")


def ds_etl():
    body = (
        _box(20, 50, 150, 80, ["Extraer", "archivos, SQL, API"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _arr(172, 90, 210, 90)
        + _box(212, 30, 270, 120, ["Transformar", "validar → limpiar → integrar", "→ calcular → agregar", "(funciones encadenadas con pipe)"], "#dcfce7", "#16a34a", "#14532d", 12)
        + _arr(484, 90, 522, 90)
        + _box(524, 50, 160, 80, ["Cargar", "Parquet, base, Excel"], "#fef3c7", "#d97706", "#92400e", 13)
        + _box(212, 175, 270, 40, ["registro (logging) y alertas si la validación falla"], "#fee2e2", "#dc2626", "#991b1b", 12)
        + _arr(347, 152, 347, 173, "#dc2626")
    )
    return _svgfig("Una tubería ETL", _svg(700, 230, body),
                   "El mismo proceso corre cada mes sin intervención. Si los datos llegan mal, la validación lo detiene antes de publicar.")


def ds_memoria():
    fg = FigCat("", "Memoria (MB)", (0, 2.4), (0, 21), w=620, h=260)
    for x, v, c, t in [(0.6, 18.7, ROJO, "tipos por defecto"), (1.7, 5.1, VERDE, "category + enteros pequeños")]:
        fg.rect(x - 0.35, x + 0.35, 0, v, color=c, op=0.8).txt(x, v, f"{_co(v, 1)} MB", dy=-8, bold=True).txt(x, 0, t, dy=12, bold=True)
    return F("Optimizar los tipos de datos", [("", fg,
             "300.000 filas de ventas (práctica 15.5). Convertir los identificadores y el canal a category y la cantidad a int8 deja la tabla en 27% de su tamaño.")])


# =============================================================================
# MÓDULO 16
# =============================================================================
def ds_minto():
    body = (
        '<polygon points="350,20 470,120 230,120" fill="#1e3a8a"/>'
        + _t(350, 85, "Recomendación", 14, "#fff", True) + _t(350, 103, "en una frase", 11, "#e0e7ff")
        + '<polygon points="230,125 470,125 560,215 140,215" fill="#93c5fd"/>'
        + _t(350, 165, "3 o 4 argumentos de apoyo", 14, "#1e3a8a", True) + _t(350, 185, "(por qué)", 12, "#1e3a8a")
        + '<polygon points="140,220 560,220 650,310 50,310" fill="#dbeafe"/>'
        + _t(350, 260, "Evidencia: datos, gráficas, tablas", 14, "#1e3a8a", True) + _t(350, 280, "(cómo lo sabemos)", 12, "#1e3a8a")
        + _t(600, 60, "el lector ocupado", 12, "#374151", True) + _t(600, 76, "se detiene aquí", 12, "#374151")
        + _arr(545, 80, 455, 95, "#6b7280")
    )
    return _svgfig("La pirámide de Minto", _svg(700, 320, body),
                   "Empezar por la conclusión respeta el tiempo de quien decide; la evidencia queda disponible para quien quiera verificarla.")


def ds_tarjeta_kpi():
    def tarjeta(x, titulo, valor, var, color, puntos):
        out = f'<rect x="{x}" y="20" width="210" height="140" rx="12" fill="#fff" stroke="#e5e7eb" stroke-width="2"/>'
        out += _t(x + 16, 46, titulo, 12, "#6b7280", True, "start") + _t(x + 16, 86, valor, 26, NEGRO, True, "start")
        out += _t(x + 16, 112, var, 13, color, True, "start") + _t(x + 16, 130, "frente a noviembre", 11, "#6b7280", False, "start")
        pts = " ".join(f"{x + 120 + k * 7},{150 - p}" for k, p in enumerate(puntos))
        return out + f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.5"/>'
    body = (tarjeta(15, "VENTAS DE DICIEMBRE", "$21,5 M", "▲ +57,9%", "#16a34a", [10, 9, 12, 11, 13, 22, 14, 13, 13, 14, 12, 30])
            + tarjeta(245, "CLIENTES ACTIVOS", "240", "▲ +18,2%", "#16a34a", [15, 14, 16, 15, 16, 20, 17, 16, 17, 17, 16, 24])
            + tarjeta(475, "TICKET MEDIO", "$28.347", "▼ −0,3%", "#dc2626", [18, 18, 17, 18, 18, 18, 17, 18, 18, 18, 18, 18]))
    return _svgfig("Tarjetas de indicador", _svg(700, 175, body),
                   "Cada tarjeta muestra el valor, la comparación y una pequeña tendencia. Cifras de diciembre de 2025 de Tienda Caribe (práctica 16.5).")


def ds_k_anonimato():
    a = FigCat("", "Grupos", (0, 4.4), (0, 330), title="Grupos de menos de 5 personas", w=620, h=260)
    datos = [("Edad exacta", 315), ("Rangos de 10 años", 42), ("Rangos de 20 años", 2), ("20 años + supresión", 0)]
    for k, (t, v) in enumerate(datos):
        x = 0.6 + k * 1.05
        a.rect(x - 0.35, x + 0.35, 0, max(v, 0.5), color=ROJO if v else VERDE, op=0.8).txt(x, v, str(v), dy=-8, bold=True).txt(x, 0, t, dy=12, bold=True)
    return F("Generalizar hasta lograr k-anonimato", [("", a,
             "400 clientes con edad, sexo y ciudad (práctica 16.5). Con la edad exacta casi todos son únicos; con rangos de 20 años solo quedan 2 grupos pequeños (6 personas), y al suprimirlos se logra k = 5.")])


FIGURAS_DS = {k: v for k, v in dict(globals()).items()
              if k.startswith("ds_") and callable(v) and getattr(v, "__module__", "") == __name__}
FIGURAS.update(FIGURAS_DS)
