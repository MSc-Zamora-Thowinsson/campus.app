"""Figuras didácticas del curso de Bioestadística.

Diagramas en SVG y gráficas paso a paso con el motor de figuras del campus.
Los datos simulados usan semillas fijas; los reales salen de statsmodels.
"""
import math
from statistics import NormalDist

import numpy as np

from figuras import Fig, F, FIGURAS, AZUL, ROJO, VERDE, NARANJA, MORADO, TEAL, GRIS, NEGRO
from figuras_est import FigCat, npdf
from figuras_ia import _svg, _box, _arr, _t, _circ, _svgfig

Z = NormalDist()


class FigF(Fig):
    """Figura con ejes opcionalmente sin números (para gráficos de bosque, cronologías y matrices de íconos)."""
    def __init__(self, *a, hx=False, hy=True, **kw):
        super().__init__(*a, **kw)
        self.hx, self.hy = hx, hy

    def _x(self):
        import altair as alt
        if not self.hx:
            return super()._x()
        return alt.X("x:Q", title=self.xt, scale=alt.Scale(domain=self.xd, nice=False, zero=False),
                     axis=alt.Axis(grid=False, labels=False, ticks=False, titlePadding=22))

    def _y(self):
        import altair as alt
        if not self.hy:
            return super()._y()
        return alt.Y("y:Q", title=self.yt, scale=alt.Scale(domain=self.yd, nice=False, zero=False),
                     axis=alt.Axis(grid=False, labels=False, ticks=False, domain=False))


def _co(v, d=2):
    return f"{v:,.{d}f}".replace(",", "|").replace(".", ",").replace("|", ".")


