"""Laboratorios interactivos del curso de Estadística Aplicada (numpy + scipy + altair)."""
import math

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st
from scipy import stats

from simuladores import SIMULADORES, _chart, _lines, _bars, _insight, AZUL, ROJO, VERDE, NARANJA, GRIS, MORADO


def _co(v, d=2):
    return f"{v:,.{d}f}".replace(",", "|").replace(".", ",").replace("|", ".")


def _histo(values, title, bins, color=AZUL, extent=None):
    df = pd.DataFrame({"v": values})
    b = alt.Bin(maxbins=bins, extent=list(extent)) if extent else alt.Bin(maxbins=bins)
    return alt.Chart(df).mark_bar(color=color, opacity=0.8).encode(
        x=alt.X("v:Q", bin=b, title=title), y=alt.Y("count()", title="Frecuencia"))


def _rule(x, color=ROJO, w=3, dash=None):
    m = alt.Chart(pd.DataFrame({"x": [x]})).mark_rule(color=color, strokeWidth=w, strokeDash=dash or [1, 0])
    return m.encode(x="x:Q")


_POB = {
    "Ingresos (asimétrica)": lambda r, n: r.lognormal(np.log(1.6), 0.6, n),
    "Estaturas (normal)": lambda r, n: r.normal(165, 8, n),
    "Tiempos de espera (exponencial)": lambda r, n: r.exponential(10, n),
    "Mezcla de dos grupos (bimodal)": lambda r, n: np.where(r.uniform(size=n) < 0.5, r.normal(158, 6, n), r.normal(176, 6, n)),
}


# =============================================================================
# DESCRIPTIVA
# =============================================================================
def est_histograma_lab():
    c = st.columns(3)
    tipo = c[0].selectbox("Datos", list(_POB), key="eh_t")
    n = c[1].select_slider("Número de datos (n)", [30, 100, 300, 1000, 5000], 300, key="eh_n")
    sturges = math.ceil(1 + 3.322 * math.log10(n))
    k = c[2].slider("Número de clases", 2, 80, sturges, key="eh_k")
    x = _POB[tipo](np.random.default_rng(7), n)
    edges = np.linspace(x.min(), x.max(), k + 1)
    cnt, _ = np.histogram(x, edges)
    df = pd.DataFrame({"a": edges[:-1], "b": edges[1:], "f": cnt})
    ch = alt.Chart(df).mark_rect(color=AZUL, opacity=0.8, stroke="white").encode(
        x=alt.X("a:Q", title="Valor"), x2="b:Q", y=alt.Y("f:Q", title="Frecuencia"), y2=alt.datum(0))
    _chart(ch, 300)
    m = st.columns(3)
    m[0].metric("Clases que sugiere Sturges", sturges)
    m[1].metric("Ancho de cada clase", _co((x.max() - x.min()) / k))
    iqr = np.subtract(*np.percentile(x, [75, 25]))
    m[2].metric("Clases según Freedman-Diaconis", int(np.ceil((x.max() - x.min()) / (2 * iqr / n ** (1 / 3)))))
    _insight("Mueve el número de clases: con muy pocas se borra la forma; con demasiadas aparece ruido. En la mezcla de dos grupos, pocas clases esconden los dos picos.")


def est_robustez_lab():
    base = np.array([1.4, 1.4, 1.6, 1.8, 2.0, 2.3])
    c = st.columns(2)
    v = c[0].slider("Salario del séptimo empleado (millones)", 1.0, 40.0, 2.5, 0.5, key="er_v")
    rec = c[1].slider("Recorte de la media recortada (%)", 0, 40, 15, 5, key="er_r")
    d = np.r_[base, v]
    media, mediana, trim = d.mean(), np.median(d), stats.trim_mean(d, rec / 100)
    df = pd.DataFrame({"x": d, "y": 0})
    ch = alt.Chart(df).mark_circle(size=180, color=AZUL).encode(x=alt.X("x:Q", title="Salario (millones)", scale=alt.Scale(domain=[0, max(42, v + 2)])), y=alt.Y("y:Q", axis=None))
    for val, col in [(media, ROJO), (mediana, VERDE), (trim, NARANJA)]:
        ch += _rule(val, col)
    _chart(ch, 160)
    m = st.columns(3)
    m[0].metric("Media (roja)", _co(media))
    m[1].metric("Mediana (verde)", _co(mediana))
    m[2].metric(f"Media recortada {rec}% (naranja)", _co(trim))
    _insight("Sube el salario del séptimo empleado: la media lo persigue, la mediana no se mueve. Un solo dato basta para arrastrar la media (punto de ruptura 1/n).")


