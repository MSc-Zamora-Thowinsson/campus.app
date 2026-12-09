"""Figuras didácticas del curso de Econometría.

Solo usa numpy/pandas/altair (disponibles en Streamlit Cloud). Los datos
simulados usan semillas fijas para que cada figura sea siempre la misma.
"""
import math

import numpy as np

from figuras import Fig, F, FIGURAS, AZUL, ROJO, VERDE, NARANJA, MORADO, TEAL, GRIS, NEGRO

# ---------------------------------------------------------------------------
# Densidades (sin scipy)
# ---------------------------------------------------------------------------
lg = math.lgamma


def norm_pdf(x):
    return np.exp(-np.asarray(x) ** 2 / 2) / math.sqrt(2 * math.pi)


def t_pdf(x, k):
    c = math.exp(lg((k + 1) / 2) - lg(k / 2)) / math.sqrt(k * math.pi)
    return c * (1 + np.asarray(x) ** 2 / k) ** (-(k + 1) / 2)


def chi2_pdf(x, k):
    x = np.asarray(x, float)
    return np.where(x > 0, np.exp((k / 2 - 1) * np.log(np.maximum(x, 1e-300)) - x / 2 - (k / 2) * math.log(2) - lg(k / 2)), 0)


def f_pdf(x, d1, d2):
    x = np.asarray(x, float)
    lb = lg(d1 / 2) + lg(d2 / 2) - lg((d1 + d2) / 2)
    with np.errstate(divide="ignore"):
        v = 0.5 * (d1 * np.log(d1 * x) + d2 * math.log(d2) - (d1 + d2) * np.log(d1 * x + d2)) - np.log(x) - lb
    return np.where(x > 0, np.exp(v), 0)


def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def _svg_box(x, y, w, h, text, fill, stroke, color):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 6}" text-anchor="middle" font-weight="800" font-size="16" fill="{color}">{text}</text>')


_DEFS = ('<defs><marker id="ah" markerWidth="12" markerHeight="12" refX="10" refY="4" orient="auto">'
         '<path d="M0,0 L0,8 L11,4 z" fill="#111827"/></marker>'
         '<marker id="ahr" markerWidth="12" markerHeight="12" refX="10" refY="4" orient="auto">'
         '<path d="M0,0 L0,8 L11,4 z" fill="#dc2626"/></marker></defs>')


# =============================================================================
# MÓDULO 1
# =============================================================================
def dag_confusor():
    svg = f"""<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" style="max-width:640px;width:100%;font-family:Inter,Arial,sans-serif">{_DEFS}
 {_svg_box(230, 20, 180, 60, "C: Gravedad", "#fff8e6", "#f59e0b", "#b45309")}
 {_svg_box(30, 200, 180, 60, "X: Médicos", "#e0eafc", "#2563eb", "#1d4ed8")}
 {_svg_box(430, 200, 180, 60, "Y: Mortalidad", "#fde2e2", "#dc2626", "#b91c1c")}
 <line x1="280" y1="82" x2="150" y2="196" stroke="#111827" stroke-width="2.5" marker-end="url(#ah)"/>
 <line x1="360" y1="82" x2="490" y2="196" stroke="#111827" stroke-width="2.5" marker-end="url(#ah)"/>
 <line x1="212" y1="230" x2="424" y2="230" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="8 5" marker-end="url(#ahr)"/>
 <text x="318" y="220" text-anchor="middle" font-size="13" fill="#b91c1c" font-weight="700">¿Efecto causal?</text>
 <text x="150" y="130" font-size="12" fill="#374151">más graves → más médicos</text>
 <text x="430" y="130" font-size="12" fill="#374151">más graves → más muertes</text>
 <text x="320" y="290" text-anchor="middle" font-size="12" fill="#374151">Sin controlar por C, la correlación entre X y Y mezcla el efecto causal con el del confusor.</text>
</svg>"""
    return {"titulo": "Un confusor en un diagrama causal (DAG)", "svg": svg,
            "nota": "C abre un 'camino trasero' X ← C → Y. Controlar por C cierra ese camino y deja solo el efecto de X sobre Y."}


# =============================================================================
# MÓDULO 2
# =============================================================================
def _salarios_sim(seed=7, n_por=40):
    rng = np.random.default_rng(seed)
    ed = np.repeat([8, 10, 12, 14, 16], n_por)
    y = -0.9 + 0.54 * ed + rng.normal(0, 1.2 + 0.08 * (ed - 8), ed.size)
    return ed, y


def esperanza_condicional():
    ed, y = _salarios_sim()
    jit = ed + np.random.default_rng(1).uniform(-0.35, 0.35, ed.size)
    base = lambda: Fig("Años de educación", "Salario por hora", (6, 18), (0, 14))
    p1 = base().scatter(jit, y)
    means = {e: y[ed == e].mean() for e in [8, 10, 12, 14, 16]}
    p2 = base().scatter(jit, y, op=0.25)
    for e, m in means.items():
        p2.pt(e, m, f"{m:.1f}".replace(".", ","), color=ROJO, size=110)
    p3 = base().scatter(jit, y, op=0.25)
    for e, m in means.items():
        p3.pt(e, m, color=ROJO, size=90)
    p3.f(lambda x: -0.9 + 0.54 * x, 6.5, 17.5, "E(salario | educ)", color=ROJO, at=-1, dy=-10, align="right")
    return F("La esperanza condicional E(y | x)", [
        ("Los datos", p1, "Para cada nivel de educación hay muchas personas con salarios muy distintos."),
        ("El promedio en cada nivel", p2, "La esperanza condicional es el salario promedio para cada nivel de educación."),
        ("La función de regresión", p3, "Si los promedios caen sobre una recta, E(salario | educ) = β₀ + β₁·educ. Esa recta es la regresión poblacional."),
    ])


def dist_normal_t():
    x = np.linspace(-4.5, 4.5, 300)
    fg = Fig("Valor", "Densidad", (-4.5, 4.5), (0, 0.43))
    fg.line(x, norm_pdf(x), "Normal estándar", color=NEGRO, at=150, dy=-10, w=3)
    fg.line(x, t_pdf(x, 3), "t con 3 g.l.", color=ROJO, dash=True, at=235, dx=6, dy=-4)
    fg.line(x, t_pdf(x, 10), "t con 10 g.l.", color=AZUL, at=60, dx=-6, align="right", dy=-6)
    return F("La t de Student frente a la normal", [("", fg,
             "La t tiene colas más pesadas: hay más probabilidad de valores extremos. Con más grados de libertad se parece cada vez más a la normal.")])


def dist_chi_f():
    x = np.linspace(0.01, 25, 300)
    a = Fig("Valor", "Densidad", (0, 25), (0, 0.5), title="Chi-cuadrado", w=320)
    for k, c, at in [(2, AZUL, 12), (5, VERDE, 36), (10, ROJO, 96)]:
        a.line(x, chi2_pdf(x, k), f"k = {k}", color=c, at=at, dx=8, dy=-8)
    xf = np.linspace(0.01, 5, 300)
    b = Fig("Valor", "Densidad", (0, 5), (0, 1.0), title="F de Fisher", w=320)
    b.line(xf, f_pdf(xf, 3, 30), "F(3, 30)", color=AZUL, at=50, dx=6, dy=-6)
    b.line(xf, f_pdf(xf, 10, 100), "F(10, 100)", color=ROJO, at=40, dx=6, dy=-6)
    return F("Las distribuciones chi-cuadrado y F", [("", [a, b],
             "Ambas solo toman valores positivos y son asimétricas. La chi-cuadrado aparece en pruebas LM, Wald y razón de verosimilitud; la F, en las pruebas de restricciones múltiples.")])


