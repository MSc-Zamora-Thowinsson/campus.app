"""Figuras didácticas del curso de Visualización de Datos."""
import functools

import numpy as np

from figuras import Fig, F, FIGURAS, AZUL, ROJO, VERDE, NARANJA, MORADO, GRIS, NEGRO
from figuras_est import FigCat
from figuras_bio import FigF
from figuras_ia import _svg, _box, _arr, _svgfig
from figuras_xl import _tx, _rect, _hoja, _co, _tienda, _flecha_curva, AZUL_CL, VERDE_CL, ROJO_CL, NARANJA_CL, AMARILLO, GRIS_CAB

G = "#9ca3af"


@functools.lru_cache(maxsize=1)
def _wage():
    import wooldridge
    return wooldridge.data("wage1")[["wage", "female", "educ"]]


@functools.lru_cache(maxsize=1)
def _co2():
    import statsmodels.api as sm
    return sm.datasets.co2.load_pandas().data["co2"].resample("MS").mean().interpolate()


def _hex(rgb):
    return "#%02x%02x%02x" % tuple(int(max(0, min(1, c)) * 255) for c in rgb[:3])


# =============================================================================
# Módulo 1
# =============================================================================
def vz_anscombe():
    from content.visualizacion._datos import ANSCOMBE
    ns = {}
    exec(ANSCOMBE, ns)
    a = ns["anscombe"]
    figs = []
    for nombre, g in a.groupby("conjunto"):
        fg = FigF("x", "y", (2, 20), (2, 14), title=f"Conjunto {nombre}", w=300, h=230)
        fg.scatter(g["x"], g["y"], size=45, op=0.85)
        fg.f(lambda x: 3 + 0.5 * x, 2, 20, color=ROJO)
        figs.append(fg)
    return F("El cuarteto de Anscombe", [("Mismas estadísticas", figs[:2], "Los conjuntos I y II: media 7,50, correlación 0,816 y recta ŷ = 3 + 0,5x en ambos. El I es lineal; el II, una curva."),
                                          ("Cuatro historias", figs[2:], "En el III un atípico mueve la recta; en el IV, un único punto crea toda la relación. Las cuatro tablas de resúmenes son iguales.")])


def vz_linea_tiempo():
    hitos = [(1786, "Playfair", "líneas y barras"), (1854, "Snow", "mapa del cólera"), (1858, "Nightingale", "área polar"),
             (1869, "Minard", "campaña de Rusia"), (1977, "Tukey", "análisis exploratorio"), (1983, "Tufte", "tinta de datos"),
             (1984, "Cleveland y McGill", "percepción"), (1999, "Wilkinson", "gramática de gráficos")]
    b = '<line x1="30" y1="120" x2="680" y2="120" stroke="#374151" stroke-width="2"/>'
    for k, (anio, quien, que) in enumerate(hitos):
        x = 50 + k * 85
        arriba = k % 2 == 0
        y = 60 if arriba else 165
        b += f'<circle cx="{x}" cy="120" r="7" fill="{AZUL}"/><line x1="{x}" y1="{127 if not arriba else 113}" x2="{x}" y2="{150 if not arriba else 88}" stroke="#9ca3af"/>'
        b += _tx(x, y, anio, 13, AZUL, True) + _tx(x, y + 17, quien, 11, NEGRO, True) + _tx(x, y + 32, que, 10, "#4b5563")
    return _svgfig("Más de dos siglos de visualización", _svg(710, 215, b), "")


def vz_flujo():
    pasos = [("Pregunta", AZUL_CL, AZUL), ("Datos", AZUL_CL, AZUL), ("Exploración", AMARILLO, "#ca8a04"),
             ("Selección", AMARILLO, "#ca8a04"), ("Diseño", VERDE_CL, VERDE), ("Revisión", VERDE_CL, VERDE)]
    b = ""
    for k, (t, c, s) in enumerate(pasos):
        x = 15 + k * 115
        b += _box(x, 50, 100, 54, [t], c, s, NEGRO, 13)
        if k < 5:
            b += _arr(x + 102, 77, x + 113, 77)
    b += _flecha_curva(640, 108, 70, 108, GRIS, curva=55) + _tx(355, 175, "si no se entiende, se vuelve a empezar", 11, "#6b7280")
    return _svgfig("Del dato al gráfico", _svg(710, 190, b), "")


