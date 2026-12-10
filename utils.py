import streamlit as st
import sqlite3
import hashlib # Para hashear contraseñas
import json
import os
from contextlib import closing

import datos

# --- Constantes ---
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "campus.db")

# --- Conexión y Setup de DB ---

def get_db_connection():
    """Establece conexión con la base de datos SQLite."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # Devuelve filas como diccionarios
    return conn

def init_db_tables(conn):
    """Crea las tablas de la base de datos si no existen."""
    schema = """
    CREATE TABLE IF NOT EXISTS users (
        user_id TEXT PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        full_name TEXT
    );
    CREATE TABLE IF NOT EXISTS courses (
        course_id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        description TEXT,
        category TEXT,
        image_url TEXT,
        instructor TEXT DEFAULT 'Jesus Zamora Thowinsson',
        course_order INTEGER -- AÑADIMOS ESTA LÍNEA
    );
    CREATE TABLE IF NOT EXISTS modules (
        module_id TEXT PRIMARY KEY,
        course_id TEXT NOT NULL,
        title TEXT NOT NULL,
        module_order INTEGER,
        FOREIGN KEY (course_id) REFERENCES courses (course_id) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS lessons (
        lesson_id TEXT PRIMARY KEY,
        module_id TEXT NOT NULL,
        title TEXT NOT NULL,
        content_type TEXT,
        content_data TEXT,
        lesson_order INTEGER,
        FOREIGN KEY (module_id) REFERENCES modules (module_id) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS progress (
        user_id TEXT NOT NULL,
        lesson_id TEXT NOT NULL,
        completed BOOLEAN DEFAULT 0,
        PRIMARY KEY (user_id, lesson_id),
        FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE CASCADE,
        FOREIGN KEY (lesson_id) REFERENCES lessons (lesson_id) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS calendar_events (
        event_id TEXT PRIMARY KEY,
        course_id TEXT,
        title TEXT NOT NULL,
        event_date TEXT NOT NULL,
        event_type TEXT,
        FOREIGN KEY (course_id) REFERENCES courses (course_id) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS assessments (
        assessment_id TEXT PRIMARY KEY,
        course_id TEXT NOT NULL,
        title TEXT NOT NULL,
        assessment_type TEXT,
        description TEXT,
        week TEXT,
        weight REAL,
        assessment_order INTEGER,
        FOREIGN KEY (course_id) REFERENCES courses (course_id) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS resources (
        resource_id TEXT PRIMARY KEY,
        course_id TEXT NOT NULL,
        title TEXT NOT NULL,
        resource_type TEXT,
        url TEXT,
        description TEXT,
        resource_order INTEGER,
        FOREIGN KEY (course_id) REFERENCES courses (course_id) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS lesson_notes (
        user_id TEXT NOT NULL,
        lesson_id TEXT NOT NULL,
        note TEXT,
        updated_at TEXT DEFAULT (datetime('now', '-5 hours')),
        PRIMARY KEY (user_id, lesson_id)
    );
    CREATE TABLE IF NOT EXISTS discussion_posts (
        post_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        author TEXT,
        message TEXT NOT NULL,
        created_at TEXT DEFAULT (datetime('now', '-5 hours')),
        FOREIGN KEY (course_id) REFERENCES courses (course_id) ON DELETE CASCADE
    );
    """
    conn.executescript(schema)
    # Migraciones ligeras
    cols = [r[1] for r in conn.execute("PRAGMA table_info(lessons)").fetchall()]
    if "meta" not in cols:
        conn.execute("ALTER TABLE lessons ADD COLUMN meta TEXT")
    conn.commit()
    print("Tablas creadas (si no existían).")

def populate_db(conn):
    """Puebla la base de datos con datos de ejemplo."""
    try:
        cursor = conn.cursor()

        # --- Usuario Demo ---
        # Hasheamos la contraseña '12345'
        pwd_hash = hashlib.sha256("12345".encode()).hexdigest()
        cursor.execute("INSERT OR IGNORE INTO users (user_id, username, password_hash, full_name) VALUES (?, ?, ?, ?)",
                       ('user_01', 'usuario_demo', pwd_hash, 'Estudiante Demo'))

        # --- Cursos ---
        # REEMPLAZAMOS la lista de cursos por la lista completa y en orden
        courses_data = [
            ('stat_001', 'Estadística Aplicada', 'Domina las técnicas estadísticas para la toma de decisiones.', 'Estadística', 'images/cursos/stat_001.png', 'J. Zamora', 1),
            # 2. Economía
            ('econ_001', 'Economía (Macroeconomía y Microeconomía)', 'Principios fundamentales de Microeconomía y Macroeconomía.', 'Economía', 'images/cursos/econ_001.png', 'J. Zamora', 2),
            # 3. Econometría
            ('ecom_001', 'Econometría', 'Modelos econométricos para el análisis de datos económicos.', 'Econometría', 'images/cursos/ecom_001.png', 'J. Zamora', 3),
            # 4. Bioestadística
            ('bio_001', 'Bioestadística', 'Estadística aplicada a las ciencias de la salud y la biología.', 'Estadística', 'images/cursos/bio_001.png', 'J. Zamora', 4),
            # 5. Análisis de Datos
            ('ds_001', 'Análisis de Datos', 'Aprende a usar Pandas, NumPy y Matplotlib para analizar datos.', 'Análisis de Datos', 'images/cursos/ds_001.png', 'J. Zamora', 5),
            # 6. Inteligencia Artificial (Usamos el ID 'ai_001' para mantener los eventos demo)
            ('ai_001', 'Inteligencia Artificial', 'Explora los conceptos clave de la IA, Machine Learning y Deep Learning.', 'Inteligencia Artificial', 'images/cursos/ai_001.png', 'J. Zamora', 6),
            # 7. Marketing Digital
            ('mkt_001', 'Marketing Digital', 'Estrategias y herramientas para el marketing en la era digital.', 'Marketing', 'images/cursos/mkt_001.png', 'J. Zamora', 7),
            # 8. Investigación de Mercados
            ('im_001', 'Investigación de Mercados', 'Metodologías para entender al consumidor y al mercado.', 'Marketing', 'images/cursos/im_001.png', 'J. Zamora', 8),
            # 9. Excel
            ('excel_001', 'Excel (Básico, Intermedio y Avanzado)', 'Desde tablas dinámicas hasta macros, domina Excel.', 'Ofimática', 'images/cursos/excel_001.png', 'J. Zamora', 9),
            # 10. Visualización de Datos
            ('viz_001', 'Visualización de Datos', 'Aprende a contar historias con datos usando Python, RStudio y Power BI.', 'Visualización', 'images/cursos/viz_001.png', 'J. Zamora', 10)
        ]
        # Actualizamos la sentencia INSERT para incluir 7 columnas
        cursor.executemany("INSERT OR IGNORE INTO courses (course_id, title, description, category, image_url, instructor, course_order) VALUES (?, ?, ?, ?, ?, ?, ?)", courses_data)

        # Los módulos y lecciones de los cursos se cargan desde content/ (utils.ensure_content).

        # --- Calendario ---
        calendar_data = [
            ('evt_002', 'ai_001', 'Fecha Límite: Ensayo IA', '2025-11-20T23:59:00', 'Fecha Límite'),
            ('evt_003', None, 'Tutoría General: Dudas de Power BI', '2025-11-18T16:00:00', 'Tutoría')
        ]
        cursor.executemany("INSERT OR IGNORE INTO calendar_events (event_id, course_id, title, event_date, event_type) VALUES (?, ?, ?, ?, ?)", calendar_data)

        conn.commit()
        print("Datos de ejemplo insertados.")
    except Exception as e:
        conn.rollback()
        print(f"Error poblando la base de datos: {e}")

# --- Funciones de Autenticación (con caché) ---

def iniciar_sesion(usuario, rol):
    """Guarda en la sesión a la persona que entra (rol 'estudiante' o 'instructor')."""
    st.session_state["logged_in"] = True
    st.session_state["user_id"] = usuario["user_id"]
    st.session_state["user_name"] = usuario["nombre"]
    st.session_state["rol"] = rol
    st.session_state["vista_estudiante"] = False


def logout():
    """Limpia la sesión; en la siguiente ejecución se muestra la portada (se usa como callback)."""
    for key in list(st.session_state.keys()):
        del st.session_state[key]


def es_instructor():
    return st.session_state.get("rol") == "instructor"


def cursos_visibles():
    """Cursos que la persona en sesión puede ver en el catálogo, en orden."""
    ocultos = datos.cursos_ocultos()
    cursos = get_all_courses()
    if es_instructor():
        return cursos if not st.session_state.get("vista_estudiante") else [c for c in cursos if c["course_id"] not in ocultos]
    permitidos = datos.cursos_permitidos(st.session_state.get("user_id"))
    con_contenido = cursos_con_contenido()
    return [c for c in cursos if c["course_id"] not in ocultos and c["course_id"] in con_contenido
            and (datos.TODOS in permitidos or c["course_id"] in permitidos)]


@st.cache_data(ttl=60)
def cursos_con_contenido():
    """Cursos con al menos una lección (los vacíos no se muestran a estudiantes)."""
    with closing(get_db_connection()) as conn:
        filas = conn.execute("""SELECT DISTINCT m.course_id FROM modules m JOIN lessons l ON l.module_id = m.module_id""").fetchall()
        return {r[0] for r in filas}


def puede_ver_curso(course_id):
    return any(c["course_id"] == course_id for c in cursos_visibles())

# --- Funciones de Consulta de Datos (con caché) ---

@st.cache_data(ttl=60)
def get_all_courses():
    """Obtiene todos los cursos del catálogo."""
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()
        # CAMBIAMOS 'ORDER BY title' A 'ORDER BY course_order'
        cursor.execute("SELECT * FROM courses ORDER BY course_order")
        courses = cursor.fetchall()
        return [dict(course) for course in courses]

@st.cache_data(ttl=60)
def get_course_details(course_id):
    """Obtiene los detalles de un curso específico."""
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM courses WHERE course_id = ?", (course_id,))
        course = cursor.fetchone()
        return dict(course) if course else None

# Usamos st.cache_data, pero el progreso del usuario no se cacheará bien.
# Para una app real, el progreso (checkbox) debe ser manejado
# sin caché o con una estrategia de limpieza de caché más inteligente.
# Por simplicidad aquí, cacheamos todo.
@st.cache_data(ttl=15)
def get_course_modules_and_lessons(course_id, user_id):
    """Obtiene la estructura completa (módulos y lecciones) de un curso, con el progreso del usuario."""
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()
        
        # 1. Obtener módulos
        cursor.execute("SELECT * FROM modules WHERE course_id = ? ORDER BY module_order", (course_id,))
        modules = cursor.fetchall()
        
        completadas = datos.lecciones_completadas(user_id) if user_id else set()
        course_structure = []
        for module in modules:
            module_dict = dict(module)
            
            # 2. Obtener lecciones para cada módulo
            cursor.execute("SELECT * FROM lessons WHERE module_id = ? ORDER BY lesson_order", (module['module_id'],))
            lessons = [dict(lesson) for lesson in cursor.fetchall()]
            for lesson in lessons:
                lesson["completed"] = 1 if lesson["lesson_id"] in completadas else 0
            module_dict['lessons'] = lessons
            course_structure.append(module_dict)
            
        return course_structure

@st.cache_data(ttl=60)
def get_all_calendar_events():
    """Obtiene todos los eventos del calendario."""
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM calendar_events ORDER BY event_date")
        events = cursor.fetchall()
        return [dict(event) for event in events]

# --- Funciones de Escritura de Datos (Sin caché) ---

def update_lesson_progress(user_id, lesson_id, completed_status):
    """Guarda el progreso de una lección (en la base persistente de datos.py)."""
    datos.fijar_progreso(user_id, lesson_id, bool(completed_status))
    get_course_modules_and_lessons.clear()


# --- Sincronización de contenido de cursos (idempotente) ---

def sync_course_content(conn, course):
    """Inserta o actualiza un curso completo (módulos, lecciones, evaluaciones,
    recursos y eventos) sin borrar el progreso de los estudiantes."""
    cur = conn.cursor()
    cid = course["course_id"]

    cur.execute(
        """INSERT INTO courses (course_id, title, description, category, image_url, instructor, course_order)
           VALUES (?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(course_id) DO UPDATE SET
               title=excluded.title, description=excluded.description,
               category=excluded.category, image_url=excluded.image_url,
               instructor=excluded.instructor, course_order=excluded.course_order""",
        (cid, course["title"], course["description"], course["category"],
         course["image_url"], course.get("instructor", "J. Zamora"), course["course_order"]),
    )

    for m_order, module in enumerate(course["modules"], start=1):
        cur.execute(
            """INSERT INTO modules (module_id, course_id, title, module_order)
               VALUES (?, ?, ?, ?)
               ON CONFLICT(module_id) DO UPDATE SET
                   course_id=excluded.course_id, title=excluded.title, module_order=excluded.module_order""",
            (module["id"], cid, module["title"], m_order),
        )
        for l_order, lesson in enumerate(module["lessons"], start=1):
            cur.execute(
                """INSERT INTO lessons (lesson_id, module_id, title, content_type, content_data, lesson_order, meta)
                   VALUES (?, ?, ?, ?, ?, ?, ?)
                   ON CONFLICT(lesson_id) DO UPDATE SET
                       module_id=excluded.module_id, title=excluded.title,
                       content_type=excluded.content_type, content_data=excluded.content_data,
                       lesson_order=excluded.lesson_order, meta=excluded.meta""",
                (lesson["id"], module["id"], lesson["title"], lesson["type"], lesson["content"], l_order,
                 json.dumps(lesson.get("meta") or {}, ensure_ascii=False)),
            )

    for order, a in enumerate(course.get("assessments", []), start=1):
        cur.execute(
            """INSERT INTO assessments (assessment_id, course_id, title, assessment_type, description, week, weight, assessment_order)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)
               ON CONFLICT(assessment_id) DO UPDATE SET
                   title=excluded.title, assessment_type=excluded.assessment_type,
                   description=excluded.description, week=excluded.week,
                   weight=excluded.weight, assessment_order=excluded.assessment_order""",
            (a["id"], cid, a["title"], a["type"], a["description"], a["week"], a["weight"], order),
        )

    for order, r in enumerate(course.get("resources", []), start=1):
        cur.execute(
            """INSERT INTO resources (resource_id, course_id, title, resource_type, url, description, resource_order)
               VALUES (?, ?, ?, ?, ?, ?, ?)
               ON CONFLICT(resource_id) DO UPDATE SET
                   title=excluded.title, resource_type=excluded.resource_type, url=excluded.url,
                   description=excluded.description, resource_order=excluded.resource_order""",
            (r["id"], cid, r["title"], r["type"], r.get("url", ""), r["description"], order),
        )

    obsoletos = course.get("obsolete") or {}
    for lid in obsoletos.get("lessons", []):
        for tabla in ("progress", "lesson_notes", "discussion_posts"):
            try:
                cur.execute(f"DELETE FROM {tabla} WHERE lesson_id = ?", (lid,))
            except Exception:
                pass   # la tabla no tiene esa columna
        cur.execute("DELETE FROM lessons WHERE lesson_id = ?", (lid,))
    for eid in obsoletos.get("events", []):
        cur.execute("DELETE FROM calendar_events WHERE event_id = ?", (eid,))

    for e in course.get("events", []):
        cur.execute(
            """INSERT INTO calendar_events (event_id, course_id, title, event_date, event_type)
               VALUES (?, ?, ?, ?, ?)
               ON CONFLICT(event_id) DO UPDATE SET
                   title=excluded.title, event_date=excluded.event_date, event_type=excluded.event_type""",
            (e["id"], cid, e["title"], e["date"], e["type"]),
        )


def ruta_imagen(url):
    """Devuelve una ruta absoluta para imágenes locales del repositorio; las URL quedan igual."""
    if not url or str(url).startswith(("http://", "https://", "data:")):
        return url
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), url)
    return ruta if os.path.exists(ruta) else url


def actualizar_portadas(conn):
    """Apunta cada curso a su portada local (images/cursos/<course_id>.png) si el archivo existe.
    Cubre también los cursos del catálogo que todavía no tienen contenido versionado."""
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images", "cursos")
    for (cid,) in conn.execute("SELECT course_id FROM courses").fetchall():
        if os.path.exists(os.path.join(base, f"{cid}.png")):
            conn.execute("UPDATE courses SET image_url = ? WHERE course_id = ?", (f"images/cursos/{cid}.png", cid))


def sincronizar_cursos_panel():
    """Carga en campus.db los cursos creados desde el panel del instructor (guardados en datos.py)
    y quita los que se borraron. Se llama al arrancar y cada vez que el instructor guarda."""
    import panel_cursos
    with closing(get_db_connection()) as conn:
        try:
            vigentes = set()
            for curso in datos.cursos_panel():
                sync_course_content(conn, panel_cursos.a_formato_campus(curso))
                vigentes.add(curso["course_id"])
            for (cid,) in conn.execute("SELECT course_id FROM courses WHERE course_id LIKE 'pnl_%'").fetchall():
                if cid not in vigentes:
                    borrar_curso_contenido(conn, cid)
            conn.commit()
        except Exception as e:
            conn.rollback()
            print(f"Error sincronizando cursos del panel: {e}")
    for f in (get_all_courses, get_course_details, get_course_modules_and_lessons, get_all_calendar_events,
              get_course_assessments, get_course_resources, cursos_con_contenido):
        f.clear()


def borrar_curso_contenido(conn, course_id):
    mods = [r[0] for r in conn.execute("SELECT module_id FROM modules WHERE course_id = ?", (course_id,)).fetchall()]
    for m in mods:
        conn.execute("DELETE FROM lessons WHERE module_id = ?", (m,))
    for t in ("modules", "assessments", "resources", "calendar_events", "courses"):
        conn.execute(f"DELETE FROM {t} WHERE course_id = ?", (course_id,))


@st.cache_resource(show_spinner="Preparando el campus…")
def ensure_content():
    """Garantiza (una vez por proceso) que las tablas existan y que el contenido
    versionado en la carpeta `content/` esté cargado en la base de datos."""
    from content import ALL_COURSES
    with closing(get_db_connection()) as conn:
        init_db_tables(conn)
        if not conn.execute("SELECT 1 FROM courses LIMIT 1").fetchone():
            populate_db(conn)
        try:
            for course in ALL_COURSES:
                sync_course_content(conn, course)
            actualizar_portadas(conn)
            conn.commit()
        except Exception as e:
            conn.rollback()
            print(f"Error sincronizando contenido: {e}")
            raise
    try:
        sincronizar_cursos_panel()
    except Exception as e:
        print(f"No se pudieron cargar los cursos del panel: {e}")
    return True


@st.cache_data(ttl=60)
def get_course_assessments(course_id):
    with closing(get_db_connection()) as conn:
        rows = conn.execute(
            "SELECT * FROM assessments WHERE course_id = ? ORDER BY assessment_order", (course_id,)
        ).fetchall()
        return [dict(r) for r in rows]


@st.cache_data(ttl=60)
def get_course_resources(course_id):
    with closing(get_db_connection()) as conn:
        rows = conn.execute(
            "SELECT * FROM resources WHERE course_id = ? ORDER BY resource_order", (course_id,)
        ).fetchall()
        return [dict(r) for r in rows]


def get_discussion_posts(course_id):
    return datos.mensajes_foro(course_id)


def add_discussion_post(course_id, user_id, author, message):
    datos.publicar_foro(course_id, user_id, author, message)




def get_lesson_note(user_id, lesson_id):
    return datos.nota(user_id, lesson_id)


def save_lesson_note(user_id, lesson_id, note):
    datos.guardar_nota(user_id, lesson_id, note)
