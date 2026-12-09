"""Laboratorios interactivos del curso de Bioestadística."""
import math
import warnings
from statistics import NormalDist

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from simuladores import SIMULADORES, _chart, _lines, _bars, _insight, AZUL, ROJO, VERDE, NARANJA, GRIS, MORADO

warnings.filterwarnings("ignore")
Z = NormalDist()


def _show(c):
    c = c.configure_axis(labelFontSize=12, titleFontSize=13).configure_legend(orient="bottom", labelFontSize=12, title=None)
    try:
        st.altair_chart(c, width="stretch")
    except TypeError:
        st.altair_chart(c, use_container_width=True)


def _co(v, d=2):
    if v is None or (isinstance(v, float) and not math.isfinite(v)):
        return "—"
    return f"{v:,.{d}f}".replace(",", "|").replace(".", ",").replace("|", ".")


def _pct(v, d=1):
    return f"{100 * v:.{d}f}%".replace(".", ",")


# =============================================================================
# Módulo 3: estandarización
# =============================================================================
def bio_estandarizacion_lab():
    c = st.columns(3)
    viejos_a = c[0].slider("% de mayores de 65 años en la población A", 5, 60, 40, 5, key="bes_a") / 100
    viejos_b = c[1].slider("% de mayores de 65 años en la población B", 5, 60, 10, 5, key="bes_b") / 100
    exceso = c[2].slider("Mortalidad de B frente a A en cada edad (veces)", 0.5, 2.0, 1.3, 0.1, key="bes_x")
    tasas_a = np.array([2.0, 30.0])                  # por 1.000: menores y mayores de 65
    tasas_b = tasas_a * exceso
    estandar = np.array([0.8, 0.2])
    cruda_a = tasas_a @ np.array([1 - viejos_a, viejos_a])
    cruda_b = tasas_b @ np.array([1 - viejos_b, viejos_b])
    aj_a, aj_b = tasas_a @ estandar, tasas_b @ estandar
    df = pd.DataFrame({"Población": ["A", "B", "A", "B"], "Tasa": ["Cruda"] * 2 + ["Ajustada por edad"] * 2,
                       "valor": [cruda_a, cruda_b, aj_a, aj_b]})
    ch = alt.Chart(df).mark_bar().encode(x=alt.X("Población:N", title=None), y=alt.Y("valor:Q", title="Muertes por 1.000"),
                                         color=alt.Color("Población:N", scale=alt.Scale(range=[AZUL, NARANJA]), legend=None),
                                         column=alt.Column("Tasa:N", title=None))
    _show(ch.properties(width=220, height=240))
    m = st.columns(2)
    m[0].metric("Razón cruda B/A", _co(cruda_b / cruda_a))
    m[1].metric("Razón ajustada B/A", _co(aj_b / aj_a))
    _insight("La razón ajustada siempre es igual al exceso real de mortalidad en cada edad, sin importar la estructura de edad. La cruda puede incluso invertir la conclusión cuando una población es mucho más vieja que la otra.")


# =============================================================================
# Módulo 4: RR, OR y NNT
# =============================================================================
def bio_rr_or_lab():
    c = st.columns(2)
    p0 = c[0].slider("Riesgo en los no expuestos (control)", 0.01, 0.60, 0.10, 0.01, key="bro_p")
    rr = c[1].slider("Riesgo relativo verdadero", 0.3, 3.0, 2.0, 0.1, key="bro_rr")
    p1 = min(p0 * rr, 0.999)
    orr = (p1 / (1 - p1)) / (p0 / (1 - p0))
    dr = p1 - p0
    m = st.columns(4)
    m[0].metric("Riesgo en expuestos", _pct(p1))
    m[1].metric("RR", _co(p1 / p0))
    m[2].metric("OR", _co(orr))
    m[3].metric("NNT" if dr < 0 else "NND (número para dañar)", _co(1 / abs(dr), 0) if abs(dr) > 1e-9 else "∞")
    ps = np.linspace(0.01, 0.6, 120)
    p1s = np.minimum(ps * rr, 0.999)
    df = pd.DataFrame({"p0": np.r_[ps, ps], "valor": np.r_[np.full_like(ps, rr), (p1s / (1 - p1s)) / (ps / (1 - ps))],
                       "medida": ["RR"] * len(ps) + ["OR"] * len(ps)})
    ch = _lines(df, "p0", "valor", "medida", "Riesgo en los no expuestos", "Medida", {"RR": AZUL, "OR": ROJO})
    ch += alt.Chart(pd.DataFrame({"p0": [p0], "valor": [orr]})).mark_circle(size=160, color=ROJO).encode(x="p0:Q", y="valor:Q")
    _chart(ch, 280)
    _insight("Con riesgos basales bajos, el OR y el RR casi coinciden. Cuando el desenlace es frecuente, el OR se aleja de 1 más que el RR. El NNT depende del riesgo basal: el mismo RR produce NNT muy distintos en poblaciones de bajo y alto riesgo.")