# =============================================================================
# Módulo 2
# =============================================================================
def vz_preatentivo():
    rng = np.random.default_rng(4)
    b = _tx(170, 20, "Encuentre el punto distinto", 13, NEGRO, True)
    pts = rng.uniform(0, 1, (60, 2))
    for k, (x, y) in enumerate(pts):
        b += f'<circle cx="{25 + x * 290:.0f}" cy="{35 + y * 170:.0f}" r="6" fill="{ROJO if k == 17 else G}"/>'
    b += _tx(540, 20, "Encuentre el 7", 13, NEGRO, True)
    nums = rng.integers(1, 10, 60)
    nums[nums == 7] = 4
    nums[23] = 7
    for k, n in enumerate(nums):
        b += _tx(400 + (k % 10) * 28, 50 + (k // 10) * 28, n, 14, "#374151")
    b += _tx(170, 230, "Color: instantáneo", 12, VERDE, True) + _tx(540, 230, "Número: hay que leer uno por uno", 12, ROJO, True)
    return _svgfig("Los atributos preatentivos", _svg(710, 245, b), "El color de resalte funciona porque es escaso: si todo tiene color, nada resalta.")


def vz_cleveland():
    niv = [("Posición en escala común", 1.0), ("Posición en escalas no alineadas", 0.86), ("Longitud", 0.74), ("Ángulo y pendiente", 0.6),
           ("Área", 0.44), ("Volumen y curvatura", 0.3), ("Sombreado y saturación", 0.18)]
    b = _tx(20, 22, "Más precisa", 12, VERDE, True, "start") + _tx(20, 300, "Menos precisa", 12, ROJO, True, "start")
    for k, (t, p) in enumerate(niv):
        y = 35 + k * 37
        b += _rect(250, y, 420 * p, 26, AZUL if k < 2 else ("#93c5fd" if k < 4 else "#d1d5db"), "none", 0, 4)
        b += _tx(240, y + 18, t, 12, NEGRO, k < 2, "end")
    return _svgfig("La jerarquía de Cleveland y McGill (1984)", _svg(700, 310, b),
                   "Orden de precisión al comparar cantidades. Las barras indican el orden, no una medida exacta del error.")


def vz_gestalt():
    b = ""
    titulos = ["Proximidad", "Similitud", "Encierro", "Conexión"]
    for k, t in enumerate(titulos):
        x0 = 15 + k * 175
        b += _tx(x0 + 80, 20, t, 13, NEGRO, True)
        for i in range(4):
            for j in range(4):
                cx = x0 + 25 + j * 32 + (25 if t == "Proximidad" and j >= 2 else 0)
                cy = 45 + i * 32
                col = AZUL if (t == "Similitud" and j % 2 == 0) else G
                b += f'<circle cx="{cx}" cy="{cy}" r="9" fill="{col}"/>'
        if t == "Encierro":
            b += _rect(x0 + 8, 30, 80, 125, "none", ROJO, 2, 8)
        if t == "Conexión":
            b += f'<line x1="{x0 + 25}" y1="45" x2="{x0 + 121}" y2="141" stroke="{ROJO}" stroke-width="3"/>'
    b += _tx(355, 185, "En los cuatro paneles hay la misma cuadrícula de puntos: el espacio, el color, un borde o una línea crean los grupos", 11, "#4b5563")
    return _svgfig("Cómo agrupa el cerebro", _svg(710, 200, b), "")


def vz_tinta():
    v = _tienda()
    c = v.groupby("ciudad")["valor"].sum()
    a = FigCat("", "Ventas (pesos)", (0.3, 6.7), (0, 55e6), title="Por defecto", w=320, h=280)
    for k, (ciu, x) in enumerate(sorted(c.items()), start=1):
        a.rect(k - 0.4, k + 0.4, 0, x, color=["#2563eb", "#f97316", "#16a34a", "#dc2626", "#7c3aed", "#0d9488"][k - 1], op=0.9).txt(k, 0, ciu[:5], dy=12, size=10)
    o = c.sort_values()
    b = FigF("", "", (0, 70), (0.4, 6.6), title="Bogotá lidera las ventas", w=320, h=280, hx=True, hy=True)
    for k, (ciu, x) in enumerate(o.items(), start=1):
        b.rect(0, x / 1e6, k - 0.35, k + 0.35, color=AZUL if ciu == "Bogotá" else G, op=0.9).txt(x / 1e6, k, f"{ciu} {_co(x / 1e6, 1)} M", align="left", dx=4, size=11, bold=ciu == "Bogotá")
    return F("Quitar para que se vea", [("", [a, b], "Mismos datos. A la derecha: sin eje, sin colores al azar, ordenado, etiquetado y con un título que dice la conclusión.")])


# =============================================================================
# Módulo 3
# =============================================================================
def vz_largo_ancho():
    g1, _ = _hoja(20, 40, [["mes", "Web", "Tienda", "WhatsApp"], ["Ene", "3,6", "6,9", "1,7"], ["Feb", "3,3", "6,4", "1,8"], ["Mar", "3,9", "7,1", "2,0"]], [60, 60, 70, 80], negrita=(0,))
    filas = [["mes", "canal", "ventas"], ["Ene", "Web", "3,6"], ["Ene", "Tienda", "6,9"], ["Ene", "WhatsApp", "1,7"], ["Feb", "Web", "3,3"], ["Feb", "Tienda", "6,4"], ["…", "…", "…"]]
    g2, _ = _hoja(440, 20, filas, [60, 90, 70], hl={(i, 1): AZUL_CL for i in range(1, 6)}, negrita=(0,))
    b = _tx(160, 25, "Formato ancho", 13, NEGRO, True) + g1 + _tx(560, 14, "Formato largo (tidy)", 13, NEGRO, True) + g2
    b += _arr(325, 95, 430, 95) + _tx(378, 85, "melt", 12, VERDE, True, "middle", True) + _tx(378, 120, "pivot_longer", 11, VERDE, False, "middle", True)
    b += _tx(175, 150, "«canal» es una variable: en formato", 11, AZUL) + _tx(175, 166, "largo se asigna al color con una instrucción", 11, AZUL)
    return _svgfig("De ancho a largo", _svg(720, 215, b), "Ventas en millones de pesos (ilustrativo).")


def vz_alternativas_barras():
    v = _tienda()
    c = (v.groupby("ciudad")["valor"].sum() / 1e6).sort_values()
    s = v.assign(sem=np.where(v["mes"] <= 6, "S1", "S2")).pivot_table(index="ciudad", columns="sem", values="valor", aggfunc="sum") / 1e6
    s = s.loc[c.index]
    a = FigF("", "", (0, 55), (0.4, 6.6), title="Puntos (dot plot)", w=220, h=260, hy=True)
    b = FigF("", "", (0, 55), (0.4, 6.6), title="Lollipop", w=220, h=260, hy=True)
    d = FigF("", "", (0, 30), (0.4, 6.6), title="Dumbbell: semestre 1 → 2", w=220, h=260, hy=True)
    for k, (ciu, x) in enumerate(c.items(), start=1):
        a.pt(x, k, color=AZUL, size=70).txt(0, k, ciu, align="left", size=10, dy=-10)
        b.seg(0, k, x, k, color=AZUL, dash=False, w=2).pt(x, k, color=AZUL, size=70).txt(0, k, ciu, align="left", size=10, dy=-10)
        d.seg(s.loc[ciu, "S1"], k, s.loc[ciu, "S2"], k, color=G, dash=False, w=3).pt(s.loc[ciu, "S1"], k, color=G, size=60).pt(s.loc[ciu, "S2"], k, color=AZUL, size=60)
        d.txt(0, k, ciu, align="left", size=10, dy=-10)
    return F("Alternativas a las barras", [("", [a, b, d], "Ventas por ciudad en millones. El dumbbell muestra el primer semestre (gris) y el segundo (azul): la longitud del segmento es el cambio.")])


def vz_circular_vs_barras():
    v = _tienda()
    c = v.groupby("categoria")["valor"].sum().sort_values(ascending=False)
    p = (c / c.sum()).values
    cols = ["#2563eb", "#f97316", "#16a34a", "#dc2626", "#7c3aed"]
    b = ""
    ang = -np.pi / 2
    cx, cy, r = 150, 158, 95
    for k, frac in enumerate(p):
        a2 = ang + 2 * np.pi * frac
        x1, y1, x2, y2 = cx + r * np.cos(ang), cy + r * np.sin(ang), cx + r * np.cos(a2), cy + r * np.sin(a2)
        large = 1 if frac > 0.5 else 0
        b += f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {large},1 {x2:.1f},{y2:.1f} z" fill="{cols[k]}" stroke="white" stroke-width="2"/>'
        am = (ang + a2) / 2
        b += _tx(cx + 1.25 * r * np.cos(am), cy + 1.25 * r * np.sin(am) + 4, c.index[k], 11, NEGRO)
        ang = a2
    b += _tx(150, 18, "¿Bebidas o lácteos: cuál es mayor?", 12, NEGRO, True)
    o = c.sort_values()
    for k, (cat, x) in enumerate(o.items()):
        y = 60 + k * 38
        w = 210 * x / c.max()
        b += _rect(440, y, w, 26, AZUL if k == len(o) - 1 else G, "none", 0, 3) + _tx(430, y + 18, cat, 12, NEGRO, False, "end")
        b += _tx(445 + w, y + 18, f"{_co(100 * x / c.sum(), 1)}%", 11, NEGRO, False, "start")
    b += _tx(560, 18, "Barras ordenadas: la respuesta es inmediata", 12, NEGRO, True)
    return _svgfig("Circular frente a barras", _svg(720, 290, b), "Participación de cada categoría en las ventas de Tienda Caribe.")


# =============================================================================
# Módulo 4
# =============================================================================
def vz_paletas():
    import matplotlib.cm as cm
    filas = [("Arcoíris (jet): no uniforme", "jet"), ("viridis: uniforme y apta para daltonismo", "viridis"),
             ("Secuencial (Blues)", "Blues"), ("Divergente (RdBu)", "RdBu")]
    b = ""
    for k, (t, nombre) in enumerate(filas):
        y = 25 + k * 58
        cmap = cm.get_cmap(nombre) if hasattr(cm, "get_cmap") else __import__("matplotlib").colormaps[nombre]
        for i in range(60):
            b += _rect(260 + i * 7, y, 7, 30, _hex(cmap(i / 59)), "none")
        b += _tx(250, y + 20, t, 12, NEGRO, k == 1, "end")
    okabe = ["#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7", "#000000"]
    y = 25 + 4 * 58
    for i, c in enumerate(okabe):
        b += _rect(260 + i * 52, y, 48, 30, c, "none", 0, 3)
    b += _tx(250, y + 20, "Cualitativa Okabe-Ito", 12, NEGRO, False, "end")
    return _svgfig("Tipos de paletas", _svg(700, 305, b), "En jet, el amarillo y el cian crean bordes que no existen en los datos; viridis aumenta de luminosidad de forma pareja.")


def vz_daltonismo():
    M = np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]])

    def lin(c):
        return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)

    def delin(c):
        return np.where(c <= 0.0031308, 12.92 * c, 1.055 * np.clip(c, 0, None) ** (1 / 2.4) - 0.055)

    def sim(hexa):
        rgb = np.array([int(hexa[i:i + 2], 16) for i in (1, 3, 5)]) / 255
        return _hex(np.clip(delin(M @ lin(rgb)), 0, 1))

    pares = [("Rojo y verde", "#dc2626", "#16a34a"), ("Azul y naranja", "#2563eb", "#f97316")]
    b = _tx(240, 22, "Visión típica", 13, NEGRO, True) + _tx(520, 22, "Simulación de deuteranopia", 13, NEGRO, True)
    for k, (t, c1, c2) in enumerate(pares):
        y = 45 + k * 95
        b += _tx(110, y + 40, t, 12, NEGRO, True, "end")
        for j, (a, bb) in enumerate([(c1, c2), (sim(c1), sim(c2))]):
            x = 160 + j * 280
            b += _rect(x, y, 110, 70, a, "none", 0, 6) + _rect(x + 120, y, 110, 70, bb, "none", 0, 6)
    b += _tx(355, 250, "Con deuteranopia, el rojo y el verde se parecen mucho; el azul y el naranja siguen distinguiéndose", 11, "#4b5563")
    return _svgfig("Diseñar para el daltonismo", _svg(710, 265, b), "Simulación aproximada con la matriz de Machado, Oliveira y Fernandes (2009).")


