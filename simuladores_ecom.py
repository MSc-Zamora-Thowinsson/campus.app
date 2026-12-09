"""Laboratorios interactivos del curso de Econometría (numpy + altair)."""
import math

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from simuladores import SIMULADORES, _chart, _lines, _points, _bars, _insight, AZUL, ROJO, VERDE, NARANJA, GRIS, MORADO


def _ols(X, y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    return b


def _hist(values, title, true=None, color=AZUL, bins=40, extra=None):
    df = pd.DataFrame({"v": values})
    c = alt.Chart(df).mark_bar(color=color, opacity=0.75).encode(
        x=alt.X("v:Q", bin=alt.Bin(maxbins=bins), title=title), y=alt.Y("count()", title="Frecuencia"))
    if true is not None:
        c += alt.Chart(pd.DataFrame({"x": [true]})).mark_rule(color=ROJO, strokeWidth=3).encode(x="x:Q")
    if extra is not None:
        c += extra
    return c


# =============================================================================
# BÁSICO
# =============================================================================
def tcl():
    c = st.columns(3)
    pobl = c[0].selectbox("Población", ["Exponencial (muy asimétrica)", "Uniforme", "Bernoulli (p = 0,2)"], key="tcl_p")
    n = c[1].slider("Tamaño de cada muestra (n)", 1, 200, 5, key="tcl_n")
    reps = c[2].slider("Número de muestras", 200, 5000, 2000, 200, key="tcl_r")
    rng = np.random.default_rng(0)
    if pobl.startswith("Exp"):
        data, mu, sd = rng.exponential(1, (reps, n)), 1.0, 1.0
    elif pobl.startswith("Uni"):
        data, mu, sd = rng.uniform(0, 1, (reps, n)), 0.5, math.sqrt(1 / 12)
    else:
        data, mu, sd = (rng.uniform(size=(reps, n)) < 0.2).astype(float), 0.2, math.sqrt(0.16)
    means = data.mean(1)
    _chart(_hist(means, "Media muestral", true=mu), 300)
    m = st.columns(3)
    m[0].metric("Promedio de las medias", f"{means.mean():.3f}", f"μ = {mu}")
    m[1].metric("Desviación de las medias", f"{means.std():.3f}", f"σ/√n = {sd / math.sqrt(n):.3f}", delta_color="off")
    m[2].metric("Asimetría", f"{((means - means.mean()) ** 3).mean() / means.std() ** 3:.2f}")
    _insight("Con n = 1 ves la forma de la población. Sube n: aunque la población sea muy asimétrica, la distribución de la media se vuelve normal (TCL) y se concentra en μ (LGN).")


def mco_manual():
    rng = np.random.default_rng(3)
    x = np.sort(rng.uniform(8, 18, 14))
    y = -0.9 + 0.54 * x + rng.normal(0, 1.3, x.size)
    X = np.column_stack([np.ones(x.size), x])
    b = _ols(X, y)
    c = st.columns(2)
    b0 = c[0].slider("Intercepto (b₀)", -6.0, 6.0, 0.0, 0.1, key="mm_b0")
    b1 = c[1].slider("Pendiente (b₁)", -0.5, 1.5, 0.3, 0.01, key="mm_b1")
    src_tu = float(((y - b0 - b1 * x) ** 2).sum())
    src_mco = float(((y - X @ b) ** 2).sum())
    xs = np.linspace(7.5, 18.5, 50)
    df = pd.concat([pd.DataFrame({"x": xs, "y": b0 + b1 * xs, "serie": "Tu recta"})])
    mostrar = st.checkbox("Mostrar la recta MCO", key="mm_show")
    if mostrar:
        df = pd.concat([df, pd.DataFrame({"x": xs, "y": b[0] + b[1] * xs, "serie": "Recta MCO"})])
    ch = _lines(df, "x", "y", xt="x", yt="y", colors={"Tu recta": NARANJA, "Recta MCO": ROJO})
    res = pd.DataFrame({"x": np.repeat(x, 2), "y": np.ravel(np.column_stack([y, b0 + b1 * x])), "g": np.repeat(range(x.size), 2)})
    ch += alt.Chart(res).mark_line(color=GRIS, strokeDash=[3, 3]).encode(x="x:Q", y="y:Q", detail="g:N")
    ch += alt.Chart(pd.DataFrame({"x": x, "y": y})).mark_circle(size=70, color=AZUL).encode(x="x:Q", y="y:Q")
    _chart(ch)
    m = st.columns(3)
    m[0].metric("Tu suma de residuos al cuadrado", f"{src_tu:,.2f}")
    m[1].metric("SRC mínima (MCO)", f"{src_mco:,.2f}")
    m[2].metric("Distancia al óptimo", f"{src_tu - src_mco:,.2f}", delta_color="off")
    if src_tu - src_mco < 0.5:
        st.success(f"¡Casi perfecto! MCO: b₀ = {b[0]:.2f}, b₁ = {b[1]:.2f}.")
    _insight("Ajusta a mano hasta minimizar la suma de residuos al cuadrado (las líneas punteadas son los residuos). Luego compara con la recta MCO.")


def montecarlo_mco():
    c = st.columns(3)
    n = c[0].slider("Tamaño de muestra n", 10, 500, 30, 10, key="mc_n")
    sig = c[1].slider("Desviación del error σ", 0.5, 5.0, 2.0, 0.5, key="mc_s")
    sx = c[2].slider("Dispersión de x", 0.5, 5.0, 2.0, 0.5, key="mc_x")
    rng = np.random.default_rng(1)
    R = 1000
    x = rng.normal(10, sx, (R, n))
    y = 1 + 0.5 * x + rng.normal(0, sig, (R, n))
    xc = x - x.mean(1, keepdims=True)
    b1 = (xc * (y - y.mean(1, keepdims=True))).sum(1) / (xc ** 2).sum(1)
    _chart(_hist(b1, "β̂₁ en 1.000 muestras", true=0.5), 300)
    m = st.columns(3)
    m[0].metric("Promedio de β̂₁", f"{b1.mean():.4f}", "verdadero 0,5", delta_color="off")
    m[1].metric("Desviación de β̂₁", f"{b1.std():.4f}")
    m[2].metric("Teórica σ/(sₓ·√n)", f"{sig / (sx * math.sqrt(n)):.4f}")
    _insight("El histograma está centrado en 0,5: MCO es insesgado. Su dispersión baja con más n, menos ruido σ y más variación de x, como dice Var(β̂₁) = σ²/STCₓ.")


def sesgo_omitido():
    c = st.columns(3)
    b2 = c[0].slider("Efecto de la variable omitida (β₂)", -1.0, 1.0, 0.5, 0.1, key="so_b2")
    rho = c[1].slider("Correlación entre x₁ y x₂", -0.9, 0.9, 0.6, 0.1, key="so_r")
    n = c[2].slider("Tamaño de muestra", 50, 2000, 300, 50, key="so_n")
    rng = np.random.default_rng(2)
    R = 600
    x1 = rng.normal(size=(R, n))
    x2 = rho * x1 + math.sqrt(1 - rho ** 2) * rng.normal(size=(R, n))
    y = 1 + 1.0 * x1 + b2 * x2 + rng.normal(size=(R, n))
    xc = x1 - x1.mean(1, keepdims=True)
    corto = (xc * (y - y.mean(1, keepdims=True))).sum(1) / (xc ** 2).sum(1)
    largo = []
    for i in range(R):
        X = np.column_stack([np.ones(n), x1[i], x2[i]])
        largo.append(_ols(X, y[i])[1])
    df = pd.DataFrame({"v": np.concatenate([corto, largo]), "modelo": ["Omitiendo x₂"] * R + ["Incluyendo x₂"] * R})
    ch = alt.Chart(df).mark_bar(opacity=0.55).encode(x=alt.X("v:Q", bin=alt.Bin(maxbins=50), title="Estimación de β₁"),
                                                    y=alt.Y("count()", stack=None, title="Frecuencia"),
                                                    color=alt.Color("modelo:N", scale=alt.Scale(domain=["Omitiendo x₂", "Incluyendo x₂"], range=[ROJO, AZUL])))
    ch += alt.Chart(pd.DataFrame({"x": [1.0]})).mark_rule(color="#111", strokeWidth=3).encode(x="x:Q")
    _chart(ch, 300)
    m = st.columns(3)
    m[0].metric("β₁ verdadero", "1,00")
    m[1].metric("Promedio omitiendo x₂", f"{np.mean(corto):.3f}", f"sesgo {np.mean(corto) - 1:+.3f}", delta_color="off")
    m[2].metric("Sesgo teórico β₂·δ₁", f"{b2 * rho:+.3f}")
    _insight("Pon la correlación en 0 o β₂ en 0: el sesgo desaparece. Cambia sus signos y verifica la tabla de dirección del sesgo. Más datos no corrigen el sesgo.")


def multicolinealidad():
    c = st.columns(2)
    rho = c[0].slider("Correlación entre x₁ y x₂", 0.0, 0.99, 0.5, 0.01, key="mc2_r")
    n = c[1].slider("Tamaño de muestra", 30, 1000, 100, 10, key="mc2_n")
    rng = np.random.default_rng(4)
    R = 500
    est = []
    for _ in range(R):
        x1 = rng.normal(size=n)
        x2 = rho * x1 + math.sqrt(1 - rho ** 2) * rng.normal(size=n)
        y = 1 + 1.0 * x1 + 1.0 * x2 + rng.normal(size=n)
        est.append(_ols(np.column_stack([np.ones(n), x1, x2]), y)[1])
    est = np.array(est)
    _chart(_hist(est, "β̂₁ en 500 muestras", true=1.0, color=MORADO), 280)
    vif = 1 / (1 - rho ** 2)
    m = st.columns(3)
    m[0].metric("VIF", f"{vif:.2f}")
    m[1].metric("Desviación de β̂₁", f"{est.std():.3f}")
    m[2].metric("Promedio de β̂₁", f"{est.mean():.3f}", "sigue insesgado", delta_color="off")
    _insight("Sube la correlación a 0,95 o más: el histograma se ensancha mucho (más imprecisión), pero sigue centrado en 1. La multicolinealidad no sesga, solo resta precisión.")


def prueba_t_lab():
    c = st.columns(4)
    t = c[0].slider("Estadístico t observado", -5.0, 5.0, 2.1, 0.05, key="pt_t")
    gl = c[1].slider("Grados de libertad", 2, 200, 30, key="pt_gl")
    alpha = c[2].selectbox("Nivel α", [0.10, 0.05, 0.01], index=1, key="pt_a")
    tipo = c[3].selectbox("Alternativa", ["Dos colas", "Cola derecha", "Cola izquierda"], key="pt_tipo")
    from figuras_ecom import t_pdf
    xg = np.linspace(-400, 400, 400001)               # rejilla amplia: colas pesadas con pocos g.l.
    cg = np.cumsum(t_pdf(xg, gl))
    cg = cg / cg[-1]
    cdf_at = lambda v: float(np.interp(v, xg, cg))
    crit = lambda p: float(np.interp(p, cg, xg))
    x = np.linspace(-6, 6, 1200)
    pdf = t_pdf(x, gl)
    if tipo == "Dos colas":
        c_hi = crit(1 - alpha / 2); p = 2 * (1 - cdf_at(abs(t))); rej = abs(t) > c_hi
        mask = np.abs(x) >= c_hi
    elif tipo == "Cola derecha":
        c_hi = crit(1 - alpha); p = 1 - cdf_at(t); rej = t > c_hi; mask = x >= c_hi
    else:
        c_hi = crit(1 - alpha); p = cdf_at(t); rej = t < -c_hi; mask = x <= -c_hi
    df = pd.DataFrame({"x": x, "y": pdf, "rech": np.where(mask, pdf, 0)})
    ch = alt.Chart(df).mark_area(color=ROJO, opacity=0.45).encode(x=alt.X("x:Q", title="t"), y=alt.Y("rech:Q", title="Densidad"))
    ch += alt.Chart(df).mark_line(color="#111", strokeWidth=2.5).encode(x="x:Q", y="y:Q")
    ch += alt.Chart(pd.DataFrame({"x": [t]})).mark_rule(color=MORADO, strokeWidth=3).encode(x="x:Q")
    _chart(ch, 280)
    m = st.columns(3)
    m[0].metric("Valor crítico", f"±{c_hi:.3f}" if tipo == "Dos colas" else (f"{c_hi:.3f}" if tipo == "Cola derecha" else f"{-c_hi:.3f}"))
    m[1].metric("Valor p", f"{min(max(p, 0), 1):.4f}")
    m[2].metric("Decisión", "Rechazar H₀" if rej else "No rechazar H₀")
    _insight("Con t = 1,8 y muchos g.l., prueba dos colas y luego cola derecha al 5%: la decisión cambia. La alternativa se fija antes de ver los datos.")


# =============================================================================
# INTERMEDIO
# =============================================================================
def interaccion_lab():
    c = st.columns(3)
    d0 = c[0].slider("Diferencia de intercepto δ₀", -0.6, 0.6, -0.3, 0.05, key="ia_d0")
    d1 = c[1].slider("Diferencia de pendiente δ₁", -0.05, 0.05, 0.0, 0.005, key="ia_d1")
    e0 = c[2].slider("Nivel de educación para comparar", 6, 18, 12, key="ia_e")
    ed = np.linspace(6, 18, 50)
    h = 0.5 + 0.08 * ed
    m_ = 0.5 + d0 + (0.08 + d1) * ed
    df = pd.concat([pd.DataFrame({"educ": ed, "y": h, "serie": "Hombres"}), pd.DataFrame({"educ": ed, "y": m_, "serie": "Mujeres"})])
    ch = _lines(df, "educ", "y", xt="Años de educación", yt="log(salario)", colors={"Hombres": AZUL, "Mujeres": ROJO})
    ch += alt.Chart(pd.DataFrame({"x": [e0]})).mark_rule(color=GRIS, strokeDash=[4, 3]).encode(x="x:Q")
    _chart(ch, 300)
    gap = d0 + d1 * e0
    m = st.columns(3)
    m[0].metric("Rendimiento hombres", "8,0%")
    m[1].metric("Rendimiento mujeres", f"{100 * (0.08 + d1):.1f}%")
    m[2].metric(f"Brecha con {e0} años", f"{100 * (math.exp(gap) - 1):.1f}%")
    _insight("Con δ₁ ≠ 0 la brecha depende del nivel de educación. Por eso, con interacciones, δ₀ solo es la brecha cuando educ = 0.")


@st.cache_data(show_spinner=False)
def _cobertura(gamma, n, R=600):
    rng = np.random.default_rng(5)
    cov_cl = cov_rb = 0
    for _ in range(R):
        x = rng.uniform(0, 10, n)
        u = rng.normal(0, 1, n) * (1 + gamma * x)
        y = 1 + 0.5 * x + u
        X = np.column_stack([np.ones(n), x])
        XtXi = np.linalg.inv(X.T @ X)
        b = XtXi @ X.T @ y
        e = y - X @ b
        s2 = e @ e / (n - 2)
        se_cl = math.sqrt(s2 * XtXi[1, 1])
        meat = (X * e[:, None] ** 2).T @ X
        se_rb = math.sqrt((XtXi @ meat @ XtXi)[1, 1] * n / (n - 2))
        cov_cl += abs(b[1] - 0.5) <= 1.96 * se_cl
        cov_rb += abs(b[1] - 0.5) <= 1.96 * se_rb
    return cov_cl / R, cov_rb / R


def hetero_mc():
    c = st.columns(2)
    g = c[0].slider("Grado de heterocedasticidad γ (σᵢ = 1 + γ·xᵢ)", 0.0, 2.0, 1.0, 0.1, key="hm_g")
    n = c[1].slider("Tamaño de muestra", 30, 500, 100, 10, key="hm_n")
    rng = np.random.default_rng(6)
    x = rng.uniform(0, 10, n)
    y = 1 + 0.5 * x + rng.normal(0, 1, n) * (1 + g * x)
    sc = pd.DataFrame({"x": x, "y": y})
    ch = alt.Chart(sc).mark_circle(size=30, color=AZUL, opacity=0.6).encode(x=alt.X("x:Q"), y=alt.Y("y:Q"))
    _chart(ch, 240)
    cl, rb = _cobertura(round(g, 2), n)
    _chart(_bars({"Errores usuales": 100 * cl, "Errores robustos (HC1)": 100 * rb, "Nominal": 95.0}, "Cobertura del IC 95% (%)"), 240)
    _insight("Con γ = 0 ambos intervalos cubren cerca del 95%. Al aumentar la heterocedasticidad, los errores usuales subestiman la incertidumbre y la cobertura cae; los robustos se mantienen cerca del 95%.")


def atenuacion_lab():
    c = st.columns(2)
    se = c[0].slider("Varianza del error de medición σ²ₑ", 0.0, 8.0, 2.0, 0.5, key="at_e")
    n = c[1].slider("Tamaño de muestra", 50, 2000, 500, 50, key="at_n")
    rng = np.random.default_rng(7)
    xs = rng.normal(0, 2, n)
    y = 1 + 1.0 * xs + rng.normal(0, 1, n)
    xo = xs + rng.normal(0, math.sqrt(se), n) if se > 0 else xs
    b = np.cov(xo, y, ddof=1)[0, 1] / np.var(xo, ddof=1)
    ch = alt.Chart(pd.DataFrame({"x": xo, "y": y})).mark_circle(size=20, opacity=0.4, color=AZUL).encode(x=alt.X("x:Q", title="x observada"), y="y:Q")
    xs_ = np.linspace(xo.min(), xo.max(), 20)
    ch += _lines(pd.concat([pd.DataFrame({"x": xs_, "y": 1 + xs_, "serie": "Pendiente verdadera (1)"}),
                            pd.DataFrame({"x": xs_, "y": y.mean() + b * (xs_ - xo.mean()), "serie": "MCO con x medida con error"})]),
                 "x", "y", colors={"Pendiente verdadera (1)": ROJO, "MCO con x medida con error": NARANJA})
    _chart(ch, 300)
    m = st.columns(2)
    m[0].metric("Pendiente estimada", f"{b:.3f}")
    m[1].metric("Factor de atenuación teórico", f"{4 / (4 + se):.3f}")
    _insight("La varianza de x* es 4. Si el error de medición tiene la misma varianza, la pendiente cae a la mitad. Más observaciones no corrigen la atenuación.")


def outlier_lab():
    rng = np.random.default_rng(4)
    x = rng.uniform(1, 6, 20)
    y = 2 + 0.8 * x + rng.normal(0, 0.6, 20)
    c = st.columns(2)
    xo = c[0].slider("x del punto rojo", 0.0, 15.0, 15.0, 0.5, key="ol_x")
    yo = c[1].slider("y del punto rojo", 0.0, 16.0, 3.0, 0.5, key="ol_y")
    X = np.column_stack([np.ones(21), np.append(x, xo)])
    Y = np.append(y, yo)
    b = _ols(X, Y)
    b0 = _ols(X[:-1], Y[:-1])
    H = X @ np.linalg.inv(X.T @ X) @ X.T
    e = Y - X @ b
    s2 = e @ e / (21 - 2)
    h = H[-1, -1]
    cook = e[-1] ** 2 / (2 * s2) * h / (1 - h) ** 2
    xs = np.linspace(0, 15.5, 30)
    df = pd.concat([pd.DataFrame({"x": xs, "y": b0[0] + b0[1] * xs, "serie": "Sin el punto rojo"}),
                    pd.DataFrame({"x": xs, "y": b[0] + b[1] * xs, "serie": "Con el punto rojo"})])
    ch = _lines(df, "x", "y", colors={"Sin el punto rojo": AZUL, "Con el punto rojo": ROJO})
    ch += alt.Chart(pd.DataFrame({"x": x, "y": y})).mark_circle(size=60, color=AZUL).encode(x="x:Q", y="y:Q")
    ch += alt.Chart(pd.DataFrame({"x": [xo], "y": [yo]})).mark_circle(size=160, color=ROJO).encode(x="x:Q", y="y:Q")
    _chart(ch, 320)
    m = st.columns(3)
    m[0].metric("Pendiente sin el punto", f"{b0[1]:.3f}")
    m[1].metric("Pendiente con el punto", f"{b[1]:.3f}", f"{b[1] - b0[1]:+.3f}", delta_color="off")
    m[2].metric("Distancia de Cook", f"{cook:.2f}", "influyente" if cook > 1 else "no influyente", delta_color="off")
    _insight("Pon el punto en x = 3: aunque tenga un y extremo, influye poco. Llévalo a x = 15 sobre la recta: tiene mucho leverage pero no cambia la pendiente. Solo leverage alto con residuo grande produce mucha influencia.")


def autocorr_lab():
    c = st.columns(2)
    rho = c[0].slider("ρ (autocorrelación del error)", -0.95, 0.95, 0.7, 0.05, key="ac_r")
    n = c[1].slider("Número de periodos", 30, 300, 100, 10, key="ac_n")
    rng = np.random.default_rng(8)
    e = rng.normal(0, 1, n)
    u = np.zeros(n)
    for t in range(1, n):
        u[t] = rho * u[t - 1] + e[t]
    dw = float(np.sum(np.diff(u) ** 2) / np.sum(u ** 2))
    lags = np.arange(1, 11)
    acf = [float(np.corrcoef(u[:-k], u[k:])[0, 1]) for k in lags]
    _chart(_lines(pd.DataFrame({"t": range(n), "u": u, "serie": "Error"}), "t", "u", xt="Periodo", yt="uₜ", colors={"Error": AZUL}), 220)
    ch = alt.Chart(pd.DataFrame({"rezago": lags, "acf": acf})).mark_bar(color=MORADO).encode(x=alt.X("rezago:O", title="Rezago"), y=alt.Y("acf:Q", title="Autocorrelación", scale=alt.Scale(domain=[-1, 1])))
    _chart(ch, 200)
    m = st.columns(2)
    m[0].metric("Durbin-Watson", f"{dw:.2f}")
    m[1].metric("Aproximación 2(1 − ρ)", f"{2 * (1 - rho):.2f}")
    _insight("Con ρ positivo aparecen rachas y el DW cae hacia 0; con ρ negativo la serie alterna de signo y el DW sube hacia 4.")


@st.cache_data(show_spinner=False)
def _iv_sim(pi, rho, n, R=800):
    rng = np.random.default_rng(9)
    ols, iv, fs = [], [], []
    for _ in range(R):
        z = rng.normal(size=n)
        v = rng.normal(size=n)
        u = rho * v + math.sqrt(1 - rho ** 2) * rng.normal(size=n)
        x = pi * z + v
        y = 1 + 1.0 * x + u
        xc, yc, zc = x - x.mean(), y - y.mean(), z - z.mean()
        ols.append((xc @ yc) / (xc @ xc))
        iv.append((zc @ yc) / (zc @ xc))
        bfs = (zc @ xc) / (zc @ zc)
        res = xc - bfs * zc
        fs.append(bfs ** 2 * (zc @ zc) / (res @ res / (n - 2)))
    return np.array(ols), np.array(iv), float(np.median(fs))


def iv_debil():
    c = st.columns(3)
    pi = c[0].slider("Fuerza del instrumento π", 0.02, 1.0, 0.5, 0.02, key="iv_pi")
    rho = c[1].slider("Endogeneidad Corr(x, u)", 0.0, 0.9, 0.5, 0.1, key="iv_rho")
    n = c[2].slider("Tamaño de muestra", 50, 2000, 200, 50, key="iv_n")
    ols, iv, F = _iv_sim(round(pi, 2), round(rho, 1), n)
    ivc = np.clip(iv, -2, 4)
    df = pd.DataFrame({"v": np.concatenate([ols, ivc]), "est": ["MCO"] * len(ols) + ["VI"] * len(ivc)})
    ch = alt.Chart(df).mark_bar(opacity=0.55).encode(x=alt.X("v:Q", bin=alt.Bin(maxbins=60), title="Estimación de β (verdadero = 1)", scale=alt.Scale(domain=[-2, 4])),
                                                    y=alt.Y("count()", stack=None, title="Frecuencia"),
                                                    color=alt.Color("est:N", scale=alt.Scale(domain=["MCO", "VI"], range=[ROJO, AZUL])))
    ch += alt.Chart(pd.DataFrame({"x": [1.0]})).mark_rule(color="#111", strokeWidth=3).encode(x="x:Q")
    _chart(ch, 300)
    m = st.columns(4)
    m[0].metric("Mediana MCO", f"{np.median(ols):.3f}")
    m[1].metric("Mediana VI", f"{np.median(iv):.3f}")
    m[2].metric("Rango intercuartil VI", f"{np.subtract(*np.percentile(iv, [75, 25])):.3f}")
    m[3].metric("F típica de 1ª etapa", f"{F:.1f}", "débil" if F < 10 else "fuerte", delta_color="off")
    _insight("Con endogeneidad, MCO se aleja de 1 sin importar n. VI se centra en 1 si el instrumento es fuerte. Baja π hasta que la F caiga por debajo de 10: VI se dispersa enormemente y se acerca a MCO.")


# =============================================================================
# AVANZADO
# =============================================================================
def panel_lab():
    c = st.columns(3)
    corr = c[0].slider("Correlación entre aᵢ y x", -0.9, 0.9, -0.7, 0.1, key="pl_c")
    N = c[1].slider("Individuos (N)", 20, 300, 100, 10, key="pl_n")
    T = c[2].slider("Periodos (T)", 2, 10, 4, key="pl_t")
    rng = np.random.default_rng(10)
    a = rng.normal(0, 2, N)
    xbar = corr * a / 2 + math.sqrt(1 - corr ** 2) * rng.normal(size=N)
    x = xbar[:, None] + rng.normal(0, 0.7, (N, T))
    y = a[:, None] + 1.0 * x + rng.normal(0, 1, (N, T))
    xf, yf = x.ravel(), y.ravel()
    xc = xf - xf.mean()
    pooled = (xc @ (yf - yf.mean())) / (xc @ xc)
    xw = (x - x.mean(1, keepdims=True)).ravel()
    yw = (y - y.mean(1, keepdims=True)).ravel()
    fe = (xw @ yw) / (xw @ xw)
    _chart(_bars({"MCO agrupado": pooled, "Efectos fijos": fe, "Verdadero": 1.0}, "Estimación de β", ",.3f"), 280)
    _insight("Con correlación cero, ambos estimadores se acercan a 1. Cuando el efecto individual se correlaciona con x, MCO agrupado se sesga y efectos fijos sigue acertando.")


def logit_lab():
    c = st.columns(3)
    b0 = c[0].slider("β₀", -6.0, 6.0, -3.0, 0.25, key="lg_b0")
    b1 = c[1].slider("β₁", -1.0, 1.5, 0.4, 0.05, key="lg_b1")
    x0 = c[2].slider("Punto x para el efecto marginal", 0.0, 20.0, 8.0, 0.5, key="lg_x")
    from figuras_ecom import norm_cdf
    x = np.linspace(0, 20, 200)
    z = b0 + b1 * x
    pl = 1 / (1 + np.exp(-z))
    pp = np.array([norm_cdf(v / 1.6) for v in z])
    df = pd.concat([pd.DataFrame({"x": x, "p": pl, "serie": "Logit"}), pd.DataFrame({"x": x, "p": pp, "serie": "Probit (coef./1,6)"})])
    ch = _lines(df, "x", "p", xt="x", yt="P(y = 1 | x)", colors={"Logit": AZUL, "Probit (coef./1,6)": ROJO}, dash=["Probit (coef./1,6)"])
    p0 = 1 / (1 + math.exp(-(b0 + b1 * x0)))
    ch += _points(pd.DataFrame({"x": [x0], "p": [p0], "etiqueta": [f"P = {p0:.2f}"]}), "x", "p")
    _chart(ch, 300)
    m = st.columns(3)
    m[0].metric("Probabilidad en x", f"{p0:.3f}")
    m[1].metric("Efecto marginal logit", f"{p0 * (1 - p0) * b1:.4f}")
    m[2].metric("Máximo efecto posible (P = 0,5)", f"{0.25 * b1:.4f}")
    _insight("El efecto marginal g(z)·β₁ depende de dónde se evalúe: es máximo donde P = 0,5 y casi nulo cuando P está cerca de 0 o 1.")


def did_lab():
    c = st.columns(3)
    efecto = c[0].slider("Efecto verdadero del tratamiento", -10.0, 10.0, -5.0, 0.5, key="dd_ef")
    viol = c[1].slider("Violación de tendencias paralelas (tendencia extra del grupo tratado por periodo)", -3.0, 3.0, 0.0, 0.25, key="dd_v")
    t0 = c[2].slider("Periodo del tratamiento", 3, 7, 5, key="dd_t")
    t = np.arange(0, 10)
    ctrl = 50 + 1.5 * t
    trat = 40 + (1.5 + viol) * t + efecto * (t >= t0)
    cf = 40 + (1.5 + viol) * t
    pre, post = t < t0, t >= t0
    dd = (trat[post].mean() - trat[pre].mean()) - (ctrl[post].mean() - ctrl[pre].mean())
    df = pd.concat([pd.DataFrame({"t": t, "y": ctrl, "serie": "Control"}), pd.DataFrame({"t": t, "y": trat, "serie": "Tratado"}),
                    pd.DataFrame({"t": t, "y": cf, "serie": "Tratado sin tratamiento (contrafactual)"})])
    ch = _lines(df, "t", "y", xt="Periodo", yt="Resultado", colors={"Control": AZUL, "Tratado": ROJO, "Tratado sin tratamiento (contrafactual)": GRIS},
                dash=["Tratado sin tratamiento (contrafactual)"])
    ch += alt.Chart(pd.DataFrame({"x": [t0 - 0.5]})).mark_rule(color="#111", strokeDash=[4, 3]).encode(x="x:Q")
    _chart(ch, 300)
    m = st.columns(3)
    m[0].metric("Efecto verdadero", f"{efecto:.2f}")
    m[1].metric("Estimador DD (antes/después)", f"{dd:.2f}", f"sesgo {dd - efecto:+.2f}", delta_color="off")
    m[2].metric("Diferencia de tendencias previa", f"{viol:+.2f} por periodo")
    _insight("Con tendencias paralelas el DD acierta. Si el grupo tratado ya crecía más rápido, el DD confunde esa tendencia con el efecto. Por eso se grafican los periodos previos (event study).")


def rd_lab():
    c = st.columns(3)
    salto = c[0].slider("Efecto verdadero en el umbral", 0.0, 12.0, 6.0, 0.5, key="rd_s")
    h = c[1].slider("Ancho de banda (h)", 5, 50, 20, 5, key="rd_h")
    curv = c[2].slider("Curvatura de la relación", 0.0, 0.02, 0.006, 0.002, key="rd_c")
    rng = np.random.default_rng(11)
    x = rng.uniform(-50, 50, 600)
    f = lambda v: 20 + 0.15 * v + curv * v ** 2
    y = f(x) + salto * (x >= 0) + rng.normal(0, 3, 600)
    l, r = (x < 0) & (x > -h), (x >= 0) & (x < h)
    bl, br = np.polyfit(x[l], y[l], 1), np.polyfit(x[r], y[r], 1)
    est = np.polyval(br, 0) - np.polyval(bl, 0)
    sc = pd.DataFrame({"x": x, "y": y, "lado": np.where(x >= 0, "Tratados", "No tratados")})
    ch = alt.Chart(sc).mark_circle(size=16, opacity=0.4).encode(x=alt.X("x:Q", title="Puntaje centrado"), y=alt.Y("y:Q", title="Resultado"),
                                                                color=alt.Color("lado:N", scale=alt.Scale(domain=["No tratados", "Tratados"], range=[AZUL, ROJO])))
    xl, xr = np.linspace(-h, 0, 20), np.linspace(0, h, 20)
    fits = pd.concat([pd.DataFrame({"x": xl, "y": np.polyval(bl, xl), "g": "izq"}), pd.DataFrame({"x": xr, "y": np.polyval(br, xr), "g": "der"})])
    ch += alt.Chart(fits).mark_line(color="#111", strokeWidth=3).encode(x="x:Q", y="y:Q", detail="g:N")
    ch += alt.Chart(pd.DataFrame({"x": [0]})).mark_rule(strokeDash=[4, 3]).encode(x="x:Q")
    _chart(ch, 300)
    m = st.columns(3)
    m[0].metric("Efecto verdadero", f"{salto:.1f}")
    m[1].metric("Estimación local lineal", f"{est:.2f}", f"sesgo {est - salto:+.2f}", delta_color="off")
    m[2].metric("Observaciones usadas", int(l.sum() + r.sum()))
    _insight("Con curvatura, un ancho de banda grande sesga la estimación lineal; uno pequeño usa pocos datos y aumenta la varianza. Ese es el dilema que resuelven los anchos de banda óptimos.")


def arma_lab():
    c = st.columns(3)
    phi = c[0].slider("φ (parte AR)", -0.95, 0.95, 0.7, 0.05, key="ar_phi")
    th = c[1].slider("θ (parte MA)", -0.95, 0.95, 0.0, 0.05, key="ar_th")
    n = c[2].slider("Periodos", 100, 1000, 300, 50, key="ar_n")
    rng = np.random.default_rng(12)
    e = rng.normal(size=n + 50)
    y = np.zeros(n + 50)
    for t in range(1, n + 50):
        y[t] = phi * y[t - 1] + e[t] + th * e[t - 1]
    y = y[50:]
    lags = np.arange(1, 16)
    acf = np.array([np.corrcoef(y[:-k], y[k:])[0, 1] for k in lags])
    pacf = []
    for k in lags:
        X = np.column_stack([np.ones(n - k)] + [y[k - j - 1:n - j - 1] for j in range(k)])
        pacf.append(_ols(X, y[k:])[-1])
    _chart(_lines(pd.DataFrame({"t": range(n), "y": y, "serie": "Serie"}), "t", "y", xt="Periodo", yt="y", colors={"Serie": AZUL}), 200)
    band = 1.96 / math.sqrt(n)
    df = pd.concat([pd.DataFrame({"rezago": lags, "valor": acf, "tipo": "ACF"}), pd.DataFrame({"rezago": lags, "valor": pacf, "tipo": "PACF"})])
    ch = alt.Chart(df).mark_bar().encode(x=alt.X("rezago:O", title="Rezago"), y=alt.Y("valor:Q", scale=alt.Scale(domain=[-1, 1]), title=""),
                                         color=alt.Color("tipo:N", scale=alt.Scale(domain=["ACF", "PACF"], range=[MORADO, NARANJA])),
                                         xOffset="tipo:N")
    ch += alt.Chart(pd.DataFrame({"y": [band, -band]})).mark_rule(strokeDash=[4, 3], color=GRIS).encode(y="y:Q")
    _chart(ch, 220)
    _insight("AR puro (θ = 0): la ACF decae y la PACF se corta en 1. MA puro (φ = 0): la ACF se corta en 1 y la PACF decae. Las líneas punteadas son las bandas de ±1,96/√n.")


@st.cache_data(show_spinner=False)
def _espuria(n, R=500):
    rng = np.random.default_rng(13)
    rej_rw = rej_wn = 0
    ex = None
    for i in range(R):
        x, y = np.cumsum(rng.normal(size=n)), np.cumsum(rng.normal(size=n))
        X = np.column_stack([np.ones(n), x])
        XtXi = np.linalg.inv(X.T @ X)
        b = XtXi @ X.T @ y
        e = y - X @ b
        t = b[1] / math.sqrt(e @ e / (n - 2) * XtXi[1, 1])
        rej_rw += abs(t) > 1.96
        if i == 0:
            ex = (x, y, b, 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean())), t)
        xw, yw = rng.normal(size=n), rng.normal(size=n)
        Xw = np.column_stack([np.ones(n), xw])
        XtXiw = np.linalg.inv(Xw.T @ Xw)
        bw = XtXiw @ Xw.T @ yw
        ew = yw - Xw @ bw
        rej_wn += abs(bw[1] / math.sqrt(ew @ ew / (n - 2) * XtXiw[1, 1])) > 1.96
    return rej_rw / R, rej_wn / R, ex


