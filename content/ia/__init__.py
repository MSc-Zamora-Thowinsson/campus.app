"""Curso completo de Inteligencia Artificial: de la regresión al Transformer (16 módulos)."""
from datetime import datetime, timedelta

from ._helpers import COURSE_ID
from . import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
from .interactividad import META

MODULES = basico.MODULES + intermedio_1.MODULES + intermedio_2.MODULES + avanzado_1.MODULES + avanzado_2.MODULES

for _m in MODULES:
    for _l in _m["lessons"]:
        _l["meta"] = META.get(_l["id"].replace(f"{COURSE_ID}_", ""), {})

DESCRIPTION = """
**Entender la inteligencia artificial desde su arquitectura: neuronas, capas y modelos.** Un curso de 16 semanas para profesionales de cualquier área (salud, contabilidad, administración, ingeniería, ciencias sociales) que usan la IA y quieren saber qué tiene por dentro. No se da por sentado que el estudiante sepa estadística ni programación avanzada.

**Nivel básico (Módulos 1–5) · Fundamentos y aprendizaje automático:** qué es la IA y su historia, cómo aprenden las máquinas a partir de datos, sobreajuste y validación, regresión lineal (partes del modelo, solución por fórmulas y matricial, descenso del gradiente), clasificación y sus métricas, vecinos, árboles, agrupamiento y componentes principales.

**Nivel intermedio (Módulos 6–11) · Redes neuronales por dentro:** la neurona artificial y el perceptrón, funciones de activación, redes multicapa, retropropagación, optimizadores y regularización, redes convolucionales para imágenes, redes recurrentes y embeddings.

**Nivel avanzado (Módulos 12–16) · De los Transformers a la IA responsable:** el mecanismo de atención y el Transformer, modelos de lenguaje grandes (tokens, preentrenamiento, leyes de escala, RLHF), IA generativa (autoencoders, GAN, difusión, modelos multimodales), instrucciones, RAG y agentes, y ética, sesgos y regulación en Colombia y el mundo.

Cada lección trae diagramas de arquitectura y figuras paso a paso, laboratorios interactivos y prácticas en Python que se ejecutan en el campus: el perceptrón, la retropropagación, la convolución y la atención se programan desde cero para ver qué ocurre por dentro.
"""

ASSESSMENTS = [
    {"id": f"{COURSE_ID}_ev01", "title": "Quizzes de módulo (16)", "type": "Quiz", "week": "1–16", "weight": 10,
     "description": "Un quiz autocalificable por módulo; se promedian los 16 resultados. Meta: 70% o más antes de avanzar."},
    {"id": f"{COURSE_ID}_ev02", "title": "Taller 1: Del dato al modelo", "type": "Taller", "week": "5", "weight": 10,
     "description": """**Módulos 1–5.** Con una base de datos de tu área profesional:
1. Plantea un problema de regresión o de clasificación y define la línea base.
2. Entrena una regresión (o regresión logística) y dos modelos clásicos (k-NN, árbol o bosque).
3. Evalúa con validación cruzada y las métricas adecuadas; discute el sobreajuste.
Entrega: informe de 4 páginas y código."""},
    {"id": f"{COURSE_ID}_ev03", "title": "Parcial 1: Fundamentos y aprendizaje automático", "type": "Examen", "week": "7", "weight": 15,
     "description": "Módulos 1 a 7: conceptos de IA, regresión (fórmulas, forma matricial, gradiente), clasificación y métricas, algoritmos clásicos, la neurona y las redes multicapa. Incluye cálculos a mano pequeños."},
    {"id": f"{COURSE_ID}_ev04", "title": "Taller 2: Una red neuronal por dentro", "type": "Taller", "week": "9", "weight": 10,
     "description": """**Módulos 6–9.**
1. Programa desde cero una red de una capa oculta con retropropagación y verifica el gradiente.
2. Entrénala en un problema no lineal y compara con scikit-learn.
3. Analiza el efecto de la tasa de aprendizaje, el número de neuronas y la regularización con curvas de aprendizaje."""},
    {"id": f"{COURSE_ID}_ev05", "title": "Taller 3: Atención y modelos de lenguaje", "type": "Taller", "week": "13", "weight": 10,
     "description": """**Módulos 11–13.**
1. Implementa la autoatención con máscara causal y explica cada paso.
2. Construye un tokenizador BPE y un modelo de lenguaje de bigramas con un corpus de tu área.
3. Explica con tus palabras cómo un LLM pasa de predecir el siguiente token a comportarse como asistente, y por qué alucina."""},
    {"id": f"{COURSE_ID}_ev06", "title": "Parcial 2: Arquitecturas profundas y modelos de lenguaje", "type": "Examen", "week": "15", "weight": 15,
     "description": "Módulos 8 a 15: retropropagación, optimización, redes convolucionales y recurrentes, embeddings, el Transformer, LLM, IA generativa, RAG y agentes."},
    {"id": f"{COURSE_ID}_ev07", "title": "Proyecto integrador", "type": "Proyecto", "week": "16", "weight": 25,
     "description": "Sistema de IA aplicado a tu campo profesional, con explicación de su arquitectura, evaluación rigurosa y análisis de sesgos, riesgos y marco regulatorio (lección 16.4). Incluye sustentación de 15 minutos."},
    {"id": f"{COURSE_ID}_ev08", "title": "Participación", "type": "Participación", "week": "1–16", "weight": 5,
     "description": "Aportes en el foro y en las clases en vivo; análisis de al menos un caso real de uso o de falla de un sistema de IA en tu sector."},
]

