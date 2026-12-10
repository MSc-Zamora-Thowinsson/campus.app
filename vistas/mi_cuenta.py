"""Datos del estudiante, cursos habilitados, cambio de contraseña y canje de PIN."""
import streamlit as st

import datos
import utils

u = datos.obtener_usuario(st.session_state["user_id"])
st.title("👤 Mi cuenta")
if not u:
    st.error("No se encontró tu cuenta.")
    st.stop()

c1, c2 = st.columns(2)
with c1, st.container(border=True):
    st.markdown("**Mis datos**")
    st.write(f"**Nombre:** {u['nombre']}")
    st.write(f"**Documento:** {u['tipo_doc'] or ''} {u['documento'] or ''}")
    st.write(f"**Correo:** {u['correo'] or '—'}  ·  **Celular:** {u['telefono'] or '—'}")
    st.write(f"**Institución:** {u['institucion'] or '—'}  ·  **Grupo:** {u['grupo'] or '—'}")
    st.write(f"**Usuario:** {u['usuario']}  ·  **Registro:** {u['creado']}")
    st.caption("Para corregir tus datos o pedir que se eliminen, escríbele al instructor.")
with c2, st.container(border=True):
    st.markdown("**Cursos habilitados**")
    permitidos = datos.cursos_permitidos(u["user_id"])
    if datos.TODOS in permitidos:
        st.write("✅ Todos los cursos del campus")
    else:
        titulos = {c["course_id"]: c["title"] for c in utils.get_all_courses()}
        for cid in sorted(permitidos):
            st.write(f"✅ {titulos.get(cid, cid)}")
        if not permitidos:
            st.write("Ninguno todavía.")
    with st.form("pin_cuenta", clear_on_submit=True):
        pin = st.text_input("Agregar un curso con otro PIN", placeholder="XXXX-XXXX")
        if st.form_submit_button("Agregar"):
            ok, msg = datos.canjear_pin(u["user_id"], pin)
            (st.success if ok else st.error)(msg)

with st.container(border=True):
    st.markdown("**Cambiar contraseña**")
    with st.form("cambio_pwd", clear_on_submit=True):
        a = st.text_input("Contraseña actual", type="password")
        n1 = st.text_input("Nueva contraseña", type="password")
        n2 = st.text_input("Repite la nueva contraseña", type="password")
        if st.form_submit_button("Actualizar"):
            if n1 != n2:
                st.error("Las contraseñas nuevas no coinciden.")
            else:
                ok, msg = datos.cambiar_password(u["user_id"], a, n1)
                (st.success if ok else st.error)(msg)
