"""Curso completo de Excel: básico, intermedio y avanzado (16 módulos)."""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
from .interactividad import META

MODULES = basico.MODULES + intermedio_1.MODULES + intermedio_2.MODULES + avanzado_1.MODULES + avanzado_2.MODULES

for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
**De la primera fórmula al modelo que otros pueden auditar.** Un curso de 16 semanas para profesionales de administración, contabilidad, mercadeo, ingeniería, salud y ciencias sociales que usan Excel todos los días y quieren hacerlo con método: menos trabajo repetido, menos errores y resultados que se pueden verificar. Todas las fórmulas están escritas para Excel en español con punto y coma (configuración de Colombia), con el nombre en inglés entre paréntesis.

**Nivel básico (Módulos 1–5) · Fundamentos sólidos:** el entorno, los tipos de datos y las referencias; funciones matemáticas, de texto, de fecha y el manejo de errores; lógica con SI, SI.CONJUNTO y SUMAR.SI.CONJUNTO; búsquedas con BUSCARV, BUSCARX e INDICE+COINCIDIR; tablas, filtros, validación y formato condicional.

**Nivel intermedio (Módulos 6–11) · Analizar sin rehacer:** matrices dinámicas (FILTRAR, UNICOS, LET), tablas dinámicas y las nuevas AGRUPARPOR y PIVOTARPOR, gráficos que comunican, Power Query, modelo de datos con DAX, y análisis de hipótesis y finanzas (créditos en tasas EA y NMV, VPN y TIR, Solver).

**Nivel avanzado (Módulos 12–16) · Automatizar y garantizar:** estadística, regresión y pronósticos; LAMBDA y expresiones regulares; macros VBA, Office Scripts y Power Automate; tableros de control, protección y colaboración; Python en Excel, el uso responsable de Copilot, la auditoría de modelos y un proyecto integrador.

Cada práctica trae un libro .xlsx descargable con los datos y la solución verificada en Python, para comparar resultados. Los casos usan la nómina de una empresa con los parámetros laborales de 2026 y las ventas de Tienda Caribe, una cadena simulada de seis ciudades colombianas.
"""

ASSESSMENTS = [
    {"id": f"{COURSE_ID}_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 10,
     "description": "Un quiz autocalificable por módulo; se promedian los 16 resultados. Meta: 70% o más antes de avanzar."},
    {"id": f"{COURSE_ID}_ev02", "title": "Taller 1: Liquidación de nómina", "type": "Taller", "week": "4", "weight": 10,
     "description": """**Módulos 1–4.** Con una nómina de 30 a 50 empleados:
1. Parámetros en una hoja aparte con nombres definidos (salario mínimo, auxilio, horas mensuales).
2. Antigüedad, auxilio, bonificación por tramos y horas extra con fórmulas que se copian sin cambios.
3. Un resumen por área y ciudad con SUMAR.SI.CONJUNTO y una celda de control que cuadre con el total.
Entrega: libro .xlsx sin valores escritos dentro de las fórmulas."""},
    {"id": f"{COURSE_ID}_ev03", "title": "Parcial 1: Fórmulas, búsquedas y tablas", "type": "Examen", "week": "6", "weight": 15,
     "description": "Módulos 1 a 6 en un libro: referencias, funciones de texto y fecha, lógica, búsquedas, tablas, validación y matrices dinámicas. Se califica el resultado y la estructura de las fórmulas."},
    {"id": f"{COURSE_ID}_ev04", "title": "Taller 2: Informe de ventas con tablas dinámicas y gráficos", "type": "Taller", "week": "8", "weight": 10,
     "description": """**Módulos 6–8.**
1. Tres tablas dinámicas con segmentaciones conectadas y un resumen equivalente con AGRUPARPOR o fórmulas.
2. Cuatro gráficos (tendencia, comparación, Pareto y cascada), cada uno con un título que dice la conclusión.
3. Una página de hallazgos de media cuartilla."""},
    {"id": f"{COURSE_ID}_ev05", "title": "Taller 3: Consolidación con Power Query y modelo de datos", "type": "Taller", "week": "11", "weight": 10,
     "description": """**Módulos 9–11.**