def est_chebyshev_lab():
    c = st.columns(2)
    tipo = c[0].selectbox("Distribución", list(_POB), key="ec_t")
    k = c[1].slider("k (número de desviaciones estándar)", 1.0, 4.0, 2.0, 0.1, key="ec_k")
    x = _POB[tipo](np.random.default_rng(3), 20000)
    m, s = x.mean(), x.std()
    real = np.mean(np.abs(x - m) < k * s)
    ch = _histo(x, "Valor", 70, color=GRIS)
    ch += _rule(m - k * s, ROJO, 2, [6, 4]) + _rule(m + k * s, ROJO, 2, [6, 4])
    _chart(ch, 280)
    cols = st.columns(3)
    cols[0].metric(f"Dentro de μ ± {_co(k, 1)}σ (real)", f"{100 * real:.1f}%".replace(".", ","))
    cols[1].metric("Mínimo garantizado por Chebyshev", f"{100 * max(0, 1 - 1 / k ** 2):.1f}%".replace(".", ","))
    cols[2].metric("Si fuera normal", f"{100 * (2 * stats.norm.cdf(k) - 1):.1f}%".replace(".", ","))
    _insight("Chebyshev nunca falla, pero es conservador. La regla empírica (68–95–99,7) solo vale si la distribución tiene forma de campana.")


def est_correlacion_lab():
    c = st.columns(3)
    rho = c[0].slider("Correlación de la población", -1.0, 1.0, 0.6, 0.05, key="eco_r")
    n = c[1].slider("n", 10, 300, 60, key="eco_n")
    out = c[2].checkbox("Agregar un dato atípico", key="eco_o")
    rng = np.random.default_rng(11)
    x = rng.normal(0, 1, n)
    y = rho * x + math.sqrt(1 - rho ** 2) * rng.normal(0, 1, n)
    if out:
        x, y = np.r_[x, 4.5], np.r_[y, -4.5 if rho >= 0 else 4.5]
    df = pd.DataFrame({"x": x, "y": y, "tipo": ["dato"] * n + (["atípico"] if out else [])})
    ch = alt.Chart(df).mark_circle(size=60).encode(x=alt.X("x:Q", scale=alt.Scale(domain=[-5, 5])), y=alt.Y("y:Q", scale=alt.Scale(domain=[-5, 5])),
                                                   color=alt.Color("tipo:N", scale=alt.Scale(domain=["dato", "atípico"], range=[AZUL, ROJO]), legend=None))
    _chart(ch, 320)
    m = st.columns(3)
    m[0].metric("Pearson (r)", _co(np.corrcoef(x, y)[0, 1], 3))
    m[1].metric("Spearman (ρ)", _co(stats.spearmanr(x, y).statistic, 3))
    m[2].metric("R² de la recta", _co(np.corrcoef(x, y)[0, 1] ** 2, 3))
    _insight("Activa el atípico: Pearson puede caer mucho o cambiar de signo por un solo punto; Spearman, basado en rangos, resiste mucho mejor.")


