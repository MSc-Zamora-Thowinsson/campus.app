"""Laboratorios interactivos del curso de Inteligencia Artificial."""
import math
import re
import warnings
from collections import Counter, defaultdict

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from simuladores import SIMULADORES, _chart, _lines, _bars, _insight, AZUL, ROJO, VERDE, NARANJA, GRIS, MORADO

warnings.filterwarnings("ignore")


def _show(c):
    c = c.configure_axis(labelFontSize=12, titleFontSize=13).configure_legend(orient="bottom", labelFontSize=12, title=None)
    try:
        st.altair_chart(c, width="stretch")
    except TypeError:
        st.altair_chart(c, use_container_width=True)


def _co(v, d=2):
    return f"{v:,.{d}f}".replace(",", "|").replace(".", ",").replace("|", ".")


def _pct(v, d=1):
    return f"{100 * v:.{d}f}%".replace(".", ",")


def _scatter2(X, y, size=40, dom=None):
    df = pd.DataFrame({"x1": X[:, 0], "x2": X[:, 1], "clase": np.where(y == 1, "1", "0")})
    sc = alt.Scale(domain=dom[0]) if dom else alt.Undefined
    sc2 = alt.Scale(domain=dom[1]) if dom else alt.Undefined
    return alt.Chart(df).mark_circle(size=size, stroke="black", strokeWidth=0.4, opacity=0.9).encode(
        x=alt.X("x1:Q", title="x₁", scale=sc), y=alt.Y("x2:Q", title="x₂", scale=sc2),
        color=alt.Color("clase:N", scale=alt.Scale(domain=["0", "1"], range=[AZUL, ROJO]), legend=None))


def _regiones(pred, xr, yr, n=60):
    XX, YY = np.meshgrid(np.linspace(*xr, n), np.linspace(*yr, n))
    G = np.c_[XX.ravel(), YY.ravel()]
    P = pred(G)
    df = pd.DataFrame({"x1": G[:, 0], "x2": G[:, 1], "p": P})
    return alt.Chart(df).mark_square(size=55, opacity=0.35).encode(
        x="x1:Q", y="x2:Q", color=alt.Color("p:Q", scale=alt.Scale(domain=[0, 1], range=[AZUL, "#f8fafc", ROJO]), legend=None))


def _datos2d(tipo, n=300, ruido=0.2, seed=0):
    from sklearn.datasets import make_moons, make_circles, make_blobs
    if tipo == "Lunas":
        return make_moons(n, noise=ruido, random_state=seed)
    if tipo == "Círculos":
        return make_circles(n, noise=ruido / 2, factor=0.45, random_state=seed)
    if tipo == "Grupos separables":
        X, y = make_blobs(n, centers=[[-1, -1], [1.2, 1]], cluster_std=0.6 + ruido, random_state=seed)
        return X, y
    rng = np.random.default_rng(seed)                      # espiral
    t = np.sqrt(rng.uniform(0, 1, n)) * 3 * np.pi
    c = rng.integers(0, 2, n)
    r = t / (3 * np.pi) * 2
    ang = t + c * np.pi
    X = np.c_[r * np.cos(ang), r * np.sin(ang)] + rng.normal(0, ruido / 4, (n, 2))
    return X, c


# =============================================================================
# FUNDAMENTOS
# =============================================================================
def ia_sobreajuste_lab():
    c = st.columns(3)
    g = c[0].slider("Grado del polinomio", 1, 15, 3, key="isb_g")
    n = c[1].slider("Datos de entrenamiento", 8, 200, 15, key="isb_n")
    ruido = c[2].slider("Ruido", 0.0, 0.8, 0.25, 0.05, key="isb_r")
    rng = np.random.default_rng(1)
    x = np.sort(rng.uniform(0, 1, n)); y = np.sin(2 * np.pi * x) + rng.normal(0, ruido, n)
    xt = rng.uniform(0, 1, 400); yt = np.sin(2 * np.pi * xt) + rng.normal(0, ruido, 400)
    coef = np.polyfit(x, y, g)
    xs = np.linspace(0, 1, 300)
    curva = pd.concat([pd.DataFrame({"x": xs, "y": np.clip(np.polyval(coef, xs), -2.5, 2.5), "serie": f"Polinomio de grado {g}"}),
                       pd.DataFrame({"x": xs, "y": np.sin(2 * np.pi * xs), "serie": "Patrón verdadero"})])
    ch = _lines(curva, "x", "y", colors={f"Polinomio de grado {g}": ROJO, "Patrón verdadero": GRIS}, dash=["Patrón verdadero"])
    ch += alt.Chart(pd.DataFrame({"x": x, "y": y})).mark_circle(size=50, color=AZUL).encode(x="x:Q", y=alt.Y("y:Q", scale=alt.Scale(domain=[-2.5, 2.5])))
    _chart(ch, 300)
    rm = lambda a, b: math.sqrt(np.mean((a - b) ** 2))
    m = st.columns(3)
    m[0].metric("RMSE de entrenamiento", _co(rm(np.polyval(coef, x), y), 3))
    m[1].metric("RMSE con datos nuevos", _co(rm(np.polyval(coef, xt), yt), 3))
    m[2].metric("Parámetros / datos", f"{g + 1} / {n}")
    _insight("Sube el grado con pocos datos: el error de entrenamiento baja y el de datos nuevos se dispara. Luego aumenta los datos: con más ejemplos, el mismo polinomio flexible ya no puede memorizar el ruido.")