# =============================================================================
# Módulo 5: pruebas diagnósticas
# =============================================================================
def bio_diagnostico_lab():
    c = st.columns(3)
    se = c[0].slider("Sensibilidad", 0.50, 0.99, 0.90, 0.01, key="bdi_se")
    es = c[1].slider("Especificidad", 0.50, 0.99, 0.95, 0.01, key="bdi_es")
    prev = c[2].select_slider("Prevalencia", [0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5], 0.01, key="bdi_pr",
                              format_func=lambda v: _pct(v, 1))
    N = 10000
    enf = N * prev
    vp, fn = se * enf, (1 - se) * enf
    vn, fp = es * (N - enf), (1 - es) * (N - enf)
    tabla = pd.DataFrame({"Enfermos": [round(vp), round(fn), round(enf)], "Sanos": [round(fp), round(vn), round(N - enf)],
                          "Total": [round(vp + fp), round(fn + vn), N]}, index=["Prueba positiva", "Prueba negativa", "Total"])
    col = st.columns([3, 2])
    with col[0]:
        st.markdown("**De cada 10.000 personas examinadas:**")
        st.dataframe(tabla, width="stretch")
    with col[1]:
        st.metric("Valor predictivo positivo", _pct(vp / (vp + fp)))
        st.metric("Valor predictivo negativo", _pct(vn / (vn + fn), 2))
        st.metric("LR+ / LR−", f"{_co(se / (1 - es), 1)} / {_co((1 - se) / es)}")
    _insight("Baje la prevalencia sin tocar la prueba: el VPP se desploma porque los falsos positivos de una población sana muy grande superan a los verdaderos positivos. Las razones de verosimilitud no cambian, porque solo dependen de la prueba.")


def bio_roc_lab():
    c = st.columns(2)
    sep = c[0].slider("Separación entre enfermos y sanos (en DE)", 0.0, 4.0, 1.8, 0.1, key="bro_s")
    corte = c[1].slider("Punto de corte", -3.0, 6.0, 1.0, 0.1, key="bro_c")
    x = np.linspace(-4, 8, 300)
    dens = pd.DataFrame({"x": np.r_[x, x], "d": np.r_[[Z.pdf(v) for v in x], [Z.pdf(v - sep) for v in x]],
                         "grupo": ["Sanos"] * 300 + ["Enfermos"] * 300})
    ch1 = _lines(dens, "x", "d", "grupo", "Valor del biomarcador", "Densidad", {"Sanos": AZUL, "Enfermos": ROJO})
    ch1 += alt.Chart(pd.DataFrame({"x": [corte]})).mark_rule(color="black", strokeWidth=2).encode(x="x:Q")
    cs = np.linspace(-5, 9, 300)
    roc = pd.DataFrame({"fpr": [1 - Z.cdf(v) for v in cs], "tpr": [1 - Z.cdf(v - sep) for v in cs]})
    se, es = 1 - Z.cdf(corte - sep), Z.cdf(corte)
    ch2 = alt.Chart(roc).mark_line(color=AZUL, strokeWidth=3).encode(x=alt.X("fpr:Q", title="1 − especificidad"), y=alt.Y("tpr:Q", title="Sensibilidad"))
    ch2 += alt.Chart(pd.DataFrame({"a": [0, 1]})).mark_line(color=GRIS, strokeDash=[5, 4]).encode(x="a:Q", y="a:Q")
    ch2 += alt.Chart(pd.DataFrame({"fpr": [1 - es], "tpr": [se]})).mark_circle(size=200, color=ROJO).encode(x="fpr:Q", y="tpr:Q")
    _show(alt.hconcat(ch1.properties(width=330, height=260), ch2.properties(width=260, height=260)))
    m = st.columns(4)
    m[0].metric("Sensibilidad", _pct(se))
    m[1].metric("Especificidad", _pct(es))
    m[2].metric("Índice de Youden", _co(se + es - 1))
    m[3].metric("AUC", _co(Z.cdf(sep / math.sqrt(2)), 3))
    _insight("El punto de corte mueve el punto rojo a lo largo de la curva: cambia el equilibrio entre sensibilidad y especificidad, pero no el AUC. Solo una prueba que separe mejor a enfermos y sanos agranda el área.")


# =============================================================================
# Módulo 6: inferencia y tamaño de muestra
# =============================================================================
def bio_ic_proporcion_lab():
    from statsmodels.stats.proportion import proportion_confint
    c = st.columns(2)
    n = c[0].slider("Pacientes (n)", 10, 2000, 300, 10, key="bic_n")
    k = c[1].slider("Eventos observados", 0, 50, 0, 1, key="bic_k")
    k = min(k, n)
    filas = []
    for nom, m in [("Wald", "normal"), ("Wilson", "wilson"), ("Exacto (Clopper-Pearson)", "beta")]:
        lo, hi = proportion_confint(k, n, method=m)
        filas.append({"Método": nom, "Inferior": max(lo, 0), "Superior": hi})
    df = pd.DataFrame(filas)
    ch = alt.Chart(df).mark_rule(strokeWidth=8).encode(y=alt.Y("Método:N", title=None), x=alt.X("Inferior:Q", title="Proporción de eventos"), x2="Superior:Q",
                                                       color=alt.Color("Método:N", scale=alt.Scale(range=[GRIS, AZUL, ROJO]), legend=None))
    ch += alt.Chart(pd.DataFrame({"p": [k / n]})).mark_rule(color="black", strokeDash=[4, 3]).encode(x="p:Q")
    _chart(ch, 180)
    m = st.columns(3)
    m[0].metric("Proporción observada", _pct(k / n, 2))
    m[1].metric("Límite superior exacto", _pct(df.Superior.iloc[2], 2))
    m[2].metric("Regla del 3 (3/n)", _pct(3 / n, 2) if k == 0 else "solo con 0 eventos")
    _insight("Con cero eventos, el intervalo de Wald colapsa a (0; 0), lo cual es absurdo: no haber visto un evento adverso no prueba que el riesgo sea cero. Wilson y el exacto dan un límite superior realista, cercano a 3/n.")


