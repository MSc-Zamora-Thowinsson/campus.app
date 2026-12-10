"""Laboratorios interactivos del curso de Excel."""
import functools
import math
import re
import warnings

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from simuladores import SIMULADORES, _chart, _bars, _insight, AZUL, ROJO, VERDE, NARANJA, GRIS

warnings.filterwarnings("ignore")


def _co(v, d=0):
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


def _formula(f):
    st.code(f, language="text")


@functools.lru_cache(maxsize=1)
def _tienda():
    from content.analisis._datos import TIENDA
    ns = {}
    exec(TIENDA, ns)
    v = (ns["ventas"].merge(ns["productos"], on="producto_id")
         .merge(ns["clientes"][["cliente_id", "ciudad", "segmento"]], on="cliente_id"))
    v["valor"] = v["cantidad"] * v["precio"]
    v["mes"] = v["fecha"].dt.month
    return v, ns["productos"]


@functools.lru_cache(maxsize=1)
def _nomina():
    from content.excel._datos import NOMINA
    ns = {}
    exec(NOMINA, ns)
    return ns["nomina"], ns["SMMLV"], ns["AUXILIO"]


MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


# =============================================================================
# Módulo 1: referencias
# =============================================================================
def xl_referencias_lab():
    tipo = st.radio("Referencia al descuento en la fórmula de F7", ["B2 (relativa)", "$B$2 (absoluta)", "B$2 (mixta: fila fija)", "$B2 (mixta: columna fija)"],
                    horizontal=True, key="xref_t")
    hacia = st.radio("Copiar la fórmula", ["hacia abajo (F7:F12)", "hacia la derecha (F7:K7)"], horizontal=True, key="xref_d")
    col_fija, fila_fija = tipo.startswith("$"), "$2" in tipo
    filas = []
    for k in range(6):
        dr, dc = (k, 0) if hacia.startswith("hacia abajo") else (0, k)
        col = "B" if col_fija else chr(ord("B") + dc)
        fila = 2 if fila_fija else 2 + dr
        ref = ("$" if col_fija else "") + col + ("$" if fila_fija else "") + str(fila)
        celda = f"F{7 + k}" if dr else chr(ord("F") + dc) + "7"
        sub = f"E{7 + dr}" if not dc else chr(ord("E") + dc) + "7"
        apunta = f"{col}{fila}"
        filas.append({"celda": celda, "fórmula": f"={sub}*{ref}", "lee el descuento de": apunta, "¿correcto?": "✔" if apunta == "B2" else "✘"})
    _df(pd.DataFrame(filas))
    ok = sum(f["¿correcto?"] == "✔" for f in filas)
    st.metric("Fórmulas que leen el descuento correcto", f"{ok} de 6")
    _insight("El descuento vive en una sola celda (B2). Al copiar hacia abajo cambia la fila; al copiar hacia la derecha cambia la columna. "
             "Solo $B$2 funciona en las dos direcciones; las mixtas sirven cuando la fórmula se copia en una sola dirección o en tablas de doble entrada.")


# =============================================================================
# Módulo 2: redondeo
# =============================================================================
def xl_redondeo_lab():
    c = st.columns(3)
    n = c[0].slider("Número de líneas", 2, 20, 3, key="xred_n")
    valor = c[1].slider("Valor de cada línea", 10.0, 11.0, 10.4, 0.05, key="xred_v")
    dec = c[2].selectbox("Decimales que muestra el formato", [0, 1], key="xred_d")
    visible = round(valor, dec)
    suma_real = n * valor
    m = st.columns(3)
    m[0].metric("Lo que se ve en cada celda", _co(visible, dec))
    m[1].metric("SUMA con formato (lo que muestra)", _co(round(suma_real, dec), dec), help="Excel suma los valores completos y luego da formato")
    m[2].metric("SUMA de REDONDEAR(…)", _co(n * visible, dec))
    dif = round(suma_real, dec) - n * visible
    if abs(dif) > 1e-9:
        st.warning(f"El lector suma a mano {n} × {_co(visible, dec)} = {_co(n * visible, dec)}, pero el total muestra {_co(round(suma_real, dec), dec)}.")
    _insight("El formato de número cambia la apariencia, no el valor. Si un informe debe cuadrar a la vista (facturas, nóminas), redondee con REDONDEAR en cada línea antes de sumar.")


