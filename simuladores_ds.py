"""Laboratorios interactivos del curso de Análisis de Datos."""
import functools
import io
import math
import re
import sqlite3
import unicodedata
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


def _df(df):
    try:
        st.dataframe(df, width="stretch")
    except TypeError:
        st.dataframe(df, use_container_width=True)


@functools.lru_cache(maxsize=1)
def _tienda():
    from content.analisis._datos import TIENDA
    ns = {}
    exec(TIENDA, ns)
    v = (ns["ventas"].merge(ns["productos"], on="producto_id")
         .merge(ns["clientes"][["cliente_id", "ciudad", "segmento"]], on="cliente_id"))
    v["valor"] = v["cantidad"] * v["precio"]
    v["mes"] = v["fecha"].dt.month
    return ns["ventas"], ns["productos"], ns["clientes"], v


# =============================================================================
# Módulo 1
# =============================================================================
def ds_kpi_lab():
    c = st.columns(3)
    dc = c[0].slider("Cambio en clientes activos (%)", -30, 30, -5, 1, key="dkp_c") / 100
    df_ = c[1].slider("Cambio en frecuencia de compra (%)", -30, 30, 0, 1, key="dkp_f") / 100
    dt = c[2].slider("Cambio en ticket medio (%)", -30, 30, 8, 1, key="dkp_t") / 100
    base = (380, 15.79, 28368.0)
    nuevo = (base[0] * (1 + dc), base[1] * (1 + df_), base[2] * (1 + dt))
    v0, v1 = np.prod(base), np.prod(nuevo)
    m = st.columns(4)
    m[0].metric("Ventas antes", f"{_co(v0 / 1e6, 1)} M")
    m[1].metric("Ventas después", f"{_co(v1 / 1e6, 1)} M", _pct(v1 / v0 - 1))
    m[2].metric("Clientes", _co(nuevo[0], 0))
    m[3].metric("Ticket", _co(nuevo[2], 0))
    efectos = {"Clientes": v0 * dc, "Frecuencia": v0 * (1 + dc) * df_, "Ticket": v0 * (1 + dc) * (1 + df_) * dt}
    _chart(_bars({k: val / 1e6 for k, val in efectos.items()}, "Aporte al cambio (millones)", ",.2f"), 240)
    _insight("Ventas = clientes × frecuencia × ticket. Un mismo resultado total puede esconder historias opuestas: subir precios (ticket) mientras se pierden clientes puede dejar las ventas iguales y el negocio más frágil. La descomposición dice qué palanca se movió.")


# =============================================================================
# Módulo 2
# =============================================================================
def ds_montecarlo_lab():
    c = st.columns(4)
    media = c[0].slider("Ventas diarias promedio", 10, 100, 40, 1, key="dmc_m")
    dias = c[1].slider("Días del periodo", 7, 60, 30, 1, key="dmc_d")
    inv = c[2].slider("Inventario disponible", 100, 6000, 1300, 50, key="dmc_i")
    sims = c[3].select_slider("Simulaciones", [500, 2000, 10000], 10000, key="dmc_s")
    rng = np.random.default_rng(7)
    dem = rng.poisson(media, size=(sims, dias)).sum(axis=1)
    p = (dem > inv).mean()
    df = pd.DataFrame({"demanda": dem})
    ch = alt.Chart(df).mark_bar(color=AZUL, opacity=0.75).encode(x=alt.X("demanda:Q", bin=alt.Bin(maxbins=40), title="Demanda del periodo"), y=alt.Y("count()", title="Simulaciones"))
    ch += alt.Chart(pd.DataFrame({"x": [inv]})).mark_rule(color=ROJO, strokeWidth=3).encode(x="x:Q")
    _chart(ch, 260)
    m = st.columns(3)
    m[0].metric("Probabilidad de agotarse", _pct(p, 2))
    m[1].metric("Inventario para 5% de riesgo", _co(np.percentile(dem, 95), 0))
    m[2].metric("Error de la estimación (±)", _pct(math.sqrt(max(p * (1 - p), 1e-9) / sims), 2))
    _insight("La línea roja es el inventario. Con más simulaciones el resultado cambia menos de una corrida a otra: el error de la estimación baja con la raíz del número de simulaciones.")


# =============================================================================
# Módulo 3
# =============================================================================
def ds_cut_qcut_lab():
    _, _, _, v = _tienda()
    g = v.groupby("cliente_id")["valor"].sum()
    c = st.columns(2)
    k = c[0].slider("Número de grupos", 2, 8, 4, key="dcq_k")
    metodo = c[1].radio("Método", ["cut (intervalos de igual ancho)", "qcut (cuantiles)"], key="dcq_m", horizontal=True)
    grupos = pd.cut(g, k) if metodo.startswith("cut") else pd.qcut(g, k)
    t = grupos.value_counts().sort_index()
    df = pd.DataFrame({"grupo": [f"{_co(i.left / 1000, 0)}–{_co(i.right / 1000, 0)} mil" for i in t.index], "clientes": t.values})
    _chart(alt.Chart(df).mark_bar(color=AZUL).encode(x=alt.X("grupo:N", sort=None, title="Gasto anual por cliente", axis=alt.Axis(labelAngle=-30)), y=alt.Y("clientes:Q", title="Clientes")), 260)
    _insight("Con datos asimétricos, cut deja casi todos los clientes en el primer intervalo y grupos vacíos o diminutos arriba; qcut reparte el mismo número de clientes en cada grupo, pero sus límites son irregulares. Elija según la pregunta: ¿límites con sentido de negocio o grupos comparables en tamaño?")