def sesgo_eficiencia():
    x = np.linspace(-1, 5, 300)
    fg = Fig("Valor del estimador", "Densidad", (-1, 5), (0, 1.45))
    fg.line(x, norm_pdf((x - 2) / 0.8) / 0.8, "A: insesgado, alta varianza", color=AZUL, at=230, dx=6)
    fg.line(x, norm_pdf((x - 2.4) / 0.3) / 0.3, "B: sesgado, baja varianza", color=ROJO, at=145, dx=10)
    fg.seg(2, 0, 2, 1.4, color=NEGRO, dash=True, w=2).txt(2, 1.4, "θ verdadero", dy=-6, bold=True)
    fg.txt(4.2, 0.9, "ECM(A) = 0,64", color=AZUL, bold=True).txt(4.2, 0.78, "ECM(B) = 0,25", color=ROJO, bold=True)
    return F("Insesgadez, eficiencia y error cuadrático medio", [("", fg,
             "A acierta en promedio pero es impreciso; B está corrido pero es muy preciso. Con ECM = varianza + sesgo², B tiene menor error total (0,09 + 0,16 = 0,25 frente a 0,64).")])


def consistencia_fig():
    x = np.linspace(0, 4, 400)
    fg = Fig("Valor del estimador", "Densidad", (0, 4), (0, 9))
    for n, c in [(10, GRIS), (100, AZUL), (1000, ROJO)]:
        sd, mu = 1.5 / math.sqrt(n), 2 + 1 / n
        fg.line(x, norm_pdf((x - mu) / sd) / sd, f"n = {n}", color=c, at=int((mu + sd * 0.9) / 4 * 399), dx=6)
    fg.seg(2, 0, 2, 8.9, color=NEGRO, dash=True, w=2).txt(2, 8.9, "θ", dx=-8, dy=6, bold=True)
    return F("Consistencia: la distribución se concentra al crecer n", [("", fg,
             "Con muestras más grandes, la distribución del estimador se concentra alrededor del verdadero valor. Este estimador tiene un pequeño sesgo (1/n) que desaparece con n: es sesgado pero consistente.")])


def region_rechazo():
    x = np.linspace(-4, 4, 400)

    def base():
        return Fig("Estadístico t", "Densidad", (-4, 4), (0, 0.45)).line(x, norm_pdf(x), color=NEGRO, w=2.5)
    p1 = base()
    for a, b in [(-4, -1.96), (1.96, 4)]:
        xs = np.linspace(a, b, 60)
        p1.area(xs, 0, norm_pdf(xs), color=ROJO, op=0.5)
    p1.txt(-2.8, 0.06, "2,5%", bold=True, color=ROJO).txt(2.8, 0.06, "2,5%", bold=True, color=ROJO)
    p1.txt(-1.96, 0, "−1,96", dy=-8).txt(1.96, 0, "1,96", dy=-8).txt(0, 0.2, "No se rechaza H₀ (95%)", bold=True)
    p2 = base()
    xs = np.linspace(1.645, 4, 60)
    p2.area(xs, 0, norm_pdf(xs), color=ROJO, op=0.5).txt(2.8, 0.06, "5%", bold=True, color=ROJO).txt(1.645, 0, "1,645", dy=-8)
    p3 = base()
    for a, b in [(-4, -2.3), (2.3, 4)]:
        xs = np.linspace(a, b, 60)
        p3.area(xs, 0, norm_pdf(xs), color=MORADO, op=0.5)
    p3.seg(2.3, 0, 2.3, 0.3, color=MORADO, dash=False, w=2.5).txt(2.3, 0.3, "t observado = 2,3", dy=-8, color=MORADO, bold=True)
    p3.txt(0, 0.12, "valor p = área morada = 0,021", bold=True, color=MORADO)
    return F("Regiones de rechazo y valor p", [
        ("Dos colas (α = 5%)", p1, "Con H₁: θ ≠ θ₀ se rechaza si |t| > 1,96: el 5% se reparte en las dos colas."),
        ("Una cola (α = 5%)", p2, "Con H₁: θ > θ₀ todo el 5% está en la cola derecha y el valor crítico baja a 1,645."),
        ("Valor p", p3, "El valor p es la probabilidad, si H₀ fuera cierta, de un estadístico al menos tan extremo como el observado. Con t = 2,3 (dos colas), p = 0,021: se rechaza al 5% pero no al 1%."),
    ])


# =============================================================================
# MÓDULO 3
# =============================================================================
def frp():
    fg = Fig("x (educación)", "y (salario)", (6, 18.5), (0, 13))
    fg.f(lambda x: -0.9 + 0.54 * x, 6.5, 18, "E(y|x) = β₀ + β₁x", color=ROJO, at=-1, dy=-10, align="right")
    ys = np.linspace(0, 13, 200)
    for x0 in [8, 12, 16]:
        mu = -0.9 + 0.54 * x0
        dens = norm_pdf((ys - mu) / 1.4) / 1.4
        fg.line(x0 + 3.2 * dens, ys, color=AZUL, w=2)
        fg.seg(x0, 0, x0, 13, color=GRIS, dash=True, w=1).pt(x0, mu, color=ROJO, size=60)
    return F("La función de regresión poblacional", [("", fg,
             "Para cada valor de x, y tiene una distribución (curvas azules). La recta une los promedios: E(y|x). Con homocedasticidad, todas las distribuciones tienen la misma dispersión.")])


def mco_construccion():
    rng = np.random.default_rng(3)
    x = np.sort(rng.uniform(8, 18, 14))
    y = -0.9 + 0.54 * x + rng.normal(0, 1.3, x.size)
    b1 = np.cov(x, y, ddof=1)[0, 1] / np.var(x, ddof=1)
    b0 = y.mean() - b1 * x.mean()
    base = lambda: Fig("x", "y", (7, 19), (0, 12))
    p1 = base().scatter(x, y, color=AZUL, size=60, op=0.9)
    p2 = base().scatter(x, y, color=AZUL, size=60, op=0.9).f(lambda t: b0 + b1 * t, 7.5, 18.5, f"ŷ = {b0:.2f} + {b1:.2f}x".replace(".", ","), color=ROJO, at=-1, dy=-10, align="right")
    p2.pt(x.mean(), y.mean(), "(x̄, ȳ)", color=NEGRO)
    p3 = base().f(lambda t: b0 + b1 * t, 7.5, 18.5, "Recta MCO", color=ROJO, at=-1, dy=-10, align="right")
    for xi, yi in zip(x, y):
        p3.seg(xi, yi, xi, b0 + b1 * xi, color=VERDE if yi > b0 + b1 * xi else NARANJA, dash=False, w=2)
    p3.scatter(x, y, color=AZUL, size=60, op=0.9)
    return F("Mínimos cuadrados ordinarios paso a paso", [
        ("Los datos", p1, "Cada punto es una observación (xᵢ, yᵢ)."),
        ("La recta MCO", p2, "MCO elige la recta con β̂₁ = Cov(x,y)/Var(x). Siempre pasa por el punto de medias (x̄, ȳ)."),
        ("Los residuos", p3, "Los segmentos son los residuos ûᵢ = yᵢ − ŷᵢ (verdes positivos, naranjas negativos). MCO minimiza la suma de sus cuadrados, y los residuos suman cero."),
    ])


def descomposicion():
    fg = Fig("x", "y", (0, 10), (0, 10))
    fg.f(lambda x: 1 + 0.8 * x, 0.3, 9.7, "ŷ (recta MCO)", color=ROJO, at=-1, dy=-10, align="right")
    fg.seg(0, 4, 10, 4, color=GRIS, dash=True, w=2).txt(10, 4, "ȳ", dx=-6, dy=-8, align="right", bold=True)
    xi, yi, yh = 7.5, 8.9, 1 + 0.8 * 7.5
    fg.pt(xi, yi, "(xᵢ, yᵢ)", color=AZUL)
    fg.seg(xi + 0.25, 4, xi + 0.25, yi, color=NEGRO, dash=False, w=3).txt(xi + 0.35, (4 + yi) / 2, "yᵢ − ȳ (total)", align="left", bold=True)
    fg.seg(xi - 0.2, 4, xi - 0.2, yh, color=VERDE, dash=False, w=3).txt(xi - 0.3, (4 + yh) / 2, "ŷᵢ − ȳ (explicada)", align="right", color=VERDE, bold=True)
    fg.seg(xi - 0.2, yh, xi - 0.2, yi, color=NARANJA, dash=False, w=3).txt(xi - 0.3, (yh + yi) / 2, "ûᵢ (residuo)", align="right", color="#b45309", bold=True)
    return F("Descomposición de la variación: STC = SEC + SRC", [("", fg,
             "Para cada observación, la distancia total a la media se divide en una parte explicada por la recta y un residuo. Sumando los cuadrados sobre todas las observaciones: STC = SEC + SRC, y R² = SEC/STC.")])