def bio_dmci_lab():
    c = st.columns(3)
    dif = c[0].slider("Diferencia observada", -10.0, 25.0, 8.0, 0.5, key="bdm_d")
    se = c[1].slider("Error estándar (depende de n)", 0.5, 8.0, 3.0, 0.5, key="bdm_se")
    dmci = c[2].slider("DMCI", 2.0, 20.0, 10.0, 1.0, key="bdm_m")
    lo, hi = dif - 1.96 * se, dif + 1.96 * se
    if lo > dmci:
        concl = "Significativo y clínicamente relevante"
    elif lo > 0 and hi < dmci:
        concl = "Significativo pero clínicamente trivial"
    elif lo > 0:
        concl = "Significativo; la relevancia clínica no es segura"
    elif hi < dmci and lo > -dmci:
        concl = "Sin diferencia clínicamente relevante"
    else:
        concl = "No concluyente"
    df = pd.DataFrame({"lo": [lo], "hi": [hi], "y": [0], "d": [dif]})
    ch = alt.Chart(df).mark_rule(strokeWidth=10, color=AZUL).encode(x=alt.X("lo:Q", title="Diferencia (tratamiento − control)", scale=alt.Scale(domain=[-30, 45])), x2="hi:Q")
    ch += alt.Chart(df).mark_circle(size=250, color=AZUL).encode(x="d:Q")
    ch += alt.Chart(pd.DataFrame({"x": [0]})).mark_rule(color="black", strokeWidth=2).encode(x="x:Q")
    ch += alt.Chart(pd.DataFrame({"x": [dmci]})).mark_rule(color=ROJO, strokeDash=[6, 4], strokeWidth=2).encode(x="x:Q")
    _chart(ch, 110)
    p = 2 * (1 - Z.cdf(abs(dif / se)))
    m = st.columns(3)
    m[0].metric("IC 95%", f"({_co(lo, 1)}; {_co(hi, 1)})")
    m[1].metric("Valor p", _co(p, 4))
    m[2].metric("Conclusión", concl)
    _insight("Con la misma diferencia observada, un error estándar pequeño (estudio grande) estrecha el intervalo y vuelve concluyente el resultado. La línea roja (DMCI) es la que decide si importa clínicamente; el valor p solo mira la línea negra.")


