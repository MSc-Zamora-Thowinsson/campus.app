"""Figuras didácticas de las lecturas (estilo libro de texto).

Cada figura se construye con Altair. Las que en clase se "arman" en el tablero
tienen varios pasos: el estudiante avanza con un control y lee la explicación
de cada paso. Convenciones: precio en el eje vertical, cantidad en el horizontal;
curvas rotuladas directamente (D, S, CMg…); puntos con letras; guías punteadas.
"""
import math

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

AZUL, ROJO, VERDE, NARANJA, MORADO, TEAL = "#2563eb", "#dc2626", "#16a34a", "#f59e0b", "#7c3aed", "#0d9488"
GRIS, NEGRO = "#9ca3af", "#111827"


# =============================================================================
# Motor de figuras
# =============================================================================
class Fig:
    def __init__(self, xt, yt, xd, yd, title=None, h=330, w=None, x_raw=False):
        self.xt, self.yt, self.xd, self.yd, self.title, self.h, self.w = xt, yt, list(xd), list(yd), title, h, w
        self.x_raw = x_raw          # True para años u otros valores sin separador de miles
        self.L = []

    _CO = "replace(replace(replace(format(datum.value, ','), /,/g, '|'), /[.]/g, ','), /[|]/g, '.')"

    def _x(self):
        ax = alt.Axis(grid=False, tickCount=6, format="d") if self.x_raw else alt.Axis(grid=False, tickCount=6, labelExpr=self._CO)
        return alt.X("x:Q", title=self.xt, scale=alt.Scale(domain=self.xd, nice=False, zero=False), axis=ax)

    def _y(self):
        return alt.Y("y:Q", title=self.yt, scale=alt.Scale(domain=self.yd, nice=False, zero=False),
                     axis=alt.Axis(grid=False, tickCount=6, labelExpr=self._CO))

    def line(self, xs, ys, label=None, color=AZUL, dash=False, w=3, at=-1, dx=6, dy=0, align="left"):
        df = pd.DataFrame({"x": np.asarray(xs, float), "y": np.asarray(ys, float), "o": range(len(xs))})
        self.L.append(alt.Chart(df).mark_line(color=color, strokeWidth=w, clip=True,
                                              strokeDash=[6, 4] if dash else [1, 0]).encode(self._x(), self._y(), order="o:Q"))
        if label:
            inside = df[(df.x >= self.xd[0]) & (df.x <= self.xd[1]) & (df.y >= self.yd[0]) & (df.y <= self.yd[1])]
            if len(inside):
                idx = at if -len(df) <= at < len(df) else -1
                row = df.iloc[idx]
                if not ((self.xd[0] <= row.x <= self.xd[1]) and (self.yd[0] <= row.y <= self.yd[1])):
                    row = inside.iloc[-1] if idx < 0 or idx > len(df) / 2 else inside.iloc[0]
                self.txt(row.x, row.y, label, color=color, bold=True, dx=dx, dy=dy, align=align, size=13)
        return self

    def f(self, fun, a, b, label=None, n=200, **kw):
        xs = np.linspace(a, b, n)
        return self.line(xs, fun(xs), label, **kw)

    def seg(self, x0, y0, x1, y1, color=GRIS, dash=True, w=1.5):
        return self.line([x0, x1], [y0, y1], color=color, dash=dash, w=w)

    def guide(self, x, y, xl=None, yl=None, color=GRIS):
        self.seg(x, self.yd[0], x, y, color=color)
        self.seg(self.xd[0], y, x, y, color=color)
        if xl:
            self.txt(x, self.yd[0], xl, dy=-8, color="#374151", size=11)
        if yl:
            self.txt(self.xd[0], y, yl, dx=4, dy=-7, align="left", color="#374151", size=11)
        return self

    def area(self, xs, y1, y2, color=NARANJA, op=0.35, label=None, lx=None, ly=None, lcolor=NEGRO):
        xs = np.asarray(xs, float)
        y1 = np.broadcast_to(np.asarray(y1, float), xs.shape)
        y2 = np.broadcast_to(np.asarray(y2, float), xs.shape)
        df = pd.DataFrame({"x": xs, "y": y1, "y2": y2})
        self.L.append(alt.Chart(df).mark_area(color=color, opacity=op, clip=True).encode(self._x(), self._y(), y2="y2:Q"))
        if label:
            self.txt(lx if lx is not None else xs.mean(), ly if ly is not None else (y1.mean() + y2.mean()) / 2,
                     label, bold=True, color=lcolor, size=12)
        return self

    def rect(self, x0, x1, y0, y1, color=NARANJA, op=0.35, label=None, **kw):
        return self.area([x0, x1], y0, y1, color=color, op=op, label=label, **kw)

    def pt(self, x, y, label=None, color=NEGRO, dx=8, dy=-10, size=80, align="left"):
        df = pd.DataFrame({"x": [x], "y": [y]})
        self.L.append(alt.Chart(df).mark_circle(size=size, color=color, opacity=1).encode(self._x(), self._y()))
        if label:
            self.txt(x, y, label, color=color, bold=True, dx=dx, dy=dy, align=align)
        return self

    def scatter(self, xs, ys, color=AZUL, size=28, op=0.55):
        df = pd.DataFrame({"x": np.asarray(xs, float), "y": np.asarray(ys, float)})
        self.L.append(alt.Chart(df).mark_circle(size=size, color=color, opacity=op, clip=True).encode(self._x(), self._y()))
        return self

    def stems(self, xs, ys, color=AZUL, w=6):
        df = pd.DataFrame({"x": np.asarray(xs, float), "y": np.asarray(ys, float), "y0": 0.0})
        self.L.append(alt.Chart(df).mark_rule(color=color, strokeWidth=w, clip=True).encode(self._x(), self._y(), y2="y0:Q"))
        return self

    def txt(self, x, y, t, color=NEGRO, size=12, bold=False, align="center", dx=0, dy=0):
        df = pd.DataFrame({"x": [x], "y": [y], "t": [t]})
        self.L.append(alt.Chart(df).mark_text(color=color, fontSize=size, fontWeight="bold" if bold else "normal",
                                              align=align, dx=dx, dy=dy).encode(self._x(), self._y(), text="t:N"))
        return self

    def arrow(self, x0, y0, x1, y1, color=NEGRO, w=2):
        self.line([x0, x1], [y0, y1], color=color, w=w)
        W = self.w or 600
        sx = (x1 - x0) / (self.xd[1] - self.xd[0]) * W
        sy = (y1 - y0) / (self.yd[1] - self.yd[0]) * self.h
        ang = math.degrees(math.atan2(sx, sy)) % 360
        df = pd.DataFrame({"x": [x1], "y": [y1]})
        self.L.append(alt.Chart(df).mark_point(shape="triangle", filled=True, size=110, color=color, angle=ang)
                      .encode(self._x(), self._y()))
        return self

    def chart(self, width=None):
        c = alt.layer(*self.L)
        props = {"height": self.h}
        if width:
            props["width"] = width
        if self.title:
            props["title"] = alt.Title(self.title, fontSize=13, anchor="start")
        return c.properties(**props)


def F(titulo, pasos, tabla=None, nota=""):
    """pasos: lista de (titulo_paso, fig | [figs], explicación)."""
    norm = [(t, fg if isinstance(fg, list) else [fg], e) for t, fg, e in pasos]
    return {"titulo": titulo, "pasos": norm, "tabla": tabla, "nota": nota}


def D(q):  # demanda inversa usada en los ejemplos de oferta y demanda (Qd = 100 − 2P)
    return 50 - q / 2


def S(q):  # oferta inversa (Qs = −20 + 4P)
    return 5 + q / 4


# =============================================================================
# MÓDULO 1
# =============================================================================
def fpp_construccion():
    f = lambda c: 100 - 0.05 * c ** 2 - 0.5 * c
    pts = [("A", 0, 100), ("B", 10, 90), ("C", 20, 70), ("D", 30, 40), ("E", 40, 0)]
    tabla = pd.DataFrame(pts, columns=["Punto", "Café", "Flores"]).set_index("Punto")
    base = lambda: Fig("Café (miles de t)", "Flores (millones de tallos)", (0, 56), (0, 135))

    p1 = base()
    for n, x, y in pts:
        p1.pt(x, y, n, color=AZUL)
    p2 = base().f(f, 0, 40, "FPP", color=AZUL, at=60, dx=8)
    for n, x, y in pts:
        p2.pt(x, y, n, color=AZUL)
    p3 = base().f(f, 0, 40, "FPP", color=AZUL, at=60, dx=8)
    p3.pt(20, 70, "C: eficiente", color=VERDE).pt(15, 45, "F: ineficiente", color=NARANJA, dy=14) \
      .pt(32, 75, "G: inalcanzable", color=ROJO)
    p4 = base().f(f, 0, 40, "FPP", color=AZUL, at=60, dx=8)
    for (n0, x0, y0), (n1, x1, y1) in zip(pts[:-1], pts[1:]):
        p4.seg(x0, y0, x1, y0, color=NARANJA, dash=False, w=2).seg(x1, y0, x1, y1, color=NARANJA, dash=False, w=2)
        p4.txt(x1, (y0 + y1) / 2, f"−{y0 - y1}", color=NARANJA, bold=True, dx=6, align="left")
        p4.pt(x0, y0, n0, color=AZUL)
    p4.pt(40, 0, "E", color=AZUL)
    k = 1.25
    p5 = base().f(f, 0, 40, "FPP₁", color=AZUL, at=60, dx=8) \
        .f(lambda c: k * f(c / k), 0, 40 * k, "FPP₂", color=VERDE, at=75, dx=8).arrow(25, f(25), 25 * 1.18, k * f(25 / k) * 0.97, color=VERDE)
    return F("Construcción de la Frontera de Posibilidades de Producción", [
        ("Ubicar los puntos", p1, "Cada fila de la tabla es una combinación máxima de café y flores. Se ubica cada una en el plano: café en el eje horizontal y flores en el vertical."),
        ("Unir los puntos", p2, "Al unir los puntos se obtiene la FPP. Toda combinación sobre la curva usa todos los recursos con la tecnología disponible."),
        ("Eficiente, ineficiente, inalcanzable", p3, "C está sobre la frontera (eficiente). F está dentro: hay recursos ociosos o mal usados. G está fuera: no se puede producir con los recursos actuales."),
        ("Costo de oportunidad creciente", p4, "Cada 10.000 t adicionales de café cuestan cada vez más flores: 10, 20, 30 y 40 millones. Esa escalera creciente es la razón de la forma cóncava."),
        ("Crecimiento económico", p5, "Más recursos o mejor tecnología desplazan la frontera hacia afuera: combinaciones que antes eran inalcanzables ahora son posibles."),
    ], tabla=tabla)


def ventaja_fpp():
    col = Fig("Café (kg)", "Tela (m)", (0, 1100), (0, 560), title="Colombia (100 horas)", w=320)
    col.f(lambda x: 500 - x / 2, 0, 1000, "FPP", color=AZUL, at=40, dy=-8)
    col.pt(500, 250, "Autarquía", color=GRIS, dx=-8, dy=14, align="right").pt(550, 287.5, "Con comercio", color=VERDE, dy=-12)
    ecu = Fig("Café (kg)", "Tela (m)", (0, 450), (0, 450), title="Ecuador (100 horas)", w=320)
    ecu.f(lambda x: 400 - x, 0, 400, "FPP", color=AZUL, at=40, dy=-8)
    ecu.pt(200, 200, "Autarquía", color=GRIS, dx=-8, dy=14, align="right").pt(250, 212.5, "Con comercio", color=VERDE, dy=-12)
    return F("Las ganancias del comercio", [("", [col, ecu],
             "Con especialización según la ventaja comparativa y comercio a 0,75 m de tela por kg de café, ambos países consumen por FUERA de su propia FPP. Eso es imposible sin comercio.")])