def formas_log():
    a = Fig("educ", "salario", (0, 20), (0, 9), title="Log-nivel: rendimiento constante en %", w=220)
    a.f(lambda e: np.exp(0.584 + 0.083 * e), 0, 20, "e^(0,584 + 0,083·educ)", color=AZUL, at=0, dx=6, dy=-10)
    b = Fig("x", "y", (0, 10), (0, 6), title="Log-log: elasticidad constante", w=220)
    b.f(lambda x: x ** 0.7, 0.01, 10, "y = x^0,7", color=ROJO, at=-1, dy=-10, align="right")
    c = Fig("x", "y", (0, 10), (0, 6), title="Nivel-log: rendimientos decrecientes", w=220)
    c.f(lambda x: 1 + 2 * np.log(x), 0.7, 10, "y = 1 + 2 log x", color=VERDE, at=-1, dy=-10, align="right")
    return F("Tres formas funcionales con logaritmos", [("", [a, b, c],
             "Izquierda: cada año de educación aumenta el salario en el mismo porcentaje (8,3%), por eso la curva se empina. Centro: 1% más de x da 0,7% más de y en cualquier punto. Derecha: cada aumento de 1% en x da el mismo aumento absoluto en y.")])


def varianza_b1():
    rng = np.random.default_rng(11)

    def panel(spread, title):
        fg = Fig("x", "y", (0, 20), (-2, 16), title=title, w=320)
        for _ in range(8):
            x = rng.uniform(10 - spread, 10 + spread, 30)
            y = 1 + 0.6 * x + rng.normal(0, 2, 30)
            b1 = np.cov(x, y, ddof=1)[0, 1] / np.var(x, ddof=1)
            b0 = y.mean() - b1 * x.mean()
            fg.f(lambda t, b0=b0, b1=b1: b0 + b1 * t, 0.5, 19.5, color=AZUL, w=1.5)
        fg.f(lambda t: 1 + 0.6 * t, 0.5, 19.5, "Recta verdadera", color=ROJO, w=3, at=-1, dy=-10, align="right")
        return fg
    return F("Más variación en x, estimaciones más precisas", [("", [panel(1.5, "Poca variación en x"), panel(8, "Mucha variación en x")],
             "Cada recta azul es una estimación con una muestra distinta de 30 observaciones. Con poca variación en x (izquierda), las pendientes varían muchísimo; con mucha variación (derecha) se agrupan cerca de la verdadera: Var(β̂₁) = σ²/STCₓ.")])


# =============================================================================
# MÓDULO 4
# =============================================================================
def ballentine():
    svg = """<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" style="max-width:600px;width:100%;font-family:Inter,Arial,sans-serif">
 <circle cx="300" cy="130" r="110" fill="#dc2626" fill-opacity="0.18" stroke="#dc2626" stroke-width="2"/>
 <circle cx="220" cy="230" r="100" fill="#2563eb" fill-opacity="0.18" stroke="#2563eb" stroke-width="2"/>
 <circle cx="380" cy="230" r="100" fill="#16a34a" fill-opacity="0.18" stroke="#16a34a" stroke-width="2"/>
 <text x="300" y="60" text-anchor="middle" font-weight="800" font-size="18" fill="#b91c1c">y</text>
 <text x="150" y="290" text-anchor="middle" font-weight="800" font-size="18" fill="#1d4ed8">x₁ (educación)</text>
 <text x="450" y="290" text-anchor="middle" font-weight="800" font-size="18" fill="#15803d">x₂ (habilidad)</text>
 <text x="240" y="180" text-anchor="middle" font-size="14" font-weight="700">A</text>
 <text x="360" y="180" text-anchor="middle" font-size="14" font-weight="700">B</text>
 <text x="300" y="205" text-anchor="middle" font-size="14" font-weight="700">C</text>
 <text x="300" y="265" text-anchor="middle" font-size="14" font-weight="700">D</text>
 <text x="300" y="330" text-anchor="middle" font-size="12" fill="#374151">A: variación de y explicada solo por x₁ · C: variación común a x₁, x₂ y y · D: correlación entre x₁ y x₂</text>
</svg>"""
    return {"titulo": "Diagrama de Ballentine: por qué omitir x₂ sesga a β₁", "svg": svg,
            "nota": "Con ambas variables, MCO usa solo el área A para estimar el efecto de x₁. Si se omite x₂, la regresión simple atribuye a x₁ también el área C, que en parte se debe a x₂: ese es el sesgo por variable omitida. Si x₁ y x₂ no se traslapan (D vacío), no hay sesgo (Kennedy, A Guide to Econometrics)."}


def vif_curva():
    r2 = np.linspace(0, 0.97, 200)
    fg = Fig("R²ⱼ (de xⱼ sobre los demás regresores)", "VIF = 1 / (1 − R²ⱼ)", (0, 1), (0, 35))
    fg.line(r2, 1 / (1 - r2), "VIF", color=ROJO, at=-1, dx=-6, align="right")
    fg.guide(0.5, 2, xl="0,5", yl="2").guide(0.9, 10, xl="0,9", yl="10").pt(0.9, 10, "Umbral práctico", color=ROJO)
    return F("Cómo crece la varianza con la multicolinealidad", [("", fg,
             "Mientras xⱼ esté poco relacionada con las demás variables, la varianza apenas cambia. Cuando R²ⱼ supera 0,9, la varianza de β̂ⱼ se multiplica por más de 10 y sigue creciendo de forma explosiva.")])


# =============================================================================
# MÓDULO 5
# =============================================================================
def prueba_t_regiones():
    x = np.linspace(-4, 4, 400)
    k = 25

    def base():
        return Fig("t con 25 g.l.", "Densidad", (-4, 4), (0, 0.42)).line(x, t_pdf(x, k), color=NEGRO, w=2.5)
    p1 = base()
    for a, b in [(-4, -2.06), (2.06, 4)]:
        xs = np.linspace(a, b, 60)
        p1.area(xs, 0, t_pdf(xs, k), color=ROJO, op=0.5)
    p1.txt(-2.06, 0, "−2,06", dy=-8).txt(2.06, 0, "2,06", dy=-8).txt(0, 0.18, "H₁: β ≠ 0", bold=True)
    p2 = base()
    xs = np.linspace(1.708, 4, 60)
    p2.area(xs, 0, t_pdf(xs, k), color=ROJO, op=0.5).txt(1.708, 0, "1,708", dy=-8).txt(0, 0.18, "H₁: β > 0", bold=True)
    p3 = base()
    xs = np.linspace(-4, -1.708, 60)
    p3.area(xs, 0, t_pdf(xs, k), color=ROJO, op=0.5).txt(-1.708, 0, "−1,708", dy=-8).txt(0, 0.18, "H₁: β < 0", bold=True)
    return F("Regiones de rechazo de la prueba t (α = 5%, 25 g.l.)", [
        ("Dos colas", p1, "Se rechaza H₀: β = 0 si |t| > 2,06."),
        ("Cola derecha", p2, "Si la teoría dice que el efecto solo puede ser positivo, se rechaza si t > 1,708."),
        ("Cola izquierda", p3, "Si la alternativa es un efecto negativo, se rechaza si t < −1,708."),
    ])