def vz_resalte():
    v = _tienda()
    t = v.pivot_table(index="mes", columns="ciudad", values="valor", aggfunc="sum") / 1e6
    cols = ["#2563eb", "#f97316", "#16a34a", "#dc2626", "#7c3aed", "#0d9488"]
    a = Fig("Mes", "Millones", (1, 12), (0, 7), title="Seis colores compiten", w=330, h=270)
    for c, col in zip(t.columns, cols):
        a.line(t.index, t[c], color=col, w=2)
    b = Fig("Mes", "Millones", (1, 13.8), (0, 7), title="Gris + resalte", w=330, h=270)
    for c in t.columns:
        b.line(t.index, t[c], color=AZUL if c == "Bogotá" else "#d1d5db", w=3 if c == "Bogotá" else 1.5)
    b.txt(12.2, t["Bogotá"].iloc[-1], "Bogotá", color=AZUL, bold=True, align="left")
    return F("La estrategia gris + resalte", [("", [a, b], "Ventas mensuales por ciudad. A la izquierda hay que buscar en la leyenda; a la derecha el mensaje se ve de inmediato.")])


# =============================================================================
# Módulo 5
# =============================================================================
def vz_anatomia():
    b = _rect(160, 40, 400, 220, "#fff", "#9ca3af", 1)
    xs = [180, 230, 280, 330, 380, 430, 480, 530]
    ys = [210, 190, 200, 170, 160, 150, 120, 80]
    for y in (80, 130, 180, 230):
        b += f'<line x1="160" y1="{y}" x2="560" y2="{y}" stroke="#e5e7eb"/>'
    b += '<polyline points="' + " ".join(f"{x},{y}" for x, y in zip(xs, ys)) + f'" fill="none" stroke="{AZUL}" stroke-width="3"/>'
    b += _tx(360, 30, "Ventas mensuales", 14, NEGRO, True)
    b += _tx(360, 285, "Mes", 12, "#4b5563") + f'<text x="135" y="150" transform="rotate(-90 135 150)" text-anchor="middle" font-size="12" fill="#4b5563">Millones</text>'
    b += _tx(530, 70, "Pico", 11, AZUL, True)
    notas = [(620, 32, "Título · set_title"), (620, 82, "Anotación · annotate"), (620, 132, "Cuadrícula · grid"), (620, 182, "Línea · plot"),
             (620, 262, "Bordes · spines"), (80, 40, "Figura · Figure"), (80, 290, "Etiqueta · set_xlabel")]
    for x, y, t in notas:
        b += f'<rect x="{x - 64}" y="{y - 13}" width="128" height="19" rx="9" fill="#fef3c7" stroke="#d97706"/>' + _tx(x, y + 1, t, 10.5, "#92400e", True)
    b += _rect(10, 10, 690, 300, "none", "#d97706", 1.5, 8)
    return _svgfig("Anatomía de un gráfico en matplotlib", _svg(710, 320, b), "La figura (Figure) contiene los ejes (Axes); cada elemento tiene su método.")


