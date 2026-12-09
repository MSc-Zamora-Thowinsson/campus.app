"""Curso completo de Análisis de Datos con Python, pandas y SQL (16 módulos)."""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
from .interactividad import META

MODULES = basico.MODULES + intermedio_1.MODULES + intermedio_2.MODULES + avanzado_1.MODULES + avanzado_2.MODULES

for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
**Del dato crudo a la decisión: el oficio del analista de datos con Python, pandas y SQL.** Un curso de 16 semanas para profesionales de administración, mercadeo, contabilidad, ingeniería, salud y ciencias sociales que quieren pasar de las hojas de cálculo a un trabajo reproducible y automatizable. No se supone experiencia previa en programación.

**Nivel básico (Módulos 1–5) · Fundamentos:** el oficio y el ciclo CRISP-DM, preguntas de negocio e indicadores, Python y NumPy, pandas (incluidos los cambios de pandas 3.0), lectura de CSV con formato colombiano, Excel, JSON, Parquet, bases de datos y datos abiertos, y limpieza y calidad de datos.

**Nivel intermedio (Módulos 6–11) · Transformar y explorar:** agrupar, resumir y reorganizar (groupby, tablas dinámicas, datos ordenados), combinar tablas sin perder ni duplicar filas, SQL para analistas con funciones de ventana, análisis exploratorio, fechas y series de tiempo, y gráficas para analizar.

**Nivel avanzado (Módulos 12–16) · Análisis aplicado y oficio profesional:** Pareto, RFM, cohortes y embudos, experimentos A/B, datos de texto y sentimiento, flujo de trabajo reproducible y automatización de informes, comunicación de resultados, ética y protección de datos (Ley 1581 de 2012), y un proyecto integrador.

Cada lección trae figuras paso a paso, laboratorios interactivos y prácticas en Python que se ejecutan en el campus con bases reales y con Tienda Caribe, una cadena simulada de seis ciudades colombianas.
"""

ASSESSMENTS = [
    {"id": f"{COURSE_ID}_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 10,
     "description": "Un quiz autocalificable por módulo; se promedian los 16 resultados. Meta: 70% o más antes de avanzar."},
    {"id": f"{COURSE_ID}_ev02", "title": "Taller 1: Leer y limpiar una base real", "type": "Taller", "week": "5", "weight": 10,
     "description": """**Módulos 1–5.** Con una base de datos.gov.co o del DANE:
1. Plantea una pregunta de negocio y tradúcela a preguntas de datos e indicadores.
2. Lee los archivos con los parámetros correctos y construye el diccionario de datos.
3. Perfila la calidad, limpia y documenta cada decisión con su número de registros afectados.
Entrega: cuaderno ejecutable y registro de limpieza."""},
    {"id": f"{COURSE_ID}_ev03", "title": "Parcial 1: Python, pandas y calidad de datos", "type": "Examen", "week": "6", "weight": 15,
     "description": "Módulos 1 a 6: tipos de análisis, NumPy, selección y transformación con pandas, lectura de datos, limpieza, groupby y tablas dinámicas. Incluye ejercicios de código."},
    {"id": f"{COURSE_ID}_ev04", "title": "Taller 2: Integrar tablas y consultar con SQL", "type": "Taller", "week": "8", "weight": 10,
     "description": """**Módulos 6–8.**
1. Integra al menos tres tablas con uniones conciliadas (filas y totales antes y después).
2. Responde cinco preguntas con SQL, incluida una con función de ventana.
3. Verifica que pandas y SQL den los mismos totales."""},
    {"id": f"{COURSE_ID}_ev05", "title": "Taller 3: Exploración y series de tiempo", "type": "Taller", "week": "11", "weight": 10,
     "description": """**Módulos 9–11.**