# =============================================================================
# PROBABILIDAD Y DISTRIBUCIONES
# =============================================================================
def est_bayes_lab():
    c = st.columns(3)
    prev = c[0].slider("Prevalencia (%)", 0.1, 50.0, 1.0, 0.1, key="eb_p") / 100
    sens = c[1].slider("Sensibilidad (%)", 50.0, 99.9, 95.0, 0.1, key="eb_s") / 100
    esp = c[2].slider("Especificidad (%)", 50.0, 99.9, 90.0, 0.1, key="eb_e") / 100
    N = 10000
    vp, fn = N * prev * sens, N * prev * (1 - sens)
    fp, vn = N * (1 - prev) * (1 - esp), N * (1 - prev) * esp
    ppv, npv = vp / (vp + fp), vn / (vn + fn)
    _chart(_bars({"Verdaderos positivos": vp, "Falsos positivos": fp, "Falsos negativos": fn}, "Personas de cada 10.000", ",.0f"), 260)
    m = st.columns(2)
    m[0].metric("P(enfermo | positivo)", f"{100 * ppv:.1f}%".replace(".", ","))
    m[1].metric("P(sano | negativo)", f"{100 * npv:.2f}%".replace(".", ","))
    _insight("Con prevalencia de 1% la mayoría de positivos son falsos. Sube la prevalencia (población de alto riesgo) o la especificidad y mira cómo cambia el valor predictivo positivo.")


def est_binomial_lab():
    c = st.columns(3)
    n = c[0].slider("Ensayos (n)", 1, 100, 10, key="ebi_n")
    p = c[1].slider("Probabilidad de éxito (p)", 0.01, 0.99, 0.3, 0.01, key="ebi_p")
    k0 = c[2].slider("k", 0, n, min(3, n), key="ebi_k")
    k = np.arange(n + 1)
    pk = stats.binom.pmf(k, n, p)
    df = pd.DataFrame({"k": k, "p": pk, "zona": np.where(k <= k0, "P(X ≤ k)", "resto")})
    ch = alt.Chart(df).mark_bar().encode(x=alt.X("k:O", title="Número de éxitos"), y=alt.Y("p:Q", title="Probabilidad"),
                                         color=alt.Color("zona:N", scale=alt.Scale(domain=["P(X ≤ k)", "resto"], range=[AZUL, GRIS]), legend=None))
    _chart(ch, 280)
    m = st.columns(4)
    m[0].metric("P(X = k)", _co(stats.binom.pmf(k0, n, p), 4))
    m[1].metric("P(X ≤ k)", _co(stats.binom.cdf(k0, n, p), 4))
    m[2].metric("Media np", _co(n * p))
    m[3].metric("Desviación √(np(1−p))", _co(math.sqrt(n * p * (1 - p))))
    _insight("Con p = 0,5 la binomial es simétrica; con p pequeño, asimétrica a la derecha. Cuando np y n(1−p) superan 10, ya parece una normal.")


def est_normal_lab():
    c = st.columns(4)
    mu = c[0].number_input("Media μ", value=500.0, step=10.0, key="en_m")
    sd = c[1].number_input("Desviación σ", value=100.0, min_value=0.1, step=5.0, key="en_s")
    a = c[2].number_input("Desde a", value=400.0, step=10.0, key="en_a")
    b = c[3].number_input("Hasta b", value=600.0, step=10.0, key="en_b")
    if b < a:
        a, b = b, a
    x = np.linspace(mu - 4 * sd, mu + 4 * sd, 500)
    y = stats.norm.pdf(x, mu, sd)
    df = pd.DataFrame({"x": x, "y": y, "a": np.where((x >= a) & (x <= b), y, 0)})
    ch = alt.Chart(df).mark_area(color=AZUL, opacity=0.4).encode(x=alt.X("x:Q", title="Valor"), y=alt.Y("a:Q", title="Densidad"))
    ch += alt.Chart(df).mark_line(color="#111", strokeWidth=2.5).encode(x="x:Q", y="y:Q")
    _chart(ch, 280)
    pr = stats.norm.cdf(b, mu, sd) - stats.norm.cdf(a, mu, sd)
    m = st.columns(3)
    m[0].metric("P(a < X < b)", _co(pr, 4))
    m[1].metric("z de a", _co((a - mu) / sd))
    m[2].metric("z de b", _co((b - mu) / sd))
    _insight("Toda pregunta sobre una normal se resuelve estandarizando: z = (x − μ)/σ. Prueba a = μ − σ y b = μ + σ: siempre da 0,6827.")


