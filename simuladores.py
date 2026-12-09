"""Laboratorios interactivos de las lecciones (Streamlit + Altair).

Cada función dibuja un simulador con controles. Se registran en SIMULADORES
y la lección los invoca por nombre a través de su campo `widget`.
"""
import math

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

VERDE, AZUL, ROJO, NARANJA, GRIS, MORADO = "#2ecc71", "#2563eb", "#e74c3c", "#f39c12", "#9ca3af", "#8e44ad"


def _chart(c, height=340):
    c = c.properties(height=height).configure_axis(labelFontSize=12, titleFontSize=13).configure_legend(
        orient="bottom", labelFontSize=12, title=None)
    try:
        st.altair_chart(c, width="stretch")
    except TypeError:  # versiones antiguas de Streamlit
        st.altair_chart(c, use_container_width=True)


def _lines(df, x, y, color="serie", xt=None, yt=None, colors=None, dash=None):
    enc_color = alt.Color(f"{color}:N", scale=alt.Scale(domain=list(colors), range=list(colors.values()))) if colors else alt.Color(f"{color}:N")
    base = alt.Chart(df).mark_line(strokeWidth=3).encode(
        x=alt.X(f"{x}:Q", title=xt or x), y=alt.Y(f"{y}:Q", title=yt or y), color=enc_color,
        tooltip=[alt.Tooltip(f"{x}:Q", format=".2f"), alt.Tooltip(f"{y}:Q", format=".2f"), f"{color}:N"])
    if dash:
        base = base.encode(strokeDash=alt.condition(alt.FieldOneOfPredicate(field=color, oneOf=dash),
                                                    alt.value([6, 4]), alt.value([1, 0])))
    return base


def _points(df, x, y, label="etiqueta", color=ROJO):
    p = alt.Chart(df).mark_circle(size=140, color=color).encode(x=f"{x}:Q", y=f"{y}:Q", tooltip=[label, x, y])
    t = alt.Chart(df).mark_text(align="left", dx=8, dy=-8, fontWeight="bold", fontSize=12).encode(
        x=f"{x}:Q", y=f"{y}:Q", text=f"{label}:N")
    return p + t


def _bars(values: dict, title="", fmt=",.1f"):
    df = pd.DataFrame({"concepto": list(values), "valor": list(values.values())})
    c = alt.Chart(df).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
        x=alt.X("concepto:N", sort=None, title=None, axis=alt.Axis(labelAngle=0, labelOverlap=False, labelLimit=200, labelFontSize=11)),
        y=alt.Y("valor:Q", title=title),
        color=alt.condition(alt.datum.valor >= 0, alt.value(AZUL), alt.value(ROJO)),
        tooltip=["concepto", alt.Tooltip("valor:Q", format=fmt)])
    txt = c.mark_text(dy=-8, fontWeight="bold").encode(text=alt.Text("valor:Q", format=fmt), color=alt.value("#111"))
    return c + txt


def _insight(text):
    st.info(f"💡 {text}")


# =============================================================================
# MICROECONOMÍA
# =============================================================================
def fpp():
    c1, c2 = st.columns([1, 2])
    with c1:
        tech = st.slider("Mejora tecnológica (%)", 0, 50, 0, 5, key="fpp_tech")
        x = st.slider("Café producido (miles de t)", 0.0, 60.0, 20.0, 1.0, key="fpp_x")
        y = st.slider("Flores producidas (millones de tallos)", 0.0, 150.0, 70.0, 5.0, key="fpp_y")
    # Frontera que reproduce la tabla de la lectura: (0,100) (10,90) (20,70) (30,40) (40,0)
    f = lambda c: 100 - 0.05 * c ** 2 - 0.5 * c
    k = 1 + tech / 100
    front = lambda c: k * f(c / k)
    xs = np.linspace(0, 40, 81)
    df = pd.DataFrame({"cafe": xs, "flores": f(xs), "serie": "FPP actual"})
    if tech:
        xs2 = np.linspace(0, 40 * k, 81)
        df = pd.concat([df, pd.DataFrame({"cafe": xs2, "flores": front(xs2), "serie": "FPP con tecnología"})])
    if x > 40 * k or y > front(x) + 1:
        estado, color = "INALCANZABLE con los recursos actuales", ROJO
    elif abs(y - front(x)) <= 1:
        estado, color = "EFICIENTE: está sobre la frontera", VERDE
    else:
        estado, color = "INEFICIENTE: hay recursos ociosos", NARANJA
    co = 0.1 * (x / k) + 0.5
    with c2:
        ch = _lines(df, "cafe", "flores", xt="Café (miles de t)", yt="Flores (millones)",
                    colors={"FPP actual": AZUL, "FPP con tecnología": VERDE})
        ch += _points(pd.DataFrame({"cafe": [x], "flores": [y], "etiqueta": ["Tu punto"]}), "cafe", "flores", color=color)
        _chart(ch)
    st.markdown(f"**Diagnóstico:** <span style='color:{color};font-weight:700'>{estado}</span>", unsafe_allow_html=True)
    if x <= 40 * k:
        st.metric("Costo de oportunidad de 1.000 t más de café (en este punto)", f"{co:.2f} millones de flores")
    _insight("Mueve el café hacia la derecha: el costo de oportunidad crece, porque la frontera es cóncava. "
             "La mejora tecnológica expande lo que la economía puede alcanzar.")


def ventaja():
    st.markdown("Producción por hora de trabajo:")
    c = st.columns(4)
    a1 = c[0].number_input("Colombia · café (kg)", 1.0, 50.0, 10.0, key="va_a1")
    a2 = c[1].number_input("Colombia · tela (m)", 1.0, 50.0, 5.0, key="va_a2")
    b1 = c[2].number_input("Ecuador · café (kg)", 1.0, 50.0, 4.0, key="va_b1")
    b2 = c[3].number_input("Ecuador · tela (m)", 1.0, 50.0, 4.0, key="va_b2")
    t = pd.DataFrame({
        "C.O. de 1 kg de café (m de tela)": [a2 / a1, b2 / b1],
        "C.O. de 1 m de tela (kg de café)": [a1 / a2, b1 / b2],
    }, index=["Colombia", "Ecuador"]).round(2)
    st.dataframe(t, width="stretch")
    if math.isclose(a2 / a1, b2 / b1):
        st.warning("Los costos de oportunidad son iguales: no hay ganancias del comercio.")
        return
    cafe = "Colombia" if a2 / a1 < b2 / b1 else "Ecuador"
    tela = "Ecuador" if cafe == "Colombia" else "Colombia"
    lo, hi = sorted([a2 / a1, b2 / b1])
    c1, c2, c3 = st.columns(3)
    c1.metric("Se especializa en café", cafe)
    c2.metric("Se especializa en tela", tela)
    c3.metric("Términos de intercambio que benefician a ambos", f"{lo:.2f} – {hi:.2f} m/kg")
    abs_c = "Colombia" if a1 > b1 else "Ecuador"
    _insight(f"{abs_c} tiene ventaja absoluta en café, pero lo que decide la especialización es el costo de oportunidad. "
             "Prueba a darle a Colombia ventaja absoluta en ambos bienes: el comercio sigue siendo beneficioso.")


