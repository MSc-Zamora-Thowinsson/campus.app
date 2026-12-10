import json
import re

import streamlit as st
import utils
import simuladores
import simuladores_ecom  # noqa: F401  (registra los laboratorios de Econometría)
import simuladores_est  # noqa: F401  (registra los laboratorios de Estadística)
import simuladores_ia  # noqa: F401  (registra los laboratorios de Inteligencia Artificial)
import simuladores_bio  # noqa: F401  (registra los laboratorios de Bioestadística)
import simuladores_ds  # noqa: F401  (registra los laboratorios de Análisis de Datos)
import simuladores_xl  # noqa: F401  (registra los laboratorios de Excel)
import simuladores_viz  # noqa: F401  (registra los laboratorios de Visualización)
import figuras
import figuras_ecom  # noqa: F401  (registra las figuras de Econometría)
import figuras_est  # noqa: F401  (registra las figuras de Estadística)
import figuras_ia  # noqa: F401  (registra las figuras de Inteligencia Artificial)
import figuras_bio  # noqa: F401  (registra las figuras de Bioestadística)
import figuras_ds  # noqa: F401  (registra las figuras de Análisis de Datos)
import figuras_xl  # noqa: F401  (registra las figuras de Excel)
import figuras_viz  # noqa: F401  (registra las figuras de Visualización)
import ejecutor
import os

def _ruta_imagen(url):
    """Ruta absoluta para imágenes locales del repositorio (images/...); las URL quedan igual."""
    if not url or str(url).startswith(("http://", "https://", "data:")):
        return url
    ruta = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), *str(url).split("/"))
    return ruta if os.path.exists(ruta) else url


st.set_page_config(
    page_title="Mis Cursos",
    page_icon="📚",
    layout="wide"
)


