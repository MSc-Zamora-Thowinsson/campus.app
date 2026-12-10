"""Curso completo de Visualización de Datos: básico, intermedio y avanzado (16 módulos)."""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import basico, intermedio_1, intermedio_2, avanzado
from .interactividad import META

MODULES = basico.MODULES + intermedio_1.MODULES + intermedio_2.MODULES + avanzado.MODULES

for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
**Del dato al gráfico que convence, con Python, R y Power BI.** Un curso de 16 semanas para profesionales y estudiantes de economía, administración, mercadeo, ingeniería, salud y ciencias sociales que necesitan explorar datos y comunicar resultados con gráficos honestos y claros. Los principios se apoyan en la investigación sobre percepción visual (Cleveland y McGill, Tufte, la Gestalt) y se aplican en tres herramientas: Python (matplotlib, seaborn, Altair), R (ggplot2) y Power BI.

**Nivel básico (Módulos 1–5) · Ver con método:** por qué visualizar (Anscombe y el Datasaurus), la percepción y los atributos preatentivos, cómo elegir el gráfico según la pregunta, el color con intención y accesibilidad, y matplotlib desde la anatomía de un gráfico hasta el makeover.

**Nivel intermedio (Módulos 6–11) · Cada pregunta, su gráfico:** distribuciones (histogramas, cajas, violines, ECDF y escalas logarítmicas), relaciones y sobreploteo, series de tiempo con la curva de Keeling, composición, cascadas y rankings, la gramática de los gráficos con seaborn y Altair, y ggplot2 con el tidyverse.

**Nivel avanzado (Módulos 12–16) · Comunicar y decidir:** Power BI con modelo y DAX para visualizar, mapas y datos geográficos de Colombia, storytelling con datos, diseño de tableros, y la ética de la visualización: engaños, incertidumbre, privacidad y un proyecto integrador.

Cada práctica trae el código en Python verificado en el campus y su equivalente en R o Power BI cuando aplica. Los casos usan datos reales y conocidos (el cuarteto de Anscombe, salarios y viviendas de Wooldridge, el CO₂ de Mauna Loa) y las ventas de Tienda Caribe, una cadena simulada de seis ciudades colombianas.
"""

ASSESSMENTS = [
    {"id": f"{COURSE_ID}_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 10,
     "description": "Un quiz autocalificable por módulo; se promedian los 16 resultados. Meta: 70% o más antes de avanzar."},
    {"id": f"{COURSE_ID}_ev02", "title": "Taller 1: Crítica y rediseño de gráficos", "type": "Taller", "week": "4", "weight": 10,
     "description": """**Módulos 1–4.**
1. Recoger tres gráficos publicados (prensa, informes, redes) con problemas de percepción, color o elección del tipo.
2. Explicar cada problema con los principios del curso (Cleveland y McGill, Gestalt, tinta de datos, accesibilidad).
3. Rediseñar los tres con los mismos datos y un título que diga la conclusión."""},
    {"id": f"{COURSE_ID}_ev03", "title": "Parcial 1: Principios y matplotlib", "type": "Examen", "week": "6", "weight": 15,
     "description": "Módulos 1 a 6: percepción, elección del gráfico, color, matplotlib y distribuciones. Incluye construir y corregir gráficos en Python."},
    {"id": f"{COURSE_ID}_ev04", "title": "Taller 2: Exploración visual de un conjunto de datos", "type": "Taller", "week": "9", "weight": 10,
     "description": """**Módulos 6–9.** Con un conjunto de datos abierto:
1. Diez gráficos exploratorios (distribuciones, relaciones, tiempo y composición) con una nota de lo que muestra cada uno.
2. Un hallazgo principal sustentado con dos gráficos explicativos.
3. Código reproducible en Python."""},
    {"id": f"{COURSE_ID}_ev05", "title": "Taller 3: El mismo informe en Python, R y Power BI", "type": "Taller", "week": "12", "weight": 10,
     "description": """**Módulos 10–12.**
