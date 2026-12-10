"""Panel del instructor: PIN de acceso, estudiantes, cursos y vista de estudiante."""
import copy
from datetime import date, timedelta

import pandas as pd
import streamlit as st

import datos
import panel_cursos as pc
import utils
import vista_comun

if not utils.es_instructor():
    st.error("Esta página es solo para el instructor.")
    st.stop()

c_t, c_b = st.columns([4, 1])
c_t.title("🛠️ Panel del instructor")
if c_b.button("👁️ Ver como estudiante", type="primary", width="stretch"):
    st.session_state["vista_estudiante"] = True
    st.session_state.pop("current_course_id", None)
    st.session_state.pop("current_lesson_id", None)
    st.switch_page("vistas/catalogo.py")

if datos.backend() == "local":
    st.warning("⚠️ **Los registros se están guardando en un archivo de prueba.** En Streamlit Cloud ese archivo se borra "
               "cada vez que la app se reinicia o se actualiza: estudiantes, PIN y avances se perderían. "
               "Configura Supabase en los *Secrets* de la app para que queden guardados de forma permanente.")

todos_cursos = utils.get_all_courses()
titulos = {c["course_id"]: c["title"] for c in todos_cursos}
titulos[datos.TODOS] = "Todos los cursos"


def nombre_curso(cid):
    return titulos.get(cid, cid)


t_res, t_pin, t_est, t_cur = st.tabs(["📊 Resumen", "🔑 PIN de acceso", "👥 Estudiantes", "📚 Cursos"])

# =============================================================================
# Resumen
# =============================================================================
with t_res:
    est = datos.listar_estudiantes()
    pines = datos.listar_pines()
    hoy = date.today().isoformat()
    activos_pin = [p for p in pines if p["activo"] and (not p["vence"] or p["vence"] >= hoy)]
    m = st.columns(4)
    m[0].metric("Estudiantes registrados", len(est))
    m[1].metric("Ingresaron en los últimos 7 días", sum(1 for e in est if e["ultimo_ingreso"] and e["ultimo_ingreso"][:10] >= (date.today() - timedelta(days=7)).isoformat()))
    m[2].metric("PIN vigentes", len(activos_pin))
    m[3].metric("Cursos en el catálogo", len(todos_cursos))
    st.caption(f"Almacenamiento: **{'Supabase (permanente)' if datos.backend() == 'supabase' else 'archivo local de prueba'}**")
    if est:
        por_curso = {}
        for e in est:
            for cid in e["cursos"]:
                por_curso[nombre_curso(cid)] = por_curso.get(nombre_curso(cid), 0) + 1
        st.markdown("**Estudiantes por curso habilitado**")
        st.bar_chart(pd.Series(por_curso, name="estudiantes").sort_values(ascending=False), horizontal=True)
        st.markdown("**Últimos registros**")
        st.dataframe(pd.DataFrame(est)[["nombre", "documento", "grupo", "creado"]].head(8), hide_index=True, width="stretch")