def bio_muestra_lab():
    c = st.columns(4)
    tipo = c[0].radio("Desenlace", ["Medias", "Proporciones"], key="bmu_t")
    alfa = c[1].select_slider("α (bilateral)", [0.01, 0.05, 0.10], 0.05, key="bmu_a")
    pot = c[2].select_slider("Potencia", [0.7, 0.8, 0.85, 0.9, 0.95], 0.8, key="bmu_p")
    perd = c[3].slider("Pérdidas esperadas (%)", 0, 40, 10, 5, key="bmu_l") / 100
    za, zb = Z.inv_cdf(1 - alfa / 2), Z.inv_cdf(pot)
    if tipo == "Medias":
        d = st.columns(2)
        sigma = d[0].slider("Desviación estándar σ", 5.0, 30.0, 15.0, 1.0, key="bmu_s")
        delta = d[1].slider("Diferencia a detectar δ", 1.0, 20.0, 5.0, 0.5, key="bmu_d")
        n = 2 * (za + zb) ** 2 * sigma ** 2 / delta ** 2
        xs = np.linspace(1, 20, 120)
        curva = 2 * (za + zb) ** 2 * sigma ** 2 / xs ** 2
        xt = "Diferencia a detectar δ"
    else:
        d = st.columns(2)
        p1 = d[0].slider("Proporción en el control", 0.05, 0.80, 0.20, 0.01, key="bmu_p1")
        p2 = d[1].slider("Proporción esperada con el tratamiento", 0.01, 0.80, 0.15, 0.01, key="bmu_p2")
        if abs(p1 - p2) < 1e-9:
            st.warning("Las dos proporciones son iguales: no hay diferencia que detectar.")
            return
        n = (za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2
        xs = np.linspace(0.01, max(p1 - 0.01, 0.02), 120)
        curva = (za + zb) ** 2 * (p1 * (1 - p1) + xs * (1 - xs)) / (p1 - xs) ** 2
        xs = p1 - xs
        xt = "Reducción absoluta a detectar"
    m = st.columns(3)
    m[0].metric("Por grupo", f"{math.ceil(n):,}".replace(",", "."))
    m[1].metric("Por grupo con pérdidas", f"{math.ceil(n / (1 - perd)):,}".replace(",", "."))
    m[2].metric("Total del estudio", f"{2 * math.ceil(n / (1 - perd)):,}".replace(",", "."))
    df = pd.DataFrame({"x": xs, "n": np.minimum(curva, 20000), "s": "n por grupo"})
    _chart(_lines(df, "x", "n", "s", xt, "Pacientes por grupo", {"n por grupo": AZUL}), 250)
    _insight("El tamaño de muestra depende del cuadrado del efecto: reducir a la mitad la diferencia a detectar cuadruplica los pacientes. Subir la potencia de 80% a 90% exige alrededor de un tercio más.")


# =============================================================================
# Módulo 8: confusión y Simpson
# =============================================================================
def bio_simpson_lab():
    c = st.columns(2)
    frac = c[0].slider("% de los pacientes de A con cálculos grandes", 5, 95, 75, 5, key="bsi_f") / 100
    fracb = c[1].slider("% de los pacientes de B con cálculos grandes", 5, 95, 23, 5, key="bsi_g") / 100
    exito = {"A": (0.93, 0.73), "B": (0.87, 0.69)}
    filas = []
    for t, fr in [("A", frac), ("B", fracb)]:
        pq, gr = exito[t]
        filas += [{"Tratamiento": t, "Grupo": "Pequeños", "Éxito": pq}, {"Tratamiento": t, "Grupo": "Grandes", "Éxito": gr},
                  {"Tratamiento": t, "Grupo": "Total", "Éxito": pq * (1 - fr) + gr * fr}]
    df = pd.DataFrame(filas)
    ch = alt.Chart(df).mark_bar().encode(x=alt.X("Tratamiento:N", title=None), y=alt.Y("Éxito:Q", axis=alt.Axis(format="%"), scale=alt.Scale(domain=[0.5, 1], clamp=True)),
                                         color=alt.Color("Tratamiento:N", scale=alt.Scale(range=[AZUL, NARANJA]), legend=None),
                                         column=alt.Column("Grupo:N", title=None, sort=["Pequeños", "Grandes", "Total"]))
    _show(ch.properties(width=150, height=230))
    ta, tb = df.query("Grupo == 'Total'").Éxito.values
    st.metric("Diferencia total (A − B)", f"{100 * (ta - tb):+.1f} puntos".replace(".", ","),
              "A parece peor" if ta < tb else "A parece mejor", delta_color="off")
    _insight("Dentro de cada tamaño de cálculo, A siempre es mejor. Si a A le tocan muchos más cálculos grandes, su tasa total cae por debajo de la de B. Cuando ambos tratamientos reciben la misma mezcla de pacientes, la paradoja desaparece: eso es lo que logra la aleatorización.")


def bio_confusion_lab():
    rng = np.random.default_rng(8)
    c = st.columns(3)
    assoc_ce = c[0].slider("Asociación del confusor con la exposición (OR)", 1.0, 8.0, 4.0, 0.5, key="bcf_e")
    assoc_cd = c[1].slider("Efecto del confusor en el desenlace (OR)", 1.0, 8.0, 4.0, 0.5, key="bcf_d")
    real = c[2].slider("OR real de la exposición", 0.5, 3.0, 1.0, 0.1, key="bcf_r")
    N = 20000
    cf = rng.binomial(1, 0.4, N)
    pe = 1 / (1 + np.exp(-(-1.0 + np.log(assoc_ce) * cf)))
    e = rng.binomial(1, pe)
    pd_ = 1 / (1 + np.exp(-(-2.5 + np.log(real) * e + np.log(assoc_cd) * cf)))
    d = rng.binomial(1, pd_)

    def orr(m):
        a, b = ((e == 1) & (d == 1) & m).sum(), ((e == 1) & (d == 0) & m).sum()
        cc, dd = ((e == 0) & (d == 1) & m).sum(), ((e == 0) & (d == 0) & m).sum()
        return a, b, cc, dd

    todo = np.ones(N, bool)
    a, b, cc, dd = orr(todo)
    crudo = a * dd / (b * cc)
    num = den = 0.0
    estratos = []
    for v in (0, 1):
        a_, b_, c_, d_ = orr(cf == v)
        n_ = a_ + b_ + c_ + d_
        num += a_ * d_ / n_
        den += b_ * c_ / n_
        estratos.append(a_ * d_ / (b_ * c_))
    mh = num / den
    m = st.columns(4)
    m[0].metric("OR crudo", _co(crudo))
    m[1].metric("OR sin el confusor", _co(estratos[0]))
    m[2].metric("OR con el confusor", _co(estratos[1]))
    m[3].metric("OR de Mantel-Haenszel", _co(mh), f"{100 * (crudo - mh) / mh:+.0f}% el crudo".replace(".", ","), delta_color="off")
    _chart(_bars({"Crudo": crudo, "Estrato 0": estratos[0], "Estrato 1": estratos[1], "Mantel-Haenszel": mh, "Real": real}, "OR", ",.2f"), 260)
    _insight("Ponga el OR real en 1: el crudo muestra una asociación que no existe, fabricada por el confusor. Para que haya confusión importante, el confusor debe asociarse con ambos, la exposición y el desenlace; si uno de los dos deslizadores está en 1, el crudo y el ajustado coinciden.")


# =============================================================================
# Módulo 9: regresión hacia la media
# =============================================================================
def bio_regresion_media_lab():
    rng = np.random.default_rng(91)
    c = st.columns(2)
    conf = c[0].slider("Confiabilidad de la medición (correlación test-retest)", 0.2, 0.99, 0.6, 0.01, key="brm_r")
    umbral = c[1].slider("Seleccionar pacientes con primera medición ≥", 140, 175, 155, 1, key="brm_u")
    n = 2000
    sd_total = 15
    sd_real = sd_total * math.sqrt(conf)
    sd_err = sd_total * math.sqrt(1 - conf)
    real = rng.normal(135, sd_real, n)
    m1, m2 = real + rng.normal(0, sd_err, n), real + rng.normal(0, sd_err, n)
    sel = m1 >= umbral
    df = pd.DataFrame({"m1": m1, "m2": m2, "grupo": np.where(sel, "Seleccionados", "Resto")}).sample(800, random_state=1)
    ch = alt.Chart(df).mark_circle(size=18, opacity=0.6).encode(x=alt.X("m1:Q", title="Primera medición", scale=alt.Scale(domain=[80, 190])),
                                                                y=alt.Y("m2:Q", title="Segunda medición", scale=alt.Scale(domain=[80, 190])),
                                                                color=alt.Color("grupo:N", scale=alt.Scale(domain=["Resto", "Seleccionados"], range=[GRIS, ROJO])))
    ch += alt.Chart(pd.DataFrame({"a": [80, 190]})).mark_line(color="black", strokeDash=[5, 4]).encode(x="a:Q", y="a:Q")
    _chart(ch, 320)
    m = st.columns(3)
    if sel.sum():
        m[0].metric("Seleccionados", int(sel.sum()))
        m[1].metric("Media en la 1.ª medición", _co(m1[sel].mean(), 1))
        m[2].metric("Media en la 2.ª medición (sin tratar)", _co(m2[sel].mean(), 1), _co(m2[sel].mean() - m1[sel].mean(), 1), delta_color="off")
    _insight("Nadie recibió tratamiento y, aun así, el grupo seleccionado 'mejora'. La caída es mayor cuanto menos confiable es la medición y más extremo el criterio de selección. Un estudio antes-después sin grupo control no puede separar este efecto del de la intervención.")


# =============================================================================
# Módulo 10: regresión logística
# =============================================================================
def bio_logistica_lab():
    c = st.columns(3)
    b0 = c[0].slider("β₀ (intercepto)", -6.0, 2.0, -3.0, 0.1, key="blg_b0")
    b1 = c[1].slider("β₁ (por unidad de X)", -1.0, 1.5, 0.5, 0.05, key="blg_b1")
    x0 = c[2].slider("Valor de X del paciente", 0.0, 12.0, 4.0, 0.5, key="blg_x")
    xs = np.linspace(0, 12, 200)
    p = 1 / (1 + np.exp(-(b0 + b1 * xs)))
    p0 = 1 / (1 + math.exp(-(b0 + b1 * x0)))
    p1 = 1 / (1 + math.exp(-(b0 + b1 * (x0 + 1))))
    ch = _lines(pd.DataFrame({"x": xs, "p": p, "s": "probabilidad"}), "x", "p", "s", "X (por ejemplo, años de exposición)", "Probabilidad del desenlace", {"probabilidad": AZUL})
    ch += alt.Chart(pd.DataFrame({"x": [x0, x0 + 1], "p": [p0, p1]})).mark_circle(size=160, color=ROJO).encode(x="x:Q", y="p:Q")
    _chart(ch, 280)
    m = st.columns(4)
    m[0].metric("OR por unidad de X", _co(math.exp(b1)))
    m[1].metric(f"P(desenlace) con X = {_co(x0, 1)}", _pct(p0))
    m[2].metric("…con una unidad más", _pct(p1))
    m[3].metric("RR de esa unidad", _co(p1 / p0))
    _insight("El OR es el mismo en toda la curva, pero el cambio en la probabilidad y el RR dependen de dónde esté el paciente: en la zona plana inferior el OR y el RR casi coinciden; en la zona media el RR es bastante menor que el OR.")


# =============================================================================
# Módulo 11: sobredispersión
# =============================================================================
def bio_poisson_lab():
    rng = np.random.default_rng(111)
    c = st.columns(2)
    alfa = c[0].slider("Heterogeneidad entre pacientes (α de la binomial negativa)", 0.0, 3.0, 1.0, 0.1, key="bpo_a")
    mu = c[1].slider("Media de eventos por paciente", 0.5, 10.0, 3.0, 0.5, key="bpo_m")
    n = 3000
    lam = rng.gamma(1 / alfa, alfa * mu, n) if alfa > 0 else np.full(n, mu)
    y = rng.poisson(lam)
    k = np.arange(0, int(max(15, np.percentile(y, 99))) + 1)
    obs = np.bincount(y, minlength=len(k))[:len(k)] / n
    pois = np.array([math.exp(-mu) * mu ** i / math.factorial(i) for i in k])
    df = pd.DataFrame({"k": np.r_[k, k], "p": np.r_[obs, pois], "serie": ["Observado"] * len(k) + ["Poisson con la misma media"] * len(k)})
    ch = alt.Chart(df).mark_bar(opacity=0.75).encode(x=alt.X("k:O", title="Número de eventos"), y=alt.Y("p:Q", title="Proporción de pacientes"),
                                                     color=alt.Color("serie:N", scale=alt.Scale(range=[ROJO, AZUL])), xOffset="serie:N")
    _chart(ch, 280)
    m = st.columns(4)
    m[0].metric("Media", _co(y.mean()))
    m[1].metric("Varianza", _co(y.var()))
    m[2].metric("Razón varianza/media", _co(y.var() / y.mean()))
    m[3].metric("Pacientes sin eventos", f"{_pct((y == 0).mean())} (Poisson: {_pct(pois[0])})")
    _insight("Con α = 0 los datos son Poisson y la varianza iguala a la media. Al aumentar la heterogeneidad aparecen más ceros y una cola larga; un modelo de Poisson daría intervalos de confianza demasiado estrechos para estos datos.")


# =============================================================================
# Módulo 12: supervivencia
# =============================================================================
def _km(t, e):
    orden = np.argsort(t)
    t, e = t[orden], e[orden]
    s, xs, ys = 1.0, [0.0], [1.0]
    n = len(t)
    for i, ti in enumerate(t):
        if e[i]:
            xs += [ti, ti]
            ys += [s, s * (1 - 1 / (n - i))]
            s = ys[-1]
    xs.append(t.max()); ys.append(s)
    return np.array(xs), np.array(ys)


def bio_km_lab():
    from statsmodels.duration.survfunc import survdiff
    rng = np.random.default_rng(12)
    c = st.columns(3)
    hr = c[0].slider("Hazard ratio del tratamiento", 0.3, 1.5, 0.6, 0.05, key="bkm_h")
    n = c[1].slider("Pacientes por grupo", 20, 300, 80, 10, key="bkm_n")
    cens = c[2].slider("Pérdidas de seguimiento (%)", 0, 60, 20, 5, key="bkm_c") / 100
    base = 0.08
    t0, t1 = rng.exponential(1 / base, n), rng.exponential(1 / (base * hr), n)
    seg = 36.0
    perd0 = np.where(rng.random(n) < cens, rng.uniform(0, seg, n), seg)
    perd1 = np.where(rng.random(n) < cens, rng.uniform(0, seg, n), seg)
    T = np.r_[np.minimum(t0, perd0), np.minimum(t1, perd1)]
    E = np.r_[t0 <= perd0, t1 <= perd1].astype(int)
    G = np.r_[np.zeros(n), np.ones(n)]
    filas = []
    for g, nom in [(0, "Control"), (1, "Tratamiento")]:
        xs, ys = _km(T[G == g], E[G == g])
        filas.append(pd.DataFrame({"t": xs, "S": ys, "grupo": nom, "o": range(len(xs))}))
    df = pd.concat(filas)
    ch = alt.Chart(df).mark_line(strokeWidth=3, interpolate="step-after").encode(
        x=alt.X("t:Q", title="Meses"), y=alt.Y("S:Q", title="Supervivencia", scale=alt.Scale(domain=[0, 1])),
        color=alt.Color("grupo:N", scale=alt.Scale(domain=["Control", "Tratamiento"], range=[AZUL, ROJO])), order="o:Q")
    _chart(ch, 300)
    chi2, p = survdiff(T, E, G)
    m = st.columns(4)
    m[0].metric("Muertes control / tratamiento", f"{E[G == 0].sum()} / {E[G == 1].sum()}")
    m[1].metric("Censurados", int((E == 0).sum()))
    m[2].metric("Log-rank χ²", _co(chi2))
    m[3].metric("Valor p", _co(p, 4))
    _insight("Con el mismo hazard ratio, más pacientes y menos pérdidas hacen más probable detectar la diferencia. Con HR = 1 las curvas se cruzan al azar y el log-rank solo rechaza en alrededor de 5% de las simulaciones.")


def bio_cox_lab():
    c = st.columns(2)
    hr = c[0].slider("HR al inicio", 0.2, 3.0, 2.0, 0.1, key="bcx_h0")
    hr2 = c[1].slider("HR después del año 1", 0.2, 3.0, 0.5, 0.1, key="bcx_h1")
    t = np.linspace(0, 5, 300)
    h0 = 0.25
    s0 = np.exp(-h0 * t)
    cum1 = np.where(t <= 1, h0 * hr * t, h0 * hr * 1 + h0 * hr2 * (t - 1))
    s1 = np.exp(-cum1)
    df = pd.DataFrame({"t": np.r_[t, t], "S": np.r_[s0, s1], "grupo": ["Control"] * 300 + ["Tratamiento"] * 300})
    _chart(_lines(df, "t", "S", "grupo", "Años", "Supervivencia", {"Control": AZUL, "Tratamiento": ROJO}), 280)
    trap = getattr(np, "trapezoid", None) or np.trapz
    rmst0, rmst1 = trap(s0, t), trap(s1, t)
    m = st.columns(3)
    m[0].metric("Supervivencia a 5 años: control / tratamiento", f"{_pct(s0[-1])} / {_pct(s1[-1])}")
    m[1].metric("Media restringida a 5 años (diferencia)", f"{_co(rmst1 - rmst0)} años")
    m[2].metric("¿Riesgos proporcionales?", "Sí" if abs(hr - hr2) < 0.05 else "No")
    _insight("Si los dos HR son iguales, un solo número resume el efecto. Si el tratamiento es dañino al principio y protector después (como una cirugía), las curvas se cruzan y un HR promedio puede acercarse a 1 aunque el efecto sea grande en cada periodo. La media restringida de supervivencia resume el balance sin ese supuesto.")


# =============================================================================
# Módulo 14: intención de tratar
# =============================================================================
def bio_itt_lab():
    rng = np.random.default_rng(14)
    c = st.columns(3)
    efecto = c[0].slider("RR real del tratamiento", 0.5, 1.2, 1.0, 0.05, key="bit_e")
    ab_g = c[1].slider("Abandono del tratamiento en pacientes graves (%)", 0, 80, 60, 5, key="bit_g") / 100
    ab_l = c[2].slider("Abandono en pacientes leves (%)", 0, 80, 5, 5, key="bit_l") / 100
    N = 4000
    grave = rng.binomial(1, 0.4, N)
    asig = rng.permutation(np.repeat([1, 0], N // 2))
    abandona = (asig == 1) & (rng.random(N) < np.where(grave == 1, ab_g, ab_l))
    recibe = (asig == 1) & ~abandona
    p = (0.08 + 0.35 * grave) * np.where(recibe, efecto, 1.0)
    y = rng.binomial(1, np.clip(p, 0, 1))
    itt = y[asig == 1].mean() / y[asig == 0].mean()
    pp = y[(asig == 1) & ~abandona].mean() / y[asig == 0].mean()
    at = y[recibe].mean() / y[~recibe].mean()
    _chart(_bars({"Real": efecto, "Intención de tratar": itt, "Por protocolo": pp, "Según lo recibido": at}, "RR de muerte", ",.2f"), 260)
    m = st.columns(3)
    m[0].metric("Abandonaron el tratamiento", int(abandona.sum()))
    m[1].metric("% de graves entre tratados que siguieron", _pct(grave[(asig == 1) & ~abandona].mean()))
    m[2].metric("% de graves en el control", _pct(grave[asig == 0].mean()))
    _insight("Si los graves abandonan más, el análisis por protocolo compara tratados más sanos con un control completo y fabrica un beneficio. El ITT se diluye hacia 1 cuando hay abandonos, pero no inventa efectos. Con abandonos iguales en graves y leves, el sesgo del análisis por protocolo desaparece.")


# =============================================================================
# Módulo 15: metaanálisis
# =============================================================================
def bio_meta_lab():
    c = st.columns(3)
    k = c[0].slider("Número de estudios", 3, 30, 10, 1, key="bme_k")
    tau = c[1].slider("Heterogeneidad real τ (en ln OR)", 0.0, 0.8, 0.2, 0.05, key="bme_t")
    sem = c[2].number_input("Semilla", 1, 999, 7, key="bme_s")
    rng = np.random.default_rng(int(sem))
    mu = math.log(1.5)
    n = rng.integers(60, 1500, k)
    se = 2 / np.sqrt(n)
    theta = rng.normal(mu, tau, k)
    y = rng.normal(theta, se)
    w = 1 / se ** 2
    f = np.sum(w * y) / w.sum(); sf = 1 / math.sqrt(w.sum())
    Q = np.sum(w * (y - f) ** 2)
    I2 = max(0, (Q - (k - 1)) / Q) if Q > 0 else 0
    t2 = max(0, (Q - (k - 1)) / (w.sum() - np.sum(w ** 2) / w.sum()))
    ws = 1 / (se ** 2 + t2)
    r = np.sum(ws * y) / ws.sum(); sr = 1 / math.sqrt(ws.sum())
    df = pd.DataFrame({"Estudio": [f"E{i + 1:02d}" for i in range(k)], "OR": np.exp(y), "lo": np.exp(y - 1.96 * se), "hi": np.exp(y + 1.96 * se), "peso": w / w.sum()})
    df = pd.concat([df, pd.DataFrame({"Estudio": ["Fijo", "Aleatorios"], "OR": [math.exp(f), math.exp(r)],
                                      "lo": [math.exp(f - 1.96 * sf), math.exp(r - 1.96 * sr)], "hi": [math.exp(f + 1.96 * sf), math.exp(r + 1.96 * sr)], "peso": [0.3, 0.3]})])
    df["tipo"] = np.where(df.Estudio.isin(["Fijo", "Aleatorios"]), "Combinado", "Estudio")
    orden = list(df.Estudio)
    base = alt.Chart(df).encode(y=alt.Y("Estudio:N", sort=orden, title=None))
    ch = base.mark_rule(strokeWidth=2).encode(x=alt.X("lo:Q", title="OR (escala log)", scale=alt.Scale(type="log", domain=[0.3, 8], clamp=True)), x2="hi:Q",
                                              color=alt.Color("tipo:N", scale=alt.Scale(domain=["Estudio", "Combinado"], range=[GRIS, ROJO]), legend=None))
    ch += base.mark_square().encode(x="OR:Q", size=alt.Size("peso:Q", legend=None, scale=alt.Scale(range=[30, 400])),
                                    color=alt.Color("tipo:N", scale=alt.Scale(domain=["Estudio", "Combinado"], range=[AZUL, ROJO]), legend=None))
    ch += alt.Chart(pd.DataFrame({"x": [1]})).mark_rule(color="black").encode(x="x:Q")
    _chart(ch, max(220, 22 * (k + 2)))
    m = st.columns(4)
    m[0].metric("OR efecto fijo", f"{_co(math.exp(f))} ({_co(math.exp(f - 1.96 * sf))}–{_co(math.exp(f + 1.96 * sf))})")
    m[1].metric("OR efectos aleatorios", f"{_co(math.exp(r))} ({_co(math.exp(r - 1.96 * sr))}–{_co(math.exp(r + 1.96 * sr))})")
    m[2].metric("I²", _pct(I2, 0))
    m[3].metric("τ² estimado", _co(t2, 3))
    _insight("El OR real es 1,5. Sin heterogeneidad (τ = 0), ambos modelos coinciden. Al aumentar τ, el modelo de efectos aleatorios ensancha su intervalo y reparte más peso a los estudios pequeños; el de efecto fijo mantiene un intervalo falsamente estrecho.")


# =============================================================================
# Módulo 16: puntaje de propensión
# =============================================================================
def bio_propension_lab():
    rng = np.random.default_rng(16)
    c = st.columns(3)
    conf = c[0].slider("Fuerza de la confusión por gravedad", 0.0, 2.0, 1.2, 0.1, key="bpp_c")
    efecto = c[1].slider("Efecto real del tratamiento (puntos)", -10.0, 5.0, -4.0, 0.5, key="bpp_e")
    no_medido = c[2].checkbox("Hay un confusor que no se midió", value=False, key="bpp_u")
    N = 5000
    grav = rng.normal(0, 1, N)
    u = rng.normal(0, 1, N)
    ps_real = 1 / (1 + np.exp(-(conf * grav + (conf * u if no_medido else 0))))
    t = rng.binomial(1, ps_real)
    y = 50 + efecto * t + 6 * grav + (6 * u if no_medido else 0) + rng.normal(0, 5, N)
    from sklearn.linear_model import LogisticRegression
    ps = LogisticRegression().fit(grav.reshape(-1, 1), t).predict_proba(grav.reshape(-1, 1))[:, 1]
    ps = np.clip(ps, 0.01, 0.99)
    w = np.where(t == 1, 1 / ps, 1 / (1 - ps))
    crudo = y[t == 1].mean() - y[t == 0].mean()
    iptw = np.average(y[t == 1], weights=w[t == 1]) - np.average(y[t == 0], weights=w[t == 0])

    def smd(x, ww):
        m1, m0 = np.average(x[t == 1], weights=ww[t == 1]), np.average(x[t == 0], weights=ww[t == 0])
        return (m1 - m0) / math.sqrt((x[t == 1].var() + x[t == 0].var()) / 2)

    _chart(_bars({"Real": efecto, "Diferencia cruda": crudo, "IPTW": iptw}, "Diferencia en el desenlace", ",.2f"), 250)
    m = st.columns(3)
    m[0].metric("SMD de gravedad antes", _co(smd(grav, np.ones(N))))
    m[1].metric("SMD de gravedad después", _co(smd(grav, w)))
    m[2].metric("Peso máximo", _co(w.max(), 1))
    _insight("Los pacientes graves reciben más el tratamiento y tienen peores resultados: la comparación cruda hace parecer dañino un tratamiento útil. IPTW balancea la gravedad y recupera el efecto real. Si hay un confusor no medido, el balance de lo medido sigue siendo perfecto, pero el estimado vuelve a estar sesgado.")


SIMULADORES.update({
    "bio_estandarizacion_lab": bio_estandarizacion_lab, "bio_rr_or_lab": bio_rr_or_lab, "bio_diagnostico_lab": bio_diagnostico_lab,
    "bio_roc_lab": bio_roc_lab, "bio_ic_proporcion_lab": bio_ic_proporcion_lab, "bio_dmci_lab": bio_dmci_lab,
    "bio_muestra_lab": bio_muestra_lab, "bio_simpson_lab": bio_simpson_lab, "bio_confusion_lab": bio_confusion_lab,
    "bio_regresion_media_lab": bio_regresion_media_lab, "bio_logistica_lab": bio_logistica_lab, "bio_poisson_lab": bio_poisson_lab,
    "bio_km_lab": bio_km_lab, "bio_cox_lab": bio_cox_lab, "bio_itt_lab": bio_itt_lab, "bio_meta_lab": bio_meta_lab,
    "bio_propension_lab": bio_propension_lab,
})