# =============================================================================
# MÓDULO 1
# =============================================================================
def bio_disenos():
    body = (
        _box(205, 10, 290, 44, ["¿El investigador asignó la exposición?"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _arr(300, 56, 170, 96) + _arr(400, 56, 530, 96)
        + _t(205, 78, "Sí", 13, "#166534", True) + _t(495, 78, "No", 13, "#991b1b", True)
        + _box(60, 98, 220, 44, ["Experimental"], "#dcfce7", "#16a34a", "#14532d", 14)
        + _box(420, 98, 220, 44, ["Observacional"], "#dbeafe", "#2563eb", "#1e3a8a", 14)
        + _arr(170, 144, 170, 178) + _box(60, 180, 220, 52, ["¿Aleatoria?", "sí: ensayo aleatorizado", "no: cuasiexperimento"], "#f0fdf4", "#16a34a", "#14532d", 12)
        + _arr(470, 144, 400, 178) + _arr(590, 144, 640, 178)
        + _box(300, 180, 200, 52, ["¿Hay grupo de comparación?", "sí: analítico"], "#eff6ff", "#2563eb", "#1e3a8a", 12)
        + _box(560, 180, 135, 52, ["no: descriptivo", "(casos, series)"], "#f8fafc", "#9ca3af", "#374151", 12)
        + _arr(340, 234, 230, 282) + _arr(400, 234, 400, 282) + _arr(460, 234, 570, 282)
        + _box(130, 284, 190, 58, ["Cohorte", "exposición → desenlace"], "#eff6ff", "#2563eb", "#1e3a8a", 12)
        + _box(330, 284, 150, 58, ["Casos y controles", "desenlace → exposición"], "#eff6ff", "#2563eb", "#1e3a8a", 12)
        + _box(490, 284, 190, 58, ["Transversal", "ambos al mismo tiempo"], "#eff6ff", "#2563eb", "#1e3a8a", 12)
    )
    return _svgfig("Cómo clasificar un estudio en salud", _svg(700, 352, body),
                   "Dos preguntas bastan para la mayoría de los casos: quién decidió la exposición y, si fue la naturaleza o el paciente, en qué dirección se mira el tiempo.")


def bio_cohorte_cc():
    body = (
        _t(350, 22, "Cohorte: se parte de la exposición y se sigue hacia adelante", 14, "#1e3a8a", True)
        + _box(30, 40, 150, 40, ["Expuestos"], "#fee2e2", "#dc2626", "#991b1b", 13)
        + _box(30, 92, 150, 40, ["No expuestos"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _arr(185, 60, 470, 60) + _arr(185, 112, 470, 112)
        + _t(330, 52, "seguimiento en el tiempo", 12, "#374151")
        + _box(480, 40, 190, 40, ["¿enferman? → incidencia"], "#f3f4f6", "#6b7280", "#111827", 12)
        + _box(480, 92, 190, 40, ["¿enferman? → incidencia"], "#f3f4f6", "#6b7280", "#111827", 12)
        + _t(350, 176, "Casos y controles: se parte del desenlace y se mira hacia atrás", 14, "#991b1b", True)
        + _box(520, 194, 150, 40, ["Casos (enfermos)"], "#fee2e2", "#dc2626", "#991b1b", 13)
        + _box(520, 246, 150, 40, ["Controles (sanos)"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _arr(515, 214, 230, 214, red=True) + _arr(515, 266, 230, 266, red=True)
        + _t(370, 206, "se reconstruye la historia", 12, "#374151")
        + _box(30, 194, 190, 40, ["¿estuvieron expuestos?"], "#f3f4f6", "#6b7280", "#111827", 12)
        + _box(30, 246, 190, 40, ["¿estuvieron expuestos?"], "#f3f4f6", "#6b7280", "#111827", 12)
    )
    return _svgfig("La dirección del tiempo en cohortes y casos y controles", _svg(700, 298, body),
                   "La cohorte permite calcular riesgos e incidencias. Los casos y controles son rápidos y baratos para enfermedades raras, pero solo permiten estimar el OR.")


def bio_piramide():
    niveles = [("Revisiones sistemáticas y metaanálisis", "#7c3aed", "#ede9fe"),
               ("Ensayos clínicos aleatorizados", "#2563eb", "#dbeafe"),
               ("Estudios de cohorte", "#0d9488", "#ccfbf1"),
               ("Casos y controles", "#16a34a", "#dcfce7"),
               ("Transversales y ecológicos", "#ca8a04", "#fef9c3"),
               ("Series de casos, opinión de expertos", "#9ca3af", "#f3f4f6")]
    body = ""
    for k, (t, st, fill) in enumerate(niveles):
        y = 30 + k * 46
        hw1, hw2 = 150 + k * 36, 186 + k * 36
        body += f'<polygon points="{380 - hw1},{y} {380 + hw1},{y} {380 + hw2},{y + 42} {380 - hw2},{y + 42}" fill="{fill}" stroke="{st}" stroke-width="2"/>'
        body += _t(380, y + 26, t, 13, NEGRO, True)
    body += _t(380, 318, "De abajo hacia arriba: menos riesgo de sesgo, en general", 12, "#374151", True)
    return _svgfig("La pirámide de la evidencia", _svg(760, 330, body),
                   "Es una guía, no una ley: un ensayo pequeño y mal hecho vale menos que una cohorte grande y cuidadosa. GRADE (Módulo 15) califica la certeza de la evidencia caso por caso.")


# =============================================================================
# MÓDULO 2
# =============================================================================
def bio_dicotomizar():
    fg = Fig("Presión sistólica (mmHg)", "", (120, 160), (0, 4), w=620, h=250, x_raw=True)
    fg.rect(120, 140, 0, 4, color=VERDE, op=0.12).rect(140, 160, 0, 4, color=ROJO, op=0.12)
    fg.seg(140, 0, 140, 4, color=NEGRO, dash=False, w=2).txt(140, 3.75, "punto de corte 140", dx=6, align="left", bold=True)
    for x, y, lab, c in [(122, 2.2, "A: 122", AZUL), (139, 1.5, "B: 139 ", AZUL), (141, 2.5, "C: 141", ROJO), (158, 1.8, "D: 158", ROJO)]:
        fg.pt(x, y, lab, color=c, dx=-8 if x == 139 else (8 if x == 141 else 0), dy=-14, align="right" if x == 139 else ("left" if x == 141 else "center"), size=140)
    fg.txt(130, 0.4, "'normotensos'", color="#166534", bold=True).txt(150, 0.4, "'hipertensos'", color="#991b1b", bold=True)
    return F("Lo que se pierde al dicotomizar", [("", fg,
             "Al partir en 140, B y C quedan en grupos distintos aunque difieren en 2 mmHg, y A y B quedan en el mismo grupo aunque difieren en 17. Se pierde información y potencia (Altman y Royston, 2006).")])


def bio_dinamita():
    rng = np.random.default_rng(3)
    a = np.r_[rng.normal(50, 4, 18), [80, 85]]
    b = rng.normal(53.5, 6, 20)
    l = FigCat("", "Valor", (0, 3), (0, 95), title="Gráfico de 'dinamita'", w=300, h=280)
    r = FigCat("", "Valor", (0, 3), (0, 95), title="Los mismos datos, punto por punto", w=300, h=280)
    for fg, (x, d, c) in [(l, (0.9, a, AZUL)), (l, (2.1, b, NARANJA))]:
        fg.rect(x - 0.4, x + 0.4, 0, d.mean(), color=c, op=0.8).seg(x, d.mean(), x, d.mean() + d.std(ddof=1), color=NEGRO, dash=False, w=2)
    for x, d, c in [(0.9, a, AZUL), (2.1, b, NARANJA)]:
        r.scatter(x + rng.uniform(-0.25, 0.25, len(d)), d, color=c, size=40, op=0.8)
        r.seg(x - 0.35, np.median(d), x + 0.35, np.median(d), color=NEGRO, dash=False, w=3)
    for fg in (l, r):
        fg.txt(0.9, 0, "Grupo A", dy=12, bold=True).txt(2.1, 0, "Grupo B", dy=12, bold=True)
    return F("Mostrar los datos, no solo los promedios", [("", [l, r],
             "Las barras sugieren dos grupos parecidos. Los puntos muestran que la media de A está inflada por dos valores extremos y que la mayoría de A tiene valores menores que B. La línea negra es la mediana.")])


def bio_curva_epidemica():
    casos = [0, 1, 0, 2, 3, 6, 11, 17, 22, 19, 14, 9, 6, 3, 2, 1, 0, 1, 0, 0, 0]
    fg = Fig("Días desde la exposición (el almuerzo)", "Casos nuevos", (-0.7, 20.7), (0, 25), w=620, h=270, x_raw=True)
    for d, c in enumerate(casos):
        if c:
            fg.rect(d - 0.45, d + 0.45, 0, c, color=ROJO, op=0.75)
    fg.arrow(0, 23, 0, 3, color=NEGRO).txt(0.4, 23.5, "exposición común", align="left", bold=True)
    fg.txt(14, 18, "un pico y una cola: fuente común puntual", color="#991b1b", bold=True)
    return F("Una curva epidémica", [("", fg,
             "Casos ilustrativos de un brote por un alimento compartido. La forma de la curva sugiere el tipo de brote: un solo pico indica una fuente común puntual; varias olas separadas por un periodo de incubación sugieren transmisión de persona a persona.")])


def bio_faltantes():
    def fila(y, nombre, desc, flecha, color, fill):
        out = _box(20, y, 110, 54, [nombre], fill, color, color, 16)
        out += _box(150, y + 7, 110, 40, ["Edad"], "#f3f4f6", "#6b7280", "#111827", 12)
        out += _box(300, y + 7, 140, 40, ["Glucemia"], "#f3f4f6", "#6b7280", "#111827", 12)
        out += _box(480, y + 7, 180, 40, ["¿falta la glucemia?"], fill, color, color, 12)
        if flecha == "ninguna":
            out += _t(370, y + 72, "nada la explica: azar puro", 12, "#374151")
        elif flecha == "edad":
            out += f'<path d="M 205 {y + 49} C 260 {y + 86}, 520 {y + 86}, 565 {y + 49}" fill="none" stroke="{color}" stroke-width="2.5" marker-end="url(#ah)"/>'
            out += _t(370, y + 90, "depende de datos observados (la edad)", 12, "#374151")
        else:
            out += f'<path d="M 440 {y + 27} L 478 {y + 27}" stroke="{color}" stroke-width="2.5" marker-end="url(#ah)"/>'
            out += _t(370, y + 72, "depende del propio valor que falta", 12, "#374151")
        return out
    body = (fila(10, "MCAR", "", "ninguna", "#16a34a", "#dcfce7") + fila(110, "MAR", "", "edad", "#ca8a04", "#fef9c3")
            + fila(220, "MNAR", "", "valor", "#dc2626", "#fee2e2"))
    return _svgfig("Tres mecanismos de datos faltantes", _svg(680, 310, body),
                   "Con MCAR los casos completos no sesgan. Con MAR, la imputación múltiple corrige el sesgo si se usan las variables que explican la falta. Con MNAR solo quedan los análisis de sensibilidad.")


# =============================================================================
# MÓDULO 3
# =============================================================================
def bio_banera():
    body = (
        '<path d="M 230 90 L 230 250 Q 230 270 250 270 L 450 270 Q 470 270 470 250 L 470 90" fill="none" stroke="#111827" stroke-width="4"/>'
        + '<rect x="234" y="150" width="232" height="116" fill="#bfdbfe"/>'
        + _t(350, 215, "PREVALENCIA", 18, "#1e3a8a", True) + _t(350, 238, "(casos existentes)", 12, "#1e3a8a")
        + _arr(130, 60, 300, 140) + _box(20, 30, 190, 48, ["Incidencia", "(casos nuevos)"], "#fee2e2", "#dc2626", "#991b1b", 13)
        + _arr(440, 268, 560, 300) + _box(510, 276, 170, 48, ["Curación"], "#dcfce7", "#16a34a", "#14532d", 13)
        + _arr(400, 270, 400, 320) + _box(320, 322, 160, 40, ["Muerte"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _t(350, 30, "Prevalencia ≈ Incidencia × Duración", 16, NEGRO, True)
    )
    return _svgfig("La prevalencia como una bañera", _svg(700, 370, body),
                   "Un tratamiento que prolonga la vida sin curar (como los antirretrovirales) aumenta la prevalencia aunque la incidencia baje. Por eso la prevalencia no sirve para estudiar causas.")


def bio_tiempo_persona():
    pts = [(0, 5, 1), (0, 3.2, 0), (1, 5, 0), (0, 2.5, 1), (2, 5, 0), (0.5, 4, 1)]
    fg = FigF("Años de seguimiento", "", (-0.6, 5.8), (0.3, 6.8), w=620, h=280, x_raw=True)
    tot = 0
    for i, (a, b, ev) in enumerate(pts):
        y = 6 - i
        fg.line([a, b], [y, y], color=AZUL, w=5)
        fg.txt(a - 0.05, y, f"P{i + 1}", align="right", dx=-4, bold=True)
        fg.pt(b, y, "evento" if ev else ("fin" if b == 5 else "pérdida"), color=ROJO if ev else GRIS, dx=8, dy=0)
        fg.txt((a + b) / 2, y, f"{_co(b - a, 1)} años", dy=-12, size=11)
        tot += b - a
    fg.seg(5, 0.3, 5, 6.5, color=NEGRO).txt(5, 6.6, "fin del estudio", bold=True)
    return F("Cómo se suma el tiempo-persona", [("", fg,
             f"Cada persona aporta el tiempo que estuvo en riesgo y en observación. Total: {_co(tot, 1)} años-persona y 3 eventos, una tasa de {_co(3 / tot * 100, 1)} por 100 años-persona. La incidencia acumulada (3/6) ignoraría que P2 y P4 se observaron menos tiempo.")])


def bio_estandarizacion():
    fg = FigCat("", "Tasa por 1.000", (0, 4), (0, 19), w=620, h=280)
    datos = [(0.6, 16.00, ROJO, "16,0"), (1.3, 6.40, NARANJA, "6,4"), (2.7, 5.24, ROJO, "5,2"), (3.4, 7.32, NARANJA, "7,3")]
    for x, v, c, t in datos:
        fg.rect(x - 0.3, x + 0.3, 0, v, color=c, op=0.85).txt(x, v, t, dy=-9, bold=True)
    fg.txt(0.95, 0, "Población A (envejecida)", dy=14, bold=True).txt(3.05, 0, "Población B (joven)", dy=14, bold=True)
    fg.txt(0.2, 18, "■ tasa cruda", color=ROJO, bold=True, align="left").txt(1.6, 18, "■ tasa ajustada por edad", color="#b45309", bold=True, align="left")
    return F("Tasas crudas y ajustadas por edad", [("", fg,
             "Valores de la práctica 3.5. Con tasas crudas, A parece tres veces peor; con la misma población estándar, B tiene más mortalidad en cada edad. La diferencia cruda se debía a la estructura de edad.")])


# =============================================================================
# MÓDULO 4
# =============================================================================
def bio_tabla2x2():
    body = (
        _box(170, 20, 180, 40, ["Enfermos"], "#fee2e2", "#dc2626", "#991b1b", 14)
        + _box(360, 20, 180, 40, ["Sanos"], "#dcfce7", "#16a34a", "#14532d", 14)
        + _box(20, 70, 140, 60, ["Expuestos"], "#f3f4f6", "#6b7280", "#111827", 14)
        + _box(20, 140, 140, 60, ["No expuestos"], "#f3f4f6", "#6b7280", "#111827", 14)
        + _box(170, 70, 180, 60, ["a"], "#fff", "#111827", "#111827", 26) + _box(360, 70, 180, 60, ["b"], "#fff", "#111827", "#111827", 26)
        + _box(170, 140, 180, 60, ["c"], "#fff", "#111827", "#111827", 26) + _box(360, 140, 180, 60, ["d"], "#fff", "#111827", "#111827", 26)
        + _t(555, 105, "a + b", 14, "#374151", anchor="start") + _t(555, 175, "c + d", 14, "#374151", anchor="start")
        + _t(185, 240, "RR = [a/(a+b)] / [c/(c+d)]", 16, "#1e3a8a", True, "start")
        + _t(185, 268, "OR = (a·d) / (b·c)", 16, "#991b1b", True, "start")
        + _t(185, 296, "DR = a/(a+b) − c/(c+d) · NNT = 1/|DR|", 16, "#14532d", True, "start")
    )
    return _svgfig("La tabla 2 × 2 y las medidas de asociación", _svg(680, 310, body),
                   "Las filas son la exposición y las columnas el desenlace. El RR y la DR requieren que las filas representen riesgos reales (cohortes y ensayos); el OR se puede calcular en cualquier diseño.")


def bio_or_rr():
    p0 = np.linspace(0.005, 0.45, 200)
    fg = Fig("Riesgo en los no expuestos", "Medida de asociación", (0, 0.46), (1, 8), w=620, h=290)
    fg.line(p0, np.full_like(p0, 2.0), "RR = 2", color=AZUL, at=10, dy=-12)
    fg.line(p0, 2 * (1 - p0) / (1 - 2 * p0 + 1e-9), "OR correspondiente", color=ROJO, at=150, dx=-8, dy=-10, align="right")
    fg.rect(0, 0.1, 1, 8, color=VERDE, op=0.1).txt(0.05, 7.4, "desenlace raro:", color="#166534", bold=True).txt(0.05, 6.9, "OR ≈ RR", color="#166534", bold=True)
    fg.pt(0.3, 2 * 0.7 / 0.4, f"p₀ = 0,30: OR = {_co(1.4 / 0.4, 1)}", color=ROJO, dx=-10, align="right")
    return F("El OR se aleja del RR cuando el desenlace es frecuente", [("", fg,
             "Con el mismo RR = 2, el OR es 2,1 si el riesgo basal es 5%, pero 3,5 si es 30%. Leer ese OR como si fuera un RR exageraría la asociación.")])


def bio_nnt():
    l = FigF("", "", (0, 10), (0, 10), title="Control: 20 de 100 tienen un infarto", w=300, h=300, hx=True)
    r = FigF("", "", (0, 10), (0, 10), title="Tratamiento: 15 de 100", w=300, h=300, hx=True)
    xs, ys = np.meshgrid(np.arange(10) + 0.5, np.arange(10) + 0.5)
    xs, ys = xs.ravel(), ys.ravel()
    for fg, k in [(l, 20), (r, 15)]:
        fg.scatter(xs[k:], ys[k:], color=GRIS, size=140, op=0.6).scatter(xs[:k], ys[:k], color=ROJO, size=140, op=0.95)
    r.scatter(xs[15:20], ys[15:20], color=VERDE, size=140, op=0.95)
    return F("Reducción relativa, absoluta y NNT", [("", [l, r],
             "Reducción relativa: 25% (de 20 a 15). Reducción absoluta: 5 puntos, los 5 círculos verdes. Hay que tratar a 100 personas para evitar 5 infartos: NNT = 1/0,05 = 20. Ilustrativo.")])


# =============================================================================
# MÓDULO 5
# =============================================================================
def _diag_fig(corte, title=None):
    x = np.linspace(0, 20, 300)
    fg = Fig("Valor del biomarcador", "Densidad", (0, 20), (0, 0.24), w=620, h=280, title=title)
    xs, xe = x[x >= corte], x[x <= corte]
    fg.area(xe, 0, npdf(xe, 12, 2.5), color=ROJO, op=0.25).area(xs, 0, npdf(xs, 7, 2), color=AZUL, op=0.35)
    fg.line(x, npdf(x, 7, 2), "Sanos", color=AZUL, at=60, dx=-6, dy=-6, align="right")
    fg.line(x, npdf(x, 12, 2.5), "Enfermos", color=ROJO, at=200, dx=6, dy=-6)
    fg.seg(corte, 0, corte, 0.235, color=NEGRO, dash=False, w=2).txt(corte, 0.23, f"corte = {_co(corte, 0)}", dx=6, align="left", bold=True)
    sens, esp = 1 - Z.cdf((corte - 12) / 2.5), Z.cdf((corte - 7) / 2)
    return fg, sens, esp


def bio_sens_esp():
    pasos = []
    for c in (8, 10, 12):
        fg, s, e = _diag_fig(c)
        pasos.append((f"Punto de corte en {c}", fg,
                      f"Sensibilidad {_co(100 * s, 0)}%, especificidad {_co(100 * e, 0)}%. El área roja son los enfermos que la prueba no detecta (falsos negativos); el área azul, los sanos que salen positivos (falsos positivos)."))
    return F("Sensibilidad y especificidad dependen del punto de corte", pasos,
             nota="Distribuciones ilustrativas. Mover el corte cambia una propiedad a costa de la otra.")


def bio_vpp_prev():
    p = np.linspace(0.001, 0.6, 300)
    se, es = 0.90, 0.95
    vpp = se * p / (se * p + (1 - es) * (1 - p))
    vpn = es * (1 - p) / (es * (1 - p) + (1 - se) * p)
    fg = Fig("Prevalencia de la enfermedad", "Valor predictivo", (0, 0.6), (0, 1.02), w=620, h=290)
    fg.line(p, vpp, "VPP", color=ROJO, at=40, dy=16).line(p, vpn, "VPN", color=AZUL, at=40, dy=-12)
    v1 = se * 0.01 / (se * 0.01 + 0.05 * 0.99)
    fg.pt(0.01, v1, f"prevalencia 1%: VPP = {_co(100 * v1, 0)}%", color=ROJO, dx=10, dy=0)
    return F("La misma prueba, distinto valor predictivo", [("", fg,
             "Prueba con sensibilidad 90% y especificidad 95%. En tamizaje poblacional (prevalencia 1%), cerca de 85% de los positivos son falsos positivos. En una consulta especializada, la misma prueba es muy útil.")])


def bio_roc():
    c = np.linspace(-2, 24, 400)
    fpr = 1 - np.array([Z.cdf((v - 7) / 2) for v in c])
    tpr = 1 - np.array([Z.cdf((v - 12) / 2.5) for v in c])
    auc = Z.cdf(5 / math.sqrt(4 + 6.25))
    j = np.argmax(tpr - fpr)
    fg = Fig("1 − especificidad (falsos positivos)", "Sensibilidad", (0, 1), (0, 1), w=380, h=360)
    fg.area(fpr[::-1], 0, tpr[::-1], color=AZUL, op=0.12)
    fg.line(fpr, tpr, color=AZUL).seg(0, 0, 1, 1, color=GRIS)
    fg.seg(fpr[j], fpr[j], fpr[j], tpr[j], color=ROJO, dash=False, w=3)
    fg.pt(fpr[j], tpr[j], f"Youden: corte ≈ {_co(c[j], 1)}", color=ROJO, dx=10, dy=10)
    fg.txt(0.6, 0.35, f"AUC = {_co(auc, 3)}", color="#1e3a8a", bold=True, size=14).txt(0.72, 0.62, "azar (AUC = 0,5)", color="#6b7280")
    return F("La curva ROC", [("", fg,
             "Cada punto es un corte posible del biomarcador de las figuras anteriores. El AUC es la probabilidad de que un enfermo tenga un valor mayor que un sano. La línea roja es el índice de Youden, la máxima distancia vertical a la diagonal.")])


def bio_bland_altman():
    rng = np.random.default_rng(5)
    real = rng.normal(130, 18, 80)
    a, b = real + rng.normal(0, 3, 80), real - 5 + rng.normal(0, 3, 80)
    m, d = (a + b) / 2, a - b
    sesgo, sd = d.mean(), d.std(ddof=1)
    fg = Fig("Promedio de los dos métodos (mmHg)", "Diferencia A − B (mmHg)", (85, 180), (-10, 20), w=620, h=290, x_raw=True)
    fg.scatter(m, d, color=AZUL, size=36, op=0.7)
    fg.line([85, 180], [sesgo] * 2, f"sesgo = {_co(sesgo, 1)}", color=ROJO, at=0, dx=6, dy=-10)
    for k, t in [(1.96, "límite superior"), (-1.96, "límite inferior")]:
        v = sesgo + k * sd
        fg.line([85, 180], [v] * 2, f"{t}: {_co(v, 1)}", color=NARANJA, dash=True, at=0, dx=6, dy=-10)
    fg.line([85, 180], [0, 0], color=GRIS, w=1)
    return F("Gráfico de Bland-Altman", [("", fg,
             f"Dos tensiómetros simulados con correlación casi perfecta. Aun así, A mide en promedio {_co(sesgo, 1)} mmHg más y, para un paciente individual, la diferencia puede ir de {_co(sesgo - 1.96 * sd, 0)} a {_co(sesgo + 1.96 * sd, 0)} mmHg. Si eso es aceptable lo decide la clínica, no un valor p.")])


# =============================================================================
# MÓDULO 6
# =============================================================================
def bio_ic_referencia():
    x = np.linspace(1800, 5000, 300)
    fg = Fig("Peso al nacer (g)", "Densidad", (1800, 5000), (0, 0.00085), w=620, h=280)
    fg.area(x[(x >= 2182) & (x <= 4482)], 0, npdf(x[(x >= 2182) & (x <= 4482)], 3401, 578), color=VERDE, op=0.18)
    fg.line(x, npdf(x, 3401, 578), color=VERDE)
    fg.line([2182, 4482], [0.00009, 0.00009], "intervalo de referencia: 2.182 a 4.482", color="#166534", at=0, dx=0, dy=-12, align="left")
    fg.rect(3375, 3428, 0, 0.00082, color=ROJO, op=0.75).txt(3428, 0.00079, "IC 95% de la media: 3.375 a 3.428", color=ROJO, bold=True, dx=6, align="left")
    return F("Intervalo de confianza frente a intervalo de referencia", [("", fg,
             "Datos de la práctica 6.5 (1.832 nacimientos). El IC de la media (rojo, unos 50 g) dice dónde está el promedio; el intervalo de referencia (verde, más de 2.000 g) dice dónde está el 95% de los bebés.")])


def _ic_fig(casos, xd, lineas, title=None, w=620, h=280):
    fg = FigF("Diferencia (tratamiento − control)", "", xd, (0, len(casos) + 0.8), w=w, h=h, title=title, hx=True)
    fg.line([0, 0], [0, len(casos) + 0.8], color=NEGRO, w=1.5)
    for x, lab, col in lineas:
        fg.line([x, x], [0, len(casos) + 0.8], color=col, dash=True, w=2).txt(x, len(casos) + 0.6, lab, color=col, bold=True, dx=6, align="left")
    for k, (lo, hi, lab, c) in enumerate(casos):
        y = len(casos) - k
        fg.line([lo, hi], [y - 0.2, y - 0.2], color=c, w=5).pt((lo + hi) / 2, y - 0.2, color=c, size=90)
        fg.txt(xd[1], y - 0.2, lab, color=c, bold=True, align="right", dy=-12)
    return fg


def bio_dmci():
    casos = [(12, 25, "relevante", VERDE), (2, 6, "significativo pero trivial", NARANJA), (-3, 22, "no concluyente", GRIS), (-4, 4, "sin diferencia relevante", AZUL)]
    fg = _ic_fig(casos, (-10, 30), [(10, "DMCI = 10", ROJO)])
    for v in (-10, 0, 10, 20, 30):
        fg.txt(v, 0, str(v), dy=12, color="#374151")
    return F("Cuatro intervalos y la diferencia mínima clínicamente importante", [("", fg,
             "La conclusión depende de dónde cae el IC respecto a 0 (sin efecto) y a la DMCI. Un valor p solo diría si el IC toca el cero.")])


def bio_no_inferioridad():
    casos = [(-6, 2, "no inferior", VERDE), (-12, -1, "inferior: cruza el margen", ROJO), (1, 7, "no inferior y superior", AZUL), (-14, 4, "no concluyente", GRIS)]
    fg = _ic_fig(casos, (-16, 12), [(-10, "−Δ = −10", ROJO)])
    for v in (-15, -10, -5, 0, 5, 10):
        fg.txt(v, 0, str(v), dy=12, color="#374151")
    return F("Ensayos de no inferioridad", [("", fg,
             "Diferencia en puntos de curación (nuevo − estándar), margen de 10 puntos. Se concluye no inferioridad si el límite inferior del IC queda por encima de −Δ, aunque el IC incluya el cero.")])


def bio_potencia_n():
    d = np.linspace(2, 15, 200)
    fg = Fig("Diferencia a detectar δ (mmHg), σ = 15", "Pacientes por grupo", (2, 15), (0, 1200), w=620, h=290, x_raw=True)
    for pot, zb, c in [(0.8, 0.8416, AZUL), (0.9, 1.2816, ROJO)]:
        fg.line(d, 2 * (1.96 + zb) ** 2 * 225 / d ** 2, color=c)
    fg.txt(3.1, 1000, "potencia 90%", color=ROJO, bold=True, align="left").txt(2.3, 110, "potencia 80%", color=AZUL, bold=True, align="left")
    fg.pt(5, 2 * 7.85 * 225 / 25, "δ = 5: 142 por grupo", color=AZUL, dx=10, dy=-22)
    fg.pt(10, 2 * 7.85 * 225 / 100, "δ = 10: 36", color=AZUL, dx=4, dy=-24)
    return F("El tamaño de muestra crece con el cuadrado de 1/δ", [("", fg,
             "Detectar la mitad de la diferencia exige cuatro veces más pacientes. Por eso el efecto a detectar debe ser la DMCI y no un efecto optimista que haga 'cuadrar' el presupuesto.")])


# =============================================================================
# MÓDULO 7
# =============================================================================
def bio_arbol_pruebas():
    body = (
        _box(260, 10, 180, 40, ["¿Tipo de desenlace?"], "#f3f4f6", "#6b7280", "#111827", 14)
        + _arr(300, 52, 110, 90) + _arr(350, 52, 350, 90) + _arr(400, 52, 590, 90)
        + _box(20, 92, 180, 46, ["Continuo", "o aproximadamente normal"], "#dbeafe", "#2563eb", "#1e3a8a", 12)
        + _box(260, 92, 180, 46, ["Ordinal", "o continuo asimétrico"], "#fef3c7", "#f59e0b", "#92400e", 12)
        + _box(500, 92, 180, 46, ["Binario"], "#fee2e2", "#dc2626", "#991b1b", 14)
    )
    filas = [("Independientes", ["t de Welch", "Mann-Whitney", "χ² o Fisher"]), ("Pareados", ["t pareada", "Wilcoxon (signo)", "McNemar"]),
             ("3 o más grupos", ["ANOVA", "Kruskal-Wallis", "χ² de k × 2"])]
    for i, (g, ts) in enumerate(filas):
        y = 170 + i * 52
        body += _t(10, y + 26, g, 13, "#374151", True, "start")
        for j, (tt, col, fill) in enumerate(zip(ts, ["#2563eb", "#f59e0b", "#dc2626"], ["#eff6ff", "#fffbeb", "#fef2f2"])):
            body += _box(130 + j * 190 - (0 if j else 0), y, 170, 40, [tt], fill, col, NEGRO, 13)
    return _svgfig("Elegir la prueba según el desenlace y el diseño", _svg(700, 335, body),
                   "Primero el tipo de desenlace (columnas), después la relación entre los grupos (filas). Para tiempo hasta el evento se usa log-rank (Módulo 12).")


def bio_pareado():
    rng = np.random.default_rng(7)
    antes = rng.normal(150, 14, 14)
    despues = antes - rng.normal(8, 4, 14)
    l = FigCat("", "Presión sistólica (mmHg)", (0, 3), (110, 185), title="Como grupos independientes", w=300, h=290)
    r = FigCat("", "Presión sistólica (mmHg)", (0, 3), (110, 185), title="Como datos pareados", w=300, h=290)
    l.scatter(np.full(14, 0.9) + rng.uniform(-0.15, 0.15, 14), antes, color=AZUL, size=50, op=0.85)
    l.scatter(np.full(14, 2.1) + rng.uniform(-0.15, 0.15, 14), despues, color=ROJO, size=50, op=0.85)
    for a, b in zip(antes, despues):
        r.line([0.9, 2.1], [a, b], color=GRIS, w=1.5)
    r.scatter(np.full(14, 0.9), antes, color=AZUL, size=50, op=0.9).scatter(np.full(14, 2.1), despues, color=ROJO, size=50, op=0.9)
    for fg in (l, r):
        fg.txt(0.9, 110, "Antes", dy=12, bold=True).txt(2.1, 110, "Después", dy=12, bold=True)
    return F("Por qué el pareamiento aumenta la potencia", [("", [l, r],
             "A la izquierda, la variación entre pacientes (de 125 a 175 mmHg) tapa la reducción. A la derecha, cada paciente es su propio control: todas las líneas bajan, en promedio unos 8 mmHg. Datos simulados.")])


# =============================================================================
# MÓDULO 8
# =============================================================================
def _dag(x1, y1, x2, y2, color="#111827"):
    return _arr(x1, y1, x2, y2, color)


def bio_confusor_cafe():
    body = (
        _box(40, 160, 150, 50, ["Café"], "#dbeafe", "#2563eb", "#1e3a8a", 16)
        + _box(510, 160, 150, 50, ["Infarto"], "#fee2e2", "#dc2626", "#991b1b", 16)
        + _box(275, 20, 150, 50, ["Tabaquismo"], "#fef3c7", "#f59e0b", "#92400e", 16)
        + _arr(300, 72, 160, 156) + _arr(400, 72, 545, 156)
        + f'<line x1="194" y1="185" x2="505" y2="185" stroke="#9ca3af" stroke-width="2.5" stroke-dasharray="8 6"/>'
        + _t(350, 178, "asociación cruda (¿causal?)", 13, "#6b7280", True)
        + _t(120, 105, "fumar se asocia", 12, "#92400e", anchor="middle") + _t(120, 120, "con tomar café", 12, "#92400e")
        + _t(585, 105, "fumar causa", 12, "#92400e") + _t(585, 120, "infarto", 12, "#92400e")
    )
    return _svgfig("Un confusor", _svg(700, 225, body),
                   "El tabaquismo abre un camino no causal entre el café y el infarto. Al comparar dentro de cada nivel de tabaquismo, ese camino se cierra.")


def bio_simpson():
    fg = FigCat("", "% de éxito", (0, 7.4), (50, 100), w=640, h=290)
    grupos = [("Pequeños", 93.1, 86.7), ("Grandes", 73.0, 68.8), ("Total", 78.0, 82.6)]
    for i, (g, a, b) in enumerate(grupos):
        x = 1.2 + i * 2.5
        fg.rect(x - 0.7, x - 0.05, 50, a, color=AZUL, op=0.85).rect(x + 0.05, x + 0.7, 50, b, color=NARANJA, op=0.85)
        fg.txt(x - 0.37, a, f"{_co(a, 0)}%", dy=-8, bold=True).txt(x + 0.37, b, f"{_co(b, 0)}%", dy=-8, bold=True)
        fg.txt(x, 50, g, dy=12, bold=True, color=ROJO if g == "Total" else NEGRO)
    fg.txt(0.4, 98, "■ Tratamiento A", color=AZUL, bold=True, align="left").txt(2.4, 98, "■ Tratamiento B", color="#b45309", bold=True, align="left")
    return F("La paradoja de Simpson en los cálculos renales", [("", fg,
             "Charig et al. (1986). A gana en los cálculos pequeños y en los grandes, pero pierde en el total, porque se usó sobre todo en los cálculos grandes, que tienen peor pronóstico con cualquier tratamiento.")])


def bio_mh_estratos():
    import statsmodels.api as sm
    d = sm.datasets.china_smoking.load_pandas().data
    a, b, c, e = [d.iloc[:, i].astype(float).values for i in range(4)]
    lor, se = np.log(a * e / (b * c)), np.sqrt(1 / a + 1 / b + 1 / c + 1 / e)
    mh = np.sum(a * e / (a + b + c + e)) / np.sum(b * c / (a + b + c + e))
    k = len(a)
    fg = FigF("OR (escala logarítmica)", "", (np.log(0.9), np.log(14)), (-0.8, k + 0.8), w=620, h=330, hx=True)
    fg.line([0, 0], [-0.8, k + 0.8], color=NEGRO, w=1.5)
    for i in range(k):
        y = k - i
        fg.line([lor[i] - 1.96 * se[i], lor[i] + 1.96 * se[i]], [y, y], color=AZUL, w=3).pt(lor[i], y, color=AZUL, size=70)
        fg.txt(np.log(5.6), y, f"{d.index[i]}: {_co(np.exp(lor[i]))}", align="left", size=11)
    fg.pt(np.log(mh), 0, color=ROJO, size=180).txt(np.log(5.6), 0, f"Mantel-Haenszel: {_co(mh)}", color=ROJO, bold=True, align="left")
    for v in (1, 2, 3, 4):
        fg.txt(np.log(v), -0.8, str(v), dy=12, color="#374151")
    return F("OR por estrato y OR de Mantel-Haenszel", [("", fg,
             "Ocho ciudades chinas (casos y controles de cáncer de pulmón). Los OR por ciudad son parecidos y el resumen ponderado es 2,17, casi igual al crudo (2,14): la ciudad no confunde.")])


def bio_dag_tres():
    def bloque(x0, tit, a1, a2, tipo, nota):
        out = _t(x0 + 105, 22, tit, 15, NEGRO, True)
        out += _box(x0, 140, 70, 40, ["E"], "#dbeafe", "#2563eb", "#1e3a8a", 16) + _box(x0 + 140, 140, 70, 40, ["D"], "#fee2e2", "#dc2626", "#991b1b", 16)
        out += _box(x0 + 70, 50, 70, 40, [tipo], "#fef3c7", "#f59e0b", "#92400e", 16)
        out += a1 + a2
        out += _t(x0 + 105, 210, nota, 12, "#374151", True)
        return out
    body = (
        bloque(15, "Confusor", _arr(85, 92, 55, 136), _arr(155, 92, 190, 136), "C", "ajustar: sí")
        + bloque(245, "Mediador", _arr(280, 138, 310, 94), _arr(385, 94, 420, 136), "M", "ajustar: no (efecto total)")
        + bloque(475, "Colisionador", _arr(500, 138, 540, 94), _arr(650, 138, 615, 94), "K", "ajustar: no")
    )
    return _svgfig("Tres estructuras causales", _svg(700, 225, body),
                   "E es la exposición y D el desenlace. Solo el confusor abre un camino no causal que hay que cerrar; ajustar por un mediador quita parte del efecto, y ajustar por un colisionador crea una asociación falsa.")


# =============================================================================
# MÓDULO 9
# =============================================================================
def bio_regresion_media():
    rng = np.random.default_rng(9)
    real = rng.normal(135, 12, 300)
    m1, m2 = real + rng.normal(0, 9, 300), real + rng.normal(0, 9, 300)
    sel = m1 >= 155
    fg = Fig("Primera medición (mmHg)", "Segunda medición (mmHg)", (95, 185), (95, 185), w=420, h=380, x_raw=True)
    fg.scatter(m1[~sel], m2[~sel], color=GRIS, size=22, op=0.5).scatter(m1[sel], m2[sel], color=ROJO, size=34, op=0.85)
    fg.seg(95, 95, 185, 185, color=NEGRO).seg(155, 95, 155, 185, color=ROJO)
    fg.txt(158, 103, "seleccionados", color=ROJO, bold=True, align="left")
    fg.pt(m1[sel].mean(), m2[sel].mean(), color=NEGRO, size=140)
    fg.txt(98, 178, f"Seleccionados: media {_co(m1[sel].mean(), 0)} → {_co(m2[sel].mean(), 0)} mmHg", align="left", bold=True)
    return F("Regresión hacia la media", [("", fg,
             "Sin ningún tratamiento, los pacientes seleccionados por una primera medición alta (rojo) tienen en promedio una segunda medición más baja. Parte de su valor alto era ruido de la medición. Simulación.")])


def bio_interaccion():
    x = np.linspace(0, 20, 50)
    fg = Fig("Cigarrillos diarios", "Peso al nacer (g)", (0, 20), (2900, 3600), w=620, h=290, x_raw=True)
    fg.line(x, 3450 - 8 * x, color=AZUL).line(x, 3500 - 20 * x, color=ROJO)
    fg.txt(13, 3400, "Grupo 1: −8 g por cigarrillo", color=AZUL, bold=True, align="left")
    fg.txt(10, 3150, "Grupo 2: −20 g por cigarrillo", color=ROJO, bold=True, align="left")
    return F("Una interacción: pendientes distintas", [("", fg,
             "Ilustrativo. Si el efecto del tabaco fuera distinto entre dos grupos, las rectas no serían paralelas y el término de interacción mediría la diferencia de pendientes (−12 g). En la práctica 9.5, la interacción con el sexo del bebé fue prácticamente cero.")])


def bio_spline():
    imc = np.linspace(16, 42, 300)
    riesgo = 1 + 0.012 * (imc - 24) ** 2
    fg = Fig("Índice de masa corporal (kg/m²)", "Riesgo relativo de mortalidad", (16, 42), (0.8, 4.4), w=620, h=290, x_raw=True)
    fg.line(imc, riesgo, color=AZUL).txt(36.5, 3.9, "relación real (forma de U)", color=AZUL, bold=True, align="right")
    cut = imc >= 30
    fg.line([16, 30, 30, 42], [riesgo[~cut].mean()] * 2 + [riesgo[cut].mean()] * 2, "dicotomizado en 30", color=ROJO, dash=True, at=0, dy=16, align="left")
    return F("Relaciones no lineales", [("", fg,
             "Ilustrativo. Una curva en forma de U se pierde al partir en un solo punto: el grupo 'menor que 30' mezcla a las personas con bajo peso (riesgo alto) con las de peso normal. Los splines siguen la forma real.")])


# =============================================================================
# MÓDULO 10
# =============================================================================
def bio_logistica():
    x = np.linspace(-6, 6, 300)
    fg = Fig("β₀ + β₁X (logit)", "Probabilidad del desenlace", (-6, 6), (0, 1), w=620, h=280)
    fg.line(x, 1 / (1 + np.exp(-x)), color=AZUL)
    fg.guide(0, 0.5, "logit 0", "p = 0,5").guide(2, 1 / (1 + math.exp(-2)), "logit 2", f"p = {_co(1 / (1 + math.exp(-2)))}")
    fg.txt(-4.8, 0.85, "OR = e^β₁: el odds se", align="left", bold=True).txt(-4.8, 0.78, "multiplica por unidad de X", align="left", bold=True)
    return F("La función logística", [("", fg,
             "El modelo es lineal en la escala del logit y la función logística lo convierte en una probabilidad entre 0 y 1. El efecto de X en la probabilidad depende de dónde esté el paciente en la curva.")])


def bio_or_rr_frecuente():
    p0 = np.linspace(0.01, 0.6, 200)
    fg = Fig("Riesgo en el grupo de referencia (P₀)", "RR equivalente a un OR = 3", (0, 0.6), (1, 3.2), w=620, h=280)
    fg.line(p0, 3 / (1 - p0 + p0 * 3), color=ROJO).line([0, 0.6], [3, 3], "OR = 3", color=GRIS, dash=True, at=0, dy=-10, align="left")
    fg.pt(0.3, 3 / 1.6, "P₀ = 0,30: RR ≈ 1,88", color=ROJO, dx=10)
    fg.pt(0.05, 3 / 1.1, "P₀ = 0,05: RR ≈ 2,73", color=ROJO, dx=10)
    return F("Con desenlaces frecuentes el OR exagera", [("", fg,
             "Fórmula de Zhang y Yu (1998). Un OR de 3 equivale a un RR cercano a 3 solo si el desenlace es raro.")])


def bio_calibracion():
    pr = np.linspace(0.05, 0.85, 8)
    l = Fig("Riesgo predicho", "Riesgo observado", (0, 1), (0, 1), title="Bien calibrado", w=300, h=300)
    r = Fig("Riesgo predicho", "Riesgo observado", (0, 1), (0, 1), title="Sobrestima el riesgo", w=300, h=300)
    rng = np.random.default_rng(10)
    l.seg(0, 0, 1, 1).scatter(pr, np.clip(pr + rng.normal(0, 0.03, 8), 0, 1), color=AZUL, size=90, op=0.9)
    r.seg(0, 0, 1, 1).scatter(pr, pr * 0.55, color=ROJO, size=90, op=0.9)
    return F("Calibración de un modelo de riesgo", [("", [l, r],
             "Ilustrativo. Ambos modelos pueden ordenar igual a los pacientes (misma discriminación), pero el de la derecha predice casi el doble del riesgo real: hay que recalibrarlo antes de usarlo en esa población.")])


# =============================================================================
# MÓDULO 11
# =============================================================================
def bio_sobredispersion():
    k = np.arange(0, 16)
    mu, a = 4.0, 0.6
    pois = np.array([math.exp(-mu) * mu ** i / math.factorial(i) for i in k])
    r = 1 / a
    nb = np.array([math.exp(math.lgamma(i + r) - math.lgamma(r) - math.lgamma(i + 1)) * (r / (r + mu)) ** r * (mu / (r + mu)) ** i for i in k])
    fg = Fig("Número de eventos", "Probabilidad", (-0.6, 15.6), (0, 0.24), w=620, h=280, x_raw=True)
    fg.stems(k - 0.18, pois, color=AZUL, w=8).stems(k + 0.18, nb, color=ROJO, w=8)
    fg.txt(9, 0.2, f"Poisson: media 4, varianza 4", color=AZUL, bold=True, align="left")
    fg.txt(9, 0.18, f"Binomial negativa: media 4, varianza {_co(mu + a * mu * mu, 1)}", color=ROJO, bold=True, align="left")
    return F("La misma media, distinta dispersión", [("", fg,
             "La binomial negativa tiene más ceros y una cola más larga: unos pocos pacientes concentran muchos eventos, como sucede con las consultas a urgencias o las crisis epilépticas.")])


def bio_canal_endemico():
    rng = np.random.default_rng(12)
    w = np.arange(1, 53)
    base = 40 + 25 * np.exp(-((w - 18) / 6) ** 2) + 20 * np.exp(-((w - 44) / 5) ** 2)
    p25, p75 = base * 0.8, base * 1.25
    act = base * rng.normal(1, 0.08, 52)
    act[33:40] *= np.array([1.3, 1.6, 1.9, 2.0, 1.7, 1.4, 1.2])
    fg = Fig("Semana epidemiológica", "Casos", (1, 52), (0, 130), w=640, h=290, x_raw=True)
    fg.area(w, 0, p25, color=VERDE, op=0.25).area(w, p25, p75, color=NARANJA, op=0.3).area(w, p75, 130, color=ROJO, op=0.12)
    fg.line(w, act, color=NEGRO).txt(24, 62, "año actual", color=NEGRO, bold=True)
    fg.txt(5, 20, "zona de éxito", color="#166534", bold=True, align="left").txt(5, 120, "zona de epidemia", color="#991b1b", bold=True, align="left")
    fg.txt(36, act[35] + 8, "alerta", color=ROJO, bold=True)
    return F("Un canal endémico", [("", fg,
             "Simulado. Las franjas resumen los años anteriores (percentiles 25 a 75 en naranja). Las semanas 34 a 39 del año actual superan el límite superior: es la señal para investigar un posible brote.")])


def bio_serie_interrumpida():
    rng = np.random.default_rng(13)
    t = np.arange(48)
    y = np.where(t < 24, 30 + 0.2 * t, 26 + 0.2 * 24 - 0.3 * (t - 24)) + rng.normal(0, 1.5, 48)
    fg = Fig("Mes", "Tasa por 100.000", (0, 47), (10, 40), w=640, h=280, x_raw=True)
    fg.scatter(t, y, color=AZUL, size=34, op=0.85)
    fg.line(t[:24], 30 + 0.2 * t[:24], color=AZUL).line(t[24:], 30 + 0.2 * t[24:], "contrafactual", color=GRIS, dash=True, at=-1, dx=-6, dy=-10, align="right")
    fg.line(t[24:], 26 + 0.2 * 24 - 0.3 * (t[24:] - 24), "después", color=ROJO, at=-1, dx=-6, dy=12, align="right")
    fg.seg(23.5, 10, 23.5, 40, color=NEGRO, dash=False, w=2).txt(23.5, 39, "intervención", bold=True, dx=6, align="left")
    return F("Serie de tiempo interrumpida", [("", fg,
             "Simulado. Se proyecta la tendencia previa (gris) y se compara con lo observado: la intervención produjo un cambio de nivel (la caída inmediata) y un cambio de tendencia (la pendiente pasa de subir a bajar).")])


# =============================================================================
# MÓDULO 12
# =============================================================================
def bio_censura():
    pts = [(0, 14, 1), (3, 24, 0), (6, 10, 0), (2, 20, 1), (8, 24, 0), (1, 7, 1)]
    fg = FigF("Mes calendario del estudio", "", (-2, 28.5), (0.3, 6.8), w=620, h=270, x_raw=True)
    for i, (a, b, ev) in enumerate(pts):
        y = 6 - i
        fg.line([a, b], [y, y], color=AZUL, w=5).txt(a, y, f"P{i + 1}", align="right", dx=-6, bold=True)
        fg.pt(b, y, "murió" if ev else ("vivo al cierre" if b == 24 else "se perdió"), color=ROJO if ev else GRIS, dx=8, dy=0)
    fg.seg(24, 0.3, 24, 6.6, color=NEGRO).txt(24, 6.7, "cierre", bold=True)
    return F("Eventos y censuras", [("", fg,
             "Cada paciente entra en un momento distinto. Los puntos grises son censuras: de esos pacientes solo se sabe que vivieron al menos hasta ahí. Para el análisis, el tiempo se cuenta desde la entrada de cada uno.")])


def bio_km_mano():
    fg = Fig("Meses", "Supervivencia estimada", (0, 14), (0, 1.05), w=620, h=280, x_raw=True)
    xs = [0, 3, 3, 7, 7, 12, 12, 13]
    ys = [1, 1, 0.833, 0.833, 0.417, 0.417, 0, 0]
    fg.line(xs, ys, color=AZUL)
    for x, y in [(5, 0.833), (10, 0.417)]:
        fg.pt(x, y, "+ censura", color=GRIS, dx=6, dy=-12)
    for x, y, t in [(3, 0.833, "5/6 = 0,833"), (7, 0.417, "0,833 × 2/4 = 0,417"), (12, 0.06, "0,417 × 0/1 = 0")]:
        fg.txt(x, y, t, dx=-6 if x == 12 else 6, dy=-6 if x == 12 else 14, align="right" if x == 12 else "left", bold=True, color="#1e3a8a")
    fg.line([0, 14], [0.5, 0.5], color=ROJO, dash=True, w=1.5).txt(13.8, 0.5, "0,5", dy=-8, color=ROJO, align="right")
    return F("Kaplan-Meier paso a paso", [("", fg,
             "Ejemplo de 12.2: tiempos 3, 5+, 7, 7, 10+ y 12. La curva solo baja en las muertes, y los censurados salen del grupo en riesgo. La mediana es 7 meses, el primer tiempo en que la curva queda en 0,5 o menos.")])


def bio_km_heart():
    import statsmodels.api as sm
    from statsmodels.duration.survfunc import SurvfuncRight
    d = sm.datasets.heart.load_pandas().data
    fg = Fig("Días desde el ingreso", "Probabilidad de supervivencia", (0, 1800), (0, 1.02), w=620, h=300, x_raw=True)
    for (g, x), c in zip(d.groupby(d.age >= 50), [AZUL, ROJO]):
        s = SurvfuncRight(x.survival, x.censors)
        xs, ys = [0], [1]
        for t, p in zip(s.surv_times, s.surv_prob):
            xs += [t, t]
            ys += [ys[-1], p]
        xs.append(x.survival.max()); ys.append(ys[-1])
        fg.line(xs, ys, color=c)
        fg.txt(1750 if not g else 1300, 0.36 if not g else 0.14, f"{'50 años o más' if g else 'menos de 50'} (mediana {s.quantile(0.5):.0f} días)", color=c, bold=True, align="right")
    fg.line([0, 1800], [0.5, 0.5], color=GRIS, dash=True, w=1)
    return F("Supervivencia tras el ingreso al programa de trasplante", [("", fg,
             "Datos de Stanford (69 pacientes), los mismos de la práctica 12.5. Log-rank: p = 0,001. Las curvas se separan desde el inicio y la diferencia se mantiene.")])


def bio_tiempo_inmortal():
    body = (
        _t(350, 22, "Paciente trasplantado: el tiempo en lista de espera se cuenta mal", 14, NEGRO, True)
        + '<line x1="60" y1="80" x2="640" y2="80" stroke="#111827" stroke-width="2"/>'
        + '<rect x="60" y="62" width="230" height="36" fill="#fef3c7" stroke="#f59e0b" stroke-width="2"/>'
        + _t(175, 85, "tiempo 'inmortal'", 13, "#92400e", True)
        + '<rect x="290" y="62" width="350" height="36" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>'
        + _t(465, 85, "tiempo después del trasplante", 13, "#14532d", True)
        + _t(60, 120, "ingresa a la lista", 12, "#374151") + _t(290, 120, "trasplante", 12, "#374151", True)
        + _t(350, 165, "Análisis ingenuo: todo el tiempo desde el ingreso se cuenta como 'trasplantado'.", 13, "#991b1b", True)
        + _t(350, 187, "Pero para recibir el órgano el paciente tuvo que sobrevivir a la espera.", 13, "#991b1b")
        + _t(350, 222, "Corrección: tiempo amarillo como 'no trasplantado' y verde como 'trasplantado'.", 13, "#14532d", True)
    )
    return _svgfig("El sesgo del tiempo inmortal", _svg(700, 240, body),
                   "El mismo error aparece al comparar 'respondedores' con 'no respondedores' o al clasificar como usuarios de un medicamento a quienes lo empezaron durante el seguimiento.")


# =============================================================================
# MÓDULO 13
# =============================================================================
def bio_hr_proporcional():
    t = np.linspace(0.01, 5, 200)
    l = Fig("Años", "Riesgo instantáneo", (0, 5), (0, 0.6), title="Proporcionales: HR = 0,5 siempre", w=300, h=280)
    r = Fig("Años", "Riesgo instantáneo", (0, 5), (0, 0.6), title="No proporcionales: se cruzan", w=300, h=280)
    l.line(t, 0.1 + 0.06 * t, "control", color=AZUL, at=150, dy=-10).line(t, 0.5 * (0.1 + 0.06 * t), "tratados", color=ROJO, at=150, dy=12)
    r.line(t, 0.15 + 0.03 * t, "médico", color=AZUL, at=170, dy=-10).line(t, 0.55 * np.exp(-1.5 * t) + 0.08, "cirugía", color=ROJO, at=170, dy=12)
    return F("El supuesto de riesgos proporcionales", [("", [l, r],
             "Ilustrativo. A la izquierda, un único HR describe bien el efecto. A la derecha, la cirugía tiene más riesgo al principio y menos después: un HR promedio escondería esa historia.")])


def bio_competitivos():
    t = np.linspace(0, 10, 200)
    lc, lo = 0.05, 0.10
    km = 1 - np.exp(-lc * t)
    cif = lc / (lc + lo) * (1 - np.exp(-(lc + lo) * t))
    fg = Fig("Años", "Probabilidad acumulada de morir por cáncer", (0, 10), (0, 0.45), w=620, h=280, x_raw=True)
    fg.line(t, km, "1 − Kaplan-Meier (censurando otras muertes)", color=ROJO, at=-1, dx=-6, dy=-10, align="right")
    fg.line(t, cif, "incidencia acumulada (Aalen-Johansen)", color=AZUL, at=-1, dx=-6, dy=26, align="right")
    fg.guide(10, km[-1], None, _co(km[-1])).guide(10, cif[-1], None, _co(cif[-1]))
    return F("Riesgos competitivos", [("", fg,
             "Ilustrativo: la tasa de muerte por otras causas duplica la de cáncer. A 10 años, el método ingenuo estima 39% de muertes por cáncer; la cifra real, teniendo en cuenta que muchos mueren antes por otra causa, es 26%.")])


# =============================================================================
# MÓDULO 14
# =============================================================================
def bio_bloques():
    rng = np.random.default_rng(4)
    body = _t(350, 22, "Aleatorización por bloques de tamaño variable (4 y 6)", 14, NEGRO, True)
    x = 20
    for k in range(5):
        b = [4, 6, 4, 6, 4][k]
        seq = rng.permutation(["A"] * (b // 2) + ["B"] * (b // 2))
        w = b * 22 + 8
        body += f'<rect x="{x}" y="45" width="{w}" height="46" rx="6" fill="none" stroke="#6b7280" stroke-width="2" stroke-dasharray="5 4"/>'
        for j, s in enumerate(seq):
            body += _circ(x + 15 + j * 22, 68, 9, "#dbeafe" if s == "A" else "#fee2e2", "#2563eb" if s == "A" else "#dc2626", s, 11)
        x += w + 6
    body += _t(350, 122, "En cada bloque hay tantos A como B: los grupos nunca se desbalancean más de la mitad de un bloque.", 12, "#374151")
    body += _t(350, 142, "Si el tamaño variara poco o se conociera, la última asignación del bloque sería predecible.", 12, "#374151")
    return _svgfig("Bloques de aleatorización", _svg(700, 155, body),
                   "La secuencia se genera antes del estudio y se oculta a quien incluye a los pacientes.")


def bio_itt_pp():
    fg = FigCat("", "Mortalidad (%)", (0, 4.6), (0, 26), w=600, h=280)
    for x, t, c, lab in [(1.0, 20.8, AZUL, "Tratados"), (1.9, 22.8, NARANJA, "Control"), (2.9, 14.3, AZUL, "Tratados"), (3.8, 22.8, NARANJA, "Control")]:
        fg.rect(x - 0.4, x + 0.4, 0, t, color=c, op=0.85).txt(x, t, f"{_co(t, 1)}%", dy=-8, bold=True).txt(x, 0, lab, dy=12)
    fg.txt(1.45, 25, "Intención de tratar: RR 0,91", bold=True, color="#1e3a8a").txt(3.35, 25, "Por protocolo: RR 0,63", bold=True, color=ROJO)
    return F("Intención de tratar frente a por protocolo", [("", fg,
             "Resultados de la simulación de la práctica 14.5, donde el tratamiento no tiene efecto. Al excluir a los que abandonaron (sobre todo pacientes graves), el análisis por protocolo inventa un beneficio de 37%.")])


def bio_consort_flujo():
    body = (
        _box(230, 10, 240, 44, ["Evaluados para elegibilidad (n = …)"], "#f3f4f6", "#6b7280", "#111827", 12)
        + _arr(350, 56, 350, 100) + _arr(350, 78, 488, 78) + _box(490, 58, 200, 42, ["Excluidos (n = …)", "con motivos"], "#fff", "#9ca3af", "#374151", 11)
        + _box(255, 102, 190, 36, ["Aleatorizados (n = …)"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _arr(310, 140, 175, 174) + _arr(390, 140, 525, 174)
        + _t(350, 168, "ASIGNACIÓN", 12, "#6b7280", True)
        + _box(60, 176, 230, 52, ["Asignados a la intervención", "recibieron / no recibieron (motivos)"], "#eff6ff", "#2563eb", "#1e3a8a", 11)
        + _box(410, 176, 230, 52, ["Asignados al control", "recibieron / no recibieron (motivos)"], "#eff6ff", "#2563eb", "#1e3a8a", 11)
        + _t(350, 252, "SEGUIMIENTO", 12, "#6b7280", True)
        + _arr(175, 230, 175, 260) + _arr(525, 230, 525, 260)
        + _box(60, 262, 230, 42, ["Perdidos / suspendieron", "(n y motivos)"], "#fff", "#9ca3af", "#374151", 11)
        + _box(410, 262, 230, 42, ["Perdidos / suspendieron", "(n y motivos)"], "#fff", "#9ca3af", "#374151", 11)
        + _t(350, 326, "ANÁLISIS", 12, "#6b7280", True)
        + _arr(175, 306, 175, 334) + _arr(525, 306, 525, 334)
        + _box(60, 336, 230, 42, ["Analizados (n = …)", "excluidos del análisis (motivos)"], "#dcfce7", "#16a34a", "#14532d", 11)
        + _box(410, 336, 230, 42, ["Analizados (n = …)", "excluidos del análisis (motivos)"], "#dcfce7", "#16a34a", "#14532d", 11)
    )
    return _svgfig("Diagrama de flujo CONSORT", _svg(700, 390, body),
                   "El diagrama muestra cuántos pacientes se perdieron en cada etapa y por qué. Con él, el lector juzga si las pérdidas pudieron sesgar el resultado.")


# =============================================================================
# MÓDULO 15
# =============================================================================
def bio_prisma():
    body = (
        _t(60, 50, "Identificación", 12, "#6b7280", True, "start")
        + _box(170, 25, 250, 50, ["Registros identificados", "en bases y registros"], "#dbeafe", "#2563eb", "#1e3a8a", 12)
        + _arr(422, 50, 468, 50) + _box(470, 25, 210, 50, ["Eliminados antes del cribado", "(duplicados, etc.)"], "#fff", "#9ca3af", "#374151", 11)
        + _arr(295, 77, 295, 105)
        + _t(60, 132, "Cribado", 12, "#6b7280", True, "start")
        + _box(170, 107, 250, 46, ["Títulos y resúmenes revisados"], "#eff6ff", "#2563eb", "#1e3a8a", 12)
        + _arr(422, 130, 468, 130) + _box(470, 110, 210, 40, ["Excluidos"], "#fff", "#9ca3af", "#374151", 12)
        + _arr(295, 155, 295, 183)
        + _box(170, 185, 250, 46, ["Textos completos evaluados"], "#eff6ff", "#2563eb", "#1e3a8a", 12)
        + _arr(422, 208, 468, 208) + _box(470, 185, 210, 46, ["Excluidos, con motivos"], "#fff", "#9ca3af", "#374151", 12)
        + _arr(295, 233, 295, 261)
        + _t(60, 288, "Incluidos", 12, "#6b7280", True, "start")
        + _box(170, 263, 250, 50, ["Estudios incluidos en la", "revisión y en el metaanálisis"], "#dcfce7", "#16a34a", "#14532d", 12)
    )
    return _svgfig("Diagrama de flujo PRISMA 2020", _svg(700, 325, body),
                   "Cada número del diagrama debe cuadrar con el anterior. Muestra la exhaustividad de la búsqueda y por qué se descartó cada estudio evaluado a texto completo.")


def bio_forest():
    import statsmodels.api as sm
    d = sm.datasets.china_smoking.load_pandas().data
    a, b, c, e = [d.iloc[:, i].astype(float).values for i in range(4)]
    y, v = np.log(a * e / (b * c)), 1 / a + 1 / b + 1 / c + 1 / e
    w = 1 / v
    f, sf = np.sum(w * y) / w.sum(), 1 / math.sqrt(w.sum())
    k = len(y)
    fg = FigF("OR (escala logarítmica)", "", (np.log(0.9), np.log(16)), (-1, k + 0.8), w=620, h=340, hx=True)
    fg.line([0, 0], [-1, k + 0.8], color=NEGRO, w=1.5).line([f, f], [-1, k + 0.8], color=ROJO, dash=True, w=1.5)
    for i in range(k):
        yy = k - i
        se = math.sqrt(v[i])
        fg.line([y[i] - 1.96 * se, y[i] + 1.96 * se], [yy, yy], color=GRIS, w=2)
        fg.pt(y[i], yy, color=AZUL, size=float(30 + 700 * w[i] / w.sum()))
        fg.txt(np.log(5.6), yy, f"{d.index[i]}  {_co(np.exp(y[i]))}  ({_co(100 * w[i] / w.sum(), 1)}%)", align="left", size=11)
    lo, hi = f - 1.96 * sf, f + 1.96 * sf
    fg.area([lo, f, hi], [-0.3, -0.3, -0.3], [-0.3, 0.15, -0.3], color=ROJO, op=0.9)
    fg.area([lo, f, hi], [-0.3, -0.75, -0.3], [-0.3, -0.3, -0.3], color=ROJO, op=0.9)
    fg.txt(np.log(5.6), -0.3, f"Combinado  {_co(np.exp(f))}", align="left", bold=True, color=ROJO)
    for t in (1, 2, 3, 4):
        fg.txt(np.log(t), -1, str(t), dy=12, color="#374151")
    return F("Gráfico de bosque", [("", fg,
             "Metaanálisis de la práctica 15.5. El tamaño de cada punto es su peso (entre paréntesis): Shanghái y Shenyang suman casi 70%. El rombo es el OR combinado con su IC; ninguno de los ocho IC incluye el 1.")])


def bio_embudo():
    rng = np.random.default_rng(15)
    se = rng.uniform(0.05, 0.6, 40)
    y = 0.4 + rng.normal(0, se)
    l = Fig("ln(OR)", "Error estándar", (-1.2, 2.0), (0.65, 0), title="Sin sesgo: simétrico", w=300, h=300)
    r = Fig("ln(OR)", "Error estándar", (-1.2, 2.0), (0.65, 0), title="Faltan los estudios pequeños nulos", w=300, h=300)
    keep = ~((se > 0.25) & (y < 0.4 + 0.5 * se))
    for fg, m in [(l, np.ones(40, bool)), (r, keep)]:
        s = np.linspace(0, 0.65, 30)
        fg.line(0.4 - 1.96 * s, s, color=GRIS, dash=True, w=1.5).line(0.4 + 1.96 * s, s, color=GRIS, dash=True, w=1.5)
        fg.seg(0.4, 0, 0.4, 0.65, color=ROJO).scatter(y[m], se[m], color=AZUL, size=45, op=0.85)
    return F("Gráfico de embudo", [("", [l, r],
             "Simulado. Los estudios grandes (arriba) están cerca del efecto real; los pequeños se dispersan. Si los estudios pequeños con resultado nulo no se publican, falta una esquina del embudo y el metaanálisis sobrestima el efecto.")])


def bio_grade():
    body = (
        _box(30, 30, 170, 50, ["Ensayos aleatorizados"], "#dbeafe", "#2563eb", "#1e3a8a", 13) + _arr(202, 55, 250, 55)
        + _box(30, 110, 170, 50, ["Observacionales"], "#fef3c7", "#f59e0b", "#92400e", 13) + _arr(202, 135, 250, 135)
        + _box(252, 30, 120, 50, ["ALTA"], "#dcfce7", "#16a34a", "#14532d", 15)
        + _box(252, 110, 120, 50, ["BAJA"], "#fee2e2", "#dc2626", "#991b1b", 15)
        + _box(400, 10, 280, 130, ["Bajar por:", "riesgo de sesgo · inconsistencia", "evidencia indirecta · imprecisión", "sesgo de publicación"], "#fef2f2", "#dc2626", "#991b1b", 12)
        + _box(400, 150, 280, 90, ["Subir por:", "efecto muy grande · dosis-respuesta", "confusores que lo reducirían"], "#f0fdf4", "#16a34a", "#14532d", 12)
        + _t(140, 210, "Resultado: alta · moderada · baja · muy baja", 13, NEGRO, True)
    )
    return _svgfig("Cómo funciona GRADE", _svg(700, 250, body),
                   "La certeza se califica para cada desenlace, no para cada estudio. Los criterios para subir solo se aplican a la evidencia observacional.")


# =============================================================================
# MÓDULO 16
# =============================================================================
def bio_rubin():
    body = (
        _box(20, 110, 130, 60, ["Datos con", "faltantes"], "#f3f4f6", "#6b7280", "#111827", 13)
        + "".join(_arr(152, 140, 225, 40 + k * 70) for k in range(4))
        + "".join(_box(228, 18 + k * 70, 130, 44, [f"Imputación {k + 1}" if k < 3 else "Imputación m"], "#dbeafe", "#2563eb", "#1e3a8a", 12) for k in range(4))
        + "".join(_arr(360, 40 + k * 70, 400, 40 + k * 70) for k in range(4))
        + "".join(_box(402, 18 + k * 70, 120, 44, [f"Q̂{k + 1}, U{k + 1}" if k < 3 else "Q̂m, Um"], "#fef3c7", "#f59e0b", "#92400e", 12) for k in range(4))
        + "".join(_arr(524, 40 + k * 70, 560, 140) for k in range(4))
        + _box(562, 105, 128, 70, ["Reglas de Rubin", "promedio de Q̂", "T = Ū + (1+1/m)B"], "#dcfce7", "#16a34a", "#14532d", 11)
    )
    return _svgfig("Imputación múltiple: imputar, analizar, combinar", _svg(700, 300, body),
                   "Cada conjunto imputado se analiza con el mismo modelo. La varianza entre imputaciones (B) refleja cuánto no sabemos de los datos faltantes.")


def bio_love_plot():
    cov = ["Edad materna", "Educación materna", "Controles prenatales", "Edad del padre"]
    antes, despues = [-0.264, -0.613, -0.137, -0.160], [0.079, -0.121, 0.029, 0.101]
    fg = FigF("Diferencia estandarizada de medias", "", (-0.75, 0.75), (0.3, 4.7), w=620, h=260, hx=True)
    fg.rect(-0.1, 0.1, 0.3, 4.7, color=VERDE, op=0.12).line([0, 0], [0.3, 4.7], color=NEGRO, w=1)
    for i, (c, a, d) in enumerate(zip(cov, antes, despues)):
        y = 4 - i
        fg.seg(a, y, d, y, color=GRIS).pt(a, y, color=ROJO, size=110).pt(d, y, color=AZUL, size=110)
        fg.txt(0.72, y, c, align="right", bold=True)
    for v in (-0.6, -0.4, -0.2, 0, 0.2):
        fg.txt(v, 0.3, _co(v, 1), dy=12, color="#374151")
    fg.txt(-0.72, 4.55, "● antes", color=ROJO, bold=True, align="left").txt(-0.52, 4.55, "● después de IPTW", color=AZUL, bold=True, align="left")
    return F("Balance antes y después de ponderar", [("", fg,
             "Valores de la práctica 16.5. La franja verde es el umbral de ±0,1. La ponderación corrige casi todo el desbalance, pero la educación materna queda justo por fuera: el modelo de propensión necesita mejorar.")])


def bio_encogimiento():
    rng = np.random.default_rng(16)
    n = rng.integers(5, 400, 25)
    real = np.clip(rng.normal(0.10, 0.02, 25), 0.03, 0.2)
    obs = rng.binomial(n, real) / n
    tau2, p = 0.02 ** 2, 0.10
    v = p * (1 - p) / n
    sh = (obs / v + p / tau2) / (1 / v + 1 / tau2)
    fg = FigF("Pacientes atendidos (escala log)", "Mortalidad", (np.log(4), np.log(450)), (0, 0.42), w=620, h=290, hx=True, hy=False)
    for a, b, k in zip(obs, sh, n):
        fg.seg(np.log(k), a, np.log(k), b, color=GRIS)
    fg.scatter(np.log(n), obs, color=ROJO, size=50, op=0.85).scatter(np.log(n), sh, color=AZUL, size=50, op=0.9)
    fg.line([np.log(4), np.log(450)], [p, p], color=NEGRO, dash=True, w=1.5)
    fg.txt(np.log(5), 0.4, "● tasa cruda", color=ROJO, bold=True, align="left").txt(np.log(5), 0.37, "● estimación del modelo mixto", color=AZUL, bold=True, align="left")
    for t in (5, 20, 100, 400):
        fg.txt(np.log(t), 0, str(t), dy=12, color="#374151")
    return F("Encogimiento hacia la media", [("", fg,
             "25 hospitales simulados. Los pequeños tienen tasas crudas extremas por azar; el modelo mixto las acerca a la media general en proporción a su poca información. Los grandes casi no se mueven.")])


FIGURAS_BIO = {k: v for k, v in dict(globals()).items()
               if k.startswith("bio_") and callable(v) and getattr(v, "__module__", "") == __name__}
FIGURAS.update(FIGURAS_BIO)