def oferta_demanda():
    c1, c2 = st.columns([1, 2])
    with c1:
        dD = st.slider("Desplazamiento de la demanda", -40, 40, 0, 5, key="od_d",
                       help="Positivo: sube el ingreso (bien normal), sube el precio de un sustituto, más compradores…")
        dS = st.slider("Desplazamiento de la oferta", -40, 40, 0, 5, key="od_s",
                       help="Positivo: mejora tecnológica, insumos más baratos… Negativo: El Niño, impuestos…")
    P = np.linspace(0, 60, 61)
    rows = []
    for name, q in [("Demanda inicial", 100 - 2 * P), ("Oferta inicial", -20 + 4 * P),
                    ("Nueva demanda", 100 - 2 * P + dD), ("Nueva oferta", -20 + 4 * P + dS)]:
        if ("Nueva demanda" in name and dD == 0) or ("Nueva oferta" in name and dS == 0):
            continue
        rows.append(pd.DataFrame({"Q": q, "P": P, "serie": name}))
    df = pd.concat(rows)
    df = df[(df.Q >= 0) & (df.Q <= 150)]
    p0, q0 = 20, 60
    p1 = (120 + dD - dS) / 6
    q1 = 100 - 2 * p1 + dD
    with c2:
        ch = _lines(df, "Q", "P", xt="Cantidad", yt="Precio", colors={
            "Demanda inicial": "#93c5fd", "Oferta inicial": "#fca5a5", "Nueva demanda": AZUL, "Nueva oferta": ROJO},
            dash=["Demanda inicial", "Oferta inicial"])
        pts = pd.DataFrame({"Q": [q0, q1], "P": [p0, p1], "etiqueta": ["E₀", "E₁"]})
        ch += _points(pts if (dD or dS) else pts.iloc[:1], "Q", "P")
        _chart(ch)
    m = st.columns(2)
    m[0].metric("Precio de equilibrio", f"{p1:.2f}", f"{p1 - p0:+.2f}")
    m[1].metric("Cantidad de equilibrio", f"{q1:.1f}", f"{q1 - q0:+.1f}")
    _insight("Prueba a mover ambas curvas a la vez: cuando suben la oferta y la demanda, la cantidad sube con seguridad "
             "pero el precio depende de cuál se movió más.")


def intervencion():
    tipo = st.radio("Intervención", ["Mercado libre", "Impuesto", "Subsidio", "Precio máximo", "Precio mínimo"],
                    horizontal=True, key="int_tipo")
    PD = lambda q: 50 - q / 2      # demanda inversa
    PS = lambda q: 5 + q / 4       # oferta inversa
    Q, Pc, Pv, fiscal, nota = 60.0, 20.0, 20.0, 0.0, ""
    if tipo == "Impuesto":
        t = st.slider("Impuesto por unidad", 0, 40, 6, key="int_t")
        Q = (45 - t) / 0.75; Pc = PD(Q); Pv = Pc - t; fiscal = t * Q
    elif tipo == "Subsidio":
        s = st.slider("Subsidio por unidad", 0, 30, 6, key="int_s")
        Q = (45 + s) / 0.75; Pc = PD(Q); Pv = Pc + s; fiscal = -s * Q
    elif tipo == "Precio máximo":
        pm = st.slider("Precio máximo", 5, 40, 15, key="int_pmax")
        if pm < 20:
            Q = -20 + 4 * pm; Pc = Pv = pm
            nota = f"Escasez de {(100 - 2 * pm) - Q:.0f} unidades: se demandan {100 - 2 * pm:.0f} y se ofrecen {Q:.0f}."
        else:
            nota = "El techo está por encima del equilibrio: no tiene efecto."
    elif tipo == "Precio mínimo":
        pm = st.slider("Precio mínimo", 5, 45, 25, key="int_pmin")
        if pm > 20:
            Q = 100 - 2 * pm; Pc = Pv = pm
            nota = f"Excedente de {(-20 + 4 * pm) - Q:.0f} unidades: se ofrecen {-20 + 4 * pm:.0f} y se compran {Q:.0f}."
        else:
            nota = "El piso está por debajo del equilibrio: no tiene efecto."
    EC = 50 * Q - Q ** 2 / 4 - Pc * Q
    EP = Pv * Q - (5 * Q + Q ** 2 / 8)
    W0 = 900 + 450
    PIE = W0 - (EC + EP + fiscal)
    qs = np.linspace(0, 100, 101)
    df = pd.concat([pd.DataFrame({"Q": qs, "P": PD(qs), "serie": "Demanda"}),
                    pd.DataFrame({"Q": qs, "P": PS(qs), "serie": "Oferta"})])
    df = df[df.P >= 0]
    c1, c2 = st.columns(2)
    with c1:
        ch = _lines(df, "Q", "P", xt="Cantidad", yt="Precio", colors={"Demanda": AZUL, "Oferta": ROJO})
        if tipo != "Mercado libre":
            lo, hi = sorted([Pv, Pc])
            area = pd.DataFrame({"Q": np.linspace(Q, 60, 30) if Q <= 60 else np.linspace(60, Q, 30)})
            area["d"], area["s"] = PD(area.Q), PS(area.Q)
            ch += alt.Chart(area).mark_area(opacity=0.35, color=NARANJA).encode(x="Q:Q", y="d:Q", y2="s:Q")
            ch += alt.Chart(pd.DataFrame({"P": [Pc, Pv]})).mark_rule(strokeDash=[4, 3], color=GRIS).encode(y="P:Q")
        ch += alt.Chart(pd.DataFrame({"Q": [Q]})).mark_rule(strokeDash=[4, 3], color=GRIS).encode(x="Q:Q")
        _chart(ch, 320)
        st.caption("Área naranja: pérdida irrecuperable de eficiencia.")
    with c2:
        _chart(_bars({"Consumidores": EC - 900, "Productores": EP - 450, "Estado": fiscal, "Pérdida (PIE)": -PIE},
                     "Cambio frente al mercado libre"), 320)
    m = st.columns(4)
    m[0].metric("Cantidad", f"{Q:.1f}", f"{Q - 60:+.1f}")
    m[1].metric("Paga el comprador", f"{Pc:.2f}")
    m[2].metric("Recibe el vendedor", f"{Pv:.2f}")
    m[3].metric("Pérdida irrecuperable", f"{PIE:.1f}")
    if nota:
        st.warning(nota)
    _insight("Duplica el impuesto y mira la pérdida: crece aproximadamente cuatro veces.")


