"""Figuras didácticas del curso de Estadística Aplicada.

Mismo motor que las figuras de Economía y Econometría (Altair). Los datos
simulados usan semillas fijas para que cada figura sea siempre la misma.
"""
import math

import numpy as np

from figuras import Fig, F, FIGURAS, AZUL, ROJO, VERDE, NARANJA, MORADO, TEAL, GRIS, NEGRO
from figuras_ecom import norm_pdf, t_pdf, chi2_pdf, norm_cdf, _svg_box, _DEFS

SQ2PI = math.sqrt(2 * math.pi)


class FigCat(Fig):
    """Figura con eje horizontal sin números (categorías rotuladas a mano)."""
    def _x(self):
        import altair as alt
        return alt.X("x:Q", title=self.xt, scale=alt.Scale(domain=self.xd, nice=False, zero=False),
                     axis=alt.Axis(grid=False, labels=False, ticks=False))


def npdf(x, m=0.0, s=1.0):
    return np.exp(-((np.asarray(x, float) - m) / s) ** 2 / 2) / (s * SQ2PI)


def _bins(fg, data, edges, color=AZUL, op=0.75, dens=False):
    c, e = np.histogram(data, bins=edges)
    if dens:
        c = c / (c.sum() * np.diff(e))
    for k, (a, b) in enumerate(zip(e[:-1], e[1:])):
        if c[k] > 0:
            fg.rect(a, b, 0, c[k], color=color, op=op)
    return c