def flujo_circular():
    svg = """
<svg viewBox="0 0 720 420" xmlns="http://www.w3.org/2000/svg" style="max-width:720px;width:100%;font-family:Inter,Arial,sans-serif">
 <defs>
  <marker id="ab" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#2563eb"/></marker>
  <marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#16a34a"/></marker>
 </defs>
 <rect x="250" y="20" width="220" height="70" rx="12" fill="#e0eafc" stroke="#003366"/>
 <text x="360" y="50" text-anchor="middle" font-weight="700" font-size="16" fill="#003366">Mercado de bienes</text>
 <text x="360" y="72" text-anchor="middle" font-size="13" fill="#003366">y servicios</text>
 <rect x="250" y="330" width="220" height="70" rx="12" fill="#e0eafc" stroke="#003366"/>
 <text x="360" y="360" text-anchor="middle" font-weight="700" font-size="16" fill="#003366">Mercado de factores</text>
 <text x="360" y="382" text-anchor="middle" font-size="13" fill="#003366">trabajo, tierra, capital</text>
 <rect x="20" y="170" width="160" height="80" rx="12" fill="#fff8e6" stroke="#f59e0b"/>
 <text x="100" y="215" text-anchor="middle" font-weight="800" font-size="18" fill="#b45309">EMPRESAS</text>
 <rect x="540" y="170" width="160" height="80" rx="12" fill="#eafaf1" stroke="#16a34a"/>
 <text x="620" y="215" text-anchor="middle" font-weight="800" font-size="18" fill="#15803d">HOGARES</text>
 <!-- flujo monetario (verde, exterior) -->
 <path d="M620,170 C620,40 520,30 470,40" fill="none" stroke="#16a34a" stroke-width="3" marker-end="url(#ar)"/>
 <path d="M250,40 C160,30 100,60 100,165" fill="none" stroke="#16a34a" stroke-width="3" marker-end="url(#ar)"/>
 <path d="M100,250 C100,380 180,395 245,390" fill="none" stroke="#16a34a" stroke-width="3" marker-end="url(#ar)"/>
 <path d="M470,390 C560,395 620,370 620,255" fill="none" stroke="#16a34a" stroke-width="3" marker-end="url(#ar)"/>
 <text x="630" y="100" font-size="12" fill="#15803d" font-weight="700">Gasto ($)</text>
 <text x="118" y="24" font-size="12" fill="#15803d" font-weight="700">Ingresos ($)</text>
 <text x="8" y="300" font-size="11" fill="#15803d" font-weight="700">Salarios,</text>
 <text x="8" y="314" font-size="11" fill="#15803d" font-weight="700">rentas,</text>
 <text x="8" y="328" font-size="11" fill="#15803d" font-weight="700">beneficios ($)</text>
 <text x="630" y="330" font-size="12" fill="#15803d" font-weight="700">Ingreso ($)</text>
 <!-- flujo real (azul, interior) -->
 <path d="M440,92 C520,110 560,140 560,168" fill="none" stroke="#2563eb" stroke-width="3" stroke-dasharray="7 4" marker-end="url(#ab)"/>
 <path d="M160,168 C160,130 210,100 275,92" fill="none" stroke="#2563eb" stroke-width="3" stroke-dasharray="7 4" marker-end="url(#ab)"/>
 <path d="M275,328 C210,320 160,290 160,252" fill="none" stroke="#2563eb" stroke-width="3" stroke-dasharray="7 4" marker-end="url(#ab)"/>
 <path d="M560,252 C560,290 520,320 445,328" fill="none" stroke="#2563eb" stroke-width="3" stroke-dasharray="7 4" marker-end="url(#ab)"/>
 <text x="400" y="160" font-size="12" fill="#1d4ed8" font-weight="700">Bienes y servicios</text>
 <text x="195" y="162" font-size="12" fill="#1d4ed8" font-weight="700">Bienes vendidos</text>
 <text x="200" y="272" font-size="12" fill="#1d4ed8" font-weight="700">Factores</text>
 <text x="420" y="280" font-size="12" fill="#1d4ed8" font-weight="700">Trabajo, tierra,</text>
 <text x="420" y="294" font-size="12" fill="#1d4ed8" font-weight="700">capital</text>
 <text x="360" y="215" text-anchor="middle" font-size="12" fill="#374151">— — Flujo real (bienes y factores)</text>
 <text x="360" y="235" text-anchor="middle" font-size="12" fill="#374151">—— Flujo monetario (pagos)</text>
</svg>"""
    return {"titulo": "El diagrama de flujo circular", "svg": svg,
            "nota": "El flujo real (azul, punteado) va en un sentido y el flujo monetario (verde) en el contrario. Lo que una empresa recibe como ingreso es lo que un hogar gastó."}


# =============================================================================
# MÓDULO 2
# =============================================================================
def demanda_construccion():
    P = [50, 40, 30, 20, 10, 0]
    tabla = pd.DataFrame({"Precio": P, "Cantidad demandada": [100 - 2 * p for p in P]}).set_index("Precio")
    base = lambda: Fig("Cantidad", "Precio", (0, 115), (0, 58))
    p1 = base()
    for p in P:
        p1.pt(100 - 2 * p, p, f"({100 - 2 * p}, {p})", color=AZUL, size=60)
    p2 = base().f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8)
    for p in P:
        p2.pt(100 - 2 * p, p, color=AZUL, size=50)
    p2.pt(40, 30, "A", color=AZUL).pt(60, 20, "B", color=AZUL).arrow(43, 28.5, 57, 21.5, color=NEGRO)
    return F("Construcción de la curva de demanda a partir de la tabla", [
        ("Ubicar la tabla", p1, "Cada fila de la tabla de demanda es un punto: a mayor precio, menor cantidad demandada."),
        ("Trazar la curva D", p2, "Al unir los puntos se obtiene la curva de demanda. Pasar de A a B (el precio baja de 30 a 20) aumenta la cantidad demandada de 40 a 60: es la ley de la demanda."),
    ], tabla=tabla)


def demanda_mov_desp():
    a = Fig("Cantidad", "Precio", (0, 115), (0, 60), title="Cambio en la cantidad demandada", w=320)
    a.f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8).pt(40, 30, "A").pt(60, 20, "B").arrow(42, 29, 58, 21)
    a.guide(40, 30, yl="30").guide(60, 20, yl="20")
    b = Fig("Cantidad", "Precio", (0, 125), (0, 60), title="Cambio en la demanda", w=320)
    b.f(D, 0, 100, "D₁", color=AZUL, at=-1, dy=-8).f(lambda q: 60 - q / 2, 0, 120, "D₂", color=VERDE, at=-1, dy=-8)
    b.pt(60, 20, "A").pt(80, 20, "C").arrow(62, 20, 78, 20, color=VERDE)
    return F("Movimiento a lo largo de la curva vs. desplazamiento", [("", [a, b],
             "Izquierda: cambia el precio del propio bien y nos movemos por la misma curva. Derecha: cambia otro determinante (ingreso, gustos, precios de otros bienes) y toda la curva se desplaza: al mismo precio se compra más.")])


def demanda_mercado():
    ana = Fig("Cantidad", "Precio", (0, 25), (0, 32), title="Ana: Q = 20 − P", w=210)
    ana.f(lambda q: 20 - q, 0, 20, "D Ana", color=AZUL, at=0, dx=6).guide(10, 10, xl="10")
    beto = Fig("Cantidad", "Precio", (0, 35), (0, 32), title="Beto: Q = 30 − P", w=210)
    beto.f(lambda q: 30 - q, 0, 30, "D Beto", color=AZUL, at=0, dx=6).guide(20, 10, xl="20")
    mer = Fig("Cantidad", "Precio", (0, 55), (0, 32), title="Mercado = suma horizontal", w=240)
    qs = np.linspace(0, 50, 200)
    mer.line(qs, np.where(qs <= 10, 30 - qs, (50 - qs) / 2), "D mercado", color=VERDE, at=0, dx=6).guide(30, 10, xl="30 = 10 + 20")
    return F("La demanda de mercado como suma horizontal", [("", [ana, beto, mer],
             "A un precio de 10, Ana compra 10 y Beto 20: el mercado demanda 30. La curva del mercado tiene un quiebre en P = 20, porque por encima de ese precio solo compra Beto.")])


def oferta_construccion():
    P = [5, 10, 15, 20, 25, 30]
    tabla = pd.DataFrame({"Precio": P, "Cantidad ofrecida": [-20 + 4 * p for p in P]}).set_index("Precio")
    base = lambda: Fig("Cantidad", "Precio", (0, 115), (0, 40))
    p1 = base()
    for p in P:
        p1.pt(-20 + 4 * p, p, f"({-20 + 4 * p}, {p})", color=ROJO, size=60)
    p2 = base().f(S, 0, 110, "S", color=ROJO, at=-1, dy=-8)
    for p in P:
        p2.pt(-20 + 4 * p, p, color=ROJO, size=50)
    return F("Construcción de la curva de oferta a partir de la tabla", [
        ("Ubicar la tabla", p1, "Cada fila de la tabla de oferta es un punto: a mayor precio, mayor cantidad ofrecida."),
        ("Trazar la curva S", p2, "Al unir los puntos se obtiene la curva de oferta, con pendiente positiva. A un precio de 5 nadie produce: ese es el precio mínimo de los productores."),
    ], tabla=tabla)


def oferta_desplazamiento():
    fg = Fig("Cantidad", "Precio", (0, 125), (0, 40))
    fg.f(S, 0, 110, "S₁", color=ROJO, at=-1, dy=-8)
    fg.f(lambda q: 5 + (q - 25) / 4, 25, 125, "S₂ (aumento)", color=VERDE, at=-1, dy=-8, align="right")
    fg.f(lambda q: 5 + (q + 25) / 4, 0, 95, "S₃ (disminución)", color=NARANJA, at=-1, dy=-8, align="right")
    fg.arrow(60, 20, 82, 20, color=VERDE).arrow(60, 20, 38, 20, color=NARANJA).pt(60, 20)
    return F("Desplazamientos de la oferta", [("", fg,
             "Una mejora tecnológica o insumos más baratos desplazan la oferta a la derecha (S₂): a cada precio se ofrece más. Un alza de costos, un impuesto o el fenómeno de El Niño la desplazan a la izquierda (S₃).")])


def equilibrio_excesos():
    tabla = pd.DataFrame({"Precio": [30, 25, 20, 15, 10], "Qd": [40, 50, 60, 70, 80], "Qs": [100, 80, 60, 40, 20]})
    tabla["Situación"] = ["Excedente", "Excedente", "Equilibrio", "Escasez", "Escasez"]
    tabla = tabla.set_index("Precio")
    base = lambda: Fig("Cantidad", "Precio", (0, 115), (0, 45)).f(D, 0, 90, "D", color=AZUL, at=-1, dy=-8).f(S, 0, 110, "S", color=ROJO, at=-1, dy=-8)
    p1 = base().guide(60, 20, xl="60", yl="20").pt(60, 20, "E")
    p2 = base().pt(60, 20, "E").seg(0, 30, 100, 30).seg(40, 30, 100, 30, color=NARANJA, dash=False, w=6)
    p2.txt(70, 30, "Excedente = 60", dy=-12, bold=True, color="#b45309")
    p3 = base().pt(60, 20, "E").seg(0, 15, 70, 15).seg(40, 15, 70, 15, color=MORADO, dash=False, w=6)
    p3.txt(55, 15, "Escasez = 30", dy=14, bold=True, color=MORADO)
    return F("Equilibrio, excedente y escasez", [
        ("Equilibrio E", p1, "Las curvas se cruzan en E: a un precio de 20 se demandan y se ofrecen 60 unidades. El mercado se vacía."),
        ("Precio por encima: excedente", p2, "A un precio de 30 los productores ofrecen 100 pero los compradores solo quieren 40. Sobran 60 unidades, y la competencia entre vendedores empuja el precio a la baja."),
        ("Precio por debajo: escasez", p3, "A un precio de 15 se demandan 70 y solo se ofrecen 40. Faltan 30 unidades: aparecen filas y el precio tiende a subir."),
    ], tabla=tabla)


def estatica_comparativa():
    def base(title=None):
        return Fig("Cantidad", "Precio", (0, 125), (0, 45), title=title).f(D, 0, 90, "D₁", color=AZUL, at=-1, dy=-8) \
            .f(S, 0, 110, "S₁", color=ROJO, at=-1, dy=-8).pt(60, 20, "E₁")
    p1 = base().f(lambda q: 50 - (q - 30) / 2, 30, 120, "D₂", color=VERDE, at=-1, dy=-8).pt(80, 25, "E₂", color=VERDE).arrow(62, 20.5, 78, 24.5, color=VERDE)
    p2 = base().f(lambda q: 5 + (q + 30) / 4, 0, 80, "S₂", color=NARANJA, at=-1, dy=-8).pt(50, 25, "E₂", color=NARANJA).arrow(58, 21, 52, 24, color=NARANJA)
    p3 = base().f(lambda q: 50 - (q - 30) / 2, 30, 120, "D₂", color=VERDE, at=-1, dy=-8) \
        .f(lambda q: -2.5 + q / 4, 10, 125, "S₂", color=NARANJA, at=-1, dy=-8, align="right").pt(90, 20, "E₂", color=VERDE).arrow(63, 20, 87, 20, color=VERDE)
    return F("Estática comparativa", [
        ("Aumenta la demanda", p1, "Sube el ingreso (bien normal): la demanda pasa de D₁ a D₂. El precio sube de 20 a 25 y la cantidad de 60 a 80."),
        ("Disminuye la oferta", p2, "Una sequía desplaza la oferta de S₁ a S₂. El precio sube a 25 y la cantidad baja a 50."),
        ("Aumentan ambas", p3, "Si suben la demanda y la oferta a la vez, la cantidad aumenta con seguridad (de 60 a 90). El precio depende de cuál curva se movió más; en este caso no cambia."),
    ])