# =============================================================================
# INFERENCIA
# =============================================================================
def est_ic_lab():
    c = st.columns(3)
    n = c[0].slider("Tamaño de muestra (n)", 5, 200, 25, key="eic_n")
    conf = c[1].selectbox("Confianza", [0.80, 0.90, 0.95, 0.99], index=2, key="eic_c")
    seed = c[2].number_input("Semilla (cambia las muestras)", 0, 999, 1, key="eic_s")
    rng = np.random.default_rng(int(seed))
    mu, sd, R = 50, 10, 100
    data = rng.normal(mu, sd, (R, n))
    m, s = data.mean(1), data.std(1, ddof=1)
    h = stats.t.ppf(1 - (1 - conf) / 2, n - 1) * s / math.sqrt(n)
    ok = (m - h <= mu) & (mu <= m + h)
    df = pd.DataFrame({"i": np.arange(R), "lo": m - h, "hi": m + h, "m": m, "ok": np.where(ok, "contiene μ", "no contiene μ")})
    col = alt.Color("ok:N", scale=alt.Scale(domain=["contiene μ", "no contiene μ"], range=[AZUL, ROJO]), legend=None)
    ch = alt.Chart(df).mark_rule(strokeWidth=2).encode(x=alt.X("lo:Q", title="Intervalo", scale=alt.Scale(domain=[35, 65])), x2="hi:Q", y=alt.Y("i:O", axis=None), color=col)
    ch += alt.Chart(df).mark_circle(size=14).encode(x="m:Q", y="i:O", color=col) + _rule(mu, "#111", 2, [6, 4])
    _chart(ch, 420)
    k = st.columns(2)
    k[0].metric("Intervalos que contienen μ", f"{ok.sum()} de {R}")
    k[1].metric("Ancho promedio", _co((2 * h).mean()))
    _insight("Cada línea es un intervalo calculado con una muestra distinta. Cerca de la proporción elegida contiene a μ; cambia la semilla y lo verás. Subir la confianza ensancha los intervalos; subir n los angosta.")


def est_tamano_lab():
    c = st.columns(4)
    tipo = c[0].selectbox("Estimar", ["Proporción", "Media"], key="et_t")
    E = c[1].number_input("Margen de error E" + (" (puntos %)" if tipo == "Proporción" else " (unidades)"), value=3.0 if tipo == "Proporción" else 5.0, min_value=0.1, key="et_e")
    conf = c[2].selectbox("Confianza", [0.90, 0.95, 0.99], index=1, key="et_c")
    if tipo == "Proporción":
        p = c[3].slider("p esperada", 0.05, 0.95, 0.5, 0.05, key="et_p")
        var, e = p * (1 - p), E / 100
    else:
        sig = c[3].number_input("σ estimada", value=40.0, min_value=0.1, key="et_s")
        var, e = sig ** 2, E
    z = stats.norm.ppf(1 - (1 - conf) / 2)
    n0 = math.ceil(z * z * var / e ** 2)
    d = st.columns(3)
    N = d[0].number_input("Tamaño de la población N (0 = muy grande)", 0, 10_000_000, 0, key="et_N")
    nr = d[1].slider("No respuesta esperada (%)", 0, 50, 10, key="et_nr")
    deff = d[2].slider("Efecto de diseño", 1.0, 4.0, 1.0, 0.1, key="et_d")
    n1 = n0 if N == 0 else math.ceil(n0 / (1 + (n0 - 1) / N))
    nf = math.ceil(n1 * deff / (1 - nr / 100))
    m = st.columns(3)
    m[0].metric("n básico", f"{n0:,}".replace(",", "."))
    m[1].metric("Con población finita", f"{n1:,}".replace(",", "."))
    m[2].metric("A encuestar (deff y no respuesta)", f"{nf:,}".replace(",", "."))
    _insight("El tamaño de muestra depende del margen de error al cuadrado: reducir E a la mitad cuadruplica n. Con poblaciones pequeñas la corrección finita ahorra mucho; el efecto de diseño y la no respuesta encarecen.")