# =============================================================================
# Módulo 4
# =============================================================================
_CSV = '''codigo_mpio;municipio;fecha_corte;poblacion;ingreso_medio
08001;Barranquilla;31/01/2025;1.326.588;1.845.300,50
08758;Soledad;31/01/2025;698.852;1.210.450,75
13001;Cartagena;02/03/2025;1.059.626;1.598.700,00
05001;Medellín;31/03/2025;2.616.335;2.150.900,25
'''


def ds_csv_lab():
    st.code(_CSV, language="text")
    c = st.columns(5)
    sep = c[0].selectbox("sep", [",", ";"], key="dcs_s")
    dec = c[1].selectbox("decimal", [".", ","], key="dcs_d")
    mil = c[2].selectbox("thousands", ["(ninguno)", "."], key="dcs_m")
    cod = c[3].checkbox("Código como texto", key="dcs_c")
    dia = c[4].checkbox("dayfirst=True", key="dcs_f")
    kw = dict(sep=sep, decimal=dec)
    if mil != "(ninguno)":
        kw["thousands"] = mil
    if cod:
        kw["dtype"] = {"codigo_mpio": str}
    try:
        df = pd.read_csv(io.StringIO(_CSV), **kw)
        if "fecha_corte" in df.columns:
            df["fecha_corte"] = pd.to_datetime(df["fecha_corte"], dayfirst=dia, errors="coerce")
        _df(df)
        st.caption("Tipos: " + ", ".join(f"{k}: {v}" for k, v in df.dtypes.astype(str).items()))
        ok = (df.shape[1] == 5 and pd.api.types.is_numeric_dtype(df.get("poblacion", pd.Series(dtype=str)))
              and str(df["codigo_mpio"].iloc[0]).startswith("0") and pd.api.types.is_float_dtype(df["ingreso_medio"])
              and df["fecha_corte"].dt.month.iloc[2] == 3)
        (st.success if ok else st.warning)("Lectura correcta: 5 columnas, números como números, el código conserva el 0 y las fechas son día/mes/año." if ok
                                           else "Todavía hay algo mal leído: revise el número de columnas, los tipos, el código DANE y la fecha de Cartagena (2 de marzo).")
    except Exception as e:
        st.error(f"pandas no pudo leer el archivo con esa combinación: {type(e).__name__}")
    _insight("Ninguna combinación produce un error claro: las equivocadas producen datos mal leídos. Fíjese en la fecha de Cartagena: sin dayfirst se lee como 3 de febrero.")


# =============================================================================
# Módulo 5
# =============================================================================
def ds_faltantes_lab():
    rng = np.random.default_rng(55)
    n = 2000
    ciudad = rng.choice(["Barranquilla", "Bogotá", "Cali"], n, p=[0.4, 0.4, 0.2])
    ingreso = rng.lognormal(np.log(np.where(ciudad == "Bogotá", 3.2, 2.4)), 0.5) * 1e6
    c = st.columns(3)
    pf = c[0].slider("% de ingresos faltantes", 0, 60, 25, 5, key="dfl_p") / 100
    mec = c[1].selectbox("¿Por qué faltan?", ["Al azar (MCAR)", "Faltan más en Bogotá (MAR)", "Faltan más los ingresos altos (MNAR)"], key="dfl_m")
    est = c[2].selectbox("Estrategia", ["Eliminar filas", "Imputar con la media", "Imputar con la mediana por ciudad"], key="dfl_e")
    if mec.startswith("Al azar"):
        prob = np.full(n, pf)
    elif "Bogotá" in mec:
        prob = np.where(ciudad == "Bogotá", min(1, pf * 1.8), pf * 0.2)
    else:
        r = pd.Series(ingreso).rank(pct=True).values
        prob = np.clip(pf * 2 * r, 0, 1)
    falta = rng.random(n) < prob
    obs = pd.Series(np.where(falta, np.nan, ingreso))
    if est == "Eliminar filas":
        imp = obs.dropna()
    elif est == "Imputar con la media":
        imp = obs.fillna(obs.mean())
    else:
        imp = obs.fillna(obs.groupby(ciudad).transform("median"))
    m = st.columns(4)
    m[0].metric("Faltantes", _pct(falta.mean()))
    m[1].metric("Media real", _co(ingreso.mean() / 1e6, 2) + " M")
    m[2].metric("Media estimada", _co(imp.mean() / 1e6, 2) + " M", _pct(imp.mean() / ingreso.mean() - 1), delta_color="off")
    m[3].metric("DE estimada / DE real", _co(imp.std() / ingreso.std(), 2))
    _insight("Con MCAR cualquier estrategia estima bien la media. Con MAR, la mediana por ciudad corrige gran parte del sesgo porque usa la variable que explica la falta. Con MNAR ninguna lo corrige. La imputación con la media, además, siempre reduce la desviación estándar.")


