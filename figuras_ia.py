"""Figuras didácticas del curso de Inteligencia Artificial.

Diagramas de arquitectura en SVG y gráficas paso a paso con el motor de
figuras del campus (Altair). Todo lo aleatorio usa semillas fijas.
"""
import math

import numpy as np

from figuras import Fig, F, FIGURAS, AZUL, ROJO, VERDE, NARANJA, MORADO, TEAL, GRIS, NEGRO
from figuras_ecom import _DEFS
from figuras_est import FigCat, _bins

_FONT = "font-family:Inter,Arial,sans-serif"


def _svg(w, h, body, maxw=None):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'style="max-width:{maxw or w}px;width:100%;{_FONT}">{_DEFS}{body}</svg>')


def _box(x, y, w, h, lines, fill="#eff6ff", stroke="#2563eb", color="#1e3a8a", size=14, bold=True, rx=10):
    if isinstance(lines, str):
        lines = [lines]
    n = len(lines)
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    for k, t in enumerate(lines):
        yy = y + h / 2 + (k - (n - 1) / 2) * (size + 4) + size * 0.35
        out += (f'<text x="{x + w / 2}" y="{yy:.1f}" text-anchor="middle" font-size="{size}" '
                f'font-weight="{800 if bold and k == 0 else 500}" fill="{color}">{t}</text>')
    return out


def _arr(x1, y1, x2, y2, color="#111827", w=2, dash=False, red=False):
    d = ' stroke-dasharray="7 5"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d} marker-end="url(#{"ahr" if red else "ah"})"/>'