def vz_anotaciones():
    v = _tienda()
    m = v.groupby("mes")["valor"].sum() / 1e6
    fg = Fig("Mes", "Millones", (0.5, 12.5), (0, 25), w=620, h=300)
    fg.rect(5.5, 6.5, 0, 25, color=AZUL, op=0.08).txt(6, 23.5, "temporada de mitad de año", size=10, color=AZUL)
    fg.line(m.index, m.values, color=GRIS, w=2).scatter(m.index, m.values, color=GRIS, size=30, op=0.9)
    fg.seg(0.5, m.mean(), 12.5, m.mean(), color="#6b7280", dash=True, w=1.5).txt(1.2, m.mean(), f"promedio {_co(m.mean(), 1)} M", align="left", dy=-10, size=10, color="#6b7280")
    fg.pt(12, m[12], f"Diciembre: {_co(m[12], 1)} M", color=AZUL, dx=-150, dy=-12)
    return F("Tres tipos de anotación", [("", fg, "Un periodo sombreado, una línea de referencia y una etiqueta junto al dato: el lector sabe qué mirar y por qué.")])


# =============================================================================
# Módulo 6
# =============================================================================
def vz_bins():
    w = _wage()["wage"].values
    figs = []
    for k, t in [(5, "5 intervalos"), (28, "28 (Freedman–Diaconis)"), (120, "120 intervalos")]:
        h, e = np.histogram(w, bins=k)
        fg = FigF("Dólares por hora", "", (0, 26), (0, h.max() * 1.1), title=t, w=220, h=220, hy=True)
        for i in range(len(h)):
            fg.rect(e[i], e[i + 1], 0, h[i], color=AZUL, op=0.75)
        figs.append(fg)
    return F("El ancho del intervalo cambia la historia", [("", figs, "Salario por hora en wage1. Con pocos intervalos se pierde la forma; con demasiados aparece ruido.")])


def vz_boxplot():
    b = '<line x1="80" y1="120" x2="640" y2="120" stroke="#e5e7eb"/>'
    q = {"min": 120, "q1": 250, "med": 320, "q3": 420, "max": 560}
    b += f'<line x1="{q["min"]}" y1="120" x2="{q["q1"]}" y2="120" stroke="{NEGRO}" stroke-width="2"/><line x1="{q["q3"]}" y1="120" x2="{q["max"]}" y2="120" stroke="{NEGRO}" stroke-width="2"/>'
    b += _rect(q["q1"], 85, q["q3"] - q["q1"], 70, AZUL_CL, AZUL, 2) + f'<line x1="{q["med"]}" y1="85" x2="{q["med"]}" y2="155" stroke="{ROJO}" stroke-width="3"/>'
    b += f'<line x1="{q["min"]}" y1="105" x2="{q["min"]}" y2="135" stroke="{NEGRO}" stroke-width="2"/><line x1="{q["max"]}" y1="105" x2="{q["max"]}" y2="135" stroke="{NEGRO}" stroke-width="2"/>'
    for x in (610, 635):
        b += f'<circle cx="{x}" cy="120" r="6" fill="none" stroke="{NEGRO}" stroke-width="2"/>'
    notas = [(q["q1"], 60, "Q1 (percentil 25)"), (q["med"], 180, "Mediana"), (q["q3"], 60, "Q3 (percentil 75)"),
             (q["min"] + 60, 180, "Bigote: hasta 1,5 × RIC"), (622, 180, "Atípicos"), ((q["q1"] + q["q3"]) / 2, 40, "Caja = 50% central (RIC)")]
    for x, y, t in notas:
        b += _tx(x, y, t, 11, NEGRO, True)
    return _svgfig("Cómo leer un diagrama de caja", _svg(710, 200, b), "")


def vz_bimodal():
    rng = np.random.default_rng(7)
    a = rng.normal(50, 12, 400)
    b = np.r_[rng.normal(35, 4, 200), rng.normal(65, 4, 200)]
    figs = []
    for d, t in [(a, "Un pico"), (b, "Dos picos")]:
        h, e = np.histogram(d, bins=np.arange(0, 101, 4))
        fg = FigF("", "", (0, 100), (0, 70), title=f"{t}: Q1 {np.percentile(d, 25):.0f}, mediana {np.median(d):.0f}, Q3 {np.percentile(d, 75):.0f}", w=320, h=230, hy=True)
        for i in range(len(h)):
            fg.rect(e[i], e[i + 1], 0, h[i], color=AZUL, op=0.7)
        figs.append(fg)
    return F("Una caja puede esconder la forma", [("", figs, "Dos distribuciones con cuartiles parecidos: sus cajas se verían casi iguales, pero una tiene dos grupos.")])