def ds_atipicos_lab():
    _, _, _, v = _tienda()
    g = v.groupby("cliente_id")["valor"].sum()
    c = st.columns(2)
    k = c[0].slider("Multiplicador del rango intercuartílico", 0.5, 5.0, 1.5, 0.5, key="dat_k")
    log = c[1].checkbox("Aplicar la regla sobre el logaritmo del gasto", key="dat_l")
    x = np.log10(g) if log else g
    q1, q3 = np.percentile(x, [25, 75])
    lim = q3 + k * (q3 - q1)
    atip = x > lim
    df = pd.DataFrame({"gasto": np.log10(g) if log else g / 1000, "tipo": np.where(atip, "Atípico", "Normal")})
    ch = alt.Chart(df).mark_bar(opacity=0.8).encode(x=alt.X("gasto:Q", bin=alt.Bin(maxbins=40), title="log10(gasto)" if log else "Gasto anual (miles de pesos)"),
                                                    y=alt.Y("count()", title="Clientes"), color=alt.Color("tipo:N", scale=alt.Scale(domain=["Normal", "Atípico"], range=[AZUL, ROJO])))
    _chart(ch, 260)
    m = st.columns(3)
    m[0].metric("Clientes marcados", int(atip.sum()))
    m[1].metric("% de clientes", _pct(atip.mean()))
    m[2].metric("% de las ventas que representan", _pct(g[atip.values].sum() / g.sum()))
    _insight("En escala original, la regla de 1,5 RIC marca a decenas de clientes que concentran una parte enorme de las ventas: borrarlos destruiría el análisis. En escala logarítmica, la misma regla marca muy pocos. Un atípico se investiga; no se borra por defecto.")


# =============================================================================
# Módulo 6
# =============================================================================
def ds_groupby_lab():
    _, _, _, v = _tienda()
    c = st.columns(3)
    por = c[0].selectbox("Agrupar por", ["ciudad", "categoria", "canal", "segmento", "mes"], key="dgb_p")
    met = c[1].selectbox("Medida", ["Ventas (sum)", "Pedidos (count)", "Clientes distintos (nunique)", "Ticket medio (mean)"], key="dgb_m")
    filtro = c[2].selectbox("Solo el canal", ["Todos", "Tienda", "Web", "WhatsApp"], key="dgb_f")
    d = v if filtro == "Todos" else v[v["canal"] == filtro]
    g = d.groupby(por)
    s = {"Ventas (sum)": g["valor"].sum() / 1e6, "Pedidos (count)": g["venta_id"].count(),
         "Clientes distintos (nunique)": g["cliente_id"].nunique(), "Ticket medio (mean)": g["valor"].mean()}[met]
    if por != "mes":
        s = s.sort_values(ascending=False)
    df = s.reset_index(name="valor")
    df[por] = df[por].astype(str)
    _chart(alt.Chart(df).mark_bar(color=AZUL).encode(x=alt.X(f"{por}:N", sort=None, title=None), y=alt.Y("valor:Q", title=met + (" (millones)" if "sum" in met else "")),
                                                     tooltip=[por, alt.Tooltip("valor:Q", format=",.1f")]), 260)
    st.code(f'v{"" if filtro == "Todos" else f"[v.canal == {filtro!r}]"}.groupby("{por}")["{ {"Ventas (sum)": "valor", "Pedidos (count)": "venta_id", "Clientes distintos (nunique)": "cliente_id", "Ticket medio (mean)": "valor"}[met] }"].{met.split("(")[1][:-1]}()', language="python")
    _insight("Compare 'Pedidos (count)' con 'Clientes distintos (nunique)' por ciudad: Bogotá tiene más pedidos que Barranquilla con menos clientes. Confundir count con nunique es uno de los errores más comunes en los indicadores por cliente.")


def ds_pivot_lab():
    _, _, _, v = _tienda()
    c = st.columns(3)
    fil = c[0].selectbox("Filas", ["ciudad", "categoria", "segmento"], key="dpv_f")
    col = c[1].selectbox("Columnas", ["canal", "categoria", "segmento"], index=0, key="dpv_c")
    norm = c[2].selectbox("Mostrar", ["Millones de pesos", "% por fila", "% por columna", "% del total"], key="dpv_n")
    if fil == col:
        st.warning("Elija variables distintas para filas y columnas.")
        return
    t = pd.pivot_table(v, index=fil, columns=col, values="valor", aggfunc="sum", fill_value=0)
    if norm == "Millones de pesos":
        out = (t / 1e6).round(2)
    elif norm == "% por fila":
        out = (100 * t.div(t.sum(axis=1), axis=0)).round(1)
    elif norm == "% por columna":
        out = (100 * t.div(t.sum(axis=0), axis=1)).round(1)
    else:
        out = (100 * t / t.values.sum()).round(1)
    _df(out)
    _insight("Con '% por fila' cada fila suma 100%: responde '¿cómo se reparten las ventas de Cali entre canales?'. Con '% por columna' responde '¿qué parte de las ventas web viene de Cali?'. Son preguntas distintas con la misma tabla.")