def ia_gradiente_lab():
    c = st.columns(3)
    eta = c[0].select_slider("Tasa de aprendizaje η", [0.001, 0.01, 0.05, 0.1, 0.3, 0.5, 0.9, 1.0, 1.05], 0.1, key="igr_e")
    pasos = c[1].slider("Pasos", 1, 200, 30, key="igr_p")
    w0 = c[2].slider("Pendiente inicial", -3.0, 3.0, -2.0, 0.5, key="igr_w")
    rng = np.random.default_rng(3)
    x = rng.normal(0, 1, 60); y = 1.5 * x + 0.5 + rng.normal(0, 0.5, 60)
    w, b, hist = w0, 0.0, []
    for _ in range(pasos):
        e = y - (w * x + b)
        hist.append((w, b, np.mean(e ** 2)))
        w += eta * 2 * np.mean(e * x); b += eta * 2 * np.mean(e)
        if abs(w) > 1e6:
            break
    H = pd.DataFrame(hist, columns=["w", "b", "mse"]); H["paso"] = np.arange(len(H))
    left = alt.Chart(H).mark_line(color=ROJO, point=True).encode(x=alt.X("paso:Q", title="Paso"), y=alt.Y("mse:Q", title="Error cuadrático medio", scale=alt.Scale(type="log")))
    xs = np.linspace(-3, 3, 20)
    right = alt.Chart(pd.DataFrame({"x": x, "y": y})).mark_circle(size=40, color=AZUL).encode(x="x:Q", y=alt.Y("y:Q", scale=alt.Scale(domain=[-6, 6])))
    right += alt.Chart(pd.DataFrame({"x": xs, "y": np.clip(w * xs + b, -6, 6)})).mark_line(color=ROJO, strokeWidth=3).encode(x="x:Q", y="y:Q")
    _show(alt.hconcat(left.properties(width=300, height=260), right.properties(width=300, height=260)))
    m = st.columns(3)
    m[0].metric("Pendiente aprendida", _co(w, 3) if abs(w) < 1e6 else "diverge")
    m[1].metric("Intercepto aprendido", _co(b, 3) if abs(b) < 1e6 else "diverge")
    m[2].metric("Error final", _co(H["mse"].iloc[-1], 4) if H["mse"].iloc[-1] < 1e9 else "∞")
    _insight("Los valores verdaderos son pendiente 1,5 e intercepto 0,5. Con η pequeña avanza lento; con η cercana a 1 empieza a rebotar; con η = 1,05 el error crece en cada paso y el entrenamiento diverge.")


@st.cache_resource(show_spinner=False)
def _cancer():
    from sklearn.datasets import load_breast_cancer
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LogisticRegression
    d = load_breast_cancer()
    X, y = d.data, (d.target == 0).astype(int)
    a, b, c, e = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
    m = make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=2000)).fit(a, c)
    return m.predict_proba(b)[:, 1], e


def ia_umbral_lab():
    p, y = _cancer()
    u = st.slider("Umbral para clasificar como maligno", 0.01, 0.99, 0.5, 0.01, key="ium_u")
    pred = (p >= u).astype(int)
    vp, fn = int(((pred == 1) & (y == 1)).sum()), int(((pred == 0) & (y == 1)).sum())
    fp, vn = int(((pred == 1) & (y == 0)).sum()), int(((pred == 0) & (y == 0)).sum())
    ths = np.linspace(0, 1, 201)
    roc = pd.DataFrame({"fpr": [((p >= t) & (y == 0)).sum() / (y == 0).sum() for t in ths],
                        "tpr": [((p >= t) & (y == 1)).sum() / (y == 1).sum() for t in ths]})
    ch = alt.Chart(roc).mark_line(color=AZUL, strokeWidth=3).encode(x=alt.X("fpr:Q", title="Tasa de falsos positivos"), y=alt.Y("tpr:Q", title="Sensibilidad"))
    ch += alt.Chart(pd.DataFrame({"fpr": [fp / max(fp + vn, 1)], "tpr": [vp / max(vp + fn, 1)]})).mark_circle(size=220, color=ROJO).encode(x="fpr:Q", y="tpr:Q")
    conf = pd.DataFrame({"Real \\ Predicho": ["Maligno", "Benigno"], "Predicho maligno": [vp, fp], "Predicho benigno": [fn, vn]}).set_index("Real \\ Predicho")
    c = st.columns([3, 2])
    with c[0]:
        _chart(ch, 300)
    with c[1]:
        st.dataframe(conf, width="stretch")
        st.metric("Sensibilidad", _pct(vp / max(vp + fn, 1)))
        st.metric("Precisión", _pct(vp / max(vp + fp, 1)))
        st.metric("Malignos que se escapan", fn)
    _insight("Bajar el umbral detecta más malignos (sube la sensibilidad) a cambio de más falsas alarmas. El punto rojo recorre la curva ROC: el modelo es el mismo, cambia la decisión.")


def ia_knn_lab():
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.model_selection import train_test_split
    c = st.columns(3)
    tipo = c[0].selectbox("Datos", ["Lunas", "Círculos", "Grupos separables"], key="ikn_t")
    k = c[1].slider("k (vecinos)", 1, 101, 15, 2, key="ikn_k")
    ruido = c[2].slider("Ruido", 0.05, 0.5, 0.25, 0.05, key="ikn_r")
    X, y = _datos2d(tipo, 400, ruido)
    a, b, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0)
    m = KNeighborsClassifier(k).fit(a, ya)
    xr = (X[:, 0].min() - 0.4, X[:, 0].max() + 0.4); yr = (X[:, 1].min() - 0.4, X[:, 1].max() + 0.4)
    _chart(_regiones(lambda G: m.predict_proba(G)[:, 1], xr, yr) + _scatter2(a, ya, 30), 340)
    s = st.columns(2)
    s[0].metric("Exactitud de entrenamiento", _pct(m.score(a, ya)))
    s[1].metric("Exactitud de prueba", _pct(m.score(b, yb)))
    _insight("Con k = 1 la exactitud de entrenamiento es 100% (cada punto es su propio vecino), pero la frontera es irregular. Con k muy grande la frontera se vuelve demasiado simple. La exactitud de prueba es la que manda.")