def elasticidad():
    P = st.slider("Precio", 1.0, 49.0, 20.0, 0.5, key="el_p")
    ps = np.linspace(0, 50, 101)
    q = 100 - 2 * P
    e = -2 * P / q
    tipo = "ELÁSTICA" if abs(e) > 1 else ("UNITARIA" if math.isclose(abs(e), 1) else "INELÁSTICA")
    c1, c2 = st.columns(2)
    with c1:
        d = pd.DataFrame({"Q": 100 - 2 * ps, "P": ps,
                          "serie": np.where(ps > 25, "Tramo elástico", "Tramo inelástico")})
        ch = _lines(d, "Q", "P", xt="Cantidad", yt="Precio", colors={"Tramo elástico": AZUL, "Tramo inelástico": NARANJA})
        ch += _points(pd.DataFrame({"Q": [q], "P": [P], "etiqueta": [f"ε = {e:.2f}"]}), "Q", "P")
        _chart(ch, 300)
    with c2:
        it = pd.DataFrame({"P": ps, "IT": ps * (100 - 2 * ps), "serie": "Ingreso total"})
        ch = _lines(it, "P", "IT", xt="Precio", yt="Ingreso total", colors={"Ingreso total": VERDE})
        ch += _points(pd.DataFrame({"P": [P], "IT": [P * q], "etiqueta": [f"IT = {P * q:,.0f}"]}), "P", "IT")
        _chart(ch, 300)
    m = st.columns(3)
    m[0].metric("Cantidad", f"{q:.0f}")
    m[1].metric("Elasticidad", f"{e:.2f}", tipo, delta_color="off")
    m[2].metric("Ingreso total", f"{P * q:,.0f}")
    _insight("El ingreso total es máximo justo donde la demanda es unitaria (P = 25). "
             "Por encima, bajar el precio aumenta el ingreso; por debajo, subirlo lo aumenta.")


def consumidor():
    c = st.columns(4)
    M = c[0].slider("Ingreso", 50, 300, 100, 10, key="co_m")
    Px = c[1].slider("Precio de x", 1.0, 10.0, 2.0, 0.5, key="co_px")
    Py = c[2].slider("Precio de y", 1.0, 10.0, 5.0, 0.5, key="co_py")
    a = c[3].slider("Peso de x en U (a)", 0.1, 0.9, 0.5, 0.05, key="co_a")
    x, y = a * M / Px, (1 - a) * M / Py
    U = x ** a * y ** (1 - a)
    xs = np.linspace(0.5, M / Px * 1.3, 120)
    ic = (U / xs ** a) ** (1 / (1 - a))
    df = pd.concat([pd.DataFrame({"x": xs, "y": M / Py - Px / Py * xs, "serie": "Restricción presupuestaria"}),
                    pd.DataFrame({"x": xs, "y": ic, "serie": "Curva de indiferencia óptima"})])
    df = df[(df.y >= 0) & (df.y <= M / Py * 1.4)]
    ch = _lines(df, "x", "y", xt="Bien x", yt="Bien y",
                colors={"Restricción presupuestaria": AZUL, "Curva de indiferencia óptima": VERDE})
    ch += _points(pd.DataFrame({"x": [x], "y": [y], "etiqueta": [f"Óptimo ({x:.1f}, {y:.1f})"]}), "x", "y")
    _chart(ch)
    m = st.columns(4)
    m[0].metric("x*", f"{x:.2f}"); m[1].metric("y*", f"{y:.2f}")
    m[2].metric("Gasto en x", f"{a:.0%} del ingreso"); m[3].metric("TMS = Px/Py", f"{Px / Py:.2f}")
    _insight("Cambia el precio de y: x* no se mueve. Con Cobb-Douglas, el gasto en cada bien es una proporción fija del ingreso.")


def slutsky():
    M, Px0, Py, a = 100, 2.0, 5.0, 0.5
    Px1 = st.slider("Nuevo precio de x (inicial = 2)", 0.5, 6.0, 4.0, 0.25, key="sl_px")
    x0 = a * M / Px0
    x1 = a * M / Px1
    xc = a * (M + (Px1 - Px0) * x0) / Px1
    ES, EI = xc - x0, x1 - xc
    _chart(_bars({"Efecto sustitución": ES, "Efecto ingreso": EI, "Efecto total": ES + EI}, "Cambio en x", ",.2f"), 300)
    m = st.columns(3)
    m[0].metric("x inicial", f"{x0:.2f}"); m[1].metric("x compensado", f"{xc:.2f}"); m[2].metric("x final", f"{x1:.2f}")
    _insight("Baja el precio por debajo de 2: ambos efectos se vuelven positivos. "
             "Como x es normal, el efecto ingreso refuerza al efecto sustitución.")


def costos():
    c = st.columns(4)
    CF = c[0].slider("Costo fijo", 0, 400, 100, 10, key="cs_cf")
    b = c[1].slider("b (costo lineal)", 0, 30, 10, 1, key="cs_b")
    cc = c[2].slider("c (costo cuadrático)", 0.2, 3.0, 1.0, 0.1, key="cs_c")
    P = c[3].slider("Precio de mercado", 0, 80, 35, 1, key="cs_p")
    q = np.linspace(1, 40, 120)
    df = pd.concat([pd.DataFrame({"q": q, "costo": b + 2 * cc * q, "serie": "CMg"}),
                    pd.DataFrame({"q": q, "costo": CF / q + b + cc * q, "serie": "CTMe"}),
                    pd.DataFrame({"q": q, "costo": b + cc * q, "serie": "CVMe"})])
    df = df[df.costo <= 120]
    qe = math.sqrt(CF / cc) if CF else 0
    cme_min = CF / qe + b + cc * qe if CF else b
    qopt = max((P - b) / (2 * cc), 0)
    cierra = P < b  # mín CVMe = b (en q→0)
    ch = _lines(df, "q", "costo", xt="Cantidad", yt="Costo / precio", colors={"CMg": ROJO, "CTMe": AZUL, "CVMe": MORADO})
    ch += alt.Chart(pd.DataFrame({"y": [P]})).mark_rule(color=VERDE, strokeWidth=2).encode(y="y:Q")
    if CF:
        ch += _points(pd.DataFrame({"q": [qe], "costo": [cme_min], "etiqueta": ["Mín CTMe"]}), "q", "costo", color=AZUL)
    _chart(ch)
    profit = P * qopt - (CF + b * qopt + cc * qopt ** 2)
    m = st.columns(3)
    m[0].metric("Escala eficiente (mín CTMe)", f"q = {qe:.1f}", f"costo {cme_min:.1f}", delta_color="off")
    m[1].metric("Producción óptima (P = CMg)", "0 (cierra)" if cierra else f"{qopt:.1f}")
    m[2].metric("Beneficio", f"{-CF if cierra else profit:,.1f}")
    if cierra:
        st.error("El precio no cubre el mínimo del costo variable medio: la empresa cierra temporalmente y pierde solo su costo fijo.")
    elif profit < 0:
        st.warning("Hay pérdidas, pero se cubren los costos variables: en el corto plazo conviene seguir produciendo.")
    else:
        st.success("Hay beneficios económicos: en el largo plazo entrarán nuevas empresas y el precio bajará hacia el mínimo del CTMe.")
    _insight("La línea verde es el precio. La empresa competitiva produce donde el precio corta al costo marginal.")