def vz_ecdf():
    w = _wage()
    fg = Fig("Dólares por hora", "Proporción acumulada", (0, 25), (0, 1.02), w=600, h=300)
    for f, c, n in [(0, "#1e3a8a", "Hombres"), (1, NARANJA, "Mujeres")]:
        x = np.sort(w.loc[w.female == f, "wage"].values)
        y = np.arange(1, len(x) + 1) / len(x)
        fg.line(x, y, color=c, label=n, w=2.5, at=int(len(x) * 0.93), dx=8)
    med_h = w.loc[w.female == 0, "wage"].median()
    fg.seg(med_h, 0, med_h, 1, color=GRIS, dash=True).txt(med_h, 0.05, f"mediana de los hombres: {_co(med_h, 2)}", align="left", dx=6, size=10)
    return F("La ECDF: leer percentiles directamente", [("", fg, "La curva de las mujeres va a la izquierda: a la mediana de los hombres ya se acumula el 78% de ellas.")])


def vz_log():
    import wooldridge
    p = wooldridge.data("hprice1")["price"].values
    w = _wage()["wage"].values
    h, e = np.histogram(w, bins=30)
    a = FigF("Dólares por hora", "", (0, 26), (0, h.max() * 1.1), title="Escala lineal: todo apretado a la izquierda", w=320, h=240, hy=True)
    for i in range(len(h)):
        a.rect(e[i], e[i + 1], 0, h[i], color=AZUL, op=0.75)
    lw = np.log10(w)
    h2, e2 = np.histogram(lw, bins=30)
    b = FigF("log10(dólares por hora)", "", (-0.3, 1.5), (0, h2.max() * 1.1), title="Escala logarítmica: casi simétrico", w=320, h=240, hy=True)
    for i in range(len(h2)):
        b.rect(e2[i], e2[i + 1], 0, h2[i], color=VERDE, op=0.75)
    return F("Datos sesgados y escala logarítmica", [("", [a, b], "Salario por hora en wage1. En escala log, 1 a 10 dólares ocupa lo mismo que 10 a 100.")])


# =============================================================================
# Módulo 7
# =============================================================================
def vz_burbujas():
    b = _tx(175, 22, "Radio proporcional al valor (mal)", 12, ROJO, True) + _tx(525, 22, "Área proporcional al valor (bien)", 12, VERDE, True)
    for k, val in enumerate([1, 2, 4]):
        x = 60 + k * 110
        r = 18 * val
        b += f'<circle cx="{x + r * 0.2}" cy="{170 - r}" r="{r}" fill="#fca5a5" stroke="{ROJO}"/>' + _tx(x, 205, f"valor {val}", 11, NEGRO)
        r2 = 18 * np.sqrt(val)
        x2 = 420 + k * 95
        b += f'<circle cx="{x2}" cy="{170 - r2}" r="{r2:.1f}" fill="#86efac" stroke="{VERDE}"/>' + _tx(x2, 205, f"valor {val}", 11, NEGRO)
    b += _tx(175, 230, "el 4 se ve 16 veces mayor que el 1", 11, ROJO) + _tx(525, 230, "el 4 se ve 4 veces mayor: correcto", 11, VERDE)
    return _svgfig("El tamaño de las burbujas", _svg(710, 245, b), "En matplotlib, el parámetro s de scatter ya es el área.")


def vz_sobreploteo():
    w = _wage()
    rng = np.random.default_rng(1)
    a = Fig("Años de educación", "Dólares por hora", (0, 19), (0, 26), title="Sin ajustar: puntos superpuestos", w=320, h=260)
    a.scatter(w["educ"], w["wage"], size=20, op=0.9)
    b = Fig("Años de educación", "Dólares por hora", (0, 19), (0, 26), title="Jitter + transparencia + media", w=320, h=260)
    b.scatter(w["educ"] + rng.uniform(-0.3, 0.3, len(w)), w["wage"], size=12, op=0.25)
    m = w.groupby("educ")["wage"].mean()
    b.line(m.index, m.values, color=ROJO, w=2.5)
    return F("Sobreploteo", [("", [a, b], "526 trabajadores en wage1: la educación solo toma valores enteros, así que muchos puntos caen exactamente en el mismo lugar.")])


def vz_simpson():
    rng = np.random.default_rng(3)
    a = Fig("x", "y", (0, 10), (0, 12), title="Todos juntos: relación positiva", w=320, h=260)
    b = Fig("x", "y", (0, 10), (0, 12), title="Por grupo: relación negativa", w=320, h=260)
    xs_all, ys_all = [], []
    for k, (c, col) in enumerate([(2, AZUL), (5, NARANJA), (8, VERDE)]):
        x = rng.uniform(c - 1.5, c + 1.5, 30)
        y = 2 + 1.2 * c - 0.8 * (x - c) + rng.normal(0, 0.4, 30)
        xs_all += list(x)
        ys_all += list(y)
        a.scatter(x, y, color=GRIS, size=20, op=0.7)
        b.scatter(x, y, color=col, size=20, op=0.8)
        bb, aa = np.polyfit(x, y, 1)
        b.f(lambda t, aa=aa, bb=bb: aa + bb * t, c - 1.6, c + 1.6, color=col)
    bb, aa = np.polyfit(xs_all, ys_all, 1)
    a.f(lambda t: aa + bb * t, 0, 10, color=ROJO)
    return F("La paradoja de Simpson", [("", [a, b], "Datos simulados: la recta general sube, pero dentro de cada grupo la relación baja. Colorear por grupo lo revela.")])


# =============================================================================
# Módulo 8
# =============================================================================
def vz_aspecto():
    s = _co2()
    an = s.groupby(s.index.year).mean()
    an = an[(an.index >= 1959) & (an.index <= 2001)]
    a = Fig("", "ppm", (1959, 2001), (310, 375), title="Alto y angosto", w=200, h=300, x_raw=True)
    a.line(an.index, an.values, color=AZUL)
    b = Fig("Año", "ppm", (1959, 2001), (0, 400), title="Ancho y desde cero", w=480, h=180, x_raw=True)
    b.line(an.index, an.values, color=AZUL)
    return F("La proporción cambia la impresión", [("", [a, b], "La misma serie anual de CO₂: a la izquierda parece una alarma, a la derecha casi plana. Ninguna altera los datos.")])


def vz_co2():
    s = _co2()
    mm = s.rolling(12, center=True).mean()
    fg = Fig("Año", "CO₂ (ppm)", (1958, 2002), (310, 375), w=640, h=300, x_raw=True)
    t = s.index.year + (s.index.month - 0.5) / 12
    fg.line(t, s.values, color=G, w=1)
    fg.line(t, mm.values, color=ROJO, w=2.5, label="media móvil de 12 meses", at=-30, dx=-200, dy=-16)
    return F("Tendencia y estacionalidad: la curva de Keeling", [("", fg, "Promedios mensuales de Mauna Loa (gris) y su media móvil de 12 meses (rojo): la oscilación anual desaparece y queda la tendencia.")])