# =============================================================================
# Módulo 3: lógica
# =============================================================================
def xl_si_lab():
    nom, smmlv, aux = _nomina()
    c = st.columns(3)
    sal = c[0].slider("Salario mensual", 1_750_000, 6_000_000, 3_200_000, 50_000, key="xsi_s")
    des = c[1].select_slider("Desempeño", [1, 2, 3, 4, 5], 4, key="xsi_d")
    he = c[2].slider("Horas extra diurnas", 0, 20, 6, key="xsi_h")
    a = aux if sal <= 2 * smmlv else 0
    pb = {5: 0.15, 4: 0.10, 3: 0.05}.get(des, 0)
    vh = round(sal / 210 * 1.25 * he)
    m = st.columns(4)
    m[0].metric("Auxilio", _co(a), "≤ 2 SMMLV" if a else "> 2 SMMLV", delta_color="off")
    m[1].metric("Bonificación", _co(sal * pb), _pct(pb, 0), delta_color="off")
    m[2].metric("Horas extra", _co(vh))
    m[3].metric("Devengado", _co(sal + a + sal * pb + vh))
    _formula(f"=SI(G2<=2*SMMLV;AUXILIO;0)                          → {_co(a)}\n"
             f"=G2*SI.CONJUNTO(H2=5;15%;H2=4;10%;H2=3;5%;VERDADERO;0)  → {_co(sal * pb)}\n"
             f"=REDONDEAR(G2/HORAS_MES*1,25*I2;0)                    → {_co(vh)}")
    _insight(f"El tope del auxilio es 2 × {_co(smmlv)} = {_co(2 * smmlv)}. Mueva el salario alrededor de ese valor: un peso más y el auxilio desaparece completo. "
             "Las reglas de negocio con umbrales generan saltos así, y es justo donde más errores se cometen.")


def xl_sumarsi_lab():
    nom, _, _ = _nomina()
    c = st.columns(3)
    area = c[0].selectbox("Área", ["(todas)"] + sorted(nom["area"].unique()), key="xss_a")
    ciudad = c[1].selectbox("Ciudad", ["(todas)"] + sorted(nom["ciudad"].unique()), key="xss_c")
    cargo = c[2].selectbox("Cargo", ["(todos)"] + list(dict.fromkeys(["Auxiliar", "Analista", "Coordinador", "Director"])), key="xss_g")
    m = pd.Series(True, index=nom.index)
    crit = []
    for col, val, letra in (("area", area, "C"), ("ciudad", ciudad, "E"), ("cargo", cargo, "D")):
        if not val.startswith("("):
            m &= nom[col] == val
            crit.append(f'{letra}2:{letra}41;"{val}"')
    sub = nom[m]
    k = st.columns(3)
    k[0].metric("CONTAR.SI.CONJUNTO", len(sub))
    k[1].metric("SUMAR.SI.CONJUNTO (salario)", _co(sub["salario"].sum()))
    k[2].metric("PROMEDIO.SI.CONJUNTO", _co(sub["salario"].mean()) if len(sub) else "#¡DIV/0!")
    _formula("=SUMAR.SI.CONJUNTO(G2:G41" + "".join(f";{c_}" for c_ in crit) + ")" if crit else "=SUMA(G2:G41)")
    _df(sub[["id", "nombre", "area", "cargo", "ciudad", "salario"]].reset_index(drop=True))
    _insight("Cada criterio agregado es una condición Y. Si ninguna fila cumple, la suma da 0 y el promedio da #¡DIV/0!: por eso PROMEDIO.SI.CONJUNTO suele envolverse en SI.ERROR.")


# =============================================================================
# Módulo 4: búsquedas
# =============================================================================
def _binaria(codigo, tabla):
    """Búsqueda aproximada de BUSCARV: binaria, supone la primera columna ordenada."""
    claves, lo, hi = list(tabla["producto_id"]), 0, len(tabla) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        lo, hi = (mid + 1, hi) if claves[mid] <= codigo else (lo, mid - 1)
    return hi


def xl_buscar_lab():
    _, prod = _tienda()
    c = st.columns(3)
    orden = c[0].radio("Catálogo", ["ordenado por código", "desordenado"], key="xbu_o")
    cod = c[1].selectbox("Código buscado", list(prod["producto_id"]) + ["P099"], index=1, key="xbu_c")
    exacto = c[2].checkbox("BUSCARV con FALSO (exacta)", value=False, key="xbu_e")
    cat = prod if orden.startswith("ordenado") else prod.sample(frac=1, random_state=3).reset_index(drop=True)
    real = prod.set_index("producto_id")["precio"].get(cod)
    if exacto:
        bv = real if real is not None else "#N/D"
    else:
        fila = _binaria(cod, cat)
        bv = "#N/D" if fila < 0 else cat.loc[fila, "precio"]
    bx = real if real is not None else "No existe"
    m = st.columns(3)
    m[0].metric("Precio real", _co(real) if real is not None else "—")
    m[1].metric("BUSCARV", _co(bv) if isinstance(bv, (int, float, np.floating)) else bv,
                "correcto" if bv == real or (real is None and bv == "#N/D") else "equivocado", delta_color="normal" if bv == real else "inverse")
    m[2].metric("BUSCARX", _co(bx) if isinstance(bx, (int, float, np.floating)) else bx)
    _formula(f'=BUSCARV("{cod}";Productos!A:C;3{";FALSO" if exacto else ""})\n=BUSCARX("{cod}";Productos!A:A;Productos!C:C;"No existe")')
    if not exacto and orden == "desordenado":
        malos = 0
        for cd, pr in zip(prod["producto_id"], prod["precio"]):
            fila = _binaria(cd, cat)
            malos += fila < 0 or cat.loc[fila, "precio"] != pr
        st.error(f"Con este catálogo desordenado y búsqueda aproximada, {malos} de {len(prod)} códigos devuelven un precio equivocado o #N/D.")
    _insight("BUSCARV sin el cuarto argumento hace búsqueda aproximada: parte la lista por la mitad una y otra vez, suponiendo la primera columna ordenada. Con códigos, siempre FALSO; BUSCARX es exacta por defecto.")