def ic_cobertura():
    rng = np.random.default_rng(2024)
    fg = Fig("Valor", "Muestra", (3.5, 8.5), (0, 21))
    fallas = 0
    for i in range(20):
        s = rng.normal(6, 3.7, 60)
        se = s.std(ddof=1) / math.sqrt(60)
        lo, hi = s.mean() - 2.0 * se, s.mean() + 2.0 * se
        ok = lo <= 6 <= hi
        fallas += (not ok)
        fg.seg(lo, i + 1, hi, i + 1, color=AZUL if ok else ROJO, dash=False, w=3).pt(s.mean(), i + 1, color=AZUL if ok else ROJO, size=30)
    fg.seg(6, 0, 6, 21, color=NEGRO, dash=True, w=2).txt(6, 21, "μ verdadero = 6", dy=-6, bold=True)
    return F("Qué significa un intervalo de confianza del 95%", [("", fg,
             f"Veinte muestras distintas, veinte intervalos. En promedio, el 95% contiene el verdadero valor; aquí fallan {fallas} (en rojo). El 95% describe el procedimiento, no un intervalo particular.")])


def dist_f_critico():
    x = np.linspace(0.01, 8, 400)
    fg = Fig("Valor de F(2, 522)", "Densidad", (0, 8), (0, 1.05))
    fg.line(x, f_pdf(x, 2, 522), "F(2, 522)", color=NEGRO, at=60, dx=6, dy=-6, w=2.5)
    xs = np.linspace(3.013, 8, 80)
    fg.area(xs, 0, f_pdf(xs, 2, 522), color=ROJO, op=0.5)
    fg.seg(3.013, 0, 3.013, 0.3, color=ROJO, dash=False, w=2).txt(3.013, 0.3, "valor crítico 5% = 3,01", dy=-8, color=ROJO, bold=True)
    fg.arrow(5.6, 0.5, 7.8, 0.5, color=MORADO).txt(6.7, 0.5, "F observada = 49,7 →", dy=-10, color=MORADO, bold=True)
    return F("La prueba F de experiencia y antigüedad (wage1)", [("", fg,
             "Bajo H₀ el estadístico sigue una F(2, 522). El valor observado (49,7) está muy lejos, a la derecha del valor crítico (3,01): se rechaza que ambas variables sean irrelevantes.")])


# =============================================================================
# MÓDULO 6
# =============================================================================
def aprox_log():
    b = np.linspace(-0.6, 0.6, 200)
    fg = Fig("β̂ (coeficiente en un modelo log-nivel)", "Cambio porcentual en y", (-0.6, 0.6), (-50, 85))
    fg.line(b, 100 * b, "Aproximación 100·β", color=GRIS, dash=True, at=-1, dy=12, align="right")
    fg.line(b, 100 * (np.exp(b) - 1), "Exacto 100·(e^β − 1)", color=ROJO, at=-1, dy=-10, align="right")
    fg.pt(-0.2965, -25.66, "β = −0,297: −25,7% (no −29,7%)", color=MORADO, dy=14)
    fg.pt(0.4, 49.18, "β = 0,4: +49,2% (no +40%)", color=AZUL, dx=-8, align="right")
    return F("Cuándo falla la aproximación logarítmica", [("", fg,
             "Para coeficientes pequeños (|β| < 0,1) la aproximación es buena. Para coeficientes grandes, sobre todo con dummies, hay que usar el cálculo exacto.")])


def cuadratica_exper():
    fg = Fig("Años de experiencia", "Efecto sobre log(salario)", (0, 52), (0, 0.65))
    fg.f(lambda e: 0.041 * e - 0.000714 * e ** 2, 0, 50, "0,041·exper − 0,000714·exper²", color=AZUL, at=-1, dx=-6, dy=-10, align="right")
    fg.guide(28.7, 0.041 * 28.7 - 0.000714 * 28.7 ** 2, xl="28,7", yl="máximo").pt(28.7, 0.589, "Punto de giro", color=ROJO)
    fg.txt(10, 0.15, "Efecto marginal positivo y decreciente", bold=True, color=VERDE)
    return F("Rendimiento de la experiencia con un término cuadrático (wage1)", [("", fg,
             "El primer año de experiencia aumenta el salario cerca de 4%; cada año adicional aporta menos. Después de 28,7 años el efecto marginal se vuelve negativo, aunque hay pocas observaciones en ese rango.")])


def banda_prediccion():
    rng = np.random.default_rng(5)
    x = rng.uniform(0, 10, 60)
    y = 2 + 0.8 * x + rng.normal(0, 1.5, 60)
    X = np.column_stack([np.ones(60), x])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    res = y - X @ b
    s2 = res @ res / 58
    XtXi = np.linalg.inv(X.T @ X)
    xs = np.linspace(0, 10, 100)
    Xs = np.column_stack([np.ones(100), xs])
    se_m = np.sqrt(s2 * np.einsum("ij,jk,ik->i", Xs, XtXi, Xs))
    se_p = np.sqrt(se_m ** 2 + s2)
    yh = Xs @ b
    fg = Fig("x", "y", (0, 10), (-2, 16))
    fg.area(xs, yh - 2 * se_p, yh + 2 * se_p, color=NARANJA, op=0.18)
    fg.area(xs, yh - 2 * se_m, yh + 2 * se_m, color=AZUL, op=0.3)
    fg.scatter(x, y, color=NEGRO, size=22, op=0.6)
    fg.line(xs, yh, "Recta estimada", color=AZUL, at=-1, dy=-10, align="right")
    fg.txt(1.5, 13.5, "Banda azul: IC del valor esperado", color=AZUL, bold=True, align="left").txt(1.5, 12.2, "Banda naranja: intervalo de predicción individual", color="#b45309", bold=True, align="left")
    return F("Intervalo de confianza vs. intervalo de predicción", [("", fg,
             "La banda del valor esperado es estrecha y más angosta cerca de la media de x. La de una observación individual es mucho más ancha porque suma la varianza del error σ², que no desaparece con más datos.")])


# =============================================================================
# MÓDULO 7
# =============================================================================
def dummy_intercepto():
    fg = Fig("Años de educación", "log(salario)", (6, 18), (0.4, 2.2))
    fg.f(lambda e: 0.5 + 0.08 * e, 6, 18, "Hombres", color=AZUL, at=-1, dy=-10, align="right")
    fg.f(lambda e: 0.5 - 0.297 + 0.08 * e, 6, 18, "Mujeres", color=ROJO, at=-1, dy=14, align="right")
    fg.seg(12, 0.5 - 0.297 + 0.96, 12, 0.5 + 0.96, color=NEGRO, dash=False, w=3).txt(12.2, 0.5 + 0.96 - 0.15, "δ₀ = −0,297", align="left", bold=True)
    return F("Una variable binaria desplaza el intercepto", [("", fg,
             "Con la misma educación, el log del salario de las mujeres es 0,297 menor: dos rectas paralelas. La pendiente (rendimiento de la educación) es la misma.")])


def dummy_pendiente():
    def base(): return Fig("Años de educación", "log(salario)", (6, 18), (0.2, 2.4))
    p1 = base().f(lambda e: 0.5 + 0.08 * e, 6, 18, "Hombres", color=AZUL, at=-1, dy=-10, align="right") \
        .f(lambda e: 0.2 + 0.08 * e, 6, 18, "Mujeres", color=ROJO, at=-1, dy=14, align="right")
    p2 = base().f(lambda e: 0.5 + 0.08 * e, 6, 18, "Hombres: pendiente β₁", color=AZUL, at=0, dx=8, dy=-12, align="left") \
        .f(lambda e: 0.0 + 0.11 * e, 6, 18, "Mujeres: pendiente β₁ + δ₁", color=ROJO, at=0, dx=8, dy=16, align="left")
    return F("Diferencias de intercepto y de pendiente", [
        ("Solo intercepto", p1, "Sin interacción, la brecha es la misma para cualquier nivel de educación."),
        ("Intercepto y pendiente", p2, "Con la interacción mujer × educ, el rendimiento de la educación puede diferir. En wage1, δ₁ no es significativo: los datos se parecen más al primer gráfico."),
    ])