def monopolio():
    c = st.columns(3)
    a = c[0].slider("Intercepto de la demanda (a)", 50, 200, 100, 10, key="mo_a")
    cm = c[1].slider("Costo marginal", 0, 80, 20, 5, key="mo_c")
    n = c[2].slider("Número de empresas (Cournot)", 1, 20, 1, key="mo_n")
    if cm >= a:
        st.warning("El costo marginal supera la disposición máxima a pagar: no hay mercado.")
        return
    Q = np.linspace(0, a, 100)
    df = pd.concat([pd.DataFrame({"Q": Q, "P": a - Q, "serie": "Demanda"}),
                    pd.DataFrame({"Q": Q[Q <= a / 2], "P": a - 2 * Q[Q <= a / 2], "serie": "Ingreso marginal"}),
                    pd.DataFrame({"Q": Q, "P": cm + 0 * Q, "serie": "Costo marginal"})])
    Qm, Pm = (a - cm) / 2, (a + cm) / 2
    Qn = n * (a - cm) / (n + 1); Pn = a - Qn
    Qc = a - cm
    dwl = pd.DataFrame({"Q": np.linspace(Qn, Qc, 30)}); dwl["d"] = a - dwl.Q; dwl["s"] = cm
    ch = _lines(df, "Q", "P", xt="Cantidad", yt="Precio", colors={"Demanda": AZUL, "Ingreso marginal": MORADO, "Costo marginal": ROJO})
    ch += alt.Chart(dwl).mark_area(opacity=0.35, color=NARANJA).encode(x="Q:Q", y="d:Q", y2="s:Q")
    ch += _points(pd.DataFrame({"Q": [Qn, Qc], "P": [Pn, cm],
                                "etiqueta": ["Monopolio" if n == 1 else f"Cournot n={n}", "Competencia"]}), "Q", "P")
    _chart(ch)
    m = st.columns(4)
    m[0].metric("Precio", f"{Pn:.1f}", f"{Pn - cm:+.1f} sobre CMg", delta_color="inverse")
    m[1].metric("Cantidad", f"{Qn:.1f}", f"{Qn - Qc:+.1f} vs competencia")
    m[2].metric("Índice de Lerner", f"{(Pn - cm) / Pn:.3f}")
    m[3].metric("Pérdida irrecuperable", f"{0.5 * (Pn - cm) * (Qc - Qn):,.1f}")
    _insight("Sube el número de empresas: el precio converge al costo marginal y el área naranja desaparece. "
             "Más competencia, menos pérdida de eficiencia.")


def dilema():
    PAGOS = {("C", "C"): (50, 50), ("C", "T"): (10, 70), ("T", "C"): (70, 10), ("T", "T"): (30, 30)}
    ss = st.session_state
    ss.setdefault("dl_hist", [])
    rival = st.selectbox("Estrategia de la otra empresa",
                         ["Ojo por ojo (tit-for-tat)", "Siempre traiciona", "Siempre coopera", "Aleatoria"], key="dl_rival")
    st.caption("Eres la empresa A en un cártel. Cooperar = mantener el precio alto; traicionar = bajar el precio. Juegan 10 rondas.")
    hist = ss["dl_hist"]

    def jugar(mia):
        if len(hist) >= 10:
            return
        if rival.startswith("Ojo"):
            suya = hist[-1][0] if hist else "C"
        elif rival.startswith("Siempre t"):
            suya = "T"
        elif rival.startswith("Siempre c"):
            suya = "C"
        else:
            suya = np.random.choice(["C", "T"])
        hist.append((mia, suya, *PAGOS[(mia, suya)]))

    c = st.columns(3)
    c[0].button("🤝 Cooperar", on_click=jugar, args=("C",), key="dl_c", width="stretch", disabled=len(hist) >= 10)
    c[1].button("🗡️ Traicionar", on_click=jugar, args=("T",), key="dl_t", width="stretch", disabled=len(hist) >= 10)
    c[2].button("🔄 Reiniciar", on_click=lambda: ss.__setitem__("dl_hist", []), key="dl_r", width="stretch")
    st.table(pd.DataFrame({"": ["Coopera", "Traiciona"], "B coopera": ["50, 50", "70, 10"], "B traiciona": ["10, 70", "30, 30"]}).set_index(""))
    if hist:
        df = pd.DataFrame(hist, columns=["Tú", "Rival", "Tu pago", "Pago rival"])
        df.index = range(1, len(df) + 1)
        df[["Tú", "Rival"]] = df[["Tú", "Rival"]].replace({"C": "Coopera", "T": "Traiciona"})
        st.dataframe(df, width="stretch")
        m = st.columns(3)
        m[0].metric("Tu puntaje", int(df["Tu pago"].sum()))
        m[1].metric("Puntaje rival", int(df["Pago rival"].sum()))
        m[2].metric("Rondas", f"{len(df)}/10")
        if len(hist) == 10:
            st.success("Juego terminado. Contra «ojo por ojo», cooperar siempre da 500; traicionar desde el inicio da como máximo 340.")
    _insight("En una sola ronda conviene traicionar. En juegos repetidos, la amenaza de castigo hace sostenible la cooperación (Axelrod, 1984).")


def lorenz():
    presets = {"Igualdad perfecta": [20, 20, 20, 20, 20], "Desigualdad moderada": [8, 13, 18, 23, 38],
               "Desigualdad alta": [4, 8, 12, 20, 56]}
    p = st.radio("Escenario", list(presets) + ["Personalizado"], horizontal=True, key="lz_p")
    vals = presets.get(p, [5, 10, 15, 20, 50])
    cols = st.columns(5)
    q = [cols[i].number_input(f"Quintil {i + 1} (%)", 0.0, 100.0, float(vals[i]), 1.0, key=f"lz_{p}_{i}",
                              disabled=p != "Personalizado") for i in range(5)]
    tot = sum(q) or 1
    sh = np.array(q) / tot
    acum = np.insert(np.cumsum(sh), 0, 0)
    pob = np.linspace(0, 1, 6)
    gini = 1 - np.sum((pob[1:] - pob[:-1]) * (acum[1:] + acum[:-1]))
    df = pd.concat([pd.DataFrame({"poblacion": pob, "ingreso": acum, "serie": "Curva de Lorenz"}),
                    pd.DataFrame({"poblacion": pob, "ingreso": pob, "serie": "Igualdad perfecta"})])
    area = pd.DataFrame({"poblacion": pob, "l": acum, "d": pob})
    ch = alt.Chart(area).mark_area(opacity=0.3, color=NARANJA).encode(x="poblacion:Q", y="d:Q", y2="l:Q")
    ch += _lines(df, "poblacion", "ingreso", xt="% acumulado de población", yt="% acumulado del ingreso",
                 colors={"Curva de Lorenz": AZUL, "Igualdad perfecta": GRIS})
    _chart(ch)
    m = st.columns(2)
    m[0].metric("Coeficiente de Gini (aprox. por quintiles)", f"{gini:.3f}")
    m[1].metric("Razón Q5/Q1", f"{sh[4] / sh[0]:.1f}" if sh[0] > 0 else "∞")
    _insight("El Gini es el área naranja dividida por el área bajo la diagonal. Con quintiles se subestima un poco respecto al cálculo con microdatos.")


