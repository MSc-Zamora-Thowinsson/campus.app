"""Datos de las personas del campus: usuarios, PIN de acceso, cursos habilitados, progreso,
notas, foro y cursos creados desde el panel del instructor.

Dónde se guardan:
- Si existe la conexión de Supabase (st.secrets["supabase"]["db_url"] o la variable SUPABASE_DB_URL),
  en Postgres: los datos sobreviven a reinicios y actualizaciones de la app.
- Si no, en el archivo local `usuarios.db` (SQLite), que NO se versiona en git. En Streamlit Cloud
  ese archivo se pierde al reiniciar la app: sirve solo para pruebas.

El contenido de los cursos (lecciones, figuras, evaluaciones) sigue en campus.db, que se reconstruye
desde la carpeta content/ en cada arranque.
"""
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import threading
import uuid
from datetime import datetime, timedelta, timezone

import streamlit as st

TZ_CO = timezone(timedelta(hours=-5))
ARCHIVO_LOCAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "usuarios.db")
TODOS = "*"   # course_id comodín: acceso a todos los cursos
ALFABETO_PIN = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"   # sin O, 0, I, 1 para no confundir
TIPOS_DOC = ["Cédula de ciudadanía", "Tarjeta de identidad", "Cédula de extranjería", "PPT", "Pasaporte"]

ESQUEMA = [
    """CREATE TABLE IF NOT EXISTS campus_usuarios (
        user_id TEXT PRIMARY KEY,
        usuario TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        nombre TEXT NOT NULL,
        tipo_doc TEXT,
        documento TEXT,
        correo TEXT,
        telefono TEXT,
        institucion TEXT,
        grupo TEXT,
        rol TEXT DEFAULT 'estudiante',
        activo INTEGER DEFAULT 1,
        acepta_datos INTEGER DEFAULT 0,
        creado TEXT,
        ultimo_ingreso TEXT)""",
    """CREATE TABLE IF NOT EXISTS campus_pines (
        pin TEXT PRIMARY KEY,
        descripcion TEXT,
        alcance TEXT NOT NULL,
        course_id TEXT,
        cupos INTEGER,
        usados INTEGER DEFAULT 0,
        vence TEXT,
        activo INTEGER DEFAULT 1,
        creado TEXT)""",
    """CREATE TABLE IF NOT EXISTS campus_accesos (
        user_id TEXT NOT NULL,
        course_id TEXT NOT NULL,
        pin TEXT,
        otorgado TEXT,
        PRIMARY KEY (user_id, course_id))""",
    """CREATE TABLE IF NOT EXISTS campus_progreso (
        user_id TEXT NOT NULL,
        lesson_id TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        actualizado TEXT,
        PRIMARY KEY (user_id, lesson_id))""",
    """CREATE TABLE IF NOT EXISTS campus_notas (
        user_id TEXT NOT NULL,
        lesson_id TEXT NOT NULL,
        note TEXT,
        actualizado TEXT,
        PRIMARY KEY (user_id, lesson_id))""",
    """CREATE TABLE IF NOT EXISTS campus_foro (
        post_id TEXT PRIMARY KEY,
        course_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        author TEXT,
        message TEXT,
        created_at TEXT)""",
    """CREATE TABLE IF NOT EXISTS campus_cursos_panel (
        course_id TEXT PRIMARY KEY,
        data TEXT NOT NULL,
        actualizado TEXT)""",
    """CREATE TABLE IF NOT EXISTS campus_visibilidad (
        course_id TEXT PRIMARY KEY,
        publicado INTEGER DEFAULT 1)""",
]


# =============================================================================
# Conexión
# =============================================================================
def _secreto(seccion, clave, env):
    try:
        valor = st.secrets[seccion][clave]
    except Exception:
        valor = None
    return valor or os.environ.get(env)


def _db_url():
    return _secreto("supabase", "db_url", "SUPABASE_DB_URL")


def backend():
    """'supabase' si hay base persistente configurada; 'local' si se usa el archivo de pruebas."""
    return "supabase" if _db_url() else "local"


