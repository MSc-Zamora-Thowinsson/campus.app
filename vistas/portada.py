"""Portada pública del campus: presentación, ingreso de estudiantes, registro con PIN e ingreso del instructor."""
import os

import streamlit as st

import datos
import utils
import vista_comun

st.markdown("""
<style>
.hero {background: linear-gradient(120deg, #0b2545 0%, #13315c 45%, #1d4ed8 100%); border-radius: 22px;
       padding: 2.6rem 2.6rem 2.2rem; color: #fff; margin-bottom: 1.6rem; position: relative; overflow: hidden;}
.hero:after {content: ""; position: absolute; right: -80px; top: -80px; width: 320px; height: 320px; border-radius: 50%;
             background: radial-gradient(circle, rgba(255,255,255,.18), rgba(255,255,255,0) 70%);}
.hero h1 {color: #fff; font-size: 2.6rem; margin: 0 0 .4rem; line-height: 1.15;}
.hero p.lead {font-size: 1.15rem; opacity: .92; max-width: 760px; margin: 0 0 1.1rem;}
.hero .chips span {display: inline-block; background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.35);
                   border-radius: 999px; padding: .28rem .8rem; margin: 0 .4rem .45rem 0; font-size: .9rem;}
.paso {background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 16px; padding: 1.1rem 1.2rem; height: 100%;}
.paso b.n {display: inline-flex; width: 30px; height: 30px; border-radius: 50%; background: #1d4ed8; color: #fff;
           align-items: center; justify-content: center; margin-right: .5rem;}
.entrada-titulo {font-size: 1.35rem; font-weight: 700; margin: 0 0 .2rem;}
.pie {text-align: center; font-size: .8rem; color: #64748b; margin-top: 2rem;}
</style>
""", unsafe_allow_html=True)

logo = os.path.join(vista_comun.RAIZ, "images", "logoZ.png")
c_logo, _ = st.columns([1, 3])
if os.path.exists(logo):
    c_logo.image(logo, width=260)

