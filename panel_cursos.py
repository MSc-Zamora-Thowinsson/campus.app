"""Cursos creados desde el panel del instructor.

Un curso del panel se guarda como un diccionario sencillo (en datos.py, para que no se pierda):

    {"course_id": "pnl_ab12cd", "title": ..., "description": ..., "category": ...,
     "portada": "images/cursos/_nuevo.png" | "data:image/jpeg;base64,...",
     "course_order": 100,
     "modules": [{"mid": "m01", "title": ...,
                  "lessons": [{"lid": "l01", "title": ..., "type": "lectura" | "video" | "quiz",
                               "content": "markdown o URL", "questions": [...]}]}],
     "resources": [{"title": ..., "url": ..., "description": ...}]}

`a_formato_campus` lo convierte al formato que usa utils.sync_course_content.
"""
import base64
import io
import json
import uuid

PORTADA_GENERICA = "images/cursos/_nuevo.png"
TIPOS = {"lectura": "📖 Lectura", "video": "🎬 Video", "quiz": "📝 Quiz"}


def nuevo_id():
    return "pnl_" + uuid.uuid4().hex[:8]


def curso_vacio(titulo, categoria, descripcion, orden):
    return {"course_id": nuevo_id(), "title": titulo.strip(), "category": categoria.strip() or "General",
            "description": descripcion.strip(), "portada": PORTADA_GENERICA, "course_order": orden,
            "modules": [], "resources": []}


def siguiente(items, clave, prefijo):
    usados = {it[clave] for it in items}
    k = 1
    while f"{prefijo}{k:02d}" in usados:
        k += 1
    return f"{prefijo}{k:02d}"


def portada_desde_archivo(archivo):
    """Reduce la imagen subida a 900 × 600 (recorte centrado) y la guarda como data URI JPEG."""
    from PIL import Image
    img = Image.open(archivo).convert("RGB")
    w, h = img.size
    objetivo = 3 / 2
    if w / h > objetivo:
        nw = int(h * objetivo)
        img = img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / objetivo)
        img = img.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    img = img.resize((900, 600))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=82)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def a_formato_campus(c):
    cid = c["course_id"]
    modulos = []
    for k, m in enumerate(c.get("modules", []), start=1):
        lecciones = []
        for l in m.get("lessons", []):
            if l["type"] == "quiz":
                contenido = json.dumps(l.get("questions", []), ensure_ascii=False)
            else:
                contenido = (l.get("content") or "").strip()
            lecciones.append({"id": f"{cid}_{m['mid']}_{l['lid']}", "title": l["title"], "type": l["type"],
                              "content": contenido, "meta": {}})
        modulos.append({"id": f"{cid}_{m['mid']}", "title": m["title"], "lessons": lecciones})
    recursos = [{"id": f"{cid}_r{k:02d}", "title": r["title"], "type": "🔗 Enlaces", "url": r.get("url", ""),
                 "description": r.get("description", "")} for k, r in enumerate(c.get("resources", []), start=1)]
    return {"course_id": cid, "title": c["title"], "description": c.get("description", ""), "category": c.get("category", "General"),
            "image_url": c.get("portada") or PORTADA_GENERICA, "instructor": c.get("instructor", "J. Zamora"),
            "course_order": c.get("course_order", 100), "modules": modulos, "assessments": [], "resources": recursos, "events": []}