def mpl_fig():
    rng = np.random.default_rng(8)
    x = rng.uniform(0, 20, 150)
    p = 1 / (1 + np.exp(-(-4 + 0.4 * x)))
    y = (rng.uniform(size=150) < p).astype(float)
    X = np.column_stack([np.ones(150), x])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    fg = Fig("x", "P(y = 1)", (0, 20), (-0.3, 1.3))
    fg.scatter(x, y + rng.uniform(-0.03, 0.03, 150), color=GRIS, size=20, op=0.6)
    fg.f(lambda t: b[0] + b[1] * t, 0, 20, "Probabilidad lineal", color=ROJO, at=-1, dy=-10, align="right")
    fg.f(lambda t: 1 / (1 + np.exp(-(-4 + 0.4 * t))), 0, 20, "Logística", color=AZUL, dash=True, at=150, dx=8, dy=14)
    fg.seg(0, 0, 20, 0, color=NEGRO, dash=False, w=1).seg(0, 1, 20, 1, color=NEGRO, dash=False, w=1)
    return F("El modelo de probabilidad lineal y sus límites", [("", fg,
             "Los puntos son 0 o 1. La recta del MPL puede predecir probabilidades negativas o mayores que 1 en los extremos; una función en forma de S (Módulo 13) se mantiene entre 0 y 1.")])


# =============================================================================
# MÓDULOS 8 y 9
# =============================================================================
def hetero_embudo():
    rng = np.random.default_rng(12)
    x = rng.uniform(1, 10, 150)
    a = Fig("Ingreso", "Gasto en alimentos", (0, 11), (0, 14), title="Homocedasticidad", w=320)
    a.scatter(x, 1 + x + rng.normal(0, 1, 150)).f(lambda t: 1 + t, 0.5, 10.5, color=ROJO, w=2.5)
    b = Fig("Ingreso", "Gasto en alimentos", (0, 11), (0, 14), title="Heterocedasticidad", w=320)
    b.scatter(x, 1 + x + rng.normal(0, 0.25 * x, 150)).f(lambda t: 1 + t, 0.5, 10.5, color=ROJO, w=2.5)
    return F("Homocedasticidad frente a heterocedasticidad", [("", [a, b],
             "A la derecha, la dispersión alrededor de la recta crece con el ingreso: forma de embudo. La recta sigue bien estimada, pero las fórmulas usuales de los errores estándar ya no son válidas.")])


def atenuacion_fig():
    rng = np.random.default_rng(21)
    xs = rng.normal(0, 2, 2000)
    y = 1 + 1.0 * xs + rng.normal(0, 1, 2000)
    xo = xs + rng.normal(0, 2, 2000)
    a = Fig("x* (sin error)", "y", (-8, 8), (-8, 10), title="Variable medida sin error", w=320)
    a.scatter(xs[:300], y[:300]).f(lambda t: 1 + t, -7.5, 7.5, "pendiente ≈ 1,0", color=ROJO, at=-1, dy=-10, align="right")
    b1 = np.cov(xo, y, ddof=1)[0, 1] / np.var(xo, ddof=1)
    b = Fig("x = x* + error", "y", (-8, 8), (-8, 10), title="Variable medida con error", w=320)
    b.scatter(xo[:300], y[:300]).f(lambda t: y.mean() - b1 * xo.mean() + b1 * t, -7.5, 7.5, f"pendiente ≈ {b1:.2f}".replace(".", ","), color=ROJO, at=-1, dy=-10, align="right")
    return F("Sesgo de atenuación por error de medición", [("", [a, b],
             "El error en x 'estira' la nube horizontalmente y aplana la recta. Con varianza del error igual a la de x*, la pendiente cae a la mitad: factor σ²x*/(σ²x* + σ²e) = 4/(4 + 4) = 0,5.")])


def influencia_fig():
    rng = np.random.default_rng(4)
    x = rng.uniform(1, 6, 20)
    y = 2 + 0.8 * x + rng.normal(0, 0.6, 20)
    xo, yo = 15, 3
    X = np.column_stack([np.ones(20), x])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    X2 = np.column_stack([np.ones(21), np.append(x, xo)])
    b2 = np.linalg.lstsq(X2, np.append(y, yo), rcond=None)[0]
    fg = Fig("x", "y", (0, 16), (0, 16))
    fg.scatter(x, y, color=AZUL, size=50, op=0.8).pt(xo, yo, "Observación influyente (alto leverage)", color=ROJO, dx=-8, dy=-12, align="right")
    fg.f(lambda t: b[0] + b[1] * t, 0.5, 15.5, "Sin la observación", color=AZUL, at=-1, dy=-10, align="right")
    fg.f(lambda t: b2[0] + b2[1] * t, 0.5, 15.5, "Con la observación", color=ROJO, dash=True, at=-1, dy=14, align="right")
    return F("Una sola observación puede cambiar la recta", [("", fg,
             "El punto rojo está lejos del resto en x (mucho leverage) y fuera del patrón. Arrastra la recta y cambia la pendiente de forma sustancial. Por eso se revisa la distancia de Cook antes de interpretar.")])


# =============================================================================
# MÓDULO 10
# =============================================================================
def tendencias_fig():
    rng = np.random.default_rng(31)
    t = np.arange(40)
    a = 10 + 0.5 * t + rng.normal(0, 1.2, 40)
    b = 5 + 0.3 * t + rng.normal(0, 0.9, 40)
    p1 = Fig("Año", "Valor", (0, 40), (0, 35)).line(t, a, "Serie A", color=AZUL, at=-1, dy=-10, align="right").line(t, b, "Serie B", color=ROJO, at=-1, dy=14, align="right")
    X = np.column_stack([np.ones(40), b])
    bb = np.linalg.lstsq(X, a, rcond=None)[0]
    r2 = np.corrcoef(a, b)[0, 1] ** 2
    p2 = Fig("Serie B", "Serie A", (0, 20), (5, 35)).scatter(b, a, size=40).f(lambda x: bb[0] + bb[1] * x, 3, 18, f"R² = {r2:.2f}".replace(".", ","), color=ROJO, at=-1, dy=-10, align="right")
    ra = a - np.polyval(np.polyfit(t, a, 1), t)
    rb = b - np.polyval(np.polyfit(t, b, 1), t)
    r2d = np.corrcoef(ra, rb)[0, 1] ** 2
    p3 = Fig("B sin tendencia", "A sin tendencia", (-3, 3), (-4, 4)).scatter(rb, ra, size=40).txt(1.5, 3.4, f"R² = {r2d:.2f}".replace(".", ","), bold=True, color=ROJO)
    return F("Regresión espuria por tendencias comunes", [
        ("Dos series con tendencia", p1, "Las series A y B se generaron de forma independiente; solo comparten una tendencia creciente."),
        ("Regresión en niveles", p2, "Al regresar A sobre B, el R² es altísimo: parece una relación fuerte."),
        ("Quitando la tendencia", p3, "Cuando se elimina la tendencia de ambas, la relación desaparece. Incluir una tendencia temporal en la regresión produce el mismo resultado."),
    ])


def autocorr_fig():
    rng = np.random.default_rng(42)
    e = rng.normal(0, 1, 80)
    u = np.zeros(80)
    for t in range(1, 80):
        u[t] = 0.8 * u[t - 1] + e[t]
    t = np.arange(80)
    a = Fig("Periodo", "Error", (0, 80), (-4.5, 4.5), title="Sin autocorrelación (ρ = 0)", w=320)
    a.line(t, e, color=AZUL, w=1.8).seg(0, 0, 80, 0, color=NEGRO, dash=False, w=1)
    b = Fig("Periodo", "Error", (0, 80), (-4.5, 4.5), title="Autocorrelación positiva (ρ = 0,8)", w=320)
    b.line(t, u, color=ROJO, w=1.8).seg(0, 0, 80, 0, color=NEGRO, dash=False, w=1)
    return F("Errores sin y con autocorrelación", [("", [a, b],
             "Con ρ = 0 los errores saltan alrededor de cero sin patrón. Con ρ = 0,8, un error positivo tiende a ser seguido por otro positivo: aparecen rachas largas por encima y por debajo de cero.")])