# =============================================================================
# Módulo 7
# =============================================================================
def ds_join_lab():
    ventas, productos, _, _ = _tienda()
    c = st.columns(3)
    how = c[0].selectbox("Tipo de unión", ["left", "inner", "outer"], key="djn_h")
    dup = c[1].checkbox("El catálogo repite el producto P001", key="djn_d")
    falt = c[2].checkbox("Faltan P039 y P040 en el catálogo", key="djn_f")
    cat = productos.copy()
    if falt:
        cat = cat[~cat["producto_id"].isin(["P039", "P040"])]
    if dup:
        cat = pd.concat([cat, cat[cat["producto_id"] == "P001"].assign(precio=lambda d: d["precio"] * 1.1)])
    m = ventas.merge(cat, on="producto_id", how=how, indicator=True)
    total = (m["cantidad"] * m["precio"]).sum()
    real = (ventas.merge(productos, on="producto_id")).eval("cantidad * precio").sum()
    k = st.columns(4)
    k[0].metric("Filas de ventas", len(ventas))
    k[1].metric("Filas tras unir", len(m), len(m) - len(ventas), delta_color="off")
    k[2].metric("Total calculado", f"{_co(total / 1e6, 1)} M", f"{_co((total - real) / 1e6, 1)} M frente al real", delta_color="off")
    k[3].metric("Ventas sin producto", int((m["_merge"] == "left_only").sum()))
    _chart(_bars(m["_merge"].astype(str).value_counts().to_dict(), "Filas según indicator", ",.0f"), 220)
    _insight("Con el catálogo correcto, un left no cambia el número de filas. Una clave repetida duplica ventas y sube el total; productos faltantes hacen que inner pierda ventas y left las deje sin precio. Los dos errores juntos pueden producir un total que parece razonable.")


# =============================================================================
# Módulo 8
# =============================================================================
_CONSULTAS = {
    "Ventas por ciudad": "SELECT ciudad, ROUND(SUM(valor) / 1e6, 2) AS millones, COUNT(*) AS pedidos, COUNT(DISTINCT cliente_id) AS clientes FROM detalle WHERE canal LIKE ? GROUP BY ciudad HAVING SUM(valor) >= ? ORDER BY millones DESC",
    "Clientes por gasto": "SELECT cliente_id, ciudad, ROUND(SUM(valor)) AS total, COUNT(*) AS compras FROM detalle WHERE canal LIKE ? GROUP BY cliente_id, ciudad HAVING SUM(valor) >= ? ORDER BY total DESC LIMIT 15",
    "Categorías por mes": "SELECT mes, categoria, ROUND(SUM(valor) / 1e6, 2) AS millones FROM detalle WHERE canal LIKE ? GROUP BY mes, categoria HAVING SUM(valor) >= ? ORDER BY mes, millones DESC",
}


@functools.lru_cache(maxsize=1)
def _base_sql():
    _, _, _, v = _tienda()
    con = sqlite3.connect(":memory:", check_same_thread=False)
    v[["venta_id", "cliente_id", "producto_id", "categoria", "canal", "ciudad", "mes", "valor"]].to_sql("detalle", con, index=False)
    return con


def ds_sql_lab():
    c = st.columns(3)
    q = c[0].selectbox("Consulta", list(_CONSULTAS), key="dsq_q")
    canal = c[1].selectbox("WHERE canal =", ["(todos)", "Tienda", "Web", "WhatsApp"], key="dsq_c")
    umbral = c[2].select_slider("HAVING SUM(valor) ≥", [0, 100_000, 500_000, 1_000_000, 5_000_000, 20_000_000], 0, key="dsq_h",
                                format_func=lambda x: _co(x, 0))
    sql = _CONSULTAS[q]
    st.code(sql.replace(" FROM", "\nFROM").replace(" WHERE", "\nWHERE").replace(" GROUP", "\nGROUP").replace(" HAVING", "\nHAVING").replace(" ORDER", "\nORDER"), language="sql")
    st.caption(f"Parámetros: canal = {'%' if canal == '(todos)' else canal!r} · umbral = {_co(umbral, 0)}")
    res = pd.read_sql(sql, _base_sql(), params=("%" if canal == "(todos)" else canal, umbral))
    st.metric("Filas del resultado", len(res))
    _df(res)
    _insight("WHERE quita ventas antes de agrupar (cambian los totales de cada grupo); HAVING quita grupos después de agrupar (los totales que quedan no cambian). Los valores del usuario entran como parámetros (?), nunca pegados en el texto de la consulta.")


# =============================================================================
# Módulo 9
# =============================================================================
def ds_histograma_lab():
    _, _, _, v = _tienda()
    g = v.groupby("cliente_id")["valor"].sum() / 1000
    c = st.columns(3)
    bins = c[0].slider("Número de intervalos", 5, 80, 30, key="dhi_b")
    log = c[1].checkbox("Escala logarítmica (log10)", key="dhi_l")
    seg = c[2].selectbox("Segmento", ["Todos", "Hogar", "Empresa"], key="dhi_s")
    if seg != "Todos":
        ids = v.loc[v["segmento"] == seg, "cliente_id"].unique()
        g = g[g.index.isin(ids)]
    x = np.log10(g) if log else g
    df = pd.DataFrame({"x": x})
    ch = alt.Chart(df).mark_bar(color=AZUL, opacity=0.75).encode(x=alt.X("x:Q", bin=alt.Bin(maxbins=bins), title="log10(gasto en miles)" if log else "Gasto anual (miles de pesos)"), y=alt.Y("count()", title="Clientes"))
    ch += alt.Chart(pd.DataFrame({"x": [x.mean(), x.median()], "m": ["media", "mediana"]})).mark_rule(strokeWidth=3).encode(
        x="x:Q", color=alt.Color("m:N", scale=alt.Scale(domain=["media", "mediana"], range=[ROJO, VERDE])))
    _chart(ch, 270)
    m = st.columns(3)
    m[0].metric("Media (miles)", _co(g.mean(), 0))
    m[1].metric("Mediana (miles)", _co(g.median(), 0))
    m[2].metric("Asimetría", _co(g.skew(), 2))
    _insight("Con pocos intervalos el histograma esconde la forma; con muchos aparece ruido. En escala logarítmica la distribución del gasto se vuelve casi simétrica y la media y la mediana se acercan.")