# =============================================================================
# PIN
# =============================================================================
with t_pin:
    st.subheader("Crear un PIN")
    st.caption("Un PIN por grupo: lo compartes con toda la ficha o curso. Cada estudiante lo usa una vez al registrarse "
               "(o desde su cuenta, si ya está registrado).")
    with st.form("crear_pin", clear_on_submit=True):
        c1, c2 = st.columns([2, 1])
        desc = c1.text_input("Grupo o descripción", placeholder="Ej.: Ficha 3412685 · Excel 2027-1")
        alcance = c2.radio("Da acceso a", ["Un curso", "Todos los cursos"], horizontal=False)
        curso_sel = st.selectbox("Curso (si es para un curso)", [c["course_id"] for c in todos_cursos], format_func=nombre_curso)
        c3, c4, c5 = st.columns(3)
        cupos = c3.number_input("Cupos (0 = sin límite)", min_value=0, max_value=2000, value=40, step=5)
        con_vence = c4.checkbox("Tiene fecha de vencimiento", value=True)
        vence = c4.date_input("Vence el", value=date.today() + timedelta(days=120), format="DD/MM/YYYY")
        propio = c5.text_input("PIN personalizado (opcional)", placeholder="Se genera solo si lo dejas vacío")
        if st.form_submit_button("Crear PIN", type="primary"):
            try:
                pin = datos.crear_pin(desc.strip() or None, "curso" if alcance == "Un curso" else "todo",
                                      curso_sel if alcance == "Un curso" else None, int(cupos) or None,
                                      vence.isoformat() if con_vence else None, propio or None)
                st.session_state["pin_creado"] = (pin, nombre_curso(curso_sel) if alcance == "Un curso" else "Todos los cursos")
            except ValueError as e:
                st.error(str(e))
    if st.session_state.get("pin_creado"):
        pin, destino = st.session_state["pin_creado"]
        st.success(f"PIN creado para **{destino}**:")
        st.markdown(f"<div style='font-size:2.4rem;font-weight:800;letter-spacing:.25rem;text-align:center;"
                    f"background:#eff6ff;border:2px dashed #1d4ed8;border-radius:14px;padding:.6rem'>{datos.formato_pin(pin)}</div>",
                    unsafe_allow_html=True)
        st.caption("Compártelo con el grupo. Los estudiantes lo escriben en la portada, en «Registrarme con PIN».")

    st.subheader("PIN creados")
    pines = datos.listar_pines()
    if not pines:
        st.info("Aún no has creado PIN.")
    else:
        df = pd.DataFrame([{"PIN": datos.formato_pin(p["pin"]), "Grupo": p["descripcion"] or "", "Acceso": nombre_curso(p["course_id"]),
                            "Usados": f"{p['usados']}/{p['cupos'] if p['cupos'] else '∞'}", "Vence": p["vence"] or "—",
                            "Estado": "Activo" if p["activo"] and (not p["vence"] or p["vence"] >= date.today().isoformat()) else
                            ("Vencido" if p["activo"] else "Desactivado")} for p in pines])
        st.dataframe(df, hide_index=True, width="stretch")
        sel = st.selectbox("Gestionar un PIN", [p["pin"] for p in pines], format_func=lambda x: f"{datos.formato_pin(x)} · "
                           + next((p["descripcion"] or nombre_curso(p["course_id"])) for p in pines if p["pin"] == x))
        fila = next(p for p in pines if p["pin"] == sel)
        c1, c2, c3 = st.columns(3)
        if fila["activo"]:
            if c1.button("Desactivar", width="stretch"):
                datos.actualizar_pin(sel, activo=0)
                st.rerun()
        else:
            if c1.button("Activar", width="stretch"):
                datos.actualizar_pin(sel, activo=1)
                st.rerun()
        nuevos_cupos = c2.number_input("Cambiar cupos (0 = sin límite)", min_value=0, value=int(fila["cupos"] or 0), key=f"cup_{sel}")
        if c2.button("Guardar cupos", width="stretch"):
            datos.actualizar_pin(sel, cupos=int(nuevos_cupos) or None)
            st.rerun()
        confirmar = c3.checkbox("Confirmo que quiero borrarlo", key=f"conf_{sel}")
        if c3.button("Borrar PIN", disabled=not confirmar, width="stretch"):
            datos.borrar_pin(sel)
            st.rerun()
        st.caption("Borrar o desactivar un PIN no quita el acceso a quienes ya se registraron con él; eso se maneja en «Estudiantes».")