def vz_base100():
    v = _tienda()
    t = v.pivot_table(index="mes", columns="ciudad", values="valor", aggfunc="sum")
    sel = ["Bogotá", "Cali"]
    a = Fig("Mes", "Millones", (1, 12), (0, 7), title="Niveles: Cali casi plana", w=320, h=260)
    b = Fig("Mes", "Índice (enero = 100)", (1, 12), (60, 220), title="Base 100: crecimiento comparable", w=320, h=260)
    for c, col in zip(sel, [AZUL, NARANJA]):
        a.line(t.index, t[c] / 1e6, color=col, label=c, at=-1, dx=-40, dy=-12)
        b.line(t.index, 100 * t[c] / t[c].iloc[0], color=col, label=c, at=-1, dx=-40, dy=-12)
    return F("Índices base 100", [("", [a, b], "Ventas de Bogotá y Cali. En niveles, la serie pequeña se aplana; en índice, ambas parten de 100 y se compara su crecimiento sin doble eje.")])


# =============================================================================
# Módulo 9
# =============================================================================
def vz_slope():
    v = _tienda()
    s = v.assign(sem=np.where(v["mes"] <= 6, "S1", "S2")).pivot_table(index="ciudad", columns="sem", values="valor", aggfunc="sum") / 1e6
    fg = FigF("", "Millones", (-0.2, 1.6), (0, 31), w=520, h=320, hx=True)
    for c, r in s.iterrows():
        col = NARANJA if c in ("Cartagena", "Santa Marta") else G
        fg.seg(0, r["S1"], 1, r["S2"], color=col, dash=False, w=2.5).pt(0, r["S1"], color=col, size=40).pt(1, r["S2"], color=col, size=40)
        fg.txt(1.04, r["S2"], c, align="left", size=10, color=NEGRO if col == G else NARANJA, bold=col != G)
    fg.txt(0, 30, "1.er semestre", bold=True).txt(1, 30, "2.º semestre", bold=True)
    return F("Slope chart: ventas por ciudad", [("", fg, "Cartagena y Santa Marta se cruzan: intercambian el cuarto y el quinto lugar entre semestres.")])


def vz_embudo():
    rng = np.random.default_rng(9)
    n = rng.integers(20, 2000, 60)
    p0 = 0.15
    tasas = rng.binomial(n, p0) / n
    fg = Fig("Tamaño del grupo (escala log)", "Tasa", (1.2, 3.4), (0, 0.4), w=620, h=300)
    xs = np.linspace(1.25, 3.35, 80)
    nn = 10 ** xs
    se = np.sqrt(p0 * (1 - p0) / nn)
    fg.line(xs, p0 + 1.96 * se, color=GRIS, dash=True, w=1.5).line(xs, np.maximum(p0 - 1.96 * se, 0), color=GRIS, dash=True, w=1.5)
    fg.seg(1.2, p0, 3.4, p0, color=NEGRO, dash=False, w=1)
    fuera = np.abs(tasas - p0) > 1.96 * np.sqrt(p0 * (1 - p0) / n)
    fg.scatter(np.log10(n[~fuera]), tasas[~fuera], color=AZUL, size=30, op=0.7)
    if fuera.any():
        fg.scatter(np.log10(n[fuera]), tasas[fuera], color=ROJO, size=40, op=0.9)
    fg.txt(1.3, 0.37, "los grupos pequeños ocupan los extremos", align="left", size=11, color="#4b5563")
    return F("Gráfico de embudo", [("", fg, "60 grupos simulados con la misma tasa real (15%). Las líneas marcan el 95% esperado por azar: casi todos los extremos son grupos pequeños dentro del embudo.")])


# =============================================================================
# Módulos 10 y 11
# =============================================================================
def vz_gramatica():
    capas = [("Datos", "ventas de Tienda Caribe", "#f3f4f6", "#6b7280"), ("Estéticas", "mes → x · ventas → y · canal → color", AZUL_CL, AZUL),
             ("Geometría", "líneas y puntos", AZUL_CL, AZUL), ("Escalas", "paleta, eje en millones", VERDE_CL, VERDE),
             ("Facetas", "un panel por ciudad", VERDE_CL, VERDE), ("Tema", "fuentes, fondo, cuadrícula", AMARILLO, "#ca8a04")]
    b = ""
    for k, (t, d, c, s) in enumerate(capas):
        y = 15 + k * 46
        b += _rect(40 + k * 12, y, 360, 38, c, s, 1.5, 6) + _tx(55 + k * 12, y + 24, t, 13, NEGRO, True, "start") + _tx(170 + k * 12, y + 24, d, 11, "#374151", False, "start")
    b += _tx(560, 120, "Cambiar de líneas a barras", 12, NEGRO, True) + _tx(560, 140, "es cambiar una capa,", 12, NEGRO) + _tx(560, 160, "no rehacer el gráfico", 12, NEGRO)
    return _svgfig("La gramática de los gráficos", _svg(710, 300, b), "Leland Wilkinson (1999); base de ggplot2, Altair y plotnine.")


def vz_capas_ggplot():
    lineas = [("ggplot(ventas, aes(mes, ventas, color = canal)) +", AZUL, "datos y estéticas"), ("  geom_line() +", VERDE, "geometría"),
              ("  geom_point() +", VERDE, "otra geometría"), ("  scale_color_brewer(palette = \"Set2\") +", NARANJA, "escala"),
              ("  facet_wrap(~ ciudad) +", MORADO, "facetas"), ("  labs(title = \"…\") + theme_minimal()", "#ca8a04", "etiquetas y tema")]
    b = _rect(20, 15, 470, 30 * len(lineas) + 20, "#0f172a", "none", 0, 8)
    for k, (t, c, d) in enumerate(lineas):
        y = 42 + k * 30
        b += _tx(35, y, t, 13, c if c != "#ca8a04" else "#fde68a", True, "start", True) + _tx(520, y, "← " + d, 12, NEGRO, False, "start")
    return _svgfig("Un gráfico de ggplot2 se lee capa por capa", _svg(710, 225, b), "")