def externalidad():
    c = st.columns(2)
    E = c[0].slider("Costo externo por unidad", 0, 40, 20, key="ex_e")
    t = c[1].slider("Impuesto por unidad", 0, 40, 0, key="ex_t")
    Q = np.linspace(0, 100, 101)
    df = pd.concat([pd.DataFrame({"Q": Q, "P": 100 - Q, "serie": "Demanda (beneficio marginal)"}),
                    pd.DataFrame({"Q": Q, "P": 10 + Q, "serie": "Costo marginal privado"}),
                    pd.DataFrame({"Q": Q, "P": 10 + Q + E, "serie": "Costo marginal social"})])
    df = df[(df.P >= 0) & (df.P <= 110)]
    Qm = (90 - t) / 2
    Qs = (90 - E) / 2
    pie = (Qm - Qs) ** 2
    ch = _lines(df, "Q", "P", xt="Cantidad", yt="Precio / costo",
                colors={"Demanda (beneficio marginal)": AZUL, "Costo marginal privado": ROJO, "Costo marginal social": MORADO},
                dash=["Costo marginal social"])
    ch += _points(pd.DataFrame({"Q": [Qm, Qs], "P": [100 - Qm, 100 - Qs],
                                "etiqueta": ["Mercado" if t else "Mercado sin impuesto", "Óptimo social"]}), "Q", "P")
    _chart(ch)
    m = st.columns(3)
    m[0].metric("Cantidad de mercado", f"{Qm:.1f}")
    m[1].metric("Cantidad óptima", f"{Qs:.1f}")
    m[2].metric("Pérdida de eficiencia", f"{pie:.1f}")
    if t == E and E > 0:
        st.success("El impuesto iguala el costo externo: es el impuesto pigouviano óptimo y la pérdida desaparece.")
    _insight("Busca el impuesto que elimina la pérdida de eficiencia. ¿Coincide con el costo externo?")


# =============================================================================
# MACROECONOMÍA
# =============================================================================
def pib():
    st.caption("Edita precios y cantidades. El año base es 2020.")
    base = pd.DataFrame({"Bien": ["Café", "Pan", "Celulares"], "P 2020": [2.0, 4.0, 100.0], "Q 2020": [100, 50, 3],
                         "P 2021": [3.0, 5.0, 90.0], "Q 2021": [110, 55, 4]})
    d = st.data_editor(base, key="pib_ed", width="stretch", hide_index=True, disabled=["Bien"])
    n20 = (d["P 2020"] * d["Q 2020"]).sum(); n21 = (d["P 2021"] * d["Q 2021"]).sum()
    r21 = (d["P 2020"] * d["Q 2021"]).sum()
    defl = n21 / r21 * 100 if r21 else 0
    m = st.columns(4)
    m[0].metric("PIB nominal 2021", f"{n21:,.0f}", f"{(n21 / n20 - 1):+.1%}")
    m[1].metric("PIB real 2021", f"{r21:,.0f}", f"{(r21 / n20 - 1):+.1%} crecimiento real")
    m[2].metric("Deflactor 2021", f"{defl:.1f}")
    m[3].metric("Inflación (deflactor)", f"{defl / 100 - 1:.1%}")
    _chart(_bars({"PIB nominal 2020": n20, "PIB nominal 2021": n21, "PIB real 2021": r21}, "Valor"), 260)
    _insight("Pon los precios de 2021 iguales a los de 2020: el PIB nominal y el real coinciden. Solo las cantidades mueven el PIB real.")


def regla70():
    g = st.slider("Tasa de crecimiento anual (%)", 0.5, 10.0, 3.5, 0.5, key="r70_g")
    t = np.arange(0, 51)
    df = pd.concat([pd.DataFrame({"año": t, "ingreso": 100 * (1 + gg / 100) ** t, "serie": f"{gg}% anual"})
                    for gg in sorted({1.0, g, 7.0})])
    ch = _lines(df, "año", "ingreso", xt="Años", yt="Ingreso (año 0 = 100)")
    ch += alt.Chart(pd.DataFrame({"y": [200]})).mark_rule(strokeDash=[4, 3], color=GRIS).encode(y="y:Q")
    _chart(ch)
    m = st.columns(2)
    m[0].metric("Regla del 70", f"{70 / g:.1f} años")
    m[1].metric("Cálculo exacto ln2 / ln(1+g)", f"{math.log(2) / math.log(1 + g / 100):.1f} años")
    _insight("En 50 años, crecer 7% en lugar de 1% multiplica el ingreso unas 18 veces más. Las diferencias pequeñas se acumulan.")


def solow():
    c = st.columns(4)
    s = c[0].slider("Tasa de ahorro s", 0.05, 0.6, 0.25, 0.01, key="so_s")
    n = c[1].slider("Crecimiento poblacional n", 0.0, 0.05, 0.01, 0.005, key="so_n")
    d = c[2].slider("Depreciación δ", 0.01, 0.10, 0.05, 0.01, key="so_d")
    a = c[3].slider("Participación del capital α", 0.2, 0.6, 1 / 3, 0.01, key="so_a")
    s2 = st.slider("En el año 40 la tasa de ahorro cambia a:", 0.05, 0.6, s, 0.01, key="so_s2")
    kss = lambda ss: (ss / (n + d)) ** (1 / (1 - a))
    T = 150
    k = np.empty(T); k[0] = kss(s)
    for i in range(T - 1):
        si = s if i < 40 else s2
        k[i + 1] = k[i] + si * k[i] ** a - (n + d) * k[i]
    y = k ** a
    c1, c2 = st.columns(2)
    with c1:
        kk = np.linspace(0.01, max(kss(max(s, s2)) * 1.5, 1), 150)
        df = pd.concat([pd.DataFrame({"k": kk, "v": s * kk ** a, "serie": "Inversión s·f(k)"}),
                        pd.DataFrame({"k": kk, "v": (n + d) * kk, "serie": "Reposición (n+δ)k"}),
                        pd.DataFrame({"k": kk, "v": kk ** a, "serie": "Producción f(k)"})])
        ch = _lines(df, "k", "v", xt="Capital por trabajador k", yt="", colors={
            "Producción f(k)": GRIS, "Inversión s·f(k)": VERDE, "Reposición (n+δ)k": ROJO})
        ch += _points(pd.DataFrame({"k": [kss(s)], "v": [(n + d) * kss(s)], "etiqueta": ["k*"]}), "k", "v")
        _chart(ch, 300)
    with c2:
        ch = _lines(pd.DataFrame({"año": range(T), "y": y, "serie": "Ingreso por trabajador"}), "año", "y",
                    xt="Años", yt="y", colors={"Ingreso por trabajador": AZUL})
        _chart(ch, 300)
    m = st.columns(4)
    m[0].metric("k*", f"{kss(s):.2f}"); m[1].metric("y*", f"{kss(s) ** a:.2f}")
    m[2].metric("y* nuevo", f"{kss(s2) ** a:.2f}", f"{kss(s2) ** a / kss(s) ** a - 1:+.1%}")
    m[3].metric("Ahorro de la regla de oro", f"{a:.2f}")
    _insight("Sube el ahorro en el año 40: el ingreso crece durante la transición y luego se estabiliza en un nivel más alto. "
             "Sin progreso tecnológico no hay crecimiento permanente.")


