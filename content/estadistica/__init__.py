"""Curso completo de Estadística Aplicada: básico, intermedio y avanzado (16 módulos)."""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
from .interactividad import META

MODULES = basico.MODULES + intermedio_1.MODULES + intermedio_2.MODULES + avanzado_1.MODULES + avanzado_2.MODULES

for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
Curso de 16 semanas que recorre la estadística **de lo básico a lo avanzado**: estadística descriptiva, probabilidad, muestreo e inferencia, con datos reales y aplicaciones a Colombia.

**Nivel básico (Módulos 1–5) · Estadística descriptiva:** datos y escalas de medición, tablas de frecuencia y gráficas, medidas de tendencia central, de posición, de dispersión y de forma, y análisis de dos variables (tablas de contingencia, covarianza y correlación).

**Nivel intermedio (Módulos 6–11) · Probabilidad e inferencia:** fundamentos de probabilidad y teorema de Bayes, variables aleatorias discretas y continuas (binomial, Poisson, normal, t, χ² y F), diseños de muestreo y distribuciones muestrales, teorema del límite central, estimación por intervalos, tamaño de muestra y pruebas de hipótesis.

**Nivel avanzado (Módulos 12–16) · Inferencia aplicada y muestreo de encuestas:** comparación de dos poblaciones y pruebas no paramétricas, χ² y ANOVA, regresión lineal con inferencia y diagnóstico, diseño de encuestas (estratificado, por conglomerados, efecto de diseño y factores de expansión), bootstrap, comparaciones múltiples e inferencia bayesiana.

Cada lección incluye figuras que se construyen paso a paso, laboratorios de simulación, preguntas de comprobación y prácticas en Python que se ejecutan en el propio campus, con retos de respuesta verificable.
"""

ASSESSMENTS = [
    {"id": f"{COURSE_ID}_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 10,
     "description": "Un quiz autocalificable por módulo; se promedian los 16 resultados. Meta: 70% o más antes de avanzar."},
    {"id": f"{COURSE_ID}_ev02", "title": "Taller 1: Análisis descriptivo", "type": "Taller", "week": "5", "weight": 10,
     "description": """**Módulos 1–5.** Con una base de datos abierta de Colombia (por ejemplo, resultados Saber 11 de un departamento):
1. Clasifica las variables y construye tablas de frecuencia.
2. Calcula medidas de centro, posición, dispersión y forma; identifica atípicos.
3. Analiza la relación entre dos variables con tablas de contingencia y correlación.
Entrega: informe de 4 páginas con gráficas honestas y código."""},
    {"id": f"{COURSE_ID}_ev03", "title": "Parcial 1: Estadística descriptiva y probabilidad", "type": "Examen", "week": "8", "weight": 15,
     "description": "Módulos 1 a 8: medidas descriptivas, interpretación de gráficas, probabilidad, Bayes, distribuciones binomial, Poisson y normal."},
    {"id": f"{COURSE_ID}_ev04", "title": "Taller 2: Muestreo e intervalos de confianza", "type": "Taller", "week": "10", "weight": 10,
     "description": """**Módulos 9–10.**
1. Diseña la muestra de una encuesta (población, marco, tipo de muestreo, tamaño con no respuesta).
2. Con microdatos de la GEIH, estima proporciones y medias ponderadas por el factor de expansión, con sus intervalos de confianza.
3. Compara con lo que habría resultado sin ponderar."""},
    {"id": f"{COURSE_ID}_ev05", "title": "Taller 3: Pruebas de hipótesis, χ² y ANOVA", "type": "Taller", "week": "13", "weight": 10,
     "description": """**Módulos 11–13.** Con una misma base de datos:
