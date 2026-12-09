"""Curso completo de Economía (Microeconomía y Macroeconomía).

Estructura: 16 módulos, uno por semana. Cada módulo tiene lecturas,
una práctica resuelta en Python y un quiz calificable.
"""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import micro_1, micro_2, macro_1, macro_2
from .interactividad import META

MODULES = micro_1.MODULES + micro_2.MODULES + macro_1.MODULES + macro_2.MODULES

# Adjunta la capa pedagógica (pregunta detonante, comprobación, laboratorio, retos)
for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
Curso de 16 semanas que recorre los **principios de la Microeconomía y la Macroeconomía** con enfoque aplicado a Colombia.

**Parte I – Microeconomía (Módulos 1–8):** fundamentos, oferta y demanda, elasticidades, teoría del consumidor, producción y costos, estructuras de mercado y teoría de juegos, mercados de factores y distribución, equilibrio general y fallas de mercado.

**Parte II – Macroeconomía (Módulos 9–16):** cuentas nacionales e indicadores, crecimiento económico, sistema financiero, dinero e inflación, fluctuaciones (IS-LM, DA-OA), política monetaria y fiscal, economía abierta y un proyecto integrador de coyuntura colombiana.

Cada módulo incluye lecturas, una práctica resuelta en Python y un quiz autocalificable.
"""

# --- Plan de evaluación (suma 100%) ---
ASSESSMENTS = [
    {"id": "econ_001_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 15,
     "description": "Un quiz autocalificable al final de cada módulo. Se promedian los 16 resultados; se recomienda obtener al menos 70% antes de pasar al siguiente módulo."},
    {"id": "econ_001_ev02", "title": "Taller 1: Mercados, elasticidades e intervención del Estado", "type": "Taller", "week": "3", "weight": 10,
     "description": """**Módulos 1–3.** Escoge un mercado colombiano (arroz, arriendos, combustibles o transporte urbano).
1. Describe los determinantes de su oferta y su demanda.
2. Con datos de precios y cantidades (DANE, gremios), estima una elasticidad por el método del punto medio.
3. Analiza con gráficos el efecto de una intervención real (impuesto, subsidio o control de precios): incidencia y pérdida de eficiencia.
4. Entrega en PDF o notebook (máx. 5 páginas)."""},
    {"id": "econ_001_ev03", "title": "Taller 2: Consumidor, empresa y estructuras de mercado", "type": "Taller", "week": "6", "weight": 10,
     "description": """**Módulos 4–6.**
1. Resuelve un problema de optimización del consumidor con Cobb-Douglas y descompón un cambio de precio (Slutsky).
2. Dada una función de costos, encuentra la oferta de la empresa competitiva y el equilibrio de largo plazo.
3. Compara monopolio, Cournot y competencia para una demanda dada.
4. Analiza un caso de la SIC (cartel o integración) con los conceptos del módulo 6."""},
    {"id": "econ_001_ev04", "title": "Parcial 1: Microeconomía", "type": "Examen", "week": "8", "weight": 15,
     "description": "Examen individual sobre los Módulos 1 a 8: 60% ejercicios numéricos y gráficos, 40% preguntas de análisis. Se permite calculadora."},
    {"id": "econ_001_ev05", "title": "Taller 3: Medición, crecimiento y dinero", "type": "Taller", "week": "12", "weight": 10,
     "description": """**Módulos 9–12.**
