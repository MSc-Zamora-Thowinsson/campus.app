"""Piezas compartidas por las vistas: estilos, imágenes de curso y barra lateral."""
import base64
import os

import streamlit as st

RAIZ = os.path.dirname(os.path.abspath(__file__))


def cargar_css():
    try:
        with open(os.path.join(RAIZ, "style.css"), encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass


def imagen_curso(url):
    """Lo que st.image necesita: bytes para portadas subidas (data URI), ruta absoluta para archivos locales."""
    if not url:
        url = "images/cursos/_nuevo.png"
    url = str(url)
    if url.startswith("data:"):
        try:
            return base64.b64decode(url.split(",", 1)[1])
        except Exception:
            url = "images/cursos/_nuevo.png"
    if url.startswith(("http://", "https://")):
        return url
    ruta = os.path.join(RAIZ, *url.split("/"))
    return ruta if os.path.exists(ruta) else os.path.join(RAIZ, "images", "cursos", "_nuevo.png")


def ocultar_barra_lateral():
    st.markdown("""<style>
        [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {display: none !important;}
    </style>""", unsafe_allow_html=True)


def aviso_vista_estudiante():
    if st.session_state.get("rol") == "instructor" and st.session_state.get("vista_estudiante"):
        st.info("👁️ Estás en **vista de estudiante**: así ven el campus tus estudiantes. Para volver usa «Volver al panel» en el menú lateral.")


def barra_lateral(paginas, P):
    import utils
    with st.sidebar:
        logo = os.path.join(RAIZ, "images", "logoZ.png")
        if os.path.exists(logo):
            st.image(logo, width="stretch")
        for p in paginas:
            st.page_link(p, label=p.title, icon=p.icon)
        st.divider()
        rol = st.session_state.get("rol")
        etiqueta = "Instructor" if rol == "instructor" else "Estudiante"
        st.success(f"{etiqueta}: **{st.session_state.get('user_name', '')}**")
        if rol == "instructor" and st.session_state.get("vista_estudiante"):
            if st.button("⬅️ Volver al panel", width="stretch", key="sb_volver_panel"):
                st.session_state["vista_estudiante"] = False
                st.session_state.pop("current_course_id", None)
                st.session_state.pop("current_lesson_id", None)
                st.rerun()
        st.button("Cerrar sesión", on_click=utils.logout, type="primary", width="stretch", key="sb_logout")