def xl_tramos_lab():
    st.caption("Edite la tabla de tramos: debe quedar ordenada de menor a mayor.")
    base = pd.DataFrame({"desde": [0, 20000, 50000, 80000], "comision_%": [0.0, 2.0, 3.0, 5.0]})
    try:
        t = st.data_editor(base, key="xtr_t", num_rows="fixed", hide_index=True)
    except TypeError:
        t = base
    valor = st.slider("Valor de la venta", 0, 150_000, 65_000, 1_000, key="xtr_v")
    t = t.dropna()
    if not t["desde"].is_monotonic_increasing:
        st.error("La tabla no está ordenada: BUSCARV con VERDADERO dará resultados equivocados.")
    i = int(np.searchsorted(t["desde"].values, valor, side="right")) - 1
    pct = t["comision_%"].iloc[i] / 100 if i >= 0 else 0
    m = st.columns(3)
    m[0].metric("Tramo aplicado (desde)", _co(t["desde"].iloc[i]) if i >= 0 else "#N/D")
    m[1].metric("Comisión", _pct(pct))
    m[2].metric("Valor de la comisión", _co(valor * pct))
    xs = np.arange(0, 150_001, 1000)
    ys = [t["comision_%"].iloc[int(np.searchsorted(t["desde"].values, x, side="right")) - 1] for x in xs]
    df = pd.DataFrame({"valor": xs, "comision": ys})
    c = alt.Chart(df).mark_line(interpolate="step-after", color=AZUL, strokeWidth=3).encode(x=alt.X("valor:Q", title="Valor de la venta"), y=alt.Y("comision:Q", title="Comisión (%)"))
    p = alt.Chart(pd.DataFrame({"valor": [valor], "comision": [pct * 100]})).mark_point(color=ROJO, size=150, filled=True).encode(x="valor", y="comision")
    _chart(c + p, 260)
    _insight("Una tabla de tramos es una función escalonada: el valor toma el tramo cuyo 'desde' es el mayor que no lo supera. Pruebe valores justo en los límites (20.000, 50.000): son los casos que hay que verificar.")


# =============================================================================
# Módulo 6: matrices dinámicas
# =============================================================================
def xl_filtrar_lab():
    v, _ = _tienda()
    c = st.columns(3)
    ciudad = c[0].multiselect("Ciudad", sorted(v["ciudad"].unique()), ["Cali"], key="xfi_c")
    canal = c[1].multiselect("Canal", ["Tienda", "Web", "WhatsApp"], ["Web"], key="xfi_k")
    mes = c[2].select_slider("Mes", list(range(1, 13)), (12, 12), key="xfi_m")
    orden = st.checkbox("Ordenar por valor, descendente (ORDENAR)", True, key="xfi_o")
    top = st.slider("TOMAR las primeras n filas", 1, 50, 10, key="xfi_t")
    m = v["ciudad"].isin(ciudad) & v["canal"].isin(canal) & v["mes"].between(*mes)
    r = v[m][["fecha", "cliente_id", "producto_id", "ciudad", "canal", "valor"]]
    if orden:
        r = r.sort_values("valor", ascending=False)
    cond_c = "+".join(f'(Ventas[ciudad]="{x}")' for x in ciudad) or "FALSO"
    cond_k = "+".join(f'(Ventas[canal]="{x}")' for x in canal) or "FALSO"
    f = f'=FILTRAR(Ventas;({cond_c})*({cond_k})*(MES(Ventas[fecha])>={mes[0]})*(MES(Ventas[fecha])<={mes[1]});"Sin ventas")'
    if orden:
        f = f"=ORDENAR({f[1:]};10;-1)"
    _formula(f"=TOMAR({f[1:]};{top})")
    k = st.columns(3)
    k[0].metric("Filas que cumplen", len(r))
    k[1].metric("Suma del resultado", _co(r["valor"].sum()))
    k[2].metric("Clientes distintos (UNICOS)", r["cliente_id"].nunique())
    if len(r):
        _df(r.head(top).assign(fecha=r["fecha"].dt.strftime("%d/%m/%Y")).reset_index(drop=True))
    else:
        st.warning("Sin ventas")
    _insight("Dentro de una lista de condiciones del mismo campo se suman (+, es O); entre campos distintos se multiplican (*, es Y). El resultado se desborda solo y cambia con cada criterio.")