# =============================================================================
# MÓDULO 11
# =============================================================================
def simultaneidad():
    rng = np.random.default_rng(9)

    def eqs(ud, us):
        # Demanda: q = 20 − p + ud ; Oferta: q = 2 + 0,8p + us
        p = (18 + ud - us) / 1.8
        return 20 - p + ud, p
    a = Fig("Cantidad", "Precio", (0, 25), (0, 22))
    qs, ps = zip(*[eqs(rng.normal(0, 3), rng.normal(0, 3)) for _ in range(40)])
    a.scatter(qs, ps, color=MORADO, size=50, op=0.8)
    X = np.column_stack([np.ones(40), qs])
    bb = np.linalg.lstsq(X, ps, rcond=None)[0]
    a.f(lambda q: bb[0] + bb[1] * q, 3, 22, "Recta MCO: ni oferta ni demanda", color=NEGRO, dash=True, at=-1, dy=-10, align="right")
    a.f(lambda q: 20 - q, 2, 18, "Demanda verdadera", color=AZUL, at=0, dx=8).f(lambda q: (q - 2) / 0.8, 2, 18, "Oferta verdadera", color=ROJO, at=-1, dy=-10, align="right")
    b = Fig("Cantidad", "Precio", (0, 25), (0, 22))
    qs2, ps2 = zip(*[eqs(z, rng.normal(0, 0.3)) for z in np.linspace(-6, 6, 25)])
    b.scatter(qs2, ps2, color=MORADO, size=50, op=0.8)
    b.f(lambda q: (q - 2) / 0.8, 2, 20, "Oferta verdadera", color=ROJO, at=-1, dy=-10, align="right")
    for z in (-6, 0, 6):
        b.f(lambda q, z=z: 20 + z - q, 4, 24, color=AZUL, w=1.5)
    b.txt(21, 4, "La demanda se desplaza (instrumento)", color=AZUL, bold=True, align="right")
    return F("El problema de identificación con simultaneidad", [
        ("Ambas curvas se mueven", a, "Si oferta y demanda reciben choques, los equilibrios forman una nube. La recta MCO no estima ni la oferta ni la demanda."),
        ("Solo se mueve la demanda", b, "Si un factor desplaza solo la demanda (por ejemplo, el ingreso de los consumidores), los equilibrios recorren la curva de oferta: ese factor es un instrumento para estimar la oferta."),
    ])


def dag_iv():
    svg = f"""<svg viewBox="0 0 680 300" xmlns="http://www.w3.org/2000/svg" style="max-width:680px;width:100%;font-family:Inter,Arial,sans-serif">{_DEFS}
 {_svg_box(20, 180, 170, 60, "Z: Instrumento", "#eafaf1", "#16a34a", "#15803d")}
 {_svg_box(255, 180, 170, 60, "X: Educación", "#e0eafc", "#2563eb", "#1d4ed8")}
 {_svg_box(490, 180, 170, 60, "Y: Salario", "#fde2e2", "#dc2626", "#b91c1c")}
 <rect x="345" y="25" width="170" height="60" rx="12" fill="#f3f4f6" stroke="#9ca3af" stroke-width="2" stroke-dasharray="6 4"/>
 <text x="430" y="61" text-anchor="middle" font-weight="800" font-size="16" fill="#374151">U: Habilidad</text>
 <line x1="192" y1="210" x2="250" y2="210" stroke="#111827" stroke-width="2.5" marker-end="url(#ah)"/>
 <line x1="427" y1="210" x2="485" y2="210" stroke="#111827" stroke-width="2.5" marker-end="url(#ah)"/>
 <line x1="400" y1="88" x2="350" y2="176" stroke="#111827" stroke-width="2.5" marker-end="url(#ah)"/>
 <line x1="460" y1="88" x2="540" y2="176" stroke="#111827" stroke-width="2.5" marker-end="url(#ah)"/>
 <path d="M105,245 C200,300 480,300 570,245" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="8 5"/>
 <text x="337" y="296" text-anchor="middle" font-size="13" fill="#b91c1c" font-weight="700">Exclusión: este camino NO debe existir</text>
 <text x="221" y="168" text-anchor="middle" font-size="12" fill="#15803d" font-weight="700">Relevancia</text>
 <text x="20" y="40" font-size="13" fill="#15803d" font-weight="700">Exogeneidad: Z no está</text>
 <text x="20" y="58" font-size="13" fill="#15803d" font-weight="700">relacionada con U</text>
</svg>"""
    return {"titulo": "La lógica de las variables instrumentales", "svg": svg,
            "nota": "La habilidad (U) afecta la educación y el salario: MCO está sesgado. Un instrumento Z mueve la educación (relevancia), no está relacionado con U y no afecta el salario por otro camino (exclusión). VI usa solo la variación de X causada por Z."}


# =============================================================================
# MÓDULOS 12 y 13
# =============================================================================
def fe_vs_pooled():
    rng = np.random.default_rng(15)
    cols = [AZUL, ROJO, VERDE, MORADO]
    xs, ys, ids = [], [], []
    for i, (cx, a) in enumerate([(2, 9), (4, 6), (6, 3), (8, 0)]):
        x = cx + rng.uniform(-1, 1, 8)
        xs.append(x)
        ys.append(a + 1.0 * x + rng.normal(0, 0.35, 8))
    allx, ally = np.concatenate(xs), np.concatenate(ys)
    bp = np.polyfit(allx, ally, 1)

    def base():
        fg = Fig("x (por ejemplo, afiliación sindical)", "y", (0, 10), (0, 14))
        for x, y, c in zip(xs, ys, cols):
            fg.scatter(x, y, color=c, size=45, op=0.85)
        return fg
    p1 = base().f(lambda t: np.polyval(bp, t), 0.5, 9.5, f"MCO agrupado: pendiente {bp[0]:.2f}".replace(".", ","), color=NEGRO, dash=True, at=-1, dy=-10, align="right")
    p2 = base()
    for x, y, c in zip(xs, ys, cols):
        b1 = np.polyfit(x - x.mean(), y - y.mean(), 1)[0]
        p2.f(lambda t, x=x, y=y: y.mean() + 1.0 * (t - x.mean()), x.min() - 0.3, x.max() + 0.3, color=c, w=3)
    p2.txt(5, 13, "Efectos fijos: pendiente común ≈ 1", bold=True)
    return F("Efectos fijos frente a MCO agrupado", [
        ("MCO agrupado", p1, "Cuatro individuos (colores). Los que tienen x alto tienen un efecto individual aᵢ bajo. Mezclando a todos, la pendiente sale negativa: el efecto individual contamina la estimación."),
        ("Efectos fijos", p2, "Efectos fijos compara a cada individuo consigo mismo: dentro de cada color la relación es positiva (pendiente 1). El efecto individual queda absorbido por el intercepto de cada uno."),
    ])


def logit_probit_cdf():
    z = np.linspace(-6, 6, 300)
    fg = Fig("Índice z = β₀ + xβ", "P(y = 1)", (-6, 6), (-0.25, 1.25))
    fg.line(z, 1 / (1 + np.exp(-z)), "Logit Λ(z)", color=AZUL, at=230, dx=8, dy=14)
    fg.line(z, [norm_cdf(v / 1.6) for v in z], "Probit Φ(z/1,6)", color=ROJO, dash=True, at=70, dx=8, dy=-8)
    fg.line(z, 0.5 + 0.12 * z, "MPL", color=GRIS, at=-1, dy=-8, align="right")
    fg.seg(-6, 0, 6, 0, color=NEGRO, dash=False, w=1).seg(-6, 1, 6, 1, color=NEGRO, dash=False, w=1)
    return F("Funciones de enlace: logit, probit y probabilidad lineal", [("", fg,
             "Logit y probit son casi idénticos al reescalar (coeficientes logit ≈ 1,6 × probit) y siempre están entre 0 y 1. El efecto marginal es máximo en P = 0,5 y se reduce en los extremos. El MPL es una recta que se sale del rango.")])