class _Base:
    """Envoltura mínima para usar el mismo SQL en Postgres y en SQLite (marcadores %s)."""

    def __init__(self):
        self.lock = threading.Lock()
        self.url = _db_url()
        self.conn = None
        self._conectar()
        for sql in ESQUEMA:
            self.ejecutar(sql)

    def _conectar(self):
        if self.url:
            import psycopg
            from psycopg.rows import dict_row
            # prepare_threshold=None: compatible con el pooler de Supabase (modo transacción)
            self.conn = psycopg.connect(self.url, autocommit=True, row_factory=dict_row, prepare_threshold=None,
                                        connect_timeout=10)
        else:
            self.conn = sqlite3.connect(ARCHIVO_LOCAL, check_same_thread=False)
            self.conn.row_factory = sqlite3.Row

    def ejecutar(self, sql, params=(), uno=False, todos=False):
        if not self.url:
            sql = sql.replace("%s", "?")
        with self.lock:
            for intento in (1, 2):
                try:
                    cur = self.conn.cursor()
                    cur.execute(sql, params)
                    filas = None
                    if uno:
                        f = cur.fetchone()
                        filas = dict(f) if f else None
                    elif todos:
                        filas = [dict(f) for f in cur.fetchall()]
                    if not self.url:
                        self.conn.commit()
                    return filas
                except Exception as e:
                    if self.url and intento == 1 and _es_desconexion(e):
                        self._conectar()      # la conexión a Supabase se cerró: reconectar una vez
                        continue
                    if not self.url:
                        self.conn.rollback()
                    raise


def _es_desconexion(e):
    nombre = type(e).__name__
    return nombre in ("OperationalError", "InterfaceError") or "closed" in str(e).lower()


@st.cache_resource(show_spinner=False)
def _base():
    return _Base()


def _q(sql, params=(), uno=False, todos=False):
    return _base().ejecutar(sql, params, uno=uno, todos=todos)


def ahora():
    return datetime.now(TZ_CO).strftime("%Y-%m-%d %H:%M:%S")


# =============================================================================
# Contraseñas
# =============================================================================
def hash_password(password):
    sal = secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac("sha256", password.encode(), sal.encode(), 200_000).hex()
    return f"pbkdf2${sal}${h}"


def verificar_password(password, guardado):
    try:
        _, sal, h = guardado.split("$")
    except ValueError:
        return False
    calc = hashlib.pbkdf2_hmac("sha256", password.encode(), sal.encode(), 200_000).hex()
    return hmac.compare_digest(calc, h)


# =============================================================================
# Instructor
# =============================================================================
def instructor_configurado():
    return bool(_secreto("instructor", "usuario", "INSTRUCTOR_USUARIO") and _secreto("instructor", "password", "INSTRUCTOR_PASSWORD"))


def login_instructor(usuario, password):
    u = _secreto("instructor", "usuario", "INSTRUCTOR_USUARIO")
    p = _secreto("instructor", "password", "INSTRUCTOR_PASSWORD")
    if not (u and p):
        return None
    ok_u = hmac.compare_digest(usuario.strip().lower().encode(), str(u).strip().lower().encode())
    ok_p = hmac.compare_digest(password.encode(), str(p).encode())
    if ok_u and ok_p:
        nombre = _secreto("instructor", "nombre", "INSTRUCTOR_NOMBRE") or "Instructor"
        return {"user_id": "instructor", "usuario": u, "nombre": nombre, "rol": "instructor"}
    return None


# =============================================================================
# PIN
# =============================================================================
def normalizar_pin(pin):
    return "".join(ch for ch in str(pin).upper() if ch.isalnum())


def formato_pin(pin):
    p = normalizar_pin(pin)
    return f"{p[:4]}-{p[4:]}" if len(p) == 8 else p


def generar_pin():
    while True:
        pin = "".join(secrets.choice(ALFABETO_PIN) for _ in range(8))
        if not _q("SELECT pin FROM campus_pines WHERE pin = %s", (pin,), uno=True):
            return pin