# =============================================================================
# Módulos 12 y 13
# =============================================================================
def vz_flujo_pbi():
    pasos = [("Obtener", "Excel, CSV"), ("Power Query", "limpiar"), ("Modelo", "estrella"), ("DAX", "medidas"), ("Informe", "visuales"), ("Publicar", "servicio")]
    b = ""
    for k, (t, d) in enumerate(pasos):
        x = 15 + k * 115
        c, s = [(AZUL_CL, AZUL), (NARANJA_CL, NARANJA), (AZUL_CL, AZUL), (VERDE_CL, VERDE), (AMARILLO, "#ca8a04"), ("#ede9fe", MORADO)][k]
        b += _box(x, 50, 100, 60, [t, d], c, s, NEGRO, 12)
        if k < 5:
            b += _arr(x + 102, 80, x + 113, 80)
    b += _tx(355, 150, "Un visual de Power BI es una consulta al modelo: si el modelo está mal, el gráfico también", 11, "#4b5563")
    return _svgfig("El flujo de trabajo de Power BI", _svg(710, 165, b), "")


def vz_mapa_ciudades():
    from content.visualizacion._datos import CIUDADES
    import pandas as pd
    ns = {"pd": pd}
    exec(CIUDADES, ns)
    geo = ns["ciudades_geo"]
    v = _tienda()
    tot = v.groupby("ciudad")["valor"].sum()
    fg = Fig("Longitud", "Latitud", (-79, -71), (2, 13), w=420, h=520)
    for _, r in geo.iterrows():
        val = tot[r["ciudad"]]
        fg.scatter([r["lon"]], [r["lat"]], color=AZUL, size=val / 40_000, op=0.45)
        fg.txt(r["lon"], r["lat"], f"{r['ciudad']} {_co(val / 1e6, 1)} M", align="left", dx=18, dy=-10 if r["ciudad"] == "Santa Marta" else (10 if r["ciudad"] == "Barranquilla" else 0), size=10)
    return F("Símbolos proporcionales", [("", fg, "Ventas totales por ciudad, con área proporcional al valor sobre coordenadas aproximadas. Un mapa de totales muestra sobre todo dónde hay más clientes.")])


def vz_clasificacion():
    rng = np.random.default_rng(13)
    vals = np.sort(np.r_[rng.lognormal(2.3, 0.35, 28), [30, 38, 46, 60]])
    pal = ["#eff6ff", "#bfdbfe", "#60a5fa", "#2563eb", "#1e3a8a"]
    metodos = {"Intervalos iguales": np.linspace(vals.min(), vals.max(), 6), "Cuantiles": np.quantile(vals, np.linspace(0, 1, 6))}
    b = ""
    for k, (t, cortes) in enumerate(metodos.items()):
        y = 40 + k * 90
        b += _tx(20, y - 10, t, 13, NEGRO, True, "start")
        for i, x in enumerate(vals):
            cls = min(np.searchsorted(cortes, x, side="right") - 1, 4)
            b += _rect(20 + i * 20, y, 18, 40, pal[cls], "#cbd5e1", 0.5)
        cuenta = np.bincount([min(np.searchsorted(cortes, x, side="right") - 1, 4) for x in vals], minlength=5)
        b += _tx(20, y + 58, "regiones por clase: " + " · ".join(str(c) for c in cuenta), 11, "#4b5563", False, "start")
    b += _tx(355, 225, "32 departamentos simulados con una tasa sesgada: el mismo dato, dos mapas distintos", 11, "#4b5563")
    return _svgfig("El método de clasificación cambia el mapa", _svg(710, 240, b), "Cada casilla es una región ordenada por su valor; el color es la clase que le asigna cada método.")


# =============================================================================
# Módulos 14, 15 y 16
# =============================================================================
def vz_arco():
    pts = "40,200 180,170 330,70 470,110 640,150"
    b = f'<polyline points="{pts}" fill="none" stroke="{AZUL}" stroke-width="4"/>'
    for (x, y, t, d) in [(80, 230, "Contexto", "cómo estamos"), (330, 45, "Tensión", "qué cambió, qué preocupa"), (600, 185, "Resolución", "qué hacemos")]:
        b += _tx(x, y, t, 14, NEGRO, True) + _tx(x, y + 18, d, 11, "#4b5563")
    return _svgfig("La estructura de una historia con datos", _svg(700, 260, b), "")


def vz_titulo():
    v = _tienda()
    m = v.groupby("mes")["valor"].sum() / 1e6
    a = FigCat("Mes", "Millones", (0.3, 12.7), (0, 24), title="Ventas mensuales 2025", w=320, h=250)
    b = FigCat("Mes", "Millones", (0.3, 12.7), (0, 24), title="Diciembre supera en 52% al promedio", w=320, h=250)
    for k, x in m.items():
        a.rect(k - 0.35, k + 0.35, 0, x, color=AZUL, op=0.8)
        b.rect(k - 0.35, k + 0.35, 0, x, color=AZUL if k == 12 else G, op=0.9)
    return F("El título dice la conclusión", [("", [a, b], "El mismo gráfico: a la izquierda el lector debe descubrir qué mirar; a la derecha el título y el color se lo dicen.")])


def vz_martini():
    b = f'<path d="M150,30 L550,30 L370,170 L330,170 z" fill="{AZUL_CL}" stroke="{AZUL}" stroke-width="2"/>'
    b += f'<rect x="340" y="170" width="20" height="90" fill="{AZUL}"/><rect x="280" y="258" width="140" height="10" rx="5" fill="{AZUL}"/>'
    b += _tx(350, 80, "Exploración libre del lector", 13, "#1e3a8a", True) + _tx(350, 100, "(filtros, detalle, interacción)", 11, "#1e3a8a")
    b += _tx(470, 220, "← Recorrido guiado por el autor", 12, NEGRO, True, "start") + _tx(485, 238, "(la historia principal)", 11, "#4b5563", False, "start")
    return _svgfig("La estructura de copa de martini", _svg(700, 280, b), "Segel y Heer (2010): primero se cuenta la historia y luego se abre la exploración.")