1. Consolidar tres o más archivos con Power Query (pasos con nombre, sin edición manual).
2. Un modelo con al menos tres tablas relacionadas y cinco medidas DAX, incluida una con CALCULATE.
3. Un análisis financiero o de hipótesis (crédito, VPN o escenarios) sobre el mismo caso."""},
    {"id": f"{COURSE_ID}_ev06", "title": "Parcial 2: Análisis avanzado y auditoría", "type": "Examen", "week": "14", "weight": 15,
     "description": "Módulos 9 a 14: Power Query, DAX, finanzas, regresión y pronóstico, LAMBDA y REGEX, y la auditoría de un libro con errores plantados."},
    {"id": f"{COURSE_ID}_ev07", "title": "Proyecto integrador", "type": "Proyecto", "week": "16", "weight": 25,
     "description": "Libro profesional completo según la lección 16.4 (datos con Power Query, modelo, cálculos, análisis, tablero protegido, controles, automatización y notas). Incluye presentación de 5 minutos y demostración de actualización."},
    {"id": f"{COURSE_ID}_ev08", "title": "Participación", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes en el foro y en las clases en vivo; revisión cruzada del libro de un compañero con el método de auditoría."},
]

RESOURCES = [
    {"id": f"{COURSE_ID}_r01", "type": "📘 Textos guía", "title": "Microsoft — Documentación oficial de Excel y de las funciones",
     "url": "https://support.microsoft.com/es-es/excel", "description": "Referencia de cada función, con su nombre en español y disponibilidad por versión."},
    {"id": f"{COURSE_ID}_r02", "type": "📘 Textos guía", "title": "Winston, W. — Microsoft Excel Data Analysis and Business Modeling",
     "description": "Módulos 7, 11 y 12: análisis, modelos financieros, Solver, simulación y pronóstico."},
    {"id": f"{COURSE_ID}_r03", "type": "📘 Textos guía", "title": "Ferrari, A. y Russo, M. — Analyzing Data with Power BI and Power Pivot for Excel / The Definitive Guide to DAX",
     "description": "Módulo 10: modelo de datos, relaciones y DAX."},
    {"id": f"{COURSE_ID}_r04", "type": "📘 Textos guía", "title": "Microsoft Learn — Power Query y el lenguaje M",
     "url": "https://learn.microsoft.com/es-es/power-query/", "description": "Módulo 9: transformaciones, conectores y referencia del lenguaje M."},
    {"id": f"{COURSE_ID}_r05", "type": "📘 Textos guía", "title": "Knaflic, C. N. — Storytelling with Data",
     "description": "Módulos 8 y 15: gráficos claros y tableros."},
    {"id": f"{COURSE_ID}_r06", "type": "📄 Artículos clásicos", "title": "Panko, R. R. (2008). What We Know About Spreadsheet Errors. Journal of End User Computing",
     "description": "Módulos 1, 13 y 16: la frecuencia de los errores en hojas de cálculo reales."},
    {"id": f"{COURSE_ID}_r07", "type": "📄 Artículos clásicos", "title": "Herndon, Ash y Pollin (2014). Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff",
     "description": "Módulo 1: el caso del error de rango en una hoja de cálculo con consecuencias de política económica."},
    {"id": f"{COURSE_ID}_r08", "type": "📄 Artículos clásicos", "title": "Ziemann, Eren y El-Osta (2016). Gene name errors are widespread in the scientific literature. Genome Biology",
     "description": "Módulo 1: la conversión automática de datos y sus efectos."},
    {"id": f"{COURSE_ID}_r09", "type": "⚖️ Normativa", "title": "Ley 2101 de 2021 (reducción de la jornada laboral) y decretos de salario mínimo y auxilio de transporte de 2026",
     "description": "Módulos 3 y 16: parámetros de la nómina. Verificar cada año los valores vigentes."},
    {"id": f"{COURSE_ID}_r10", "type": "⚖️ Normativa", "title": "Ley 1581 de 2012 (protección de datos personales)",
     "description": "Módulos 15 y 16: compartir libros y usar herramientas de IA con datos personales."},
    {"id": f"{COURSE_ID}_r11", "type": "🛠️ Herramientas", "title": "Microsoft 365 (Excel de escritorio y para la web), Power Query, Power Pivot y Python en Excel",
     "description": "AGRUPARPOR, PIVOTARPOR, las funciones REGEX y Python en Excel requieren Microsoft 365. Quien tenga Excel 2021 o 2024 cuenta con matrices dinámicas, BUSCARX y LET."},
    {"id": f"{COURSE_ID}_r12", "type": "🛠️ Herramientas", "title": "Python (pandas, NumPy, statsmodels) — soluciones verificadas en el campus",
     "description": "Cada práctica trae la solución en Python que reproduce los datos del libro, para comparar resultados."},
]

START = datetime(2027, 1, 21, 18, 0)   # jueves


def _events():
    ev = []
    for i, m in enumerate(MODULES):
        ev.append({"id": f"{COURSE_ID}_evt_w{i + 1:02d}",
                   "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
                   "date": (START + timedelta(weeks=i)).isoformat(), "type": "Clase en Vivo"})
    for week, title in [(4, "Entrega Taller 1"), (6, "Parcial 1: Fórmulas, búsquedas y tablas"), (8, "Entrega Taller 2"),
                        (11, "Entrega Taller 3"), (14, "Parcial 2: Análisis avanzado y auditoría"), (16, "Entrega Proyecto integrador")]:
        ev.append({"id": f"{COURSE_ID}_dl_w{week:02d}", "title": title,
                   "date": (START + timedelta(weeks=week - 1, days=2, hours=5, minutes=59)).isoformat(), "type": "Fecha Límite"})
    for week in (5, 13):
        ev.append({"id": f"{COURSE_ID}_tut_w{week:02d}", "title": "Tutoría de repaso antes del parcial",
                   "date": (START + timedelta(weeks=week - 1, days=4)).isoformat(), "type": "Tutoría"})
    return ev


COURSE = {
    "course_id": COURSE_ID,
    "title": "Excel (Básico, Intermedio y Avanzado)",
    "description": DESCRIPTION.strip(),
    "category": "Ofimática",
    "image_url": "https://placehold.co/600x400/27ae60/ffffff?text=Excel",
    "instructor": "J. Zamora",
    "course_order": 9,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
}