def excedentes():
    fg = Fig("Cantidad", "Precio", (0, 115), (0, 55)).f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8).f(S, 0, 110, "S", color=ROJO, at=-1, dy=-8)
    q = np.linspace(0, 60, 60)
    fg.area(q, D(q), 20, color=AZUL, op=0.25, label="EC = 900", lx=18, ly=28)
    fg.area(q, 20, S(q), color=ROJO, op=0.25, label="EP = 450", lx=18, ly=14)
    fg.guide(60, 20, yl="P* = 20").pt(60, 20, "E")
    return F("Excedente del consumidor y del productor", [("", fg,
             "El excedente del consumidor es el área entre la demanda y el precio; el del productor, el área entre el precio y la oferta. En el equilibrio competitivo su suma (1.350) es la máxima posible.")])


def precio_maximo():
    fg = Fig("Cantidad", "Precio", (0, 115), (0, 50)).f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8).f(S, 0, 110, "S", color=ROJO, at=-1, dy=-8)
    fg.pt(60, 20, "E", color=GRIS).seg(0, 15, 112, 15, color=MORADO, dash=False, w=2.5).txt(112, 15, "Precio máximo = 15", align="right", dy=-9, color=MORADO, bold=True)
    q = np.linspace(40, 60, 30)
    fg.area(q, D(q), S(q), color=NARANJA, label="PIE", lx=53, ly=20)
    fg.seg(40, 15, 70, 15, color=MORADO, dash=False, w=6).txt(55, 15, "Escasez = 30", dy=14, bold=True, color=MORADO)
    fg.guide(40, 15, xl="Qs = 40").guide(70, 15, xl="Qd = 70")
    return F("Precio máximo por debajo del equilibrio", [("", fg,
             "Con un techo de 15 los productores solo ofrecen 40 unidades y los compradores quieren 70: escasez de 30. Las 20 unidades que ya no se transan (de 40 a 60) son la pérdida irrecuperable de eficiencia.")])


def precio_minimo():
    fg = Fig("Cantidad", "Precio", (0, 115), (0, 50)).f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8).f(S, 0, 110, "S", color=ROJO, at=-1, dy=-8)
    fg.pt(60, 20, "E", color=GRIS).seg(0, 25, 112, 25, color=MORADO, dash=False, w=2.5).txt(112, 25, "Precio mínimo = 25", align="right", dy=-9, color=MORADO, bold=True)
    q = np.linspace(50, 60, 30)
    fg.area(q, D(q), S(q), color=NARANJA, label="PIE", lx=56, ly=21)
    fg.seg(50, 25, 80, 25, color=MORADO, dash=False, w=6).txt(65, 25, "Excedente = 30", dy=-12, bold=True, color=MORADO)
    fg.guide(50, 25, xl="Qd = 50").guide(80, 25, xl="Qs = 80")
    return F("Precio mínimo por encima del equilibrio", [("", fg,
             "Con un piso de 25 se ofrecen 80 unidades y solo se compran 50: sobran 30. Si el Estado compra el excedente, el costo fiscal se suma a la pérdida de eficiencia.")])


def impuesto():
    base = lambda: Fig("Cantidad", "Precio", (0, 115), (0, 55)).f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8).f(S, 0, 110, "S", color=ROJO, at=-1, dy=-8)
    p1 = base().guide(60, 20, xl="60", yl="20").pt(60, 20, "E")
    p2 = base().f(lambda q: S(q) + 6, 0, 100, "S + t", color=ROJO, dash=True, at=-1, dy=-8, align="right")
    p2.guide(52, 24, yl="Pc = 24").guide(52, 18, xl="52", yl="Pv = 18").seg(52, 18, 52, 24, color=NEGRO, dash=False, w=3)
    p2.txt(52, 21, "t = 6", dx=6, align="left", bold=True).pt(60, 20, "E", color=GRIS)
    p3 = base().f(lambda q: S(q) + 6, 0, 100, "S + t", color=ROJO, dash=True, at=-1, dy=-8, align="right")
    q1 = np.linspace(0, 52, 50)
    p3.area(q1, D(q1), 24, color=AZUL, op=0.22, label="EC", lx=14, ly=33)
    p3.rect(0, 52, 18, 24, color=VERDE, op=0.35, label="Recaudo = 312", lx=26, ly=21)
    p3.area(q1, 18, S(q1), color=ROJO, op=0.22, label="EP", lx=14, ly=13)
    q2 = np.linspace(52, 60, 20)
    p3.area(q2, D(q2), S(q2), color=NARANJA, op=0.6)
    p3.txt(68, 22, "PIE = 24", bold=True, color="#b45309")
    return F("Efectos de un impuesto por unidad", [
        ("Sin impuesto", p1, "Partimos del equilibrio: P = 20, Q = 60."),
        ("La cuña del impuesto", p2, "Un impuesto de 6 a los vendedores desplaza la oferta hacia arriba en 6. Los compradores pagan 24 y los vendedores reciben 18: la cuña es el impuesto. Los compradores asumen 4 y los vendedores 2."),
        ("Ganadores, perdedores y pérdida", p3, "El Estado recauda 312 (rectángulo verde). Los excedentes del consumidor y del productor se reducen más que eso: el triángulo naranja (24) es la pérdida irrecuperable de eficiencia."),
    ])


def subsidio():
    fg = Fig("Cantidad", "Precio", (0, 115), (0, 55)).f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8).f(S, 0, 110, "S", color=ROJO, at=-1, dy=-8)
    fg.f(lambda q: S(q) - 6, 0, 110, "S − s", color=ROJO, dash=True, at=-1, dy=10, align="right")
    fg.rect(0, 68, 16, 22, color=MORADO, op=0.25, label="Costo fiscal = 408", lx=30, ly=19)
    q = np.linspace(60, 68, 20)
    fg.area(q, S(q), D(q), color=NARANJA, op=0.6)
    fg.txt(80, 19, "PIE = 24", bold=True, color="#b45309")
    fg.guide(68, 22, yl="Pv = 22").guide(68, 16, xl="68", yl="Pc = 16").pt(60, 20, "E", color=GRIS)
    return F("Efectos de un subsidio por unidad", [("", fg,
             "Un subsidio de 6 baja el precio que pagan los compradores a 16 y sube el que reciben los productores a 22. Se transan 68 unidades, pero las 8 adicionales cuestan más de lo que los compradores las valoran: también hay pérdida de eficiencia.")])


def incidencia():
    a = Fig("Cantidad", "Precio", (0, 40), (0, 72), title="Demanda inelástica: pagan más los compradores", w=320)
    a.f(lambda q: 70 - 2 * q, 0, 35, "D", color=AZUL, at=0, dx=6).f(lambda q: 10 + 0.5 * q, 0, 38, "S", color=ROJO, at=-1, dy=-8)
    a.f(lambda q: 20 + 0.5 * q, 0, 38, "S+t", color=ROJO, dash=True, at=-1, dy=-8)
    a.guide(20, 30, yl="Pc=30").guide(20, 20, yl="Pv=20").pt(24, 22, "E", color=GRIS)
    a.txt(30, 50, "Compradores: +8", bold=True, color=AZUL).txt(30, 44, "Vendedores: −2", bold=True, color=ROJO)
    b = Fig("Cantidad", "Precio", (0, 40), (0, 40), title="Demanda elástica: pagan más los vendedores", w=320)
    b.f(lambda q: 30 - 0.25 * q, 0, 40, "D", color=AZUL, at=0, dx=6, dy=-8).f(lambda q: 10 + 0.5 * q, 0, 38, "S", color=ROJO, at=-1, dy=-8)
    b.f(lambda q: 20 + 0.5 * q, 0, 38, "S+t", color=ROJO, dash=True, at=-1, dy=-8)
    b.guide(13.33, 26.67, yl="Pc=26,7").guide(13.33, 16.67, yl="Pv=16,7").pt(26.67, 23.33, "E", color=GRIS)
    b.txt(22, 9, "Compradores: +3,3", bold=True, color=AZUL).txt(22, 5, "Vendedores: −6,7", bold=True, color=ROJO)
    return F("Incidencia de un impuesto de 10 según la elasticidad", [("", [a, b],
             "El mismo impuesto recae sobre el lado del mercado que menos puede escapar de él. Con demanda inelástica, el precio al comprador sube mucho; con demanda elástica, el vendedor absorbe la mayor parte.")])


# =============================================================================
# MÓDULO 3
# =============================================================================
def elasticidad_lineal():
    fg = Fig("Cantidad", "Precio", (0, 110), (0, 55))
    fg.f(D, 0, 50, color=AZUL, w=4).f(D, 50, 100, color=NARANJA, w=4)
    fg.pt(50, 25, "|ε| = 1 (unitaria)").pt(20, 40, "P = 40: ε = −4", color=AZUL).pt(80, 10, "P = 10: ε = −0,25", color=NARANJA)
    fg.txt(20, 47, "Tramo elástico |ε| > 1", color=AZUL, bold=True, align="left", dx=10).txt(75, 20, "Tramo inelástico |ε| < 1", color=NARANJA, bold=True)
    return F("La elasticidad cambia a lo largo de una demanda lineal", [("", fg,
             "Aunque la pendiente es constante, la elasticidad no lo es: ε = (dQ/dP)·(P/Q). Arriba, P es alto y Q bajo, por eso la demanda es elástica; abajo ocurre lo contrario. En el punto medio es unitaria.")])


def elasticidad_extremos():
    a = Fig("Cantidad", "Precio", (0, 100), (0, 50), title="Perfectamente inelástica (ε = 0)", w=300)
    a.seg(50, 0, 50, 48, color=AZUL, dash=False, w=4).txt(50, 46, "D", color=AZUL, bold=True, dx=10)
    b = Fig("Cantidad", "Precio", (0, 100), (0, 50), title="Perfectamente elástica (ε → ∞)", w=300)
    b.seg(0, 25, 95, 25, color=AZUL, dash=False, w=4).txt(95, 25, "D", color=AZUL, bold=True, dy=-10)
    return F("Casos extremos", [("", [a, b],
             "Izquierda: la cantidad no cambia sin importar el precio (un medicamento vital sin sustitutos, en el corto plazo). Derecha: una empresa en competencia perfecta pierde todas sus ventas si sube el precio, aunque sea un poco.")])


def ingreso_total():
    def base():
        return Fig("Cantidad", "Precio", (0, 110), (0, 55)).f(D, 0, 100, "D", color=AZUL, at=-1, dy=-8)
    p1 = base().rect(0, 20, 0, 40, color=GRIS, op=0.25).rect(0, 40, 0, 30, color=VERDE, op=0.3)
    p1.pt(20, 40, "A").pt(40, 30, "B").txt(20, 12, "IT: 800 → 1.200", bold=True, color=VERDE)
    p2 = base().rect(0, 60, 0, 20, color=GRIS, op=0.25).rect(0, 80, 0, 10, color=ROJO, op=0.25)
    p2.pt(60, 20, "C").pt(80, 10, "D").txt(40, 5, "IT: 1.200 → 800", bold=True, color=ROJO)
    p3 = Fig("Cantidad", "Ingreso total", (0, 110), (0, 1400)).f(lambda q: q * D(q), 0, 100, "IT", color=VERDE, at=-1, dy=-8)
    p3.guide(50, 1250, xl="Q = 50", yl="IT máx = 1.250").pt(50, 1250).txt(22, 400, "Tramo elástico", color=AZUL, bold=True).txt(80, 400, "Tramo inelástico", color=NARANJA, bold=True)
    return F("Elasticidad e ingreso total (IT = P × Q)", [
        ("Tramo elástico", p1, "El IT es el área del rectángulo P × Q. Al bajar el precio de 40 a 30 (de A a B), la cantidad sube tanto que el ingreso aumenta de 800 a 1.200."),
        ("Tramo inelástico", p2, "Al bajar el precio de 20 a 10 (de C a D), la cantidad sube poco y el ingreso cae de 1.200 a 800."),
        ("La curva de ingreso total", p3, "El ingreso total es máximo donde la demanda es unitaria. Por eso una empresa con poder de mercado nunca produce en el tramo inelástico."),
    ])


def oferta_cp_lp():
    fg = Fig("Cantidad", "Precio", (0, 60), (0, 45))
    fg.f(lambda q: 10 + q, 0, 32, "S corto plazo (inelástica)", color=ROJO, at=-1, dy=-8, align="right")
    fg.f(lambda q: 18 + q / 5, 0, 58, "S largo plazo (elástica)", color=VERDE, at=-1, dy=-10, align="right").pt(10, 20, "A")
    return F("Elasticidad de la oferta en el corto y el largo plazo", [("", fg,
             "En el corto plazo es difícil aumentar la producción (un cafeto tarda años en producir): la oferta es empinada. Con tiempo entran nuevos productores y se amplía la capacidad: la oferta se vuelve más elástica.")])