# =============================================================================
# Estudiantes
# =============================================================================
with t_est:
    est = datos.listar_estudiantes()
    if not est:
        st.info("Aún no hay estudiantes registrados. Crea un PIN y compártelo con tu grupo.")
    else:
        prog = datos.progreso_por_usuario()
        df = pd.DataFrame([{"Nombre": e["nombre"], "Documento": f"{e['tipo_doc'] or ''} {e['documento'] or ''}".strip(),
                            "Correo": e["correo"], "Celular": e["telefono"], "Institución": e["institucion"], "Grupo": e["grupo"],
                            "Usuario": e["usuario"], "Cursos": ", ".join(nombre_curso(c) for c in e["cursos"]) or "—",
                            "Lecciones completadas": prog.get(e["user_id"], 0), "Estado": "Activo" if e["activo"] else "Desactivado",
                            "Registro": e["creado"], "Último ingreso": e["ultimo_ingreso"] or "—"} for e in est])
        c1, c2 = st.columns([3, 1])
        buscar = c1.text_input("Buscar por nombre, documento, correo o grupo")
        grupos = sorted({e["grupo"] for e in est if e["grupo"]})
        grupo = c2.selectbox("Grupo", ["(todos)"] + grupos)
        vista = df
        if buscar:
            b = buscar.lower()
            vista = vista[vista.apply(lambda r: b in " ".join(str(v) for v in r.values).lower(), axis=1)]
        if grupo != "(todos)":
            vista = vista[vista["Grupo"] == grupo]
        st.dataframe(vista, hide_index=True, width="stretch")
        st.download_button("📥 Descargar en CSV (Excel)", vista.to_csv(index=False, sep=";").encode("utf-8-sig"),
                           file_name="estudiantes_campus.csv", mime="text/csv")

        st.subheader("Gestionar un estudiante")
        ids = [e["user_id"] for e in est]
        uid = st.selectbox("Estudiante", ids, format_func=lambda x: next(f"{e['nombre']} · {e['documento']}" for e in est if e["user_id"] == x))
        e = next(x for x in est if x["user_id"] == uid)
        c1, c2 = st.columns(2)
        with c1, st.container(border=True):
            st.markdown("**Cursos habilitados**")
            opciones = [datos.TODOS] + [c["course_id"] for c in todos_cursos]
            elegidos = st.multiselect("Cursos", opciones, default=[c for c in e["cursos"] if c in opciones], format_func=nombre_curso,
                                      key=f"acc_{uid}", label_visibility="collapsed")
            if st.button("Guardar cursos", key=f"g_acc_{uid}", type="primary"):
                datos.fijar_accesos(uid, elegidos)
                st.success("Accesos actualizados.")
                st.rerun()
            activo = st.toggle("Cuenta activa", value=bool(e["activo"]), key=f"act_{uid}")
            if activo != bool(e["activo"]):
                datos.fijar_activo(uid, activo)
                st.rerun()
        with c2, st.container(border=True):
            st.markdown("**Restablecer contraseña**")
            nueva = st.text_input("Nueva contraseña temporal", key=f"np_{uid}", help="Mínimo 6 caracteres. Entrégasela al estudiante.")
            if st.button("Restablecer", key=f"rp_{uid}"):
                try:
                    datos.restablecer_password(uid, nueva)
                    st.success("Contraseña restablecida.")
                except ValueError as err:
                    st.error(str(err))
            st.markdown("**Eliminar cuenta**")
            conf = st.checkbox("Confirmo: borrar la cuenta y su progreso", key=f"del_{uid}")
            if st.button("Eliminar estudiante", key=f"bd_{uid}", disabled=not conf):
                datos.borrar_estudiante(uid)
                st.rerun()

# =============================================================================
# Cursos
# =============================================================================
def guardar(curso):
    datos.guardar_curso_panel(curso)
    utils.sincronizar_cursos_panel()