# =============================================================================
# Módulo 7: tablas dinámicas
# =============================================================================
def xl_pivot_lab():
    v, _ = _tienda()
    v = v.assign(mes_nombre=v["mes"])
    campos = {"ciudad": "ciudad", "categoría": "categoria", "canal": "canal", "segmento": "segmento", "mes": "mes"}
    c = st.columns(4)
    fila = c[0].selectbox("Filas", list(campos), 0, key="xpv_f")
    col = c[1].selectbox("Columnas", ["(ninguna)"] + [k for k in campos if k != fila], 2, key="xpv_c")
    func = c[2].selectbox("Resumir valor por", ["Suma", "Cuenta", "Promedio", "Máximo"], key="xpv_a")
    como = c[3].selectbox("Mostrar valores como", ["Sin cálculo", "% del total general", "% del total de columnas", "% del total de filas"], key="xpv_m")
    agg = {"Suma": "sum", "Cuenta": "count", "Promedio": "mean", "Máximo": "max"}[func]
    if col == "(ninguna)":
        t = v.groupby(campos[fila])["valor"].agg(agg).to_frame(f"{func} de valor")
    else:
        t = v.pivot_table(index=campos[fila], columns=campos[col], values="valor", aggfunc=agg)
    if como != "Sin cálculo" and agg in ("sum", "count"):
        if como == "% del total general":
            t = t / t.values.sum()
        elif como == "% del total de columnas":
            t = t / t.sum(axis=0)
        else:
            t = t.div(t.sum(axis=1), axis=0)
        st.dataframe(t.style.format(lambda x: _pct(x)), width="stretch")
    else:
        if como != "Sin cálculo":
            st.caption("Los porcentajes del total solo tienen sentido con Suma o Cuenta.")
        st.dataframe(t.style.format(lambda x: _co(x)), width="stretch")
    _insight("Es la misma tabla de 6.000 ventas resumida de otra forma con cada cambio. Mostrar valores como % del total de columnas responde '¿qué peso tiene cada fila dentro de su columna?', sin crear columnas nuevas.")


# =============================================================================
# Módulo 8: gráficos
# =============================================================================
def xl_grafico_lab():
    v, _ = _tienda()
    cat = v.groupby("categoria")["valor"].sum()
    c = st.columns(4)
    ordenar = c[0].checkbox("Ordenar las barras", False, key="xgr_o")
    resaltar = c[1].checkbox("Un solo color de resalte", False, key="xgr_r")
    etiquetas = c[2].checkbox("Etiquetas en lugar de eje", False, key="xgr_e")
    titulo = c[3].checkbox("Título con la conclusión", False, key="xgr_t")
    df = cat.reset_index()
    df["millones"] = df["valor"] / 1e6
    orden = list(cat.sort_values(ascending=False).index) if ordenar else sorted(cat.index)
    color = (alt.condition(alt.datum.categoria == "Café", alt.value(AZUL), alt.value("#9ca3af")) if resaltar
             else alt.Color("categoria:N", legend=alt.Legend(orient="right")))
    base = alt.Chart(df, title="El café es la categoría que más vende" if titulo else "Ventas por categoría").encode(
        y=alt.Y("categoria:N", sort=orden, title=None),
        x=alt.X("millones:Q", title=None if etiquetas else "Millones de pesos", axis=None if etiquetas else alt.Axis()))
    ch = base.mark_bar().encode(color=color)
    if etiquetas:
        ch = ch + base.mark_text(align="left", dx=4, fontWeight="bold").encode(text=alt.Text("millones:Q", format=",.1f"))
    _chart(ch, 260)
    n = sum([ordenar, resaltar, etiquetas, titulo])
    _insight(f"Ha aplicado {n} de 4 mejoras. Ninguna cambia los datos: todas reducen el esfuerzo de quien lee. Con las cuatro, la conclusión se ve en un segundo.")