RESOURCES = [
    {"id": f"{COURSE_ID}_r01", "type": "📘 Textos guía", "title": "Russell, S. y Norvig, P. — Inteligencia artificial: un enfoque moderno",
     "description": "Panorama general de la IA: búsqueda, razonamiento, aprendizaje y ética."},
    {"id": f"{COURSE_ID}_r02", "type": "📘 Textos guía", "title": "James, Witten, Hastie y Tibshirani — An Introduction to Statistical Learning (con Python)",
     "url": "https://www.statlearning.com/",
     "description": "Módulos 2 a 5: regresión, clasificación, validación, árboles y métodos no supervisados. Gratuito en la web."},
    {"id": f"{COURSE_ID}_r03", "type": "📘 Textos guía", "title": "Goodfellow, I., Bengio, Y. y Courville, A. — Deep Learning",
     "url": "https://www.deeplearningbook.org/",
     "description": "Módulos 6 a 11: redes neuronales, optimización, regularización, convolucionales y recurrentes."},
    {"id": f"{COURSE_ID}_r04", "type": "📘 Textos guía", "title": "Prince, S. — Understanding Deep Learning",
     "url": "https://udlbook.github.io/udlbook/",
     "description": "Explicaciones muy visuales, incluidos Transformers, difusión y modelos generativos. Gratuito."},
    {"id": f"{COURSE_ID}_r05", "type": "📘 Textos guía", "title": "Jurafsky, D. y Martin, J. — Speech and Language Processing (3.ª ed., borrador)",
     "url": "https://web.stanford.edu/~jurafsky/slp3/",
     "description": "Módulos 11 a 13: embeddings, Transformers y modelos de lenguaje."},
    {"id": f"{COURSE_ID}_r06", "type": "📄 Artículos clásicos", "title": "Rosenblatt (1958); Rumelhart, Hinton y Williams (1986). El perceptrón y la retropropagación",
     "description": "Módulos 6 y 8."},
    {"id": f"{COURSE_ID}_r07", "type": "📄 Artículos clásicos", "title": "LeCun et al. (1998); Krizhevsky, Sutskever y Hinton (2012); He et al. (2016)",
     "description": "Módulo 10: LeNet, AlexNet y ResNet."},
    {"id": f"{COURSE_ID}_r08", "type": "📄 Artículos clásicos", "title": "Vaswani et al. (2017). Attention Is All You Need",
     "url": "https://arxiv.org/abs/1706.03762", "description": "Módulo 12: el artículo que introdujo el Transformer."},
    {"id": f"{COURSE_ID}_r09", "type": "📄 Artículos clásicos", "title": "Kaplan et al. (2020) y Hoffmann et al. (2022). Leyes de escala y Chinchilla",
     "description": "Módulo 13."},
    {"id": f"{COURSE_ID}_r10", "type": "📄 Artículos clásicos", "title": "Ouyang et al. (2022). Training language models to follow instructions with human feedback",
     "description": "Módulo 13: RLHF."},
    {"id": f"{COURSE_ID}_r11", "type": "📄 Artículos clásicos", "title": "Ho, Jain y Abbeel (2020). Denoising Diffusion Probabilistic Models",
     "description": "Módulo 14."},
    {"id": f"{COURSE_ID}_r12", "type": "📄 Artículos clásicos", "title": "Lewis et al. (2020). Retrieval-Augmented Generation",
     "description": "Módulo 15."},
    {"id": f"{COURSE_ID}_r13", "type": "📄 Artículos clásicos", "title": "Buolamwini y Gebru (2018); Obermeyer et al. (2019). Sesgos en sistemas reales",
     "description": "Módulo 16."},
    {"id": f"{COURSE_ID}_r14", "type": "⚖️ Normativa", "title": "Documento CONPES 4144 de 2025: Política Nacional de Inteligencia Artificial",
     "description": "Política colombiana de IA (DNP, 14 de febrero de 2025)."},
    {"id": f"{COURSE_ID}_r15", "type": "⚖️ Normativa", "title": "Ley 1581 de 2012: protección de datos personales",
     "description": "Marco colombiano para el tratamiento de datos personales, incluidos los datos sensibles."},
    {"id": f"{COURSE_ID}_r16", "type": "⚖️ Normativa", "title": "Reglamento (UE) 2024/1689 de Inteligencia Artificial y su modificación (Digital Omnibus, 2026)",
     "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj", "description": "La primera ley integral de IA, basada en niveles de riesgo."},
    {"id": f"{COURSE_ID}_r17", "type": "🛠️ Herramientas", "title": "Python: numpy y scikit-learn (se ejecutan en el campus)",
     "description": "Si prefieres tu computador: pip install numpy pandas scikit-learn matplotlib. Para redes grandes: PyTorch."},
    {"id": f"{COURSE_ID}_r18", "type": "🛠️ Herramientas", "title": "TensorFlow Playground",
     "url": "https://playground.tensorflow.org/", "description": "Para experimentar en el navegador con redes neuronales pequeñas."},
]