def _lognorm_pdf(x, mu, s):
    x = np.asarray(x, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(x > 0, np.exp(-(np.log(np.maximum(x, 1e-12)) - mu) ** 2 / (2 * s * s)) / (np.maximum(x, 1e-12) * s * SQ2PI), 0)


def _binom_pmf(n, p):
    k = np.arange(n + 1)
    return k, np.array([math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in k])


def _pois_pmf(lam, kmax):
    k = np.arange(kmax + 1)
    return k, np.array([math.exp(-lam) * lam ** i / math.factorial(i) for i in k])


# =============================================================================
# MÓDULO 1
# =============================================================================
def est_poblacion_muestra():
    pts_p = "".join(f'<circle cx="{110 + (i % 12) * 17 + (8 if (i // 12) % 2 else 0)}" cy="{70 + (i // 12) * 17}" r="5" fill="#93c5fd"/>' for i in range(120))
    sel = [3, 17, 26, 40, 51, 66, 79, 88, 97, 110]
    pts_s = "".join(f'<circle cx="{110 + (i % 12) * 17 + (8 if (i // 12) % 2 else 0)}" cy="{70 + (i // 12) * 17}" r="6" fill="#dc2626"/>' for i in sel)
    smp = "".join(f'<circle cx="{470 + (j % 5) * 22}" cy="{120 + (j // 5) * 24}" r="7" fill="#dc2626"/>' for j in range(10))
    svg = f"""<svg viewBox="0 0 660 300" xmlns="http://www.w3.org/2000/svg" style="max-width:660px;width:100%;font-family:Inter,Arial,sans-serif">{_DEFS}
 <rect x="90" y="45" width="250" height="200" rx="18" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
 {pts_p}{pts_s}
 <text x="215" y="30" text-anchor="middle" font-weight="800" font-size="16" fill="#1d4ed8">Población (N): parámetros μ, σ, p</text>
 <rect x="445" y="95" width="150" height="90" rx="14" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
 {smp}
 <text x="520" y="80" text-anchor="middle" font-weight="800" font-size="16" fill="#b91c1c">Muestra (n): x̄, s, p̂</text>
 <line x1="345" y1="120" x2="438" y2="120" stroke="#111827" stroke-width="2.5" marker-end="url(#ah)"/>
 <text x="392" y="110" text-anchor="middle" font-size="13" font-weight="700">Muestreo</text>
 <line x1="440" y1="170" x2="348" y2="170" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="7 5" marker-end="url(#ahr)"/>
 <text x="394" y="192" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c">Inferencia</text>
 <text x="330" y="285" text-anchor="middle" font-size="12" fill="#374151">Con un diseño probabilístico, la muestra permite estimar los parámetros y medir el error de esa estimación.</text>
</svg>"""
    return {"titulo": "Población, muestra e inferencia", "svg": svg,
            "nota": "La estadística descriptiva resume la muestra; la inferencial va de regreso a la población con una medida de incertidumbre."}


# =============================================================================
# MÓDULO 2
# =============================================================================
def _ingresos(n=400, seed=5):
    return np.random.default_rng(seed).lognormal(np.log(1.6), 0.55, n)


def est_histograma_clases():
    x = _ingresos()
    x = x[x < 8]
    def base():
        return Fig("Ingreso mensual (millones de pesos)", "Número de personas", (0, 8), (0, 230))
    p1 = base()
    _bins(p1, x, np.linspace(0, 8, 3), color=GRIS)
    p2 = base()
    _bins(p2, x, np.linspace(0, 8, 11))
    p2.txt(5.5, 200, f"Sturges: k ≈ 1 + 3,322·log₁₀({x.size}) ≈ {1 + 3.322 * math.log10(x.size):.0f}".replace(".", ","), bold=True, color="#374151")
    p3 = Fig("Ingreso mensual (millones de pesos)", "Número de personas", (0, 8), (0, 40))
    _bins(p3, x, np.linspace(0, 8, 81), color=NARANJA)
    return F("El mismo conjunto de datos con distinto número de clases", [
        ("Muy pocas clases", p1, "Con 2 clases solo se ve que hay más personas con ingresos bajos. Se pierde la forma."),
        ("Un número razonable", p2, "Con 10 clases (lo que sugiere Sturges) aparece la forma: un pico en ingresos bajos y una cola larga a la derecha."),
        ("Demasiadas clases", p3, "Con 80 clases cada barra tiene pocos datos y el histograma se llena de picos que son ruido, no estructura."),
    ])


def est_formas():
    x = np.linspace(-4, 8, 400)
    def p(title):
        return Fig("Valor", "Densidad", (-4, 8), (0, 0.45), title=title, w=290, h=220)
    a = p("Simétrica").line(x, npdf(x, 2, 1.2), color=AZUL)
    b = p("Asimétrica a la derecha").line(x, _lognorm_pdf(x + 3, 1.0, 0.45), color=ROJO)
    c = p("Asimétrica a la izquierda").line(x, _lognorm_pdf(7 - x, 1.0, 0.45), color=VERDE)
    d = p("Bimodal").line(x, 0.5 * npdf(x, 0, 1) + 0.5 * npdf(x, 4.5, 1.1), color=MORADO)
    return F("Las formas más comunes de una distribución", [
        ("Simétrica y asimétricas", [a, b, c], "La cola larga indica el sentido de la asimetría: los ingresos tienen cola a la derecha; la edad de muerte en países desarrollados, a la izquierda."),
        ("Bimodal", d, "Dos picos casi siempre indican que se mezclaron dos poblaciones distintas. Antes de resumir con un promedio, conviene separarlas."),
    ])


def est_eje_cero():
    a = FigCat("", "Tasa de desempleo (%)", (0, 3), (10.0, 10.5), title="Eje recortado: parece un salto enorme", w=300, h=260)
    b = FigCat("", "Tasa de desempleo (%)", (0, 3), (0, 12), title="Eje desde cero: la diferencia real", w=300, h=260)
    for fg in (a, b):
        fg.rect(0.4, 1.3, fg.yd[0], 10.1, color=AZUL, op=0.8).rect(1.7, 2.6, fg.yd[0], 10.4, color=ROJO, op=0.8)
        fg.txt(0.85, 10.1, "10,1%", dy=-8, bold=True).txt(2.15, 10.4, "10,4%", dy=-8, bold=True)
        fg.txt(0.85, fg.yd[0], "Año 1", dy=12, color="#374151", bold=True).txt(2.15, fg.yd[0], "Año 2", dy=12, color="#374151", bold=True)
    return F("Cómo un eje recortado exagera una diferencia", [("", [a, b],
             "Los mismos dos datos. A la izquierda la barra del año 2 parece cuatro veces más alta; a la derecha se ve lo que pasó: un aumento de 0,3 puntos.")])


# =============================================================================
# MÓDULO 3
# =============================================================================
def est_media_mediana_moda():
    mu, s = 1.0, 0.6
    x = np.linspace(0.01, 12, 500)
    y = _lognorm_pdf(x, mu, s)
    moda, mediana, media = math.exp(mu - s * s), math.exp(mu), math.exp(mu + s * s / 2)
    def base():
        return Fig("Ingreso (millones de pesos)", "Densidad", (0, 12), (0, 0.3)).line(x, y, color=NEGRO, w=2.5)
    p1 = base()
    p1.seg(moda, 0, moda, float(_lognorm_pdf(moda, mu, s)), color=VERDE, dash=False, w=2.5).txt(moda, 0.2, f"Moda {moda:.2f}".replace(".", ","), color=VERDE, bold=True, dx=-6, align="right")
    p2 = base()
    p2.area(x[x <= mediana], 0, y[x <= mediana], color=AZUL, op=0.25, label="50%", lx=1.8, ly=0.06)
    p2.seg(mediana, 0, mediana, float(_lognorm_pdf(mediana, mu, s)), color=AZUL, dash=False, w=2.5).txt(mediana, 0.27, f"Mediana {mediana:.2f}".replace(".", ","), color=AZUL, bold=True, dx=10, align="left")
    p3 = base()
    for v, c, lab, yy, al in [(moda, VERDE, "Moda", 0.12, "right"), (mediana, AZUL, "Mediana", 0.26, "left"), (media, ROJO, "Media", 0.215, "left")]:
        p3.seg(v, 0, v, yy, color=c, dash=False, w=2.5).txt(v, yy, f"{lab} {v:.2f}".replace(".", ","), color=c, bold=True, dx=-6 if al == "right" else 6, align=al)
    return F("Media, mediana y moda en una distribución asimétrica", [
        ("La moda", p1, "La moda está en el pico: el ingreso más frecuente."),
        ("La mediana", p2, "La mediana divide el área en dos mitades iguales: la mitad de las personas gana menos que ella."),
        ("La media", p3, "La cola derecha arrastra a la media hacia valores altos. Por eso, con asimetría positiva: moda < mediana < media, y la mediana describe mejor al hogar típico."),
    ])


def est_ojiva():
    x = np.sort(_ingresos(200, 9))
    fg = Fig("Ingreso mensual (millones de pesos)", "Proporción acumulada", (0, 6), (0, 1.02))
    xs = np.r_[0, x]
    ys = np.r_[0, np.arange(1, x.size + 1) / x.size]
    fg.line(xs, ys, "Ojiva", color=AZUL, at=150, dx=8, dy=10)
    for q, c in [(0.25, VERDE), (0.5, ROJO), (0.75, MORADO)]:
        v = float(np.quantile(x, q))
        lab = {0.25: "Q₁", 0.5: "Mediana", 0.75: "Q₃"}[q]
        fg.guide(v, q, f"{v:.2f}".replace(".", ","), f"{int(q * 100)}%", color=c).pt(v, q, lab, color=c, dx=-8, dy=-8, align="right")
    return F("Leer cuartiles en la ojiva (frecuencia acumulada)", [("", fg,
             "Para leer un percentil, se parte del eje vertical (25%, 50%, 75%) hasta la curva y se baja al eje horizontal. La distancia entre Q₁ y Q₃ es el rango intercuartílico.")])


# =============================================================================
# MÓDULO 4
# =============================================================================
def est_desviaciones():
    d = np.array([4, 6, 7, 9, 14.0])
    m = d.mean()
    def base():
        fg = Fig("Valor", "Dato", (0, 16), (0, 6))
        return fg
    p1 = base()
    for i, v in enumerate(d):
        p1.pt(v, i + 1, f"{v:g}", color=AZUL, dy=-12)
    p2 = base()
    p2.seg(m, 0, m, 6, color=ROJO, dash=False, w=2.5).txt(m, 6, "x̄ = 8", dy=-6, color=ROJO, bold=True)
    for i, v in enumerate(d):
        p2.seg(m, i + 1, v, i + 1, color=NARANJA, dash=False, w=3).pt(v, i + 1, color=AZUL)
        p2.txt((m + v) / 2, i + 1, f"{v - m:+g}", dy=-10, color="#b45309", bold=True)
    p3 = base()
    p3.seg(m, 0, m, 6, color=ROJO, dash=False, w=2.5)
    for i, v in enumerate(d):
        dv = v - m
        p3.rect(min(m, v), max(m, v), i + 1 - 0.18 * abs(dv) / 6 - 0.05, i + 1 + 0.18 * abs(dv) / 6 + 0.05, color=NARANJA, op=0.45)
        p3.txt(v, i + 1, f"{dv * dv:g}", dx=12 if v > m else -12, align="left" if v > m else "right", bold=True)
    p3.txt(13, 0.5, "s² = 58/4 = 14,5   s = 3,81", bold=True, color=ROJO)
    return F("De las desviaciones a la varianza", [
        ("Los datos", p1, "Cinco datos: 4, 6, 7, 9 y 14."),
        ("Las desviaciones", p2, "Cada desviación mide la distancia a la media. Suman cero: las negativas compensan a las positivas, por eso no sirven para medir dispersión."),
        ("Elevar al cuadrado", p3, "Al elevarlas al cuadrado todas son positivas y las grandes pesan mucho más (el 14 aporta 36 de 58). Se divide entre n − 1 = 4 y se saca raíz para volver a las unidades de los datos."),
    ])


def est_regla_empirica():
    x = np.linspace(-4, 4, 400)
    def base():
        return Fig("Desviaciones estándar respecto a la media (z)", "Densidad", (-4, 4), (0, 0.45)).line(x, norm_pdf(x), color=NEGRO, w=2.5)
    pasos = []
    for k, pct, c in [(1, "68,3%", AZUL), (2, "95,4%", VERDE), (3, "99,7%", MORADO)]:
        fg = base()
        xs = np.linspace(-k, k, 200)
        fg.area(xs, 0, norm_pdf(xs), color=c, op=0.35, label=pct, lx=0, ly=0.12)
        fg.seg(-k, 0, -k, float(norm_pdf(k)), color=c, dash=False).seg(k, 0, k, float(norm_pdf(k)), color=c, dash=False)
        pasos.append((f"μ ± {k}σ", fg, f"Entre μ − {k}σ y μ + {k}σ queda cerca del {pct} de los datos de una distribución normal."
                      + (" Chebyshev garantiza al menos 75% con k = 2 y 88,9% con k = 3 para cualquier distribución." if k > 1 else "")))
    return F("La regla empírica (68–95–99,7)", pasos)


def est_boxplot():
    rng = np.random.default_rng(12)
    d = np.r_[rng.normal(3.4, 0.55, 60), [1.6, 1.9, 5.3]]
    q1, med, q3 = np.quantile(d, [0.25, 0.5, 0.75])
    ric = q3 - q1
    lo, hi = q1 - 1.5 * ric, q3 + 1.5 * ric
    wl, wh = d[d >= lo].min(), d[d <= hi].max()
    out = d[(d < lo) | (d > hi)]
    jit = rng.uniform(-0.25, 0.25, d.size)
    def base():
        return Fig("Peso al nacer (kg)", "", (1.2, 5.8), (-1.6, 1.6))
    p1 = base().scatter(d, jit, op=0.6)
    p2 = base().scatter(d, jit, op=0.25)
    p2.rect(q1, q3, -0.6, 0.6, color=AZUL, op=0.3).seg(med, -0.6, med, 0.6, color=NEGRO, dash=False, w=3)
    p2.txt(q1, 0.6, f"Q₁ = {q1:.2f}".replace(".", ","), dy=-8, bold=True).txt(q3, 0.6, f"Q₃ = {q3:.2f}".replace(".", ","), dy=-8, bold=True)
    p2.txt(med, -0.6, f"Mediana {med:.2f}".replace(".", ","), dy=14, bold=True)
    p3 = base()
    p3.rect(q1, q3, -0.6, 0.6, color=AZUL, op=0.3).seg(med, -0.6, med, 0.6, color=NEGRO, dash=False, w=3)
    for v, lab in [(lo, "Q₁ − 1,5·RIC"), (hi, "Q₃ + 1,5·RIC")]:
        p3.seg(v, -1.3, v, 1.3, color=ROJO).txt(v, 1.3, lab, dy=-6, color=ROJO, bold=True)
    p3.seg(wl, 0, q1, 0, color=NEGRO, dash=False, w=2).seg(q3, 0, wh, 0, color=NEGRO, dash=False, w=2)
    p3.seg(wl, -0.3, wl, 0.3, color=NEGRO, dash=False, w=2).seg(wh, -0.3, wh, 0.3, color=NEGRO, dash=False, w=2)
    for v in out:
        p3.pt(v, 0, color=ROJO, size=90)
    p3.txt(out.min(), 0, "atípicos", dy=20, color=ROJO, bold=True)
    return F("Construcción de un diagrama de caja", [
        ("Los datos", p1, "Peso al nacer de 63 bebés (en kilogramos), dispersos verticalmente solo para verlos mejor."),
        ("La caja", p2, f"La caja va de Q₁ a Q₃ y contiene el 50% central de los datos; la línea interior es la mediana. RIC = {ric:.2f} kg.".replace(".", ",", 1)),
        ("Vallas, bigotes y atípicos", p3, "Las vallas se ubican a 1,5 RIC de la caja. Los bigotes llegan al dato más extremo dentro de las vallas y los puntos que quedan fuera se marcan como posibles atípicos para revisarlos."),
    ])


def est_asimetria_curtosis():
    x = np.linspace(-5, 5, 500)
    a = Fig("Valor", "Densidad", (-5, 5), (0, 0.75), title="Misma varianza, colas distintas", w=320)
    a.line(x, norm_pdf(x), color=NEGRO)
    lap = np.exp(-np.abs(x) * math.sqrt(2)) / math.sqrt(2)
    a.line(x, lap, color=ROJO)
    uni = np.where(np.abs(x) <= math.sqrt(3), 1 / (2 * math.sqrt(3)), 0)
    a.line(x, uni, color=AZUL)
    a.txt(4.9, 0.70, "Laplace (g₂ = 3)", color=ROJO, bold=True, align="right")
    a.txt(4.9, 0.64, "Normal (g₂ = 0)", color=NEGRO, bold=True, align="right")
    a.txt(4.9, 0.58, "Uniforme (g₂ = −1,2)", color=AZUL, bold=True, align="right")
    xs = np.linspace(0.01, 10, 400)
    b = Fig("Valor", "Densidad", (0, 10), (0, 0.75), title="Asimetría positiva", w=320)
    b.line(xs, _lognorm_pdf(xs, 0.6, 0.4), color=VERDE).line(xs, _lognorm_pdf(xs, 0.6, 0.8), color=MORADO)
    b.txt(9.8, 0.70, "Cola moderada: g₁ ≈ 1,3", color=VERDE, bold=True, align="right")
    b.txt(9.8, 0.64, "Cola larga: g₁ ≈ 3,7", color=MORADO, bold=True, align="right")
    return F("Asimetría y curtosis", [("", [a, b],
             "Izquierda: tres distribuciones con la misma varianza; la Laplace tiene colas más pesadas que la normal (curtosis positiva) y la uniforme, colas livianas. Derecha: cuanto más larga la cola derecha, mayor la asimetría.")])


# =============================================================================
# MÓDULO 5
# =============================================================================
def _par(rho, n=80, seed=4):
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1, n)
    z = rng.normal(0, 1, n)
    x = (x - x.mean()) / x.std()
    z = z - z.mean()
    z = z - (z @ x) / (x @ x) * x
    z = z / z.std()
    y = rho * x + math.sqrt(max(1 - rho * rho, 0)) * z          # correlación muestral exactamente igual a rho
    return x, y