def ia_kmeans_lab():
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    c = st.columns(3)
    k = c[0].slider("Número de grupos k", 2, 8, 3, key="ikm_k")
    reales = c[1].slider("Grupos reales en los datos", 2, 6, 4, key="ikm_r")
    sd = c[2].slider("Dispersión de los grupos", 0.3, 2.0, 0.7, 0.1, key="ikm_s")
    from sklearn.datasets import make_blobs
    X, _ = make_blobs(400, centers=reales, cluster_std=sd, random_state=3)
    km = KMeans(k, n_init=10, random_state=0).fit(X)
    df = pd.DataFrame({"x1": X[:, 0], "x2": X[:, 1], "grupo": km.labels_.astype(str)})
    ch = alt.Chart(df).mark_circle(size=35, opacity=0.8).encode(x="x1:Q", y="x2:Q", color=alt.Color("grupo:N", legend=None, scale=alt.Scale(scheme="category10")))
    ch += alt.Chart(pd.DataFrame(km.cluster_centers_, columns=["x1", "x2"])).mark_point(shape="cross", size=400, color="black", strokeWidth=4).encode(x="x1:Q", y="x2:Q")
    _chart(ch, 330)
    m = st.columns(2)
    m[0].metric("Inercia", _co(km.inertia_, 1))
    m[1].metric("Coeficiente de silueta", _co(silhouette_score(X, km.labels_), 3))
    _insight("k-medias siempre encuentra k grupos, aunque los datos tengan otro número. Busca el k con mayor silueta y compáralo con el número real; con grupos muy dispersos, ningún k es claramente mejor.")


# =============================================================================
# NEURONAS Y REDES
# =============================================================================
def ia_neurona_lab():
    c = st.columns(4)
    w1 = c[0].slider("Peso w₁", -3.0, 3.0, 1.5, 0.1, key="ine_w1")
    w2 = c[1].slider("Peso w₂", -3.0, 3.0, -2.0, 0.1, key="ine_w2")
    b = c[2].slider("Sesgo b", -3.0, 3.0, 0.3, 0.1, key="ine_b")
    act = c[3].selectbox("Activación", ["Sigmoide", "Escalón", "ReLU", "Tangente hiperbólica"], key="ine_a")
    f = {"Sigmoide": lambda z: 1 / (1 + np.exp(-z)), "Escalón": lambda z: (z > 0).astype(float),
         "ReLU": lambda z: np.maximum(0, z), "Tangente hiperbólica": np.tanh}[act]
    XX, YY = np.meshgrid(np.linspace(-2, 2, 50), np.linspace(-2, 2, 50))
    Z = f(w1 * XX + w2 * YY + b)
    df = pd.DataFrame({"x1": XX.ravel(), "x2": YY.ravel(), "a": Z.ravel()})
    ch = alt.Chart(df).mark_square(size=80).encode(x=alt.X("x1:Q", title="x₁ (ingresos, estandarizado)"), y=alt.Y("x2:Q", title="x₂ (endeudamiento, estandarizado)"),
                                                  color=alt.Color("a:Q", title="Salida", scale=alt.Scale(scheme="redblue", reverse=True)))
    if abs(w2) > 1e-6:
        xs = np.linspace(-2, 2, 50)
        ln = pd.DataFrame({"x1": xs, "x2": -(w1 * xs + b) / w2})
        ln = ln[(ln.x2 >= -2) & (ln.x2 <= 2)]
        ch += alt.Chart(ln).mark_line(color="black", strokeWidth=3).encode(x="x1:Q", y="x2:Q")
    _chart(ch, 330)
    z = w1 * 1.2 + w2 * 0.8 + b
    m = st.columns(2)
    m[0].metric("z para x = (1,2; 0,8)", _co(z, 3))
    m[1].metric(f"Salida {act.lower()}", _co(float(f(np.array(z))), 4))
    _insight("La línea negra es la frontera z = 0. Los pesos la inclinan y el sesgo la desplaza. Una sola neurona siempre traza una frontera recta: para fronteras curvas hacen falta más neuronas.")