def est_potencia_lab():
    c = st.columns(3)
    d = c[0].slider("Tamaño del efecto (d de Cohen)", 0.05, 1.5, 0.5, 0.05, key="ep_d")
    n = c[1].slider("n por grupo", 5, 300, 30, key="ep_n")
    alpha = c[2].selectbox("α", [0.01, 0.05, 0.10], index=1, key="ep_a")
    gl = 2 * n - 2
    nc = d * math.sqrt(n / 2)
    tc = stats.t.ppf(1 - alpha / 2, gl)
    with np.errstate(all="ignore"):
        pw = float(1 - stats.nct.cdf(tc, gl, nc) + stats.nct.cdf(-tc, gl, nc))
    if not np.isfinite(pw):
        pw = float(1 - stats.norm.cdf(tc - nc))
    x = np.linspace(-4, max(6, nc + 4), 500)
    try:
        with np.errstate(all="ignore"):
            f1 = stats.nct.pdf(x, gl, nc)
        if not np.all(np.isfinite(f1)):
            raise OverflowError
    except (OverflowError, FloatingPointError):
        f1 = stats.t.pdf(x - nc, gl)          # aproximación para efectos muy grandes
    df = pd.concat([pd.DataFrame({"x": x, "y": stats.t.pdf(x, gl), "curva": "H₀: sin efecto"}),
                    pd.DataFrame({"x": x, "y": f1, "curva": "H₁: efecto real"})])
    sh = pd.DataFrame({"x": x, "y": np.where(x > tc, f1, 0)})
    ch = alt.Chart(sh).mark_area(color=VERDE, opacity=0.35).encode(x="x:Q", y="y:Q")
    ch += _lines(df, "x", "y", xt="Estadístico t", yt="Densidad", colors={"H₀: sin efecto": "#111", "H₁: efecto real": AZUL}) + _rule(tc, ROJO, 2, [6, 4])
    _chart(ch, 290)
    from statsmodels.stats.power import TTestIndPower
    n80 = math.ceil(TTestIndPower().solve_power(effect_size=d, alpha=alpha, power=0.8))
    m = st.columns(3)
    m[0].metric("Potencia (área verde)", f"{100 * pw:.1f}%".replace(".", ","))
    m[1].metric("β (error tipo II)", f"{100 * (1 - pw):.1f}%".replace(".", ","))
    m[2].metric("n por grupo para 80%", n80)
    _insight("Aumentar n separa las curvas y sube la potencia. Con efectos pequeños (d = 0,2) se necesitan cientos de personas por grupo para tener una probabilidad razonable de detectarlos.")


def est_welch_lab():
    c = st.columns(3)
    r = c[0].slider("Razón de desviaciones σ₁/σ₂", 0.25, 4.0, 3.0, 0.25, key="ew_r")
    n1 = c[1].slider("n₁", 5, 100, 10, key="ew_n1")
    n2 = c[2].slider("n₂", 5, 100, 40, key="ew_n2")
    rng = np.random.default_rng(5)
    R = 4000
    a = rng.normal(0, r, (R, n1))
    b = rng.normal(0, 1, (R, n2))
    p_c = stats.ttest_ind(a, b, axis=1, equal_var=True).pvalue
    p_w = stats.ttest_ind(a, b, axis=1, equal_var=False).pvalue
    res = {"t clásica (varianza combinada)": 100 * np.mean(p_c < 0.05), "t de Welch": 100 * np.mean(p_w < 0.05)}
    ch = _bars(res, "% de rechazos con H₀ cierta", ".1f") + alt.Chart(pd.DataFrame({"y": [5]})).mark_rule(color=ROJO, strokeDash=[6, 4], strokeWidth=2).encode(y="y:Q")
    _chart(ch, 260)
    m = st.columns(2)
    m[0].metric("Error tipo I real, t clásica", f"{res['t clásica (varianza combinada)']:.1f}%".replace(".", ","), "nominal 5%", delta_color="off")
    m[1].metric("Error tipo I real, Welch", f"{res['t de Welch']:.1f}%".replace(".", ","), "nominal 5%", delta_color="off")
    _insight("Las medias son iguales (H₀ cierta). Si el grupo pequeño tiene la varianza grande, la t clásica rechaza mucho más que el 5% prometido; Welch se mantiene cerca. Invierte la razón y la clásica se vuelve demasiado conservadora.")