def bono():
    c = st.columns(4)
    F = c[0].number_input("Valor nominal", 100_000, 10_000_000, 1_000_000, 100_000, key="bo_f")
    cup = c[1].slider("Cupón anual (%)", 0.0, 20.0, 9.0, 0.5, key="bo_c")
    i = c[2].slider("Tasa de mercado (%)", 0.5, 25.0, 11.0, 0.5, key="bo_i")
    n = c[3].slider("Plazo (años)", 1, 30, 5, key="bo_n")
    price = lambda r: sum(cup / 100 * F / (1 + r / 100) ** t for t in range(1, n + 1)) + F / (1 + r / 100) ** n
    rs = np.linspace(0.5, 25, 60)
    df = pd.DataFrame({"tasa": rs, "precio": [price(r) for r in rs], "serie": "Precio del bono"})
    ch = _lines(df, "tasa", "precio", xt="Tasa de mercado (%)", yt="Precio", colors={"Precio del bono": AZUL})
    ch += _points(pd.DataFrame({"tasa": [i], "precio": [price(i)], "etiqueta": [f"{price(i):,.0f}"]}), "tasa", "precio")
    ch += alt.Chart(pd.DataFrame({"y": [F]})).mark_rule(strokeDash=[4, 3], color=GRIS).encode(y="y:Q")
    _chart(ch)
    p = price(i)
    st.metric("Precio del bono", f"{p:,.0f}", "sobre la par" if p > F else ("a la par" if math.isclose(p, F, rel_tol=1e-6) else "bajo la par"),
              delta_color="off")
    _insight("Cuando la tasa de mercado supera al cupón, el bono se vende bajo la par. Aumenta el plazo: el precio se vuelve más sensible a la tasa.")


def multiplicador_monetario():
    c = st.columns(3)
    rr = c[0].slider("Encaje (rr)", 0.02, 0.5, 0.08, 0.01, key="mm_rr")
    cc = c[1].slider("Efectivo / depósitos (c)", 0.0, 1.0, 0.25, 0.05, key="mm_c")
    B = c[2].slider("Base monetaria (billones)", 50, 300, 150, 10, key="mm_b")
    m = (1 + cc) / (cc + rr)
    rondas = np.arange(1, 13)
    dep = 100 * ((1 - rr) / (1 + cc)) ** (rondas - 1)
    df = pd.DataFrame({"ronda": rondas, "nuevo depósito": dep})
    ch = alt.Chart(df).mark_bar(color=AZUL).encode(x=alt.X("ronda:O", title="Ronda de préstamos"),
                                                   y=alt.Y("nuevo depósito:Q", title="Nuevos depósitos (de 100 iniciales)"))
    _chart(ch, 260)
    k = st.columns(2)
    k[0].metric("Multiplicador", f"{m:.3f}")
    k[1].metric("Oferta monetaria M", f"{m * B:,.1f} billones")
    _insight("Cada depósito se presta parcialmente y vuelve al sistema como un nuevo depósito, cada vez más pequeño. "
             "Un encaje más alto o más preferencia por el efectivo reducen el multiplicador.")


def multiplicador():
    c = st.columns(2)
    pmc = c[0].slider("Propensión marginal a consumir", 0.1, 0.95, 0.8, 0.05, key="mk_c")
    dG = c[1].slider("Aumento del gasto público", 10, 200, 100, 10, key="mk_g")
    r = np.arange(1, 16)
    ronda = dG * pmc ** (r - 1)
    df = pd.DataFrame({"ronda": r, "gasto": ronda, "acumulado": np.cumsum(ronda)})
    bars = alt.Chart(df).mark_bar(color=VERDE).encode(x=alt.X("ronda:O", title="Ronda"), y=alt.Y("gasto:Q", title="Gasto de la ronda"))
    line = alt.Chart(df).mark_line(color=AZUL, point=True, strokeWidth=3).encode(x="ronda:O", y=alt.Y("acumulado:Q", title="Acumulado"))
    _chart(alt.layer(bars, line).resolve_scale(y="independent"), 300)
    m = st.columns(3)
    m[0].metric("Multiplicador", f"{1 / (1 - pmc):.2f}")
    m[1].metric("Aumento total del PIB", f"{dG / (1 - pmc):,.0f}")
    m[2].metric("Logrado en 15 rondas", f"{df.acumulado.iloc[-1] / (dG / (1 - pmc)):.0%}")
    _insight("Barras: lo que se gasta en cada ronda. Línea: el efecto acumulado. Cuanto más consumen los hogares de cada peso adicional, mayor el multiplicador.")


def islm():
    c = st.columns(3)
    G = c[0].slider("Gasto público G", 0, 300, 100, 10, key="il_g")
    T = c[1].slider("Impuestos T", 0, 300, 100, 10, key="il_t")
    Mp = c[2].slider("Oferta real de dinero M/P", 600, 1600, 1000, 50, key="il_m")

    def eq(G, T, Mp):
        A = 200 - 0.75 * T + 200 + G
        Y = (A + 25 * Mp / 100) / (0.25 + 0.25)
        return Y, (Y - Mp) / 100

    Y0, r0 = eq(100, 100, 1000)
    Y1, r1 = eq(G, T, Mp)
    r = np.linspace(0, 10, 60)
    def IS(G, T): return (200 - 0.75 * T + 200 + G - 25 * r) / 0.25
    def LM(Mp): return Mp + 100 * r
    rows = [pd.DataFrame({"Y": IS(100, 100), "r": r, "serie": "IS inicial"}), pd.DataFrame({"Y": LM(1000), "r": r, "serie": "LM inicial"})]
    if (G, T) != (100, 100):
        rows.append(pd.DataFrame({"Y": IS(G, T), "r": r, "serie": "IS nueva"}))
    if Mp != 1000:
        rows.append(pd.DataFrame({"Y": LM(Mp), "r": r, "serie": "LM nueva"}))
    df = pd.concat(rows)
    ch = _lines(df, "Y", "r", xt="Producto Y", yt="Tasa de interés r",
                colors={"IS inicial": "#93c5fd", "LM inicial": "#fca5a5", "IS nueva": AZUL, "LM nueva": ROJO},
                dash=["IS inicial", "LM inicial"])
    ch += _points(pd.DataFrame({"Y": [Y0, Y1], "r": [r0, r1], "etiqueta": ["E₀", "E₁"]}), "Y", "r")
    _chart(ch)
    m = st.columns(3)
    m[0].metric("Producto Y", f"{Y1:,.0f}", f"{Y1 - Y0:+,.0f}")
    m[1].metric("Tasa de interés r", f"{r1:.2f}", f"{r1 - r0:+.2f}")
    m[2].metric("Inversión I = 200 − 25r", f"{200 - 25 * r1:.0f}", f"{-25 * (r1 - r0):+.0f}")
    _insight("Sube G y luego aumenta M/P: la política monetaria puede compensar la subida de la tasa y evitar el desplazamiento de la inversión.")