1. Plantea y resuelve una prueba para una media y otra para una proporción.
2. Compara dos grupos (Welch y Mann-Whitney) y tres o más grupos (ANOVA, Tukey, Kruskal-Wallis).
3. Prueba la independencia de dos variables categóricas y reporta la V de Cramér.
En todos los casos reporta tamaños de efecto e intervalos, no solo valores p."""},
    {"id": f"{COURSE_ID}_ev06", "title": "Parcial 2: Inferencia, regresión y muestreo", "type": "Examen", "week": "15", "weight": 15,
     "description": "Módulos 9 a 15: distribuciones muestrales, intervalos, pruebas, comparación de poblaciones, χ², ANOVA, regresión y diseño de encuestas. Incluye salidas de software para interpretar."},
    {"id": f"{COURSE_ID}_ev07", "title": "Proyecto integrador", "type": "Proyecto", "week": "16", "weight": 25,
     "description": "Estudio estadístico completo con datos reales de Colombia, siguiendo la guía y la rúbrica de la lección 16.4. Incluye sustentación de 15 minutos."},
    {"id": f"{COURSE_ID}_ev08", "title": "Participación", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes en el foro y en las clases en vivo; presentación de al menos un ejemplo de gráfica o cifra engañosa encontrada en medios."},
]

RESOURCES = [
    {"id": f"{COURSE_ID}_r01", "type": "📘 Textos guía", "title": "Anderson, Sweeney, Williams et al. — Estadística para negocios y economía",
     "description": "Texto principal para los niveles básico e intermedio, con muchos ejercicios aplicados."},
    {"id": f"{COURSE_ID}_r02", "type": "📘 Textos guía", "title": "Walpole, Myers, Myers y Ye — Probabilidad y estadística para ingeniería y ciencias",
     "description": "Probabilidad, distribuciones e inferencia con un enfoque más formal."},
    {"id": f"{COURSE_ID}_r03", "type": "📘 Textos guía", "title": "Montgomery, D. y Runger, G. — Probabilidad y estadística aplicadas a la ingeniería",
     "description": "Pruebas de hipótesis, ANOVA y diseño de experimentos."},
    {"id": f"{COURSE_ID}_r04", "type": "📘 Textos guía", "title": "Lohr, S. — Sampling: Design and Analysis / Cochran, W. — Técnicas de muestreo",
     "description": "Referencia para el Módulo 15: diseños muestrales, estimadores y efecto de diseño."},
    {"id": f"{COURSE_ID}_r05", "type": "📘 Textos guía", "title": "Efron, B. y Tibshirani, R. — An Introduction to the Bootstrap",
     "description": "Módulo 16: métodos de remuestreo."},
    {"id": f"{COURSE_ID}_r06", "type": "📘 Textos guía", "title": "Gelman, A. et al. — Bayesian Data Analysis",
     "description": "Módulo 16 y estudios posteriores: inferencia bayesiana."},
    {"id": f"{COURSE_ID}_r07", "type": "🆓 Libros abiertos (gratuitos)", "title": "Diez, Çetinkaya-Rundel y Barr — OpenIntro Statistics",
     "url": "https://www.openintro.org/book/os/",
     "description": "Libro abierto que cubre casi todo el curso, con datos y ejercicios."},
    {"id": f"{COURSE_ID}_r08", "type": "🆓 Libros abiertos (gratuitos)", "title": "Çetinkaya-Rundel y Hardin — Introduction to Modern Statistics",
     "url": "https://openintro-ims.netlify.app/",
     "description": "Enfoque moderno con simulación, bootstrap y permutaciones."},
    {"id": f"{COURSE_ID}_r09", "type": "📊 Fuentes de datos", "title": "DANE — Microdatos (GEIH, ECV, ENPH)",
     "url": "https://microdatos.dane.gov.co",
     "description": "Encuestas de hogares con diseño muestral complejo y factores de expansión."},
    {"id": f"{COURSE_ID}_r10", "type": "📊 Fuentes de datos", "title": "Datos Abiertos Colombia",
     "url": "https://www.datos.gov.co",
     "description": "Bases públicas de salud, educación, seguridad y contratación para los talleres y el proyecto."},
    {"id": f"{COURSE_ID}_r11", "type": "📊 Fuentes de datos", "title": "ICFES — Resultados de las pruebas Saber",
     "url": "https://www.icfes.gov.co",
     "description": "Microdatos de Saber 11 y Saber Pro."},
    {"id": f"{COURSE_ID}_r12", "type": "📄 Artículos clásicos", "title": "Wasserstein, R. y Lazar, N. (2016). The ASA Statement on p-Values. The American Statistician",
     "description": "Módulo 11: qué es y qué no es un valor p."},
    {"id": f"{COURSE_ID}_r13", "type": "📄 Artículos clásicos", "title": "Brown, Cai y DasGupta (2001). Interval Estimation for a Binomial Proportion. Statistical Science",
     "description": "Módulo 10: por qué el intervalo de Wald falla y qué usar en su lugar."},
    {"id": f"{COURSE_ID}_r14", "type": "📄 Artículos clásicos", "title": "Benjamini, Y. y Hochberg, Y. (1995). Controlling the False Discovery Rate. JRSS B",
     "description": "Módulo 16: comparaciones múltiples."},
    {"id": f"{COURSE_ID}_r15", "type": "📄 Artículos clásicos", "title": "Efron, B. (1979). Bootstrap Methods: Another Look at the Jackknife. Annals of Statistics",
     "description": "Módulo 16."},
    {"id": f"{COURSE_ID}_r16", "type": "📄 Artículos clásicos", "title": "Gigerenzer, G. y Hoffrage, U. (1995). How to Improve Bayesian Reasoning Without Instruction. Psychological Review",
     "description": "Módulo 6: frecuencias naturales."},
    {"id": f"{COURSE_ID}_r17", "type": "🛠️ Herramientas", "title": "Python: pandas, scipy, statsmodels (se ejecutan en el campus)",
     "description": "Si prefieres tu computador: pip install wooldridge pandas scipy statsmodels matplotlib"},
    {"id": f"{COURSE_ID}_r18", "type": "🛠️ Herramientas", "title": "R (paquete survey), Excel y Power BI",
     "description": "Alternativas para los talleres. En R, survey permite declarar el diseño muestral de las encuestas del DANE."},
]

START = datetime(2027, 1, 20, 18, 0)   # miércoles


def _events():
    ev = []
    for i, m in enumerate(MODULES):
        ev.append({"id": f"{COURSE_ID}_evt_w{i + 1:02d}",
                   "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
                   "date": (START + timedelta(weeks=i)).isoformat(), "type": "Clase en Vivo"})
    for week, title in [(5, "Entrega Taller 1"), (8, "Parcial 1: Descriptiva y probabilidad"), (10, "Entrega Taller 2"),
                        (13, "Entrega Taller 3"), (15, "Parcial 2: Inferencia, regresión y muestreo"), (16, "Entrega Proyecto integrador")]:
        ev.append({"id": f"{COURSE_ID}_dl_w{week:02d}", "title": title,
                   "date": (START + timedelta(weeks=week - 1, days=3, hours=5, minutes=59)).isoformat(), "type": "Fecha Límite"})
    for week in (7, 14):
        ev.append({"id": f"{COURSE_ID}_tut_w{week:02d}", "title": "Tutoría de repaso antes del parcial",
                   "date": (START + timedelta(weeks=week - 1, days=1)).isoformat(), "type": "Tutoría"})
    return ev


COURSE = {
    "course_id": COURSE_ID,
    "title": "Estadística Aplicada",
    "description": DESCRIPTION.strip(),
    "category": "Estadística",
    "image_url": "https://placehold.co/600x400/1abc9c/ffffff?text=Estadistica+Aplicada",
    "instructor": "J. Zamora",
    "course_order": 1,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
}