cursos = [c for c in utils.get_all_courses() if c["course_id"] not in datos.cursos_ocultos()]
st.markdown(f"""
<div class="hero">
  <h1>Campus Digital</h1>
  <p class="lead">Cursos de estadística, economía, analítica de datos, Excel e inteligencia artificial, con práctica real:
  lecturas guiadas, laboratorios interactivos y retos que se verifican con datos.
  <br><b>MSc. Jesús David Zamora Thowinsson</b></p>
  <div class="chips"><span>📚 {len(cursos)} cursos</span><span>🔬 Laboratorios interactivos</span>
  <span>🎯 Retos verificables</span><span>🐍 Soluciones en Python</span><span>📥 Libros de práctica</span></div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------- estudiantes / instructor
def entrar(usuario, rol):
    utils.iniciar_sesion(usuario, rol)
    st.session_state.pop("reg_pin", None)
    st.rerun()


col_est, col_ins = st.columns([1.35, 1], gap="large")

with col_est:
    with st.container(border=True):
        st.markdown("<p class='entrada-titulo'>🎓 Estudiantes</p>", unsafe_allow_html=True)
        st.caption("Si es tu primera vez, regístrate con el PIN que te entregó tu instructor.")
        t_ing, t_reg = st.tabs(["Ingresar", "Registrarme con PIN"])

        with t_ing:
            with st.form("login_estudiante"):
                ident = st.text_input("Usuario, documento o correo")
                pwd = st.text_input("Contraseña", type="password")
                if st.form_submit_button("Ingresar", type="primary", width="stretch"):
                    u, error = datos.login_estudiante(ident, pwd)
                    if u:
                        entrar(u, "estudiante")
                    else:
                        st.error(error)
            st.caption("¿Olvidaste tu contraseña? Pídele al instructor que la restablezca.")

        with t_reg:
            fila_pin = st.session_state.get("reg_pin")
            if not fila_pin:
                with st.form("validar_pin"):
                    pin = st.text_input("PIN de acceso", placeholder="XXXX-XXXX", max_chars=12)
                    if st.form_submit_button("Validar PIN", type="primary", width="stretch"):
                        fila, error = datos.validar_pin(pin)
                        if error:
                            st.error(error)
                        else:
                            st.session_state["reg_pin"] = fila
                            st.rerun()
            else:
                if fila_pin["course_id"] == datos.TODOS:
                    destino = "a todos los cursos del campus"
                else:
                    det = utils.get_course_details(fila_pin["course_id"])
                    destino = f"al curso **{det['title'] if det else fila_pin['course_id']}**"
                st.success(f"PIN válido ({datos.formato_pin(fila_pin['pin'])}): te da acceso {destino}.")
                if st.button("Usar otro PIN", key="otro_pin"):
                    st.session_state.pop("reg_pin", None)
                    st.rerun()
                with st.form("registro"):
                    nombre = st.text_input("Nombre completo *")
                    c1, c2 = st.columns(2)
                    tipo_doc = c1.selectbox("Tipo de documento *", datos.TIPOS_DOC)
                    documento = c2.text_input("Número de documento *")
                    c3, c4 = st.columns(2)
                    correo = c3.text_input("Correo electrónico *")
                    telefono = c4.text_input("Celular")
                    c5, c6 = st.columns(2)
                    institucion = c5.text_input("Institución o programa", placeholder="SENA, universidad, empresa…")
                    grupo = c6.text_input("Ficha o grupo", value=fila_pin.get("descripcion") or "")
                    st.markdown("**Datos para ingresar**")
                    c7, c8, c9 = st.columns(3)
                    usuario = c7.text_input("Usuario *", help="Con este nombre (o tu documento, o tu correo) entrarás al campus.")
                    pwd1 = c8.text_input("Contraseña *", type="password", help="Mínimo 6 caracteres.")
                    pwd2 = c9.text_input("Repite la contraseña *", type="password")
                    acepta = st.checkbox("Autorizo el tratamiento de mis datos personales para fines académicos de este campus, "
                                         "según la Ley 1581 de 2012. Puedo pedir su actualización o eliminación al instructor.")
                    if st.form_submit_button("Crear mi cuenta", type="primary", width="stretch"):
                        if pwd1 != pwd2:
                            st.error("Las contraseñas no coinciden.")
                        else:
                            ok, msg, u = datos.registrar_estudiante(fila_pin["pin"], nombre, tipo_doc, documento, correo, telefono,
                                                                     institucion, grupo, usuario, pwd1, acepta)
                            if ok:
                                st.success("¡Cuenta creada! Entrando al campus…")
                                entrar(u, "estudiante")
                            else:
                                st.error(msg)

with col_ins:
    with st.container(border=True):
        st.markdown("<p class='entrada-titulo'>👨‍🏫 Instructor</p>", unsafe_allow_html=True)
        st.caption("Gestión de cursos, PIN de acceso y estudiantes.")
        if not datos.instructor_configurado():
            st.info("El acceso del instructor aún no está configurado en este servidor.")
        else:
            with st.form("login_instructor"):
                u_ins = st.text_input("Usuario")
                p_ins = st.text_input("Contraseña", type="password")
                if st.form_submit_button("Entrar al panel", width="stretch"):
                    u = datos.login_instructor(u_ins, p_ins)
                    if u:
                        entrar(u, "instructor")
                    else:
                        st.error("Usuario o contraseña incorrectos.")

    st.markdown("""
<div class="paso" style="margin-top:1rem"><b>¿Cómo entro a un curso?</b><br><br>
<b class="n">1</b>Pide el <b>PIN</b> de tu curso al instructor.<br><br>
<b class="n">2</b>Regístrate una sola vez con tus datos y el PIN.<br><br>
<b class="n">3</b>Ingresa cuando quieras: verás los cursos que tu PIN habilitó. Si te dan otro PIN, agrégalo desde tu cuenta.
</div>""", unsafe_allow_html=True)

# ---------------------------------------------------------------- vitrina de cursos
if cursos:
    st.markdown("### Cursos del campus")
    por_fila = 5
    for i in range(0, len(cursos), por_fila):
        cols = st.columns(por_fila)
        for c, curso in zip(cols, cursos[i:i + por_fila]):
            with c:
                st.image(vista_comun.imagen_curso(curso["image_url"]), width="stretch")
                st.caption(f"**{curso['title']}**")

st.markdown("<div class='pie'>© 2026 Jesús David Zamora Thowinsson, M.Sc. · Quality Data · Barranquilla, Colombia</div>",
            unsafe_allow_html=True)
