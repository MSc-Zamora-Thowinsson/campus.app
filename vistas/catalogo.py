"""Catálogo: los cursos que la persona en sesión tiene habilitados."""
import streamlit as st

import datos
import utils
import vista_comun

vista_comun.aviso_vista_estudiante()


def abrir_curso(course_id, titulo):
    st.session_state["current_course_id"] = course_id
    st.session_state["current_course_title"] = titulo
    st.session_state.pop("current_lesson_id", None)


nombre = (st.session_state.get("user_name") or "").split(" ")[0]
st.title(f"🏛️ Hola, {nombre}" if nombre else "🏛️ Campus Digital")
st.markdown("""<div class="callout"><p>Bienvenido a tu espacio de aprendizaje. Aquí están los cursos que tienes habilitados:
entra a uno, avanza a tu ritmo y marca cada lección al terminarla.</p></div>""", unsafe_allow_html=True)

cursos = utils.cursos_visibles()
ocultos = datos.cursos_ocultos()
es_instructor = utils.es_instructor()

if not cursos:
    st.warning("Todavía no tienes cursos habilitados. Si tu instructor te dio un PIN, agrégalo aquí abajo.")

por_fila = 3
for i in range(0, len(cursos), por_fila):
    cols = st.columns(por_fila)
    for col, curso in zip(cols, cursos[i:i + por_fila]):
        with col, st.container(border=True):
            st.image(vista_comun.imagen_curso(curso["image_url"]), width="stretch")
            st.subheader(curso["title"])
            etiquetas = f"<span class='tag'>{curso['category']}</span>"
            if es_instructor and curso["course_id"] in ocultos:
                etiquetas += " <span class='tag' style='background:#fee2e2;color:#991b1b'>Oculto para estudiantes</span>"
            st.markdown(etiquetas, unsafe_allow_html=True)
            desc = (curso.get("description") or "").replace("**", "")
            st.write(desc[:110] + ("…" if len(desc) > 110 else ""))
            if st.button("Ir al curso", key=f"ir_{curso['course_id']}", type="primary", width="stretch",
                         on_click=abrir_curso, args=(curso["course_id"], curso["title"])):
                st.switch_page("pages/2_📚_Mis_Cursos.py")

if not es_instructor:
    with st.expander("🔑 ¿Tienes otro PIN? Agrega un curso"):
        with st.form("canjear_pin", clear_on_submit=True):
            pin = st.text_input("PIN", placeholder="XXXX-XXXX")
            if st.form_submit_button("Agregar", type="primary"):
                ok, msg = datos.canjear_pin(st.session_state["user_id"], pin)
                (st.success if ok else st.error)(msg)
                if ok:
                    st.rerun()