# =============================================================================
# Módulo 9: Power Query
# =============================================================================
def xl_pq_lab():
    from content.excel._datos import INFORMES
    ns = {}
    exec(INFORMES, ns)
    inf = ns["informes"]
    st.caption("Active los pasos de la consulta, en orden, y observe cómo queda la tabla consolidada.")
    c = st.columns(5)
    p1 = c[0].checkbox("Quitar fila TOTAL", key="xpq_1")
    p2 = c[1].checkbox("Recortar y Nombre Propio", key="xpq_2")
    p3 = c[2].checkbox("Reemplazar Bogota/Medellin", key="xpq_3")
    p4 = c[3].checkbox("Anular dinamización", key="xpq_4")
    p5 = c[4].checkbox("Corregir 'Lacteos'", key="xpq_5")
    partes = []
    for mes, df in inf.items():
        d = df.copy()
        if p1:
            d = d[d["Sucursal"] != "TOTAL"]
        if p2:
            d["Sucursal"] = d["Sucursal"].str.strip().str.title()
        if p3:
            d["Sucursal"] = d["Sucursal"].replace({"Bogota": "Bogotá", "Medellin": "Medellín"})
        if p4:
            d = d.drop(columns="Total").melt(id_vars="Sucursal", var_name="Categoria", value_name="Ventas")
        partes.append(d.assign(Mes=mes))
    r = pd.concat(partes, ignore_index=True)
    if p4 and p5:
        r["Categoria"] = r["Categoria"].replace({"Lacteos": "Lácteos"})
    m = st.columns(4)
    m[0].metric("Filas", len(r))
    m[1].metric("Columnas", r.shape[1])
    m[2].metric("Sucursales distintas", r["Sucursal"].nunique(), "deberían ser 6", delta_color="off")
    total = r["Ventas"].sum() if p4 else r.drop(columns=["Sucursal", "Mes"]).select_dtypes("number").drop(columns="Total", errors="ignore").sum().sum()
    m[3].metric("Suma de ventas", _co(total), "correcto: 192.025.000", delta_color="off")
    _df(r.head(12))
    if p4:
        st.write("Categorías:", ", ".join(sorted(r["Categoria"].unique())))
    _insight("Sin quitar la fila TOTAL, las ventas se cuentan dos veces; sin normalizar nombres, una sucursal aparece como tres. Cada paso corrige un problema y queda grabado para el mes siguiente.")


# =============================================================================
# Módulo 10: DAX
# =============================================================================
def xl_dax_lab():
    v, _ = _tienda()
    c = st.columns(3)
    ciudad = c[0].selectbox("Filtro de fila: ciudad", ["(todas)"] + sorted(v["ciudad"].unique()), 3, key="xdx_c")
    canal = c[1].selectbox("Filtro de columna: canal", ["(todos)", "Tienda", "Web", "WhatsApp"], 2, key="xdx_k")
    seg = c[2].selectbox("Segmentación: segmento", ["(todos)", "Hogar", "Empresa"], key="xdx_s")
    m = pd.Series(True, index=v.index)
    if ciudad[0] != "(":
        m &= v["ciudad"] == ciudad
    if canal[0] != "(":
        m &= v["canal"] == canal
    if seg[0] != "(":
        m &= v["segmento"] == seg
    ctx = v[m]
    m2 = pd.Series(True, index=v.index)
    if canal[0] != "(":
        m2 &= v["canal"] == canal
    if seg[0] != "(":
        m2 &= v["segmento"] == seg
    sin_ciudad = v[m2]
    vt = ctx["valor"].sum()
    k = st.columns(4)
    k[0].metric("[Ventas Totales]", _co(vt))
    k[1].metric("[Pedidos]", len(ctx))
    k[2].metric("[Ticket Medio]", _co(vt / len(ctx)) if len(ctx) else "(en blanco)")
    k[3].metric("[% del Total] (ALL ciudad)", _pct(vt / sin_ciudad["valor"].sum()) if len(sin_ciudad) else "—")
    filtros = [f for f in (f'Clientes[ciudad] = "{ciudad}"' if ciudad[0] != "(" else "", f'Ventas[canal] = "{canal}"' if canal[0] != "(" else "",
                           f'Clientes[segmento] = "{seg}"' if seg[0] != "(" else "") if f]
    _formula("Contexto de filtro de la celda:\n  " + ("\n  ".join(filtros) if filtros else "(ninguno: total general)") +
             "\n\n% del Total := DIVIDE([Ventas Totales]; CALCULATE([Ventas Totales]; ALL(Clientes[ciudad])))")
    _insight("La fórmula de cada medida es siempre la misma; lo que cambia es el conjunto de filtros que llega desde filas, columnas y segmentaciones. ALL quita solo el filtro de ciudad: el denominador conserva el canal y el segmento.")