START = datetime(2027, 1, 18, 18, 0)   # lunes


def _events():
    ev = []
    for i, m in enumerate(MODULES):
        ev.append({"id": f"{COURSE_ID}_evt_w{i + 1:02d}",
                   "title": f"Clase en vivo · Semana {i + 1}: {m['title'].split(': ', 1)[1]}",
                   "date": (START + timedelta(weeks=i)).isoformat(), "type": "Clase en Vivo"})
    for week, title in [(5, "Entrega Taller 1"), (7, "Parcial 1: Fundamentos y aprendizaje automático"), (9, "Entrega Taller 2"),
                        (13, "Entrega Taller 3"), (15, "Parcial 2: Arquitecturas profundas y LLM"), (16, "Entrega Proyecto integrador")]:
        ev.append({"id": f"{COURSE_ID}_dl_w{week:02d}", "title": title,
                   "date": (START + timedelta(weeks=week - 1, days=4, hours=5, minutes=59)).isoformat(), "type": "Fecha Límite"})
    for week in (6, 14):
        ev.append({"id": f"{COURSE_ID}_tut_w{week:02d}", "title": "Tutoría de repaso antes del parcial",
                   "date": (START + timedelta(weeks=week - 1, days=2)).isoformat(), "type": "Tutoría"})
    return ev


COURSE = {
    "course_id": COURSE_ID,
    "title": "Inteligencia Artificial",
    "description": DESCRIPTION.strip(),
    "category": "Inteligencia Artificial",
    "image_url": "https://placehold.co/600x400/e74c3c/ffffff?text=Inteligencia+Artificial",
    "instructor": "J. Zamora",
    "course_order": 6,
    "modules": MODULES,
    "assessments": ASSESSMENTS,
    "resources": RESOURCES,
    "events": _events(),
}
