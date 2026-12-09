"""Curso completo de Econometría: básico, intermedio y avanzado (16 módulos)."""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
from .interactividad import META

MODULES = basico.MODULES + intermedio_1.MODULES + intermedio_2.MODULES + avanzado_1.MODULES + avanzado_2.MODULES

for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
Curso de 16 semanas que va **de lo básico a lo avanzado** en econometría aplicada, con prácticas en Python sobre las bases de datos del texto de Wooldridge y aplicaciones a Colombia.

**Nivel básico (Módulos 1–5):** qué es la econometría y la causalidad, repaso de probabilidad e inferencia, regresión simple y múltiple, pruebas t y F.

**Nivel intermedio (Módulos 6–11):** propiedades asintóticas y forma funcional, variables binarias, heterocedasticidad, especificación y problemas de datos, series de tiempo con autocorrelación y variables instrumentales.

**Nivel avanzado (Módulos 12–16):** datos de panel, máxima verosimilitud y logit/probit, inferencia causal (diferencias en diferencias, regresión discontinua, emparejamiento, control sintético), raíces unitarias, cointegración, VAR y GARCH, regresión cuantílica y machine learning para inferencia causal.

Cada lección incluye figuras que se construyen paso a paso, laboratorios de simulación, preguntas de comprobación y retos con respuesta verificable.
"""

ASSESSMENTS = [
    {"id": "ecom_001_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 10,
     "description": "Un quiz autocalificable por módulo; se promedian los 16 resultados. Meta: 70% o más antes de avanzar."},
    {"id": "ecom_001_ev02", "title": "Taller 1: Regresión simple y múltiple", "type": "Taller", "week": "4", "weight": 10,
     "description": """**Módulos 1–4.** Con microdatos de la GEIH (DANE) de un mes reciente:
1. Construye la variable de ingreso laboral por hora y los años de educación.
2. Estima la ecuación de Mincer simple y con experiencia.
3. Discute la dirección probable del sesgo por habilidad omitida.
Entrega: notebook reproducible y un informe de 3 páginas."""},
    {"id": "ecom_001_ev03", "title": "Parcial 1: Nivel básico", "type": "Examen", "week": "6", "weight": 15,
     "description": "Módulos 1 a 5: derivaciones de MCO, interpretación de coeficientes, sesgo por variable omitida, pruebas t y F, intervalos. Incluye salidas de software para interpretar."},
    {"id": "ecom_001_ev04", "title": "Taller 2: Diagnóstico del modelo", "type": "Taller", "week": "9", "weight": 10,
     "description": """**Módulos 6–9.** Con la misma base del Taller 1:
1. Agrega variables binarias (sexo, zona, formalidad) e interacciones.
2. Prueba heterocedasticidad (Breusch-Pagan, White) y reporta errores robustos.
3. Aplica la prueba RESET y analiza observaciones influyentes."""},
    {"id": "ecom_001_ev05", "title": "Taller 3: Series de tiempo y variables instrumentales", "type": "Taller", "week": "11", "weight": 10,
     "description": """**Módulos 10–11.**