def ia_perceptron_lab():
    c = st.columns(3)
    comp = c[0].selectbox("Compuerta lógica", ["AND", "OR", "XOR", "NAND"], key="ipe_c")
    eta = c[1].select_slider("η", [0.05, 0.1, 0.5, 1.0], 0.1, key="ipe_e")
    ep = c[2].slider("Épocas", 0, 30, 5, key="ipe_n")
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = {"AND": [0, 0, 0, 1], "OR": [0, 1, 1, 1], "XOR": [0, 1, 1, 0], "NAND": [1, 1, 1, 0]}[comp]
    w, b = np.zeros(2), 0.0
    for _ in range(ep):
        for xi, yi in zip(X, y):
            yh = int(w @ xi + b > 0)
            w = w + eta * (yi - yh) * xi; b += eta * (yi - yh)
    pred = (X @ w + b > 0).astype(int)
    df = pd.DataFrame({"x1": X[:, 0], "x2": X[:, 1], "y": [str(v) for v in y], "ok": np.where(pred == np.array(y), "acierta", "falla")})
    ch = alt.Chart(df).mark_point(size=500, filled=True).encode(x=alt.X("x1:Q", scale=alt.Scale(domain=[-0.5, 1.5])), y=alt.Y("x2:Q", scale=alt.Scale(domain=[-0.5, 1.5])),
                                                               color=alt.Color("y:N", scale=alt.Scale(domain=["0", "1"], range=[ROJO, VERDE]), title="Salida deseada"),
                                                               shape=alt.Shape("ok:N", scale=alt.Scale(domain=["acierta", "falla"], range=["circle", "cross"]), title=None))
    if abs(w[1]) > 1e-9:
        xs = np.linspace(-0.5, 1.5, 30)
        ln = pd.DataFrame({"x1": xs, "x2": -(w[0] * xs + b) / w[1]})
        ch += alt.Chart(ln[(ln.x2 > -0.5) & (ln.x2 < 1.5)]).mark_line(color="black", strokeWidth=3).encode(x="x1:Q", y="x2:Q")
    _chart(ch, 320)
    m = st.columns(3)
    m[0].metric("Pesos", f"({_co(w[0])}; {_co(w[1])})")
    m[1].metric("Sesgo", _co(b))
    m[2].metric("Aciertos", f"{int((pred == np.array(y)).sum())} de 4")
    _insight("Aumenta las épocas: con AND, OR y NAND la recta termina separando las clases. Con XOR nunca lo logra, por muchas épocas que le des: ninguna recta separa esos puntos.")


def ia_red_lab():
    from sklearn.neural_network import MLPClassifier
    from sklearn.model_selection import train_test_split
    c = st.columns(4)
    tipo = c[0].selectbox("Datos", ["Lunas", "Círculos", "Espiral", "Grupos separables"], key="ire_t")
    h = c[1].select_slider("Neuronas por capa", [1, 2, 3, 5, 8, 16, 32, 64], 8, key="ire_h")
    capas = c[2].slider("Capas ocultas", 1, 3, 1, key="ire_c")
    act = c[3].selectbox("Activación", ["relu", "tanh", "logistic"], key="ire_a")
    X, y = _datos2d(tipo, 400, 0.2, 1)
    a, b, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0)
    with st.spinner("Entrenando la red…"):
        m = MLPClassifier((h,) * capas, activation=act, learning_rate_init=0.01, max_iter=1500, random_state=0).fit(a, ya)
    xr = (X[:, 0].min() - 0.3, X[:, 0].max() + 0.3); yr = (X[:, 1].min() - 0.3, X[:, 1].max() + 0.3)
    _chart(_regiones(lambda G: m.predict_proba(G)[:, 1], xr, yr) + _scatter2(a, ya, 25), 340)
    npar = sum(w.size for w in m.coefs_) + sum(b_.size for b_ in m.intercepts_)
    s = st.columns(3)
    s[0].metric("Parámetros", npar)
    s[1].metric("Exactitud de entrenamiento", _pct(m.score(a, ya)))
    s[2].metric("Exactitud de prueba", _pct(m.score(b, yb)))
    _insight("Con 1 o 2 neuronas la frontera es casi recta. Más neuronas y capas permiten fronteras más complejas: la espiral necesita bastantes. Con ReLU la frontera se ve hecha de tramos rectos; con tanh es más suave.")


def ia_lr_lab():
    c = st.columns(3)
    eta = c[0].select_slider("Tasa de aprendizaje", [0.01, 0.05, 0.1, 0.5, 1.0, 3.0, 10.0, 30.0], 0.5, key="ilr_e")
    ocultas = c[1].slider("Neuronas ocultas", 1, 8, 4, key="ilr_h")
    semilla = c[2].number_input("Semilla de inicialización", 0, 50, 3, key="ilr_s")
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float); y = np.array([[0], [1], [1], [0]], float)
    r = np.random.default_rng(int(semilla))
    W1, b1, W2, b2 = r.normal(0, 1, (2, ocultas)), np.zeros(ocultas), r.normal(0, 1, (ocultas, 1)), np.zeros(1)
    sig = lambda z: 1 / (1 + np.exp(-np.clip(z, -50, 50)))
    hist = []
    for _ in range(2000):
        A1 = np.tanh(X @ W1 + b1); Y = sig(A1 @ W2 + b2)
        hist.append(float(-np.mean(y * np.log(Y + 1e-12) + (1 - y) * np.log(1 - Y + 1e-12))))
        d2 = Y - y; d1 = (d2 @ W2.T) * (1 - A1 ** 2)
        W2 -= eta * A1.T @ d2 / 4; b2 -= eta * d2.mean(0); W1 -= eta * X.T @ d1 / 4; b1 -= eta * d1.mean(0)
    df = pd.DataFrame({"época": np.arange(2000), "pérdida": np.maximum(hist, 1e-6)})
    ch = alt.Chart(df).mark_line(color=ROJO).encode(x="época:Q", y=alt.Y("pérdida:Q", title="Entropía cruzada", scale=alt.Scale(type="log")))
    _chart(ch, 280)
    Y = sig(np.tanh(X @ W1 + b1) @ W2 + b2).ravel()
    m = st.columns(2)
    m[0].metric("Salidas para (0,0), (0,1), (1,0), (1,1)", " · ".join(_co(v, 2) for v in Y))
    m[1].metric("¿Aprendió XOR?", "sí" if np.all((Y > 0.5) == (y.ravel() == 1)) else "no")
    _insight("Con 1 neurona oculta la red no puede aprender XOR. Con 2 o más sí, aunque según la semilla a veces se queda atascada en una meseta. Las tasas enormes producen saltos y mesetas en la curva.")


