"""Curso completo de Bioestadística: del diseño del estudio al metaanálisis (16 módulos)."""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
from .interactividad import META

MODULES = basico.MODULES + intermedio_1.MODULES + intermedio_2.MODULES + avanzado_1.MODULES + avanzado_2.MODULES

for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
**Estadística para investigar y decidir en salud.** Un curso de 16 semanas para profesionales de medicina, enfermería, odontología, salud pública, nutrición, bacteriología, fisioterapia, psicología y seguridad y salud en el trabajo. Parte de cero y llega a los métodos que aparecen en los artículos clínicos y en las guías de práctica.

**Nivel básico (Módulos 1–5) · Diseño y medición en salud:** tipos de estudio y pirámide de evidencia, ética y protección de datos en Colombia, datos clínicos y Tabla 1, prevalencia, incidencia, tasas y estandarización, medidas de asociación e impacto (RR, OR, NNT, fracción atribuible) y evaluación de pruebas diagnósticas (sensibilidad, valores predictivos, curvas ROC, concordancia).

**Nivel intermedio (Módulos 6–11) · Inferencia y modelos:** intervalos y pruebas con criterio clínico, no inferioridad y tamaño de muestra, elección de la prueba estadística, confusión, paradoja de Simpson y Mantel-Haenszel, diagramas causales, y regresión lineal, logística y de Poisson para desenlaces en salud.

**Nivel avanzado (Módulos 12–16) · Supervivencia, ensayos y síntesis de evidencia:** Kaplan-Meier, log-rank y regresión de Cox, riesgos competitivos, diseño y análisis de ensayos clínicos con CONSORT 2025, revisiones sistemáticas, metaanálisis y GRADE, datos faltantes, puntaje de propensión, modelos mixtos y un proyecto integrador.

Cada lección trae figuras paso a paso, laboratorios interactivos y prácticas en Python con datos reales de nacimientos, cáncer de pulmón, cáncer de mama y trasplante cardíaco, que se ejecutan en el campus.
"""

ASSESSMENTS = [
    {"id": f"{COURSE_ID}_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 10,
     "description": "Un quiz autocalificable por módulo; se promedian los 16 resultados. Meta: 70% o más antes de avanzar."},
    {"id": f"{COURSE_ID}_ev02", "title": "Taller 1: Lectura crítica de un estudio", "type": "Taller", "week": "4", "weight": 10,
     "description": """**Módulos 1–4.** Con un artículo original de tu área:
1. Identifica el diseño, la población, la exposición y el desenlace.
2. Reconstruye la tabla 2 × 2 o la tabla de tasas y recalcula las medidas de asociación con su IC.
3. Discute sesgos, confusión y la categoría de riesgo ético del estudio según la Resolución 8430 de 1993.
Entrega: informe de 4 páginas."""},
    {"id": f"{COURSE_ID}_ev03", "title": "Parcial 1: Diseño, medidas y pruebas diagnósticas", "type": "Examen", "week": "6", "weight": 15,
     "description": "Módulos 1 a 6: diseños, medidas de frecuencia y asociación, estandarización, pruebas diagnósticas, intervalos y tamaño de muestra. Incluye cálculos a mano."},
    {"id": f"{COURSE_ID}_ev04", "title": "Taller 2: Comparar grupos y controlar la confusión", "type": "Taller", "week": "8", "weight": 10,
     "description": """**Módulos 6–8.** Con una base de datos de salud:
1. Elige y aplica las pruebas adecuadas para un desenlace continuo, uno ordinal y uno binario.
2. Dibuja el DAG de la pregunta principal y justifica qué variables ajustar.
3. Compara la medida cruda con la de Mantel-Haenszel y discute si hay confusión o modificación de efecto."""},
    {"id": f"{COURSE_ID}_ev05", "title": "Taller 3: Modelos de regresión en salud", "type": "Taller", "week": "11", "weight": 10,
     "description": """**Módulos 9–11.**