def daoa():
    c = st.columns(3)
    choque = c[0].selectbox("Choque", ["Caída de la demanda", "Aumento de la demanda",
                                        "Choque negativo de oferta", "Choque positivo de oferta"], key="da_ch")
    mag = c[1].slider("Magnitud", 5, 40, 20, 5, key="da_mag")
    politica = c[2].radio("Respuesta de política", ["Ninguna", "Estabilizar el producto"], key="da_pol")
    Yp = 100
    Y = np.linspace(60, 140, 81)
    ad, s = 200, 0
    if "demanda" in choque:
        ad += mag if "Aumento" in choque else -mag
    else:
        s = mag if "negativo" in choque else -mag
    if politica != "Ninguna":
        ad = 200 + s          # la política desplaza la DA para mantener Y = Yp
    # DA: P = ad − Y ; OACP: P = Y + s  →  equilibrio de corto plazo
    Ysr = (ad - s) / 2
    Psr = ad - Ysr
    if "demanda" in choque and politica == "Ninguna":
        Ylr, Plr, nota = Yp, ad - Yp, "Los salarios y precios se ajustan: el producto vuelve al potencial y solo cambian los precios."
    elif politica == "Ninguna":
        Ylr, Plr, nota = Yp, 100, "El choque de oferta es transitorio: al desaparecer, la economía vuelve al punto inicial, tras un periodo de estanflación."
    else:
        Ylr, Plr, nota = Ysr, Psr, "La política mantiene el producto en el potencial a costa de un nivel de precios diferente."
    df = pd.concat([
        pd.DataFrame({"Y": Y, "P": 200 - Y, "serie": "DA inicial"}),
        pd.DataFrame({"Y": Y, "P": 100 + (Y - Yp), "serie": "OACP inicial"}),
        pd.DataFrame({"Y": Y, "P": ad - Y, "serie": "DA nueva"}),
        pd.DataFrame({"Y": Y, "P": 100 + s + (Y - Yp), "serie": "OACP nueva"}),
    ])
    ch = _lines(df, "Y", "P", xt="Producto", yt="Nivel de precios",
                colors={"DA inicial": "#93c5fd", "OACP inicial": "#fca5a5", "DA nueva": AZUL, "OACP nueva": ROJO},
                dash=["DA inicial", "OACP inicial"])
    ch += alt.Chart(pd.DataFrame({"x": [Yp]})).mark_rule(color=GRIS, strokeWidth=3).encode(x="x:Q")
    ch += _points(pd.DataFrame({"Y": [100, Ysr], "P": [100, Psr], "etiqueta": ["Inicial", "Corto plazo"]}), "Y", "P")
    _chart(ch)
    m = st.columns(4)
    m[0].metric("Producto (corto plazo)", f"{Ysr:.1f}", f"{Ysr - 100:+.1f}")
    m[1].metric("Precios (corto plazo)", f"{Psr:.1f}", f"{Psr - 100:+.1f}", delta_color="inverse")
    m[2].metric("Producto (largo plazo)", f"{Ylr:.1f}")
    m[3].metric("Precios (largo plazo)", f"{Plr:.1f}")
    st.caption("Línea gris vertical: oferta agregada de largo plazo (producto potencial = 100).")
    st.info(nota)


def taylor():
    c = st.columns(4)
    rs = c[0].slider("Tasa real neutral r*", 0.0, 5.0, 2.0, 0.25, key="ty_r")
    ms = c[1].slider("Meta de inflación π*", 1.0, 5.0, 3.0, 0.5, key="ty_m")
    pi = c[2].slider("Inflación observada π", -2.0, 15.0, 6.0, 0.25, key="ty_pi")
    gap = c[3].slider("Brecha del producto (%)", -6.0, 6.0, -1.0, 0.5, key="ty_gap")
    rule = lambda p: rs + p + 0.5 * (p - ms) + 0.5 * gap
    ps = np.linspace(-2, 15, 60)
    df = pd.concat([pd.DataFrame({"pi": ps, "i": rule(ps), "serie": "Regla de Taylor"}),
                    pd.DataFrame({"pi": ps, "i": ps, "serie": "Tasa = inflación (tasa real 0)"})])
    ch = _lines(df, "pi", "i", xt="Inflación (%)", yt="Tasa de política (%)",
                colors={"Regla de Taylor": AZUL, "Tasa = inflación (tasa real 0)": GRIS}, dash=["Tasa = inflación (tasa real 0)"])
    ch += _points(pd.DataFrame({"pi": [pi], "i": [rule(pi)], "etiqueta": [f"{rule(pi):.2f}%"]}), "pi", "i")
    _chart(ch)
    m = st.columns(2)
    m[0].metric("Tasa recomendada", f"{rule(pi):.2f}%")
    m[1].metric("Tasa real implícita", f"{rule(pi) - pi:.2f}%")
    _insight("La regla tiene pendiente 1,5: ante 1 punto más de inflación, la tasa sube 1,5. Así la tasa real sube y se enfría la demanda (principio de Taylor).")


