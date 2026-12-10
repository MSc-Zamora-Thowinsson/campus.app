"""Punto de entrada del Campus Digital: decide qué páginas ve cada persona.

- Sin sesión: solo la portada (sin menú lateral).
- Estudiante: catálogo de sus cursos, aula, calendario, recursos, comunidad, instructor y su cuenta.
- Instructor: panel de gestión; con «Ver como estudiante» recorre el campus como lo ven los estudiantes.
"""
import streamlit as st

import utils
import vista_comun

st.set_page_config(page_title="Campus Digital · MSc. J. Zamora", page_icon="🏛️", layout="wide",
                   initial_sidebar_state="expanded")
vista_comun.cargar_css()
utils.ensure_content()

if not st.session_state.get("logged_in"):
    vista_comun.ocultar_barra_lateral()
    pg = st.navigation([st.Page("vistas/portada.py", title="Inicio", icon="🏛️", default=True)], position="hidden")
    pg.run()
    st.stop()

es_instructor = st.session_state.get("rol") == "instructor"
modo_panel = es_instructor and not st.session_state.get("vista_estudiante")

P = {
    "panel": st.Page("vistas/panel.py", title="Panel del instructor", icon="🛠️", url_path="panel", default=modo_panel),
    "catalogo": st.Page("vistas/catalogo.py", title="Campus Digital", icon="🏛️", url_path="campus", default=not modo_panel),
    "aula": st.Page("pages/2_📚_Mis_Cursos.py", title="Mis Cursos", icon="📚", url_path="Mis_Cursos"),
    "calendario": st.Page("pages/3_🗓️_Calendario.py", title="Calendario", icon="🗓️", url_path="Calendario"),
    "recursos": st.Page("pages/4_💡_Recursos.py", title="Recursos", icon="💡", url_path="Recursos"),
    "comunidad": st.Page("pages/5_💬_Comunidad.py", title="Comunidad", icon="💬", url_path="Comunidad"),
    "instructor": st.Page("pages/6_👨‍🏫_Instructor.py", title="Instructor", icon="👨‍🏫", url_path="Instructor"),
    "cuenta": st.Page("vistas/mi_cuenta.py", title="Mi cuenta", icon="👤", url_path="mi_cuenta"),
}
pg = st.navigation(list(P.values()), position="hidden")

# Permisos: el panel es solo del instructor; en modo panel no se recorren las páginas de estudiante.
if pg.title == P["panel"].title and not es_instructor:
    st.switch_page(P["catalogo"])
if modo_panel and pg.title != P["panel"].title:
    st.switch_page(P["panel"])

menu = ["panel"] if modo_panel else ["catalogo", "aula", "calendario", "recursos", "comunidad", "instructor"] + ([] if es_instructor else ["cuenta"])
vista_comun.barra_lateral([P[k] for k in menu], P)
pg.run()