def ds_correlacion_lab():
    c = st.columns(3)
    tipo = c[0].selectbox("Relación", ["Lineal", "Curva en U", "Lineal con un atípico", "Sin relación"], key="dco_t")
    ruido = c[1].slider("Ruido", 0.1, 3.0, 1.0, 0.1, key="dco_r")
    n = c[2].slider("Puntos", 10, 300, 80, 10, key="dco_n")
    rng = np.random.default_rng(9)
    x = rng.uniform(-3, 3, n)
    if tipo == "Lineal":
        y = 1.2 * x
    elif tipo == "Curva en U":
        y = x ** 2
    elif tipo == "Lineal con un atípico":
        y = 1.2 * x
    else:
        y = np.zeros(n)
    y = y + rng.normal(0, ruido, n)
    if tipo == "Lineal con un atípico":
        x[0], y[0] = 3, -25
    df = pd.DataFrame({"x": x, "y": y})
    _chart(alt.Chart(df).mark_circle(size=50, color=AZUL, opacity=0.7).encode(x="x:Q", y="y:Q"), 280)
    m = st.columns(2)
    m[0].metric("Pearson", _co(df.corr().iloc[0, 1], 3))
    m[1].metric("Spearman", _co(df.corr(method="spearman").iloc[0, 1], 3))
    _insight("La curva en U tiene una relación fuerte con correlación casi cero; un solo atípico puede cambiar mucho la de Pearson y poco la de Spearman. El número nunca reemplaza a la gráfica.")


# =============================================================================
# Módulo 10
# =============================================================================
def ds_rolling_lab():
    _, _, _, v = _tienda()
    d = v.set_index("fecha")["valor"].resample("D").sum() / 1e6
    c = st.columns(3)
    w = c[0].slider("Ventana (días)", 1, 60, 7, key="dro_w")
    centro = c[1].checkbox("Ventana centrada", key="dro_c")
    agg = c[2].selectbox("Frecuencia", ["Diaria con promedio móvil", "Semanal (suma)", "Mensual (suma)"], key="dro_a")
    if agg.startswith("Diaria"):
        df = pd.DataFrame({"fecha": d.index, "Diario": d.values, f"Promedio móvil {w} días": d.rolling(w, center=centro).mean().values}).melt("fecha", var_name="serie", value_name="millones")
        ch = alt.Chart(df).mark_line().encode(x=alt.X("fecha:T", title=None), y=alt.Y("millones:Q", title="Millones de pesos"),
                                              color=alt.Color("serie:N", scale=alt.Scale(range=[GRIS, ROJO])), strokeWidth=alt.condition(alt.datum.serie == "Diario", alt.value(1), alt.value(3)))
    else:
        s = d.resample("W-MON" if agg.startswith("Semanal") else "MS").sum()
        ch = alt.Chart(pd.DataFrame({"fecha": s.index, "millones": s.values})).mark_line(point=True, color=AZUL).encode(x=alt.X("fecha:T", title=None), y=alt.Y("millones:Q", title="Millones de pesos"))
    _chart(ch, 280)
    _insight("Una ventana de 7 días elimina el efecto del día de la semana. La ventana centrada se ve más 'alineada', pero usa días futuros: sirve para describir, no para predecir.")


def ds_estacionalidad_lab():
    from statsmodels.tsa.seasonal import seasonal_decompose
    c = st.columns(4)
    tend = c[0].slider("Crecimiento mensual (%)", 0.0, 3.0, 1.0, 0.1, key="des_t") / 100
    amp = c[1].slider("Amplitud estacional (%)", 0, 60, 25, 5, key="des_a") / 100
    ruido = c[2].slider("Ruido (%)", 0, 20, 5, 1, key="des_r") / 100
    modelo = c[3].radio("Modelo de descomposición", ["additive", "multiplicative"], key="des_m", format_func=lambda x: "Aditivo" if x == "additive" else "Multiplicativo")
    rng = np.random.default_rng(10)
    t = np.arange(48)
    nivel = 100 * (1 + tend) ** t
    serie = nivel * (1 + amp * np.sin(2 * np.pi * t / 12)) * (1 + rng.normal(0, ruido, 48))
    s = pd.Series(serie, index=pd.date_range("2022-01-01", periods=48, freq="MS"))
    d = seasonal_decompose(s, model=modelo, period=12)
    df = pd.concat([pd.DataFrame({"fecha": s.index, "valor": comp.values, "componente": nombre})
                    for nombre, comp in [("Serie", s), ("Tendencia", d.trend), ("Estacionalidad", d.seasonal), ("Residuo", d.resid)]])
    ch = alt.Chart(df).mark_line(color=AZUL).encode(x=alt.X("fecha:T", title=None), y=alt.Y("valor:Q", title=None, scale=alt.Scale(zero=False))).properties(height=95, width=560).facet(
        row=alt.Row("componente:N", sort=["Serie", "Tendencia", "Estacionalidad", "Residuo"], title=None)).resolve_scale(y="independent")
    _show(ch)
    _insight("La serie se generó con estacionalidad multiplicativa (crece con el nivel). Con crecimiento alto y el modelo aditivo, el residuo muestra un patrón que se agranda con el tiempo: señal de que el modelo correcto es el multiplicativo.")


