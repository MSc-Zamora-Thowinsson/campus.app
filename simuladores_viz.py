"""Laboratorios interactivos del curso de Visualización de Datos."""
import functools

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from simuladores import SIMULADORES, _chart, _insight, AZUL, ROJO, VERDE, NARANJA, GRIS
from simuladores_xl import _tienda, _co as _num, _pct, _df

GRIS_CL = "#d1d5db"


@functools.lru_cache(maxsize=1)
def _wage():
    import wooldridge
    return wooldridge.data("wage1")[["wage", "educ", "exper", "female"]].copy()


@functools.lru_cache(maxsize=1)
def _co2_anual():
    import statsmodels.api as sm
    s = sm.datasets.co2.load_pandas().data["co2"].resample("MS").mean().interpolate()
    a = s.groupby(s.index.year).mean()
    return a[(a.index >= 1959) & (a.index <= 2001)]


@functools.lru_cache(maxsize=1)
def _anscombe():
    from content.visualizacion._datos import ANSCOMBE
    ns = {}
    exec(ANSCOMBE, ns)
    return ns["anscombe"]


@functools.lru_cache(maxsize=1)
def _geo():
    from content.visualizacion._datos import CIUDADES
    ns = {"pd": pd}
    exec(CIUDADES, ns)
    return ns["ciudades_geo"]


def _fijo(ch):
    try:
        st.altair_chart(ch, width="content")
    except TypeError:  # versiones antiguas de Streamlit
        st.altair_chart(ch, use_container_width=False)