def cosecha():
    fg = Fig("Cantidad (millones de t)", "Precio", (0, 28), (0, 105))
    fg.f(lambda q: 100 - 4 * q, 0, 25, "D (inelástica)", color=AZUL, at=0, dx=8)
    fg.f(lambda q: 2 * q, 0, 26, "S₁", color=ROJO, at=-1, dy=-8).f(lambda q: 2 * (q - 4), 4, 28, "S₂", color=VERDE, at=-1, dy=-8)
    fg.rect(0, 16.67, 0, 33.33, color=GRIS, op=0.2).rect(0, 18, 0, 28, color=VERDE, op=0.2)
    fg.pt(16.67, 33.33, "E₁").pt(18, 28, "E₂", color=VERDE).txt(9, 10, "IT: 556 → 504", bold=True, color=ROJO)
    return F("La paradoja de la buena cosecha", [("", fg,
             "Una cosecha abundante desplaza la oferta a la derecha. Como la demanda de alimentos es inelástica, el precio cae 16% y la cantidad sube solo 8%: el ingreso de los agricultores disminuye.")])


# =============================================================================
# MÓDULO 4
# =============================================================================
def utilidad():
    a = Fig("Cantidad consumida (x)", "Utilidad total", (0, 17), (0, 45), title="Utilidad total", w=310)
    a.f(lambda x: 10 * np.sqrt(x), 0, 16, "UT", color=AZUL, at=-1, dy=-8)
    b = Fig("Cantidad consumida (x)", "Utilidad marginal", (0, 17), (0, 6), title="Utilidad marginal", w=310)
    b.f(lambda x: 5 / np.sqrt(x), 0.7, 16, "UMg", color=ROJO, at=-1, dy=-8)
    return F("Utilidad total y utilidad marginal decreciente", [("", [a, b],
             "La utilidad total crece, pero cada vez más despacio: la primera arepa del día da mucha satisfacción; la quinta, poca. La utilidad marginal (la pendiente de UT) es decreciente.")])


def restriccion():
    def base():
        return Fig("Bien x", "Bien y", (0, 110), (0, 35))
    p1 = base().area([0, 50], [20, 0], 0, color=AZUL, op=0.15, label="Conjunto factible", lx=15, ly=6)
    p1.seg(0, 20, 50, 0, color=AZUL, dash=False, w=3).pt(0, 20, "M/Py = 20", color=AZUL).pt(50, 0, "M/Px = 50", color=AZUL, dy=-10)
    p2 = base().seg(0, 20, 50, 0, color=AZUL, dash=False, w=3).seg(0, 30, 75, 0, color=VERDE, dash=False, w=3)
    p2.txt(75, 0, "M = 150", color=VERDE, bold=True, dy=-10).arrow(22, 11, 33, 16.5, color=VERDE)
    p3 = base().seg(0, 20, 50, 0, color=AZUL, dash=False, w=3).seg(0, 20, 100, 0, color=MORADO, dash=False, w=3)
    p3.txt(100, 0, "Px = 1", color=MORADO, bold=True, dy=-10, align="right").pt(0, 20, "Pivote")
    return F("La restricción presupuestaria", [
        ("Restricción inicial", p1, "Con M = 100, Px = 2 y Py = 5, el consumidor puede comprar hasta 50 de x o 20 de y. La pendiente −Px/Py = −0,4 es el precio relativo."),
        ("Aumenta el ingreso", p2, "Si el ingreso sube a 150, la recta se desplaza en paralelo hacia afuera: los precios relativos no cambian."),
        ("Baja el precio de x", p3, "Si Px baja a 1, la recta rota sobre el intercepto vertical: con todo el ingreso ahora se compran 100 unidades de x."),
    ])


def curvas_indiferencia():
    fg = Fig("Bien x", "Bien y", (0, 32), (0, 22))
    for U, c in [(5, AZUL), (8, VERDE), (11, MORADO)]:
        fg.f(lambda x, U=U: U ** 2 / x, U ** 2 / 21, 31, f"U = {U}", color=c, at=-1, dy=-8)
    fg.pt(5, 5, "A").pt(10, 2.5, "B").seg(5, 5, 10, 5, color=NARANJA, dash=False, w=2).seg(10, 5, 10, 2.5, color=NARANJA, dash=False, w=2)
    fg.txt(7.5, 5, "Δx = 5", dy=-9, color="#b45309", bold=True).txt(10, 3.75, "Δy = −2,5", dx=6, align="left", color="#b45309", bold=True)
    return F("Mapa de curvas de indiferencia (U = √(x·y))", [("", fg,
             "Cada curva reúne canastas con la misma utilidad; las más alejadas del origen son preferidas. Entre A y B el consumidor cede 2,5 de y por 5 de x: la TMS promedio es 0,5. Cerca del eje vertical la curva es más empinada: la TMS es decreciente.")])


def optimo():
    fg = Fig("Bien x", "Bien y", (0, 55), (0, 25))
    fg.seg(0, 20, 50, 0, color=AZUL, dash=False, w=3).txt(50, 0, "Restricción", color=AZUL, bold=True, dy=-10, align="right")
    fg.f(lambda x: 250 / x, 12.5, 54, "U*", color=VERDE, at=-1, dy=-8)
    fg.f(lambda x: 144 / x, 7.2, 54, "U₀", color=GRIS, at=-1, dy=-8)
    fg.f(lambda x: 400 / x, 16.5, 54, "U₂ (inalcanzable)", color=ROJO, dash=True, at=-1, dy=-8, align="right")
    fg.guide(25, 10, xl="x* = 25", yl="y* = 10").pt(25, 10, "E: TMS = Px/Py", color=VERDE)
    fg.pt(8.72, 16.51, "A", color=GRIS).pt(41.27, 3.49, "B", color=GRIS)
    return F("La elección óptima del consumidor", [("", fg,
             "A y B son alcanzables pero están en una curva de indiferencia más baja (U₀). El óptimo E está donde la curva de indiferencia más alta toca la restricción: ahí la TMS iguala el precio relativo. U₂ es preferida pero no alcanzable.")])


def slutsky_grafico():
    fg = Fig("Bien x", "Bien y", (0, 52), (0, 32))
    fg.seg(0, 20, 50, 0, color=GRIS, dash=False, w=2).txt(50, 0, "Px = 2", dy=-9, color=GRIS, align="right")
    fg.seg(0, 20, 25, 0, color=AZUL, dash=False, w=3).txt(25, 0, "Px = 4", dy=-9, color=AZUL, align="right", bold=True)
    fg.seg(0, 30, 37.5, 0, color=NARANJA, dash=True, w=2.5).txt(37.5, 0, "Compensada", dy=-9, color="#b45309", align="right", bold=True)
    fg.f(lambda x: 250 / x, 8.5, 50, "U₀", color=VERDE, at=-1, dy=-8)
    fg.f(lambda x: 125 / x, 4.3, 50, "U₁", color=ROJO, at=-1, dy=-8)
    fg.f(lambda x: 281.25 / x, 9.5, 50, color=NARANJA, dash=True, w=1.5)
    fg.pt(25, 10, "A").pt(18.75, 15, "B", color="#b45309").pt(12.5, 10, "C", color=ROJO)
    fg.arrow(25, 3, 19, 3, color="#b45309").txt(22, 3, "ES", dy=-9, bold=True, color="#b45309")
    fg.arrow(18.5, 3, 12.8, 3, color=ROJO).txt(15.6, 3, "EI", dy=-9, bold=True, color=ROJO)
    return F("Descomposición de Slutsky cuando Px sube de 2 a 4", [("", fg,
             "De A a B: efecto sustitución. Se compensa el ingreso para que la canasta A siga siendo alcanzable (recta naranja) y el consumidor sustituye x por y. De B a C: efecto ingreso, por la pérdida de poder adquisitivo. Total: x cae de 25 a 12,5.")])


# =============================================================================
# MÓDULO 5
# =============================================================================
def producto():
    PT = lambda L: 6 * L ** 2 - 0.3 * L ** 3
    PMg = lambda L: 12 * L - 0.9 * L ** 2
    PMe = lambda L: 6 * L - 0.3 * L ** 2
    a = Fig("Trabajo (L)", "Producto total", (0, 15), (0, 400), title="Producto total", w=320)
    a.f(PT, 0, 14.5, "PT", color=AZUL, at=-1, dy=-8).guide(6.67, PT(6.67), xl="6,7").guide(10, PT(10), xl="10").guide(13.33, PT(13.33), xl="13,3")
    b = Fig("Trabajo (L)", "Producto por trabajador", (0, 15), (-10, 45), title="Producto medio y marginal", w=320)
    b.rect(0, 10, -10, 45, color=AZUL, op=0.06).rect(10, 13.33, -10, 45, color=VERDE, op=0.12).rect(13.33, 15, -10, 45, color=ROJO, op=0.08)
    b.f(PMg, 0, 14.5, "PMg", color=ROJO, at=-1, dx=-6, align="right", dy=-6).f(PMe, 0, 14.5, "PMe", color=VERDE, at=-1, dy=-8, align="right")
    b.pt(10, 30, "PMg = PMe máx").seg(0, 0, 15, 0, color=NEGRO, dash=False, w=1)
    b.txt(5, 42, "Etapa I", bold=True).txt(11.7, 42, "II", bold=True).txt(14.2, 42, "III", bold=True)
    return F("Producto total, medio y marginal", [("", [a, b],
             "El PMg alcanza su máximo con 6,7 trabajadores (punto de inflexión del PT) y luego cae: rendimientos marginales decrecientes. Corta al PMe en su máximo (L = 10). Cuando el PMg se vuelve negativo (L > 13,3), el PT empieza a caer.")])


_CV = lambda q: 30 * q - 4 * q ** 2 + 0.25 * q ** 3
_CMg = lambda q: 30 - 8 * q + 0.75 * q ** 2
_CVMe = lambda q: 30 - 4 * q + 0.25 * q ** 2
_CTMe = lambda q: 100 / q + _CVMe(q)


def costos_cp():
    a = Fig("Cantidad", "Costo", (0, 17), (0, 600), title="Costos totales", w=320)
    a.f(lambda q: 100 + _CV(q), 0, 16, "CT", color=AZUL, at=-1, dy=-8).f(_CV, 0, 16, "CV", color=MORADO, at=-1, dy=10)
    a.f(lambda q: 100 + 0 * q, 0, 16, "CF", color=GRIS, at=-1, dy=-8, align="right")
    b = Fig("Cantidad", "Costo por unidad", (0, 17), (0, 70), title="Costos medios y marginal", w=320)
    b.f(_CMg, 1, 15.5, "CMg", color=ROJO, at=-1, dy=-8).f(_CTMe, 2, 16, "CTMe", color=AZUL, at=-1, dy=-8)
    b.f(_CVMe, 0.5, 16, "CVMe", color=MORADO, at=-1, dy=10).f(lambda q: 100 / q, 1.6, 16, "CFMe", color=GRIS, at=-1, dy=-8)
    b.pt(8, 14, "mín CVMe").pt(10, 25, "mín CTMe")
    return F("Curvas de costo de corto plazo", [("", [a, b],
             "Izquierda: CT = CF + CV; la distancia vertical entre CT y CV es el costo fijo. Derecha: el CMg tiene forma de U por los rendimientos decrecientes y corta al CVMe (q = 8) y al CTMe (q = 10) en sus mínimos. El CFMe siempre baja.")])


def isocuanta():
    fg = Fig("Trabajo (L)", "Capital (K)", (0, 32), (0, 42))
    fg.f(lambda L: 100 / L, 2.6, 31, "Q = 10", color=AZUL, at=-1, dy=-8).f(lambda L: 225 / L, 5.7, 31, "Q = 15", color=MORADO, at=-1, dy=-8)
    for C, col, lab in [(20, GRIS, "C = 20"), (28.28, VERDE, "C = 28,3 (mínimo)"), (40, NARANJA, "C = 40")]:
        fg.seg(0, C, C / 2, 0, color=col, dash=False, w=2.5).txt(C / 2, 0, lab, dy=-10, color=col, bold=True, align="left", dx=4)
    fg.guide(7.07, 14.14, xl="L* = 7,1", yl="K* = 14,1").pt(7.07, 14.14, "E", color=VERDE)
    return F("Minimización de costos: isocuanta e isocostos (w = 2, r = 1)", [("", fg,
             "Con C = 20 no alcanza para producir 10 unidades; con C = 40 sí, pero se gasta de más. El costo mínimo está en E, donde la isocosto es tangente a la isocuanta: PMgL/PMgK = w/r.")])


def cmelp():
    lr = lambda q: 50 - 2 * q + 0.05 * q ** 2
    fg = Fig("Cantidad", "Costo medio", (0, 42), (0, 50))
    for qi, c in [(10, AZUL), (20, VERDE), (30, MORADO)]:
        fg.f(lambda q, qi=qi: lr(q) + 0.15 * (q - qi) ** 2, qi - 8, qi + 8, f"CMeCP ({qi})", color=c, w=2, at=0, dy=-8)
    fg.f(lr, 2, 38, "CMeLP", color=NEGRO, w=4, at=-1, dy=-8)
    fg.guide(20, 30, xl="Escala mínima eficiente")
    fg.txt(9, 12, "Economías de escala", bold=True, color=VERDE).txt(31, 12, "Deseconomías de escala", bold=True, color=ROJO)
    return F("La curva de costo medio de largo plazo como envolvente", [("", fg,
             "Cada curva de corto plazo corresponde a un tamaño de planta. La de largo plazo las envuelve por debajo: indica el menor costo posible para cada nivel de producción cuando se puede elegir la planta.")])