# Cargar CSS
def load_css():
    try:
        with open("style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass


load_css()
utils.ensure_content()

TYPE_ICONS = {"video": "🎬", "lectura": "📖", "practica": "🧮", "quiz": "📝"}


# --- Callbacks de Progreso ---
def toggle_lesson_progress(user_id, lesson_id, current_status):
    """Actualiza el estado de 'completado' de una lección en la DB."""
    try:
        utils.update_lesson_progress(user_id, lesson_id, not current_status)
    except Exception as e:
        st.error(f"Error actualizando tu progreso: {e}")


# --- Utilidades pedagógicas ---
TYPE_LABELS = {"lectura": "Lectura", "practica": "Práctica guiada", "quiz": "Evaluación", "video": "Video"}


def lesson_meta(lesson):
    try:
        return json.loads(lesson.get("meta") or "{}")
    except (TypeError, json.JSONDecodeError):
        return {}


def tidy_math(md):
    """Separa con líneas en blanco las fórmulas en bloque ($$...$$) para que se rendericen centradas."""
    return re.sub(r"(?m)^[ \t]*(\$\$.+?\$\$)[ \t]*$", r"\n\1\n", md)


def split_sections(md):
    """Divide una lectura en secciones a partir de los encabezados ###."""
    md = tidy_math(md)
    parts = re.split(r"(?m)^(?=### )", md.strip())
    return [p.strip() for p in parts if p.strip()]


def reading_minutes(lesson):
    if lesson["content_type"] == "quiz":
        try:
            return max(len(json.loads(lesson["content_data"])), 3)
        except Exception:
            return 5
    if lesson["content_type"] == "practica":
        return 20
    text = re.sub(r"```.*?```", "", lesson["content_data"] or "", flags=re.S)
    return max(3, round(len(text.split()) / 160))


def lesson_hero(lesson, module_title, meta):
    ctype = lesson["content_type"]
    badges = [f"<span class='badge'>{TYPE_ICONS.get(ctype, '📄')} {TYPE_LABELS.get(ctype, ctype)}</span>",
              f"<span class='badge'>⏱️ {reading_minutes(lesson)} min</span>"]
    nfig = sum(len(v) for v in (meta.get("figs") or {}).values())
    if nfig:
        badges.append(f"<span class='badge'>📈 {nfig} figura{'s' if nfig > 1 else ''}</span>")
    if meta.get("widget"):
        badges.append("<span class='badge badge-lab'>🔬 Laboratorio interactivo</span>")
    if meta.get("retos"):
        badges.append("<span class='badge badge-lab'>🎯 Reto verificable</span>")
    objetivos = ""
    if ctype == "lectura":
        heads = [h.strip() for h in re.findall(r"(?m)^### (.+)$", lesson["content_data"])]
        if heads:
            items = "".join(f"<li>{h}</li>" for h in heads)
            objetivos = f"<div class='hero-obj'><b>En esta lección vas a recorrer:</b><ul>{items}</ul></div>"
    st.markdown(
        f"<div class='lesson-hero'><div class='hero-mod'>{module_title}</div>"
        f"<div class='hero-badges'>{''.join(badges)}</div>{objetivos}</div>",
        unsafe_allow_html=True,
    )
    if meta.get("hook"):
        st.markdown(f"<div class='hook'><div class='hook-t'>🤔 Para empezar, piensa…</div>{meta['hook']}</div>",
                    unsafe_allow_html=True)


def render_check(lesson, q):
    lid = lesson["lesson_id"]
    st.markdown("<div class='section-title'>✋ Comprueba tu comprensión</div>", unsafe_allow_html=True)
    with st.container(border=True):
        ans = st.radio(q["q"], q["options"], index=None, key=f"chk_{lid}")
        if st.button("Comprobar", key=f"chk_btn_{lid}"):
            right = q["options"][q["answer"]]
            if ans is None:
                st.warning("Elige una opción.")
            elif ans == right:
                st.success(f"¡Correcto! {q.get('explanation', '')}")
            else:
                st.error(f"Aún no. La respuesta es **{right}**. {q.get('explanation', '')} Vuelve a la sección correspondiente y repásala.")


def render_notes(lesson, user_id):
    lid = lesson["lesson_id"]
    with st.expander("📝 Mis apuntes de esta lección"):
        note = st.text_area("Escribe con tus palabras lo más importante (se guarda en tu cuenta):",
                            value=utils.get_lesson_note(user_id, lid), key=f"note_{lid}", height=140)
        if st.button("Guardar apuntes", key=f"note_btn_{lid}"):
            utils.save_lesson_note(user_id, lid, note)
            st.toast("Apuntes guardados ✍️")


def render_lab(meta):
    if not meta.get("widget"):
        return
    st.markdown("<div class='section-title'>🔬 Laboratorio interactivo</div>", unsafe_allow_html=True)
    st.caption("Mueve los controles y observa qué cambia. Intenta predecir el resultado antes de mover cada control.")
    with st.container(border=True):
        simuladores.render(meta["widget"])


# --- Lectura por pasos ---
def render_reading(lesson, meta):
    lid = lesson["lesson_id"]
    sections = split_sections(lesson["content_data"])
    key = f"steps_{lid}"
    n = len(sections)
    shown = min(st.session_state.get(key, 1), n)

    figs = meta.get("figs") or {}
    m = re.match(r"(\d+\.\d+)", lesson["title"])
    num_leccion = m.group(1) if m else ""
    contador = 0
    for i, sec in enumerate(sections):
        head = re.match(r"### (.+)", sec)
        head = head.group(1).strip() if head else ""
        sec_figs = [fg for h, lst in figs.items() if head.startswith(h) for fg in lst]
        if i >= shown:
            contador += len(sec_figs)
            continue
        with st.container(border=True):
            st.markdown(f"<div class='step-tag'>Parte {i + 1} de {n}</div>", unsafe_allow_html=True)
            st.markdown(sec, unsafe_allow_html=True)
            for fg in sec_figs:
                contador += 1
                figuras.render(fg, f"{num_leccion}.{contador}")

    if shown < n:
        st.progress(shown / n, text=f"Has leído {shown} de {n} partes")
        c1, c2 = st.columns([3, 1])
        c1.button("Continuar leyendo ▼", key=f"more_{lid}", type="primary", width="stretch",
                  on_click=lambda: st.session_state.__setitem__(key, shown + 1))
        c2.button("Ver todo", key=f"all_{lid}", width="stretch",
                  on_click=lambda: st.session_state.__setitem__(key, n))
        if meta.get("widget") or meta.get("check"):
            st.caption("🔓 Al terminar la lectura se desbloquean el laboratorio y la pregunta de comprobación.")
        return False
    return True


# --- Práctica guiada con retos verificables ---
def render_practice(lesson, meta):
    lid = lesson["lesson_id"]
    md = lesson["content_data"]
    m = re.search(r"```python\n.*?```", md, flags=re.S)
    enunciado = md[: m.start()].strip() if m else md
    codigo = m.group(0) if m else ""
    explicacion = md[m.end():].strip() if m else ""

    with st.container(border=True):
        st.markdown(tidy_math(enunciado), unsafe_allow_html=True)
        if meta.get("libro"):
            import libros_excel
            st.download_button("📥 Descargar el libro de práctica", data=lambda: libros_excel.generar(meta["libro"]),
                               file_name=libros_excel.nombre_archivo(meta["libro"]),
                               mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                               key=f"libro_{lid}", type="primary", on_click="ignore")

    retos = meta.get("retos") or []
    if retos:
        st.markdown("<div class='section-title'>🎯 Resuelve y verifica</div>", unsafe_allow_html=True)
        st.caption("Resuelve a mano, en Excel o en Python, escribe tus resultados y verifícalos antes de ver la solución.")
        with st.form(f"retos_{lid}"):
            vals = [st.number_input(r["label"], value=None, format="%.4f", key=f"reto_{lid}_{i}",
                                    placeholder="Tu respuesta") for i, r in enumerate(retos)]
            ok = st.form_submit_button("Verificar mis respuestas", type="primary")
        if ok:
            aciertos = 0
            for r, v in zip(retos, vals):
                if v is None:
                    st.warning(f"**{r['label']}**: sin responder.")
                elif abs(v - r["answer"]) <= r["tol"] + 1e-9:
                    aciertos += 1
                    st.success(f"**{r['label']}**: ✔ correcto.")
                else:
                    pista = f" Pista: {r['hint']}" if r.get("hint") else ""
                    st.error(f"**{r['label']}**: revisa tu cálculo.{pista}")
            st.session_state[f"tried_{lid}"] = True
            st.metric("Aciertos", f"{aciertos}/{len(retos)}")
            if aciertos == len(retos):
                st.balloons()

    if codigo:
        tried = st.session_state.get(f"tried_{lid}", not retos)
        label = "💻 Ver la solución en Python" if tried else "💻 Ver la solución en Python (inténtalo primero 😉)"
        with st.expander(label):
            st.markdown(codigo)
            ejecutor.mostrar(re.sub(r"^```python\n|```$", "", codigo.strip()), lid)
            if explicacion:
                st.markdown(tidy_math(explicacion), unsafe_allow_html=True)


# --- Quiz ---
def render_quiz(lesson):
    try:
        questions = json.loads(lesson["content_data"])
    except (TypeError, json.JSONDecodeError):
        st.warning("Este quiz no tiene un formato válido.")
        return
    lid = lesson["lesson_id"]
    st.caption(f"{len(questions)} preguntas · Responde todas y pulsa «Calificar». Meta: 70% o más.")
    graded = st.session_state.get(f"graded_{lid}", False)
    with st.form(key=f"quiz_form_{lid}"):
        answers = []
        for i, q in enumerate(questions, start=1):
            with st.container(border=True):
                answers.append(st.radio(f"**Pregunta {i}.** {q['q']}", q["options"], index=None, key=f"quiz_{lid}_{i}"))
        submitted = st.form_submit_button("Calificar", type="primary")

    if submitted or graded:
        st.session_state[f"graded_{lid}"] = True
        answers = [st.session_state.get(f"quiz_{lid}_{i}") for i in range(1, len(questions) + 1)]
        correct = sum(1 for q, a in zip(questions, answers) if a == q["options"][q["answer"]])
        score = correct / len(questions)
        c1, c2 = st.columns([1, 3])
        c1.metric("Resultado", f"{correct}/{len(questions)}", f"{score:.0%}")
        with c2:
            if score >= 0.9:
                st.success("🏆 ¡Excelente! Dominas este módulo.")
            elif score >= 0.7:
                st.success("✅ Aprobado. Revisa las preguntas que fallaste antes de seguir.")
            else:
                st.warning("📚 Aún no alcanzas el 70%. Repasa las lecciones del módulo y vuelve a intentarlo.")
        for i, (q, ans) in enumerate(zip(questions, answers), start=1):
            right = q["options"][q["answer"]]
            if ans == right:
                st.markdown(f"✅ **{i}.** {q.get('explanation') or 'Correcto.'}")
            else:
                st.markdown(f"❌ **{i}.** Respuesta correcta: **{right}**. {q.get('explanation', '')}")
        if submitted and score >= 0.7:
            st.balloons()


# --- Renderizado de Lecciones ---
def render_lesson_content(lesson, user_id=None, module_title=""):
    """Muestra una lección completa con su capa pedagógica."""
    ctype = lesson["content_type"]
    meta = lesson_meta(lesson)
    lesson_hero(lesson, module_title, meta)

    if ctype == "video":
        st.video(lesson["content_data"])
        done = True
    elif ctype == "lectura":
        done = render_reading(lesson, meta)
    elif ctype == "practica":
        render_practice(lesson, meta)
        done = True
    elif ctype == "quiz":
        render_quiz(lesson)
        done = False
    else:
        st.write("Contenido de la lección no disponible.")
        done = False

    if done:
        render_lab(meta)
        if meta.get("check"):
            render_check(lesson, meta["check"])
    if user_id and ctype != "quiz":
        render_notes(lesson, user_id)


# --- Navegación entre lecciones ---
def open_lesson(lesson_id):
    st.session_state["current_lesson_id"] = lesson_id


def close_lesson():
    st.session_state.pop("current_lesson_id", None)


def complete_and_go(user_id, lesson_id, next_id):
    try:
        utils.update_lesson_progress(user_id, lesson_id, True)
    except Exception as e:
        st.error(f"Error actualizando tu progreso: {e}")
    # ¿Se completó el módulo con esta lección?
    course_id = st.session_state.get("current_course_id")
    for m in utils.get_course_modules_and_lessons(course_id, user_id):
        ids = [l["lesson_id"] for l in m["lessons"]]
        if lesson_id in ids and all(l["completed"] for l in m["lessons"]):
            st.session_state["celebrate"] = True
            st.session_state["celebrate_module"] = m["title"].split(":")[0]
    if next_id:
        st.session_state["current_lesson_id"] = next_id
    else:
        close_lesson()


def scroll_to_top(token):
    """Lleva la vista al inicio al abrir una lección (Streamlit conserva el scroll)."""
    html = f"""<script>
        // {token}
        const d = window.parent.document;
        ['[data-testid="stMain"]', '[data-testid="stAppViewContainer"]', 'section.main']
          .forEach(s => {{ const el = d.querySelector(s); if (el) el.scrollTo(0, 0); }});
        window.parent.scrollTo(0, 0);
        </script>"""
    if hasattr(st, "iframe"):
        st.iframe(html, height=1)
    else:  # versiones anteriores de Streamlit
        import streamlit.components.v1 as components
        components.html(html, height=0)


def show_lesson_view(course_id, user_id, lesson_id):
    """Vista de página completa de una lección, con navegación secuencial."""
    course = utils.get_course_details(course_id)
    modules = utils.get_course_modules_and_lessons(course_id, user_id)
    flat = [(m, l) for m in modules for l in m["lessons"]]
    idx = next((i for i, (_, l) in enumerate(flat) if l["lesson_id"] == lesson_id), None)
    if idx is None:
        close_lesson()
        st.rerun()

    module, lesson = flat[idx]
    prev_id = flat[idx - 1][1]["lesson_id"] if idx > 0 else None
    next_id = flat[idx + 1][1]["lesson_id"] if idx < len(flat) - 1 else None

    scroll_to_top(lesson_id)

    # Barra lateral: lecciones del módulo actual
    with st.sidebar:
        st.markdown(f"**{module['title']}**")
        for les in module["lessons"]:
            icon = TYPE_ICONS.get(les["content_type"], "📄")
            mark = "✅ " if les["completed"] else ""
            st.button(
                f"{mark}{icon} {les['title']}",
                key=f"side_{les['lesson_id']}",
                on_click=open_lesson,
                args=(les["lesson_id"],),
                type="primary" if les["lesson_id"] == lesson_id else "secondary",
                width="stretch",
            )

    # Encabezado
    st.button("← Volver al temario", on_click=close_lesson, key="back_top")
    st.caption(f"{course['title']}  ›  {module['title']}")
    st.progress((idx + 1) / len(flat), text=f"Lección {idx + 1} de {len(flat)} del curso")

    # Contenido centrado para facilitar la lectura
    _, center, _ = st.columns([1, 8, 1])
    with center:
        if st.session_state.pop("celebrate", None):
            st.balloons()
            st.success(f"🏅 ¡Completaste el {st.session_state.pop('celebrate_module', 'módulo')}! Sigue así.")
        icon = TYPE_ICONS.get(lesson["content_type"], "📄")
        st.title(f"{icon} {lesson['title']}")
        if lesson["completed"]:
            st.success("✅ Ya completaste esta lección")
        render_lesson_content(lesson, user_id, module["title"])
        st.divider()

        c1, c2, c3 = st.columns(3)
        with c1:
            if prev_id:
                st.button("← Anterior", on_click=open_lesson, args=(prev_id,), key="prev", width="stretch")
        with c2:
            label = "Marcar completada y continuar →" if next_id else "Marcar completada y finalizar"
            st.button(label, on_click=complete_and_go, args=(user_id, lesson_id, next_id),
                      key="complete", type="primary", width="stretch")
        with c3:
            if next_id:
                st.button("Siguiente →", on_click=open_lesson, args=(next_id,), key="next", width="stretch")
        st.button("Volver al temario", on_click=close_lesson, key="back_bottom")


# --- Vista Principal del Aula ---
def show_course_aula(course_id, user_id):
    """Renderiza la página completa de un curso (Nivel 3)."""

    course_details = utils.get_course_details(course_id)
    if not course_details:
        st.error("No se pudieron cargar los detalles del curso.")
        st.page_link("vistas/catalogo.py", label="Volver al Campus", icon="🏛️")
        return

    # --- Header del Curso ---
    st.title(course_details["title"])
    st.image(__import__("vista_comun").imagen_curso(course_details["image_url"]), width="stretch")
    st.markdown(f"<span class='tag'>{course_details['category']}</span>", unsafe_allow_html=True)
    st.markdown(course_details["description"])

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "**Contenido del Curso (Temario)**",
        "**Proyectos y Evaluaciones**",
        "**Recursos del Curso**",
        "**Preguntas y Discusión**"
    ])

    # --- Pestaña 1: Temario Interactivo ---
    with tab1:
        st.header("Temario Interactivo")
        st.write("Aquí puedes ver todos los módulos y lecciones. Marca las casillas a medida que completas cada lección para seguir tu progreso.")

        modules = utils.get_course_modules_and_lessons(course_id, user_id)

        if not modules:
            st.info("El contenido de este curso se está preparando. ¡Vuelve pronto!")
        else:
            total_lessons = sum(len(mod["lessons"]) for mod in modules)
            completed_lessons = sum(sum(1 for les in mod["lessons"] if les["completed"]) for mod in modules)
            progress_percent = completed_lessons / total_lessons if total_lessons else 0

            c1, c2, c3 = st.columns(3)
            c1.metric("Módulos", len(modules))
            c2.metric("Lecciones", total_lessons)
            c3.metric("Avance", f"{progress_percent:.0%}")
            st.progress(progress_percent, text=f"{completed_lessons} de {total_lessons} lecciones completadas")
            st.markdown("---")

            for module in modules:
                done = sum(1 for les in module["lessons"] if les["completed"])
                medal = " 🏅" if done == len(module["lessons"]) else ""
                with st.expander(
                    f"**{module['title']}**  ·  {done}/{len(module['lessons'])}{medal}",
                    expanded=module["module_order"] == 1,
                ):
                    for lesson in module["lessons"]:
                        col1, col2 = st.columns([1, 12])
                        with col1:
                            st.checkbox(
                                label=f"Completar {lesson['title']}",
                                value=bool(lesson["completed"]),
                                key=f"progress_{lesson['lesson_id']}",
                                on_change=toggle_lesson_progress,
                                args=(user_id, lesson["lesson_id"], bool(lesson["completed"])),
                                label_visibility="collapsed",
                            )
                        with col2:
                            icon = TYPE_ICONS.get(lesson["content_type"], "📄")
                            check = " ✅" if lesson["completed"] else ""
                            st.button(
                                f"{icon} {lesson['title']}{check}",
                                key=f"open_{lesson['lesson_id']}",
                                on_click=open_lesson,
                                args=(lesson["lesson_id"],),
                                width="stretch",
                            )

    # --- Pestaña 2: Proyectos y Evaluaciones ---
    with tab2:
        st.header("Proyectos y Evaluaciones")
        assessments = utils.get_course_assessments(course_id)
        if not assessments:
            st.info("Las evaluaciones de este curso se publicarán pronto.")
        else:
            total_weight = sum(a["weight"] or 0 for a in assessments)
            st.write(f"Plan de evaluación del curso · Total: **{total_weight:.0f}%**")
            st.dataframe(
                [
                    {
                        "Evaluación": a["title"],
                        "Tipo": a["assessment_type"],
                        "Semana": a["week"],
                        "Peso (%)": a["weight"],
                    }
                    for a in assessments
                ],
                width="stretch",
                hide_index=True,
            )
            for a in assessments:
                with st.expander(f"**{a['title']}** · {a['assessment_type']} · {a['weight']:.0f}%"):
                    st.markdown(a["description"])

    # --- Pestaña 3: Recursos ---
    with tab3:
        st.header("Biblioteca de Recursos del Curso")
        resources = utils.get_course_resources(course_id)
        if not resources:
            st.info("Los recursos de este curso se publicarán pronto.")
        else:
            groups = {}
            for r in resources:
                groups.setdefault(r["resource_type"], []).append(r)
            for rtype, items in groups.items():
                st.subheader(rtype)
                for r in items:
                    if r["url"]:
                        st.markdown(f"- [{r['title']}]({r['url']}) — {r['description']}")
                    else:
                        st.markdown(f"- **{r['title']}** — {r['description']}")

    # --- Pestaña 4: Discusión ---
    with tab4:
        st.header("Preguntas y Discusión")
        st.write("Usa este espacio para hacer preguntas sobre el contenido del curso.")
        with st.form("new_question_form", clear_on_submit=True):
            message = st.text_area("Escribe tu pregunta o comentario:")
            if st.form_submit_button("Publicar", type="primary"):
                if message.strip():
                    utils.add_discussion_post(
                        course_id, user_id, st.session_state.get("user_name", "Estudiante"), message.strip()
                    )
                    st.success("Publicado.")
                else:
                    st.warning("Escribe un mensaje antes de publicar.")
        posts = utils.get_discussion_posts(course_id)
        if not posts:
            st.caption("Aún no hay preguntas. Sé el primero en participar.")
        for p in posts:
            with st.container(border=True):
                st.markdown(f"**{p['author']}** · {p['created_at']}")
                st.write(p["message"])


# --- Lógica Principal de la Página ---
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Debes iniciar sesión para ver tus cursos.")
    st.stop()
else:
    import vista_comun
    vista_comun.aviso_vista_estudiante()
    if "current_course_id" in st.session_state and not utils.puede_ver_curso(st.session_state["current_course_id"]):
        st.error("Este curso no está habilitado para tu cuenta. Si tienes un PIN, agrégalo desde el catálogo.")
        st.page_link("vistas/catalogo.py", label="Ir al catálogo", icon="🏛️")
        st.stop()
    if "current_course_id" in st.session_state:
        st.sidebar.info(f"Viendo curso:\n**{st.session_state['current_course_title']}**")

        if st.session_state.get("current_lesson_id"):
            show_lesson_view(
                st.session_state["current_course_id"],
                st.session_state["user_id"],
                st.session_state["current_lesson_id"],
            )
        else:
            show_course_aula(
                st.session_state["current_course_id"],
                st.session_state["user_id"]
            )
    else:
        st.info("No has seleccionado ningún curso.")
        st.page_link("vistas/catalogo.py", label="Ir al Catálogo de Cursos", icon="🏛️")