1. Tres gráficos con la gramática de los gráficos en Altair o seaborn, y los mismos en ggplot2.
2. Un informe de una página en Power BI con medidas DAX, resalte por formato condicional y título dinámico.
3. Una comparación breve de las tres herramientas para ese caso."""},
    {"id": f"{COURSE_ID}_ev06", "title": "Parcial 2: Mapas, storytelling y ética", "type": "Examen", "week": "15", "weight": 15,
     "description": "Módulos 10 a 15: gramática de los gráficos, Power BI, mapas y normalización, narrativa con datos y diseño de tableros."},
    {"id": f"{COURSE_ID}_ev07", "title": "Proyecto integrador", "type": "Proyecto", "week": "16", "weight": 25,
     "description": "Historia visual y tablero según la lección 16.4 (pregunta y audiencia, exploración, 3 a 5 gráficos explicativos, mapa o incertidumbre, tablero en Power BI o Streamlit, revisión de accesibilidad y el gráfico principal en Python y en R). Presentación de 5 minutos."},
    {"id": f"{COURSE_ID}_ev08", "title": "Participación", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes en el foro (un gráfico engañoso encontrado por semana) y revisión cruzada del proyecto de un compañero."},
]

RESOURCES = [
    {"id": f"{COURSE_ID}_r01", "type": "📘 Textos guía", "title": "Wilke, C. O. (2019). Fundamentals of Data Visualization. O'Reilly",
     "url": "https://clauswilke.com/dataviz/", "description": "Texto principal: tipos de gráficos, color, proporciones y errores comunes. Versión en línea gratuita."},
    {"id": f"{COURSE_ID}_r02", "type": "📘 Textos guía", "title": "Knaflic, C. N. (2015). Storytelling with Data. Wiley",
     "description": "Módulos 2, 4, 5 y 14: eliminar el desorden, enfocar la atención y contar una historia."},
    {"id": f"{COURSE_ID}_r03", "type": "📘 Textos guía", "title": "Tufte, E. R. (2001). The Visual Display of Quantitative Information (2.ª ed.). Graphics Press",
     "description": "Módulos 1, 2, 8 y 16: tinta de datos, chartjunk, sparklines y el factor de mentira."},
    {"id": f"{COURSE_ID}_r04", "type": "📘 Textos guía", "title": "Healy, K. (2018). Data Visualization: A Practical Introduction. Princeton University Press",
     "url": "https://socviz.co/", "description": "Módulo 11: ggplot2 paso a paso. Versión en línea gratuita."},
    {"id": f"{COURSE_ID}_r05", "type": "📘 Textos guía", "title": "Wickham, H., Çetinkaya-Rundel, M. y Grolemund, G. (2023). R for Data Science (2.ª ed.)",
     "url": "https://r4ds.hadley.nz/", "description": "Módulo 11: tidyverse, dplyr, tidyr y ggplot2."},
    {"id": f"{COURSE_ID}_r06", "type": "📘 Textos guía", "title": "Few, S. (2006). Information Dashboard Design. O'Reilly",
     "description": "Módulo 15: diseño de tableros e indicadores; el bullet graph."},
    {"id": f"{COURSE_ID}_r07", "type": "📄 Artículos clásicos", "title": "Cleveland, W. S. y McGill, R. (1984). Graphical Perception. Journal of the American Statistical Association, 79(387), 531–554",
     "description": "Módulo 2: la jerarquía de precisión de las codificaciones visuales."},
    {"id": f"{COURSE_ID}_r08", "type": "📄 Artículos clásicos", "title": "Anscombe, F. J. (1973). Graphs in Statistical Analysis. The American Statistician, 27(1), 17–21",
     "description": "Módulo 1: el cuarteto."},
    {"id": f"{COURSE_ID}_r09", "type": "📄 Artículos clásicos", "title": "Matejka, J. y Fitzmaurice, G. (2017). Same Stats, Different Graphs. CHI 2017",
     "description": "Módulo 1: el Datasaurus Dozen."},
    {"id": f"{COURSE_ID}_r10", "type": "📄 Artículos clásicos", "title": "Segel, E. y Heer, J. (2010). Narrative Visualization: Telling Stories with Data. IEEE TVCG, 16(6)",
     "description": "Módulo 14: géneros y estructuras de la visualización narrativa."},
    {"id": f"{COURSE_ID}_r11", "type": "📄 Artículos clásicos", "title": "Wickham, H. (2010). A Layered Grammar of Graphics. Journal of Computational and Graphical Statistics, 19(1)",
     "description": "Módulos 10 y 11: la gramática de los gráficos en ggplot2."},
    {"id": f"{COURSE_ID}_r12", "type": "⚖️ Normativa", "title": "W3C — Web Content Accessibility Guidelines (WCAG) 2.1 y Ley 1581 de 2012",
     "url": "https://www.w3.org/TR/WCAG21/", "description": "Módulos 4 y 16: contraste y accesibilidad; protección de datos personales al publicar gráficos y mapas."},
    {"id": f"{COURSE_ID}_r13", "type": "🛠️ Herramientas", "title": "Python (matplotlib, seaborn, Altair, geopandas), R y RStudio (ggplot2, sf) y Power BI Desktop",
     "description": "Todas gratuitas para uso individual. Power BI Desktop requiere Windows; compartir informes en el servicio requiere licencia."},
    {"id": f"{COURSE_ID}_r14", "type": "🛠️ Herramientas", "title": "From Data to Viz y ColorBrewer",
     "url": "https://www.data-to-viz.com/", "description": "Módulos 3 y 4: árbol de decisión de gráficos y paletas probadas (colorbrewer2.org)."},
]

START = datetime(2027, 1, 23, 9, 0)   # sábado


def _events():
    ev = []
    for i, m in enumerate(MODULES):
        ev.append({"id": f"{COURSE_ID}_evt_w{i + 1:02d}",
                   "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
                   "date": (START + timedelta(weeks=i)).isoformat(), "type": "Clase en Vivo"})
    for week, title in [(4, "Entrega Taller 1"), (6, "Parcial 1: Principios y matplotlib"), (9, "Entrega Taller 2"),
                        (12, "Entrega Taller 3"), (15, "Parcial 2: Mapas, storytelling y ética"), (16, "Entrega Proyecto integrador")]:
        ev.append({"id": f"{COURSE_ID}_dl_w{week:02d}", "title": title,
                   "date": (START + timedelta(weeks=week - 1, days=2, hours=14, minutes=59)).isoformat(), "type": "Fecha Límite"})
    for week in (5, 14):
        ev.append({"id": f"{COURSE_ID}_tut_w{week:02d}", "title": "Tutoría de repaso antes del parcial",
                   "date": (START + timedelta(weeks=week - 1, days=3, hours=9)).isoformat(), "type": "Tutoría"})
    return ev


COURSE = {
    "course_id": COURSE_ID,
    "title": "Visualización de Datos",
    "description": DESCRIPTION.strip(),
    "category": "Visualización",
    "image_url": f"images/cursos/{COURSE_ID}.png",
    "instructor": "J. Zamora",
    "course_order": 10,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
}