@st.cache_data(show_spinner=False)
def _digitos():
    from sklearn.datasets import load_digits
    d = load_digits()
    return d.data, d.target, d.images


def ia_regularizacion_lab():
    from sklearn.neural_network import MLPClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    X, y, _ = _digitos()
    c = st.columns(3)
    alpha = c[0].select_slider("Penalización L2 (alpha)", [0.0, 0.001, 0.01, 0.1, 1.0, 3.0, 10.0, 30.0], 0.001, key="irg_a")
    n_tr = c[1].select_slider("Imágenes de entrenamiento", [50, 100, 200, 500, 1000], 200, key="irg_n")
    temprana = c[2].checkbox("Parada temprana", key="irg_e")
    a, b, ya, yb = train_test_split(X, y, train_size=n_tr, random_state=0, stratify=y)
    esc = StandardScaler().fit(a); a, b = esc.transform(a), esc.transform(b)
    with st.spinner("Entrenando…"):
        m = MLPClassifier((64,), alpha=alpha, max_iter=400, early_stopping=temprana, random_state=0).fit(a, ya)
    res = {"Entrenamiento": m.score(a, ya) * 100, "Prueba": m.score(b, yb) * 100}
    _chart(_bars(res, "Exactitud (%)", ".1f"), 240)
    pesos = np.concatenate([w.ravel() for w in m.coefs_])
    s = st.columns(3)
    s[0].metric("Brecha entrenamiento − prueba", f"{res['Entrenamiento'] - res['Prueba']:.1f} p.p.".replace(".", ","))
    s[1].metric("Tamaño medio de los pesos", _co(np.abs(pesos).mean(), 3))
    s[2].metric("Épocas", m.n_iter_)
    _insight("Con pocas imágenes la red memoriza (100% en entrenamiento) y la brecha es grande. Una penalización moderada encoge los pesos y reduce la brecha; una exagerada deja a la red sin capacidad y bajan ambas exactitudes.")


def ia_conv_lab():
    _, y, imgs = _digitos()
    filtros = {"Bordes verticales": [[1, 0, -1], [1, 0, -1], [1, 0, -1]], "Bordes horizontales": [[1, 1, 1], [0, 0, 0], [-1, -1, -1]],
               "Laplaciano (todos los bordes)": [[0, 1, 0], [1, -4, 1], [0, 1, 0]], "Desenfoque": [[1 / 9] * 3] * 3,
               "Enfocar": [[0, -1, 0], [-1, 5, -1], [0, -1, 0]]}
    c = st.columns(3)
    dig = c[0].selectbox("Dígito", list(range(10)), 3, key="icv_d")
    nombre = c[1].selectbox("Filtro", list(filtros), key="icv_f")
    relu = c[2].checkbox("Aplicar ReLU", True, key="icv_r")
    img = imgs[np.flatnonzero(y == dig)[0]] / 16
    K = np.array(filtros[nombre], float)
    out = np.array([[np.sum(img[i:i + 3, j:j + 3] * K) for j in range(6)] for i in range(6)])
    if relu:
        out = np.maximum(out, 0)
    def heat(M, t, scheme):
        n = M.shape[0]
        d = pd.DataFrame([(j, n - 1 - i, M[i, j]) for i in range(n) for j in range(n)], columns=["c", "f", "v"])
        return alt.Chart(d, title=t).mark_rect().encode(x=alt.X("c:O", axis=None), y=alt.Y("f:O", axis=None),
                                                      color=alt.Color("v:Q", scale=alt.Scale(scheme=scheme), legend=None)).properties(width=230, height=230)
    _show(alt.hconcat(heat(img, "Imagen 8 × 8", "greys"), heat(K, "Filtro 3 × 3", "redblue"), heat(out, "Mapa de características 6 × 6", "viridis")))
    st.caption(f"Activación máxima: {_co(out.max())} · Mínima: {_co(out.min())}")
    _insight("Cambia de filtro: cada uno resalta un rasgo distinto del mismo dígito. Una red convolucional aprende cientos de filtros así, y los de las primeras capas suelen parecerse a estos detectores de bordes.")


@st.cache_data(show_spinner=False)
def _embeddings(dim):
    from content.ia.intermedio_2 import CORPUS
    ns = {}
    exec(CORPUS, ns)
    fr = [re.findall(r"\w+", f) for f in ns["corpus"].lower().split("\n")]
    vocab = sorted({w for f in fr for w in f}); idx = {w: i for i, w in enumerate(vocab)}
    C = np.zeros((len(vocab), len(vocab)))
    for f in fr:
        for i, w in enumerate(f):
            for j in range(max(0, i - 3), min(len(f), i + 4)):
                if i != j:
                    C[idx[w], idx[f[j]]] += 1
    tot = C.sum(); pw = C.sum(1, keepdims=True) / tot; pc = C.sum(0, keepdims=True) / tot
    with np.errstate(divide="ignore"):
        ppmi = np.maximum(np.log((C / tot) / (pw * pc)), 0)
    U, S, _ = np.linalg.svd(ppmi)
    E = U[:, :dim] * S[:dim]
    return vocab, E / np.linalg.norm(E, axis=1, keepdims=True)