def tobit_fig():
    rng = np.random.default_rng(17)
    x = rng.uniform(0, 10, 150)
    ys = -4 + 1.0 * x + rng.normal(0, 2, 150)
    y = np.maximum(0, ys)
    b = np.polyfit(x, y, 1)
    fg = Fig("x", "Horas trabajadas (y)", (0, 10), (-6, 9))
    fg.scatter(x[ys > 0], y[ys > 0], color=AZUL, size=30).scatter(x[ys <= 0], ys[ys <= 0], color=GRIS, size=25, op=0.4).scatter(x[ys <= 0], y[ys <= 0], color=ROJO, size=25, op=0.7)
    fg.f(lambda t: -4 + t, 0, 10, "E(y*|x) verdadera", color=NEGRO, at=-1, dy=-10, align="right")
    fg.f(lambda t: np.polyval(b, t), 0, 10, "MCO con los ceros", color=NARANJA, dash=True, at=-1, dy=14, align="right")
    fg.txt(1, -5.3, "Gris: valor latente y* < 0 (no observado)", align="left", color="#374151").txt(1, 0.6, "Rojo: se observa y = 0", align="left", color=ROJO, bold=True)
    return F("Solución de esquina: por qué MCO falla y se usa Tobit", [("", fg,
             "Muchas observaciones se acumulan en cero. MCO con los ceros aplana la pendiente porque ignora que el verdadero valor latente sería negativo. El Tobit modela explícitamente la censura.")])


# =============================================================================
# MÓDULO 14
# =============================================================================
def did_fig():
    c0, c1, t0, t1 = 82517, 101308, 63693, 70619
    cf = t0 + (c1 - c0)

    def base():
        fg = Fig("Año", "Precio real promedio (dólares de 1978)", (1977, 1982), (55000, 108000), x_raw=True)
        fg.line([1978, 1981], [c0, c1], "Lejos del incinerador (control)", color=AZUL, at=-1, dx=-8, dy=-10, align="right").pt(1978, c0, color=AZUL).pt(1981, c1, color=AZUL)
        fg.line([1978, 1981], [t0, t1], "Cerca del incinerador (tratado)", color=ROJO, at=-1, dx=-8, dy=16, align="right").pt(1978, t0, color=ROJO).pt(1981, t1, color=ROJO)
        fg.seg(1979.5, 55000, 1979.5, 108000, color=GRIS, dash=True, w=1.5).txt(1979.5, 106000, "Anuncio", dx=6, align="left", color="#374151")
        return fg
    p1 = base()
    p2 = base().line([1978, 1981], [t0, cf], "Contrafactual (tendencia paralela)", color=ROJO, dash=True, at=-1, dx=-8, dy=-8, align="right")
    p3 = base().line([1978, 1981], [t0, cf], color=ROJO, dash=True)
    p3.seg(1981.1, t1, 1981.1, cf, color=NEGRO, dash=False, w=3).txt(1981.2, (t1 + cf) / 2, "DD = −11.864", align="left", bold=True)
    return F("Diferencias en diferencias: el incinerador de North Andover (kielmc)", [
        ("Los cuatro promedios", p1, "Las casas cerca del incinerador ya valían menos en 1978. Comparar solo en 1981 confundiría esa diferencia previa con el efecto."),
        ("El contrafactual", p2, "Si sin el incinerador ambos grupos hubieran subido lo mismo (tendencias paralelas), las casas cercanas habrían llegado a la línea punteada."),
        ("El efecto estimado", p3, "La distancia entre lo observado y el contrafactual es el estimador DD: (70.619 − 63.693) − (101.308 − 82.517) = −11.864 dólares."),
    ])


def rd_fig():
    rng = np.random.default_rng(23)
    x = rng.uniform(-50, 50, 300)
    y = 20 + 0.15 * x + 6 * (x >= 0) + rng.normal(0, 3, 300)
    fg = Fig("Puntaje (centrado en el umbral)", "Resultado", (-50, 50), (5, 42))
    fg.scatter(x[x < 0], y[x < 0], color=AZUL, size=22, op=0.5).scatter(x[x >= 0], y[x >= 0], color=ROJO, size=22, op=0.5)
    bl = np.polyfit(x[(x < 0) & (x > -25)], y[(x < 0) & (x > -25)], 1)
    br = np.polyfit(x[(x >= 0) & (x < 25)], y[(x >= 0) & (x < 25)], 1)
    fg.f(lambda t: np.polyval(bl, t), -25, 0, color=AZUL, w=4).f(lambda t: np.polyval(br, t), 0, 25, color=ROJO, w=4)
    fg.seg(0, 5, 0, 42, color=NEGRO, dash=True, w=2).txt(0, 41, "Umbral", dx=6, align="left", bold=True)
    fg.seg(0.8, np.polyval(bl, 0), 0.8, np.polyval(br, 0), color=VERDE, dash=False, w=4)
    fg.txt(2, (np.polyval(bl, 0) + np.polyval(br, 0)) / 2, f"Efecto ≈ {np.polyval(br, 0) - np.polyval(bl, 0):.1f}".replace(".", ","), align="left", color=VERDE, bold=True)
    return F("Regresión discontinua nítida", [("", fg,
             "Quienes superan el umbral reciben el tratamiento (rojo). Con regresiones lineales locales a cada lado, dentro de una ventana, el salto en el umbral estima el efecto local del tratamiento.")])


def soporte_comun():
    p = np.linspace(0.005, 0.995, 300)

    def beta_pdf(x, a, b):
        return np.exp((a - 1) * np.log(x) + (b - 1) * np.log(1 - x) - (lg(a) + lg(b) - lg(a + b)))
    fg = Fig("Puntaje de propensión p(x)", "Densidad", (0, 1), (0, 3.6))
    fg.line(p, beta_pdf(p, 2, 5), "No tratados", color=AZUL, at=60, dx=8, dy=-6)
    fg.line(p, beta_pdf(p, 5, 2), "Tratados", color=ROJO, at=240, dx=-8, dy=-6, align="right")
    fg.rect(0.1, 0.9, 0, 3.6, color=VERDE, op=0.08).txt(0.5, 3.35, "Soporte común", bold=True, color=VERDE)
    return F("El soporte común en el puntaje de propensión", [("", fg,
             "Solo se pueden comparar tratados y no tratados con puntajes parecidos. En los extremos casi no hay unidades del otro grupo: esas observaciones se excluyen o se ponderan con cuidado.")])


# =============================================================================
# MÓDULO 15
# =============================================================================
def acf_pacf():
    lags = np.arange(1, 13)
    a = Fig("Rezago", "Autocorrelación", (0, 13), (-0.2, 1), title="ACF de un AR(1) con φ = 0,75", w=320)
    a.stems(lags, 0.75 ** lags, color=AZUL).seg(0, 0, 13, 0, color=NEGRO, dash=False, w=1)
    b = Fig("Rezago", "Autocorrelación parcial", (0, 13), (-0.2, 1), title="PACF del mismo AR(1)", w=320)
    b.stems(lags, np.where(lags == 1, 0.75, 0.0), color=ROJO).seg(0, 0, 13, 0, color=NEGRO, dash=False, w=1)
    return F("Huella de un proceso AR(1)", [("", [a, b],
             "La ACF decae geométricamente (0,75, 0,56, 0,42…); la PACF se corta después del primer rezago. Ese patrón identifica un AR(1).")])