1. Ajusta un modelo lineal y uno logístico para preguntas de tu área, con medidas de efecto ajustadas e IC.
2. Evalúa supuestos, discriminación y calibración.
3. Estima una razón de tasas con offset y revisa la sobredispersión."""},
    {"id": f"{COURSE_ID}_ev06", "title": "Parcial 2: Modelos, supervivencia y ensayos clínicos", "type": "Examen", "week": "14", "weight": 15,
     "description": "Módulos 7 a 14: elección de pruebas, confusión, regresión lineal, logística y de Poisson, Kaplan-Meier, log-rank, Cox y análisis de ensayos clínicos."},
    {"id": f"{COURSE_ID}_ev07", "title": "Proyecto integrador", "type": "Proyecto", "week": "16", "weight": 25,
     "description": "Análisis completo de un estudio en salud con datos reales o públicos, reportado con la guía correspondiente (STROBE, CONSORT o STARD), según la lección 16.4. Incluye sustentación de 15 minutos."},
    {"id": f"{COURSE_ID}_ev08", "title": "Participación", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes en el foro y en las clases en vivo; presentación de un club de revistas con un artículo de tu área."},
]

RESOURCES = [
    {"id": f"{COURSE_ID}_r01", "type": "📘 Textos guía", "title": "Altman, D. G. — Practical Statistics for Medical Research",
     "description": "Texto clásico de bioestadística aplicada a la investigación clínica."},
    {"id": f"{COURSE_ID}_r02", "type": "📘 Textos guía", "title": "Rothman, K., Lash, T. y Greenland, S. — Modern Epidemiology",
     "description": "Módulos 1, 3, 4 y 8: diseños, medidas de frecuencia y asociación, sesgo y confusión."},
    {"id": f"{COURSE_ID}_r03", "type": "📘 Textos guía", "title": "Kirkwood, B. y Sterne, J. — Essential Medical Statistics",
     "description": "Inferencia, regresión, supervivencia y metaanálisis con ejemplos en salud."},
    {"id": f"{COURSE_ID}_r04", "type": "📘 Textos guía", "title": "Hernán, M. y Robins, J. — Causal Inference: What If",
     "url": "https://miguelhernan.org/whatifbook", "description": "Módulos 8 y 16: DAG, confusión, puntaje de propensión y emulación de ensayos. Gratuito."},
    {"id": f"{COURSE_ID}_r05", "type": "📘 Textos guía", "title": "Harrell, F. — Regression Modeling Strategies",
     "description": "Módulos 9, 10 y 13: modelado, splines, validación y calibración."},
    {"id": f"{COURSE_ID}_r06", "type": "📘 Textos guía", "title": "Higgins, J. et al. — Cochrane Handbook for Systematic Reviews of Interventions",
     "url": "https://training.cochrane.org/handbook", "description": "Módulo 15: revisiones sistemáticas y metaanálisis."},
    {"id": f"{COURSE_ID}_r07", "type": "📄 Guías de reporte", "title": "CONSORT 2025 (Hopewell et al., 2025)",
     "url": "https://www.equator-network.org/reporting-guidelines/consort/", "description": "Módulo 14: lista de 30 ítems y diagrama de flujo para ensayos aleatorizados."},
    {"id": f"{COURSE_ID}_r08", "type": "📄 Guías de reporte", "title": "STROBE, STARD, PRISMA 2020 y TRIPOD+AI (red EQUATOR)",
     "url": "https://www.equator-network.org/", "description": "Estudios observacionales, pruebas diagnósticas, revisiones sistemáticas y modelos de predicción."},
    {"id": f"{COURSE_ID}_r09", "type": "📄 Artículos clásicos", "title": "Bland, J. M. y Altman, D. G. (1986). Statistical methods for assessing agreement between two methods of clinical measurement. The Lancet",
     "description": "Módulo 5."},
    {"id": f"{COURSE_ID}_r10", "type": "📄 Artículos clásicos", "title": "Mantel y Haenszel (1959); Kaplan y Meier (1958); Cox (1972); DerSimonian y Laird (1986)",
     "description": "Módulos 8, 12, 13 y 15."},
    {"id": f"{COURSE_ID}_r11", "type": "📄 Artículos clásicos", "title": "Wasserstein, R. y Lazar, N. (2016). The ASA Statement on p-Values",
     "description": "Módulo 6: lo que el valor p dice y lo que no."},
    {"id": f"{COURSE_ID}_r12", "type": "⚖️ Normativa", "title": "Resolución 8430 de 1993 (Ministerio de Salud)",
     "description": "Normas científicas, técnicas y administrativas para la investigación en salud en Colombia. Vigente; hay un proyecto de actualización en consulta que aún no ha sido expedido."},
    {"id": f"{COURSE_ID}_r13", "type": "⚖️ Normativa", "title": "Resolución 2378 de 2008: Buenas Prácticas Clínicas",
     "description": "Requisitos para las instituciones que realizan investigación con medicamentos en seres humanos."},
    {"id": f"{COURSE_ID}_r14", "type": "⚖️ Normativa", "title": "Ley 1581 de 2012: protección de datos personales",
     "description": "Los datos de salud son datos sensibles: requieren autorización expresa y medidas reforzadas."},
    {"id": f"{COURSE_ID}_r15", "type": "⚖️ Normativa", "title": "Declaración de Helsinki (AMM, revisión de 2024) y pautas CIOMS (2016)",
     "description": "Principios éticos internacionales para la investigación con seres humanos."},
    {"id": f"{COURSE_ID}_r16", "type": "📊 Datos abiertos", "title": "SIVIGILA (INS), estadísticas vitales (DANE), ENDS, ENSIN y datos.gov.co",
     "description": "Fuentes colombianas para el proyecto integrador."},
    {"id": f"{COURSE_ID}_r17", "type": "🛠️ Herramientas", "title": "Python: statsmodels, scipy, scikit-learn y wooldridge (se ejecutan en el campus)",
     "description": "Si prefieres tu computador: pip install numpy pandas scipy statsmodels scikit-learn matplotlib wooldridge. Para supervivencia avanzada: lifelines."},
]

START = datetime(2027, 1, 22, 18, 0)   # viernes


def _events():
    ev = []
    for i, m in enumerate(MODULES):
        ev.append({"id": f"{COURSE_ID}_evt_w{i + 1:02d}",
                   "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
                   "date": (START + timedelta(weeks=i)).isoformat(), "type": "Clase en Vivo"})
    for week, title in [(4, "Entrega Taller 1"), (6, "Parcial 1: Diseño, medidas y pruebas diagnósticas"), (8, "Entrega Taller 2"),
                        (11, "Entrega Taller 3"), (14, "Parcial 2: Modelos, supervivencia y ensayos"), (16, "Entrega Proyecto integrador")]:
        ev.append({"id": f"{COURSE_ID}_dl_w{week:02d}", "title": title,
                   "date": (START + timedelta(weeks=week - 1, days=2, hours=5, minutes=59)).isoformat(), "type": "Fecha Límite"})
    for week in (5, 13):
        ev.append({"id": f"{COURSE_ID}_tut_w{week:02d}", "title": "Tutoría de repaso antes del parcial",
                   "date": (START + timedelta(weeks=week - 1, days=4)).isoformat(), "type": "Tutoría"})
    return ev


COURSE = {
    "course_id": COURSE_ID,
    "title": "Bioestadística",
    "description": DESCRIPTION.strip(),
    "category": "Estadística",
    "image_url": "https://placehold.co/600x400/0d9488/ffffff?text=Bioestad%C3%ADstica",
    "instructor": "J. Zamora",
    "course_order": 4,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
}