def ia_embeddings_lab():
    c = st.columns(2)
    dim = c[1].slider("Dimensiones del embedding", 2, 30, 8, key="iem_d")
    vocab, E = _embeddings(dim)
    utiles = [w for w in vocab if len(w) > 3]
    w = c[0].selectbox("Palabra", utiles, utiles.index("médico"), key="iem_w")
    sim = E @ E[vocab.index(w)]
    orden = [j for j in np.argsort(-sim) if vocab[j] != w][:8]
    res = {vocab[j]: float(sim[j]) for j in orden}
    _chart(_bars(res, "Similitud del coseno", ".3f"), 300)
    _insight("Con muy pocas dimensiones los vectores no alcanzan a separar los temas; con demasiadas, en un corpus tan pequeño, empiezan a reflejar ruido. Con 6 a 10 dimensiones aparecen vecinos con sentido.")


def ia_atencion_lab():
    c = st.columns(3)
    frase = c[0].text_input("Frase", "la contadora revisó el balance porque ella encontró un error", key="iat_f")
    escala = c[1].slider("Nitidez de la atención (1/temperatura)", 0.1, 5.0, 1.0, 0.1, key="iat_s")
    causal = c[2].checkbox("Máscara causal", key="iat_c")
    toks = re.findall(r"\w+", frase.lower())[:12] or ["sin", "texto"]
    n, d = len(toks), 16
    rng = np.random.default_rng(sum(map(ord, "".join(toks))) % 1000)
    base = {t: np.random.default_rng(sum(map(ord, t))).normal(0, 1, d) for t in set(toks)}
    X = np.array([base[t] for t in toks]) + 0.3 * np.array([np.sin(np.arange(d) * (p + 1) / 7) for p in range(n)])
    WQ, WK = rng.normal(0, d ** -0.5, (d, d)), rng.normal(0, d ** -0.5, (d, d))
    S = (X @ WQ) @ (X @ WK).T / math.sqrt(d) * escala
    if causal:
        S = np.where(np.triu(np.ones((n, n)), 1).astype(bool), -np.inf, S)
    A = np.exp(S - S.max(1, keepdims=True)); A = A / A.sum(1, keepdims=True)
    df = pd.DataFrame([(f"{i:02d} {toks[i]}", f"{j:02d} {toks[j]}", A[i, j]) for i in range(n) for j in range(n)], columns=["quien", "a", "peso"])
    ch = alt.Chart(df).mark_rect().encode(x=alt.X("a:O", title="Atiende a", axis=alt.Axis(labelAngle=-40)), y=alt.Y("quien:O", title="Palabra"),
                                          color=alt.Color("peso:Q", scale=alt.Scale(scheme="blues", domain=[0, 1]), title="Peso"))
    ch += alt.Chart(df).mark_text(fontSize=10).encode(x="a:O", y="quien:O", text=alt.Text("peso:Q", format=".2f"),
                                                     color=alt.condition(alt.datum.peso > 0.5, alt.value("white"), alt.value("black")))
    _chart(ch, 380)
    ent = -np.nansum(np.where(A > 0, A * np.log2(A), 0), axis=1).mean()
    st.caption(f"Entropía media de la atención: {_co(ent)} bits (máximo posible {_co(math.log2(n))})")
    _insight("Los pesos son aleatorios (el modelo no está entrenado), pero la mecánica es la real: cada fila suma 1. Sube la nitidez y cada palabra se concentra en una sola; bájala y la atención se reparte por igual. Activa la máscara para ver la matriz triangular de un modelo generativo.")


_TEXTO_LM = """el contador revisa la factura y el contador revisa el balance
la contadora registra la factura en el sistema contable
el sistema contable registra la cuenta por pagar
la cuenta por pagar se paga cuando la factura se aprueba
el auditor revisa el sistema y la cuenta y el balance
la empresa aprueba la factura y paga la cuenta"""


def ia_temperatura_lab():
    frases = [["<s>"] + re.findall(r"\w+", f) + ["</s>"] for f in _TEXTO_LM.split("\n")]
    cont = defaultdict(Counter)
    for f in frases:
        for a, b in zip(f, f[1:]):
            cont[a][b] += 1
    c = st.columns(3)
    T = c[0].slider("Temperatura", 0.05, 3.0, 1.0, 0.05, key="ite_t")
    top_p = c[1].slider("Top-p (núcleo)", 0.1, 1.0, 1.0, 0.05, key="ite_p")
    previa = c[2].selectbox("Palabra anterior", ["el", "la", "revisa", "factura", "cuenta"], key="ite_w")
    def dist(w):
        op = list(cont[w]); lg = np.log(np.array([cont[w][o] for o in op], float)) / T
        p = np.exp(lg - lg.max()); p /= p.sum()
        o = np.argsort(-p); keep = o[: np.searchsorted(np.cumsum(p[o]), top_p) + 1]
        q = np.zeros_like(p); q[keep] = p[keep]; return op, q / q.sum()
    op, p = dist(previa)
    _chart(_bars(dict(sorted(zip(op, p), key=lambda t: -t[1])), f"P(siguiente | «{previa}»)", ".3f"), 260)
    rng = np.random.default_rng(int(T * 100 + top_p * 10))
    textos = []
    for _ in range(3):
        w, out = "<s>", []
        while w != "</s>" and len(out) < 14:
            op_, p_ = dist(w); w = op_[rng.choice(len(op_), p=p_)]; out.append(w)
        textos.append(" ".join(x for x in out if x != "</s>"))
    st.markdown("**Tres textos generados:**\n" + "\n".join(f"- {t}" for t in textos))
    _insight("Con temperatura baja el modelo repite siempre lo más probable; con temperatura alta inventa combinaciones raras. Top-p corta la cola de palabras improbables antes de elegir. Los asistentes ajustan estos mismos parámetros.")