def crear_pin(descripcion, alcance, course_id, cupos, vence, pin=None):
    """alcance: 'curso' (un curso) o 'todo' (todos los cursos)."""
    pin = normalizar_pin(pin) if pin else generar_pin()
    if len(pin) < 6:
        raise ValueError("El PIN debe tener al menos 6 letras o números.")
    if _q("SELECT pin FROM campus_pines WHERE pin = %s", (pin,), uno=True):
        raise ValueError("Ese PIN ya existe.")
    _q("""INSERT INTO campus_pines (pin, descripcion, alcance, course_id, cupos, usados, vence, activo, creado)
          VALUES (%s, %s, %s, %s, %s, 0, %s, 1, %s)""",
       (pin, descripcion, alcance, course_id if alcance == "curso" else TODOS, cupos, vence, ahora()))
    return pin


def listar_pines():
    return _q("SELECT * FROM campus_pines ORDER BY creado DESC", todos=True)


def actualizar_pin(pin, **campos):
    permitidos = {k: v for k, v in campos.items() if k in ("descripcion", "cupos", "vence", "activo")}
    if not permitidos:
        return
    asignaciones = ", ".join(f"{k} = %s" for k in permitidos)
    _q(f"UPDATE campus_pines SET {asignaciones} WHERE pin = %s", (*permitidos.values(), normalizar_pin(pin)))


def borrar_pin(pin):
    _q("DELETE FROM campus_pines WHERE pin = %s", (normalizar_pin(pin),))


def validar_pin(pin):
    """Devuelve (fila_del_pin, None) si sirve, o (None, motivo)."""
    p = normalizar_pin(pin)
    if not p:
        return None, "Escribe el PIN que te entregó el instructor."
    fila = _q("SELECT * FROM campus_pines WHERE pin = %s", (p,), uno=True)
    if not fila:
        return None, "Ese PIN no existe. Revísalo con tu instructor."
    if not fila["activo"]:
        return None, "Ese PIN está desactivado."
    if fila["vence"] and fila["vence"] < datetime.now(TZ_CO).strftime("%Y-%m-%d"):
        return None, "Ese PIN ya venció."
    if fila["cupos"] is not None and fila["usados"] >= fila["cupos"]:
        return None, "Ese PIN ya no tiene cupos disponibles."
    return fila, None


def _otorgar(user_id, fila_pin):
    cid = fila_pin["course_id"] or TODOS
    _q("""INSERT INTO campus_accesos (user_id, course_id, pin, otorgado) VALUES (%s, %s, %s, %s)
          ON CONFLICT (user_id, course_id) DO NOTHING""", (user_id, cid, fila_pin["pin"], ahora()))
    _q("UPDATE campus_pines SET usados = usados + 1 WHERE pin = %s", (fila_pin["pin"],))


def canjear_pin(user_id, pin):
    """Un estudiante ya registrado agrega otro curso con un PIN nuevo."""
    fila, error = validar_pin(pin)
    if error:
        return False, error
    cid = fila["course_id"] or TODOS
    if _q("SELECT 1 AS x FROM campus_accesos WHERE user_id = %s AND course_id = %s", (user_id, cid), uno=True):
        return False, "Ya tienes habilitado lo que da ese PIN."
    _otorgar(user_id, fila)
    return True, "Listo: se habilitó el acceso." if cid != TODOS else "Listo: ahora tienes acceso a todos los cursos."


# =============================================================================
# Estudiantes
# =============================================================================
def _limpio(t):
    return (t or "").strip()