def _t(x, y, s, size=13, color="#111827", bold=False, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{s}</text>'


def _circ(x, y, r, fill="#dbeafe", stroke="#2563eb", label="", size=13, color="#111827"):
    t = _t(x, y + size * 0.35, label, size, color, True) if label else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>{t}'


def _svgfig(titulo, svg, nota):
    return {"titulo": titulo, "svg": svg, "nota": nota}


def sigm(z):
    return 1 / (1 + np.exp(-z))


# =============================================================================
# MÓDULO 1
# =============================================================================
def ia_circulos():
    body = (
        '<ellipse cx="330" cy="190" rx="310" ry="170" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>'
        '<ellipse cx="370" cy="210" rx="230" ry="125" fill="#ecfdf5" stroke="#16a34a" stroke-width="2"/>'
        '<ellipse cx="405" cy="230" rx="155" ry="85" fill="#fff7ed" stroke="#f59e0b" stroke-width="2"/>'
        '<ellipse cx="435" cy="245" rx="80" ry="45" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>'
        + _t(330, 48, "Inteligencia artificial", 16, "#1d4ed8", True)
        + _t(330, 68, "reglas, búsqueda, sistemas expertos", 12, "#1d4ed8")
        + _t(370, 108, "Aprendizaje automático", 15, "#15803d", True)
        + _t(370, 127, "aprende reglas de los datos", 12, "#15803d")
        + _t(405, 168, "Aprendizaje profundo", 15, "#b45309", True)
        + _t(405, 186, "redes neuronales de muchas capas", 12, "#b45309")
        + _t(435, 243, "IA generativa", 14, "#b91c1c", True)
        + _t(435, 262, "texto, imágenes, audio", 11, "#b91c1c")
    )
    return _svgfig("El mapa de la inteligencia artificial", _svg(660, 380, body),
                   "Cada círculo está contenido en el anterior: toda la IA generativa actual es aprendizaje profundo, pero no toda la IA aprende de datos.")


def ia_modelo_funcion():
    body = (
        _box(20, 95, 150, 90, ["Entradas x", "edad, ingresos,", "píxeles, palabras"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _arr(172, 140, 238, 140)
        + _box(240, 70, 200, 140, ["Modelo f(x; θ)", "θ = parámetros", "(pesos que", "se aprenden)"], "#eff6ff", "#2563eb", "#1e3a8a", 14)
        + _arr(442, 140, 508, 140)
        + _box(510, 95, 150, 90, ["Salida ŷ", "precio, clase,", "siguiente palabra"], "#ecfdf5", "#16a34a", "#14532d", 13)
        + _box(240, 250, 200, 56, ["Pérdida L(ŷ, y)", "¿qué tan mal predice?"], "#fef2f2", "#dc2626", "#991b1b", 13)
        + _arr(585, 187, 445, 262, "#dc2626", red=True)
        + _arr(340, 248, 340, 214, "#dc2626", red=True)
        + _t(600, 238, "se compara con", 11, "#991b1b") + _t(600, 252, "la respuesta y", 11, "#991b1b")
        + _t(395, 234, "ajustar θ", 12, "#991b1b", True)
    )
    return _svgfig("Un modelo es una función con parámetros", _svg(680, 320, body),
                   "Entrenar es repetir el ciclo: predecir, medir la pérdida y ajustar los parámetros para que la pérdida baje.")


# =============================================================================
# MÓDULO 2
# =============================================================================
def _datos_seno(n=15, seed=1):
    rng = np.random.default_rng(seed)
    x = np.sort(rng.uniform(0, 1, n))
    return x, np.sin(2 * np.pi * x) + rng.normal(0, 0.25, n)


def ia_ajustes():
    x, y = _datos_seno()
    xs = np.linspace(0, 1, 300)
    figs = []
    for g, t, c in [(1, "Subajuste (grado 1)", ROJO), (3, "Buen ajuste (grado 3)", VERDE), (13, "Sobreajuste (grado 13)", NARANJA)]:
        X = np.vander(x, g + 1)
        coef = np.linalg.lstsq(X, y, rcond=None)[0]
        fg = Fig("x", "y", (0, 1), (-2, 2), title=t, w=210, h=220)
        fg.line(xs, np.sin(2 * np.pi * xs), color=GRIS, dash=True, w=1.5)
        fg.line(xs, np.clip(np.vander(xs, g + 1) @ coef, -2, 2), color=c, w=2.5).scatter(x, y, size=35, op=0.9)
        figs.append(fg)
    return F("Tres formas de ajustar los mismos 15 datos", [("", figs,
             "La línea gris punteada es el patrón verdadero. La recta no lo capta; el polinomio de grado 3 lo sigue; el de grado 13 pasa cerca de cada punto pero se retuerce entre ellos: memorizó el ruido.")])


def ia_sesgo_varianza():
    c = np.linspace(0, 10, 300)
    sesgo = 2.5 * np.exp(-0.55 * c) + 0.05
    var = 0.02 * np.exp(0.38 * c)
    fg = Fig("Complejidad del modelo", "Error", (0, 10), (0, 3))
    fg.line(c, sesgo, color=AZUL).line(c, var, color=NARANJA).line(c, sesgo + var + 0.25, color=ROJO, w=3)
    fg.line(c, np.maximum(sesgo - 0.03 * c, 0.02), color=VERDE, dash=True)
    for k, (t, col) in enumerate([("Error con datos nuevos", ROJO), ("Sesgo²", AZUL), ("Varianza", NARANJA), ("Error de entrenamiento (punteado)", VERDE)]):
        fg.txt(9.9, 2.7 - 0.2 * k, t, color=col, bold=True, align="right")
    k = int(np.argmin(sesgo + var))
    fg.seg(c[k], 0, c[k], 3, color=NEGRO).txt(c[k], 3, "complejidad óptima", dy=-6, bold=True)
    fg.txt(1.2, 2.85, "subajuste", color="#374151", bold=True).txt(8.6, 1.35, "sobreajuste", color="#374151", bold=True)
    return F("El equilibrio entre sesgo y varianza", [("", fg,
             "Al aumentar la complejidad, el sesgo baja y la varianza sube. El error de entrenamiento siempre baja, pero el error con datos nuevos tiene forma de U: el mejor modelo está en el punto intermedio.")])


def ia_kfold():
    body = ""
    for r in range(5):
        y = 40 + r * 50
        body += _t(70, y + 24, f"Ronda {r + 1}", 13, "#111827", True)
        for k in range(5):
            x = 120 + k * 100
            val = k == r
            body += _box(x, y, 92, 36, ["Validación" if val else "Entrenar"],
                         "#fef3c7" if val else "#dbeafe", "#f59e0b" if val else "#2563eb", "#92400e" if val else "#1e3a8a", 12)
        body += _t(640, y + 24, f"error {r + 1}", 13, "#b45309")
    body += _t(380, 312, "Error de validación cruzada = promedio de los 5 errores", 14, "#111827", True)
    return _svgfig("Validación cruzada de 5 particiones", _svg(700, 330, body),
                   "Cada dato se usa cuatro veces para entrenar y exactamente una vez para validar. El conjunto de prueba final queda aparte.")


# =============================================================================
# MÓDULO 3
# =============================================================================
def ia_residuos():
    x = np.array([5, 6, 8, 10, 11.0])
    y = np.array([2.0, 2.6, 3.1, 3.9, 4.4])
    b1, b0 = 9.8 / 26, 3.2 - 9.8 / 26 * 8
    def base():
        return Fig("Área (decenas de m²)", "Precio (cientos de millones)", (4, 12), (1, 5))
    p1 = base().scatter(x, y, size=90, op=0.95)
    for xi, yi in zip(x, y):
        p1.txt(xi, yi, f"({xi:g}; {yi:g})".replace(".", ","), dy=-12, size=11)
    p2 = base().f(lambda t: b0 + b1 * t, 4.2, 11.8, f"ŷ = {b0:.3f} + {b1:.3f}x".replace(".", ","), color=ROJO, at=-1, dx=-4, dy=-14, align="right")
    for xi, yi in zip(x, y):
        e = yi - (b0 + b1 * xi)
        p2.seg(xi, yi, xi, yi - e, color=NARANJA, dash=False, w=2.5)
    p2.scatter(x, y, size=90, op=0.95).pt(8, 3.2, "(x̄, ȳ)", color=NEGRO, size=120, dy=16)
    return F("Mínimos cuadrados con el ejemplo de 3.2", [
        ("Los datos", p1, "Cinco viviendas: área y precio."),
        ("Residuos al cuadrado", p2, "Cada segmento naranja es un residuo. La recta de mínimos cuadrados es la que hace mínima la suma de los residuos al cuadrado, y siempre pasa por (x̄, ȳ) = (8; 3,2)."),
    ])


def ia_descenso():
    th = np.linspace(-3.5, 3.5, 300)
    Lf = lambda t: t ** 2
    pasos = []
    for eta, t, c, txt in [(0.1, "Tasa pequeña (η = 0,1)", AZUL, "Pasos cortos: baja de forma segura, pero necesita muchos pasos."),
                           (0.4, "Tasa adecuada (η = 0,4)", VERDE, "Llega cerca del mínimo en pocos pasos."),
                           (1.05, "Tasa demasiado grande (η = 1,05)", ROJO, "Cada paso se pasa del mínimo y cae más alto que el anterior: el entrenamiento diverge.")]:
        fg = Fig("Parámetro θ", "Pérdida L(θ) = θ²", (-3.5, 3.5), (0, 12))
        fg.line(th, Lf(th), color=NEGRO, w=2)
        v = -2.6
        pts = [v]
        for _ in range(6):
            v = v - eta * 2 * v
            pts.append(v)
        for a, b in zip(pts[:-1], pts[1:]):
            if abs(b) < 3.5:
                fg.arrow(a, Lf(a), b, Lf(b), color=c, w=2)
        for k, p in enumerate(pts):
            if abs(p) < 3.5:
                fg.pt(p, Lf(p), str(k) if k < 4 else None, color=c, size=60, dy=-10)
        pasos.append((t, fg, txt))
    return F("Descenso del gradiente y la tasa de aprendizaje", pasos)


# =============================================================================
# MÓDULO 4
# =============================================================================
def ia_sigmoide():
    z = np.linspace(-7, 7, 300)
    fg = Fig("z = w·x + b", "σ(z)", (-7, 7), (-0.05, 1.05))
    fg.line(z, sigm(z), "σ(z) = 1 / (1 + e⁻ᶻ)", color=AZUL, at=230, dx=-8, dy=-10, align="right")
    fg.seg(-7, 0.5, 7, 0.5, color=GRIS).seg(0, -0.05, 0, 1.05, color=GRIS)
    for zz in [-2, 0, 2]:
        fg.pt(zz, float(sigm(zz)), f"σ({zz}) = {sigm(zz):.3f}".replace(".", ","), color=ROJO, dx=8, dy=12 if zz < 0 else -10)
    fg.txt(-5, 0.08, "clase 0", bold=True, color="#374151").txt(5, 0.92, "clase 1", bold=True, color="#374151")
    return F("La función sigmoide", [("", fg,
             "Convierte cualquier número en una probabilidad entre 0 y 1. Con umbral 0,5, la decisión cambia justo donde z = 0.")])


def ia_frontera_logistica():
    rng = np.random.default_rng(4)
    a = rng.normal([-1, -1], 0.9, (60, 2))
    b = rng.normal([1.2, 1.0], 0.9, (60, 2))
    fg = Fig("x₁", "x₂", (-4, 4), (-4, 4))
    xs = np.linspace(-4, 4, 50)
    fg.area(xs, -4, np.clip(-xs * 1.1 + 0.1, -4, 4), color=AZUL, op=0.08).area(xs, np.clip(-xs * 1.1 + 0.1, -4, 4), 4, color=ROJO, op=0.08)
    fg.scatter(a[:, 0], a[:, 1], color=AZUL, op=0.8).scatter(b[:, 0], b[:, 1], color=ROJO, op=0.8)
    fg.line(xs, -xs * 1.1 + 0.1, "w·x + b = 0", color=NEGRO, at=8, dx=8, dy=6, w=2.5)
    fg.txt(-2.8, -3.5, "P(clase 1) < 0,5", color="#1d4ed8", bold=True).txt(2.6, 3.5, "P(clase 1) > 0,5", color="#b91c1c", bold=True)
    return F("La frontera de decisión de la regresión logística", [("", fg,
             "La frontera es la recta donde la probabilidad vale exactamente 0,5. La regresión logística solo puede separar clases con una frontera recta (o un plano).")])


def ia_logloss():
    p = np.linspace(0.005, 1, 300)
    fg = Fig("Probabilidad asignada a la clase correcta", "Pérdida −log(p)", (0, 1), (0, 5.5))
    fg.line(p, -np.log(p), color=ROJO, w=3)
    for pp in [0.9, 0.5, 0.01]:
        fg.pt(pp, -math.log(pp), f"p = {pp}: {-math.log(pp):.3f}".replace(".", ","), color=NEGRO, dx=8, dy=-10)
    fg.txt(0.55, 4.6, "Seguro y equivocado: pérdida enorme", color="#991b1b", bold=True, align="left")
    return F("La entropía cruzada castiga la seguridad equivocada", [("", fg,
             "Si el modelo asigna 90% a la respuesta correcta, la pérdida es pequeña; si asigna 1%, la pérdida se dispara. Por eso los clasificadores aprenden a no estar seguros cuando no hay razones.")])


def ia_roc():
    from statistics import NormalDist
    fg = Fig("Tasa de falsos positivos (1 − especificidad)", "Sensibilidad", (0, 1), (0, 1.02))
    fg.line([0, 1], [0, 1], color=GRIS, dash=True).txt(0.62, 0.55, "Azar (AUC = 0,5)", color="#6b7280", bold=True, align="left")
    t = np.linspace(-6, 8, 300)
    for d, c, fx in [(0.8, NARANJA, 0.45), (1.8, AZUL, 0.25), (3.2, VERDE, 0.06)]:
        fpr = 1 - np.array([NormalDist().cdf(v) for v in t])
        tpr = 1 - np.array([NormalDist(d, 1).cdf(v) for v in t])
        auc = NormalDist().cdf(d / math.sqrt(2))
        fg.line(fpr, tpr, color=c)
        ty = 1 - NormalDist(d, 1).cdf(NormalDist().inv_cdf(1 - fx))
        fg.txt(fx, ty, f"AUC = {auc:.2f}".replace(".", ","), color=c, bold=True, dx=6, dy=16, align="left")
    return F("Curvas ROC de tres clasificadores", [("", fg,
             "Cada curva recorre todos los umbrales posibles. Cuanto más se acerca a la esquina superior izquierda, mejor discrimina el modelo; el área bajo la curva (AUC) lo resume en un número.")])


# =============================================================================
# MÓDULO 5
# =============================================================================
def _lunas(n=150, seed=0, ruido=0.25):
    rng = np.random.default_rng(seed)
    t = rng.uniform(0, math.pi, n)
    c = rng.integers(0, 2, n)
    x = np.where(c == 0, np.cos(t), 1 - np.cos(t)) + rng.normal(0, ruido, n)
    y = np.where(c == 0, np.sin(t), 0.5 - np.sin(t)) + rng.normal(0, ruido, n)
    return np.c_[x, y], c


def _regiones(fg, pred_fn, xr, yr, n=45):
    XX, YY = np.meshgrid(np.linspace(*xr, n), np.linspace(*yr, n))
    G = np.c_[XX.ravel(), YY.ravel()]
    P = pred_fn(G).astype(bool)
    fg.scatter(G[~P, 0], G[~P, 1], color=AZUL, size=30, op=0.2).scatter(G[P, 0], G[P, 1], color=ROJO, size=30, op=0.2)


def ia_knn_fronteras():
    X, c = _lunas()
    figs = []
    for k in [1, 15, 101]:
        def pred(G, k=k):
            d = ((G[:, None, :] - X[None, :, :]) ** 2).sum(-1)
            nn = np.argsort(d, axis=1)[:, :k]
            return (c[nn].mean(1) > 0.5).astype(int)
        fg = Fig("x₁", "x₂", (-1.6, 2.6), (-1.2, 1.7), title=f"k = {k}", w=210, h=210)
        _regiones(fg, pred, (-1.6, 2.6), (-1.2, 1.7), n=40)
        fg.scatter(X[c == 0, 0], X[c == 0, 1], color=AZUL, size=16, op=0.9).scatter(X[c == 1, 0], X[c == 1, 1], color=ROJO, size=16, op=0.9)
        figs.append(fg)
    return F("La frontera de k vecinos según el valor de k", [("", figs,
             "Con k = 1 la frontera rodea cada punto (sobreajuste); con k = 15 es suave y sigue la forma de los datos; con k = 101 se vuelve casi una línea y pierde la curva (subajuste).")])


def ia_arbol():
    body = (
        _box(250, 15, 200, 56, ["¿Ingresos < 2 millones?", "Gini = 0,48 · 1.000 casos"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _arr(300, 73, 175, 118) + _arr(400, 73, 525, 118)
        + _t(222, 100, "sí", 13, "#111827", True) + _t(478, 100, "no", 13, "#111827", True)
        + _box(70, 120, 210, 56, ["¿Mora en el último año?", "Gini = 0,46 · 420 casos"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _box(420, 120, 210, 56, ["¿Endeudamiento > 40%?", "Gini = 0,30 · 580 casos"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _arr(130, 178, 85, 222) + _arr(220, 178, 255, 222) + _arr(480, 178, 445, 222) + _arr(570, 178, 605, 222)
        + _box(20, 225, 130, 56, ["Alto riesgo", "75% incumple"], "#fef2f2", "#dc2626", "#991b1b", 13)
        + _box(195, 225, 130, 56, ["Riesgo medio", "30% incumple"], "#fff7ed", "#f59e0b", "#92400e", 13)
        + _box(380, 225, 130, 56, ["Riesgo medio", "28% incumple"], "#fff7ed", "#f59e0b", "#92400e", 13)
        + _box(545, 225, 130, 56, ["Bajo riesgo", "6% incumple"], "#ecfdf5", "#16a34a", "#14532d", 13)
    )
    return _svgfig("Un árbol de decisión para riesgo de crédito (ilustrativo)", _svg(700, 295, body),
                   "Cada nodo hace la pregunta que deja los grupos más puros. Las hojas dan la predicción; el camino desde la raíz es la explicación.")


def ia_kmeans_pasos():
    rng = np.random.default_rng(5)
    centros_v = np.array([[0, 0], [4, 1], [1.5, 4]])
    X = np.vstack([rng.normal(c, 0.8, (40, 2)) for c in centros_v])
    C = np.array([[3.5, 4.5], [4.5, 3.8], [4.0, 4.2]])
    cols = [AZUL, ROJO, VERDE]
    pasos = []
    def fig_estado(C, asign, t, txt):
        fg = Fig("x₁", "x₂", (-2.5, 6.5), (-2.5, 6.5), w=330, h=300)
        if asign is None:
            fg.scatter(X[:, 0], X[:, 1], color=GRIS, size=20, op=0.8)
        else:
            for k in range(3):
                fg.scatter(X[asign == k, 0], X[asign == k, 1], color=cols[k], size=20, op=0.75)
        for k in range(3):
            fg.pt(C[k, 0], C[k, 1], color=cols[k], size=320)
            fg.pt(C[k, 0], C[k, 1], color=NEGRO, size=40)
        pasos.append((t, fg, txt))
    fig_estado(C, None, "Centros iniciales", "Tres centros elegidos al azar, todos en una esquina.")
    for it in range(1, 4):
        asign = np.argmin(((X[:, None] - C[None]) ** 2).sum(-1), axis=1)
        fig_estado(C, asign, f"Iteración {it}: asignar", "Cada punto se asigna al centro más cercano.")
        C = np.array([X[asign == k].mean(0) if np.any(asign == k) else C[k] for k in range(3)])
    asign = np.argmin(((X[:, None] - C[None]) ** 2).sum(-1), axis=1)
    fig_estado(C, asign, "Resultado", "Tras unas pocas iteraciones de asignar y mover los centros al promedio de su grupo, el algoritmo converge a los tres grupos.")
    return F("k-medias paso a paso", pasos)


def ia_pca():
    rng = np.random.default_rng(2)
    X = rng.multivariate_normal([0, 0], [[3, 2.2], [2.2, 2.2]], 200)
    vals, vecs = np.linalg.eigh(np.cov(X.T))
    o = np.argsort(-vals)
    vals, vecs = vals[o], vecs[:, o]
    fg = Fig("Variable 1 (estandarizada)", "Variable 2 (estandarizada)", (-5, 5), (-5, 5))
    fg.scatter(X[:, 0], X[:, 1], size=18)
    for k, c in [(0, ROJO), (1, VERDE)]:
        v = vecs[:, k] * 2 * math.sqrt(vals[k])
        if (k == 0 and v[0] < 0) or (k == 1 and v[1] < 0):
            v = -v
        fg.arrow(0, 0, v[0], v[1], color=c, w=3)
        pct = 100 * vals[k] / vals.sum()
        fg.txt(v[0], v[1], f"PC{k + 1}: {pct:.0f}% de la varianza", color=c, bold=True, dx=8 if k == 0 else -8, dy=-8, align="left" if k == 0 else "right")
    return F("Componentes principales", [("", fg,
             "El primer componente (rojo) apunta en la dirección en que los datos varían más; el segundo es perpendicular. Si el primero recoge la mayor parte de la varianza, se puede resumir el par de variables con un solo número.")])


# =============================================================================
# MÓDULO 6
# =============================================================================
def ia_neurona():
    body = ""
    for k, (xl, wl) in enumerate([("x₁", "w₁"), ("x₂", "w₂"), ("x₃", "w₃")]):
        y = 60 + k * 80
        body += _circ(60, y, 26, "#f3f4f6", "#6b7280", xl, 15)
        body += f'<line x1="86" y1="{y}" x2="268" y2="140" stroke="#2563eb" stroke-width="{2 + k}" marker-end="url(#ah)"/>'
        body += _t(170, y + (8 if k == 0 else -6 if k == 2 else -8), wl, 14, "#1d4ed8", True)
    body += _circ(310, 140, 42, "#dbeafe", "#2563eb", "Σ", 26)
    body += _t(332, 212, "z = Σ wᵢxᵢ + b", 14, "#1e3a8a", True, "start")
    body += _arr(310, 255, 310, 186) + _box(270, 256, 80, 32, ["b (sesgo)"], "#fef3c7", "#f59e0b", "#92400e", 12)
    body += _arr(352, 140, 418, 140)
    body += _box(420, 105, 120, 70, ["f(z)", "activación"], "#ecfdf5", "#16a34a", "#14532d", 15)
    body += _arr(542, 140, 618, 140) + _t(650, 146, "a", 18, "#111827", True)
    body += _t(330, 22, "Entradas × pesos → suma → activación → salida", 14, "#374151", True)
    return _svgfig("La neurona artificial", _svg(690, 300, body),
                   "Cada entrada se multiplica por su peso (el grosor de la flecha sugiere la magnitud), se suman junto con el sesgo y el resultado pasa por la función de activación.")


def ia_perceptron_frontera():
    fg = Fig("x₁", "x₂", (-0.5, 1.6), (-0.5, 1.6))
    xs = np.linspace(-0.5, 1.6, 50)
    fg.area(xs, np.clip(1.5 - xs, -0.5, 1.6), 1.6, color=VERDE, op=0.12)
    fg.line(xs, 1.5 - xs, "x₁ + x₂ − 1,5 = 0", color=NEGRO, at=5, dx=8, dy=0, w=2.5)
    for (a, b), y in zip([(0, 0), (0, 1), (1, 0), (1, 1)], [0, 0, 0, 1]):
        fg.pt(a, b, f"({a},{b}) → {y}", color=VERDE if y else ROJO, size=220, dx=12, dy=16 if (a, b) == (1, 1) else -12)
    fg.arrow(0.4, 1.1, 0.7, 1.4, color=AZUL, w=3).txt(0.7, 1.4, "w = (1, 1)", color=AZUL, bold=True, dx=-8, align="right")
    fg.txt(1.3, 1.5, "la neurona dice 1", color="#15803d", bold=True)
    return F("El perceptrón como frontera lineal: la compuerta Y", [("", fg,
             "Con pesos (1, 1) y sesgo −1,5, solo el punto (1, 1) queda del lado verde. El vector de pesos es perpendicular a la frontera y apunta hacia la región de la salida 1.")])


def ia_activaciones():
    z = np.linspace(-4, 4, 300)
    gelu = z * 0.5 * (1 + np.tanh(math.sqrt(2 / math.pi) * (z + 0.044715 * z ** 3)))
    figs = []
    for t, y, c in [("Sigmoide", sigm(z), AZUL), ("Tangente hiperbólica", np.tanh(z), MORADO),
                    ("ReLU", np.maximum(0, z), ROJO), ("GELU", gelu, VERDE)]:
        fg = Fig("z", "f(z)", (-4, 4), (-1.2, 4), title=t, w=150, h=180)
        fg.seg(-4, 0, 4, 0, color=GRIS).seg(0, -1.2, 0, 4, color=GRIS).line(z, y, color=c, w=3)
        figs.append(fg)
    return F("Funciones de activación", [("", figs,
             "Sigmoide y tanh se aplanan en los extremos; ReLU es cero para valores negativos y la identidad para positivos; GELU es una versión suave de ReLU que usan los Transformers.")])


def ia_derivadas():
    z = np.linspace(-6, 6, 300)
    fg = Fig("z", "Derivada f′(z)", (-6, 6), (-0.05, 1.15))
    fg.line(z, sigm(z) * (1 - sigm(z)), "Sigmoide: máximo 0,25", color=AZUL, at=150, dx=8, dy=-10)
    fg.line(z, (z > 0).astype(float), "ReLU: 1 si z > 0", color=ROJO, at=260, dx=-6, dy=-10, align="right")
    fg.txt(-3, 0.75, "0,25¹⁰ ≈ 0,000001", color="#1d4ed8", bold=True)
    return F("Por qué ReLU permitió entrenar redes profundas", [("", fg,
             "En la retropropagación las derivadas de cada capa se multiplican. Con sigmoide, cada capa multiplica el gradiente por 0,25 como máximo: tras 10 capas queda casi en cero. Con ReLU, la derivada es 1 y el gradiente pasa sin encogerse.")])


def ia_xor():
    pts = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    p1 = Fig("x₁", "x₂", (-0.4, 1.4), (-0.4, 1.4), w=300, h=280, title="Espacio original")
    for a, b, y in pts:
        p1.pt(a, b, f"XOR = {y}", color=VERDE if y else ROJO, size=240, dx=12)
    p1.txt(0.5, 1.3, "Ninguna recta separa verdes de rojos", color="#991b1b", bold=True)
    p2 = Fig("h₁ = O(x₁, x₂)", "h₂ = NO-Y(x₁, x₂)", (-0.4, 1.4), (-0.4, 1.4), w=300, h=280, title="Espacio de la capa oculta")
    hid = {(0, 0): (0, 1), (0, 1): (1, 1), (1, 0): (1, 1), (1, 1): (1, 0)}
    for a, b, y in pts:
        h1, h2 = hid[(a, b)]
        p2.pt(h1 + (0.04 if (a, b) == (1, 0) else 0), h2, None, color=VERDE if y else ROJO, size=240)
    p2.txt(1, 1, "(0,1) y (1,0)", dx=14, dy=16, align="left", size=11)
    xs = np.linspace(-0.4, 1.4, 50)
    p2.line(xs, 1.5 - xs, "h₁ + h₂ = 1,5", color=NEGRO, at=40, dx=10, dy=18, w=2.5)
    return F("XOR: la capa oculta transforma el espacio", [
        ("El problema", p1, "En las coordenadas originales, los puntos con XOR = 1 están en una diagonal y los de XOR = 0 en la otra."),
        ("La solución", p2, "La capa oculta calcula O y NO-Y. En esas coordenadas nuevas, los dos puntos verdes caen en el mismo lugar (1, 1) y una sola recta los separa de los rojos."),
    ])


# =============================================================================
# MÓDULO 7
# =============================================================================
def _red_y(n, h):
    c = h / 2 + 12
    return np.linspace(c - (n - 1) * 26, c + (n - 1) * 26, n) if n > 1 else [c]


def _red(capas, etiquetas, w=700, h=330, nombres=None):
    xs = np.linspace(80, w - 80, len(capas))
    pos = []
    for x, n in zip(xs, capas):
        ys = _red_y(n, h)
        pos.append([(x, y) for y in ys])
    body = ""
    for a, b in zip(pos[:-1], pos[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                body += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#94a3b8" stroke-width="1.1"/>'
    colores = [("#f3f4f6", "#6b7280")] + [("#dbeafe", "#2563eb")] * (len(capas) - 2) + [("#dcfce7", "#16a34a")]
    for k, (layer, (fill, st)) in enumerate(zip(pos, colores)):
        for (x, y) in layer:
            body += _circ(x, y, 15, fill, st)
        body += _t(layer[0][0], 18, etiquetas[k], 14, "#111827", True)
        if nombres:
            body += _t(layer[0][0], h - 12, nombres[k], 12, "#374151")
    return _svg(w, h, body)


def ia_red_capas():
    svg = _red([4, 6, 6, 3], ["Entrada", "Oculta 1", "Oculta 2", "Salida"], h=350, nombres=["4 variables", "6 neuronas ReLU", "6 neuronas ReLU", "3 clases (softmax)"])
    return _svgfig("Una red neuronal densa (perceptrón multicapa)", svg,
                   "Cada línea es un peso. Esta red pequeña tiene (4×6 + 6) + (6×6 + 6) + (6×3 + 3) = 93 parámetros.")


def ia_relu_suma():
    x = np.linspace(0, 1, 400)
    target = np.sin(2 * np.pi * x)
    pasos = []
    for k, t in [(3, "3 tramos"), (6, "6 tramos"), (20, "20 tramos")]:
        nodos = np.linspace(0, 1, k + 1)
        yk = np.sin(2 * np.pi * nodos)
        approx = np.interp(x, nodos, yk)
        fg = Fig("x", "y", (0, 1), (-1.3, 1.3))
        fg.line(x, target, color=GRIS, dash=True, w=2).line(x, approx, color=ROJO, w=3)
        fg.txt(0.98, 1.2, "Función objetivo (punteada)", color="#6b7280", bold=True, align="right")
        fg.txt(0.98, 1.05, "Suma de rampas ReLU", color=ROJO, bold=True, align="right")
        for n in nodos[1:-1]:
            fg.seg(n, -1.3, n, -1.18, color=AZUL, dash=False, w=2)
        texto = {3: "Con pocas neuronas, la red solo puede combinar unos pocos tramos rectos.",
                 6: "Cada neurona ReLU agrega un pliegue (marcas azules); con 6 tramos ya se reconoce la forma.",
                 20: "Con 20 pliegues la aproximación es casi indistinguible: es la idea del teorema de aproximación universal."}[k]
        pasos.append((t, fg, texto))
    return F("Una red ReLU construye funciones por tramos", pasos)


# =============================================================================
# MÓDULO 8
# =============================================================================
def ia_backprop():
    body = (
        _box(20, 110, 110, 60, ["Entrada x"], "#f3f4f6", "#6b7280", "#111827")
        + _box(180, 110, 130, 60, ["Capa 1", "W¹, b¹"], "#dbeafe", "#2563eb", "#1e3a8a")
        + _box(360, 110, 130, 60, ["Capa 2", "W², b²"], "#dbeafe", "#2563eb", "#1e3a8a")
        + _box(540, 110, 130, 60, ["Pérdida L"], "#fef2f2", "#dc2626", "#991b1b")
        + _arr(132, 128, 178, 128) + _arr(312, 128, 358, 128) + _arr(492, 128, 538, 128)
        + _t(400, 95, "1. Propagación hacia adelante: calcular ŷ y L", 14, "#1d4ed8", True)
        + _arr(538, 156, 494, 156, "#dc2626", red=True) + _arr(358, 156, 314, 156, "#dc2626", red=True) + _arr(178, 156, 134, 156, "#dc2626", red=True)
        + _t(345, 205, "2. Propagación hacia atrás: ∂L/∂W² y luego ∂L/∂W¹ (regla de la cadena)", 14, "#b91c1c", True)
        + _t(345, 232, "3. Actualizar: W ← W − η · ∂L/∂W", 14, "#15803d", True)
    )
    return _svgfig("Retropropagación: el error viaja hacia atrás", _svg(690, 250, body),
                   "La pasada hacia atrás reutiliza los cálculos de la capa siguiente para obtener los gradientes de la anterior; por eso cuesta apenas unas dos veces la pasada hacia adelante.")


def ia_curvas_lr():
    ep = np.arange(0, 200)
    rng = np.random.default_rng(1)
    fg = Fig("Época", "Pérdida", (0, 200), (0, 3.2))
    lento = 2.3 * np.exp(-ep / 160) + 0.05
    bueno = 2.3 * np.exp(-ep / 18) + 0.08 + 0.02 * rng.random(200)
    osc = 1.9 + 0.55 * np.sin(ep / 2.2) + 0.1 * rng.random(200)
    fg.line(ep, lento, color=AZUL).line(ep, bueno, color=VERDE).line(ep, osc, color=ROJO, w=2)
    fg.txt(198, 3.05, "η muy grande: oscila", color=ROJO, bold=True, align="right")
    fg.txt(198, lento[-1] - 0.2, "η muy pequeña: lenta", color=AZUL, bold=True, align="right")
    fg.txt(198, 0.28, "η adecuada", color=VERDE, bold=True, align="right")
    return F("Cómo se ve la tasa de aprendizaje en la curva de pérdida", [("", fg,
             "Curvas típicas (ilustrativas): con η pequeña la pérdida baja muy despacio; con η adecuada baja rápido y se estabiliza; con η demasiado grande rebota y no converge.")])


# =============================================================================
# MÓDULO 9
# =============================================================================
def ia_optimizadores():
    A = np.array([[1.0, 0], [0, 12.0]])
    gL = lambda p: A @ p
    def tray(metodo, n=60):
        p = np.array([-4.5, 1.6]); v = np.zeros(2); m = np.zeros(2); s = np.zeros(2); out = [p.copy()]
        for t in range(1, n + 1):
            g = gL(p)
            if metodo == "sgd":
                p = p - 0.15 * g
            elif metodo == "mom":
                v = 0.7 * v + g; p = p - 0.03 * v
            else:
                m = 0.9 * m + 0.1 * g; s = 0.999 * s + 0.001 * g * g
                mh, sh = m / (1 - 0.9 ** t), s / (1 - 0.999 ** t)
                p = p - 0.35 * mh / (np.sqrt(sh) + 1e-8)
            out.append(p.copy())
        return np.array(out)
    fg = Fig("θ₁", "θ₂", (-5, 1), (-2, 2))
    for lvl in [0.5, 2, 5, 10, 16]:
        tt = np.linspace(0, 2 * np.pi, 200)
        fg.line(np.sqrt(2 * lvl) * np.cos(tt), np.sqrt(2 * lvl / 12) * np.sin(tt), color="#cbd5e1", w=1)
    for met, c in [("sgd", ROJO), ("mom", AZUL)]:
        tr = tray(met, 40)
        fg.line(tr[:, 0], tr[:, 1], color=c, w=2.5)
    fg.txt(-4.9, -1.8, "SGD: rebota de pared a pared", color=ROJO, bold=True, align="left")
    fg.txt(-4.9, 1.85, "Con momento: el zigzag se amortigua", color=AZUL, bold=True, align="left")
    fg.pt(0, 0, "mínimo", color=NEGRO, size=120, dx=6, dy=16)
    return F("Optimizadores en un valle alargado", [("", fg,
             "Las elipses son curvas de nivel de una pérdida con un valle alargado. SGD rebota de pared a pared porque el gradiente apunta hacia las paredes; con momento, las componentes que cambian de signo se cancelan y el camino se suaviza. Adam va más allá y ajusta el paso de cada dirección por separado.")])


def ia_dropout():
    import re as _re
    svg = _red([4, 6, 6, 2], ["Entrada", "Oculta 1", "Oculta 2", "Salida"], h=320)
    apagadas = [(1, 1), (1, 4), (2, 0), (2, 3), (2, 5)]
    xs = np.linspace(80, 620, 4)
    extra = ""
    for capa, i in apagadas:
        y = _red_y(6, 320)[i]
        x = xs[capa]
        extra += f'<circle cx="{x}" cy="{y}" r="16" fill="#f3f4f6" stroke="#9ca3af" stroke-width="2"/>'
        extra += f'<line x1="{x - 11}" y1="{y - 11}" x2="{x + 11}" y2="{y + 11}" stroke="#dc2626" stroke-width="3"/>'
        extra += f'<line x1="{x - 11}" y1="{y + 11}" x2="{x + 11}" y2="{y - 11}" stroke="#dc2626" stroke-width="3"/>'
    svg = svg.replace("</svg>", extra + "</svg>")
    return _svgfig("Dropout: apagar neuronas al azar durante el entrenamiento", svg,
                   "En cada paso de entrenamiento se apaga un subconjunto distinto de neuronas (las marcadas con X). La red no puede depender de ninguna neurona en particular y aprende rasgos más robustos.")


def ia_curvas_aprendizaje():
    ep = np.arange(1, 121)
    tr = 1.6 * np.exp(-ep / 18) + 0.05
    va = 1.6 * np.exp(-ep / 18) + 0.22 + 0.000045 * (ep - 25).clip(0) ** 2
    k = int(np.argmin(va))
    fg = Fig("Época", "Pérdida", (0, 120), (0, 1.8))
    fg.line(ep, tr, color=AZUL).line(ep, va, color=ROJO)
    fg.txt(118, tr[-1] + 0.1, "Entrenamiento", color=AZUL, bold=True, align="right").txt(118, va[-1] + 0.12, "Validación", color=ROJO, bold=True, align="right")
    fg.seg(ep[k], 0, ep[k], 1.8, color=NEGRO).txt(ep[k], 1.7, "parada temprana", dx=6, align="left", bold=True)
    fg.txt(95, 1.0, "sobreajuste", color="#991b1b", bold=True)
    return F("Curvas de aprendizaje y parada temprana", [("", fg,
             "La pérdida de entrenamiento sigue bajando, pero la de validación llega a un mínimo y luego sube: desde ahí la red memoriza. La parada temprana conserva los pesos del mejor momento.")])


# =============================================================================
# MÓDULO 10
# =============================================================================
def ia_convolucion():
    img = np.array([[0, 0, 9, 9, 9], [0, 0, 9, 9, 9], [0, 0, 9, 9, 9], [0, 0, 9, 9, 9], [0, 0, 9, 9, 9]])
    K = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]])
    out = np.array([[np.sum(img[i:i + 3, j:j + 3] * K) for j in range(3)] for i in range(3)])
    s = 44
    body = _t(120, 26, "Imagen (5 × 5)", 14, "#111827", True) + _t(340, 26, "Filtro (3 × 3)", 14, "#111827", True) + _t(560, 26, "Mapa (3 × 3)", 14, "#111827", True)
    for i in range(5):
        for j in range(5):
            v = img[i, j]
            fill = "#111827" if v == 0 else "#f9fafb"
            body += f'<rect x="{10 + j * s}" y="{40 + i * s}" width="{s}" height="{s}" fill="{fill}" stroke="#9ca3af"/>'
            body += _t(10 + j * s + s / 2, 40 + i * s + s / 2 + 5, str(v), 14, "#f9fafb" if v == 0 else "#111827", True)
    body += f'<rect x="{10 + 1 * s}" y="{40}" width="{3 * s}" height="{3 * s}" fill="none" stroke="#dc2626" stroke-width="4"/>'
    for i in range(3):
        for j in range(3):
            body += f'<rect x="{274 + j * s}" y="{62 + i * s}" width="{s}" height="{s}" fill="#fef3c7" stroke="#f59e0b"/>'
            body += _t(274 + j * s + s / 2, 62 + i * s + s / 2 + 5, str(K[i, j]), 15, "#92400e", True)
    for i in range(3):
        for j in range(3):
            v = out[i, j]
            fill = "#fecaca" if v < 0 else ("#e5e7eb" if v == 0 else "#bbf7d0")
            body += f'<rect x="{494 + j * s}" y="{62 + i * s}" width="{s}" height="{s}" fill="{fill}" stroke="#6b7280"/>'
            body += _t(494 + j * s + s / 2, 62 + i * s + s / 2 + 5, str(v), 14, "#111827", True)
    body += f'<rect x="{494 + s}" y="62" width="{s}" height="{s}" fill="none" stroke="#dc2626" stroke-width="4"/>'
    body += _t(310, 230, "×", 26, "#111827", True) + _t(470, 140, "=", 26, "#111827", True)
    body += _t(350, 280, f"Ventana roja: 0·1 + 9·0 + 9·(−1) en cada fila → 3 × (−9) = {out[0, 1]}", 13, "#991b1b", True)
    return _svgfig("La convolución: un filtro de bordes verticales", _svg(700, 300, body),
                   "El filtro se desliza por la imagen. Donde la imagen pasa de oscuro (0) a claro (9) aparece un valor grande: ahí hay un borde vertical. En las zonas uniformes el resultado es 0.")


def ia_pooling():
    A = np.array([[1, 3, 2, 0], [5, 6, 1, 2], [0, 2, 8, 4], [1, 1, 3, 7]])
    s = 50
    cols = ["#dbeafe", "#fef3c7", "#dcfce7", "#fce7f3"]
    body = _t(110, 24, "Mapa de características (4 × 4)", 14, "#111827", True) + _t(500, 24, "Max pooling 2 × 2", 14, "#111827", True)
    for i in range(4):
        for j in range(4):
            q = (i // 2) * 2 + j // 2
            body += f'<rect x="{10 + j * s}" y="{40 + i * s}" width="{s}" height="{s}" fill="{cols[q]}" stroke="#6b7280"/>'
            body += _t(10 + j * s + s / 2, 40 + i * s + s / 2 + 6, str(A[i, j]), 16, "#111827", True)
    for i in range(2):
        for j in range(2):
            q = i * 2 + j
            v = A[2 * i:2 * i + 2, 2 * j:2 * j + 2].max()
            body += f'<rect x="{430 + j * 70}" y="{75 + i * 70}" width="70" height="70" fill="{cols[q]}" stroke="#111827" stroke-width="2"/>'
            body += _t(430 + j * 70 + 35, 75 + i * 70 + 42, str(v), 22, "#111827", True)
    body += _arr(222, 140, 418, 140)
    body += _t(320, 128, "máximo de cada bloque", 12, "#374151")
    return _svgfig("Max pooling", _svg(620, 250, body),
                   "Cada bloque de 2 × 2 se resume con su valor máximo: el mapa se reduce a la cuarta parte y un pequeño desplazamiento del rasgo dentro del bloque no cambia el resultado.")


def ia_cnn_arquitectura():
    body = ""
    specs = [(20, 70, 110, 110, ["Imagen", "28 × 28 × 1"], "#f3f4f6", "#6b7280", "#111827"),
             (160, 80, 95, 95, ["Conv + ReLU", "26 × 26 × 32"], "#dbeafe", "#2563eb", "#1e3a8a"),
             (280, 95, 70, 70, ["Pool", "13 × 13 × 32"], "#e0e7ff", "#4f46e5", "#3730a3"),
             (375, 100, 60, 60, ["Conv", "11×11×64"], "#dbeafe", "#2563eb", "#1e3a8a"),
             (460, 108, 48, 48, ["Pool", "5×5×64"], "#e0e7ff", "#4f46e5", "#3730a3"),
             (535, 85, 70, 90, ["Densa", "128"], "#fef3c7", "#f59e0b", "#92400e"),
             (630, 100, 60, 60, ["Softmax", "10"], "#dcfce7", "#16a34a", "#14532d")]
    for k, (x, y, w, h, t, f, st, c) in enumerate(specs):
        body += _box(x, y, w, h, t, f, st, c, 11)
        if k < len(specs) - 1:
            nx = specs[k + 1][0]
            body += _arr(x + w + 2, 130, nx - 2, 130)
    body += _t(355, 230, "bordes → texturas → partes → objetos", 14, "#374151", True)
    body += _t(355, 255, "el tamaño espacial baja y el número de canales sube", 12, "#374151")
    return _svgfig("Arquitectura típica de una red convolucional", _svg(710, 270, body),
                   "Bloques de convolución y pooling extraen rasgos cada vez más abstractos; al final, capas densas y softmax entregan la clase.")


# =============================================================================
# MÓDULO 11
# =============================================================================
def ia_rnn():
    body = ""
    for k in range(4):
        x = 60 + k * 160
        body += _box(x, 120, 90, 56, [f"h{'₁₂₃₄'[k]}"], "#dbeafe", "#2563eb", "#1e3a8a", 18)
        body += _box(x + 10, 225, 70, 40, [f"x{'₁₂₃₄'[k]}"], "#f3f4f6", "#6b7280", "#111827", 15)
        body += _box(x + 10, 25, 70, 40, [f"ŷ{'₁₂₃₄'[k]}"], "#dcfce7", "#16a34a", "#14532d", 15)
        body += _arr(x + 45, 223, x + 45, 178) + _arr(x + 45, 118, x + 45, 67)
        if k < 3:
            body += _arr(x + 92, 148, x + 158, 148, "#dc2626", red=True)
            body += _t(x + 125, 140, "Wₕ", 13, "#991b1b", True)
    body += _t(350, 296, "Los mismos pesos Wₓ, Wₕ y Wᵧ se usan en cada paso de tiempo", 14, "#374151", True)
    return _svgfig("Una red recurrente desplegada en el tiempo", _svg(700, 310, body),
                   "El estado oculto h (azul) pasa de un paso al siguiente (flechas rojas) y acumula la información de toda la secuencia.")


def ia_embeddings():
    import re
    from content.ia.intermedio_2 import CORPUS
    ns = {}
    exec(CORPUS, ns)
    fr = [re.findall(r"\w+", f) for f in ns["corpus"].lower().split("\n")]
    vocab = sorted({w for f in fr for w in f})
    idx = {w: i for i, w in enumerate(vocab)}
    C = np.zeros((len(vocab), len(vocab)))
    for f in fr:
        for i, w in enumerate(f):
            for j in range(max(0, i - 3), min(len(f), i + 4)):
                if i != j:
                    C[idx[w], idx[f[j]]] += 1
    tot = C.sum()
    pw, pc = C.sum(1, keepdims=True) / tot, C.sum(0, keepdims=True) / tot
    with np.errstate(divide="ignore"):
        ppmi = np.maximum(np.log((C / tot) / (pw * pc)), 0)
    U, S, _ = np.linalg.svd(ppmi)
    E = U[:, :8] * S[:8]
    E = E / np.linalg.norm(E, axis=1, keepdims=True)
    grupos = {"Salud": (["médico", "enfermera", "hospital", "medicamento", "paciente"], ROJO),
              "Contabilidad": (["contador", "factura", "auditor", "proveedor", "balance"], AZUL),
              "Animales": (["perro", "gato", "vaca", "pasto", "finca"], VERDE)}
    sel = [w for g in grupos.values() for w in g[0]]
    Z = E[[idx[w] for w in sel]]
    Z = Z - Z.mean(0)
    _, _, Vt = np.linalg.svd(Z, full_matrices=False)
    P = Z @ Vt[:2].T
    lim = np.abs(P).max() * 1.25
    fg = Fig("Dimensión 1", "Dimensión 2", (-lim, lim), (-lim, lim))
    k = 0
    for nombre, (ws, c) in grupos.items():
        for w in ws:
            fg.pt(P[k, 0], P[k, 1], w, color=c, size=70, dx=8 if k % 2 == 0 else -8, dy=-8 if k % 2 == 0 else 14, align="left" if k % 2 == 0 else "right")
            k += 1
    return F("Embeddings aprendidos del corpus de la práctica 11.5", [("", fg,
             "Proyección en dos dimensiones de los vectores de 15 palabras. Sin que nadie se lo indicara, el algoritmo agrupó las palabras de salud, de contabilidad y de animales, solo a partir de qué palabras aparecen juntas.")])


# =============================================================================
# MÓDULO 12
# =============================================================================
def ia_qkv():
    tokens = ["La", "contadora", "revisó", "el", "balance", "porque", "ella"]
    pesos = [0.04, 0.62, 0.08, 0.03, 0.12, 0.03, 0.08]
    body = ""
    for k, (t, w) in enumerate(zip(tokens, pesos)):
        x = 50 + k * 95
        body += _box(x - 40, 210, 82, 40, [t], "#f3f4f6", "#6b7280", "#111827", 13)
        op = 0.15 + 0.85 * w / max(pesos)
        body += (f'<line x1="{x}" y1="208" x2="620" y2="78" stroke="#dc2626" stroke-width="{1 + 9 * w:.1f}" '
                 f'stroke-opacity="{op:.2f}"/>')
        body += _t(x, 275, f"{w:.2f}".replace(".", ","), 13, "#991b1b", True)
    body += _box(560, 40, 120, 40, ["ella (consulta)"], "#fef2f2", "#dc2626", "#991b1b", 13)
    body += _t(330, 300, "pesos de atención (softmax de q · k / √d): suman 1", 13, "#374151", True)
    body += _t(250, 40, "La nueva representación de «ella» =", 13, "#111827", True)
    body += _t(250, 60, "promedio de los valores v, ponderado por estos pesos", 13, "#111827")
    return _svgfig("La atención: a qué palabras mira «ella»", _svg(700, 315, body),
                   "Ilustración: la consulta de «ella» se compara con la clave de cada palabra. El mayor peso va a «contadora», así que la representación de «ella» se llena sobre todo de su información.")


def ia_mascara():
    tokens = ["la", "contadora", "revisó", "el", "balance"]
    figs = []
    rng = np.random.default_rng(7)
    S = rng.normal(0, 1, (5, 5))
    for causal, t in [(False, "Autoatención (codificador)"), (True, "Atención causal (decodificador)")]:
        M = S.copy()
        if causal:
            M[np.triu(np.ones((5, 5)), 1).astype(bool)] = -np.inf
        A = np.exp(M - M.max(1, keepdims=True))
        A = A / A.sum(1, keepdims=True)
        fg = FigCat("Palabra a la que se atiende", "", (0, 5), (0, 5), title=t, w=300, h=300)
        for i in range(5):
            for j in range(5):
                fg.rect(j, j + 1, 4 - i, 5 - i, color=AZUL if A[i, j] > 0 else GRIS, op=0.08 + 0.9 * A[i, j])
                fg.txt(j + 0.5, 4.5 - i, f"{A[i, j]:.2f}".replace(".", ",") if A[i, j] > 0 else "—", size=10, bold=A[i, j] > 0.35,
                       color="#ffffff" if A[i, j] > 0.45 else "#111827")
            fg.txt(0, 4.5 - i, tokens[i], dx=-6, align="right", size=11, bold=True)
        figs.append(fg)
    return F("La máscara causal", [("", figs,
             "Cada fila es una palabra que atiende y suma 1. Con la máscara causal, una palabra solo puede mirar hacia atrás: la matriz queda triangular. Así se entrenan los modelos que generan texto.")])


def ia_posicional():
    pos = np.arange(0, 50)
    d = 64
    fg = Fig("Posición en el texto", "Valor de la codificación", (0, 49), (-1.15, 1.15))
    for k, (i, c) in enumerate([(0, ROJO), (2, NARANJA), (5, VERDE), (10, AZUL)]):
        fg.line(pos, np.sin(pos / 10000 ** (2 * i / d)), color=c, w=2.2)
        fg.txt(1, -0.55 - 0.17 * k, f"dimensión {2 * i}", color=c, bold=True, align="left")
    return F("Codificación posicional sinusoidal", [("", fg,
             "Cada dimensión oscila con una frecuencia diferente: las primeras cambian rápido y las últimas muy despacio. La combinación de todas identifica cada posición, como las agujas de un reloj.")])


def ia_bloque_transformer():
    body = (
        _box(240, 330, 220, 40, ["Embeddings + posición"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _arr(350, 328, 350, 300)
        + _box(240, 260, 220, 38, ["Normalización por capa"], "#ede9fe", "#7c3aed", "#5b21b6", 12)
        + _arr(350, 258, 350, 232)
        + _box(240, 190, 220, 40, ["Atención multicabeza"], "#dbeafe", "#2563eb", "#1e3a8a", 14)
        + _arr(350, 188, 350, 164) + _circ(350, 150, 13, "#fff", "#111827", "+", 16)
        + '<path d="M 250 314 L 190 314 L 190 150 L 336 150" fill="none" stroke="#dc2626" stroke-width="2.5" marker-end="url(#ahr)"/>'
        + _arr(350, 136, 350, 116)
        + _box(240, 76, 220, 38, ["Normalización + FFN (d → 4d → d)"], "#fef3c7", "#f59e0b", "#92400e", 12)
        + _arr(350, 74, 350, 52) + _circ(350, 38, 13, "#fff", "#111827", "+", 16)
        + '<path d="M 336 150 L 520 150 L 520 38 L 364 38" fill="none" stroke="#dc2626" stroke-width="2.5" marker-end="url(#ahr)"/>'
        + _t(150, 235, "conexión", 12, "#991b1b", True) + _t(150, 250, "residual", 12, "#991b1b", True)
        + _t(590, 95, "× L bloques", 18, "#111827", True)
        + _t(590, 120, "(12 en GPT-2", 12, "#374151") + _t(590, 136, "pequeño)", 12, "#374151")
    )
    return _svgfig("Un bloque Transformer", _svg(700, 385, body),
                   "La atención mezcla información entre posiciones; la red FFN la procesa en cada posición. Las conexiones residuales (rojas) suman la entrada a la salida de cada subcapa, como en ResNet.")


# =============================================================================
# MÓDULO 13
# =============================================================================
def ia_temperatura():
    toks = ["sistema", "contador", "balance", "auditor"]
    logits = np.log(np.array([3, 2, 2, 1.0]))
    pasos = []
    for T in [0.3, 1.0, 2.0]:
        p = np.exp(logits / T)
        p = p / p.sum()
        H = -np.sum(p * np.log2(p))
        fg = FigCat("Siguiente palabra después de «el»", "Probabilidad", (0, 4), (0, 1))
        for k, (t, v) in enumerate(zip(toks, p)):
            fg.rect(k + 0.15, k + 0.85, 0, v, color=ROJO if T < 1 else (AZUL if T == 1 else VERDE), op=0.8)
            fg.txt(k + 0.5, v, f"{v:.3f}".replace(".", ","), dy=-8, bold=True).txt(k + 0.5, v, t, dy=-24, color="#374151", bold=True)
        txt = {0.3: "Temperatura baja: casi toda la probabilidad se concentra en la palabra más frecuente.",
               1.0: "Temperatura 1: la distribución que aprendió el modelo (conteos 3, 2, 2 y 1).",
               2.0: "Temperatura alta: la distribución se aplana y aumenta la variedad (y el riesgo de incoherencia)."}[T]
        pasos.append((f"T = {T}".replace(".", ","), fg, txt + " Entropía: " + f"{H:.2f}".replace(".", ",") + " bits."))
    return F("La temperatura cambia la distribución del siguiente token", pasos)


def ia_leyes_escala():
    N = np.logspace(6, 12, 200)
    Lk = (8.8e13 / N) ** 0.076
    fg = Fig("Parámetros del modelo (log₁₀ N)", "Pérdida de prueba (nats por token)", (6, 12), (1.5, 6.0))
    fg.line(np.log10(N), Lk, "L(N) = (Nc / N)^0,076", color=AZUL, at=8, dx=8, dy=-14)
    for n, lab in [(1.24e8, "124 M"), (1.5e9, "1.500 M"), (7e10, "70.000 M")]:
        fg.pt(math.log10(n), (8.8e13 / n) ** 0.076, lab, color=ROJO, dx=8, dy=-10)
    return F("Ley de escala de Kaplan et al. (2020)", [("", fg,
             "La pérdida baja de forma predecible al aumentar el número de parámetros: en escala logarítmica es casi una recta. Cada multiplicación por 10 del tamaño reduce la pérdida en una proporción constante (cerca de 16%).")])


def ia_etapas_llm():
    body = (
        _box(15, 70, 190, 110, ["1. Preentrenamiento", "predecir el siguiente token", "billones de tokens", "→ modelo base"], "#dbeafe", "#2563eb", "#1e3a8a", 12)
        + _arr(207, 125, 243, 125)
        + _box(245, 70, 190, 110, ["2. Ajuste supervisado", "ejemplos de instrucción", "y respuesta", "→ sigue instrucciones"], "#fef3c7", "#f59e0b", "#92400e", 12)
        + _arr(437, 125, 473, 125)
        + _box(475, 70, 210, 110, ["3. Preferencias", "RLHF, DPO o IA", "constitucional", "→ asistente útil y seguro"], "#dcfce7", "#16a34a", "#14532d", 12)
        + _t(350, 215, "El cómputo se concentra en la etapa 1; el comportamiento de asistente se define en las etapas 2 y 3", 12, "#374151", True)
    )
    return _svgfig("De un modelo de texto a un asistente", _svg(700, 235, body),
                   "El modelo base solo continúa texto. Las etapas de ajuste le enseñan a seguir instrucciones y a preferir respuestas útiles, honestas e inofensivas.")


# =============================================================================
# MÓDULO 14
# =============================================================================
def ia_autoencoder():
    body = (
        '<polygon points="40,40 260,110 260,190 40,260" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>'
        + '<polygon points="440,110 660,40 660,260 440,190" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>'
        + _box(275, 105, 150, 90, ["Código latente", "z (8 números)"], "#fef3c7", "#f59e0b", "#92400e", 14)
        + _t(130, 155, "Codificador", 16, "#1e3a8a", True) + _t(570, 155, "Decodificador", 16, "#14532d", True)
        + _t(40, 285, "x: imagen (64 píxeles)", 13, "#111827", True, "start")
        + _t(660, 285, "x̂: reconstrucción", 13, "#111827", True, "end")
        + _t(350, 30, "Pérdida = ‖x − x̂‖²", 15, "#991b1b", True)
    )
    return _svgfig("Un autoencoder", _svg(700, 300, body),
                   "El codificador comprime la entrada en un código pequeño; el decodificador la reconstruye. Como el código es estrecho, la red debe quedarse con lo esencial.")


def ia_difusion():
    from sklearn.datasets import load_digits
    x0 = load_digits().images[0].ravel() / 16 * 2 - 1
    rng = np.random.default_rng(0)
    eps = rng.normal(0, 1, 64)
    pasos = []
    for ab in [1.0, 0.7, 0.4, 0.1, 0.01]:
        xt = (math.sqrt(ab) * x0 + math.sqrt(1 - ab) * eps).reshape(8, 8)
        fg = FigCat("", "", (0, 8), (0, 8), w=260, h=260)
        lo, hi = -1.3, 1.3
        for i in range(8):
            for j in range(8):
                v = (np.clip(xt[i, j], lo, hi) - lo) / (hi - lo)
                fg.rect(j, j + 1, 7 - i, 8 - i, color=NEGRO, op=float(1 - v))
        corr = np.corrcoef(xt.ravel(), x0)[0, 1]
        pasos.append((f"ᾱ = {ab}".replace(".", ","), fg,
                      "x_t = √ᾱ · x₀ + √(1 − ᾱ) · ruido. Correlación con el dígito original: " + f"{corr:.2f}".replace(".", ",") + "."))
    return F("El proceso de difusión hacia adelante: un dígito se convierte en ruido", pasos)


# =============================================================================
# MÓDULO 15
# =============================================================================
def ia_rag():
    body = (
        _box(15, 30, 150, 60, ["Documentos", "propios"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _arr(167, 60, 213, 60)
        + _box(215, 30, 150, 60, ["Fragmentos", "+ embeddings"], "#dbeafe", "#2563eb", "#1e3a8a", 13)
        + _arr(367, 60, 413, 60)
        + _box(415, 30, 150, 60, ["Índice", "vectorial"], "#e0e7ff", "#4f46e5", "#3730a3", 13)
        + _t(290, 115, "1. Indexar (una vez)", 13, "#1d4ed8", True)
        + _box(15, 160, 150, 60, ["Pregunta", "del usuario"], "#fef3c7", "#f59e0b", "#92400e", 13)
        + _arr(167, 190, 413, 190)
        + _t(290, 212, "2. Recuperar los k fragmentos más cercanos", 12, "#4338ca", True)
        + _arr(490, 92, 490, 158, "#4f46e5")
        + _box(415, 160, 150, 60, ["Pregunta +", "fragmentos"], "#e0e7ff", "#4f46e5", "#3730a3", 13)
        + _arr(567, 190, 593, 190)
        + _box(595, 155, 95, 70, ["LLM"], "#dcfce7", "#16a34a", "#14532d", 16)
        + _arr(642, 227, 642, 262)
        + _box(470, 264, 220, 50, ["Respuesta con citas", "«según el fragmento 3…»"], "#dcfce7", "#16a34a", "#14532d", 12)
        + _t(330, 295, "3. Generar con base en las fuentes", 13, "#15803d", True)
    )
    return _svgfig("Generación aumentada por recuperación (RAG)", _svg(700, 325, body),
                   "El modelo no responde de memoria: primero se recuperan los fragmentos de los documentos propios más parecidos a la pregunta y se le entregan como contexto.")


def ia_agente():
    body = (
        _box(260, 20, 180, 56, ["Objetivo", "«concilia las facturas»"], "#f3f4f6", "#6b7280", "#111827", 13)
        + _arr(350, 78, 350, 108)
        + _box(260, 110, 180, 60, ["LLM decide", "el siguiente paso"], "#dbeafe", "#2563eb", "#1e3a8a", 14)
        + _arr(442, 140, 518, 140)
        + _box(520, 105, 160, 70, ["Herramienta", "base de datos, Python,", "buscador, correo"], "#fef3c7", "#f59e0b", "#92400e", 12)
        + '<path d="M 600 177 L 600 240 L 350 240 L 350 174" fill="none" stroke="#111827" stroke-width="2" marker-end="url(#ah)"/>'
        + _t(475, 260, "resultado de la herramienta", 12, "#374151", True)
        + _arr(258, 140, 182, 140)
        + _box(20, 105, 160, 70, ["Respuesta final", "o pedir confirmación", "a una persona"], "#dcfce7", "#16a34a", "#14532d", 12)
        + _t(130, 220, "acciones sensibles:", 12, "#991b1b", True) + _t(130, 236, "aprobación humana", 12, "#991b1b", True)
    )
    return _svgfig("El ciclo de un agente con herramientas", _svg(700, 275, body),
                   "El modelo elige una herramienta, recibe su resultado y decide el siguiente paso, hasta terminar. Las acciones irreversibles deben pasar por una persona.")


# =============================================================================
# MÓDULO 16
# =============================================================================
def ia_umbral_grupos():
    from statistics import NormalDist
    x = np.linspace(-0.05, 1.05, 300)
    def dens(m, s):
        return np.array([NormalDist(m, s).pdf(v) for v in x])
    fg = Fig("Probabilidad de pago estimada por el modelo", "Densidad", (-0.05, 1.05), (0, 3.6))
    fg.line(x, dens(0.72, 0.14), "Grupo A", color=AZUL, at=170, dx=6, dy=-10)
    fg.line(x, dens(0.63, 0.15), "Grupo B", color=NARANJA, at=120, dx=-6, dy=-10, align="right")
    fg.seg(0.7, 0, 0.7, 3.5, color=NEGRO).txt(0.7, 3.45, "umbral 0,7: se aprueba a la derecha", dx=6, align="left", bold=True)
    pa = 1 - NormalDist(0.72, 0.14).cdf(0.7)
    pb = 1 - NormalDist(0.63, 0.15).cdf(0.7)
    fg.txt(0.0, 3.2, f"Aprobados A: {pa:.0%}", color=AZUL, bold=True, align="left")
    fg.txt(0.0, 2.95, f"Aprobados B: {pb:.0%}", color="#b45309", bold=True, align="left")
    fg.txt(0.0, 2.7, f"Razón B/A: {pb / pa:.2f}".replace(".", ","), color=ROJO, bold=True, align="left")
    return F("Un mismo umbral, tasas de aprobación distintas", [("", fg,
             "Distribuciones ilustrativas. Si el modelo asigna puntajes más bajos en promedio a un grupo, un mismo umbral aprueba a proporciones muy distintas. La regla del 80% marca esa diferencia como señal de alerta.")])


def ia_piramide_riesgo():
    niveles = [("Inaceptable: prohibidos", "#dc2626", "#fee2e2", 120), ("Alto riesgo: requisitos estrictos", "#ea580c", "#ffedd5", 230),
               ("Riesgo limitado: transparencia", "#ca8a04", "#fef9c3", 340), ("Riesgo mínimo: sin obligaciones específicas", "#16a34a", "#dcfce7", 450)]
    body = ""
    for k, (t, st, fill, w) in enumerate(niveles):
        y = 30 + k * 62
        wt = w + 110
        x1, x2 = 350 - (wt - 110) / 2, 350 + (wt - 110) / 2
        xb1, xb2 = 350 - (wt) / 2, 350 + (wt) / 2
        body += f'<polygon points="{x1},{y} {x2},{y} {xb2},{y + 56} {xb1},{y + 56}" fill="{fill}" stroke="{st}" stroke-width="2"/>'
        body += _t(350, y + 34, t, 14, st, True)
    body += _t(350, 300, "Reglamento (UE) 2024/1689 · alto riesgo aplazado a dic. 2027 y ago. 2028 (Digital Omnibus)", 12, "#374151")
    return _svgfig("Los niveles de riesgo del Reglamento europeo de IA", _svg(700, 315, body),
                   "Cuanto mayor es el riesgo para la salud, la seguridad o los derechos de las personas, más exigentes son las obligaciones.")


FIGURAS_IA = {k: v for k, v in dict(globals()).items()
              if k.startswith("ia_") and callable(v) and getattr(v, "__module__", "") == __name__}
FIGURAS.update(FIGURAS_IA)