def _lum(hexa):
    rgb = np.array([int(hexa[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    return float(0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2])


def _contraste(a, b):
    la, lb = sorted([_lum(a), _lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


# Matrices de Machado, Oliveira y Fernandes (2009), severidad 1.0
_CVD = {
    "Deuteranopia": np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]),
    "Protanopia": np.array([[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]]),
    "Tritanopia": np.array([[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]),
}


def _simular(hexa, tipo):
    if tipo == "Visión típica":
        return hexa
    rgb = np.array([int(hexa[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    out = np.clip(_CVD[tipo] @ lin, 0, 1)
    srgb = np.where(out <= 0.0031308, 12.92 * out, 1.055 * out ** (1 / 2.4) - 0.055)
    return "#%02x%02x%02x" % tuple(int(round(c * 255)) for c in srgb)


# =============================================================================
# Módulo 1
# =============================================================================
def vz_anscombe_lab():
    a = _anscombe()
    conj = st.radio("Conjunto", ["I", "II", "III", "IV"], horizontal=True, key="vzans_c")
    quitar = st.checkbox("Quitar el punto más alejado de la recta", key="vzans_q")
    g = a[a.conjunto == conj].copy()
    if quitar:
        res = np.abs(g["y"] - (3 + 0.5 * g["x"]))
        g = g.drop(res.idxmax())
    b, c0 = np.polyfit(g["x"], g["y"], 1)
    r = g["x"].corr(g["y"]) if g["x"].std() > 0 else float("nan")
    m = st.columns(4)
    m[0].metric("Media de y", _num(g["y"].mean(), 2))
    m[1].metric("Correlación", "indefinida" if np.isnan(r) else _num(r, 3))
    m[2].metric("Pendiente", _num(b, 3))
    m[3].metric("Intercepto", _num(c0, 2))
    xs = pd.DataFrame({"x": [2, 20]})
    xs["y"] = c0 + b * xs["x"]
    pts = alt.Chart(g).mark_circle(size=90, color=AZUL).encode(x=alt.X("x:Q", scale=alt.Scale(domain=[2, 20])), y=alt.Y("y:Q", scale=alt.Scale(domain=[2, 14])))
    _chart(pts + alt.Chart(xs).mark_line(color=ROJO).encode(x="x:Q", y="y:Q"), 320)
    if quitar and conj == "III":
        _insight("Sin el atípico, los 10 puntos restantes caen sobre una recta perfecta con otra pendiente: un solo dato movía todo el resumen.")
    elif quitar and conj == "IV":
        _insight("Sin el punto de x = 19 todos los x valen 8: no hay variación en x y la relación desaparece. Toda la correlación venía de un dato.")
    else:
        _insight("Con los cuatro conjuntos completos, las cuatro métricas casi no cambian. Solo el gráfico revela la diferencia.")


# =============================================================================
# Módulo 2
# =============================================================================
def vz_circular_lab():
    v, _ = _tienda()
    c = v.groupby("categoria")["valor"].sum()
    p = (100 * c / c.sum()).round(1)
    tipo = st.radio("Tipo de gráfico", ["Circular", "Barras ordenadas"], horizontal=True, key="vzcir_t")
    df = p.reset_index(name="pct")
    if tipo == "Circular":
        ch = alt.Chart(df).mark_arc(stroke="white").encode(theta="pct:Q", color=alt.Color("categoria:N", scale=alt.Scale(scheme="tableau10")), tooltip=["categoria", "pct"])
    else:
        ch = alt.Chart(df).mark_bar(color=AZUL).encode(y=alt.Y("categoria:N", sort="-x", title=None), x=alt.X("pct:Q", title="% de las ventas"))
        ch = ch + ch.mark_text(align="left", dx=4).encode(text=alt.Text("pct:Q", format=".1f"))
    _chart(ch, 300)
    est = st.slider("Sin mirar los números: ¿cuántos puntos porcentuales le saca Bebidas a Lácteos?", 0.0, 10.0, 1.0, 0.5, key="vzcir_e")
    real = p["Bebidas"] - p["Lácteos"]
    if st.button("Comprobar", key="vzcir_b"):
        err = abs(est - real)
        (st.success if err <= 1 else st.warning)(f"La diferencia real es {_num(real, 2)} puntos; su error fue de {_num(err, 2)} puntos.")
    _insight("Con barras ordenadas se comparan longitudes desde una base común; en el circular hay que comparar ángulos, que el ojo estima peor (Cleveland y McGill, 1984).")


# =============================================================================
# Módulo 4
# =============================================================================
def vz_contraste_lab():
    c1, c2 = st.columns(2)
    fg = c1.color_picker("Color del texto", "#9ca3af", key="vzcon_f")
    bg = c2.color_picker("Color del fondo", "#ffffff", key="vzcon_b")
    r = _contraste(fg, bg)
    st.markdown(f'<div style="background:{bg};color:{fg};padding:18px;border-radius:8px;border:1px solid #e5e7eb;font-size:18px">'
                f'Ventas de diciembre: 21,5 millones <span style="font-size:13px">(texto pequeño de nota)</span></div>', unsafe_allow_html=True)
    m = st.columns(3)
    m[0].metric("Razón de contraste", f"{_num(r, 2)} : 1")
    m[1].metric("Texto normal (≥ 4,5)", "Cumple" if r >= 4.5 else "No cumple")
    m[2].metric("Texto grande (≥ 3)", "Cumple" if r >= 3 else "No cumple")
    _insight("WCAG 2.1 nivel AA exige 4,5 : 1 para texto normal y 3 : 1 para texto grande y elementos gráficos. El gris claro sobre blanco, muy común en gráficos, suele fallar.")


def vz_daltonismo_lab():
    paletas = {"Rojo y verde": ["#dc2626", "#16a34a"], "Azul y naranja": ["#2563eb", "#f97316"],
               "Tableau 10 (5 colores)": ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f"],
               "Okabe-Ito (5 colores)": ["#E69F00", "#56B4E9", "#009E73", "#0072B2", "#D55E00"]}
    pal = st.selectbox("Paleta", list(paletas), key="vzdal_p")
    tipo = st.radio("Simular", ["Visión típica", "Deuteranopia", "Protanopia", "Tritanopia"], horizontal=True, key="vzdal_t")
    cols = [_simular(c, tipo) for c in paletas[pal]]
    v, _ = _tienda()
    t = v[v.categoria.isin(["Café", "Aseo", "Snacks", "Bebidas", "Lácteos"][:len(cols)])].groupby(["mes", "categoria"])["valor"].sum().reset_index()
    cats = sorted(t.categoria.unique())
    ch = alt.Chart(t).mark_line(strokeWidth=3).encode(x=alt.X("mes:O", title="Mes"), y=alt.Y("valor:Q", title="Ventas"),
                                                      color=alt.Color("categoria:N", scale=alt.Scale(domain=cats, range=cols)))
    _chart(ch, 300)
    dif = min(abs(_lum(a) - _lum(b)) for i, a in enumerate(cols) for b in cols[i + 1:])
    st.caption(f"Menor diferencia de luminancia entre dos colores de la paleta simulada: {_num(dif, 3)}")
    _insight("Si dos colores quedan con luminancia casi igual al simular, la gráfica depende solo del tono: agregue etiquetas directas, marcadores distintos o cambie la paleta.")


# =============================================================================
# Módulo 6
# =============================================================================
def vz_bins_lab():
    w = _wage()
    var = st.radio("Variable", ["Salario por hora", "log(salario)"], horizontal=True, key="vzbin_v")
    x = w["wage"] if var.startswith("Salario") else np.log(w["wage"])
    fd = int(np.ceil((x.max() - x.min()) / (2 * (x.quantile(.75) - x.quantile(.25)) * len(x) ** (-1 / 3))))
    k = st.slider("Número de intervalos", 3, 120, fd, key="vzbin_k")
    h, e = np.histogram(x, bins=k)
    df = pd.DataFrame({"desde": e[:-1], "hasta": e[1:], "n": h})
    ch = alt.Chart(df).mark_bar(color=AZUL).encode(x=alt.X("desde:Q", title=var), x2="hasta:Q", y=alt.Y("n:Q", title="Trabajadores"))
    _chart(ch, 300)
    st.caption(f"Ancho del intervalo: {_num(e[1] - e[0], 3)} · regla de Freedman–Diaconis: {fd} intervalos · asimetría: {_num(x.skew(), 2)}")
    _insight("Con muy pocos intervalos desaparece la forma; con demasiados aparece ruido. La transformación logarítmica reduce la asimetría de 2,01 a 0,39.")


# =============================================================================
# Módulo 7
# =============================================================================
def vz_jitter_lab():
    w = _wage()
    c1, c2, c3 = st.columns(3)
    jit = c1.slider("Jitter (años)", 0.0, 0.45, 0.0, 0.05, key="vzjit_j")
    alfa = c2.slider("Opacidad", 0.05, 1.0, 1.0, 0.05, key="vzjit_a")
    media = c3.checkbox("Mostrar media por nivel", key="vzjit_m")
    rng = np.random.default_rng(7)
    d = w.assign(educ_j=w["educ"] + rng.uniform(-jit, jit, len(w)))
    ch = alt.Chart(d).mark_circle(size=30, color=AZUL, opacity=alfa).encode(x=alt.X("educ_j:Q", title="Años de educación"), y=alt.Y("wage:Q", title="Dólares por hora"))
    if media:
        m = w.groupby("educ")["wage"].mean().reset_index()
        ch = ch + alt.Chart(m).mark_line(color=ROJO, strokeWidth=3).encode(x="educ:Q", y="wage:Q")
    _chart(ch, 330)
    pos = w.groupby(["educ", "wage"]).size()
    st.caption(f"{len(w)} trabajadores ocupan solo {len(pos)} posiciones distintas; la más repetida tiene {pos.max()} personas.")
    _insight("El jitter separa los puntos superpuestos y la transparencia muestra la densidad. Hay que avisar al lector que el desplazamiento es artificial.")


# =============================================================================
# Módulo 8
# =============================================================================
def vz_aspecto_lab():
    a = _co2_anual().reset_index()
    a.columns = ["año", "ppm"]
    c1, c2, c3 = st.columns(3)
    ancho = c1.slider("Ancho (px)", 150, 700, 600, 25, key="vzasp_w")
    alto = c2.slider("Alto (px)", 120, 450, 250, 10, key="vzasp_h")
    cero = c3.checkbox("Eje vertical desde 0", key="vzasp_0")
    ch = alt.Chart(a).mark_line(color=AZUL, strokeWidth=3).encode(
        x=alt.X("año:Q", axis=alt.Axis(format="d"), title="Año"),
        y=alt.Y("ppm:Q", scale=alt.Scale(zero=cero), title="CO₂ (ppm)")).properties(width=ancho, height=alto)
    _fijo(ch.configure_axis(labelFontSize=12, titleFontSize=13))
    alt_ratio = ancho / alto
    _insight(f"Proporción ancho/alto: {_num(alt_ratio, 2)}. Los datos son los mismos (de 316 a 371 ppm); la sensación de urgencia la pone la forma. "
             "Cleveland propuso elegir la proporción para que las pendientes importantes queden cerca de 45°.")


def vz_base100_lab():
    v, _ = _tienda()
    t = v.pivot_table(index="mes", columns="ciudad", values="valor", aggfunc="sum")
    sel = st.multiselect("Ciudades", list(t.columns), default=["Bogotá", "Cali"], key="vzb100_c")
    modo = st.radio("Mostrar", ["Niveles (millones)", "Índice (enero = 100)"], horizontal=True, key="vzb100_m")
    if not sel:
        st.warning("Seleccione al menos una ciudad.")
        return
    d = t[sel] / 1e6 if modo.startswith("Niveles") else 100 * t[sel] / t[sel].iloc[0]
    d = d.reset_index().melt("mes", var_name="ciudad", value_name="valor")
    ch = alt.Chart(d).mark_line(point=True, strokeWidth=2.5).encode(x=alt.X("mes:O", title="Mes"), y=alt.Y("valor:Q", title=modo), color="ciudad:N")
    if not modo.startswith("Niveles"):
        ch = ch + alt.Chart(pd.DataFrame({"y": [100]})).mark_rule(color=GRIS).encode(y="y:Q")
    _chart(ch, 320)
    dic = (100 * t[sel].iloc[-1] / t[sel].iloc[0]).round(0)
    st.caption("Índice de diciembre: " + " · ".join(f"{c} {int(x)}" for c, x in dic.items()))
    _insight("En niveles, la ciudad pequeña se ve plana; en índice todas parten de 100 y se compara el crecimiento, sin recurrir al doble eje.")


# =============================================================================
# Módulo 9
# =============================================================================
def vz_slope_lab():
    v, _ = _tienda()
    c1, c2 = st.columns(2)
    dim = c1.selectbox("Comparar", ["ciudad", "categoria", "canal"], key="vzslo_d")
    corte = c2.select_slider("Periodo A: meses 1 a…", options=list(range(1, 12)), value=6, key="vzslo_m")
    v = v.assign(periodo=np.where(v["mes"] <= corte, "A", "B"))
    s = v.pivot_table(index=dim, columns="periodo", values="valor", aggfunc="sum")
    s = s.div(s.sum())  # participación, porque los periodos tienen distinta duración
    d = (100 * s).reset_index().melt(dim, var_name="periodo", value_name="part")
    d["sube"] = d[dim].map((s["B"] > s["A"]).to_dict()).map({True: "gana participación", False: "pierde participación"})
    base = alt.Chart(d).encode(x=alt.X("periodo:N", title=None, axis=alt.Axis(labelAngle=0)), y=alt.Y("part:Q", title="% de las ventas del periodo"),
                               color=alt.Color("sube:N", scale=alt.Scale(domain=["gana participación", "pierde participación"], range=[AZUL, GRIS])), detail=f"{dim}:N")
    lab = alt.Chart(d[d.periodo == "B"]).mark_text(align="left", dx=8).encode(x="periodo:N", y="part:Q", text=f"{dim}:N")
    _chart(base.mark_line(point=True, strokeWidth=2.5) + lab, 340)
    cambio = (100 * (s["B"] - s["A"])).sort_values()
    st.caption("Cambio en puntos porcentuales: " + " · ".join(f"{k} {v:+.1f}".replace(".", ",") for k, v in cambio.items()))
    _insight("Como los periodos pueden tener distinta duración, se comparan participaciones y no totales. El slope chart resalta quién gana y quién pierde.")


def vz_resalte_lab():
    v, _ = _tienda()
    t = v.groupby(["mes", "ciudad"])["valor"].sum().reset_index()
    t["valor"] = t["valor"] / 1e6
    modo = st.radio("Estrategia de color", ["Un color por ciudad", "Gris + resalte"], horizontal=True, key="vzres_m")
    foco = st.selectbox("Ciudad a resaltar", sorted(t.ciudad.unique()), index=1, key="vzres_c", disabled=modo.startswith("Un color"))
    if modo.startswith("Un color"):
        ch = alt.Chart(t).mark_line(strokeWidth=2).encode(x=alt.X("mes:O", title="Mes"), y=alt.Y("valor:Q", title="Millones"), color="ciudad:N")
    else:
        t["grupo"] = np.where(t["ciudad"] == foco, foco, "otras")
        ch = alt.Chart(t).mark_line().encode(x=alt.X("mes:O", title="Mes"), y=alt.Y("valor:Q", title="Millones"), detail="ciudad:N",
                                             color=alt.Color("grupo:N", scale=alt.Scale(domain=[foco, "otras"], range=[AZUL, GRIS_CL]), legend=None),
                                             strokeWidth=alt.condition(alt.datum.grupo == foco, alt.value(3.5), alt.value(1.5)))
        ult = t[(t.mes == 12) & (t.ciudad == foco)]
        ch = ch + alt.Chart(ult).mark_text(align="left", dx=6, color=AZUL, fontWeight="bold").encode(x="mes:O", y="valor:Q", text="ciudad:N")
    _chart(ch, 320)
    _insight("Con seis colores, el lector va y vuelve a la leyenda. Con gris y un solo color, la mirada va directo a la serie del mensaje.")


# =============================================================================
# Módulo 13
# =============================================================================
def vz_mapa_lab():
    v, _ = _tienda()
    clientes = v.groupby("ciudad")["cliente_id"].nunique()
    g = _geo().set_index("ciudad")
    g["ventas"] = v.groupby("ciudad")["valor"].sum()
    g["por_cliente"] = g["ventas"] / clientes
    g = g.reset_index()
    met = st.radio("Medida", ["Ventas totales", "Ventas por cliente"], horizontal=True, key="vzmap_m")
    col = "ventas" if met == "Ventas totales" else "por_cliente"
    ch = alt.Chart(g).mark_circle(opacity=0.7, color=AZUL, stroke="#1e3a8a").encode(
        x=alt.X("lon:Q", scale=alt.Scale(domain=[-79, -71]), title="Longitud"), y=alt.Y("lat:Q", scale=alt.Scale(domain=[2, 13]), title="Latitud"),
        size=alt.Size(f"{col}:Q", scale=alt.Scale(range=[80, 2500]), legend=None), tooltip=["ciudad", alt.Tooltip(f"{col}:Q", format=",.0f")])
    txt = alt.Chart(g).mark_text(align="left", dx=14, fontSize=11).encode(x="lon:Q", y="lat:Q", text="ciudad:N")
    _fijo((ch + txt).properties(width=380, height=480))
    orden = g.sort_values(col, ascending=False)["ciudad"].tolist()
    st.caption("Orden: " + " > ".join(orden))
    _insight("En totales lideran Bogotá y Barranquilla, donde hay más clientes; por cliente lidera Cartagena y Barranquilla cae al quinto lugar.")


def vz_clasificacion_lab():
    rng = np.random.default_rng(13)
    vals = np.sort(np.r_[rng.lognormal(2.3, 0.35, 28), [30, 38, 46, 60]])
    c1, c2 = st.columns(2)
    met = c1.radio("Método", ["Intervalos iguales", "Cuantiles", "Cortes con significado"], key="vzcla_m")
    k = c2.slider("Clases", 3, 7, 5, key="vzcla_k")
    if met == "Intervalos iguales":
        cortes = np.linspace(vals.min(), vals.max(), k + 1)
    elif met == "Cuantiles":
        cortes = np.quantile(vals, np.linspace(0, 1, k + 1))
    else:
        prom = vals.mean()
        cortes = np.r_[vals.min(), np.linspace(prom * 0.6, prom * 1.6, k - 1), vals.max()]
    cls = np.clip(np.searchsorted(cortes, vals, side="right") - 1, 0, k - 1)
    df = pd.DataFrame({"region": [f"R{i + 1:02d}" for i in range(len(vals))], "fila": np.arange(len(vals)) // 8, "col": np.arange(len(vals)) % 8,
                       "tasa": vals.round(1), "clase": cls + 1})
    ch = alt.Chart(df).mark_rect(stroke="white", strokeWidth=2).encode(
        x=alt.X("col:O", axis=None), y=alt.Y("fila:O", axis=None), color=alt.Color("clase:O", scale=alt.Scale(scheme="blues"), title="Clase"),
        tooltip=["region", "tasa", "clase"])
    _chart(ch + alt.Chart(df).mark_text(fontSize=10).encode(x="col:O", y="fila:O", text="tasa:Q", color=alt.condition(alt.datum.clase > k / 2, alt.value("white"), alt.value("black"))), 260)
    st.caption("Cortes: " + " | ".join(_num(c, 1) for c in cortes) + " · regiones por clase: " + " · ".join(str(x) for x in np.bincount(cls, minlength=k)))
    _insight("32 regiones simuladas (mapa de mosaicos) con una tasa sesgada. Con intervalos iguales casi todas quedan en la primera clase; con cuantiles cada clase tiene las mismas regiones, aunque junte valores muy distintos.")


# =============================================================================
# Módulos 14 y 15
# =============================================================================
def vz_makeover_lab():
    v, _ = _tienda()
    c = (v.groupby("ciudad")["valor"].sum() / 1e6).round(1).reset_index()
    st.markdown("Active los pasos en orden y observe cómo cambia el mensaje:")
    cols = st.columns(5)
    ordenar = cols[0].checkbox("1. Ordenar", key="vzmak_o")
    horiz = cols[1].checkbox("2. Horizontal", key="vzmak_h")
    gris = cols[2].checkbox("3. Gris + resalte", key="vzmak_g")
    etiq = cols[3].checkbox("4. Etiquetas", key="vzmak_e")
    titulo = cols[4].checkbox("5. Título", key="vzmak_t")
    sort = "-y" if not horiz else "-x"
    cat = alt.X("ciudad:N", sort=sort if ordenar else None, title=None, axis=alt.Axis(labelAngle=0)) if not horiz else alt.Y("ciudad:N", sort=sort if ordenar else None, title=None)
    val = alt.Y("valor:Q", title="Millones", axis=None if etiq else alt.Axis()) if not horiz else alt.X("valor:Q", title="Millones", axis=None if etiq else alt.Axis())
    color = alt.condition(alt.datum.ciudad == "Bogotá", alt.value(AZUL), alt.value(GRIS_CL)) if gris else alt.Color("ciudad:N", legend=None)
    enc = {"x": cat, "y": val} if not horiz else {"y": cat, "x": val}
    ch = alt.Chart(c).mark_bar().encode(color=color, **enc)
    if etiq:
        ch = ch + alt.Chart(c).mark_text(**({"dy": -8} if not horiz else {"align": "left", "dx": 4})).encode(text=alt.Text("valor:Q", format=".1f"), **enc)
    ch = ch.properties(title="Bogotá y Barranquilla suman el 55% de las ventas" if titulo else "Ventas por ciudad")
    _chart(ch, 300)
    hechos = sum([ordenar, horiz, gris, etiq, titulo])
    _insight(f"Pasos aplicados: {hechos} de 5. El dato no cambió; cambió cuánto esfuerzo le cuesta al lector encontrar la conclusión.")


def vz_kpi_lab():
    v, _ = _tienda()
    ciudad = st.selectbox("Ciudad", sorted(v.ciudad.unique()), index=1, key="vzkpi_c")
    meta = st.number_input("Meta de ventas de diciembre (millones)", 1.0, 15.0, 6.0, 0.5, key="vzkpi_m")
    c = v[v.ciudad == ciudad]
    dic, nov = c.loc[c.mes == 12, "valor"].sum(), c.loc[c.mes == 11, "valor"].sum()
    m = st.columns(4)
    m[0].metric("Ventas del año", f"{_num(c['valor'].sum() / 1e6, 1)} M")
    m[1].metric("Participación en la cadena", _pct(c["valor"].sum() / v["valor"].sum()))
    m[2].metric("Ticket medio", _num(c["valor"].mean(), 0), f"{_num(100 * (c['valor'].mean() / v['valor'].mean() - 1), 1)}% vs cadena")
    m[3].metric("Diciembre", f"{_num(dic / 1e6, 2)} M", f"{_num(100 * (dic / nov - 1), 1)}% vs nov")
    bl = pd.DataFrame({"banda": ["malo", "aceptable", "bueno"], "hasta": [meta * 0.8, meta, meta * 1.3]})
    b = (alt.Chart(bl).mark_bar(size=34).encode(x=alt.X("hasta:Q", title="Millones", stack=None), color=alt.Color("banda:N", scale=alt.Scale(domain=["bueno", "aceptable", "malo"], range=["#e5e7eb", "#d1d5db", "#9ca3af"]), legend=None), order=alt.Order("hasta:Q", sort="descending"))
         + alt.Chart(pd.DataFrame({"v": [dic / 1e6]})).mark_bar(size=12, color="#1e3a8a").encode(x="v:Q")
         + alt.Chart(pd.DataFrame({"m": [meta]})).mark_tick(color=ROJO, thickness=4, size=40).encode(x="m:Q"))
    _chart(b.properties(title=f"Diciembre frente a la meta: {_pct(dic / 1e6 / meta, 0)}"), 110)
    _insight("Cada indicador tiene una comparación: con la cadena, con el mes anterior o con la meta. Un número solo no permite saber si es bueno o malo.")


# =============================================================================
# Módulo 16
# =============================================================================
def vz_eje_lab():
    c1, c2 = st.columns(2)
    a = c1.number_input("Sucursal A (millones)", 1.0, 1000.0, 98.0, 1.0, key="vzeje_a")
    b = c2.number_input("Sucursal B (millones)", 1.0, 1000.0, 100.0, 1.0, key="vzeje_b")
    lo = min(a, b)
    base = st.slider("El eje vertical empieza en", 0.0, float(lo) * 0.999, 0.0, float(lo) / 200, key="vzeje_0")
    df = pd.DataFrame({"sucursal": ["A", "B"], "v": [a, b]})
    ch = alt.Chart(df).mark_bar(clip=True).encode(x=alt.X("sucursal:N", axis=alt.Axis(labelAngle=0)), y=alt.Y("v:Q", scale=alt.Scale(domain=[base, max(a, b) * 1.02]), title="Millones"),
                                                  color=alt.Color("sucursal:N", scale=alt.Scale(range=[GRIS, AZUL]), legend=None))
    _chart(ch, 300)
    ef_datos = max(a, b) / min(a, b) - 1
    ef_graf = (max(a, b) - base) / (min(a, b) - base) - 1
    m = st.columns(3)
    m[0].metric("Diferencia en los datos", _pct(ef_datos))
    m[1].metric("Diferencia que se ve", _pct(ef_graf))
    m[2].metric("Factor de mentira", _num(ef_graf / ef_datos, 1) if ef_datos > 0 else "—")
    _insight("Tufte: factor de mentira = efecto en el gráfico / efecto en los datos. En barras, cualquier base distinta de cero lo aleja de 1.")


def vz_bootstrap_lab():
    v, _ = _tienda()
    c1, c2 = st.columns(2)
    ciudad = c1.selectbox("Ciudad", sorted(v.ciudad.unique()), key="vzboo_c")
    B = c2.select_slider("Remuestreos", [100, 500, 1000, 2000, 5000], value=2000, key="vzboo_b")
    x = v.loc[v.ciudad == ciudad, "valor"].to_numpy()
    rng = np.random.default_rng(16)
    boot = rng.choice(x, size=(B, len(x)), replace=True).mean(axis=1)
    li, ls = np.percentile(boot, [2.5, 97.5])
    df = pd.DataFrame({"media": boot})
    h = alt.Chart(df).mark_bar(color=AZUL, opacity=0.7).encode(x=alt.X("media:Q", bin=alt.Bin(maxbins=40), title="Ticket medio remuestreado"), y=alt.Y("count()", title="Frecuencia"))
    r = alt.Chart(pd.DataFrame({"x": [li, ls]})).mark_rule(color=ROJO, strokeWidth=2, strokeDash=[5, 3]).encode(x="x:Q")
    _chart(h + r, 280)
    m = st.columns(4)
    m[0].metric("Ventas (n)", f"{len(x):,}".replace(",", "."))
    m[1].metric("Ticket medio", _num(x.mean(), 0))
    m[2].metric("IC 95%", f"{_num(li, 0)} – {_num(ls, 0)}")
    m[3].metric("Ancho", _num(ls - li, 0))
    _insight("Cada barra es la media de una muestra con reemplazo del mismo tamaño. Las ciudades con menos ventas (Cali) tienen intervalos más anchos: menos datos, menos precisión.")


SIMULADORES.update({k: v for k, v in dict(globals()).items() if k.startswith("vz_") and k.endswith("_lab") and callable(v)})