# =============================================================================
# Módulo 11
# =============================================================================
def ds_eje_lab():
    c = st.columns(2)
    inicio = c[0].slider("El eje vertical empieza en", 0.0, 45.0, 0.0, 1.0, key="dej_i")
    tipo = c[1].radio("Tipo de gráfica", ["Barras", "Puntos"], key="dej_t", horizontal=True)
    df = pd.DataFrame({"ciudad": ["Bogotá", "Barranquilla", "Medellín"], "millones": [48.6, 45.1, 26.0]})
    base = alt.Chart(df).encode(x=alt.X("ciudad:N", sort=None, title=None), y=alt.Y("millones:Q", scale=alt.Scale(domain=[inicio, 52], clamp=True), title="Ventas 2025 (millones)"))
    ch = base.mark_bar(color=AZUL, clip=True) if tipo == "Barras" else base.mark_circle(size=300, color=AZUL)
    _chart(ch, 280)
    real = 48.6 / 45.1
    vis = (48.6 - inicio) / max(45.1 - inicio, 0.01)
    m = st.columns(2)
    m[0].metric("Bogotá / Barranquilla (real)", _co(real, 2))
    m[1].metric("Bogotá / Barranquilla (como se ve en barras)", _co(vis, 2))
    _insight("Con barras, cortar el eje multiplica la diferencia aparente: con el eje en 44, Bogotá parece más del doble que Barranquilla cuando vende 8% más. Con puntos, el lector lee la posición y el corte del eje engaña mucho menos.")


# =============================================================================
# Módulo 12
# =============================================================================
def ds_pareto_lab():
    _, _, _, v = _tienda()
    c = st.columns(2)
    nivel = c[0].selectbox("Analizar", ["Clientes", "Productos"], key="dpa_n")
    corte = c[1].slider("Porcentaje de las ventas", 50, 95, 80, 5, key="dpa_c") / 100
    g = v.groupby("cliente_id" if nivel == "Clientes" else "producto_id")["valor"].sum().sort_values(ascending=False)
    acum = (g.cumsum() / g.sum()).values
    x = np.arange(1, len(g) + 1) / len(g)
    k = int(np.searchsorted(acum, corte)) + 1
    df = pd.DataFrame({"x": np.r_[0, x], "y": np.r_[0, acum]})
    ch = alt.Chart(df).mark_line(color=AZUL, strokeWidth=3).encode(x=alt.X("x:Q", title=f"% acumulado de {nivel.lower()}", axis=alt.Axis(format="%")), y=alt.Y("y:Q", title="% acumulado de ventas", axis=alt.Axis(format="%")))
    ch += alt.Chart(pd.DataFrame({"a": [0, 1]})).mark_line(color=GRIS, strokeDash=[5, 4]).encode(x="a:Q", y="a:Q")
    ch += alt.Chart(pd.DataFrame({"x": [k / len(g)], "y": [corte]})).mark_circle(size=200, color=ROJO).encode(x="x:Q", y="y:Q")
    _chart(ch, 300)
    hhi = ((g / g.sum()) ** 2).sum() * 10000
    m = st.columns(3)
    m[0].metric(f"{nivel} para el {int(corte * 100)}% de las ventas", f"{k} de {len(g)}")
    m[1].metric("Porcentaje", _pct(k / len(g)))
    m[2].metric("Índice de Herfindahl-Hirschman", _co(hhi, 0))
    _insight("Los clientes están bastante concentrados; los productos, casi nada (en estos datos simulados se venden por igual). La forma de la curva, no la regla del 80/20, es la que dice cuánto depende el negocio de unos pocos.")


def ds_cohorte_lab():
    c = st.columns(3)
    r1 = c[0].slider("Retención al mes 1", 0.10, 0.80, 0.40, 0.05, key="dch_r")
    dec = c[1].slider("Caída mensual después del mes 1 (%)", 0, 40, 12, 2, key="dch_d") / 100
    mej = c[2].slider("Mejora del mes 1 en cada cohorte nueva (puntos)", -3.0, 5.0, 1.0, 0.5, key="dch_m") / 100
    n = 9
    filas = []
    for i in range(n):
        for j in range(n - i):
            val = 1.0 if j == 0 else min(1.0, max(0.0, (r1 + mej * i)) * (1 - dec) ** (j - 1))
            filas.append({"cohorte": f"Cohorte {i + 1}", "mes": j, "retencion": val})
    df = pd.DataFrame(filas)
    base = alt.Chart(df).encode(x=alt.X("mes:O", title="Meses desde la primera compra"), y=alt.Y("cohorte:N", sort=None, title=None))
    ch = base.mark_rect().encode(color=alt.Color("retencion:Q", scale=alt.Scale(scheme="blues", domain=[0, 1]), legend=None))
    ch += base.mark_text(fontSize=11).encode(text=alt.Text("retencion:Q", format=".0%"), color=alt.condition(alt.datum.retencion > 0.55, alt.value("white"), alt.value("black")))
    _chart(ch, 320)
    _insight("Las filas muestran cómo decae cada cohorte; la primera columna después del 100% muestra si la retención temprana mejora con el tiempo. Con mejora negativa, las ventas totales pueden seguir creciendo por clientes nuevos mientras el negocio pierde capacidad de retener.")