def ia_bpe_lab():
    c = st.columns(2)
    n = c[0].slider("Número de fusiones", 0, 60, 15, key="ibp_n")
    palabra = c[1].text_input("Palabra para tokenizar", "contadora", key="ibp_w").lower().strip() or "contadora"
    palabras = re.findall(r"\w+", _TEXTO_LM)
    vocab = Counter(" ".join(w) + " </w>" for w in palabras)
    fusiones = []
    for _ in range(n):
        pares = Counter()
        for w, f in vocab.items():
            s = w.split()
            for a, b in zip(s, s[1:]):
                pares[a, b] += f
        if not pares:
            break
        (a, b), _f = pares.most_common(1)[0]
        fusiones.append((a, b))
        pat = re.compile(r"(?<!\S)" + re.escape(a + " " + b) + r"(?!\S)")
        vocab = Counter({pat.sub(a + b, w): c_ for w, c_ in vocab.items()})
    toks = list(palabra) + ["</w>"]
    for a, b in fusiones:
        i, nuevo = 0, []
        while i < len(toks):
            if i < len(toks) - 1 and toks[i] == a and toks[i + 1] == b:
                nuevo.append(a + b); i += 2
            else:
                nuevo.append(toks[i]); i += 1
        toks = nuevo
    st.markdown("**Tokens:** " + " ".join(f"`{t.replace('</w>', '␣')}`" for t in toks))
    total = sum(len(w.split()) * f for w, f in vocab.items())
    m = st.columns(3)
    m[0].metric("Tokens de la palabra", len(toks))
    m[1].metric("Tokens del corpus", total)
    m[2].metric("Vocabulario", len({t for w in vocab for t in w.split()}))
    st.caption("Últimas fusiones: " + ", ".join(f"{a}+{b}" for a, b in fusiones[-8:]))
    _insight("Con 0 fusiones cada letra es un token. Cada fusión une el par más frecuente: el corpus se acorta y el vocabulario crece. Prueba una palabra que no está en el corpus (por ejemplo, «contabilidad»): se arma con piezas conocidas.")


def ia_difusion_lab():
    _, y, imgs = _digitos()
    c = st.columns(3)
    dig = c[0].selectbox("Dígito", list(range(10)), 0, key="idf_d")
    ab = c[1].slider("ᾱ (cuánta señal queda)", 0.0, 1.0, 0.5, 0.01, key="idf_a")
    sem = c[2].number_input("Semilla del ruido", 0, 99, 0, key="idf_s")
    x0 = imgs[np.flatnonzero(y == dig)[0]].ravel() / 16 * 2 - 1
    eps = np.random.default_rng(int(sem)).normal(0, 1, 64)
    xt = math.sqrt(ab) * x0 + math.sqrt(1 - ab) * eps
    def heat(v, t):
        M = v.reshape(8, 8)
        d = pd.DataFrame([(j, 7 - i, M[i, j]) for i in range(8) for j in range(8)], columns=["c", "f", "v"])
        return alt.Chart(d, title=t).mark_rect().encode(x=alt.X("c:O", axis=None), y=alt.Y("f:O", axis=None),
                                                      color=alt.Color("v:Q", scale=alt.Scale(scheme="greys", domain=[-1.5, 1.5], clamp=True), legend=None)).properties(width=240, height=240)
    _show(alt.hconcat(heat(x0, "Original x₀"), heat(eps, "Ruido ε"), heat(xt, "xₜ = √ᾱ·x₀ + √(1−ᾱ)·ε")))
    s = st.columns(2)
    s[0].metric("Correlación con el original", _co(float(np.corrcoef(xt, x0)[0, 1]), 3))
    s[1].metric("Proporción de varianza que es señal", _pct(ab))
    _insight("Baja ᾱ: el dígito se disuelve en ruido. Un modelo de difusión aprende a hacer el camino inverso, quitando un poco de ruido en cada paso hasta reconstruir una imagen.")


_MANUAL = [
    "Vacaciones: cada empleado tiene derecho a 15 días hábiles de vacaciones remuneradas por año de servicio. La solicitud se hace con 15 días de anticipación en el portal de talento humano.",
    "Viáticos: los gastos de viaje se legalizan dentro de los 5 días hábiles siguientes al regreso, con facturas electrónicas a nombre de la empresa.",
    "Facturación: los proveedores deben radicar la factura electrónica antes del día 20 de cada mes; las facturas radicadas después se pagan el mes siguiente.",
    "Pagos a proveedores: la tesorería paga los viernes, a 30 días de la radicación de la factura aprobada.",
    "Teletrabajo: se permiten hasta dos días de trabajo en casa por semana, con aprobación del jefe inmediato y registro en el portal.",
    "Incapacidades: la incapacidad médica se envía a talento humano dentro de los 2 días hábiles siguientes a su expedición.",
    "Seguridad de la información: está prohibido cargar datos personales de clientes en herramientas externas no autorizadas por el área de tecnología.",
    "Capacitación: la empresa financia hasta el 70% de cursos relacionados con el cargo, previa aprobación del comité de formación.",
    "Horario: la jornada es de lunes a viernes de 7:30 a. m. a 5:00 p. m., con una hora de almuerzo.",
    "Caja menor: los gastos de caja menor no pueden superar 500.000 pesos por compra y deben soportarse con factura.",
]