1. Con datos del DANE, calcula el crecimiento real, el deflactor y la contribución de cada componente del gasto al crecimiento del último año.
2. Calibra el modelo de Solow para Colombia (tasa de ahorro, crecimiento de la población, depreciación) y compara el y* con el de otro país de la región.
3. Con series del Banco de la República, contrasta el crecimiento de M3 con la inflación (teoría cuantitativa)."""},
    {"id": "econ_001_ev06", "title": "Parcial 2: Macroeconomía", "type": "Examen", "week": "15", "weight": 15,
     "description": "Examen individual sobre los Módulos 9 a 15: cuentas nacionales, crecimiento, fondos prestables, dinero, IS-LM, DA-OA, política monetaria y fiscal, economía abierta."},
    {"id": "econ_001_ev07", "title": "Proyecto final: Informe de coyuntura de la economía colombiana", "type": "Proyecto", "week": "16", "weight": 20,
     "description": "Informe de 8 a 12 páginas con tablero de indicadores, siguiendo la guía y la rúbrica de la lección 16.4. Incluye una sustentación de 10 minutos."},
    {"id": "econ_001_ev08", "title": "Participación en el foro y clases en vivo", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes de calidad en la pestaña «Preguntas y Discusión» y en las sesiones en vivo: preguntas, respuestas a compañeros y análisis de noticias económicas."},
]

# --- Recursos ---
RESOURCES = [
    # Textos guía
    {"id": "econ_001_r01", "type": "📘 Textos guía", "title": "Mankiw, N. G. — Principios de Economía",
     "description": "Texto base para los Módulos 1–3 y 9–13. Cengage, ediciones recientes."},
    {"id": "econ_001_r02", "type": "📘 Textos guía", "title": "Krugman, P. y Wells, R. — Microeconomía / Macroeconomía",
     "description": "Alternativa con muchos casos aplicados. Editorial Reverté."},
    {"id": "econ_001_r03", "type": "📘 Textos guía", "title": "Pindyck, R. y Rubinfeld, D. — Microeconomía",
     "description": "Profundización para los Módulos 4–8. Pearson."},
    {"id": "econ_001_r04", "type": "📘 Textos guía", "title": "Varian, H. — Microeconomía intermedia: un enfoque actual",
     "description": "Tratamiento formal de consumidor, empresa y equilibrio general. Antoni Bosch."},
    {"id": "econ_001_r05", "type": "📘 Textos guía", "title": "Blanchard, O. — Macroeconomía",
     "description": "Texto base para los Módulos 13–15. Pearson."},
    # Libros abiertos
    {"id": "econ_001_r06", "type": "🆓 Libros abiertos (gratuitos)", "title": "OpenStax — Principles of Economics 3e",
     "url": "https://openstax.org/details/books/principles-economics-3e",
     "description": "Libro completo de principios de micro y macro, gratuito (en inglés)."},
    {"id": "econ_001_r07", "type": "🆓 Libros abiertos (gratuitos)", "title": "CORE Econ — La Economía / The Economy 2.0",
     "url": "https://www.core-econ.org/",
     "description": "Proyecto abierto con versiones en español; enfoque empírico e histórico."},
    # Datos
    {"id": "econ_001_r08", "type": "📊 Fuentes de datos", "title": "DANE",
     "url": "https://www.dane.gov.co",
     "description": "PIB, ISE, IPC, mercado laboral (GEIH), pobreza monetaria y multidimensional."},
    {"id": "econ_001_r09", "type": "📊 Fuentes de datos", "title": "Banco de la República",
     "url": "https://www.banrep.gov.co/es",
     "description": "Tasa de política, agregados monetarios, TRM, balanza de pagos e Informe de Política Monetaria."},
    {"id": "econ_001_r10", "type": "📊 Fuentes de datos", "title": "Comité Autónomo de la Regla Fiscal (CARF)",
     "url": "https://www.carf.gov.co/",
     "description": "Pronunciamientos sobre el cumplimiento de la regla fiscal y la sostenibilidad de la deuda."},
    {"id": "econ_001_r11", "type": "📊 Fuentes de datos", "title": "FRED — Federal Reserve Bank of St. Louis",
     "url": "https://fred.stlouisfed.org",
     "description": "Miles de series macroeconómicas internacionales, descargables en CSV."},
    {"id": "econ_001_r12", "type": "📊 Fuentes de datos", "title": "Banco Mundial — World Development Indicators",
     "url": "https://data.worldbank.org",
     "description": "Indicadores comparables entre países: PIB per cápita PPA, pobreza, Gini."},
    {"id": "econ_001_r13", "type": "📊 Fuentes de datos", "title": "FMI — World Economic Outlook",
     "url": "https://www.imf.org/en/Publications/WEO",
     "description": "Proyecciones de crecimiento, inflación y cuentas fiscales por país."},
    # Artículos clásicos
    {"id": "econ_001_r14", "type": "📄 Artículos clásicos", "title": "Coase, R. (1960). The Problem of Social Cost. Journal of Law and Economics",
     "description": "Módulo 8: externalidades y derechos de propiedad."},
    {"id": "econ_001_r15", "type": "📄 Artículos clásicos", "title": "Akerlof, G. (1970). The Market for 'Lemons'. Quarterly Journal of Economics",
     "description": "Módulo 8: información asimétrica y selección adversa."},
    {"id": "econ_001_r16", "type": "📄 Artículos clásicos", "title": "Kahneman, D. y Tversky, A. (1979). Prospect Theory. Econometrica",
     "description": "Módulo 4: economía del comportamiento."},
    {"id": "econ_001_r17", "type": "📄 Artículos clásicos", "title": "Card, D. y Krueger, A. (1994). Minimum Wages and Employment. American Economic Review",
     "description": "Módulo 7: salario mínimo y empleo."},
    {"id": "econ_001_r18", "type": "📄 Artículos clásicos", "title": "Solow, R. (1956). A Contribution to the Theory of Economic Growth. Quarterly Journal of Economics",
     "description": "Módulo 10: modelo de crecimiento neoclásico."},
    {"id": "econ_001_r19", "type": "📄 Artículos clásicos", "title": "Romer, P. (1990). Endogenous Technological Change. Journal of Political Economy",
     "description": "Módulo 10: crecimiento endógeno."},
    {"id": "econ_001_r20", "type": "📄 Artículos clásicos", "title": "Acemoglu, D., Johnson, S. y Robinson, J. (2001). The Colonial Origins of Comparative Development. American Economic Review",
     "description": "Módulo 10: instituciones y desarrollo."},
    {"id": "econ_001_r21", "type": "📄 Artículos clásicos", "title": "Friedman, M. (1968). The Role of Monetary Policy. American Economic Review",
     "description": "Módulo 14: tasa natural y curva de Phillips con expectativas."},
    {"id": "econ_001_r22", "type": "📄 Artículos clásicos", "title": "Kydland, F. y Prescott, E. (1977). Rules Rather than Discretion. Journal of Political Economy",
     "description": "Módulo 14: inconsistencia temporal."},
    {"id": "econ_001_r23", "type": "📄 Artículos clásicos", "title": "Taylor, J. (1993). Discretion versus Policy Rules in Practice. Carnegie-Rochester Conference Series on Public Policy",
     "description": "Módulo 14: regla de Taylor."},
    {"id": "econ_001_r24", "type": "📄 Artículos clásicos", "title": "Mundell, R. (1963). Capital Mobility and Stabilization Policy. Canadian Journal of Economics and Political Science",
     "description": "Módulo 15: modelo Mundell-Fleming."},
    # Herramientas
    {"id": "econ_001_r25", "type": "🛠️ Herramientas", "title": "Python: pandas, numpy, sympy y matplotlib",
     "description": "Todas las prácticas del curso usan estas librerías. Instalación: pip install pandas numpy sympy matplotlib."},
    {"id": "econ_001_r26", "type": "🛠️ Herramientas", "title": "Excel y Power BI",
     "description": "Alternativa para los talleres y para el tablero del proyecto final."},
]

# --- Calendario: clase en vivo semanal (martes 6:00 p. m.) ---
START = datetime(2027, 1, 19, 18, 0)


def _events():
    events = []
    for i, m in enumerate(MODULES):
        events.append({
            "id": f"{COURSE_ID}_evt_w{i + 1:02d}",
            "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
            "date": (START + timedelta(weeks=i)).isoformat(),
            "type": "Clase en Vivo",
        })
    deadlines = [(3, "Entrega Taller 1"), (6, "Entrega Taller 2"), (8, "Parcial 1: Microeconomía"),
                 (12, "Entrega Taller 3"), (15, "Parcial 2: Macroeconomía"),
                 (16, "Entrega Proyecto Final: Informe de coyuntura")]
    for week, title in deadlines:
        events.append({
            "id": f"{COURSE_ID}_dl_w{week:02d}",
            "title": title,
            "date": (START + timedelta(weeks=week - 1, days=5, hours=5, minutes=59)).isoformat(),
            "type": "Fecha Límite",
        })
    for week in (7, 14):
        events.append({
            "id": f"{COURSE_ID}_tut_w{week:02d}",
            "title": "Tutoría de repaso antes del parcial",
            "date": (START + timedelta(weeks=week - 1, days=2)).isoformat(),
            "type": "Tutoría",
        })
    return events


COURSE = {
    "course_id": COURSE_ID,
    "title": "Economía (Macroeconomía y Microeconomía)",
    "description": DESCRIPTION.strip(),
    "category": "Economía",
    "image_url": "https://placehold.co/600x400/2ecc71/ffffff?text=Economia",
    "instructor": "J. Zamora",
    "course_order": 2,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
}