def est_anova_lab():
    c = st.columns(4)
    mus = [c[i].slider(f"Media grupo {i + 1}", 0.0, 10.0, v, 0.5, key=f"ea_m{i}") for i, v in enumerate([5.0, 5.5, 6.0])]
    sd = c[3].slider("Desviación dentro de los grupos", 0.5, 5.0, 2.0, 0.25, key="ea_s")
    n = st.slider("n por grupo", 5, 100, 20, key="ea_n")
    rng = np.random.default_rng(9)
    g = [rng.normal(m, sd, n) for m in mus]
    df = pd.DataFrame({"grupo": np.repeat(["G1", "G2", "G3"], n), "y": np.concatenate(g)})
    ch = alt.Chart(df).mark_circle(size=40, opacity=0.6).encode(x=alt.X("grupo:N", title=None, axis=alt.Axis(labelAngle=0)), xOffset="jit:Q", y=alt.Y("y:Q", title="Respuesta"), color=alt.Color("grupo:N", legend=None)).transform_calculate(jit="random()")
    ch += alt.Chart(df).mark_tick(color="#111", thickness=4, size=60).encode(x="grupo:N", y="mean(y):Q")
    _chart(ch, 300)
    F, p = stats.f_oneway(*g)
    allv = np.concatenate(g)
    eta = sum(n * (x.mean() - allv.mean()) ** 2 for x in g) / ((allv - allv.mean()) ** 2).sum()
    m = st.columns(3)
    m[0].metric("F", _co(F))
    m[1].metric("Valor p", f"{p:.4f}".replace(".", ","))
    m[2].metric("η²", _co(eta, 3))
    _insight("F compara la variación entre las medias (marcas negras) con la variación dentro de los grupos. Separa las medias o reduce la dispersión interna y F crece.")


def est_influencia_lab():
    rng = np.random.default_rng(14)
    x = rng.uniform(2, 8, 25)
    y = 1 + 0.8 * x + rng.normal(0, 0.8, 25)
    c = st.columns(2)
    px = c[0].slider("x del punto nuevo", 0.0, 20.0, 15.0, 0.5, key="ei_x")
    py = c[1].slider("y del punto nuevo", -5.0, 20.0, 2.0, 0.5, key="ei_y")
    X, Y = np.r_[x, px], np.r_[y, py]
    b1, b0 = np.polyfit(x, y, 1)
    c1, c0 = np.polyfit(X, Y, 1)
    import statsmodels.api as sm
    inf = sm.OLS(Y, sm.add_constant(X)).fit().get_influence()
    cook, lev = inf.cooks_distance[0][-1], inf.hat_matrix_diag[-1]
    g = np.linspace(0, 20, 50)
    lines = pd.concat([pd.DataFrame({"x": g, "y": b0 + b1 * g, "serie": "Sin el punto"}), pd.DataFrame({"x": g, "y": c0 + c1 * g, "serie": "Con el punto"})])
    ch = _lines(lines, "x", "y", colors={"Sin el punto": GRIS, "Con el punto": ROJO}, dash=["Sin el punto"])
    ch += alt.Chart(pd.DataFrame({"x": x, "y": y})).mark_circle(size=60, color=AZUL).encode(x="x:Q", y="y:Q")
    ch += alt.Chart(pd.DataFrame({"x": [px], "y": [py]})).mark_circle(size=200, color=ROJO).encode(x="x:Q", y="y:Q")
    _chart(ch, 320)
    m = st.columns(4)
    m[0].metric("Pendiente sin el punto", _co(b1, 3))
    m[1].metric("Pendiente con el punto", _co(c1, 3))
    m[2].metric("Palanca hᵢᵢ", _co(lev, 3), f"umbral {_co(4 / 26, 3)}", delta_color="off")
    m[3].metric("Distancia de Cook", _co(cook, 2), f"umbral {_co(4 / 26, 2)}", delta_color="off")
    _insight("Un punto con x lejana (mucha palanca) y que no sigue el patrón puede voltear la recta. Mueve el punto rojo hacia la recta: aunque tenga mucha palanca, deja de ser influyente.")