1. Con series del Banco de la República, estima la relación entre la tasa de política y la tasa de colocación; diagnostica autocorrelación y reporta errores Newey-West.
2. Replica un estudio de variables instrumentales (por ejemplo, Card, 1995, con la base `card`), discute la validez del instrumento y la fortaleza de la primera etapa."""},
    {"id": "ecom_001_ev06", "title": "Parcial 2: Niveles intermedio y avanzado", "type": "Examen", "week": "15", "weight": 15,
     "description": "Módulos 6 a 15: heterocedasticidad, especificación, series de tiempo, VI, panel, logit/probit, diseños causales y raíces unitarias."},
    {"id": "ecom_001_ev07", "title": "Proyecto final: estudio empírico con datos colombianos", "type": "Proyecto", "week": "16", "weight": 25,
     "description": "Artículo de 12 a 18 páginas con código reproducible, siguiendo la guía y la rúbrica de la lección 16.4. Incluye sustentación de 15 minutos."},
    {"id": "ecom_001_ev08", "title": "Participación y replicaciones cortas", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes en el foro y en las clases en vivo, y la presentación de al menos una replicación corta de un ejemplo del libro de texto."},
]

RESOURCES = [
    {"id": "ecom_001_r01", "type": "📘 Textos guía", "title": "Wooldridge, J. M. — Introducción a la econometría (Introductory Econometrics: A Modern Approach)",
     "description": "Texto principal del curso. Las prácticas usan sus bases de datos (paquete `wooldridge` de Python)."},
    {"id": "ecom_001_r02", "type": "📘 Textos guía", "title": "Gujarati, D. y Porter, D. — Econometría",
     "description": "Referencia clásica en español para los niveles básico e intermedio."},
    {"id": "ecom_001_r03", "type": "📘 Textos guía", "title": "Stock, J. y Watson, M. — Introducción a la econometría",
     "description": "Énfasis en causalidad, variables instrumentales y series de tiempo."},
    {"id": "ecom_001_r04", "type": "📘 Textos guía", "title": "Wooldridge, J. M. — Econometric Analysis of Cross Section and Panel Data",
     "description": "Nivel avanzado y posgrado: panel, máxima verosimilitud, modelos no lineales."},
    {"id": "ecom_001_r05", "type": "📘 Textos guía", "title": "Angrist, J. y Pischke, J.-S. — Mostly Harmless Econometrics / Mastering 'Metrics",
     "description": "Inferencia causal aplicada: experimentos, VI, DD y RD."},
    {"id": "ecom_001_r06", "type": "📘 Textos guía", "title": "Hamilton, J. — Time Series Analysis / Enders, W. — Applied Econometric Time Series",
     "description": "Series de tiempo avanzadas: raíces unitarias, cointegración, VAR, GARCH."},
    {"id": "ecom_001_r07", "type": "🆓 Libros abiertos (gratuitos)", "title": "Cunningham, S. — Causal Inference: The Mixtape",
     "url": "https://mixtape.scunning.com/",
     "description": "Libro abierto sobre inferencia causal con código en R, Python y Stata."},
    {"id": "ecom_001_r08", "type": "🆓 Libros abiertos (gratuitos)", "title": "Huntington-Klein, N. — The Effect",
     "url": "https://theeffectbook.net/",
     "description": "Diseño de investigación y causalidad, con ejemplos aplicados."},
    {"id": "ecom_001_r09", "type": "🆓 Libros abiertos (gratuitos)", "title": "Heiss, F. y Brunner, D. — Using Python for Introductory Econometrics",
     "url": "http://www.upfie.net/",
     "description": "Replica en Python los ejemplos del libro de Wooldridge."},
    {"id": "ecom_001_r10", "type": "📊 Fuentes de datos", "title": "DANE — Microdatos (GEIH, ECV, Censo)",
     "url": "https://microdatos.dane.gov.co",
     "description": "Microdatos de encuestas de hogares de Colombia para los talleres y el proyecto."},
    {"id": "ecom_001_r11", "type": "📊 Fuentes de datos", "title": "Banco de la República — Estadísticas",
     "url": "https://www.banrep.gov.co/es",
     "description": "Series de tasas, inflación, agregados monetarios y tipo de cambio."},
    {"id": "ecom_001_r12", "type": "📊 Fuentes de datos", "title": "FRED — Federal Reserve Bank of St. Louis",
     "url": "https://fred.stlouisfed.org",
     "description": "Series macroeconómicas internacionales para ejercicios de series de tiempo."},
    {"id": "ecom_001_r13", "type": "📄 Artículos clásicos", "title": "White, H. (1980). A Heteroskedasticity-Consistent Covariance Matrix Estimator. Econometrica",
     "description": "Módulo 8."},
    {"id": "ecom_001_r14", "type": "📄 Artículos clásicos", "title": "Hausman, J. (1978). Specification Tests in Econometrics. Econometrica",
     "description": "Módulos 11 y 12."},
    {"id": "ecom_001_r15", "type": "📄 Artículos clásicos", "title": "Heckman, J. (1979). Sample Selection Bias as a Specification Error. Econometrica",
     "description": "Módulo 13."},
    {"id": "ecom_001_r16", "type": "📄 Artículos clásicos", "title": "Engle, R. y Granger, C. (1987). Co-integration and Error Correction. Econometrica",
     "description": "Módulo 15."},
    {"id": "ecom_001_r17", "type": "📄 Artículos clásicos", "title": "Card, D. (1995). Using Geographic Variation in College Proximity to Estimate the Return to Schooling",
     "description": "Módulo 11 (base `card`)."},
    {"id": "ecom_001_r18", "type": "📄 Artículos clásicos", "title": "Imbens, G. y Angrist, J. (1994). Identification and Estimation of Local Average Treatment Effects. Econometrica",
     "description": "Módulo 11."},
    {"id": "ecom_001_r19", "type": "📄 Artículos clásicos", "title": "Lee, D. y Lemieux, T. (2010). Regression Discontinuity Designs in Economics. Journal of Economic Literature",
     "description": "Módulo 14."},
    {"id": "ecom_001_r20", "type": "📄 Artículos clásicos", "title": "Chernozhukov, V. et al. (2018). Double/Debiased Machine Learning for Treatment and Structural Parameters. Econometrics Journal",
     "description": "Módulo 16."},
    {"id": "ecom_001_r21", "type": "🛠️ Herramientas", "title": "Python: wooldridge, statsmodels, linearmodels, scikit-learn",
     "description": "Instalación: pip install wooldridge statsmodels linearmodels scikit-learn"},
    {"id": "ecom_001_r22", "type": "🛠️ Herramientas", "title": "R (fixest, AER, rdrobust) y Stata",
     "description": "Alternativas para replicar los ejercicios y para el proyecto final."},
]

START = datetime(2027, 1, 21, 18, 0)   # jueves


def _events():
    ev = []
    for i, m in enumerate(MODULES):
        ev.append({"id": f"{COURSE_ID}_evt_w{i + 1:02d}",
                   "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
                   "date": (START + timedelta(weeks=i)).isoformat(), "type": "Clase en Vivo"})
    for week, title in [(4, "Entrega Taller 1"), (6, "Parcial 1: Nivel básico"), (9, "Entrega Taller 2"),
                        (11, "Entrega Taller 3"), (15, "Parcial 2: Niveles intermedio y avanzado"),
                        (16, "Entrega Proyecto final")]:
        ev.append({"id": f"{COURSE_ID}_dl_w{week:02d}", "title": title,
                   "date": (START + timedelta(weeks=week - 1, days=3, hours=5, minutes=59)).isoformat(), "type": "Fecha Límite"})
    for week in (5, 14):
        ev.append({"id": f"{COURSE_ID}_tut_w{week:02d}", "title": "Tutoría de repaso antes del parcial",
                   "date": (START + timedelta(weeks=week - 1, days=1)).isoformat(), "type": "Tutoría"})
    return ev


COURSE = {
    "course_id": COURSE_ID,
    "title": "Econometría",
    "description": DESCRIPTION.strip(),
    "category": "Econometría",
    "image_url": "https://placehold.co/600x400/3498db/ffffff?text=Econometria",
    "instructor": "J. Zamora",
    "course_order": 3,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
}