# =============================================================================
# Módulo 13
# =============================================================================
def ds_ab_lab():
    c = st.columns(4)
    base = c[0].slider("Conversión actual (%)", 0.5, 20.0, 4.0, 0.5, key="dab_b") / 100
    mde = c[1].slider("Mejora relativa a detectar (%)", 2, 50, 10, 1, key="dab_m") / 100
    pot = c[2].select_slider("Potencia", [0.7, 0.8, 0.9, 0.95], 0.8, key="dab_p")
    trafico = c[3].slider("Usuarios por día (total)", 200, 20000, 2000, 100, key="dab_t")
    p2 = base * (1 + mde)
    za, zb = Z.inv_cdf(0.975), Z.inv_cdf(pot)
    n = (za + zb) ** 2 * (base * (1 - base) + p2 * (1 - p2)) / (p2 - base) ** 2
    dias = 2 * n / trafico
    m = st.columns(3)
    m[0].metric("Usuarios por grupo", f"{math.ceil(n):,}".replace(",", "."))
    m[1].metric("Conversión que se quiere detectar", _pct(p2, 2))
    m[2].metric("Días de experimento", _co(math.ceil(dias), 0), "menos de una semana: extienda a 7" if dias < 7 else None, delta_color="off")
    rel = np.linspace(0.02, 0.5, 120)
    pp = base * (1 + rel)
    nn = (za + zb) ** 2 * (base * (1 - base) + pp * (1 - pp)) / (pp - base) ** 2
    _chart(_lines(pd.DataFrame({"mejora": rel * 100, "n": np.minimum(nn, 2e6), "s": "usuarios por grupo"}), "mejora", "n", "s", "Mejora relativa a detectar (%)", "Usuarios por grupo", {"usuarios por grupo": AZUL}), 240)
    _insight("Reducir a la mitad la mejora a detectar multiplica por cuatro la muestra. Con tasas de conversión bajas y poco tráfico, solo se pueden detectar cambios grandes en un tiempo razonable.")


def ds_peeking_lab():
    c = st.columns(3)
    miradas = c[0].select_slider("Veces que se mira el valor p", [1, 2, 5, 10, 20, 30], 10, key="dpk_m")
    efecto = c[1].slider("Efecto real (puntos de conversión)", 0.0, 1.0, 0.0, 0.1, key="dpk_e") / 100
    sims = c[2].select_slider("Experimentos simulados", [200, 500, 1000], 500, key="dpk_s")
    rng = np.random.default_rng(13)
    n_total, base = 30000, 0.04
    cortes = np.linspace(n_total / miradas, n_total, miradas).astype(int)
    tramos = np.diff(np.r_[0, cortes])
    ca = rng.binomial(tramos, base, size=(sims, miradas)).cumsum(axis=1)
    cb = rng.binomial(tramos, base + efecto, size=(sims, miradas)).cumsum(axis=1)
    pp = (ca + cb) / (2 * cortes)
    zz = (cb - ca) / cortes / np.sqrt(np.maximum(pp * (1 - pp), 1e-12) * 2 / cortes)
    sig = np.abs(zz) > 1.96
    m = st.columns(2)
    m[0].metric("'Ganadores' mirando solo al final", _pct(sig[:, -1].mean()))
    m[1].metric(f"'Ganadores' deteniendo en la primera de {miradas} miradas con p < 0,05", _pct(sig.any(axis=1).mean()))
    _insight("Con efecto real cero, mirar solo al final da cerca de 5% de falsos ganadores. Cada mirada adicional es otra oportunidad de que el azar cruce el umbral: con 20 o 30 miradas, los falsos positivos se multiplican varias veces.")


# =============================================================================
# Módulo 14
# =============================================================================
_LEX = {"excelente": 2, "encanto": 2, "perfecto": 2, "buen": 1, "buena": 1, "bueno": 1, "buenos": 1, "bien": 1, "amable": 1, "rapido": 1, "rapida": 1,
        "fresco": 1, "puntual": 1, "recomendado": 1, "economico": 1, "justo": 1, "volvere": 1, "gusto": 1, "feliz": 1,
        "mal": -1, "malo": -1, "mala": -1, "malisimo": -2, "pesimo": -2, "pesima": -2, "grosero": -2, "grosera": -2, "demoro": -1, "tarde": -1,
        "vencido": -2, "caro": -1, "roto": -1, "aplastados": -1, "falto": -1, "reclamo": -1, "cobraron": -1, "nunca": 0, "lento": -1}


def ds_sentimiento_lab():
    texto = st.text_input("Escribe un comentario de cliente", "No me gustó, el pedido llegó tarde pero el asesor fue muy amable", key="dsn_t", max_chars=300)
    ventana = st.slider("Palabras hacia atrás en las que se busca una negación", 1, 3, 1, key="dsn_w")
    norm = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()
    toks = re.sub(r"[^a-z\s]", " ", norm).split()
    filas, total = [], 0
    for i, w in enumerate(toks):
        val = _LEX.get(w, 0)
        neg = any(t in {"no", "nunca", "sin"} for t in toks[max(0, i - ventana):i])
        if val and neg:
            val = -val
        total += val
        if _LEX.get(w, 0):
            filas.append({"palabra": w, "puntaje del léxico": _LEX[w], "negada": "sí" if neg else "no", "aporta": val})
    if filas:
        _df(pd.DataFrame(filas))
    else:
        st.caption("Ninguna palabra del comentario está en el léxico.")
    m = st.columns(2)
    m[0].metric("Puntaje total", total)
    m[1].metric("Clasificación", "Positivo" if total > 0 else ("Negativo" if total < 0 else "Neutro"))
    _insight("Con ventana 1, 'No me gustó' queda positivo porque 'me' separa la negación; con ventana 2 se corrige. Pruebe ironías ('excelente, otra vez llegó tarde') para ver los límites de un léxico.")


