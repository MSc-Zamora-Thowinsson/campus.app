import json

import streamlit as st
import utils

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


# --- Quiz ---
def render_quiz(lesson):
    try:
        questions = json.loads(lesson["content_data"])
    except (TypeError, json.JSONDecodeError):
        st.warning("Este quiz no tiene un formato válido.")
        return

    st.caption(f"{len(questions)} preguntas · Selecciona una respuesta por pregunta y pulsa «Calificar».")
    with st.form(key=f"quiz_form_{lesson['lesson_id']}"):
        answers = []
        for i, q in enumerate(questions, start=1):
            answers.append(
                st.radio(
                    f"**{i}. {q['q']}**",
                    q["options"],
                    index=None,
                    key=f"quiz_{lesson['lesson_id']}_{i}",
                )
            )
        submitted = st.form_submit_button("Calificar", type="primary")

    if submitted:
        correct = 0
        for i, (q, ans) in enumerate(zip(questions, answers), start=1):
            right = q["options"][q["answer"]]
            if ans == right:
                correct += 1
                st.success(f"{i}. Correcto. {q.get('explanation', '')}")
            elif ans is None:
                st.warning(f"{i}. Sin responder. Respuesta: **{right}**. {q.get('explanation', '')}")
            else:
                st.error(f"{i}. Incorrecto. Respuesta: **{right}**. {q.get('explanation', '')}")
        score = correct / len(questions)
        st.metric("Resultado", f"{correct}/{len(questions)}", f"{score:.0%}")
        if score >= 0.7:
            st.balloons()


# --- Renderizado de Lecciones ---
def render_lesson_content(lesson):
    """Muestra el contenido de una lección según su tipo."""
    ctype = lesson["content_type"]
    if ctype == "video":
        st.video(lesson["content_data"])
    elif ctype in ("lectura", "practica"):
        st.markdown(lesson["content_data"], unsafe_allow_html=True)
    elif ctype == "quiz":
        render_quiz(lesson)
    else:
        st.write("Contenido de la lección no disponible.")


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
    if next_id:
        st.session_state["current_lesson_id"] = next_id
    else:
        close_lesson()


def scroll_to_top(token):
    """Lleva la vista al inicio al abrir una lección (Streamlit conserva el scroll)."""
    import streamlit.components.v1 as components
    components.html(
        f"""<script>
        // {token}
        const d = window.parent.document;
        ['[data-testid="stMain"]', '[data-testid="stAppViewContainer"]', 'section.main']
          .forEach(s => {{ const el = d.querySelector(s); if (el) el.scrollTo(0, 0); }});
        window.parent.scrollTo(0, 0);
        </script>""",
        height=0,
    )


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
        icon = TYPE_ICONS.get(lesson["content_type"], "📄")
        st.title(f"{icon} {lesson['title']}")
        if lesson["completed"]:
            st.success("Lección completada")
        st.divider()
        render_lesson_content(lesson)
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
        st.page_link("1_🏛️_Campus_Digital.py", label="Volver al Campus", icon="🏛️")
        return

    # --- Header del Curso ---
    st.title(course_details["title"])
    st.image(course_details["image_url"], width="stretch")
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
                with st.expander(
                    f"**{module['title']}**  ·  {done}/{len(module['lessons'])}",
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
    st.page_link("1_🏛️_Campus_Digital.py", label="Ir a la página de inicio", icon="🏛️")
else:
    if "current_course_id" in st.session_state:
        st.sidebar.page_link("1_🏛️_Campus_Digital.py", label="Volver al Campus", icon="🏛️")
        st.sidebar.success(f"Viendo curso:\n**{st.session_state['current_course_title']}**")
        st.sidebar.button("Cerrar Sesión", on_click=utils.logout, type="primary")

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
        st.page_link("1_🏛️_Campus_Digital.py", label="Ir al Catálogo de Cursos", icon="🏛️")