# =============================================================================
# MÓDULO 6
# =============================================================================
def _q_supply(P):
    return (8 + math.sqrt(max(64 - 3 * (30 - P), 0))) / 1.5


def empresa_competitiva():
    def base():
        return Fig("Cantidad", "Precio / costo", (0, 17), (0, 70)).f(_CMg, 2, 15.5, "CMg", color=ROJO, at=-1, dy=-8) \
            .f(_CTMe, 2.2, 16, "CTMe", color=AZUL, at=-1, dy=-8).f(_CVMe, 0.5, 16, "CVMe", color=MORADO, at=-1, dy=10)
    out = []
    for P, tit, txt in [
        (40, "Precio alto: beneficio", "Con P = 40 la empresa produce donde P = CMg (q ≈ 11,8). Como el precio supera al CTMe, gana un beneficio económico (rectángulo verde)."),
        (18, "Precio intermedio: pérdida, pero produce", "Con P = 18 el precio no cubre el CTMe (hay pérdida) pero sí el CVMe: producir reduce la pérdida frente a cerrar, porque cubre parte de los costos fijos."),
        (12, "Precio bajo: cierre", "Con P = 12 el precio está por debajo del mínimo del CVMe (14). Cada unidad pierde incluso en costos variables: la empresa cierra y solo pierde su costo fijo."),
    ]:
        fg = base().seg(0, P, 17, P, color=VERDE, dash=False, w=2.5).txt(17, P, f"P = {P}", align="right", dy=-9, color=VERDE, bold=True)
        if P >= 14:
            q = _q_supply(P)
            c = _CTMe(q)
            fg.rect(0, q, min(P, c), max(P, c), color=VERDE if P > c else ROJO, op=0.3,
                    label="Beneficio" if P > c else "Pérdida", lx=q / 2)
            fg.guide(q, P, xl=f"q = {q:.1f}".replace(".", ",")).pt(q, P)
        else:
            fg.pt(8, 14, "mín CVMe = 14", color=MORADO)
        out.append((tit, fg, txt))
    return F("La empresa competitiva ante distintos precios", out)


def competencia_lp():
    m = 25
    c2 = m - 0.05 * (60 - m) / 0.1
    mk = Fig("Cantidad del mercado", "Precio", (0, 650), (0, 60), title="Mercado", w=320)
    mk.f(lambda Q: 60 - 0.1 * Q, 0, 600, "D", color=AZUL, at=-1, dy=-8).f(lambda Q: 15 + 0.05 * Q, 0, 650, "S₁", color=ROJO, at=-1, dy=-8)
    mk.f(lambda Q: c2 + 0.05 * Q, 0, 650, "S₂", color=VERDE, at=-1, dy=10).pt(300, 30, "E₁").pt((60 - m) / 0.1, m, "E₂", color=VERDE).arrow(330, 31, 380, 31, color=VERDE)
    fi = Fig("Cantidad de la empresa", "Precio / costo", (0, 17), (0, 60), title="Empresa típica", w=320)
    fi.f(_CMg, 2, 15.5, "CMg", color=ROJO, at=-1, dy=-8).f(_CTMe, 2.5, 16, "CTMe", color=AZUL, at=-1, dy=-8)
    q1 = _q_supply(30)
    fi.rect(0, q1, _CTMe(q1), 30, color=VERDE, op=0.3, label="Beneficio", lx=q1 / 2)
    fi.seg(0, 30, 17, 30, color=GRIS, dash=False, w=2).txt(17, 30, "P₁ = 30", align="right", dy=-9)
    fi.seg(0, m, 17, m, color=VERDE, dash=False, w=2.5).txt(17, m, "P₂ = 25 = mín CTMe", align="right", dy=12, color=VERDE, bold=True).pt(10, m)
    return F("Del corto al largo plazo en competencia perfecta", [("", [mk, fi],
             "Con P₁ = 30 las empresas ganan beneficios. Eso atrae nuevas empresas: la oferta de mercado se desplaza de S₁ a S₂ hasta que el precio baja a 25, el mínimo del CTMe. En el largo plazo el beneficio económico es cero.")])


def monopolio_grafico():
    def base():
        return Fig("Cantidad", "Precio", (0, 105), (0, 105)).f(lambda q: 100 - q, 0, 100, "D", color=AZUL, at=-1, dy=-8) \
            .f(lambda q: 100 - 2 * q, 0, 50, "IMg", color=MORADO, at=-1, dy=-8)
    p1 = base()
    p2 = base().seg(0, 20, 100, 20, color=ROJO, dash=False, w=3).txt(100, 20, "CMg = CTMe", align="right", dy=-9, color=ROJO, bold=True)
    p2.pt(40, 20, "IMg = CMg", color=MORADO).guide(40, 60, xl="Qm = 40", yl="Pm = 60").pt(40, 60, "M")
    p3 = base().seg(0, 20, 100, 20, color=ROJO, dash=False, w=3).txt(2, 20, "CMg = CTMe", align="left", dy=12, color=ROJO, bold=True)
    p3.rect(0, 40, 20, 60, color=VERDE, op=0.3, label="Beneficio = 1.600", lx=20, ly=40)
    q = np.linspace(40, 80, 30)
    p3.area(q, 100 - q, 20, color=NARANJA, op=0.5, label="PIE = 800", lx=52, ly=32)
    p3.pt(40, 60, "M").pt(80, 20, "C (competencia)", color=GRIS, dy=14)
    return F("El monopolio", [
        ("Demanda e ingreso marginal", p1, "El monopolista enfrenta toda la demanda. Para vender una unidad más debe bajar el precio de todas, por eso el IMg está por debajo de la demanda (con el doble de pendiente)."),
        ("Cantidad y precio", p2, "Produce donde IMg = CMg (Q = 40) y cobra lo máximo que la demanda permite para esa cantidad: P = 60."),
        ("Beneficio y costo social", p3, "Gana 1.600. Frente a la competencia (Q = 80, P = 20) produce la mitad, y el triángulo naranja es la pérdida irrecuperable de eficiencia."),
    ])


def discriminacion():
    a = Fig("Cantidad", "Precio", (0, 45), (0, 105), title="Estudiantes (demanda elástica)", w=310)
    a.f(lambda q: 40 - q, 0, 40, "D₁", color=AZUL, at=-1, dy=-8).f(lambda q: 40 - 2 * q, 0, 20, "IMg₁", color=MORADO, at=-1, dy=-8)
    a.seg(0, 10, 45, 10, color=ROJO, dash=False, w=2.5).guide(15, 25, xl="15", yl="P₁ = 25").pt(15, 25)
    b = Fig("Cantidad", "Precio", (0, 52), (0, 105), title="Adultos (demanda inelástica)", w=310)
    b.f(lambda q: 100 - 2 * q, 0, 50, "D₂", color=AZUL, at=-1, dy=-8).f(lambda q: 100 - 4 * q, 0, 25, "IMg₂", color=MORADO, at=-1, dy=-8)
    b.seg(0, 10, 52, 10, color=ROJO, dash=False, w=2.5).txt(52, 10, "CMg", align="right", dy=-9, color=ROJO).guide(22.5, 55, xl="22,5", yl="P₂ = 55").pt(22.5, 55)
    return F("Discriminación de precios de tercer grado", [("", [a, b],
             "El vendedor iguala el ingreso marginal de cada grupo al mismo costo marginal (10). El grupo con demanda más inelástica paga más: 55 frente a 25.")])


def monopolio_natural():
    fg = Fig("Cantidad", "Precio / costo", (0, 105), (0, 105))
    fg.f(lambda q: 100 - q, 0, 100, "D", color=AZUL, at=-1, dy=-8).f(lambda q: 100 - 2 * q, 0, 50, "IMg", color=MORADO, at=-1, dy=-8)
    fg.f(lambda q: 10 + 400 / q, 4.5, 100, "CTMe", color=TEAL, at=40, dy=-10, align="left")
    fg.seg(0, 10, 105, 10, color=ROJO, dash=False, w=2.5).txt(105, 10, "CMg", align="right", dy=-9, color=ROJO, bold=True)
    fg.pt(45, 55, "Monopolio sin regular").pt(85.3, 14.7, "P = CTMe", color=VERDE, dx=-8, dy=-12, align="right").pt(90, 10, "P = CMg", color=ROJO, dx=-8, dy=14, align="right")
    return F("Monopolio natural y opciones de regulación", [("", fg,
             "El costo medio baja en todo el rango relevante. Sin regular, la empresa cobra 55. Si el regulador exige P = CMg (eficiente), la empresa pierde dinero porque CMg < CTMe y necesita subsidio. Con P = CTMe (≈ 14,7) cubre costos con una pequeña ineficiencia.")])


def comp_monopolistica():
    atc = lambda q: 8 + 64 / q + q / 4
    mc = lambda q: 8 + q / 2
    a = Fig("Cantidad", "Precio", (0, 30), (0, 32), title="Corto plazo: beneficio", w=320)
    a.f(atc, 3, 29, "CTMe", color=TEAL, at=-1, dy=-8).f(mc, 0, 28, "CMg", color=ROJO, at=-1, dy=-8)
    a.f(lambda q: 26 - 0.39 * q, 0, 29, "D", color=AZUL, at=-1, dy=10).f(lambda q: 26 - 0.78 * q, 0, 22, "IMg", color=MORADO, at=-1, dy=10)
    q1 = 18 / 1.28
    a.rect(0, q1, atc(q1), 26 - 0.39 * q1, color=VERDE, op=0.35, label="Beneficio", lx=q1 / 2).pt(q1, 26 - 0.39 * q1)
    b = Fig("Cantidad", "Precio", (0, 30), (0, 32), title="Largo plazo: tangencia, beneficio cero", w=320)
    b.f(atc, 3, 29, "CTMe", color=TEAL, at=-1, dy=-8).f(mc, 0, 28, "CMg", color=ROJO, at=-1, dy=-8)
    b.f(lambda q: 20.8 - 0.39 * q, 0, 29, "D", color=AZUL, at=-1, dy=10).f(lambda q: 20.8 - 0.78 * q, 0, 22, "IMg", color=MORADO, at=-1, dy=10)
    b.guide(10, 16.9, xl="q = 10").pt(10, 16.9, "P = CTMe").pt(16, 16, "mín CTMe", color=GRIS, dy=14)
    return F("Competencia monopolística", [("", [a, b],
             "En el corto plazo la empresa diferenciada puede ganar beneficios. La entrada de competidores reduce su demanda hasta que es tangente al CTMe: beneficio cero, pero se produce a la izquierda del mínimo del CTMe (exceso de capacidad) y P > CMg.")])


def cournot_reaccion():
    fg = Fig("Producción de la empresa 1 (q₁)", "Producción de la empresa 2 (q₂)", (0, 85), (0, 85))
    fg.f(lambda q1: 80 - 2 * q1, 0, 40, "R₁: q₁ = (80 − q₂)/2", color=AZUL, at=0, dx=8)
    fg.f(lambda q1: (80 - q1) / 2, 0, 80, "R₂: q₂ = (80 − q₁)/2", color=ROJO, at=-1, dy=-10, align="right")
    fg.seg(0, 40, 40, 0, color=VERDE, dash=True, w=2).txt(2, 8, "Colusión: q₁ + q₂ = 40", color=VERDE, bold=True, align="left")
    fg.guide(26.67, 26.67, xl="26,7", yl="26,7").pt(26.67, 26.67, "Equilibrio de Nash-Cournot", color=NEGRO)
    return F("Funciones de reacción en el duopolio de Cournot (P = 100 − Q, CMg = 20)", [("", fg,
             "Cada empresa elige su mejor cantidad dada la del rival. El equilibrio de Nash está donde ambas funciones se cruzan: 26,7 cada una. Si se coludieran, producirían 40 en total, como un monopolio, pero cada una tendría incentivo a producir más.")])


# =============================================================================
# MÓDULO 7
# =============================================================================
def demanda_trabajo():
    fg = Fig("Trabajadores (L)", "Salario", (0, 28), (0, 160))
    fg.f(lambda L: 100 - 4 * L, 0, 25, "VPMgL (P = 2)", color=AZUL, at=0, dx=8)
    fg.f(lambda L: 150 - 6 * L, 0, 25, "VPMgL (P = 3)", color=VERDE, at=0, dx=8)
    fg.seg(0, 40, 28, 40, color=ROJO, dash=False, w=2.5).txt(28, 40, "w = 40", align="right", dy=-9, color=ROJO, bold=True)
    fg.guide(15, 40, xl="15").guide(18.33, 40, xl="18,3").pt(15, 40, "A").pt(18.33, 40, "B", color=VERDE).arrow(15.6, 44, 17.8, 44, color=VERDE)
    return F("La demanda de trabajo es el valor del producto marginal", [("", fg,
             "Con un salario de 40, la empresa contrata hasta que el último trabajador aporta 40 en ventas (A: 15 trabajadores). Si sube el precio del producto, cada trabajador vale más y la demanda se desplaza: se contratan 18,3 (B).")])