def phillips():
    c = st.columns(3)
    un = c[0].slider("Tasa natural de desempleo (%)", 4.0, 14.0, 10.0, 0.5, key="ph_un")
    u = c[1].slider("Desempleo que el gobierno quiere mantener (%)", 2.0, 16.0, 8.0, 0.5, key="ph_u")
    b = c[2].slider("Sensibilidad β", 0.2, 1.5, 0.5, 0.1, key="ph_b")
    T = 12
    pi = [3.0]
    for _ in range(T - 1):
        pi.append(pi[-1] - b * (u - un))
    df = pd.DataFrame({"año": range(T), "inflacion": pi, "serie": "Inflación (expectativas adaptativas)"})
    ch = _lines(df, "año", "inflacion", xt="Año", yt="Inflación (%)", colors={"Inflación (expectativas adaptativas)": ROJO})
    _chart(ch, 300)
    st.metric("Inflación en el año 11", f"{pi[-1]:.1f}%", f"{pi[-1] - 3:+.1f} pp")
    if u < un:
        st.warning("Mantener el desempleo por debajo de la tasa natural exige inflación cada vez mayor: la disyuntiva es solo temporal.")
    elif u > un:
        st.info("Con desempleo por encima de la tasa natural, la inflación cae año tras año: es el costo de la desinflación.")
    else:
        st.success("En la tasa natural la inflación se estabiliza: no hay presión para acelerar ni desacelerar.")


def deuda():
    c = st.columns(4)
    b0 = c[0].slider("Deuda inicial (% PIB)", 10, 120, 55, 5, key="de_b") / 100
    r = c[1].slider("Tasa real r (%)", -2.0, 10.0, 4.0, 0.5, key="de_r") / 100
    g = c[2].slider("Crecimiento real g (%)", -2.0, 8.0, 3.0, 0.5, key="de_g") / 100
    sp = c[3].slider("Balance primario (% PIB)", -5.0, 5.0, 0.0, 0.25, key="de_sp") / 100
    b = [b0]
    for _ in range(30):
        b.append((1 + r) / (1 + g) * b[-1] - sp)
    spstar = (r - g) / (1 + g) * b0
    df = pd.DataFrame({"año": range(31), "deuda": np.array(b) * 100, "serie": "Deuda / PIB"})
    ch = _lines(df, "año", "deuda", xt="Años", yt="Deuda / PIB (%)", colors={"Deuda / PIB": MORADO})
    ch += alt.Chart(pd.DataFrame({"y": [b0 * 100]})).mark_rule(strokeDash=[4, 3], color=GRIS).encode(y="y:Q")
    _chart(ch)
    m = st.columns(2)
    m[0].metric("Deuda en 30 años", f"{b[-1] * 100:.1f}% del PIB", f"{(b[-1] - b0) * 100:+.1f} pp", delta_color="inverse")
    m[1].metric("Balance primario que estabiliza la deuda", f"{spstar * 100:.2f}% del PIB")
    _insight("Si r > g, la deuda crece sola a menos que haya superávit primario. Si g > r, el crecimiento 'diluye' la deuda.")


def tcr():
    c = st.columns(4)
    e0 = c[0].number_input("TRM inicial", 2000, 6000, 4000, 50, key="tc_e0")
    e1 = c[1].number_input("TRM final", 2000, 6000, 4400, 50, key="tc_e1")
    pi = c[2].slider("Inflación Colombia (%)", -2.0, 20.0, 5.0, 0.5, key="tc_pi") / 100
    pis = c[3].slider("Inflación EE. UU. (%)", -2.0, 10.0, 2.0, 0.5, key="tc_pis") / 100
    dn = e1 / e0 - 1
    dr = (1 + dn) * (1 + pis) / (1 + pi) - 1
    _chart(_bars({"Variación nominal (%)": dn * 100, "Inflación externa (%)": pis * 100,
                  "Inflación local (%)": -pi * 100, "Variación real (%)": dr * 100}, "%", ",.2f"), 280)
    m = st.columns(2)
    m[0].metric("Tipo de cambio nominal", "Depreciación" if dn > 0 else "Apreciación", f"{dn:+.2%}", delta_color="off")
    m[1].metric("Tipo de cambio real", "Depreciación real" if dr > 0 else "Apreciación real", f"{dr:+.2%}", delta_color="off")
    if dr > 0:
        st.success("Los bienes colombianos se abaratan frente a los extranjeros: ganan competitividad los exportadores (flores, café, banano).")
    else:
        st.warning("Los bienes colombianos se encarecen en términos reales: pierden competitividad los exportadores y se abaratan las importaciones.")


def arancel():
    c = st.columns(2)
    Pw = c[0].slider("Precio mundial", 5, 45, 20, key="ar_pw")
    t = c[1].slider("Arancel por unidad", 0, 40, 10, key="ar_t")
    P = min(Pw + t, 50)
    qd0, qs0 = 100 - Pw, Pw
    qd1, qs1 = 100 - P, P
    imp = max(qd1 - qs1, 0)
    rec = t * imp
    dEC = -(P - Pw) * (qd0 + qd1) / 2
    dEP = (P - Pw) * (qs0 + qs1) / 2
    pie = -(dEC + dEP + rec)
    q = np.linspace(0, 100, 101)
    df = pd.concat([pd.DataFrame({"Q": q, "P": 100 - q, "serie": "Demanda interna"}),
                    pd.DataFrame({"Q": q, "P": q, "serie": "Oferta interna"})])
    c1, c2 = st.columns(2)
    with c1:
        ch = _lines(df, "Q", "P", xt="Cantidad", yt="Precio", colors={"Demanda interna": AZUL, "Oferta interna": ROJO})
        ch += alt.Chart(pd.DataFrame({"y": [Pw], "s": ["Precio mundial"]})).mark_rule(color=GRIS, strokeWidth=2).encode(y="y:Q")
        ch += alt.Chart(pd.DataFrame({"y": [P]})).mark_rule(color=NARANJA, strokeWidth=2, strokeDash=[5, 3]).encode(y="y:Q")
        _chart(ch, 300)
        st.caption("Gris: precio mundial. Naranja: precio interno con arancel.")
    with c2:
        _chart(_bars({"Consumidores": dEC, "Productores": dEP, "Recaudo": rec, "Pérdida neta": -pie}, "Cambio en bienestar"), 300)
    m = st.columns(3)
    m[0].metric("Importaciones", f"{imp:.0f}", f"{imp - (qd0 - qs0):+.0f}")
    m[1].metric("Producción local", f"{qs1:.0f}", f"{qs1 - qs0:+.0f}")
    m[2].metric("Pérdida neta de bienestar", f"{pie:,.0f}")
    _insight("Los consumidores pierden más de lo que ganan juntos los productores y el Estado. La diferencia es la pérdida de eficiencia.")


SIMULADORES = {
    "fpp": fpp, "ventaja": ventaja, "oferta_demanda": oferta_demanda, "intervencion": intervencion,
    "elasticidad": elasticidad, "consumidor": consumidor, "slutsky": slutsky, "costos": costos,
    "monopolio": monopolio, "dilema": dilema, "lorenz": lorenz, "externalidad": externalidad,
    "pib": pib, "regla70": regla70, "solow": solow, "bono": bono,
    "multiplicador_monetario": multiplicador_monetario, "multiplicador": multiplicador, "islm": islm,
    "daoa": daoa, "taylor": taylor, "phillips": phillips, "deuda": deuda, "tcr": tcr, "arancel": arancel,
}


def render(name):
    fn = SIMULADORES.get(name)
    if fn:
        fn()