def registrar_estudiante(pin, nombre, tipo_doc, documento, correo, telefono, institucion, grupo, usuario, password, acepta_datos):
    """Crea la cuenta y habilita lo que da el PIN. Devuelve (ok, mensaje, usuario_creado)."""
    fila, error = validar_pin(pin)
    if error:
        return False, error, None
    nombre, documento, correo, usuario = _limpio(nombre), _limpio(documento), _limpio(correo).lower(), _limpio(usuario).lower()
    faltan = [n for n, v in (("nombre completo", nombre), ("número de documento", documento), ("correo", correo),
                             ("usuario", usuario)) if not v]
    if faltan:
        return False, "Falta: " + ", ".join(faltan) + ".", None
    if "@" not in correo or "." not in correo.split("@")[-1]:
        return False, "Revisa el correo: no parece válido.", None
    if len(password) < 6:
        return False, "La contraseña debe tener al menos 6 caracteres.", None
    if not acepta_datos:
        return False, "Debes autorizar el tratamiento de tus datos personales para registrarte.", None
    if usuario == "instructor" or _q("SELECT 1 AS x FROM campus_usuarios WHERE usuario = %s", (usuario,), uno=True):
        return False, "Ese usuario ya existe. Elige otro.", None
    if _q("SELECT 1 AS x FROM campus_usuarios WHERE documento = %s", (documento,), uno=True):
        return False, "Ya hay una cuenta con ese documento. Inicia sesión y agrega el PIN desde tu catálogo.", None
    uid = "u_" + uuid.uuid4().hex[:12]
    _q("""INSERT INTO campus_usuarios (user_id, usuario, password_hash, nombre, tipo_doc, documento, correo, telefono,
                                       institucion, grupo, rol, activo, acepta_datos, creado)
          VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 'estudiante', 1, 1, %s)""",
       (uid, usuario, hash_password(password), nombre, tipo_doc, documento, correo, _limpio(telefono),
        _limpio(institucion), _limpio(grupo) or fila["descripcion"], ahora()))
    _otorgar(uid, fila)
    return True, "Cuenta creada.", obtener_usuario(uid)


def obtener_usuario(user_id):
    return _q("SELECT * FROM campus_usuarios WHERE user_id = %s", (user_id,), uno=True)


def login_estudiante(identificador, password):
    """Acepta usuario, documento o correo. Devuelve (usuario, None) o (None, motivo)."""
    ident = _limpio(identificador).lower()
    if not ident or not password:
        return None, "Escribe tu usuario y tu contraseña."
    u = _q("""SELECT * FROM campus_usuarios WHERE usuario = %s OR documento = %s OR correo = %s""",
           (ident, _limpio(identificador), ident), uno=True)
    if not u or not verificar_password(password, u["password_hash"]):
        return None, "Usuario o contraseña incorrectos."
    if not u["activo"]:
        return None, "Tu cuenta está desactivada. Comunícate con el instructor."
    _q("UPDATE campus_usuarios SET ultimo_ingreso = %s WHERE user_id = %s", (ahora(), u["user_id"]))
    return u, None


def cursos_permitidos(user_id):
    """Conjunto de course_id habilitados; contiene '*' si tiene acceso a todo."""
    if user_id == "instructor":
        return {TODOS}
    filas = _q("SELECT course_id FROM campus_accesos WHERE user_id = %s", (user_id,), todos=True)
    return {f["course_id"] for f in filas}


def listar_estudiantes():
    usuarios = _q("SELECT * FROM campus_usuarios ORDER BY creado DESC", todos=True)
    accesos = _q("SELECT user_id, course_id, pin FROM campus_accesos", todos=True)
    por_usuario = {}
    for a in accesos:
        por_usuario.setdefault(a["user_id"], []).append(a["course_id"])
    for u in usuarios:
        u["cursos"] = sorted(por_usuario.get(u["user_id"], []))
        u.pop("password_hash", None)
    return usuarios


def fijar_accesos(user_id, course_ids):
    actuales = cursos_permitidos(user_id)
    nuevos = set(course_ids)
    for cid in actuales - nuevos:
        _q("DELETE FROM campus_accesos WHERE user_id = %s AND course_id = %s", (user_id, cid))
    for cid in nuevos - actuales:
        _q("INSERT INTO campus_accesos (user_id, course_id, pin, otorgado) VALUES (%s, %s, %s, %s)",
           (user_id, cid, "manual", ahora()))


def fijar_activo(user_id, activo):
    _q("UPDATE campus_usuarios SET activo = %s WHERE user_id = %s", (1 if activo else 0, user_id))


def restablecer_password(user_id, nueva):
    if len(nueva) < 6:
        raise ValueError("La contraseña debe tener al menos 6 caracteres.")
    _q("UPDATE campus_usuarios SET password_hash = %s WHERE user_id = %s", (hash_password(nueva), user_id))