def est_cuadrantes():
    x, y = _par(0.65, 70, 8)
    x, y = 10 + 2 * x, 50 + 8 * y
    mx, my = x.mean(), y.mean()
    def base():
        return Fig("X: horas de estudio por semana", "Y: puntaje", (3, 17), (25, 75))
    p1 = base().scatter(x, y)
    p2 = base()
    p2.rect(mx, 17, my, 75, color=VERDE, op=0.15).rect(3, mx, 25, my, color=VERDE, op=0.15)
    p2.rect(3, mx, my, 75, color=ROJO, op=0.12).rect(mx, 17, 25, my, color=ROJO, op=0.12)
    p2.seg(mx, 25, mx, 75, color=NEGRO).seg(3, my, 17, my, color=NEGRO)
    up = (x - mx) * (y - my) > 0
    p2.scatter(x[up], y[up], color=VERDE, op=0.8).scatter(x[~up], y[~up], color=ROJO, op=0.8)
    p2.txt(15.5, 72, "+ · + > 0", bold=True, color=VERDE).txt(4.5, 28, "− · − > 0", bold=True, color=VERDE)
    p2.txt(4.5, 72, "− · + < 0", bold=True, color=ROJO).txt(15.5, 28, "+ · − < 0", bold=True, color=ROJO)
    r = np.corrcoef(x, y)[0, 1]
    return F("Los cuadrantes de la covarianza", [
        ("Los datos", p1, "Horas de estudio y puntaje de 70 estudiantes."),
        ("Signo de cada producto", p2, f"Con centro en (x̄, ȳ), los puntos verdes aportan productos positivos y los rojos negativos. Dominan los verdes, así que la covarianza es positiva (r = {r:.2f}).".replace(".", ",", 1)),
    ])


def est_correlaciones():
    figs = []
    for rho in [0.95, 0.5, 0.0, -0.7]:
        x, y = _par(rho, 70, 21)
        r = np.corrcoef(x, y)[0, 1]
        figs.append(Fig("x", "y", (-3, 3), (-3.2, 3.2), title=f"r = {r:.2f}".replace(".", ","), w=150, h=170).scatter(x, y, size=18))
    xq = np.linspace(-2.5, 2.5, 60)
    yq = xq ** 2 - 2 + np.random.default_rng(3).normal(0, 0.25, 60)
    q = Fig("x", "y", (-3, 3), (-3.2, 5), title=f"r = {np.corrcoef(xq, yq)[0, 1]:.2f}, relación perfecta en U".replace(".", ","), w=300, h=220).scatter(xq, yq, color=ROJO)
    return F("Qué mide (y qué no) el coeficiente de correlación", [
        ("Distintos valores de r", figs, "r mide qué tan cerca están los puntos de una recta y su dirección."),
        ("Una relación no lineal", q, "Aquí y depende por completo de x, pero r es casi cero: Pearson solo detecta asociación lineal."),
    ])