# =============================================================================
# Módulo 11: finanzas
# =============================================================================
def xl_credito_lab():
    c = st.columns(4)
    P = c[0].number_input("Monto", 1_000_000, 500_000_000, 30_000_000, 1_000_000, key="xcr_p")
    tasa = c[1].slider("Tasa anual (%)", 8.0, 36.0, 24.0, 0.5, key="xcr_t") / 100
    tipo = c[2].radio("Tipo de tasa", ["EA", "NMV"], key="xcr_k")
    n = c[3].slider("Plazo (meses)", 6, 120, 36, 6, key="xcr_n")
    c2 = st.columns(2)
    abono = c2[0].number_input("Abono extraordinario", 0, int(P), 0, 500_000, key="xcr_a")
    mes_ab = c2[1].slider("En el mes", 1, n, min(12, n), key="xcr_m")
    im = (1 + tasa) ** (1 / 12) - 1 if tipo == "EA" else tasa / 12
    cuota = P * im / (1 - (1 + im) ** -n)
    saldo, filas, k = P, [], 0
    while saldo > 0.5 and k < 600:
        k += 1
        i = saldo * im
        ab = min(cuota - i, saldo)
        saldo -= ab
        if k == mes_ab and abono:
            saldo = max(saldo - abono, 0)
        filas.append((k, i, ab, saldo))
    t = pd.DataFrame(filas, columns=["mes", "interés", "abono", "saldo"])
    sin = cuota * n - P
    m = st.columns(4)
    m[0].metric("Tasa mensual", _pct(im, 3))
    m[1].metric("Equivale a EA", _pct((1 + im) ** 12 - 1, 2))
    m[2].metric("Cuota", _co(cuota))
    m[3].metric("Intereses totales", _co(t["interés"].sum()), f"-{_co(sin - t['interés'].sum())} con el abono" if abono else None, delta_color="inverse" if abono else "off")
    if abono:
        st.success(f"Con el abono (misma cuota) el crédito termina en el mes {len(t)} en lugar del {n}.")
    _formula(f"=PAGO({_co(im * 100, 4)}%;{n};-{_co(P)})  → {_co(cuota)}")
    d = t.melt(id_vars="mes", value_vars=["interés", "abono"], var_name="parte", value_name="pesos")
    _chart(alt.Chart(d).mark_bar().encode(x=alt.X("mes:O", axis=alt.Axis(labelOverlap=True)), y=alt.Y("pesos:Q", stack=True),
                                          color=alt.Color("parte:N", scale=alt.Scale(domain=["interés", "abono"], range=[NARANJA, AZUL]))), 260)
    _insight("La misma cifra como NMV cuesta más que como EA, porque la nominal se capitaliza mes a mes. Un abono temprano ahorra más intereses que uno tardío: pruébelo moviendo el mes.")