# =============================================================================
# Módulo 15
# =============================================================================
def ds_memoria_lab():
    ventas, _, _, _ = _tienda()
    c = st.columns(4)
    rep = c[0].select_slider("Filas", [6000, 60000, 300000, 600000], 60000, key="dme_r", format_func=lambda x: f"{x:,}".replace(",", "."))
    cat = c[1].checkbox("Identificadores y canal como category", key="dme_c")
    ints = c[2].checkbox("Enteros pequeños (int8/int32)", key="dme_i")
    obj = c[3].checkbox("Texto como object (pandas 2)", key="dme_o")
    df = pd.concat([ventas] * (rep // len(ventas)), ignore_index=True)
    antes = df.memory_usage(deep=True).sum() / 1e6
    if obj:
        df = df.astype({k: object for k in ["cliente_id", "producto_id", "canal"]})
    if cat:
        df = df.astype({k: "category" for k in ["cliente_id", "producto_id", "canal"]})
    if ints:
        df = df.astype({"cantidad": "int8", "venta_id": "int32"})
    despues = df.memory_usage(deep=True).sum() / 1e6
    por_col = (df.memory_usage(deep=True, index=False) / 1e6).round(2)
    _chart(_bars(por_col.to_dict(), "MB por columna", ",.2f"), 230)
    m = st.columns(2)
    m[0].metric("Memoria con tipos por defecto", f"{_co(antes, 1)} MB")
    m[1].metric("Memoria con los cambios", f"{_co(despues, 1)} MB", _pct(despues / antes - 1), delta_color="inverse")
    _insight("El texto repetido (identificadores, canal) es lo que más pesa. Convertirlo a category guarda cada valor distinto una sola vez. Marque 'object' para ver cuánto ocupaba el texto antes de pandas 3.")


# =============================================================================
# Módulo 16
# =============================================================================
def ds_kanon_lab():
    _, _, clientes, _ = _tienda()
    rng = np.random.default_rng(16)
    base = clientes[["cliente_id", "ciudad"]].assign(edad=rng.integers(18, 80, 400), sexo=rng.choice(["F", "M"], 400))
    c = st.columns(4)
    ancho = c[0].select_slider("Ancho de los rangos de edad", [1, 5, 10, 20, 31], 10, key="dka_w", format_func=lambda x: "edad exacta" if x == 1 else f"{x} años")
    usa_ciudad = c[1].checkbox("Incluir ciudad", True, key="dka_c")
    usa_sexo = c[2].checkbox("Incluir sexo", True, key="dka_s")
    sup = c[3].checkbox("Suprimir grupos de menos de 5", key="dka_p")
    b = base.assign(e=pd.cut(base["edad"], range(18, 18 + 62 + ancho, ancho), right=False) if ancho > 1 else base["edad"])
    cuasi = ["e"] + (["ciudad"] if usa_ciudad else []) + (["sexo"] if usa_sexo else [])
    tam = b.groupby(cuasi, observed=True)["cliente_id"].transform("size")
    if sup:
        b, tam = b[tam >= 5], tam[tam >= 5]
    g = b.groupby(cuasi, observed=True).size()
    m = st.columns(4)
    m[0].metric("k (grupo más pequeño)", int(g.min()) if len(g) else 0)
    m[1].metric("Grupos", len(g))
    m[2].metric("Personas en grupos de menos de 5", int(g[g < 5].sum()))
    m[3].metric("Personas suprimidas", 400 - len(b))
    df = g.value_counts().sort_index().reset_index()
    df.columns = ["tamaño del grupo", "grupos"]
    _chart(alt.Chart(df).mark_bar(color=AZUL).encode(x=alt.X("tamaño del grupo:O"), y="grupos:Q"), 220)
    _insight("Cada variable que se publica divide a las personas en grupos más pequeños. Generalizar (rangos más anchos) o quitar variables sube k; suprimir los grupos pequeños logra el umbral a cambio de perder registros. Es un balance entre utilidad y privacidad que debe documentarse.")


SIMULADORES.update({
    "ds_kpi_lab": ds_kpi_lab, "ds_montecarlo_lab": ds_montecarlo_lab, "ds_cut_qcut_lab": ds_cut_qcut_lab, "ds_csv_lab": ds_csv_lab,
    "ds_faltantes_lab": ds_faltantes_lab, "ds_atipicos_lab": ds_atipicos_lab, "ds_groupby_lab": ds_groupby_lab, "ds_pivot_lab": ds_pivot_lab,
    "ds_join_lab": ds_join_lab, "ds_sql_lab": ds_sql_lab, "ds_histograma_lab": ds_histograma_lab, "ds_correlacion_lab": ds_correlacion_lab,
    "ds_rolling_lab": ds_rolling_lab, "ds_estacionalidad_lab": ds_estacionalidad_lab, "ds_eje_lab": ds_eje_lab, "ds_pareto_lab": ds_pareto_lab,
    "ds_cohorte_lab": ds_cohorte_lab, "ds_ab_lab": ds_ab_lab, "ds_peeking_lab": ds_peeking_lab, "ds_sentimiento_lab": ds_sentimiento_lab,
    "ds_memoria_lab": ds_memoria_lab, "ds_kanon_lab": ds_kanon_lab,
})