# =============================================================================
# MUESTREO Y MÉTODOS MODERNOS
# =============================================================================
def _ciudad():
    rng = np.random.default_rng(2027)
    est = rng.choice([0, 1, 2], size=20000, p=[0.6, 0.3, 0.1])
    med, disp = np.array([1.3, 3.0, 8.0]), np.array([0.5, 0.5, 0.7])
    return est, np.exp(np.log(med[est]) + rng.normal(0, disp[est]))


def est_estratos_lab():
    est, y = _ciudad()
    c = st.columns(2)
    n = c[0].slider("Tamaño de muestra total", 60, 1500, 300, 30, key="ees_n")
    asig = c[1].radio("Asignación en el estratificado", ["Proporcional", "Neyman"], horizontal=True, key="ees_a")
    Nh = np.bincount(est)
    Sh = np.array([y[est == h].std() for h in range(3)])
    W = Nh / Nh.sum()
    nh = np.maximum(2, np.round(n * (W if asig == "Proporcional" else Nh * Sh / (Nh * Sh).sum())).astype(int))
    rng = np.random.default_rng(1)
    R = 1500
    mas = np.array([y[rng.choice(y.size, n, replace=False)].mean() for _ in range(R)])
    idx = [np.flatnonzero(est == h) for h in range(3)]
    st_ = np.array([sum(W[h] * y[rng.choice(idx[h], nh[h], replace=False)].mean() for h in range(3)) for _ in range(R)])
    df = pd.concat([pd.DataFrame({"v": mas, "d": "MAS"}), pd.DataFrame({"v": st_, "d": f"Estratificado ({asig.lower()})"})])
    ch = alt.Chart(df).mark_area(opacity=0.45, interpolate="step").encode(
        x=alt.X("v:Q", bin=alt.Bin(maxbins=60), title="Media estimada del ingreso (millones)"), y=alt.Y("count()", stack=None, title="Frecuencia"),
        color=alt.Color("d:N", scale=alt.Scale(range=[GRIS, VERDE]), title=None)) + _rule(y.mean(), "#111", 2, [6, 4])
    _chart(ch, 280)
    m = st.columns(3)
    m[0].metric("Muestra por estrato (bajo, medio, alto)", " / ".join(map(str, nh)))
    m[1].metric("Error estándar MAS", _co(mas.std(), 3))
    m[2].metric("Error estándar estratificado", _co(st_.std(), 3), f"deff {_co(st_.var() / mas.var(), 2)}", delta_color="off")
    _insight("Estratificar elimina la variación entre estratos. Con Neyman la muestra se concentra en el estrato alto, el más disperso, y la precisión mejora aún más con el mismo n.")


def est_deff_lab():
    c = st.columns(3)
    rho = c[0].slider("Correlación intraclase ρ", 0.0, 0.5, 0.1, 0.01, key="ed_r")
    m = c[1].slider("Personas por conglomerado (m)", 1, 50, 10, key="ed_m")
    n = c[2].slider("Muestra total (n)", 100, 5000, 1000, 100, key="ed_n")
    deff = 1 + (m - 1) * rho
    mm = np.arange(1, 51)
    df = pd.DataFrame({"x": mm, "y": 1 + (mm - 1) * rho, "serie": "deff"})
    ch = _lines(df, "x", "y", xt="Personas por conglomerado", yt="Efecto de diseño", colors={"deff": AZUL})
    ch += alt.Chart(pd.DataFrame({"x": [m], "y": [deff]})).mark_circle(size=200, color=ROJO).encode(x="x:Q", y="y:Q")
    _chart(ch, 260)
    k = st.columns(3)
    k[0].metric("Efecto de diseño", _co(deff))
    k[1].metric("Tamaño efectivo n/deff", f"{int(n / deff):,}".replace(",", "."))
    k[2].metric("Margen de error de una proporción (95%)", f"±{100 * 1.96 * math.sqrt(0.25 * deff / n):.1f} p.p.".replace(".", ","))
    _insight("Encuestar a muchas personas por conglomerado abarata el campo, pero si se parecen entre sí (ρ alto) cada persona adicional aporta poca información nueva.")