def cambiar_password(user_id, actual, nueva):
    u = obtener_usuario(user_id)
    if not u or not verificar_password(actual, u["password_hash"]):
        return False, "La contraseña actual no es correcta."
    if len(nueva) < 6:
        return False, "La nueva contraseña debe tener al menos 6 caracteres."
    _q("UPDATE campus_usuarios SET password_hash = %s WHERE user_id = %s", (hash_password(nueva), user_id))
    return True, "Contraseña actualizada."


def borrar_estudiante(user_id):
    for t in ("campus_accesos", "campus_progreso", "campus_notas"):
        _q(f"DELETE FROM {t} WHERE user_id = %s", (user_id,))
    _q("DELETE FROM campus_usuarios WHERE user_id = %s", (user_id,))


# =============================================================================
# Progreso, notas y foro
# =============================================================================
def lecciones_completadas(user_id):
    filas = _q("SELECT lesson_id FROM campus_progreso WHERE user_id = %s AND completed = 1", (user_id,), todos=True)
    return {f["lesson_id"] for f in filas}


def fijar_progreso(user_id, lesson_id, completed):
    _q("""INSERT INTO campus_progreso (user_id, lesson_id, completed, actualizado) VALUES (%s, %s, %s, %s)
          ON CONFLICT (user_id, lesson_id) DO UPDATE SET completed = excluded.completed, actualizado = excluded.actualizado""",
       (user_id, lesson_id, 1 if completed else 0, ahora()))


def progreso_por_usuario():
    """{user_id: número de lecciones completadas} para el panel."""
    filas = _q("SELECT user_id, COUNT(*) AS n FROM campus_progreso WHERE completed = 1 GROUP BY user_id", todos=True)
    return {f["user_id"]: int(f["n"]) for f in filas}


def nota(user_id, lesson_id):
    f = _q("SELECT note FROM campus_notas WHERE user_id = %s AND lesson_id = %s", (user_id, lesson_id), uno=True)
    return f["note"] if f else ""


def guardar_nota(user_id, lesson_id, texto):
    _q("""INSERT INTO campus_notas (user_id, lesson_id, note, actualizado) VALUES (%s, %s, %s, %s)
          ON CONFLICT (user_id, lesson_id) DO UPDATE SET note = excluded.note, actualizado = excluded.actualizado""",
       (user_id, lesson_id, texto, ahora()))


def mensajes_foro(course_id):
    return _q("SELECT * FROM campus_foro WHERE course_id = %s ORDER BY created_at DESC", (course_id,), todos=True)


def publicar_foro(course_id, user_id, autor, mensaje):
    _q("INSERT INTO campus_foro (post_id, course_id, user_id, author, message, created_at) VALUES (%s, %s, %s, %s, %s, %s)",
       (uuid.uuid4().hex, course_id, user_id, autor, mensaje, ahora()))


# =============================================================================
# Cursos creados en el panel y visibilidad
# =============================================================================
def cursos_panel():
    filas = _q("SELECT * FROM campus_cursos_panel ORDER BY course_id", todos=True)
    return [json.loads(f["data"]) for f in filas]


def guardar_curso_panel(curso):
    _q("""INSERT INTO campus_cursos_panel (course_id, data, actualizado) VALUES (%s, %s, %s)
          ON CONFLICT (course_id) DO UPDATE SET data = excluded.data, actualizado = excluded.actualizado""",
       (curso["course_id"], json.dumps(curso, ensure_ascii=False), ahora()))


def borrar_curso_panel(course_id):
    _q("DELETE FROM campus_cursos_panel WHERE course_id = %s", (course_id,))


def cursos_ocultos():
    return {f["course_id"] for f in _q("SELECT course_id FROM campus_visibilidad WHERE publicado = 0", todos=True)}


def fijar_publicado(course_id, publicado):
    _q("""INSERT INTO campus_visibilidad (course_id, publicado) VALUES (%s, %s)
          ON CONFLICT (course_id) DO UPDATE SET publicado = excluded.publicado""", (course_id, 1 if publicado else 0))
