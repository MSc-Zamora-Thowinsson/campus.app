"""Ejecuta en el campus el código de solución de las prácticas.

Solo ejecuta el código que viene en el contenido del curso (no código escrito
por los usuarios), captura lo que imprime y las gráficas de matplotlib, y
guarda el resultado en caché para no recalcularlo en cada visita.
"""
import contextlib
import io
import warnings

import streamlit as st


@st.cache_data(show_spinner=False, max_entries=128)
def ejecutar(codigo: str):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.close("all")
    salida, imagenes, error = io.StringIO(), [], None
    try:
        with contextlib.redirect_stdout(salida), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            exec(compile(codigo, "<practica>", "exec"), {"__name__": "__practica__"})
    except Exception as e:  # se muestra al estudiante
        error = f"{type(e).__name__}: {e}"
    for n in plt.get_fignums():
        buf = io.BytesIO()
        plt.figure(n).savefig(buf, format="png", dpi=110, bbox_inches="tight")
        imagenes.append(buf.getvalue())
    plt.close("all")
    return salida.getvalue(), imagenes, error


def ejecutable(codigo: str) -> bool:
    """Las prácticas que leen archivos propios del estudiante no se ejecutan en el campus.
    Leer texto escrito dentro del propio código (io.StringIO / BytesIO) sí se permite."""
    import re
    return re.search(r"read_(csv|excel)\((?!\s*(io\.)?(StringIO|BytesIO))", codigo) is None


def mostrar(codigo: str, clave: str):
    if not ejecutable(codigo):
        st.info("Esta práctica usa archivos que descargas tú (DANE, Banco de la República). Ejecútala en tu computador o en Colab con tus datos.")
        return
    if st.button("▶ Ejecutar este código en el campus", key=f"run_{clave}", type="primary"):
        st.session_state[f"ran_{clave}"] = True
    if st.session_state.get(f"ran_{clave}"):
        with st.spinner("Ejecutando…"):
            out, imgs, err = ejecutar(codigo)
        st.caption("Resultado de la ejecución")
        if out.strip():
            st.code(out, language="text")
        for img in imgs:
            st.image(img)
        if err:
            st.error(f"El código produjo un error: {err}")
        elif not out.strip() and not imgs:
            st.caption("El código se ejecutó sin imprimir resultados.")