def est_bootstrap_lab():
    c = st.columns(3)
    tipo = c[0].selectbox("Población", list(_POB), key="ebo_t")
    n = c[1].slider("Tamaño de la muestra", 10, 300, 40, key="ebo_n")
    est = c[2].selectbox("Estadístico", ["Mediana", "Media", "Desviación estándar", "Percentil 90"], key="ebo_e")
    f = {"Mediana": np.median, "Media": np.mean, "Desviación estándar": lambda a, axis=None: np.std(a, axis=axis, ddof=1),
         "Percentil 90": lambda a, axis=None: np.percentile(a, 90, axis=axis)}[est]
    rng = np.random.default_rng(4)
    x = _POB[tipo](rng, n)
    B = 3000
    reps = f(rng.choice(x, (B, n), replace=True), axis=1)
    lo, hi = np.percentile(reps, [2.5, 97.5])
    ch = _histo(reps, f"{est} de cada remuestra", 50) + _rule(f(x), "#111", 2) + _rule(lo, ROJO, 2, [6, 4]) + _rule(hi, ROJO, 2, [6, 4])
    _chart(ch, 280)
    m = st.columns(3)
    m[0].metric(f"{est} de la muestra", _co(f(x)))
    m[1].metric("Error estándar bootstrap", _co(reps.std(ddof=1)))
    m[2].metric("IC 95% percentil", f"({_co(lo)}; {_co(hi)})")
    _insight("Cada barra resume 3.000 remuestras con reposición de la misma muestra. Con n pequeño y estadísticos de los extremos (percentil 90) la distribución bootstrap es irregular: ahí el método es menos confiable.")


def est_beta_lab():
    c = st.columns(4)
    a = c[0].number_input("a priori: a", 0.5, 200.0, 2.0, 0.5, key="ebe_a")
    b = c[1].number_input("a priori: b", 0.5, 2000.0, 38.0, 1.0, key="ebe_b")
    n = c[2].number_input("Visitas (n)", 1, 100000, 200, key="ebe_n")
    k = c[3].number_input("Conversiones (k)", 0, 100000, 18, key="ebe_k")
    k = min(k, n)
    th = np.linspace(0.0005, 0.9995, 2000)
    post = stats.beta(a + k, b + n - k)
    hi_x = float(min(1, max(post.ppf(0.9999), stats.beta(a, b).ppf(0.99)) * 1.1))
    th = th[th <= hi_x]
    df = pd.concat([pd.DataFrame({"x": th, "y": stats.beta.pdf(th, a, b), "serie": "A priori"}),
                    pd.DataFrame({"x": th, "y": post.pdf(th), "serie": "Posterior"})])
    ch = _lines(df, "x", "y", xt="Tasa de conversión θ", yt="Densidad", colors={"A priori": GRIS, "Posterior": ROJO})
    _chart(ch, 280)
    lo, hi = post.ppf([0.025, 0.975])
    m = st.columns(3)
    m[0].metric("Media posterior", f"{100 * post.mean():.2f}%".replace(".", ","))
    m[1].metric("Intervalo de credibilidad 95%", f"{100 * lo:.1f}% – {100 * hi:.1f}%".replace(".", ","))
    m[2].metric("Proporción observada k/n", f"{100 * k / n:.2f}%".replace(".", ","))
    _insight("Con pocos datos la a priori pesa mucho; multiplica n y k por 10 y la posterior se concentra alrededor de los datos. Una a priori Beta(1, 1) es uniforme: no favorece ningún valor.")


SIMULADORES.update({
    "est_histograma_lab": est_histograma_lab, "est_robustez_lab": est_robustez_lab, "est_chebyshev_lab": est_chebyshev_lab,
    "est_correlacion_lab": est_correlacion_lab, "est_bayes_lab": est_bayes_lab, "est_binomial_lab": est_binomial_lab,
    "est_normal_lab": est_normal_lab, "est_ic_lab": est_ic_lab, "est_tamano_lab": est_tamano_lab,
    "est_potencia_lab": est_potencia_lab, "est_welch_lab": est_welch_lab, "est_anova_lab": est_anova_lab,
    "est_influencia_lab": est_influencia_lab, "est_estratos_lab": est_estratos_lab, "est_deff_lab": est_deff_lab,
    "est_bootstrap_lab": est_bootstrap_lab, "est_beta_lab": est_beta_lab,
})