def xl_vpn_lab():
    c = st.columns(3)
    inv = c[0].number_input("Inversión inicial", 10_000_000, 500_000_000, 80_000_000, 5_000_000, key="xvp_i")
    f1 = c[1].number_input("Flujo del año 1", 1_000_000, 200_000_000, 18_000_000, 1_000_000, key="xvp_f")
    g = c[2].slider("Crecimiento anual de los flujos (%)", -10, 30, 13, 1, key="xvp_g") / 100
    c2 = st.columns(2)
    r = c2[0].slider("Tasa de descuento (%)", 5, 30, 15, 1, key="xvp_r") / 100
    n = c2[1].slider("Años", 3, 10, 5, key="xvp_n")
    fl = np.array([-inv] + [f1 * (1 + g) ** t for t in range(n)])
    vpn = lambda x: sum(f / (1 + x) ** t for t, f in enumerate(fl))
    lo, hi = -0.99, 5.0
    tir = None
    if vpn(lo) > 0 > vpn(hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if vpn(mid) > 0 else (lo, mid)
        tir = mid
    m = st.columns(3)
    m[0].metric("VPN", _co(vpn(r)), "conviene" if vpn(r) > 0 else "no conviene", delta_color="normal" if vpn(r) > 0 else "inverse")
    m[1].metric("TIR", _pct(tir, 2) if tir is not None else "—")
    m[2].metric("VPN con el error de VNA", _co(vpn(r) / (1 + r)), help="Incluir el año 0 dentro de VNA descuenta todo un año de más")
    xs = np.linspace(0, 0.4, 81)
    _chart(alt.Chart(pd.DataFrame({"tasa": xs * 100, "VPN": [vpn(x) / 1e6 for x in xs]})).mark_line(color=AZUL, strokeWidth=3).encode(
        x=alt.X("tasa:Q", title="Tasa de descuento (%)"), y=alt.Y("VPN:Q", title="VPN (millones)"))
        + alt.Chart(pd.DataFrame({"y": [0]})).mark_rule(color=GRIS).encode(y="y:Q")
        + alt.Chart(pd.DataFrame({"tasa": [r * 100], "VPN": [vpn(r) / 1e6]})).mark_point(color=ROJO, size=150, filled=True).encode(x="tasa", y="VPN"), 260)
    _insight("El caso base de la lección queda apenas por debajo de cero al 15%. Un punto más de crecimiento o uno menos de tasa cambia la decisión: por eso un VPN se presenta con su análisis de sensibilidad.")


# =============================================================================
# Módulo 12: pronóstico y simulación
# =============================================================================
@functools.lru_cache(maxsize=1)
def _serie():
    from content.excel.avanzado_1 import SERIE
    ns = {}
    exec(SERIE, ns)
    return ns["ventas_mes"]


def xl_pronostico_lab():
    s = _serie()
    c = st.columns(2)
    metodo = c[0].selectbox("Método", ["Lineal (PRONOSTICO.LINEAL)", "Estacional ingenuo (mismo mes del año anterior)", "Suavizado con estacionalidad (tipo PRONOSTICO.ETS)"], 2, key="xpr_m")
    prueba = c[1].slider("Meses de prueba al final", 3, 12, 12, key="xpr_p")
    ent, real = s[:-prueba], s[-prueba:]
    t = np.arange(len(s))
    if metodo.startswith("Lineal"):
        b, a = np.polyfit(t[:-prueba], ent.values, 1)
        pron = a + b * t[-prueba:]
    elif metodo.startswith("Estacional ingenuo"):
        pron = s.shift(12).values[-prueba:]
    else:
        from statsmodels.tsa.holtwinters import ExponentialSmoothing
        pron = ExponentialSmoothing(ent, trend="add", seasonal="add", seasonal_periods=12).fit().forecast(prueba).values
    mape = np.mean(np.abs(real.values - pron) / real.values)
    st.metric("MAPE en el periodo de prueba", _pct(mape, 2))
    df = pd.concat([pd.DataFrame({"mes": s.index, "millones": s.values / 1e6, "serie": "Real"}),
                    pd.DataFrame({"mes": real.index, "millones": pron / 1e6, "serie": "Pronóstico"})])
    _chart(alt.Chart(df).mark_line(point=True).encode(x=alt.X("mes:T", title=None), y=alt.Y("millones:Q", title="Millones"),
                                                      color=alt.Color("serie:N", scale=alt.Scale(domain=["Real", "Pronóstico"], range=["#374151", ROJO]))), 280)
    _insight("Un pronóstico se evalúa con datos que no se usaron para estimarlo. La recta ignora los picos de junio y diciembre; los métodos estacionales los siguen y bajan el error varias veces.")


def xl_montecarlo_lab():
    c = st.columns(4)
    mu = c[0].slider("Cantidad esperada", 800, 2500, 1500, 50, key="xmc_m")
    sd = c[1].slider("Desviación de la cantidad", 0, 600, 200, 25, key="xmc_s")
    precio = c[2].slider("Precio", 18_000, 35_000, 25_000, 500, key="xmc_p")
    cv = c[3].slider("Costo variable", 8_000, 20_000, 15_000, 500, key="xmc_c")
    cf = 12_000_000
    rng = np.random.default_rng(2026)
    q = np.maximum(rng.normal(mu, sd, 10_000), 0)
    u = ((precio - cv) * q - cf) / 1e6
    m = st.columns(4)
    m[0].metric("Utilidad con supuestos fijos", f"{_co(((precio - cv) * mu - cf) / 1e6, 2)} M")
    m[1].metric("Media simulada", f"{_co(u.mean(), 2)} M")
    m[2].metric("Probabilidad de pérdida", _pct((u < 0).mean()))
    m[3].metric("Percentil 5", f"{_co(np.percentile(u, 5), 2)} M")
    h, e = np.histogram(u, bins=40)
    df = pd.DataFrame({"desde": e[:-1], "hasta": e[1:], "n": h, "zona": np.where(e[1:] <= 0, "pérdida", "ganancia")})
    _chart(alt.Chart(df).mark_bar().encode(x=alt.X("desde:Q", title="Utilidad (millones)"), x2="hasta", y=alt.Y("n:Q", title="Simulaciones"),
                                           color=alt.Color("zona:N", scale=alt.Scale(domain=["pérdida", "ganancia"], range=[ROJO, AZUL]))), 260)
    _insight("Con desviación 0 la simulación coincide con el cálculo fijo. A medida que crece la incertidumbre de la cantidad, la media casi no cambia, pero la probabilidad de pérdida sí: eso es lo que un modelo fijo no muestra.")


# =============================================================================
# Módulo 13: REGEX
# =============================================================================
PATRONES = {
    "Celular colombiano (texto completo)": r"^3\d{9}$",
    "Extraer celular dentro de un texto": r"3\d{2}[\s-]?\d{3}[\s-]?\d{2}\s?\d{2}",
    "Correo (versión simple)": r"^[\w.+-]+@[\w-]+\.[\w.]+$",
    "Todos los números": r"\d+",
    "Fecha dd/mm/aaaa": r"\b\d{2}/\d{2}/\d{4}\b",
    "NIT con dígito de verificación": r"\b\d{9}-\d\b",
}


def xl_regex_lab():
    nombre = st.selectbox("Patrón", list(PATRONES), 1, key="xrx_p")
    pat = PATRONES[nombre]
    texto = st.text_input("Texto de prueba (máximo 200 caracteres)", "Cel: 300 123 4567, fijo 6053456789, pago 15/12/2026", max_chars=200, key="xrx_t")
    st.code(pat, language="text")
    rx = re.compile(pat)
    m = st.columns(3)
    m[0].metric("REGEXTEST", "VERDADERO" if rx.search(texto) else "FALSO")
    primero = rx.search(texto)
    m[1].metric("REGEXEXTRACT (primera)", primero.group() if primero else "#N/A")
    m[2].metric("Coincidencias", len(rx.findall(texto)))
    if primero:
        st.write("Solo dígitos con REGEXREPLACE(…;\"\\D\";\"\"):", re.sub(r"\D", "", primero.group()))
        marcado = rx.sub(lambda x: f"**:blue[{x.group()}]**", texto.replace("*", ""))
        st.markdown(marcado)
    _insight("^ y $ obligan a que TODO el texto cumpla el patrón (validar); sin ellos, basta con que una parte cumpla (extraer). Pruebe el patrón de celular completo con el mismo texto: da FALSO.")


# =============================================================================
# Módulo 15: tablero
# =============================================================================
def xl_tablero_lab():
    v, _ = _tienda()
    mes = st.select_slider("Mes_sel", list(range(1, 13)), 12, format_func=lambda m: MESES[m - 1], key="xtb_m")
    meta = st.number_input("Meta del mes (millones)", 5.0, 40.0, 20.0, 0.5, key="xtb_g")
    m, a = v[v.mes == mes], v[v.mes == mes - 1] if mes > 1 else None
    vt = m["valor"].sum()
    k = st.columns(5)
    k[0].metric("Ventas", f"{_co(vt / 1e6, 1)} M", f"{'✔' if vt / 1e6 >= meta else '✘'} meta {_co(meta, 1)} M", delta_color="normal" if vt / 1e6 >= meta else "inverse")
    k[1].metric("Variación", _pct(vt / a["valor"].sum() - 1) if a is not None else "—")
    k[2].metric("Pedidos", _co(len(m)))
    k[3].metric("Clientes", _co(m["cliente_id"].nunique()))
    k[4].metric("Ticket medio", _co(vt / len(m)))
    men = v.groupby("mes")["valor"].sum().reset_index()
    men["millones"] = men["valor"] / 1e6
    men["sel"] = men["mes"] == mes
    c1, c2 = st.columns([3, 2])
    with c1:
        base = alt.Chart(men).encode(x=alt.X("mes:O", title=None), y=alt.Y("millones:Q", title="Millones"))
        _chart(base.mark_line(color="#9ca3af") + base.mark_point(filled=True, size=90).encode(
            color=alt.condition(alt.datum.sel, alt.value(AZUL), alt.value("#9ca3af"))), 240)
    with c2:
        _chart(_bars({k_: x / 1e6 for k_, x in m.groupby("canal")["valor"].sum().sort_values(ascending=False).items()}, "Millones", ",.1f"), 240)
    top = m.groupby("producto_id")["valor"].sum().sort_values(ascending=False).head(3)
    st.caption("Top 3 productos: " + " · ".join(f"{p} ({_co(x)})" for p, x in top.items()))
    _insight("Todo el tablero depende de una sola celda (Mes_sel). Por eso es la única que se desbloquea antes de proteger la hoja.")


# =============================================================================
# Módulo 16: auditoría
# =============================================================================
@functools.lru_cache(maxsize=1)
def _aud():
    from content.excel._datos import AUDITORIA
    ns = {}
    exec(AUDITORIA, ns)
    return ns


def xl_auditoria_lab():
    ns = _aud()
    liq, red = ns["liq"], ns["redondear"]
    st.caption("Corrija los errores encontrados y observe cómo el total reportado se acerca al correcto.")
    c = st.columns(5)
    f1 = c[0].checkbox("HORAS_MES = 210", key="xau_1")
    f2 = c[1].checkbox(f"Auxilio de {liq.loc[ns['e_aux'], 'id']}", key="xau_2")
    f3 = c[2].checkbox(f"Referencia de {liq.loc[ns['e_ref'], 'id']}", key="xau_3")
    f4 = c[3].checkbox(f"Fórmula en {liq.loc[ns['e_val'], 'id']}", key="xau_4")
    f5 = c[4].checkbox("Rango del total", key="xau_5")
    H = 210 if f1 else 240
    d = liq.copy()
    d["valor_extras"] = red(d["salario"] / H * 1.25 * d["horas_extra"])
    if not f3:
        e = ns["e_ref"]
        d.loc[e, "valor_extras"] = float(red(d.loc[e - 1, "salario"] / H * 1.25 * d.loc[e - 1, "horas_extra"]))
    if not f2:
        d.loc[ns["e_aux"], "auxilio"] = 200_000
    d["devengado"] = d["salario"] + d["auxilio"] + d["valor_extras"]
    if not f4:
        d.loc[ns["e_val"], "devengado"] = ns["valor_tecleado"]
    total = d["devengado"].sum() if f5 else d["devengado"].iloc[:ns["filas_total"]].sum()
    correcto = liq["devengado"].sum()
    m = st.columns(3)
    m[0].metric("Total reportado", _co(total))
    m[1].metric("Total correcto", _co(correcto))
    m[2].metric("Diferencia", _co(correcto - total), "cuadra ✔" if abs(correcto - total) < 0.5 else None, delta_color="off")
    if abs(correcto - total) < 0.5:
        st.balloons()
    _insight("Cada corrección cierra una parte de la diferencia. Cuando el total coincide con un recálculo independiente, no queda ningún error que afecte el resultado: esa es la prueba final de una auditoría.")


SIMULADORES.update({k: v for k, v in dict(globals()).items() if k.startswith("xl_") and k.endswith("_lab") and callable(v)})
