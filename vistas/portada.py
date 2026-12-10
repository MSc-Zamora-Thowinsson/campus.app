"""Pantalla inicial: una sola tarjeta para ingresar o entrar con el PIN del curso."""
import os

import streamlit as st

import datos
import utils
import vista_comun

st.markdown("""
<style>
.block-container {max-width: 560px; padding-top: 3.5rem;}
.marca {text-align: center; margin-bottom: 1.2rem;}
.marca h1 {font-size: 2.1rem; margin: .6rem 0 .1rem;}
.marca p {color: #64748b; margin: 0;}
.pie {text-align: center; font-size: .78rem; color: #94a3b8; margin-top: 1.4rem;}
div[data-testid="stPopover"] button {border: none; background: transparent; color: #94a3b8; font-size: .85rem;}
</style>
""", unsafe_allow_html=True)


def entrar(usuario, rol):
    utils.iniciar_sesion(usuario, rol)
    for k in ("reg_pin", "modo_portada"):
        st.session_state.pop(k, None)
    st.rerun()


logo = os.path.join(vista_comun.RAIZ, "images", "logoZ.png")
if os.path.exists(logo):
    _, c, _ = st.columns([1, 2, 1])
    c.image(logo, width="stretch")
st.markdown("<div class='marca'><h1>Campus Digital</h1><p>MSc. Jesús David Zamora Thowinsson</p></div>", unsafe_allow_html=True)

modo = st.segmented_control("Modo", ["Ingresar", "Tengo un PIN"], default="Ingresar",
                            key="modo_portada", label_visibility="collapsed", width="stretch") or "Ingresar"

with st.container(border=True):
    if modo == "Ingresar":
        with st.form("login_estudiante"):
            ident = st.text_input("Documento, usuario o correo")
            pwd = st.text_input("Contraseña", type="password")
            if st.form_submit_button("Ingresar", type="primary", width="stretch"):
                u, error = datos.login_estudiante(ident, pwd)
                if u:
                    entrar(u, "estudiante")
                else:
                    st.error(error)
        st.caption("¿Primera vez? Elige **Tengo un PIN** y escribe el PIN que te entregó el instructor.")

    else:
        fila_pin = st.session_state.get("reg_pin")
        if not fila_pin:
            with st.form("validar_pin"):
                pin = st.text_input("PIN del curso", placeholder="XXXX-XXXX", max_chars=12)
                if st.form_submit_button("Continuar", type="primary", width="stretch"):
                    fila, error = datos.validar_pin(pin)
                    if error:
                        st.error(error)
                    else:
                        st.session_state["reg_pin"] = fila
                        st.rerun()
            st.caption("Si ya tienes cuenta y te dieron otro PIN, ingresa normalmente y agrégalo desde tus cursos.")
        else:
            if fila_pin["course_id"] == datos.TODOS:
                destino = "a **todos los cursos**"
            else:
                det = utils.get_course_details(fila_pin["course_id"])
                destino = f"al curso **{det['title'] if det else fila_pin['course_id']}**"
            st.success(f"PIN {datos.formato_pin(fila_pin['pin'])}: te da acceso {destino}. Completa tus datos una sola vez.")
            with st.form("registro"):
                nombre = st.text_input("Nombre completo *")
                c1, c2 = st.columns(2)
                tipo_doc = c1.selectbox("Tipo de documento *", datos.TIPOS_DOC)
                documento = c2.text_input("Número de documento *")
                c3, c4 = st.columns(2)
                correo = c3.text_input("Correo *")
                telefono = c4.text_input("Celular")
                c5, c6 = st.columns(2)
                institucion = c5.text_input("Institución o programa")
                grupo = c6.text_input("Ficha o grupo", value=fila_pin.get("descripcion") or "")
                c7, c8 = st.columns(2)
                pwd1 = c7.text_input("Crea una contraseña *", type="password", help="Mínimo 6 caracteres.")
                pwd2 = c8.text_input("Repítela *", type="password")
                acepta = st.checkbox("Autorizo el tratamiento de mis datos personales con fines académicos (Ley 1581 de 2012).")
                if st.form_submit_button("Entrar al curso", type="primary", width="stretch"):
                    if pwd1 != pwd2:
                        st.error("Las contraseñas no coinciden.")
                    else:
                        ok, msg, u = datos.registrar_estudiante(fila_pin["pin"], nombre, tipo_doc, documento, correo, telefono,
                                                                 institucion, grupo, documento, pwd1, acepta)
                        if ok:
                            entrar(u, "estudiante")
                        else:
                            st.error(msg)
            st.caption("Después ingresarás con tu número de documento y esta contraseña.")
            if st.button("← Usar otro PIN", key="otro_pin"):
                st.session_state.pop("reg_pin", None)
                st.rerun()

_, c_adm, _ = st.columns([1, 1, 1])
with c_adm.popover("Administrador", width="stretch"):
    if not datos.instructor_configurado():
        st.markdown("**El acceso de administrador aún no está activado.**")
        st.caption("Se activa agregando tu usuario y contraseña en los *Secrets* de la app en Streamlit Cloud "
                   "(sección `[instructor]`). Después de guardarlos, reinicia la app.")
    else:
        with st.form("login_instructor"):
            u_ins = st.text_input("Usuario")
            p_ins = st.text_input("Contraseña", type="password")
            if st.form_submit_button("Entrar", type="primary", width="stretch"):
                u = datos.login_instructor(u_ins, p_ins)
                if u:
                    entrar(u, "instructor")
                else:
                    st.error("Usuario o contraseña incorrectos.")

st.markdown("<div class='pie'>© 2026 Quality Data · Barranquilla</div>", unsafe_allow_html=True)