def ia_rag_lab():
    from sklearn.feature_extraction.text import TfidfVectorizer
    c = st.columns([3, 1, 1])
    q = c[0].text_input("Pregunta al manual interno", "¿Cuántos días de vacaciones tengo?", key="irag_q")
    k = c[1].slider("k fragmentos", 1, 5, 3, key="irag_k")
    umbral = c[2].slider("Umbral mínimo", 0.0, 0.5, 0.2, 0.01, key="irag_u")
    vec = TfidfVectorizer().fit(_MANUAL)
    sim = (vec.transform([q]) @ vec.transform(_MANUAL).T).toarray().ravel()
    orden = np.argsort(-sim)[:k]
    _chart(_bars({_MANUAL[j].split(":")[0]: float(sim[j]) for j in orden}, "Similitud con la pregunta", ".3f"), 220)
    if sim[orden[0]] < umbral:
        st.warning("Ningún fragmento supera el umbral: el sistema debería responder que el manual no contiene esa información.")
    contexto = "\n".join(f"<fragmento id={j}>\n{_MANUAL[j]}\n</fragmento>" for j in orden if sim[j] >= umbral)
    st.markdown("**Instrucción que recibiría el modelo de lenguaje:**")
    st.code("Responde usando solo los fragmentos. Si no contienen la respuesta, dilo.\n" + (contexto or "(sin fragmentos)") + f"\nPregunta: {q}", language="text")
    _insight("Prueba preguntas con palabras distintas a las del manual («¿la empresa me paga un curso?»): TF-IDF solo ve palabras compartidas. Sube el umbral y verás cómo el sistema se abstiene en lugar de inventar.")


@st.cache_data(show_spinner=False)
def _credito():
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split
    rng = np.random.default_rng(2026)
    n = 6000
    grupo = rng.binomial(1, 0.4, n)
    ingreso = rng.normal(3.2 - 0.6 * grupo, 1.0, n)
    historial = rng.normal(0, 1, n)
    barrio = rng.binomial(1, np.where(grupo == 1, 0.7, 0.2))
    paga = rng.binomial(1, 1 / (1 + np.exp(-(-1.0 + 0.8 * ingreso + 1.0 * historial))))
    X = np.column_stack([ingreso, historial, barrio])
    tr, te = train_test_split(np.arange(n), test_size=0.4, random_state=0)
    m = LogisticRegression().fit(X[tr], paga[tr])
    return m.predict_proba(X[te])[:, 1], grupo[te], paga[te]


def ia_equidad_lab():
    p, g, y = _credito()
    c = st.columns(2)
    ua = c[0].slider("Umbral para el grupo A", 0.3, 0.95, 0.7, 0.01, key="ieq_a")
    ub = c[1].slider("Umbral para el grupo B", 0.3, 0.95, 0.7, 0.01, key="ieq_b")
    ap = np.where(g == 0, p >= ua, p >= ub)
    ta, tb = ap[g == 0].mean(), ap[g == 1].mean()
    oa, ob = ap[(g == 0) & (y == 1)].mean(), ap[(g == 1) & (y == 1)].mean()
    mora = lambda gg: 1 - y[(g == gg) & ap].mean() if ap[g == gg].any() else 0
    res = pd.DataFrame({"Indicador": ["Tasa de aprobación", "Aprobados entre quienes sí pagan", "Mora entre aprobados"] * 2,
                        "Grupo": ["A"] * 3 + ["B"] * 3, "valor": [ta, oa, mora(0), tb, ob, mora(1)]})
    ch = alt.Chart(res).mark_bar().encode(x=alt.X("Grupo:N", title=None), y=alt.Y("valor:Q", title="Proporción", axis=alt.Axis(format="%")),
                                          color=alt.Color("Grupo:N", scale=alt.Scale(range=[AZUL, NARANJA]), legend=None),
                                          column=alt.Column("Indicador:N", title=None))
    _show(ch.properties(width=170, height=220))
    m = st.columns(3)
    m[0].metric("Razón de aprobación B/A", _co(tb / ta if ta else 0, 3), "alerta (< 0,8)" if ta and tb / ta < 0.8 else "sin alerta", delta_color="off")
    m[1].metric("Diferencia en igualdad de oportunidades", f"{100 * (oa - ob):.1f} p.p.".replace(".", ","))
    m[2].metric("Aprobados en total", _pct(ap.mean()))
    _insight("Con el mismo umbral, el grupo B queda por debajo de la regla del 80%. Bajar su umbral mejora la paridad, pero cambia la mora de los aprobados: no hay un ajuste que satisfaga todos los criterios a la vez. Elegir es una decisión de política, no un detalle técnico.")


SIMULADORES.update({
    "ia_sobreajuste_lab": ia_sobreajuste_lab, "ia_gradiente_lab": ia_gradiente_lab, "ia_umbral_lab": ia_umbral_lab,
    "ia_knn_lab": ia_knn_lab, "ia_kmeans_lab": ia_kmeans_lab, "ia_neurona_lab": ia_neurona_lab,
    "ia_perceptron_lab": ia_perceptron_lab, "ia_red_lab": ia_red_lab, "ia_lr_lab": ia_lr_lab,
    "ia_regularizacion_lab": ia_regularizacion_lab, "ia_conv_lab": ia_conv_lab, "ia_embeddings_lab": ia_embeddings_lab,
    "ia_atencion_lab": ia_atencion_lab, "ia_temperatura_lab": ia_temperatura_lab, "ia_bpe_lab": ia_bpe_lab,
    "ia_difusion_lab": ia_difusion_lab, "ia_rag_lab": ia_rag_lab, "ia_equidad_lab": ia_equidad_lab,
})