with t_cur:
    st.subheader("Publicación")
    st.caption("Un curso oculto no aparece a los estudiantes aunque tengan PIN. Los cursos sin lecciones tampoco se les muestran. "
               "Tú los sigues viendo en la vista de estudiante.")
    ocultos = datos.cursos_ocultos()
    for c in todos_cursos:
        a, b, d = st.columns([5, 2, 2])
        origen = "creado en el panel" if c["course_id"].startswith("pnl_") else "curso del campus"
        a.markdown(f"**{c['title']}** · <span style='color:#64748b'>{origen}</span>", unsafe_allow_html=True)
        pub = b.toggle("Publicado", value=c["course_id"] not in ocultos, key=f"pub_{c['course_id']}")
        if pub != (c["course_id"] not in ocultos):
            datos.fijar_publicado(c["course_id"], pub)
            st.rerun()
        if d.button("Abrir como estudiante", key=f"ver_{c['course_id']}", width="stretch"):
            st.session_state["vista_estudiante"] = True
            st.session_state["current_course_id"] = c["course_id"]
            st.session_state["current_course_title"] = c["title"]
            st.session_state.pop("current_lesson_id", None)
            st.switch_page("pages/2_📚_Mis_Cursos.py")

    st.divider()
    st.subheader("Crear un curso nuevo")
    with st.form("nuevo_curso", clear_on_submit=True):
        c1, c2 = st.columns([2, 1])
        titulo = c1.text_input("Título del curso *")
        categoria = c2.text_input("Categoría", placeholder="Ej.: Marketing")
        descripcion = st.text_area("Descripción", placeholder="De qué trata, para quién es y qué se aprende.")
        portada = st.file_uploader("Portada (opcional, JPG o PNG)", type=["jpg", "jpeg", "png"])
        if st.form_submit_button("Crear curso", type="primary"):
            if not titulo.strip():
                st.error("Escribe el título.")
            else:
                orden = max([c.get("course_order") or 0 for c in todos_cursos] + [99]) + 1
                curso = pc.curso_vacio(titulo, categoria, descripcion, orden)
                if portada:
                    curso["portada"] = pc.portada_desde_archivo(portada)
                guardar(curso)
                datos.fijar_publicado(curso["course_id"], False)
                st.session_state["curso_editando"] = curso["course_id"]
                st.success("Curso creado (oculto hasta que lo publiques). Agrégale módulos y lecciones abajo.")
                st.rerun()

    propios = datos.cursos_panel()
    if propios:
        st.divider()
        st.subheader("Editar un curso creado en el panel")
        ids = [c["course_id"] for c in propios]
        actual = st.session_state.get("curso_editando")
        cid = st.selectbox("Curso", ids, index=ids.index(actual) if actual in ids else 0,
                           format_func=lambda x: next(c["title"] for c in propios if c["course_id"] == x))
        st.session_state["curso_editando"] = cid
        curso = copy.deepcopy(next(c for c in propios if c["course_id"] == cid))

        with st.expander("Datos del curso", expanded=False):
            with st.form(f"meta_{cid}"):
                t = st.text_input("Título", curso["title"])
                cat = st.text_input("Categoría", curso.get("category", ""))
                dsc = st.text_area("Descripción", curso.get("description", ""))
                c1, c2 = st.columns([1, 2])
                c1.image(vista_comun.imagen_curso(curso.get("portada")), width="stretch")
                nueva_portada = c2.file_uploader("Cambiar portada", type=["jpg", "jpeg", "png"], key=f"port_{cid}")
                if st.form_submit_button("Guardar datos"):
                    curso.update(title=t.strip() or curso["title"], category=cat.strip() or "General", description=dsc.strip())
                    if nueva_portada:
                        curso["portada"] = pc.portada_desde_archivo(nueva_portada)
                    guardar(curso)
                    st.rerun()
            conf = st.checkbox("Confirmo que quiero borrar este curso y todo su contenido", key=f"bc_{cid}")
            if st.button("Borrar curso", disabled=not conf, key=f"bcb_{cid}"):
                datos.borrar_curso_panel(cid)
                utils.sincronizar_cursos_panel()
                st.session_state.pop("curso_editando", None)
                st.rerun()

        # ---- módulos
        st.markdown("#### Módulos y lecciones")
        with st.form(f"nuevo_mod_{cid}", clear_on_submit=True):
            c1, c2 = st.columns([4, 1])
            tmod = c1.text_input("Nuevo módulo", placeholder="Ej.: Módulo 1: Fundamentos", label_visibility="collapsed")
            if c2.form_submit_button("➕ Agregar módulo", width="stretch") and tmod.strip():
                curso["modules"].append({"mid": pc.siguiente(curso["modules"], "mid", "m"), "title": tmod.strip(), "lessons": []})
                guardar(curso)
                st.rerun()

        for mi, mod in enumerate(curso["modules"]):
            with st.expander(f"📦 {mod['title']}  ·  {len(mod['lessons'])} lecciones", expanded=st.session_state.get("mod_abierto") == mod["mid"]):
                c1, c2, c3, c4 = st.columns([4, 1, 1, 1])
                nt = c1.text_input("Título del módulo", mod["title"], key=f"tm_{cid}_{mod['mid']}", label_visibility="collapsed")
                if c2.button("Guardar", key=f"gm_{cid}_{mod['mid']}", width="stretch"):
                    curso["modules"][mi]["title"] = nt.strip() or mod["title"]
                    guardar(curso)
                    st.rerun()
                if c3.button("↑", key=f"um_{cid}_{mod['mid']}", disabled=mi == 0, width="stretch"):
                    curso["modules"][mi - 1], curso["modules"][mi] = curso["modules"][mi], curso["modules"][mi - 1]
                    guardar(curso)
                    st.rerun()
                if c4.button("🗑️", key=f"dm_{cid}_{mod['mid']}", width="stretch", help="Borrar módulo y sus lecciones"):
                    curso["modules"].pop(mi)
                    guardar(curso)
                    st.rerun()

                for li, les in enumerate(mod["lessons"]):
                    a, b, cc, d = st.columns([6, 1, 1, 1])
                    a.markdown(f"{pc.TIPOS.get(les['type'], les['type'])} · **{les['title']}**")
                    if b.button("✏️", key=f"el_{cid}_{mod['mid']}_{les['lid']}", width="stretch", help="Editar"):
                        st.session_state["leccion_editando"] = (mod["mid"], les["lid"])
                        st.session_state["mod_abierto"] = mod["mid"]
                        st.rerun()
                    if cc.button("↑", key=f"ul_{cid}_{mod['mid']}_{les['lid']}", disabled=li == 0, width="stretch"):
                        L = curso["modules"][mi]["lessons"]
                        L[li - 1], L[li] = L[li], L[li - 1]
                        guardar(curso)
                        st.rerun()
                    if d.button("🗑️", key=f"dl_{cid}_{mod['mid']}_{les['lid']}", width="stretch", help="Borrar lección"):
                        curso["modules"][mi]["lessons"].pop(li)
                        guardar(curso)
                        st.rerun()

                # formulario de lección (nueva o en edición)
                edit = st.session_state.get("leccion_editando")
                editando = edit and edit[0] == mod["mid"]
                les = next((l for l in mod["lessons"] if editando and l["lid"] == edit[1]), None)
                st.markdown("**" + ("Editar lección" if les else "Nueva lección") + "**")
                tipo = st.radio("Tipo", list(pc.TIPOS), format_func=pc.TIPOS.get, horizontal=True,
                                index=list(pc.TIPOS).index(les["type"]) if les else 0, key=f"tipo_{cid}_{mod['mid']}_{les['lid'] if les else 'n'}")
                with st.form(f"les_{cid}_{mod['mid']}_{les['lid'] if les else 'nueva'}", clear_on_submit=not les):
                    tl = st.text_input("Título de la lección", les["title"] if les else "", placeholder="Ej.: 1.1 ¿Qué es…?")
                    preguntas = None
                    if tipo == "lectura":
                        st.caption("Escribe en Markdown. Cada subtítulo que empiece con ### se muestra como una parte de la lectura "
                                   "(«Continuar leyendo»). Puedes usar **negrita**, listas, tablas, enlaces y fórmulas $x^2$.")
                        cont = st.text_area("Contenido", les.get("content", "") if les else "### Introducción\n\n", height=320)
                    elif tipo == "video":
                        cont = st.text_input("Enlace del video (YouTube, Vimeo o un .mp4)", les.get("content", "") if les else "")
                    else:
                        st.caption("Una fila por pregunta. «Correcta» es la letra de la opción correcta (A, B, C o D).")
                        base = [{"Pregunta": q["q"], "A": (q["options"] + ["", "", "", ""])[0], "B": (q["options"] + ["", "", "", ""])[1],
                                 "C": (q["options"] + ["", "", "", ""])[2], "D": (q["options"] + ["", "", "", ""])[3],
                                 "Correcta": "ABCD"[q["answer"]], "Explicación": q.get("explanation", "")}
                                for q in (les.get("questions", []) if les else [])] or [{"Pregunta": "", "A": "", "B": "", "C": "", "D": "", "Correcta": "A", "Explicación": ""}]
                        preguntas = st.data_editor(pd.DataFrame(base), num_rows="dynamic", width="stretch",
                                                   column_config={"Correcta": st.column_config.SelectboxColumn(options=list("ABCD"), required=True)},
                                                   key=f"qe_{cid}_{mod['mid']}_{les['lid'] if les else 'n'}")
                        cont = ""
                    enviar = st.form_submit_button("Guardar lección", type="primary")
                if enviar:
                    if not tl.strip():
                        st.error("Escribe el título de la lección.")
                    else:
                        nueva = {"lid": les["lid"] if les else pc.siguiente(mod["lessons"], "lid", "l"), "title": tl.strip(), "type": tipo,
                                 "content": cont}
                        if tipo == "quiz":
                            qs = []
                            for _, r in preguntas.fillna("").iterrows():
                                ops = [str(r[k]).strip() for k in "ABCD" if str(r[k]).strip()]
                                if str(r["Pregunta"]).strip() and len(ops) >= 2:
                                    idx = "ABCD".index(r["Correcta"] or "A")
                                    qs.append({"q": str(r["Pregunta"]).strip(), "options": ops, "answer": min(idx, len(ops) - 1),
                                               "explanation": str(r["Explicación"]).strip()})
                            if not qs:
                                st.error("Agrega al menos una pregunta con dos opciones.")
                                st.stop()
                            nueva["questions"] = qs
                        L = curso["modules"][mi]["lessons"]
                        if les:
                            L[[l["lid"] for l in L].index(les["lid"])] = nueva
                        else:
                            L.append(nueva)
                        guardar(curso)
                        st.session_state.pop("leccion_editando", None)
                        st.session_state["mod_abierto"] = mod["mid"]
                        st.rerun()
                if les and st.button("Cancelar edición", key=f"ce_{cid}_{mod['mid']}"):
                    st.session_state.pop("leccion_editando", None)
                    st.rerun()

        # ---- recursos
        with st.expander("🔗 Recursos del curso (enlaces)"):
            rec = pd.DataFrame(curso.get("resources") or [{"title": "", "url": "", "description": ""}])
            rec = rec.reindex(columns=["title", "url", "description"]).rename(columns={"title": "Título", "url": "Enlace", "description": "Descripción"})
            nuevo = st.data_editor(rec, num_rows="dynamic", width="stretch", key=f"rec_{cid}")
            if st.button("Guardar recursos", key=f"grec_{cid}"):
                curso["resources"] = [{"title": str(r["Título"]).strip(), "url": str(r["Enlace"]).strip(), "description": str(r["Descripción"]).strip()}
                                      for _, r in nuevo.fillna("").iterrows() if str(r["Título"]).strip()]
                guardar(curso)
                st.success("Recursos guardados.")