def vz_bullet():
    b = _tx(170, 22, "Velocímetro", 13, NEGRO, True)
    for a0, a1, c in [(180, 234, "#fca5a5"), (234, 300, "#fde68a"), (300, 360, "#86efac")]:
        import math
        r, cx, cy = 110, 170, 170
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 0,1 {x1:.1f},{y1:.1f} z" fill="{c}"/>'
    b += f'<line x1="170" y1="170" x2="{170 + 95 * np.cos(np.radians(337)):.1f}" y2="{170 + 95 * np.sin(np.radians(337)):.1f}" stroke="{NEGRO}" stroke-width="4"/>'
    b += _tx(170, 200, "87% de la meta", 12, NEGRO, True)
    b += _tx(520, 22, "Bullet graph", 13, NEGRO, True)
    for k, (t, val) in enumerate([("Ventas dic.", 0.87), ("Pedidos", 1.05), ("Clientes", 0.72)]):
        y = 50 + k * 50
        b += _rect(400, y, 260, 28, "#e5e7eb", "none") + _rect(400, y, 200, 28, "#d1d5db", "none") + _rect(400, y, 160, 28, "#9ca3af", "none")
        b += _rect(400, y + 9, 200 * val, 10, "#1e3a8a", "none") + f'<line x1="600" y1="{y + 2}" x2="600" y2="{y + 26}" stroke="{ROJO}" stroke-width="3"/>'
        b += _tx(392, y + 19, t, 11, NEGRO, True, "end")
    b += _tx(530, 215, "Tres indicadores en el espacio de medio velocímetro", 11, "#4b5563")
    return _svgfig("Velocímetro frente a bullet graph", _svg(710, 230, b), "Barra oscura: valor; línea roja: meta; bandas de fondo: malo, aceptable y bueno (Stephen Few).")


def vz_eje_truncado():
    a = FigCat("", "Millones", (0.3, 2.7), (0, 105), title="Eje desde 0", w=260, h=250)
    a.rect(0.6, 1.4, 0, 98, color=G, op=0.9).rect(1.6, 2.4, 0, 100, color=AZUL, op=0.9).txt(1, 98, "98", dy=-10).txt(2, 100, "100", dy=-10)
    b = FigCat("", "Millones", (0.3, 2.7), (97, 100.5), title="Eje desde 97", w=260, h=250)
    b.rect(0.6, 1.4, 97, 98, color=G, op=0.9).rect(1.6, 2.4, 97, 100, color=AZUL, op=0.9).txt(1, 98, "98", dy=-10).txt(2, 100, "100", dy=-10)
    return F("El eje truncado", [("", [a, b], "Una diferencia de 2% se dibuja como una barra tres veces más alta: factor de mentira de 98.")])


def vz_iconos():
    b = _tx(175, 22, "Íconos escalados en ancho y alto", 12, ROJO, True) + _tx(530, 22, "Íconos repetidos o barras", 12, VERDE, True)
    for x, s, t in [(80, 60, "100"), (230, 120, "200")]:
        b += _rect(x, 180 - s, s, s, "#93c5fd", AZUL, 2, 6) + _tx(x + s / 2, 200, t, 12, NEGRO, True)
    for k in range(4):
        b += _rect(420 + k * 35, 120, 28, 28, "#93c5fd", AZUL, 2, 4)
    for k in range(2):
        b += _rect(420 + k * 35, 160, 28, 28, "#93c5fd", AZUL, 2, 4)
    b += _tx(590, 140, "200", 12, NEGRO, True, "start") + _tx(590, 180, "100", 12, NEGRO, True, "start")
    b += _tx(175, 225, "el doble de valor se ve 4 veces mayor", 11, ROJO) + _tx(530, 225, "cada ícono vale 50: la proporción es correcta", 11, VERDE)
    return _svgfig("Íconos 2D para datos de una dimensión", _svg(710, 240, b), "")


def vz_abanico():
    rng = np.random.default_rng(5)
    hist = 100 + np.cumsum(rng.normal(0.8, 1.5, 24))
    fg = Fig("Mes", "Índice", (1, 36), (80, 150), w=620, h=300)
    fg.line(np.arange(1, 25), hist, color=NEGRO, w=2.5)
    h = np.arange(0, 13)
    centro = hist[-1] + 0.8 * h
    for z, op in [(1.645, 0.15), (1.0, 0.25), (0.5, 0.35)]:
        fg.area(np.arange(24, 37), centro - z * 1.6 * np.sqrt(h), centro + z * 1.6 * np.sqrt(h), color=ROJO, op=op)
    fg.line(np.arange(24, 37), centro, color=ROJO, w=2, dash=True)
    fg.txt(30, 145, "las bandas se abren con el horizonte", size=11, color="#991b1b")
    return F("Gráfico de abanico", [("", fg, "Serie simulada y su pronóstico con bandas de 38%, 68% y 90%: la incertidumbre crece cuanto más lejos se pronostica.")])


def vz_barras_error():
    medias = [27.5, 28.2, 28.5, 29.8]
    errs = [1.4, 1.2, 1.1, 2.7]
    nombres = ["Medellín", "Barranquilla", "Bogotá", "Cali"]
    a = FigCat("", "Ticket (miles)", (0.3, 4.7), (0, 34), title="Barras con error: se lee mal", w=320, h=250)
    b = FigCat("", "Ticket (miles)", (0.3, 4.7), (24, 34), title="Puntos con intervalo de 95%", w=320, h=250)
    for k, (m, e, n) in enumerate(zip(medias, errs, nombres), start=1):
        a.rect(k - 0.35, k + 0.35, 0, m, color=G, op=0.9).seg(k, m - e, k, m + e, color=NEGRO, dash=False, w=2).txt(k, 0, n[:6], dy=12, size=10)
        b.seg(k, m - e, k, m + e, color=AZUL, dash=False, w=3).pt(k, m, color=AZUL, size=60).txt(k, 24, n[:6], dy=12, size=10)
    return F("Mostrar la incertidumbre", [("", [a, b], "Ticket medio por ciudad (bootstrap de la práctica 16.5, redondeado). Con puntos e intervalos se ve que todos se superponen.")])


FIGURAS_VIZ = {k: v for k, v in dict(globals()).items() if k.startswith("vz_") and callable(v) and getattr(v, "__module__", "") == __name__}
FIGURAS.update(FIGURAS_VIZ)