def oferta_trabajo():
    w = np.linspace(0, 60, 200)
    h = 60 * (1 - np.exp(-w / 10)) - 0.6 * w
    fg = Fig("Horas de trabajo a la semana", "Salario por hora", (0, 48), (0, 62))
    fg.line(h, w, "Oferta de trabajo", color=ROJO, at=-1, dx=8)
    fg.pt(h[np.argmax(h)], w[np.argmax(h)], "Domina el efecto ingreso", color=MORADO, dx=8)
    fg.txt(1, 14, "Domina el efecto sustitución", bold=True, color=AZUL, align="left")
    return F("Curva de oferta de trabajo que se dobla hacia atrás", [("", fg,
             "A salarios bajos, un aumento del salario hace más costoso el ocio y se trabaja más. A salarios altos, la persona ya es más rica y 'compra' más ocio: trabaja menos.")])


def monopsonio():
    fg = Fig("Trabajadores (L)", "Salario", (0, 125), (0, 25))
    fg.f(lambda L: 20 - 0.1 * L, 0, 120, "VPMgL", color=AZUL, at=-1, dy=-8)
    fg.f(lambda L: 2 + 0.1 * L, 0, 120, "Oferta (w)", color=ROJO, at=-1, dy=-8, align="right")
    fg.f(lambda L: 2 + 0.2 * L, 0, 105, "Costo marginal del trabajo", color=MORADO, at=-1, dy=-8, align="right")
    fg.pt(60, 14, "CMgL = VPMg", color=MORADO).guide(60, 8, xl="L = 60", yl="w = 8").pt(60, 8, "M")
    fg.guide(90, 11, xl="L = 90").pt(90, 11, "Competencia", color=VERDE)
    fg.seg(0, 11, 90, 11, color=VERDE, dash=False, w=2.5).txt(0, 11, "Salario mínimo = 11", align="left", dx=4, dy=-8, color=VERDE, bold=True)
    return F("Monopsonio y salario mínimo", [("", fg,
             "El monopsonista contrata donde el costo marginal del trabajo iguala el VPMg (60 trabajadores) y paga solo lo que pide la oferta: 8. Un salario mínimo de 11 vuelve horizontal el costo marginal hasta L = 90: suben a la vez el salario y el empleo.")])


def salario_minimo():
    fg = Fig("Trabajadores (miles)", "Salario", (0, 160), (0, 22))
    fg.f(lambda L: 20 - 0.1 * L, 0, 150, "Demanda", color=AZUL, at=-1, dy=-8)
    fg.f(lambda L: 2 + 0.08 * L, 0, 150, "Oferta", color=ROJO, at=-1, dy=-8, align="right")
    fg.pt(100, 10, "E", color=GRIS).seg(0, 13, 160, 13, color=MORADO, dash=False, w=2.5).txt(0, 13, "Salario mínimo = 13", align="left", dx=4, dy=-9, color=MORADO, bold=True)
    fg.seg(70, 13, 137.5, 13, color=NARANJA, dash=False, w=6).txt(104, 13, "Desempleo = 67,5", dy=14, bold=True, color="#b45309")
    fg.guide(70, 13, xl="70").guide(137.5, 13, xl="137,5")
    return F("Salario mínimo en un mercado laboral competitivo", [("", fg,
             "Por encima del equilibrio (10), un mínimo de 13 reduce la contratación de 100 a 70 y atrae a 137,5 personas a buscar trabajo. En economías con alta informalidad, parte de ese excedente termina en empleos informales.")])


def lorenz_fig():
    fg = Fig("% acumulado de la población", "% acumulado del ingreso", (0, 100), (0, 100))
    fg.f(lambda x: x, 0, 100, "Igualdad perfecta", color=GRIS, dash=True, at=60, dx=8, dy=-6)
    p = np.linspace(0, 100, 6)
    for shares, lab, c in [([8, 13, 18, 23, 38], "Lorenz A (Gini ≈ 0,29)", AZUL), ([4, 8, 12, 20, 56], "Lorenz B (Gini ≈ 0,48)", ROJO)]:
        acc = np.insert(np.cumsum(shares), 0, 0)
        fg.line(p, acc, lab, color=c, at=3, dx=8, dy=10)
    fg.area(p, p, np.insert(np.cumsum([4, 8, 12, 20, 56]), 0, 0), color=ROJO, op=0.12)
    return F("Curvas de Lorenz y coeficiente de Gini", [("", fg,
             "La curva B está más lejos de la diagonal: el 20% más rico concentra el 56% del ingreso. El Gini es el área sombreada (entre la diagonal y la curva) dividida por el área total bajo la diagonal.")])


# =============================================================================
# MÓDULO 8
# =============================================================================
def edgeworth():
    fg = Fig("Bien x de A  →            (← bien x de B)", "Bien y de A", (0, 10), (0, 10))
    fg.f(lambda x: 16 / x, 1.6, 10, "Curva de A", color=AZUL, at=0, dx=8)
    fg.f(lambda x: 10 - 16 / (10 - x), 0, 8.4, "Curva de B", color=ROJO, at=0, dx=8, dy=10)
    xs = np.linspace(2, 8, 60)
    fg.area(xs, 16 / xs, 10 - 16 / (10 - xs), color=VERDE, op=0.25, label="Lente: ambos ganan", lx=5, ly=4.2)
    fg.seg(0, 0, 10, 10, color=MORADO, dash=False, w=3).txt(8.8, 8.8, "Curva de contrato", color=MORADO, bold=True, dx=-8, align="right")
    fg.pt(8, 2, "W: dotación inicial", color=NEGRO).pt(5, 5, "Asignación Pareto eficiente", color=MORADO, dx=8)
    fg.txt(9.9, 9.6, "Origen de B", align="right", bold=True, color=ROJO).txt(0.1, 0.4, "Origen de A", align="left", bold=True, color=AZUL)
    return F("Caja de Edgeworth: intercambio y eficiencia de Pareto", [("", fg,
             "A mide desde la esquina inferior izquierda y B desde la superior derecha. En la dotación W las curvas de indiferencia se cruzan: cualquier punto del lente verde mejora a ambos. La curva de contrato reúne los puntos donde TMS_A = TMS_B: allí ya no se puede mejorar a uno sin empeorar al otro.")])


def externalidad_negativa():
    fg = Fig("Cantidad", "Precio / costo", (0, 105), (0, 110))
    fg.f(lambda q: 100 - q, 0, 100, "D = BMg", color=AZUL, at=-1, dy=-8)
    fg.f(lambda q: 10 + q, 0, 95, "CMg privado", color=ROJO, at=-1, dy=-8, align="right")
    fg.f(lambda q: 30 + q, 0, 78, "CMg social", color=MORADO, at=-1, dy=-8, align="right")
    q = np.linspace(35, 45, 20)
    fg.area(q, 30 + q, 100 - q, color=NARANJA, op=0.55, label="PIE", lx=42, ly=63)
    fg.guide(45, 55, xl="45").guide(35, 65, xl="35").pt(45, 55, "M: mercado").pt(35, 65, "S: óptimo", color=MORADO, dx=-8, align="right")
    fg.seg(45, 55, 45, 75, color=NEGRO, dash=False, w=2).txt(45, 70, "Costo externo = 20", dx=6, align="left", bold=True)
    return F("Externalidad negativa", [("", fg,
             "El productor solo considera su costo privado y produce 45. La sociedad también paga el daño externo (20 por unidad), así que el óptimo es 35. El triángulo es la pérdida de eficiencia; un impuesto pigouviano de 20 lleva el mercado al óptimo.")])


def externalidad_positiva():
    fg = Fig("Cantidad (vacunas)", "Precio / beneficio", (0, 125), (0, 125))
    fg.f(lambda q: 100 - q, 0, 100, "BMg privado (D)", color=AZUL, at=0, dx=8, dy=-8)
    fg.f(lambda q: 120 - q, 0, 120, "BMg social", color=VERDE, at=0, dx=8, dy=-8)
    fg.f(lambda q: 10 + q, 0, 105, "CMg", color=ROJO, at=-1, dy=-8, align="right")
    q = np.linspace(45, 55, 20)
    fg.area(q, 120 - q, 10 + q, color=NARANJA, op=0.55)
    fg.txt(52, 82, "PIE", bold=True, color="#b45309")
    fg.guide(45, 55, xl="45").guide(55, 65, xl="55").pt(45, 55, "M: mercado", dx=-8, dy=14, align="right").pt(55, 65, "S: óptimo", color=VERDE)
    return F("Externalidad positiva", [("", fg,
             "Quien se vacuna también protege a otros, pero solo considera su beneficio privado: el mercado produce 45, menos que el óptimo social de 55. Un subsidio pigouviano igual al beneficio externo (20) corrige la falla.")])


def bien_publico():
    fg = Fig("Cantidad del bien público (p. ej., luminarias)", "Beneficio marginal / costo", (0, 50), (0, 105))
    fg.f(lambda q: 60 - 2 * q, 0, 30, "BMg Ana", color=AZUL, at=0, dx=8, dy=10)
    fg.f(lambda q: 40 - q, 0, 40, "BMg Beto", color=MORADO, at=0, dx=8, dy=-8)
    qs = np.linspace(0, 40, 200)
    fg.line(qs, np.where(qs <= 30, 100 - 3 * qs, 40 - qs), "Σ BMg (suma vertical)", color=VERDE, at=0, dx=8, w=4)
    fg.seg(0, 40, 50, 40, color=ROJO, dash=False, w=2.5).txt(50, 40, "CMg = 40", align="right", dy=-9, color=ROJO, bold=True)
    fg.guide(20, 40, xl="Q* = 20").pt(20, 40, "Óptimo de Samuelson")
    return F("Provisión eficiente de un bien público", [("", fg,
             "Como todos consumen la misma cantidad, se suman las valoraciones de forma vertical (no horizontal como en un bien privado). El óptimo está donde la suma de beneficios marginales iguala el costo marginal: 20 unidades. Sin coordinación, cada uno esperaría que el otro pague.")])


# =============================================================================
# MÓDULO 10
# =============================================================================
def crecimiento_compuesto():
    fg = Fig("Años", "Ingreso per cápita (año 0 = 100)", (0, 52), (0, 3100))
    for g, c in [(1, GRIS), (3.5, AZUL), (7, VERDE)]:
        fg.f(lambda t, g=g: 100 * (1 + g / 100) ** t, 0, 50, f"{g}% anual".replace(".", ","), color=c, at=-1, dy=-8, align="right")
    fg.seg(0, 200, 52, 200).txt(30, 200, "Duplicación (200)", dy=14, color="#374151")
    fg.pt(70 / 3.5, 200, "20 años", color=AZUL).pt(70 / 7, 200, "10 años", color=VERDE, dy=14)
    return F("El poder del crecimiento compuesto", [("", fg,
             "En 50 años, crecer al 1% multiplica el ingreso por 1,6; al 3,5% por 5,6; al 7% por 29. La regla del 70 indica cuándo se duplica cada serie.")])


def funcion_produccion_agregada():
    fg = Fig("Capital por trabajador (k)", "Producto por trabajador (y)", (0, 22), (0, 5))
    fg.f(lambda k: k ** (1 / 3), 0, 21, "y = A·k^α (A = 1)", color=AZUL, at=-1, dy=-8, align="right")
    fg.f(lambda k: 1.3 * k ** (1 / 3), 0, 21, "Mayor productividad (A = 1,3)", color=VERDE, at=-1, dy=-8, align="right")
    fg.pt(1, 1, "Δy grande", color=ROJO).pt(15, 15 ** (1 / 3), "Δy pequeño", color=ROJO, dy=14)
    return F("Función de producción agregada por trabajador", [("", fg,
             "Por los rendimientos decrecientes, cada unidad adicional de capital aumenta cada vez menos el producto. Un aumento de la productividad total (A) desplaza toda la curva hacia arriba.")])