def rw_vs_ar():
    rng = np.random.default_rng(10)
    e = rng.normal(0, 1, 150)
    rw = np.cumsum(e)
    ar = np.zeros(150)
    for t in range(1, 150):
        ar[t] = 0.5 * ar[t - 1] + e[t]
    t = np.arange(150)
    fg = Fig("Periodo", "Valor", (0, 150), (min(rw.min(), -4) - 1, max(rw.max(), 4) + 1))
    fg.line(t, rw, "Caminata aleatoria (φ = 1)", color=ROJO, at=-1, dx=-6, dy=-10, align="right", w=2)
    fg.line(t, ar, "AR(1) estacionario (φ = 0,5)", color=AZUL, at=40, dy=22, w=2)
    fg.seg(0, 0, 150, 0, color=NEGRO, dash=False, w=1)
    return F("Raíz unitaria frente a serie estacionaria (mismos choques)", [("", fg,
             "Con los mismos choques, el AR(1) estacionario vuelve siempre a cero. La caminata aleatoria acumula los choques y se aleja sin volver: sus efectos son permanentes y su varianza crece con el tiempo.")])


def cointegracion_fig():
    rng = np.random.default_rng(27)
    x = 50 + np.cumsum(rng.normal(0, 1, 120))
    y = 5 + 0.9 * x + rng.normal(0, 1.2, 120)
    t = np.arange(120)
    a = Fig("Periodo", "Nivel", (0, 120), (min(x.min(), y.min()) - 2, max(x.max(), y.max()) + 2), title="Dos series I(1)", w=320)
    a.line(t, x, "x", color=AZUL, at=-1, dx=-6, dy=14, align="right", w=2).line(t, y, "y", color=ROJO, at=-1, dx=-6, dy=-10, align="right", w=2)
    r = y - 5 - 0.9 * x
    b = Fig("Periodo", "y − 5 − 0,9x", (0, 120), (-5, 5), title="Su combinación lineal es estacionaria", w=320)
    b.line(t, r, color=VERDE, w=2).seg(0, 0, 120, 0, color=NEGRO, dash=False, w=1)
    return F("Cointegración", [("", [a, b],
             "Cada serie deambula sin volver a una media (I(1)), pero se mueven juntas. La diferencia y − 0,9x fluctúa alrededor de una constante: es la relación de equilibrio de largo plazo.")])


def garch_fig():
    rng = np.random.default_rng(33)
    n, w, a, b = 400, 0.05, 0.10, 0.88
    s2, r = np.zeros(n), np.zeros(n)
    s2[0] = w / (1 - a - b)
    for t in range(1, n):
        s2[t] = w + a * r[t - 1] ** 2 + b * s2[t - 1]
        r[t] = math.sqrt(s2[t]) * rng.normal()
    t = np.arange(n)
    fg = Fig("Día", "Rendimiento (%)", (0, n), (-7, 7))
    fg.line(t, r, color=GRIS, w=1.2)
    fg.line(t, 2 * np.sqrt(s2), color=ROJO, w=2)
    fg.txt(5, 6.2, "Banda roja: ± 2 desviaciones estándar condicionales", align="left", color=ROJO, bold=True)
    fg.line(t, -2 * np.sqrt(s2), color=ROJO, w=2)
    return F("Agrupamiento de volatilidad: GARCH(1,1) simulado", [("", fg,
             "Con α = 0,10 y β = 0,88 (α + β = 0,98), los periodos de alta volatilidad persisten. La banda roja es la volatilidad condicional estimada por el modelo, que se ajusta día a día.")])


# =============================================================================
# MÓDULO 16
# =============================================================================
def cuantilica_fig():
    rng = np.random.default_rng(19)
    x = rng.uniform(6, 18, 400)
    s = 0.15 + 0.03 * (x - 6)
    y = 0.6 + 0.08 * x + s * rng.normal(size=400)
    fg = Fig("Años de educación", "log(salario)", (6, 18), (0.5, 3.4))
    fg.scatter(x, y, color=GRIS, size=16, op=0.45)
    for q, z, c in [(0.1, -1.2816, AZUL), (0.5, 0.0, NEGRO), (0.9, 1.2816, ROJO)]:
        fg.f(lambda t, z=z: 0.6 + 0.08 * t + (0.15 + 0.03 * (t - 6)) * z, 6, 18, f"τ = {q}".replace(".", ","), color=c, at=-1, dx=-6, dy=-8, align="right")
    return F("Regresión cuantílica: el efecto varía a lo largo de la distribución", [("", fg,
             "Cuando la dispersión crece con x, las rectas de los cuantiles se abren: la pendiente del cuantil 0,9 es mayor que la del 0,1. MCO solo describiría la media.")])


def sesgo_varianza():
    rng = np.random.default_rng(7)
    f = lambda x: np.sin(1.5 * x)
    xtr = np.sort(rng.uniform(-2, 2, 16))
    ytr = f(xtr) + rng.normal(0, 0.35, 16)
    xte = rng.uniform(-1.9, 1.9, 400)
    yte = f(xte) + rng.normal(0, 0.35, 400)
    deg = np.arange(1, 12)
    tr, te = [], []
    for d in deg:
        c = np.polyfit(xtr, ytr, d)
        tr.append(np.mean((np.polyval(c, xtr) - ytr) ** 2))
        te.append(np.mean((np.polyval(c, xte) - yte) ** 2))
    te = np.array(te)
    fg = Fig("Complejidad (grado del polinomio)", "Error cuadrático medio", (1, 11), (0, 0.8))
    fg.line(deg, tr, "Error dentro de muestra", color=AZUL, at=-1, dx=-6, dy=14, align="right")
    fg.line(deg, np.minimum(te, 0.8), "Error fuera de muestra", color=ROJO, at=-3, dx=-6, dy=-10, align="right")
    best = int(deg[int(np.argmin(te))])
    fg.pt(best, float(te.min()), f"Óptimo: grado {best}", color=VERDE, dy=16)
    fg.txt(1.6, 0.74, "Subajuste", bold=True, color="#374151", align="left").txt(10.8, 0.74, "Sobreajuste", bold=True, color="#374151", align="right")
    return F("El dilema sesgo-varianza", [("", fg,
             "Con 16 observaciones, el error dentro de muestra siempre baja al agregar complejidad. El error con datos nuevos baja hasta el grado óptimo y luego se dispara: el modelo aprende el ruido. La validación cruzada busca ese punto.")])


def lasso_path():
    b_ols = np.array([2.0, -1.5, 1.0, 0.7, -0.4, 0.25, 0.1, -0.05])
    lam = np.linspace(0, 2.2, 200)
    fg = Fig("λ (penalización)", "Coeficiente", (0, 2.2), (-1.7, 2.2))
    cols = [AZUL, ROJO, VERDE, MORADO, NARANJA, TEAL, GRIS, NEGRO]
    for j, (b, c) in enumerate(zip(b_ols, cols)):
        fg.line(lam, np.sign(b) * np.maximum(np.abs(b) - lam, 0), color=c, w=2.2)
        if j < 6:
            fg.txt(0.02, b, f"x{j + 1}", color=c, bold=True, align="left", dx=4, dy=-8)
    fg.seg(0, 0, 2.2, 0, color=NEGRO, dash=False, w=1)
    return F("Trayectoria de los coeficientes LASSO (diseño ortogonal)", [("", fg,
             "Con λ = 0 se obtienen los coeficientes de MCO. Al aumentar λ, cada coeficiente se reduce y llega exactamente a cero; las variables con efectos pequeños salen primero. En un diseño ortogonal, LASSO es el 'umbral suave' de MCO.")])


FIGURAS_ECOM = {k: v for k, v in dict(globals()).items()
                if callable(v) and getattr(v, "__module__", "") == __name__ and not k.startswith("_")
                and k not in {"norm_pdf", "t_pdf", "chi2_pdf", "f_pdf", "norm_cdf"}}
FIGURAS.update(FIGURAS_ECOM)