1. Informe exploratorio con 4 a 6 hallazgos, cada uno con su gráfica y su frase.
2. Serie de tiempo: remuestreo, variaciones, promedio móvil y descomposición.
3. Compara un pronóstico ingenuo con un promedio móvil en un periodo de prueba."""},
    {"id": f"{COURSE_ID}_ev06", "title": "Parcial 2: Análisis aplicado", "type": "Examen", "week": "14", "weight": 15,
     "description": "Módulos 7 a 14: uniones, SQL, análisis exploratorio, series de tiempo, gráficas, Pareto, RFM, cohortes, experimentos A/B y texto."},
    {"id": f"{COURSE_ID}_ev07", "title": "Proyecto integrador", "type": "Proyecto", "week": "16", "weight": 25,
     "description": "Análisis completo de la pregunta a la recomendación, con código reproducible, informe ejecutivo y tablero, según la lección 16.4. Incluye sustentación de 15 minutos."},
    {"id": f"{COURSE_ID}_ev08", "title": "Participación", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes en el foro y en las clases en vivo; revisión de código de un compañero."},
]

RESOURCES = [
    {"id": f"{COURSE_ID}_r01", "type": "📘 Textos guía", "title": "McKinney, W. — Python for Data Analysis (3.ª ed.)",
     "url": "https://wesmckinney.com/book/", "description": "El libro del creador de pandas. Versión en línea gratuita."},
    {"id": f"{COURSE_ID}_r02", "type": "📘 Textos guía", "title": "Wickham, H., Çetinkaya-Rundel, M. y Grolemund, G. — R for Data Science (2.ª ed.)",
     "url": "https://r4ds.hadley.nz/", "description": "Aunque usa R, sus capítulos sobre datos ordenados, exploración y comunicación aplican igual en Python."},
    {"id": f"{COURSE_ID}_r03", "type": "📘 Textos guía", "title": "Documentación oficial de pandas: guía de usuario y migración a pandas 3.0",
     "url": "https://pandas.pydata.org/docs/", "description": "Referencia de cada función; incluye la guía de Copy-on-Write y del nuevo tipo de texto."},
    {"id": f"{COURSE_ID}_r04", "type": "📘 Textos guía", "title": "Kohavi, R., Tang, D. y Xu, Y. — Trustworthy Online Controlled Experiments",
     "description": "Módulo 13: el texto de referencia sobre experimentos A/B."},
    {"id": f"{COURSE_ID}_r05", "type": "📘 Textos guía", "title": "Knaflic, C. N. — Storytelling with Data",
     "description": "Módulos 11 y 16: gráficas claras y comunicación de resultados."},
    {"id": f"{COURSE_ID}_r06", "type": "📄 Artículos clásicos", "title": "Tukey (1977) Exploratory Data Analysis; Anscombe (1973) Graphs in Statistical Analysis",
     "description": "Módulo 9."},
    {"id": f"{COURSE_ID}_r07", "type": "📄 Artículos clásicos", "title": "Wickham, H. (2014). Tidy Data. Journal of Statistical Software, 59(10)",
     "description": "Módulo 6."},
    {"id": f"{COURSE_ID}_r08", "type": "📄 Artículos clásicos", "title": "Chapman et al. (2000). CRISP-DM 1.0: Step-by-step data mining guide",
     "description": "Módulo 1."},
    {"id": f"{COURSE_ID}_r09", "type": "⚖️ Normativa", "title": "Ley 1581 de 2012 y Decreto 1074 de 2015 (protección de datos personales)",
     "description": "Módulo 16: principios, datos sensibles y deberes de quien trata datos personales. Vigila la Superintendencia de Industria y Comercio."},
    {"id": f"{COURSE_ID}_r10", "type": "📊 Datos abiertos", "title": "datos.gov.co, DANE, Banco de la República, ICFES y SECOP",
     "url": "https://www.datos.gov.co/", "description": "Fuentes colombianas para los talleres y el proyecto integrador."},
    {"id": f"{COURSE_ID}_r11", "type": "🛠️ Herramientas", "title": "Python: pandas, NumPy, matplotlib, statsmodels, sqlite3 (se ejecutan en el campus)",
     "description": "Si prefieres tu computador: pip install pandas numpy matplotlib statsmodels wooldridge openpyxl pyarrow. Para SQL sobre archivos: DuckDB."},
    {"id": f"{COURSE_ID}_r12", "type": "🛠️ Herramientas", "title": "Google Colab y Jupyter",
     "url": "https://colab.research.google.com/", "description": "Cuadernos en la nube, sin instalar nada."},
]

START = datetime(2027, 1, 20, 18, 0)   # miércoles


def _events():
    ev = []
    for i, m in enumerate(MODULES):
        ev.append({"id": f"{COURSE_ID}_evt_w{i + 1:02d}",
                   "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
                   "date": (START + timedelta(weeks=i)).isoformat(), "type": "Clase en Vivo"})
    for week, title in [(5, "Entrega Taller 1"), (6, "Parcial 1: Python, pandas y calidad de datos"), (8, "Entrega Taller 2"),
                        (11, "Entrega Taller 3"), (14, "Parcial 2: Análisis aplicado"), (16, "Entrega Proyecto integrador")]:
        ev.append({"id": f"{COURSE_ID}_dl_w{week:02d}", "title": title,
                   "date": (START + timedelta(weeks=week - 1, days=2, hours=5, minutes=59)).isoformat(), "type": "Fecha Límite"})
    for week in (5, 13):
        ev.append({"id": f"{COURSE_ID}_tut_w{week:02d}", "title": "Tutoría de repaso antes del parcial",
                   "date": (START + timedelta(weeks=week - 1, days=4)).isoformat(), "type": "Tutoría"})
    return ev


COURSE = {
    "course_id": COURSE_ID,
    "title": "Análisis de Datos",
    "description": DESCRIPTION.strip(),
    "category": "Análisis de Datos",
    "image_url": "https://placehold.co/600x400/34495e/ffffff?text=An%C3%A1lisis+de+Datos",
    "instructor": "J. Zamora",
    "course_order": 5,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
    # lecciones y eventos de demostración que existían antes de este curso
    "obsolete": {"lessons": ["ds_001_l01", "ds_001_l02", "ds_001_l03", "ds_001_l04"], "events": ["evt_001"]},
}