def solow_diagrama():
    a, nd = 1 / 3, 0.06
    kss = lambda s: (s / nd) ** 1.5

    def base():
        fg = Fig("Capital por trabajador (k)", "", (0, 22), (0, 3))
        fg.f(lambda k: k ** a, 0, 21, "f(k)", color=GRIS, at=-1, dy=-8, align="right")
        fg.f(lambda k: nd * k, 0, 21, "(n + δ)k", color=ROJO, at=-1, dy=10, align="right")
        return fg
    p1 = base()
    p2 = base().f(lambda k: 0.25 * k ** a, 0, 21, "s·f(k)", color=VERDE, at=-1, dy=-8, align="right")
    p2.guide(kss(0.25), nd * kss(0.25), xl="k* = 8,5").pt(kss(0.25), nd * kss(0.25), "Estado estacionario")
    p2.arrow(2, 0.08, 6.5, 0.08, color=VERDE).arrow(20, 0.08, 10.5, 0.08, color=ROJO)
    p3 = base().f(lambda k: 0.25 * k ** a, 0, 21, "s₁·f(k)", color=VERDE, at=-1, dy=14, align="right")
    p3.f(lambda k: 0.3 * k ** a, 0, 21, "s₂·f(k)", color=TEAL, at=-1, dy=-8, align="right")
    p3.pt(kss(0.25), nd * kss(0.25), "k₁*").pt(kss(0.3), nd * kss(0.3), "k₂*", color=TEAL).arrow(kss(0.25) + 0.3, 0.3, kss(0.3) - 0.3, 0.3, color=TEAL)
    return F("El diagrama de Solow", [
        ("Producción y reposición", p1, "La producción por trabajador f(k) tiene rendimientos decrecientes. La recta (n + δ)k es la inversión necesaria para reponer el capital depreciado y equipar a los nuevos trabajadores."),
        ("Estado estacionario", p2, "La inversión s·f(k) corta la recta de reposición en k*. A la izquierda, la inversión supera la reposición y k crece; a la derecha, k disminuye. La economía converge a k* = 8,5."),
        ("Aumento del ahorro", p3, "Si la tasa de ahorro sube de 25% a 30%, la curva de inversión se desplaza hacia arriba y el nuevo estado estacionario tiene más capital e ingreso. El crecimiento es transitorio mientras se pasa de k₁* a k₂*."),
    ])


def regla_oro():
    a, nd = 1 / 3, 0.06
    s = np.linspace(0.01, 0.95, 200)
    c = (1 - s) * (s / nd) ** (a / (1 - a))
    fg = Fig("Tasa de ahorro (s)", "Consumo por trabajador en estado estacionario", (0, 1), (0, 1.8))
    fg.line(s, c, "c*", color=VERDE, at=150, dy=-8)
    s0 = 1 / 3
    fg.guide(s0, (1 - s0) * (s0 / nd) ** 0.5, xl="s oro = α = 1/3").pt(s0, (1 - s0) * (s0 / nd) ** 0.5, "Regla de oro")
    return F("La regla de oro de la acumulación de capital", [("", fg,
             "Con poco ahorro hay poco capital y poco consumo; con demasiado ahorro casi todo se dedica a reponer capital. El consumo de estado estacionario es máximo cuando s = α.")])


# =============================================================================
# MÓDULOS 11 y 12
# =============================================================================
def fondos_prestables():
    def base():
        return Fig("Fondos prestables (S, I)", "Tasa de interés real (%)", (0, 320), (0, 10)) \
            .f(lambda Q: (Q - 100) / 20, 100, 300, "S (ahorro)", color=ROJO, at=-1, dy=-8, align="right") \
            .f(lambda Q: (300 - Q) / 30, 60, 300, "I (inversión)", color=AZUL, at=0, dx=8)
    p1 = base().guide(180, 4, xl="180", yl="r = 4%").pt(180, 4, "E")
    p2 = base().f(lambda Q: (Q - 50) / 20, 50, 250, "S₂ (con déficit)", color=MORADO, at=-1, dy=-8, align="right")
    p2.guide(150, 5, xl="150", yl="r = 5%").pt(180, 4, "E₁", color=GRIS).pt(150, 5, "E₂", color=MORADO)
    p2.arrow(175, 6.5, 135, 6.5, color=MORADO).txt(155, 6.5, "↓ ahorro público", dy=-10, color=MORADO, bold=True)
    return F("El mercado de fondos prestables", [
        ("Equilibrio", p1, "El ahorro (oferta de fondos) crece con la tasa de interés real; la inversión (demanda de fondos) decrece. En equilibrio, r = 4% y se ahorran e invierten 180."),
        ("Déficit fiscal y desplazamiento", p2, "Un déficit reduce el ahorro nacional: la oferta se desplaza a la izquierda. La tasa sube a 5% y la inversión privada cae de 180 a 150: es el efecto desplazamiento."),
    ])


def bono_precio():
    r = np.linspace(1, 25, 120)
    price = lambda i: sum(0.09 * 1e6 / (1 + i / 100) ** t for t in range(1, 6)) + 1e6 / (1 + i / 100) ** 5
    fg = Fig("Tasa de interés de mercado (%)", "Precio del bono (miles de pesos)", (0, 26), (500, 1450))
    fg.line(r, [price(i) / 1000 for i in r], "Precio", color=AZUL, at=-1, dy=-8, align="right")
    fg.seg(0, 1000, 26, 1000).txt(26, 1000, "Valor nominal (a la par)", align="right", dy=-9, color="#374151")
    fg.pt(9, 1000, "Tasa = cupón (9%)").pt(11, price(11) / 1000, "11%: bajo la par", color=ROJO, dy=14)
    return F("Relación inversa entre tasa de interés y precio de un bono (cupón 9%, 5 años)", [("", fg,
             "El precio de un bono es el valor presente de sus pagos. Si la tasa de mercado sube por encima del cupón, el bono se vende bajo la par; si baja, sobre la par.")])


def mercado_dinero():
    def base():
        return Fig("Saldos monetarios reales (M/P)", "Tasa de interés (%)", (600, 1500), (0, 8)) \
            .f(lambda m: 12 - 0.008 * m, 625, 1450, "L(r, Y)", color=AZUL, at=-1, dy=-8, align="right")
    p1 = base().seg(1000, 0, 1000, 7.5, color=ROJO, dash=False, w=3).txt(1000, 7.5, "M/P", dy=-8, color=ROJO, bold=True).pt(1000, 4, "E: r = 4%")
    p2 = base().seg(1000, 0, 1000, 7.5, color=GRIS, dash=False, w=2).seg(1200, 0, 1200, 7.5, color=VERDE, dash=False, w=3)
    p2.txt(1200, 7.5, "M'/P", dy=-8, color=VERDE, bold=True).pt(1000, 4, "E₁", color=GRIS).pt(1200, 2.4, "E₂: r = 2,4%", color=VERDE).arrow(1020, 6, 1180, 6, color=VERDE)
    return F("El mercado de dinero", [
        ("Equilibrio", p1, "La oferta real de dinero la fija el banco central (vertical). La demanda baja con la tasa de interés, porque la tasa es el costo de oportunidad de tener dinero."),
        ("Expansión monetaria", p2, "Si aumenta la oferta de dinero, para que el público quiera tener esos saldos adicionales la tasa de interés debe bajar: de 4% a 2,4%."),
    ])


# =============================================================================
# MÓDULO 13
# =============================================================================
def ciclo():
    t = np.linspace(0, 20, 400)
    pot = 100 * 1.025 ** t
    act = pot * (1 + 0.04 * np.sin(t * 2 * np.pi / 8))
    fg = Fig("Tiempo (años) — ilustrativo", "PIB real", (0, 20), (90, 175))
    fg.area(t, pot, act, color=NARANJA, op=0.2)
    fg.line(t, pot, "PIB potencial (tendencia)", color=GRIS, dash=True, at=70, dy=22, align="left")
    fg.line(t, act, "PIB observado", color=AZUL, at=-1, dy=-10, align="right")
    for x, lab in [(2, "Pico"), (6, "Valle"), (10, "Pico"), (14, "Valle")]:
        fg.pt(x, 100 * 1.025 ** x * (1 + 0.04 * np.sin(x * 2 * np.pi / 8)), lab, color=MORADO, dy=-12 if lab == "Pico" else 14)
    fg.txt(4, 101, "Contracción", bold=True, color=ROJO).txt(8, 128, "Expansión", bold=True, color=VERDE)
    return F("El ciclo económico y la brecha del producto (esquema)", [("", fg,
             "El PIB observado fluctúa alrededor de su tendencia de largo plazo (el potencial). El área sombreada es la brecha del producto: positiva en los auges y negativa en las recesiones.")])


def cruz_keynesiana():
    def base():
        return Fig("Ingreso (Y)", "Gasto planeado (E)", (900, 1800), (900, 1800)) \
            .f(lambda y: y, 900, 1780, "45°: Y = E", color=GRIS, at=-1, dy=-8, align="right") \
            .f(lambda y: 337.5 + 0.75 * y, 900, 1780, "E₁ = C + I + G", color=AZUL, at=0, dx=8, dy=-10, align="left")
    p1 = base().guide(1350, 1350, xl="Y* = 1.350").pt(1350, 1350, "E")
    p2 = base().f(lambda y: 387.5 + 0.75 * y, 900, 1780, "E₂ (ΔG = 50)", color=VERDE, at=0, dx=8, dy=-10, align="left")
    p2.guide(1350, 1350, xl="1.350").guide(1550, 1550, xl="1.550").pt(1350, 1350, "E₁", color=GRIS).pt(1550, 1550, "E₂", color=VERDE)
    p2.arrow(1360, 1320, 1540, 1320, color=VERDE).txt(1450, 1320, "ΔY = 200 = 4 × 50", dy=14, bold=True, color=VERDE)
    return F("La cruz keynesiana (c = 0,75)", [
        ("Equilibrio", p1, "El equilibrio está donde el gasto planeado iguala el ingreso, sobre la recta de 45°: Y* = 1.350."),
        ("El multiplicador", p2, "Si el gasto público sube 50, la recta de gasto se desplaza 50 hacia arriba, pero el ingreso aumenta 200: el multiplicador es 1/(1 − 0,75) = 4."),
    ])


def is_lm():
    def base(): return Fig("Producto (Y)", "Tasa de interés (r, %)", (900, 2000), (0, 9))
    IS = lambda Y, A=1700: (A - Y) / 100
    LM = lambda Y, M=1000: (Y - M) / 100
    p1 = base().f(IS, 900, 1700, "IS", color=AZUL, at=0, dx=8)
    p2 = base().f(LM, 1000, 1900, "LM", color=ROJO, at=-1, dy=-8, align="right")
    p3 = base().f(IS, 900, 1700, "IS", color=AZUL, at=0, dx=8).f(LM, 1000, 1900, "LM", color=ROJO, at=-1, dy=-8, align="right").guide(1350, 3.5, xl="1.350", yl="3,5").pt(1350, 3.5, "E")
    p4 = base().f(IS, 900, 1700, "IS₁", color=AZUL, at=0, dx=8).f(lambda Y: IS(Y, 2100), 1200, 2000, "IS₂", color=VERDE, at=0, dx=8)
    p4.f(LM, 1000, 1900, "LM", color=ROJO, at=-1, dy=-8, align="right").pt(1350, 3.5, "E₁", color=GRIS).pt(1550, 5.5, "E₂", color=VERDE).guide(1550, 5.5, xl="1.550", yl="5,5")
    p5 = base().f(IS, 900, 1700, "IS", color=AZUL, at=0, dx=8).f(LM, 1000, 1900, "LM₁", color=ROJO, at=-1, dy=-8, align="right")
    p5.f(lambda Y: LM(Y, 1200), 1200, 2000, "LM₂", color=VERDE, at=-1, dy=-8, align="right").pt(1350, 3.5, "E₁", color=GRIS).pt(1450, 2.5, "E₂", color=VERDE).guide(1450, 2.5, xl="1.450", yl="2,5")
    return F("El modelo IS-LM", [
        ("Curva IS", p1, "Equilibrio en el mercado de bienes: una tasa de interés más baja estimula la inversión y el producto. Por eso la IS tiene pendiente negativa."),
        ("Curva LM", p2, "Equilibrio en el mercado de dinero: con más ingreso se demanda más dinero y, con la oferta fija, la tasa de interés sube. Por eso la LM tiene pendiente positiva."),
        ("Equilibrio", p3, "Solo en E están en equilibrio ambos mercados a la vez: Y = 1.350 y r = 3,5%."),
        ("Política fiscal expansiva", p4, "Si G sube 100, la IS se desplaza a la derecha. El producto sube a 1.550, menos que en la cruz keynesiana (1.750), porque la tasa sube a 5,5% y desplaza inversión."),
        ("Política monetaria expansiva", p5, "Si la oferta real de dinero sube a 1.200, la LM se desplaza a la derecha: la tasa baja a 2,5% y el producto sube a 1.450."),
    ])