def est_anscombe():
    xs = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
    data = [
        (xs, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
        (xs, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
        (xs, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
        ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
    ]
    figs = []
    for i, (x, y) in enumerate(data):
        fg = Fig("x", "y", (2, 20), (2, 14), title=f"Conjunto {'I II III IV'.split()[i]}", w=150, h=170)
        fg.scatter(x, y, size=30, op=0.85).f(lambda t: 3 + 0.5 * t, 3, 19.5, color=ROJO, w=2)
        figs.append(fg)
    return F("El cuarteto de Anscombe (1973)", [("", figs,
             "Los cuatro conjuntos tienen la misma media de x (9) y de y (7,5), la misma correlación (0,816) y la misma recta (y = 3 + 0,5x). Solo el primero se describe bien con una recta.")])


def est_residuos():
    rng = np.random.default_rng(6)
    x = np.sort(rng.uniform(6, 18, 14))
    y = -0.9 + 0.54 * x + rng.normal(0, 1.2, x.size)
    b1, b0 = np.polyfit(x, y, 1)
    def base():
        return Fig("Años de educación", "Salario por hora", (5, 19), (0, 12))
    p1 = base().scatter(x, y, size=60, op=0.9)
    p2 = base().f(lambda t: b0 + b1 * t, 5.5, 18.5, f"ŷ = {b0:.2f} + {b1:.2f}x".replace(".", ","), color=ROJO, at=-1, dx=-4, dy=-14, align="right")
    for xi, yi in zip(x, y):
        p2.seg(xi, yi, xi, b0 + b1 * xi, color=NARANJA, dash=False, w=2)
    p2.scatter(x, y, size=60, op=0.9)
    p2.pt(x.mean(), y.mean(), "(x̄, ȳ)", color=NEGRO, size=110, dy=16)
    return F("La recta de mínimos cuadrados", [
        ("Los datos", p1, "Catorce personas: años de educación y salario por hora."),
        ("Recta y residuos", p2, "Los segmentos naranja son los residuos (dato menos recta). Mínimos cuadrados elige la recta que hace mínima la suma de sus cuadrados; esa recta siempre pasa por (x̄, ȳ)."),
    ])


# =============================================================================
# MÓDULO 6
# =============================================================================
def est_lgn():
    rng = np.random.default_rng(3)
    n = 2000
    fg = FigCat("Número de lanzamientos (escala logarítmica)", "Proporción de caras", (0, math.log10(n)), (0, 1))
    for seed, c in [(3, AZUL), (8, ROJO), (21, VERDE)]:
        r = np.random.default_rng(seed).integers(0, 2, n)
        fr = np.cumsum(r) / np.arange(1, n + 1)
        fg.line(np.log10(np.arange(1, n + 1)), fr, color=c, w=2)
    fg.seg(0, 0.5, math.log10(n), 0.5, color=NEGRO, w=2).txt(0.1, 0.5, "P(cara) = 0,5", dy=-8, align="left", bold=True)
    for v in [1, 10, 100, 1000]:
        fg.seg(math.log10(v), 0, math.log10(v), 0.02, color=NEGRO, dash=False, w=1)
        fg.txt(math.log10(v), 0, f"{v:,}".replace(",", "."), dy=-10, color="#374151", size=11, bold=True)
    return F("La ley de los grandes números", [("", fg,
             "Tres secuencias de lanzamientos de una moneda. Al principio la proporción de caras oscila mucho; con miles de lanzamientos se estabiliza cerca de 0,5. Los resultados no se 'compensan': las desviaciones se diluyen.")])


def est_arbol_bayes():
    svg = f"""<svg viewBox="0 0 700 330" xmlns="http://www.w3.org/2000/svg" style="max-width:700px;width:100%;font-family:Inter,Arial,sans-serif">{_DEFS}
 {_svg_box(20, 140, 150, 50, "10.000 personas", "#f3f4f6", "#6b7280", "#111827")}
 {_svg_box(250, 50, 150, 50, "100 enfermas", "#fde2e2", "#dc2626", "#b91c1c")}
 {_svg_box(250, 230, 150, 50, "9.900 sanas", "#dcfce7", "#16a34a", "#15803d")}
 {_svg_box(500, 10, 180, 44, "95 positivo", "#fde2e2", "#dc2626", "#b91c1c")}
 {_svg_box(500, 96, 180, 44, "5 negativo", "#f3f4f6", "#9ca3af", "#374151")}
 {_svg_box(500, 190, 180, 44, "990 positivo", "#fff7ed", "#f59e0b", "#b45309")}
 {_svg_box(500, 276, 180, 44, "8.910 negativo", "#f3f4f6", "#9ca3af", "#374151")}
 <line x1="172" y1="155" x2="246" y2="80" stroke="#111827" stroke-width="2" marker-end="url(#ah)"/>
 <line x1="172" y1="175" x2="246" y2="250" stroke="#111827" stroke-width="2" marker-end="url(#ah)"/>
 <line x1="402" y1="68" x2="496" y2="34" stroke="#111827" stroke-width="2" marker-end="url(#ah)"/>
 <line x1="402" y1="82" x2="496" y2="116" stroke="#111827" stroke-width="2" marker-end="url(#ah)"/>
 <line x1="402" y1="248" x2="496" y2="214" stroke="#111827" stroke-width="2" marker-end="url(#ah)"/>
 <line x1="402" y1="262" x2="496" y2="296" stroke="#111827" stroke-width="2" marker-end="url(#ah)"/>
 <text x="196" y="105" font-size="12" fill="#374151">1%</text><text x="196" y="232" font-size="12" fill="#374151">99%</text>
 <text x="430" y="40" font-size="12" fill="#374151">sens. 95%</text><text x="430" y="125" font-size="12" fill="#374151">5%</text>
 <text x="430" y="218" font-size="12" fill="#374151">10%</text><text x="430" y="305" font-size="12" fill="#374151">espec. 90%</text>
</svg>"""
    return {"titulo": "Árbol de frecuencias naturales para una prueba diagnóstica", "svg": svg,
            "nota": "Positivos: 95 + 990 = 1.085, y solo 95 están enfermos: P(E | +) = 95/1.085 = 8,8%. Los falsos positivos dominan porque la enfermedad es rara."}


# =============================================================================
# MÓDULO 7
# =============================================================================
def est_binomial_formas():
    figs = []
    for p, c in [(0.1, ROJO), (0.5, AZUL), (0.8, VERDE)]:
        k, pk = _binom_pmf(20, p)
        fg = Fig("Número de éxitos (k)", "P(X = k)", (-0.5, 20.5), (0, 0.32), title=f"Bin(20; {p})".replace(".", ","), w=200, h=220)
        fg.stems(k, pk, color=c, w=7)
        figs.append(fg)
    return F("La forma de la binomial depende de p", [("", figs,
             "Con n = 20: si p es pequeño la distribución es asimétrica a la derecha; con p = 0,5 es simétrica; con p grande, asimétrica a la izquierda. La media es np: 2, 10 y 16.")])


def est_binom_poisson():
    k, pb = _binom_pmf(200, 0.02)
    k2, pp = _pois_pmf(4, 14)
    fg = Fig("Número de eventos (k)", "Probabilidad", (-0.6, 14.6), (0, 0.22))
    fg.stems(k2 - 0.16, pb[:15], color=AZUL, w=7).stems(k2 + 0.16, pp, color=NARANJA, w=7)
    fg.txt(9, 0.19, "Azul: Binomial(200; 0,02)", color=AZUL, bold=True, align="left").txt(9, 0.17, "Naranja: Poisson(4)", color="#b45309", bold=True, align="left")
    return F("La Poisson como límite de la binomial", [("", fg,
             "Con muchos ensayos (n = 200) y una probabilidad pequeña (p = 0,02), la binomial es prácticamente igual a una Poisson con λ = np = 4.")])


# =============================================================================
# MÓDULO 8
# =============================================================================
def est_area_densidad():
    x = np.linspace(200, 800, 400)
    y = npdf(x, 500, 100)
    def base():
        return Fig("Puntaje", "Densidad", (200, 800), (0, 0.0045)).line(x, y, color=NEGRO, w=2.5)
    p1 = base()
    xs = x[(x >= 400) & (x <= 600)]
    p1.area(xs, 0, npdf(xs, 500, 100), color=AZUL, op=0.35, label="0,6827", lx=500, ly=0.0012)
    p2 = base()
    xs = x[x >= 650]
    p2.area(xs, 0, npdf(xs, 500, 100), color=ROJO, op=0.45)
    p2.arrow(700, 0.0012, 680, 0.00035, color=ROJO).txt(700, 0.0012, "P(X > 650) = 0,0668", dy=-10, color=ROJO, bold=True)
    p2.seg(650, 0, 650, 0.0045, color=GRIS).txt(650, 0.0045, "z = 1,5", dy=-6, color="#374151")
    return F("Las probabilidades son áreas bajo la densidad", [
        ("Entre dos valores", p1, "Si X ~ N(500, 100²), el área entre 400 y 600 (una desviación estándar a cada lado) es 0,6827."),
        ("Una cola", p2, "P(X > 650) es el área a la derecha de 650. Al estandarizar, z = (650 − 500)/100 = 1,5 y el área es 1 − Φ(1,5) = 0,0668."),
    ])


def est_exponencial():
    t = np.linspace(0, 90, 300)
    lam = 4 / 60
    fg = Fig("Minutos hasta la próxima llegada", "Densidad", (0, 90), (0, 0.07))
    fg.line(t, lam * np.exp(-lam * t), "λ = 4 por hora", color=AZUL, at=40, dx=8, dy=-6)
    ts = t[t >= 30]
    fg.area(ts, 0, lam * np.exp(-lam * ts), color=NARANJA, op=0.5)
    fg.arrow(55, 0.025, 40, 0.006, color="#b45309").txt(55, 0.025, "P(T > 30) = e⁻² = 0,135", dy=-10, color="#b45309", bold=True)
    fg.seg(15, 0, 15, lam * math.exp(-1), color=ROJO).txt(15, 0, "media = 15", dy=-8, color=ROJO, bold=True)
    return F("La distribución exponencial: tiempo entre llegadas", [("", fg,
             "Si llegan en promedio 4 pacientes por hora, el tiempo entre llegadas es exponencial con media 15 minutos. La mayoría de esperas son cortas, pero hay una cola larga.")])


def est_estandarizacion():
    x = np.linspace(-4, 900, 600)
    def base():
        return Fig("Valor", "Densidad", (-150, 850), (0, 0.42))
    p1 = base().line(x, npdf(x, 500, 100) * 100, "N(500, 100²)", color=AZUL, at=260, dx=-8, align="right")
    p1.pt(650, float(npdf(650, 500, 100) * 100), "x = 650", color=ROJO)
    p2 = base().line(x, npdf(x, 500, 100) * 100, color=GRIS, w=1.5).line(x - 500, npdf(x, 500, 100) * 100, "X − μ", color=MORADO, at=260, dx=-8, align="right")
    p2.arrow(470, 0.41, 30, 0.41, color=MORADO).txt(250, 0.41, "− 500", dy=-8, color=MORADO, bold=True)
    p3 = Fig("z", "Densidad", (-4, 4), (0, 0.42))
    zz = np.linspace(-4, 4, 300)
    p3.line(zz, norm_pdf(zz), "N(0, 1)", color=NEGRO, at=110, dx=-8, align="right").pt(1.5, float(norm_pdf(1.5)), "z = 1,5", color=ROJO)
    return F("Estandarizar: Z = (X − μ)/σ", [
        ("La variable original", p1, "Puntajes con media 500 y desviación 100."),
        ("Restar la media", p2, "Restar μ traslada la campana para centrarla en cero."),
        ("Dividir por σ", p3, "Dividir por σ cambia la escala: el resultado es la normal estándar. El puntaje 650 queda en z = 1,5, y cualquier probabilidad se lee en la tabla de Φ."),
    ])


def est_aprox_normal():
    k, pk = _binom_pmf(200, 0.4)
    fg = Fig("Número de votantes a favor (n = 200, p = 0,4)", "Probabilidad", (55, 105), (0, 0.065))
    sel = k >= 90
    fg.stems(k[~sel], pk[~sel], color=AZUL, w=6).stems(k[sel], pk[sel], color=ROJO, w=6)
    xs = np.linspace(55, 105, 300)
    fg.line(xs, npdf(xs, 80, math.sqrt(48)), "N(80; 6,93²)", color=NEGRO, at=170, dx=8, dy=-6, w=2.5)
    fg.seg(89.5, 0, 89.5, 0.04, color=ROJO, w=2).txt(89.5, 0.04, "89,5", dy=-6, color=ROJO, bold=True)
    return F("Aproximación normal a la binomial", [("", fg,
             "Las barras rojas son P(X ≥ 90) = 0,0857 (exacto). La normal con la misma media y varianza, cortada en 89,5 (corrección por continuidad), da 0,0852.")])


# =============================================================================
# MÓDULO 9
# =============================================================================
def est_tcl_fig():
    rng = np.random.default_rng(1)
    pasos = []
    for n, c in [(1, GRIS), (5, AZUL), (30, VERDE)]:
        means = rng.exponential(1, (20000, n)).mean(1)
        fg = Fig("Media muestral", "Densidad", (0, 4), (0, 2.4))
        _bins(fg, means, np.linspace(0, 4, 61), color=c, op=0.6, dens=True)
        if n > 1:
            xs = np.linspace(0, 4, 300)
            fg.line(xs, npdf(xs, 1, 1 / math.sqrt(n)), "Normal del TCL", color=ROJO, at=120 if n == 5 else 92, dx=8, w=2.5)
        texto = {1: "Con n = 1 se ve la población: una exponencial, muy asimétrica.",
                 5: "Con n = 5 la distribución de las medias ya tiene forma de campana, aunque conserva algo de asimetría.",
                 30: "Con n = 30 la distribución de la media es casi normal, centrada en μ = 1 y con desviación σ/√30 = 0,18."}[n]
        pasos.append((f"n = {n}", fg, texto))
    return F("El teorema del límite central con una población exponencial", pasos)


def est_error_estandar():
    n = np.linspace(4, 1000, 400)
    fg = Fig("Tamaño de muestra (n)", "Error estándar de la media (σ = 6)", (0, 1000), (0, 3.2))
    fg.line(n, 6 / np.sqrt(n), "SE = σ/√n", color=AZUL, at=340, dx=0, dy=-14)
    for v in [36, 144, 576]:
        fg.pt(v, 6 / math.sqrt(v), f"n = {v}: SE = {6 / math.sqrt(v):g}".replace(".", ","), color=ROJO, dy=-10)
    return F("El error estándar disminuye con la raíz de n", [("", fg,
             "Pasar de 36 a 144 observaciones (cuatro veces más) reduce el error estándar a la mitad: de 1 a 0,5. Para volver a reducirlo a la mitad hay que llegar a 576.")])


# =============================================================================
# MÓDULO 10
# =============================================================================
def est_tamano_muestra():
    E = np.linspace(0.01, 0.1, 300)
    fg = Fig("Margen de error E (puntos porcentuales)", "Tamaño de muestra n", (1, 10), (0, 10000))
    fg.line(E * 100, 1.96 ** 2 * 0.25 / E ** 2, color=AZUL).line(E * 100, 2.576 ** 2 * 0.25 / E ** 2, color=ROJO)
    fg.txt(9.8, 9200, "Confianza 99%", color=ROJO, bold=True, align="right").txt(9.8, 8400, "Confianza 95%", color=AZUL, bold=True, align="right")
    for e in [0.05, 0.03, 0.02]:
        nn = math.ceil(1.96 ** 2 * 0.25 / e ** 2)
        fg.pt(e * 100, nn, f"±{e * 100:g}%: {nn:,}".replace(",", "."), color=AZUL, dx=-6, dy=16, align="right")
    return F("Tamaño de muestra para estimar una proporción (p = 0,5)", [("", fg,
             "El tamaño de muestra crece con el inverso del cuadrado del margen de error: pasar de ±3% a ±1,5% multiplica la muestra por cuatro. Aumentar la confianza también la encarece.")])


# =============================================================================
# MÓDULO 11
# =============================================================================
def est_errores_tipo():
    x = np.linspace(-4, 7, 500)
    d, zc = 2.5, 1.645
    def base():
        fg = Fig("Estadístico de prueba", "Densidad", (-4, 7), (0, 0.45))
        fg.line(x, norm_pdf(x), "Bajo H₀", color=NEGRO, at=180, dx=-6, dy=-6, align="right")
        return fg
    p1 = base()
    xs = x[x >= zc]
    p1.area(xs, 0, norm_pdf(xs), color=ROJO, op=0.55).seg(zc, 0, zc, 0.43, color=NEGRO, dash=True).txt(zc, 0.43, "valor crítico", dy=-6, bold=True)
    p1.txt(2.6, 0.06, "α = 0,05", color=ROJO, bold=True)
    p2 = base()
    p2.area(xs, 0, norm_pdf(xs), color=ROJO, op=0.55)
    p2.line(x, norm_pdf(x - d), "Bajo H₁ (efecto real)", color=AZUL, at=330, dx=8, dy=-6)
    xb = x[x < zc]
    p2.area(xb, 0, norm_pdf(xb - d), color=AZUL, op=0.3).seg(zc, 0, zc, 0.43, color=NEGRO)
    beta = norm_cdf(zc - d)
    p2.txt(0.9, 0.14, f"β = {beta:.2f}".replace(".", ","), color=AZUL, bold=True)
    p3 = base()
    xp = x[x >= zc]
    p3.line(x, norm_pdf(x - d), "Bajo H₁", color=AZUL, at=330, dx=8, dy=-6)
    p3.area(xp, 0, norm_pdf(xp - d), color=VERDE, op=0.45).seg(zc, 0, zc, 0.43, color=NEGRO)
    p3.txt(3.4, 0.16, f"Potencia = {1 - beta:.2f}".replace(".", ","), color=VERDE, bold=True)
    return F("Error tipo I, error tipo II y potencia", [
        ("Error tipo I", p1, "Si H₀ es cierta, el estadístico sigue la curva negra. Rechazar cuando supera el valor crítico produce un falso positivo con probabilidad α."),
        ("Error tipo II", p2, "Si existe un efecto real, el estadístico sigue la curva azul. El área azul a la izquierda del valor crítico es β: la probabilidad de no detectar el efecto."),
        ("Potencia", p3, "La potencia (1 − β) es el área verde: la probabilidad de detectar el efecto. Mover el valor crítico para reducir α aumenta β; la forma de reducir ambos es aumentar n, que separa las curvas."),
    ])


def est_curva_potencia():
    d = np.linspace(0, 1.2, 300)
    fg = Fig("Tamaño del efecto (d de Cohen)", "Potencia (dos grupos, α = 0,05)", (0, 1.2), (0, 1.02))
    for i, (n, c) in enumerate([(150, VERDE), (64, AZUL), (40, NARANJA), (15, ROJO)]):
        ncp = d * math.sqrt(n / 2)
        pw = np.array([1 - norm_cdf(1.96 - v) + norm_cdf(-1.96 - v) for v in ncp])
        fg.line(d, pw, color=c).txt(1.18, 0.34 - 0.065 * i, f"n = {n} por grupo", color=c, bold=True, align="right")
    fg.seg(0, 0.8, 1.2, 0.8, color=GRIS).txt(0.02, 0.8, "80%", dy=-8, align="left", color="#374151")
    fg.seg(0.5, 0, 0.5, 1, color=GRIS)
    return F("Curvas de potencia", [("", fg,
             "Para detectar un efecto mediano (d = 0,5) con 80% de potencia se necesitan unas 64 personas por grupo. Con 15 por grupo, la potencia para ese mismo efecto es apenas de 26%.")])


# =============================================================================
# MÓDULO 12
# =============================================================================
def est_pareado():
    antes = np.array([52, 47, 60, 55, 49, 58, 61, 45, 50, 57])
    despues = np.array([55, 49, 66, 54, 52, 63, 62, 52, 49, 63])
    a = FigCat("", "Productividad", (0.6, 2.4), (40, 70), title="Como dos grupos independientes", w=300, h=280)
    a.scatter(np.full(10, 1.0), antes, color=GRIS, size=60, op=0.9).scatter(np.full(10, 2.0), despues, color=AZUL, size=60, op=0.9)
    a.txt(1, 40, "Antes", dy=-6, bold=True).txt(2, 40, "Después", dy=-6, bold=True)
    b = FigCat("", "Productividad", (0.6, 2.4), (40, 70), title="Como pares (cada línea es una persona)", w=300, h=280)
    for x0, x1 in zip(antes, despues):
        b.seg(1, x0, 2, x1, color=VERDE if x1 > x0 else ROJO, dash=False, w=2)
    b.scatter(np.full(10, 1.0), antes, color=GRIS, size=60, op=0.9).scatter(np.full(10, 2.0), despues, color=AZUL, size=60, op=0.9)
    b.txt(1, 40, "Antes", dy=-6, bold=True).txt(2, 40, "Después", dy=-6, bold=True)
    return F("Por qué emparejar aumenta la potencia", [("", [a, b],
             "Vistos como grupos, la diferencia de 3,1 puntos se pierde entre la gran variación entre personas (p = 0,26). Unidos en pares, 8 de 10 mejoraron y la prueba pareada detecta el efecto (p = 0,008).")])


# =============================================================================
# MÓDULO 13
# =============================================================================
def est_chi2_dado():
    x = np.linspace(0.01, 25, 400)
    fg = Fig("Valor de χ² con 5 g.l.", "Densidad", (0, 25), (0, 0.17))
    fg.line(x, chi2_pdf(x, 5), "χ²₅", color=NEGRO, at=60, dx=8, dy=-6)
    xs = x[x >= 11.07]
    fg.area(xs, 0, chi2_pdf(xs, 5), color=ROJO, op=0.5)
    fg.seg(11.07, 0, 11.07, 0.12, color=ROJO).txt(11.07, 0.12, "Crítico 5%: 11,07", dy=-6, color=ROJO, bold=True)
    xo = x[x >= 9.1]
    fg.area(xo, 0, chi2_pdf(xo, 5), color=AZUL, op=0.18)
    fg.seg(9.1, 0, 9.1, 0.15, color=AZUL, dash=False, w=2.5).txt(9.1, 0.15, "Observado: 9,1", dy=-6, color=AZUL, bold=True)
    fg.txt(17, 0.05, "Valor p = 0,105 (área azul)", color=AZUL, bold=True)
    return F("Prueba de bondad de ajuste del dado", [("", fg,
             "El estadístico observado (9,1) no llega a la región de rechazo: el área a su derecha, el valor p, es 0,105. Los datos son compatibles con un dado equilibrado.")])


def est_anova_descomp():
    rng = np.random.default_rng(13)
    mus = [4.1, 5.4, 6.0, 8.9]
    labs = ["<12", "12", "13-15", "16+"]
    ys = [np.clip(rng.normal(m, 1.6, 14), 1.2, None) for m in mus]
    gm = np.mean(np.concatenate(ys))
    def base():
        fg = FigCat("Grupo (años de educación)", "Salario por hora", (0.4, 4.6), (0, 14))
        for i, lab in enumerate(labs):
            fg.txt(i + 1, 0, lab, dy=-8, bold=True, color="#374151")
        return fg
    jit = lambda i: i + 1 + np.random.default_rng(i).uniform(-0.18, 0.18, 14)
    p1 = base()
    for i, y in enumerate(ys):
        p1.scatter(jit(i), y, color=AZUL, size=40, op=0.7)
    p1.seg(0.4, gm, 4.6, gm, color=NEGRO, dash=True, w=2).txt(4.55, gm, "media global", dy=-8, align="right", bold=True)
    p2 = base()
    p2.seg(0.4, gm, 4.6, gm, color=NEGRO, dash=True, w=2)
    for i, y in enumerate(ys):
        p2.scatter(jit(i), y, color=GRIS, size=30, op=0.5)
        p2.seg(i + 0.7, y.mean(), i + 1.3, y.mean(), color=ROJO, dash=False, w=4)
        p2.arrow(i + 1.38, gm, i + 1.38, y.mean(), color=ROJO, w=2)
    p2.txt(1.0, 12.5, "Entre grupos: medias vs. media global", color=ROJO, bold=True, align="left")
    p3 = base()
    for i, y in enumerate(ys):
        xj = jit(i)
        for xx, yy in zip(xj, y):
            p3.seg(xx, y.mean(), xx, yy, color=VERDE, dash=False, w=1.5)
        p3.seg(i + 0.7, y.mean(), i + 1.3, y.mean(), color=ROJO, dash=False, w=4).scatter(xj, y, color=VERDE, size=30, op=0.8)
    p3.txt(1.0, 12.5, "Dentro de grupos: datos vs. su media", color=VERDE, bold=True, align="left")
    return F("La idea del ANOVA: variación entre y dentro de los grupos", [
        ("Los datos", p1, "Salarios en cuatro niveles educativos y la media global."),
        ("Variación entre grupos", p2, "Las flechas rojas miden qué tan lejos está la media de cada grupo de la media global (SC entre)."),
        ("Variación dentro de los grupos", p3, "Las líneas verdes miden la dispersión de cada dato respecto a la media de su grupo (SC dentro). F compara ambas: si la variación entre grupos es mucho mayor que la de dentro, las medias difieren."),
    ])


def est_interaccion():
    a = FigCat("Tipo de riego", "Rendimiento (t/ha)", (0.6, 2.4), (2, 9), title="Sin interacción", w=300, h=260)
    b = FigCat("Tipo de riego", "Rendimiento (t/ha)", (0.6, 2.4), (2, 9), title="Con interacción", w=300, h=260)
    for fg, (f1, f2) in [(a, ((4, 6), (5.5, 7.5))), (b, ((3.5, 7.8), (6.5, 4.5)))]:
        fg.line([1, 2], f1, "Fertilizante 1", color=AZUL, at=-1, dx=6, dy=-8).line([1, 2], f2, "Fertilizante 2", color=ROJO, at=-1, dx=6, dy=8)
        for x, y in zip([1, 2], f1):
            fg.pt(x, y, color=AZUL)
        for x, y in zip([1, 2], f2):
            fg.pt(x, y, color=ROJO)
        fg.txt(1, 2, "Aspersión", dy=-8, color="#374151", bold=True).txt(2, 2, "Goteo", dy=-8, color="#374151", bold=True)
    return F("Gráfico de interacción", [("", [a, b],
             "Izquierda: líneas paralelas; el fertilizante 2 rinde 1,5 t/ha más con cualquier riego. Derecha: las líneas se cruzan; cuál fertilizante es mejor depende del riego, y hablar de un 'efecto del fertilizante' sin más es engañoso.")])


# =============================================================================
# MÓDULO 14
# =============================================================================
def est_bandas():
    rng = np.random.default_rng(14)
    n = 40
    x = rng.uniform(6, 18, n)
    y = -0.9 + 0.54 * x + rng.normal(0, 1.6, n)
    b1, b0 = np.polyfit(x, y, 1)
    se = math.sqrt(((y - b0 - b1 * x) ** 2).sum() / (n - 2))
    sxx = ((x - x.mean()) ** 2).sum()
    g = np.linspace(4, 20, 200)
    yh = b0 + b1 * g
    t = 2.024
    hm = t * se * np.sqrt(1 / n + (g - x.mean()) ** 2 / sxx)
    hp = t * se * np.sqrt(1 + 1 / n + (g - x.mean()) ** 2 / sxx)
    fg = Fig("Años de educación", "Salario por hora", (4, 20), (-2, 14))
    fg.area(g, yh - hp, yh + hp, color=NARANJA, op=0.18).area(g, yh - hm, yh + hm, color=AZUL, op=0.35)
    fg.scatter(x, y, size=30, op=0.7).line(g, yh, color=ROJO, w=2.5)
    fg.txt(5, 11.5, "Banda azul: IC de la media E(Y | x)", color=AZUL, bold=True, align="left")
    fg.txt(5, 10.3, "Banda naranja: intervalo de predicción individual", color="#b45309", bold=True, align="left")
    return F("Intervalo de confianza de la media frente a intervalo de predicción", [("", fg,
             "La banda de predicción es mucho más ancha porque incluye la variación entre personas. Ambas se abren en los extremos: lejos de x̄ la recta es más incierta.")])


def est_residuos_patrones():
    rng = np.random.default_rng(15)
    f = rng.uniform(0, 10, 120)
    figs = []
    for title, r in [("Sin patrón: bien", rng.normal(0, 1, 120)),
                     ("Curvatura: no linealidad", 0.12 * (f - 5) ** 2 - 1 + rng.normal(0, 0.5, 120)),
                     ("Embudo: heterocedasticidad", rng.normal(0, 0.15 + 0.3 * f))]:
        fg = Fig("Valores ajustados", "Residuos", (0, 10), (-5, 5), title=title, w=200, h=200)
        fg.scatter(f, np.clip(r, -4.9, 4.9), size=18).seg(0, 0, 10, 0, color=ROJO, dash=False, w=1.5)
        figs.append(fg)
    return F("Tres patrones típicos en el gráfico de residuos", [("", figs,
             "Si el modelo es adecuado, los residuos forman una nube sin estructura alrededor de cero. Una curva indica que falta un término no lineal; un embudo, que la varianza crece con el nivel.")])


# =============================================================================
# MÓDULO 15
# =============================================================================
def est_deff():
    m = np.linspace(1, 50, 200)
    fg = Fig("Unidades encuestadas por conglomerado (m)", "Efecto de diseño", (1, 50), (0, 12))
    for rho, c, at in [(0.01, VERDE, -1), (0.05, AZUL, -1), (0.15, NARANJA, 140), (0.3, ROJO, 70)]:
        fg.line(m, 1 + (m - 1) * rho, color=c)
        xl = {0.01: 48, 0.05: 48, 0.15: 40, 0.3: 22}[rho]
        fg.txt(xl, 1 + (xl - 1) * rho, f"ρ = {rho}".replace(".", ","), color=c, bold=True, dx=-6, dy=-10, align="right")
    fg.pt(10, 2.35, color=NARANJA, size=110)
    fg.seg(1, 1, 50, 1, color=GRIS).txt(49, 1, "MAS", dy=12, align="right", color="#374151")
    return F("Efecto de diseño de un muestreo por conglomerados", [("", fg,
             "deff ≈ 1 + (m − 1)ρ. El punto marca m = 10 y ρ = 0,15: deff = 2,35. Cuanto más se parecen las personas de un mismo conglomerado (ρ) y más personas se encuestan en cada uno (m), más información se pierde frente a un muestreo aleatorio simple.")])


def est_disenos():
    names = ["MAS", "Estratificado\nproporcional", "Estratificado\nNeyman", "Conglomerados\n60 × 10"]
    se = [0.160, 0.121, 0.085, 0.387]
    cols = [GRIS, AZUL, VERDE, ROJO]
    fg = FigCat("", "Error estándar de la media (millones)", (0, 4), (0, 0.45))
    for i, (s, c) in enumerate(zip(se, cols)):
        fg.rect(i + 0.15, i + 0.85, 0, s, color=c, op=0.8).txt(i + 0.5, s, f"{s:.3f}".replace(".", ","), dy=-8, bold=True)
        fg.txt(i + 0.5, 0.42, names[i].replace("\n", " "), color="#374151", size=11, bold=True)
    return F("Precisión de cuatro diseños con la misma muestra (n = 600)", [("", fg,
             "Resultado de la simulación de la práctica 15.5: estratificar reduce el error; la asignación de Neyman lo reduce más; los conglomerados lo multiplican por más de 2 frente al MAS (deff ≈ 5,8), a cambio de un trabajo de campo mucho más barato.")])


# =============================================================================
# MÓDULO 16
# =============================================================================
def est_bootstrap():
    rng = np.random.default_rng(16)
    muestra = rng.lognormal(np.log(1.6), 0.6, 60)
    meds = np.median(rng.choice(muestra, (4000, muestra.size), replace=True), axis=1)
    lo, hi = np.quantile(meds, [0.025, 0.975])
    p1 = Fig("Ingreso (millones)", "Frecuencia", (0, 6), (0, 16), title="La muestra original (n = 60)")
    _bins(p1, muestra, np.linspace(0, 6, 25), color=GRIS)
    p1.seg(np.median(muestra), 0, np.median(muestra), 16, color=ROJO, dash=False, w=2.5).txt(np.median(muestra), 16, f"mediana {np.median(muestra):.2f}".replace(".", ","), dy=-6, color=ROJO, bold=True)
    p2 = Fig("Mediana de cada remuestra", "Frecuencia", (1.0, 2.4), (0, 700), title="4.000 medianas bootstrap")
    _bins(p2, meds, np.linspace(1.0, 2.4, 50), color=AZUL)
    for v in (lo, hi):
        p2.seg(v, 0, v, 650, color=ROJO, w=2)
    p2.txt((lo + hi) / 2, 660, f"IC 95% percentil: ({lo:.2f}; {hi:.2f})".replace(".", ","), color=ROJO, bold=True)
    return F("El bootstrap paso a paso", [
        ("La muestra", p1, "Solo tenemos una muestra de 60 ingresos. No existe una fórmula simple para el error estándar de la mediana."),
        ("Remuestrear", p2, "Se extraen 4.000 remuestras con reposición del mismo tamaño y se calcula la mediana de cada una. Su dispersión aproxima la variabilidad muestral; los percentiles 2,5 y 97,5 dan el intervalo."),
    ])


def est_bh():
    rng = np.random.default_rng(5)
    from statistics import NormalDist
    z = np.r_[rng.normal(0, 1, 40), rng.normal(3, 1, 10)]
    p = np.sort(np.array([2 * (1 - NormalDist().cdf(abs(v))) for v in z]))
    m = p.size
    k = np.arange(1, m + 1)
    fg = Fig("Rango del valor p (k)", "Valor p", (0, 51), (0, 0.25))
    fg.scatter(k, p, color=AZUL, size=40, op=0.9)
    fg.line(k, np.full(m, 0.05), color=GRIS).txt(50, 0.05, "α = 0,05 sin corregir", dy=-8, align="right", color="#374151", bold=True)
    fg.line(k, k / m * 0.05, color=VERDE).txt(40, 0.04, "Benjamini-Hochberg: (k/m)·α", dy=14, align="right", color=VERDE, bold=True)
    fg.line(k, np.full(m, 0.05 / m), color=ROJO).txt(50, 0.05 / m, "Bonferroni: α/m", dy=-8, align="right", color=ROJO, bold=True)
    kb = int(np.max(np.where(p <= k / m * 0.05)[0]) + 1) if np.any(p <= k / m * 0.05) else 0
    fg.pt(kb, p[kb - 1], f"BH rechaza los {kb} primeros", color=VERDE, dy=-34, dx=4)
    return F("Pruebas múltiples: Bonferroni frente a Benjamini-Hochberg", [("", fg,
             f"Cincuenta valores p ordenados (10 efectos reales). Sin corregir se rechazan {int((p < 0.05).sum())}; Bonferroni, solo {int((p < 0.05 / m).sum())}; Benjamini-Hochberg rechaza hasta el mayor k con p(k) ≤ (k/m)α, aquí {kb}.")])


def est_bayes_beta():
    th = np.linspace(0.001, 0.25, 400)
    from math import lgamma
    def beta_pdf(x, a, b):
        return np.exp((a - 1) * np.log(x) + (b - 1) * np.log(1 - x) - (lgamma(a) + lgamma(b) - lgamma(a + b)))
    lik = beta_pdf(th, 19, 183)
    def base():
        return Fig("Tasa de conversión θ", "Densidad", (0, 0.25), (0, 30))
    p1 = base().line(th, beta_pdf(th, 2, 38), "A priori Beta(2, 38)", color=GRIS, at=90, dx=8, dy=-6)
    p2 = base().line(th, beta_pdf(th, 2, 38), color=GRIS, w=1.5).line(th, lik, "Datos: 18 de 200", color=AZUL, dash=True, at=180, dx=8, dy=-6)
    p3 = base().line(th, beta_pdf(th, 2, 38), color=GRIS, w=1.5).line(th, lik, color=AZUL, dash=True, w=1.5)
    p3.line(th, beta_pdf(th, 20, 220), "Posterior Beta(20, 220)", color=ROJO, at=150, dx=8, dy=-6)
    p3.seg(20 / 240, 0, 20 / 240, 27.5, color=ROJO).txt(20 / 240, 28.5, "media 8,3%", color=ROJO, bold=True)
    return F("Actualización bayesiana con el modelo beta-binomial", [
        ("Lo que se creía", p1, "La a priori resume la información previa: la tasa de conversión rondaba el 5%."),
        ("Lo que dicen los datos", p2, "La verosimilitud (normalizada) refleja 18 conversiones en 200 visitas: cerca del 9%."),
        ("La posterior", p3, "La posterior combina ambas y queda entre la creencia previa y los datos, más cerca de los datos porque aportan más información. Con más datos, la a priori pesa cada vez menos."),
    ])


FIGURAS_EST = {k: v for k, v in dict(globals()).items()
               if k.startswith("est_") and callable(v) and getattr(v, "__module__", "") == __name__}
FIGURAS.update(FIGURAS_EST)