def espuria_lab():
    n = st.slider("Longitud de las series", 20, 500, 100, 10, key="es_n")
    rr, rw, (x, y, b, r2, t) = _espuria(n)
    ts = pd.concat([pd.DataFrame({"t": range(n), "v": x, "serie": "x (caminata)"}), pd.DataFrame({"t": range(n), "v": y, "serie": "y (caminata independiente)"})])
    _chart(_lines(ts, "t", "v", xt="Periodo", yt="Nivel", colors={"x (caminata)": AZUL, "y (caminata independiente)": ROJO}), 220)
    m = st.columns(3)
    m[0].metric("Ejemplo: R²", f"{r2:.2f}")
    m[1].metric("Ejemplo: estadístico t", f"{t:.1f}")
    m[2].metric("% de rechazos al 5%", f"{100 * rr:.0f}%", f"ruido blanco: {100 * rw:.0f}%", delta_color="off")
    _insight("Con series independientes, una prueba válida rechaza cerca del 5% de las veces (como pasa con ruido blanco). Con caminatas aleatorias se rechaza en la mayoría de los casos, y empeora con series más largas: es la regresión espuria.")


def lasso_lab():
    c = st.columns(2)
    grado = c[0].slider("Grado del polinomio (complejidad)", 1, 15, 3, key="ls_g")
    ruido = c[1].slider("Ruido de los datos", 0.1, 1.0, 0.3, 0.05, key="ls_r")
    rng = np.random.default_rng(14)
    f = lambda x: np.sin(1.5 * x)
    xtr = rng.uniform(-2, 2, 30)
    ytr = f(xtr) + rng.normal(0, ruido, 30)
    xte = rng.uniform(-2, 2, 400)
    yte = f(xte) + rng.normal(0, ruido, 400)
    coef = np.polyfit(xtr, ytr, grado)
    xs = np.linspace(-2, 2, 200)
    df = pd.concat([pd.DataFrame({"x": xs, "y": f(xs), "serie": "Función verdadera"}),
                    pd.DataFrame({"x": xs, "y": np.clip(np.polyval(coef, xs), -3, 3), "serie": f"Polinomio de grado {grado}"})])
    ch = _lines(df, "x", "y", colors={"Función verdadera": GRIS, f"Polinomio de grado {grado}": ROJO})
    ch += alt.Chart(pd.DataFrame({"x": xtr, "y": ytr})).mark_circle(size=60, color=AZUL).encode(x="x:Q", y=alt.Y("y:Q", scale=alt.Scale(domain=[-3, 3])))
    _chart(ch, 300)
    mtr = np.mean((np.polyval(coef, xtr) - ytr) ** 2)
    mte = np.mean((np.polyval(coef, xte) - yte) ** 2)
    m = st.columns(2)
    m[0].metric("Error dentro de muestra", f"{mtr:.3f}")
    m[1].metric("Error fuera de muestra", f"{mte:.3f}")
    _insight("Sube el grado: el error dentro de muestra siempre baja, pero desde cierto punto el error con datos nuevos se dispara (sobreajuste). La regularización (Ridge, LASSO) y la validación cruzada controlan esa complejidad.")


SIMULADORES.update({
    "tcl": tcl, "mco_manual": mco_manual, "montecarlo_mco": montecarlo_mco, "sesgo_omitido": sesgo_omitido,
    "multicolinealidad": multicolinealidad, "prueba_t_lab": prueba_t_lab, "interaccion_lab": interaccion_lab,
    "hetero_mc": hetero_mc, "atenuacion_lab": atenuacion_lab, "outlier_lab": outlier_lab, "autocorr_lab": autocorr_lab,
    "iv_debil": iv_debil, "panel_lab": panel_lab, "logit_lab": logit_lab, "did_lab": did_lab, "rd_lab": rd_lab,
    "arma_lab": arma_lab, "espuria_lab": espuria_lab, "lasso_lab": lasso_lab,
})