def da_oa():
    def base(): return Fig("Producto (Y)", "Nivel de precios (P)", (60, 140), (60, 140)) \
        .seg(100, 60, 100, 140, color=NEGRO, dash=False, w=3).txt(100, 138, "OALP", dx=6, align="left", bold=True)
    da = lambda a: (lambda Y: a - Y)
    oa = lambda s: (lambda Y: Y + s)
    p1 = base().f(da(200), 62, 138, "DA", color=AZUL, at=-1, dy=-8, align="right").f(oa(0), 62, 138, "OACP", color=ROJO, at=-1, dy=-8, align="right").pt(100, 100, "E")
    p2 = base().f(da(200), 62, 138, "DA₁", color=GRIS, at=-1, dy=-8, align="right").f(da(180), 62, 118, "DA₂", color=AZUL, at=-1, dy=-8, align="right")
    p2.f(oa(0), 62, 138, "OACP₁", color=ROJO, at=-1, dy=-8, align="right").f(oa(-20), 80, 138, "OACP₂", color=NARANJA, dash=True, at=-1, dy=-8, align="right")
    p2.pt(100, 100, "A", color=GRIS).pt(90, 90, "B: corto plazo", color=AZUL).pt(100, 80, "C: largo plazo", color=NARANJA)
    p3 = base().f(da(200), 62, 138, "DA", color=AZUL, at=-1, dy=-8, align="right").f(oa(0), 62, 138, "OACP₁", color=GRIS, at=-1, dy=-8, align="right")
    p3.f(oa(20), 62, 118, "OACP₂", color=ROJO, at=-1, dy=-8, align="right").pt(100, 100, "A", color=GRIS).pt(90, 110, "B: estanflación", color=ROJO)
    return F("Demanda agregada y oferta agregada", [
        ("Equilibrio de largo plazo", p1, "La DA, la OACP y la OALP se cruzan en E: el producto está en su potencial (100) y no hay presiones inflacionarias ni deflacionarias."),
        ("Caída de la demanda", p2, "Una caída de la confianza desplaza la DA a la izquierda. En el corto plazo, el producto y los precios bajan (B). Con el tiempo, salarios y precios se ajustan, la OACP baja y la economía regresa al potencial con precios más bajos (C)."),
        ("Choque negativo de oferta", p3, "Un alza del petróleo desplaza la OACP hacia arriba: el producto cae y los precios suben a la vez (estanflación). Si la política expande la DA para recuperar el producto, los precios suben todavía más."),
    ])


# =============================================================================
# MÓDULO 14
# =============================================================================
def taylor_fig():
    fg = Fig("Inflación (%)", "Tasa de política (%)", (0, 12), (0, 18))
    fg.f(lambda p: 2 + p + 0.5 * (p - 3), 0, 11.5, "Regla de Taylor (pendiente 1,5)", color=AZUL, at=-1, dy=-8, align="right")
    fg.f(lambda p: p, 0, 11.5, "Tasa real = 0 (pendiente 1)", color=GRIS, dash=True, at=-1, dy=12, align="right")
    fg.guide(3, 5, xl="π* = 3", yl="i = 5").pt(3, 5, "Meta").guide(6, 9.5, xl="π = 6", yl="i = 9,5").pt(6, 9.5, "Inflación alta", color=ROJO)
    return F("La regla de Taylor (r* = 2%, π* = 3%, brecha = 0)", [("", fg,
             "Ante 3 puntos más de inflación (de 3% a 6%), la regla sube la tasa 4,5 puntos (de 5% a 9,5%). Como la tasa sube más que la inflación, la tasa real aumenta y la política se vuelve contractiva.")])


def phillips():
    fg = Fig("Desempleo (%)", "Inflación (%)", (4, 16), (-1, 12))
    fg.f(lambda u: 3 - 0.8 * (u - 10), 4.5, 15.5, "CP (πᵉ = 3%)", color=AZUL, at=0, dx=8, dy=12)
    fg.f(lambda u: 6 - 0.8 * (u - 10), 4.5, 15.5, "CP (πᵉ = 6%)", color=ROJO, at=0, dx=8, dy=-10)
    fg.seg(10, -1, 10, 12, color=NEGRO, dash=False, w=3).txt(10, 11.5, "Phillips de largo plazo", dx=6, align="left", bold=True)
    fg.pt(10, 3, "A").pt(8, 4.6, "B", color=AZUL).pt(8, 7.6, "C", color=ROJO).pt(10, 6, "D", color=ROJO)
    fg.arrow(9.8, 3.2, 8.2, 4.4, color=AZUL).arrow(8, 4.9, 8, 7.3, color=ROJO).arrow(8.2, 7.4, 9.8, 6.2, color=ROJO)
    return F("Curvas de Phillips de corto y largo plazo", [("", fg,
             "Desde A, una expansión baja el desempleo a 8% con más inflación (B). Cuando las expectativas se ajustan, la curva de corto plazo sube: para mantener 8% de desempleo se necesita aún más inflación (C). Si la política se retira, la economía vuelve a la tasa natural con inflación más alta (D).")])


def deuda_tray():
    fg = Fig("Años", "Deuda / PIB (%)", (0, 31), (20, 110))
    for r, g, lab, c in [(0.04, 0.03, "r > g: r = 4%, g = 3%", ROJO), (0.02, 0.04, "r < g: r = 2%, g = 4%", VERDE)]:
        b = [0.55]
        for _ in range(30):
            b.append((1 + r) / (1 + g) * b[-1])
        fg.line(np.arange(31), np.array(b) * 100, lab, color=c, at=-1, dy=-10 if r > g else 16, align="right")
    fg.seg(0, 55, 31, 55).txt(31, 55, "Deuda inicial 55%", align="right", dy=-8, color="#374151")
    return F("Dinámica de la deuda con balance primario cero", [("", fg,
             "Si la tasa de interés real supera el crecimiento, la deuda crece por sí sola y se necesita superávit primario para estabilizarla. Si el crecimiento supera la tasa, la razón deuda/PIB se reduce aunque no haya superávit.")])


# =============================================================================
# MÓDULO 15
# =============================================================================
def mercado_divisas():
    def base(): return Fig("Dólares transados (millones)", "Pesos por dólar (TRM)", (0, 105), (3000, 5000)) \
        .f(lambda Q: 5000 - 20 * Q, 0, 95, "Demanda de USD (importadores, deudores)", color=AZUL, at=-1, dy=-10, align="right") \
        .f(lambda Q: 3000 + 20 * Q, 0, 95, "Oferta de USD (exportadores, IED)", color=ROJO, at=-1, dy=-8, align="right")
    p1 = base().guide(50, 4000, yl="4.000").pt(50, 4000, "E")
    p2 = base().f(lambda Q: 2600 + 20 * Q, 20, 100, "Oferta tras auge petrolero", color=VERDE, at=-1, dy=12, align="right")
    p2.pt(50, 4000, "E₁", color=GRIS).pt(60, 3800, "E₂", color=VERDE).guide(60, 3800, yl="3.800").arrow(52, 3700, 66, 3700, color=VERDE)
    return F("El mercado de divisas", [
        ("Equilibrio", p1, "La TRM es el precio del dólar en pesos. La demanda de dólares viene de importadores y de quienes pagan deudas externas; la oferta, de exportadores, remesas e inversión extranjera."),
        ("Auge petrolero", p2, "Si sube el precio del petróleo entran más dólares: la oferta se desplaza a la derecha y la TRM baja de 4.000 a 3.800 (el peso se aprecia)."),
    ])


def mundell_fleming():
    def base(): return Fig("Producto (Y)", "Tipo de cambio e (unidades de moneda extranjera por peso)", (0, 10), (0, 10))
    p1 = base().f(lambda y: 9 - y, 1, 8.5, "IS*₁", color=AZUL, at=0, dx=8).f(lambda y: 11 - y, 3, 9.5, "IS*₂", color=VERDE, at=0, dx=8)
    p1.seg(5, 0, 5, 9.5, color=ROJO, dash=False, w=3).txt(5, 9.5, "LM*", dx=6, align="left", color=ROJO, bold=True)
    p1.pt(5, 4, "E₁", color=GRIS).pt(5, 6, "E₂", color=VERDE).arrow(5.2, 4.2, 5.2, 5.8, color=VERDE)
    p2 = base().f(lambda y: 9 - y, 1, 8.5, "IS*", color=AZUL, at=0, dx=8)
    p2.seg(5, 0, 5, 9.5, color=GRIS, dash=False, w=2).seg(6.5, 0, 6.5, 9.5, color=VERDE, dash=False, w=3)
    p2.txt(5, 9.5, "LM*₁", dx=-6, align="right").txt(6.5, 9.5, "LM*₂", dx=6, align="left", color=VERDE, bold=True)
    p2.pt(5, 4, "E₁", color=GRIS).pt(6.5, 2.5, "E₂", color=VERDE).arrow(5.2, 3.8, 6.3, 2.7, color=VERDE)
    return F("Modelo Mundell-Fleming con tipo de cambio flexible", [
        ("Política fiscal", p1, "Más gasto desplaza la IS* a la derecha. Como la tasa de interés está fijada por el mundo, el ajuste ocurre en el tipo de cambio: la moneda se aprecia, caen las exportaciones netas y el producto no cambia."),
        ("Política monetaria", p2, "Más dinero desplaza la LM* a la derecha: la moneda se deprecia, suben las exportaciones netas y el producto aumenta. Con tipo flexible, la política monetaria es la eficaz."),
    ], nota="Nota: el modelo usa la convención de los textos (e = moneda extranjera por unidad de moneda local), así que una subida de e es una APRECIACIÓN. La TRM colombiana usa la convención inversa (pesos por dólar).")


def arancel_fig():
    fg = Fig("Cantidad", "Precio", (0, 105), (0, 70))
    fg.f(lambda q: 100 - q, 30, 100, "D interna", color=AZUL, at=-1, dy=-8, align="right").f(lambda q: q, 0, 68, "S interna", color=ROJO, at=-1, dy=-8)
    fg.seg(0, 20, 105, 20, color=GRIS, dash=False, w=2.5).txt(105, 20, "Precio mundial = 20", align="right", dy=12, color="#374151", bold=True)
    fg.seg(0, 30, 105, 30, color=MORADO, dash=False, w=2.5).txt(105, 30, "Precio + arancel = 30", align="right", dy=-9, color=MORADO, bold=True)
    q = np.linspace(20, 30, 20)
    fg.area(q, q, 30, color=ROJO, op=0.3)                 # parte de A: por encima de la oferta
    fg.area(np.linspace(0, 20, 10), 20, 30, color=ROJO, op=0.3, label="A", lx=10, ly=25)
    fg.area(q, 20, q, color=NARANJA, op=0.6, label="B", lx=27, ly=22.3)   # bajo la oferta: costo > precio mundial
    fg.rect(30, 70, 20, 30, color=VERDE, op=0.35, label="C = recaudo", lx=50, ly=25)
    qd = np.linspace(70, 80, 20)
    fg.area(qd, 20, 100 - qd, color=NARANJA, op=0.6, label="D", lx=73, ly=24)
    for x, lab in [(20, "20"), (30, "30"), (70, "70"), (80, "80")]:
        fg.seg(x, 0, x, 30 if x in (30, 70) else 20).txt(x, 0, lab, dy=-8, color="#374151", size=11)
    return F("Efectos de bienestar de un arancel", [("", fg,
             "El arancel sube el precio interno de 20 a 30. Los consumidores pierden A + B + C + D; los productores ganan A; el Estado recauda C. B (sobreproducción local) y D (menor consumo) son la pérdida neta de eficiencia. Las importaciones caen de 60 a 40.")])


# =============================================================================
# Registro y renderizado
# =============================================================================
FIGURAS = {k: v for k, v in globals().items() if callable(v) and not k.startswith("_")
           and k not in {"Fig", "F", "D", "S", "render"} and v.__module__ == __name__}


def _configure(c):
    return c.configure_view(strokeWidth=0).configure_axis(labelFontSize=11, titleFontSize=12, domainColor="#374151",
                                                          tickColor="#374151", titleColor="#374151")


def render(name, numero=""):
    fn = FIGURAS.get(name)
    if not fn:
        return
    spec = fn()
    st.markdown(f"<div class='fig-title'>📈 Figura {numero}. {spec['titulo']}</div>", unsafe_allow_html=True)
    with st.container(border=True):
        if "svg" in spec:
            st.markdown(spec["svg"], unsafe_allow_html=True)
            if spec.get("nota"):
                st.caption(spec["nota"])
            return
        pasos = spec["pasos"]
        i = 0
        if len(pasos) > 1:
            i = st.select_slider("Construye la gráfica paso a paso", options=list(range(len(pasos))), value=0,
                                 format_func=lambda k: f"Paso {k + 1}: {pasos[k][0]}", key=f"fig_{name}_{numero}")
        titulo, figs, texto = pasos[i]
        if len(figs) == 1:
            chart = _configure(figs[0].chart().properties(width="container"))
            cols = st.columns([1, 2.6]) if spec.get("tabla") is not None else [None]
            if cols[0] is not None:
                with cols[0]:
                    st.caption("Tabla")
                    st.dataframe(spec["tabla"], width="stretch")
                with cols[1]:
                    st.altair_chart(chart, width="stretch")
            else:
                st.altair_chart(chart, width="stretch")
        else:
            w = 640 // len(figs) if len(figs) > 2 else 320
            chart = _configure(alt.hconcat(*[f.chart(width=f.w or w) for f in figs], spacing=30))
            st.altair_chart(chart, width="content")
        if texto:
            prefijo = f"**Paso {i + 1}. {titulo}.** " if len(pasos) > 1 else ""
            st.markdown(f"{prefijo}{texto}")
        if spec.get("nota"):
            st.caption(spec["nota"])
