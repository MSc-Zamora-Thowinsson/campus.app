"""Nivel básico: Módulos 1 a 5 (diseño, descriptiva clínica, frecuencia, asociación y pruebas diagnósticas)."""
from ._helpers import lesson as L, quiz, Q, module

SETUP = """
> **Entorno:** el código de cada práctica se ejecuta aquí mismo con el botón «▶ Ejecutar este código en el campus». Usamos bases reales incluidas en Python (nacimientos de la base `bwght2` de Wooldridge, la cohorte de trasplante cardíaco de Stanford y un estudio de tabaco y cáncer de pulmón en China) y datos simulados con semilla fija. Si prefieres tu computador o Google Colab: `pip install wooldridge pandas scipy statsmodels scikit-learn matplotlib`
"""

# ---------------------------------------------------------------------------
# MÓDULO 1
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1 (Básico): Bioestadística y Diseño de Estudios en Salud", [
    L(1, 1, "1.1 ¿Qué es la bioestadística?", "lectura", r"""
### Definición
La **bioestadística** es la aplicación de la estadística a la biología, la medicina y la salud pública. Responde preguntas como: ¿este tratamiento funciona?, ¿cuántas personas tienen la enfermedad?, ¿qué factores aumentan el riesgo?, ¿qué tan confiable es esta prueba diagnóstica?, ¿cuánto tiempo sobreviven los pacientes?

### Por qué la salud necesita estadística
- **Variabilidad biológica:** dos pacientes con el mismo diagnóstico y el mismo tratamiento evolucionan distinto. Ninguna observación aislada prueba nada.
- **Decisiones con incertidumbre:** aprobar un medicamento, cambiar una guía clínica o lanzar una campaña de vacunación exige cuantificar beneficios y riesgos.
- **Evidencia:** la medicina basada en la evidencia (Sackett et al., 1996) integra la mejor evidencia disponible con la experiencia clínica y los valores del paciente. Esa evidencia es, casi siempre, estadística.

### Áreas de la bioestadística
| Área | Pregunta típica | Módulos |
|---|---|---|
| Epidemiología descriptiva | ¿Cuánta enfermedad hay y en quién? | 2 y 3 |
| Epidemiología analítica | ¿Qué factores se asocian con la enfermedad? | 4, 8, 10 y 11 |
| Pruebas diagnósticas | ¿Qué tan bien detecta la prueba la enfermedad? | 5 |
| Ensayos clínicos | ¿Funciona el tratamiento? | 14 |
| Análisis de supervivencia | ¿Cuánto tiempo hasta el evento? | 12 y 13 |
| Síntesis de evidencia | ¿Qué dicen todos los estudios juntos? | 15 |

### Un recordatorio histórico
En 1747, James Lind asignó seis tratamientos distintos a 12 marineros con escorbuto; los dos que recibieron cítricos se recuperaron. En 1854, John Snow mapeó las muertes por cólera en Londres y señaló una bomba de agua como fuente del brote. En 1948, el ensayo del Medical Research Council sobre estreptomicina en tuberculosis usó por primera vez la **aleatorización** con rigor (Hill). Todos son ejemplos de pensamiento bioestadístico: comparar, contar y controlar el azar.
"""),
    L(1, 2, "1.2 Tipos de estudio: observacionales y experimentales", "lectura", r"""
### La primera pregunta: ¿quién asignó la exposición?
- Si el **investigador** asigna la exposición (el tratamiento), el estudio es **experimental**.
- Si solo **observa** lo que ocurre, el estudio es **observacional**.

### Estudios observacionales descriptivos
| Diseño | Qué hace | Ejemplo |
|---|---|---|
| Reporte o serie de casos | Describe uno o varios pacientes | Primeros casos de una enfermedad nueva |
| Ecológico | Compara grupos (países, municipios), no individuos | Consumo de sal por país y mortalidad cardiovascular |
| Transversal | Mide exposición y enfermedad en un mismo momento | Encuesta Nacional de Situación Nutricional (ENSIN) |

### Estudios observacionales analíticos
| Diseño | Cómo se selecciona | Medida | Ventaja | Limitación |
|---|---|---|---|---|
| **Cohortes** | Por exposición; se sigue en el tiempo hasta ver quién enferma | Riesgo relativo, tasa de incidencia | Establece la secuencia temporal; varios desenlaces | Costosas y largas; pérdidas de seguimiento |
| **Casos y controles** | Por enfermedad; se busca la exposición pasada | Razón de odds | Rápido y barato; ideal para enfermedades raras | Sesgo de recuerdo y de selección de controles |

### Estudios experimentales
- **Ensayo clínico aleatorizado:** el investigador asigna el tratamiento **al azar**. Es el diseño de mayor validez para establecer causalidad (Módulo 14).
- **Ensayo comunitario:** la intervención se asigna a comunidades enteras (fluoración del agua).

### Por qué la falacia ecológica importa
Que los países con más consumo de un alimento tengan más casos de una enfermedad **no** demuestra que las personas que lo consumen enfermen más: la asociación entre grupos puede no existir entre individuos (Robinson, 1950).
"""),
    L(1, 3, "1.3 La pirámide de la evidencia y la validez", "lectura", r"""
### Niveles de evidencia (de mayor a menor)
1. Revisiones sistemáticas y metaanálisis de ensayos aleatorizados.
2. Ensayos clínicos aleatorizados.
3. Estudios de cohortes.
4. Estudios de casos y controles.
5. Estudios transversales y ecológicos.
6. Series y reportes de casos.
7. Opinión de expertos.

La pirámide es una guía, no un dogma: un ensayo pequeño y mal hecho vale menos que una cohorte grande y bien diseñada. El sistema **GRADE** califica la certeza de la evidencia considerando, además del diseño, el riesgo de sesgo, la inconsistencia, la imprecisión, la evidencia indirecta y el sesgo de publicación (Módulo 15).

### Validez interna y externa
- **Validez interna:** ¿el resultado es correcto para las personas estudiadas? La amenazan el azar, los sesgos y la confusión.
- **Validez externa (generalización):** ¿se puede aplicar a otras poblaciones? Un ensayo con hombres de 40 a 60 años sin comorbilidades puede no aplicar a mujeres mayores con diabetes.

### Las tres explicaciones alternativas de una asociación
Antes de concluir que A causa B, hay que descartar:
| Explicación | Qué es | Cómo se aborda |
|---|---|---|
| **Azar** | Variabilidad muestral | Intervalos de confianza, pruebas, tamaño de muestra |
| **Sesgo** | Error sistemático en la selección o la medición | Diseño cuidadoso; no se corrige con más muestra |
| **Confusión** | Un tercer factor asociado con A y con B | Aleatorización, estratificación, regresión (Módulos 8 a 10) |

### Criterios de Bradford Hill (1965)
Para juzgar si una asociación observacional es causal: fuerza, consistencia, especificidad, temporalidad (la única indispensable), gradiente dosis-respuesta, plausibilidad, coherencia, evidencia experimental y analogía. Con ellos se estableció que fumar causa cáncer de pulmón sin un ensayo aleatorizado.
"""),
    L(1, 4, "1.4 Ética y protección de datos en investigación en salud", "lectura", r"""
### Principios
El **Informe Belmont** (1979) estableció tres principios: **respeto por las personas** (consentimiento informado y protección de los vulnerables), **beneficencia** (maximizar beneficios y minimizar riesgos) y **justicia** (distribución equitativa de cargas y beneficios). La **Declaración de Helsinki** de la Asociación Médica Mundial y las **Pautas CIOMS** (2016) son los referentes internacionales.

### El marco colombiano
- **Resolución 8430 de 1993** del Ministerio de Salud: establece las normas científicas, técnicas y administrativas para la investigación en salud. Clasifica los estudios según el riesgo:
| Categoría | Ejemplo |
|---|---|
| Sin riesgo | Revisión de historias clínicas, encuestas que no tratan aspectos sensitivos |
| Riesgo mínimo | Toma de muestras de sangre por punción venosa, pruebas psicológicas |
| Riesgo mayor que el mínimo | Ensayos con medicamentos, procedimientos invasivos |

  Exige consentimiento informado (por escrito en los estudios con riesgo) y la aprobación de un **comité de ética en investigación**. A finales de 2026, el Ministerio tiene en consulta un proyecto de resolución que actualizaría y derogaría parcialmente esta norma; mientras no se expida, la 8430 sigue vigente.
- **Resolución 2378 de 2008:** buenas prácticas clínicas para instituciones que hacen investigación con medicamentos.
- **Ley 1581 de 2012:** los datos de salud son **datos sensibles**; su tratamiento exige autorización explícita y medidas de seguridad reforzadas.

### Buenas prácticas con datos clínicos
- **Anonimizar** o seudonimizar antes de analizar: quitar nombres, documentos, direcciones y fechas exactas.
- Compartir solo los datos mínimos necesarios.
- Registrar el protocolo **antes** de empezar (por ejemplo, en ClinicalTrials.gov o en el registro de ensayos de la OMS) para evitar cambiar los desenlaces según los resultados.
"""),
    L(1, 5, "1.5 Práctica: conocer una base de datos clínica", "practica", SETUP + r"""
### Enunciado
La base `bwght2` tiene 1.832 nacimientos con el peso al nacer (`bwght`, gramos), el puntaje de Apgar al minuto y a los 5 minutos (`omaps`, `fmaps`), los cigarrillos diarios de la madre (`cigs`), los tragos semanales (`drink`), el número de controles prenatales (`npvis`), la edad de la madre (`mage`) y si el bebé nació con bajo peso (`lbw`, menos de 2.000 g en esta base).
1. ¿Cuántos registros tiene y qué variables tienen datos faltantes?
2. Clasifica `bwght`, `omaps`, `lbw` y `npvis` según su tipo.
3. ¿Qué porcentaje de bebés nació con bajo peso? ¿Qué porcentaje de madres fumó?
4. ¿Qué diseño de estudio sería esta base si se usa para relacionar tabaco y peso al nacer?

```python
import wooldridge as woo

df = woo.data("bwght2")
print("Registros:", len(df), "| variables:", df.shape[1])
faltantes = df.isna().sum()
print("Datos faltantes:\n", faltantes[faltantes > 0])

print("\nValores distintos de omaps (Apgar 1 min):", sorted(int(v) for v in df["omaps"].dropna().unique()))
print("% con bajo peso (lbw):", round(100 * df["lbw"].mean(), 2))
fuma = df["cigs"].dropna() > 0
print("% de madres fumadoras (entre quienes respondieron):", round(100 * fuma.mean(), 2), "| respondieron:", fuma.size)
print("Peso al nacer: media =", round(df["bwght"].mean(), 1), "g | mediana =", df["bwght"].median(), "g")
```

**Interpretación:** `bwght` es cuantitativa continua (escala de razón), `npvis` cuantitativa discreta, `omaps` es una escala **ordinal** de 0 a 10 (aunque tenga números, la distancia entre 6 y 7 no es igual a la de 9 a 10) y `lbw` es binaria. Hay datos faltantes en el tabaco y el alcohol, justo las exposiciones de interés: en el Módulo 16 veremos por qué analizar solo los casos completos puede sesgar los resultados. Como los datos registran exposición y desenlace al mismo tiempo, el análisis sería **transversal** (o una cohorte retrospectiva si las exposiciones se registraron durante el embarazo); no es un experimento, así que cualquier asociación puede estar confundida.
"""),
    quiz(1, 6, "Quiz Módulo 1", [
        Q("Se eligen 200 pacientes con cáncer de páncreas y 400 sin él, y se indaga su consumo previo de alcohol. El diseño es:", ["Cohorte", "Casos y controles", "Ensayo clínico", "Ecológico"], 1, ""),
        Q("El único criterio de Bradford Hill indispensable para la causalidad es:", ["Fuerza", "Temporalidad", "Especificidad", "Analogía"], 1, ""),
        Q("Un error sistemático en la selección de los participantes es:", ["Azar", "Sesgo", "Confusión", "Variabilidad biológica"], 1, ""),
        Q("Según la Resolución 8430 de 1993, una revisión de historias clínicas es un estudio:", ["Sin riesgo", "De riesgo mínimo", "De riesgo mayor que el mínimo", "Prohibido"], 0, ""),
        Q("El diseño de mayor validez para establecer que un tratamiento causa una mejoría es:", ["La serie de casos", "El estudio transversal", "El ensayo clínico aleatorizado", "El estudio ecológico"], 2, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2 (Básico): Datos Clínicos y Estadística Descriptiva en Salud", [
    L(2, 1, "2.1 Variables clínicas y escalas de medición", "lectura", r"""
### Variables en investigación en salud
| Tipo | Escala | Ejemplos clínicos | Resumen adecuado |
|---|---|---|---|
| Cualitativa | Nominal | Sexo, grupo sanguíneo, diagnóstico CIE-10 | Frecuencias y porcentajes |
| Cualitativa | Ordinal | Estadio del cáncer, escala de dolor, Apgar, NYHA | Mediana y rango intercuartílico, porcentajes por categoría |
| Cuantitativa | Discreta | Número de hospitalizaciones, de controles prenatales | Media o mediana según la forma |
| Cuantitativa | Continua | Presión arterial, glucemia, peso al nacer | Media y desviación estándar si es simétrica; mediana y RIC si no |

### Variables según su papel en el estudio
- **Exposición o variable independiente:** el factor de interés (tratamiento, hábito, factor de riesgo).
- **Desenlace o variable dependiente:** lo que se quiere explicar (muerte, curación, nivel de una medición).
- **Covariables:** otras variables que pueden confundir o modificar la relación (edad, sexo, comorbilidades).

### Desenlaces duros y sustitutos
- **Desenlaces clínicos duros:** muerte, infarto, hospitalización. Son los que importan al paciente.
- **Desenlaces sustitutos:** colesterol, carga viral, densidad ósea. Son más fáciles y rápidos de medir, pero un cambio favorable en el sustituto **no siempre** se traduce en beneficio clínico. En el ensayo CAST (1989), los antiarrítmicos suprimían las arritmias (sustituto) y **aumentaban** la mortalidad.

### Dicotomizar variables continuas: casi siempre una mala idea
Convertir la presión arterial en "hipertenso/no hipertenso" para el análisis desperdicia información: con el corte en 140 mmHg, 139 y 141 quedan en grupos distintos, y 141 y 200 en el mismo. Se pierde potencia (equivale a descartar cerca de un tercio de los datos; Altman y Royston, 2006). Los puntos de corte son útiles para decidir en la consulta, no para analizar.
"""),
    L(2, 2, "2.2 La tabla de características basales («Tabla 1»)", "lectura", r"""
### Qué es
Casi todo artículo clínico empieza con una tabla que describe a los participantes, en total y por grupo (tratamiento y control, expuestos y no expuestos). Permite al lector saber a quién aplican los resultados y si los grupos son comparables.

### Cómo se construye
| Variable | Cómo reportarla |
|---|---|
| Continua simétrica | Media (DE) |
| Continua asimétrica | Mediana [Q₁–Q₃] |
| Categórica | n (%) |
| Datos faltantes | Número de casos sin dato por variable |

*Ejemplo (ilustrativo):*
| | Fumadoras (n = 120) | No fumadoras (n = 880) |
|---|---|---|
| Edad materna, años, media (DE) | 26,4 (5,1) | 29,9 (4,7) |
| Controles prenatales, mediana [RIC] | 10 [8–12] | 12 [10–13] |
| Primer hijo, n (%) | 41 (34,2) | 352 (40,0) |

### Lo que no se debe hacer
- **Valores p en la Tabla 1 de un ensayo aleatorizado:** si la aleatorización se hizo bien, cualquier diferencia basal es, por definición, producto del azar. Probarla no tiene sentido (CONSORT; Altman, 1985). Lo que importa es si la diferencia es **clínicamente relevante** y si conviene ajustar por ella.
- Reportar media y DE de variables muy asimétricas (días de estancia hospitalaria, costos).
- Omitir los datos faltantes.

### En estudios observacionales
En una cohorte, la Tabla 1 muestra cuánto difieren los grupos antes del desenlace. Las diferencias señalan **posibles confusores**. Para comparar grupos se usa la **diferencia estandarizada de medias**, $d = (\bar{x}_1 - \bar{x}_2)/s_p$; valores mayores que 0,1 indican desbalance relevante (Austin, 2009), y se retoman con el puntaje de propensión (Módulo 16).
"""),
    L(2, 3, "2.3 Gráficas para datos clínicos", "lectura", r"""
### Elegir la gráfica según la pregunta
| Pregunta | Gráfica |
|---|---|
| ¿Cómo se distribuye una variable continua? | Histograma, diagrama de caja, gráfico de violín |
| ¿Cómo se compara entre grupos? | Cajas lado a lado o puntos individuales con su media e IC |
| ¿Cómo evoluciona en el tiempo? | Líneas (curva epidémica, seguimiento del paciente) |
| ¿Cuántos casos hay por categoría? | Barras |
| ¿Cómo se relacionan dos variables? | Diagrama de dispersión |
| ¿Cuánto tiempo hasta el evento? | Curva de Kaplan-Meier (Módulo 12) |
| ¿Qué dicen varios estudios? | Forest plot (Módulo 15) |

### Mostrar los datos, no solo los promedios
Las **gráficas de barras con barras de error** ("dynamite plots") esconden la distribución: dos grupos con la misma media y la misma DE pueden tener distribuciones completamente distintas (Weissgerber et al., 2015). Con muestras pequeñas, lo recomendable es mostrar **cada punto** junto con la mediana o la media.

### La curva epidémica
Grafica el número de casos nuevos por fecha de inicio de síntomas. Su forma sugiere el tipo de brote:
- **Fuente común puntual:** un pico único y rápido (intoxicación alimentaria en un evento).
- **Fuente común continua:** una meseta (agua contaminada durante días).
- **Propagada (persona a persona):** picos sucesivos separados por el periodo de incubación.

El Instituto Nacional de Salud publica la vigilancia de eventos de interés en salud pública (Sivigila) con este tipo de gráficas.

### Escala logarítmica
Para tasas que crecen de forma exponencial (casos en una epidemia) o para razones (RR, OR, HR), la escala logarítmica es la natural: un RR de 2 y uno de 0,5 quedan a la misma distancia del 1.
"""),
    L(2, 4, "2.4 Datos faltantes, atípicos y calidad del dato", "lectura", r"""
### La calidad del dato es parte del análisis
En salud, los datos vienen de historias clínicas, formularios de vigilancia y registros administrativos (RIPS, SISPRO). Antes de analizar hay que verificar:
- **Rangos imposibles:** una presión sistólica de 1.200 mmHg o un peso al nacer de 360 g en un registro de término.
- **Inconsistencias:** fecha de egreso anterior a la de ingreso; embarazo en un hombre.
- **Duplicados:** el mismo paciente registrado dos veces.
- **Unidades mezcladas:** glucemia en mg/dL y en mmol/L en la misma columna.

### Tipos de datos faltantes (Rubin, 1976)
| Mecanismo | Significado | Ejemplo | Consecuencia de usar solo casos completos |
|---|---|---|---|
| **MCAR** (completamente al azar) | La falta no depende de nada | Se perdió un tubo de muestra en el transporte | Se pierde precisión, pero no hay sesgo |
| **MAR** (al azar condicional) | Depende de variables observadas | Los pacientes mayores tienen menos registros de laboratorio | Puede haber sesgo; se corrige con imputación múltiple |
| **MNAR** (no al azar) | Depende del valor que falta | Quienes beben más no declaran su consumo | Sesgo difícil de corregir; requiere análisis de sensibilidad |

### Qué hacer
1. **Describir** cuántos datos faltan y en quién.
2. Evitar imputar con la media (subestima la variabilidad y distorsiona las asociaciones).
3. Usar **imputación múltiple** cuando el mecanismo plausible es MAR (Módulo 16).
4. Reportar análisis de sensibilidad.

### Atípicos clínicos
Un valor extremo en salud puede ser un error o el paciente más grave. Nunca se elimina sin revisar la historia clínica. Si es real, se conserva y se usan métodos robustos o se reporta el análisis con y sin él.
"""),
    L(2, 5, "2.5 Práctica: construir la Tabla 1", "practica", SETUP + r"""
### Enunciado
Con `bwght2`, compara a las madres fumadoras (`cigs` > 0) con las no fumadoras:
1. Edad materna: media (DE). Controles prenatales: mediana [Q₁–Q₃]. Peso al nacer: media (DE). Bebés varones y con bajo peso: n (%).
2. Reporta cuántos datos faltan por variable.
3. Calcula la diferencia estandarizada de medias de la edad materna. ¿Hay desbalance?
4. Grafica el peso al nacer de ambos grupos con cajas y puntos.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
import matplotlib.pyplot as plt

df = woo.data("bwght2")
df = df[df["cigs"].notna()].copy()
df["grupo"] = np.where(df["cigs"] > 0, "Fumadora", "No fumadora")

def media_de(s): return f"{s.mean():.1f} ({s.std():.1f})"
def mediana_ric(s): return f"{s.median():.0f} [{s.quantile(.25):.0f}–{s.quantile(.75):.0f}]"
def n_pct(s): return f"{int(s.sum())} ({100 * s.mean():.1f})"

filas = {
    "n": lambda g: str(len(g)),
    "Edad materna, años, media (DE)": lambda g: media_de(g["mage"]),
    "Controles prenatales, mediana [RIC]": lambda g: mediana_ric(g["npvis"].dropna()),
    "Peso al nacer, g, media (DE)": lambda g: media_de(g["bwght"]),
    "Bebé varón, n (%)": lambda g: n_pct(g["male"]),
    "Bajo peso, n (%)": lambda g: n_pct(g["lbw"]),
    "Sin dato de controles prenatales": lambda g: str(int(g["npvis"].isna().sum())),
}
tabla = pd.DataFrame({grupo: {k: f(g) for k, f in filas.items()} for grupo, g in df.groupby("grupo")})
print(tabla[["Fumadora", "No fumadora"]].to_string())

f, nf = df[df.grupo == "Fumadora"]["mage"], df[df.grupo == "No fumadora"]["mage"]
sp = np.sqrt((f.var() + nf.var()) / 2)
print("\nDiferencia estandarizada de la edad materna:", round((f.mean() - nf.mean()) / sp, 3))

grupos = [df[df.grupo == g]["bwght"] for g in ["Fumadora", "No fumadora"]]
plt.boxplot(grupos, showfliers=False); plt.xticks([1, 2], ["Fumadora", "No fumadora"])
for i, gdat in enumerate(grupos, 1):
    plt.scatter(np.random.default_rng(i).normal(i, 0.06, len(gdat)), gdat, s=4, alpha=0.25)
plt.ylabel("Peso al nacer (g)"); plt.title("Peso al nacer según tabaquismo materno")
plt.show()
```

**Interpretación:** las madres fumadoras de esta base son en promedio más jóvenes y tienen menos controles prenatales, y sus bebés pesan en promedio unos 200 g menos. La diferencia estandarizada de la edad supera con amplitud el umbral de 0,1: los grupos no son comparables. Parte de la diferencia en el peso al nacer podría deberse a la edad o a los controles y no al tabaco: son **posibles confusores** que habrá que ajustar (Módulo 9). La gráfica muestra además que las distribuciones se solapan mucho: un promedio menor no significa que todos los bebés de madres fumadoras pesen menos.
"""),
    quiz(2, 6, "Quiz Módulo 2", [
        Q("La escala de dolor de 0 a 10 es una variable:", ["Nominal", "Ordinal", "Continua de razón", "Binaria"], 1, ""),
        Q("La estancia hospitalaria (muy asimétrica) se resume mejor con:", ["Media (DE)", "Mediana [RIC]", "Moda", "Rango"], 1, ""),
        Q("En la Tabla 1 de un ensayo aleatorizado, los valores p para comparar las características basales:", ["Son obligatorios", "No tienen sentido porque las diferencias se deben al azar", "Reemplazan a la aleatorización", "Prueban la eficacia"], 1, ""),
        Q("Si los pacientes que más beben son los que no declaran su consumo, los datos faltantes son:", ["MCAR", "MAR", "MNAR", "No hay problema"], 2, ""),
        Q("Una curva epidémica con un solo pico rápido sugiere un brote de:", ["Fuente común puntual", "Transmisión persona a persona", "Fuente continua", "Enfermedad crónica"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3 (Básico): Medidas de Frecuencia de la Enfermedad", [
    L(3, 1, "3.1 Prevalencia", "lectura", r"""
### Definición
La **prevalencia** es la proporción de personas que **tienen** la enfermedad en un momento dado:
$$P = \frac{\text{número de casos existentes}}{\text{población total}}$$
- **Puntual:** en un día determinado.
- **De periodo:** en algún momento de un intervalo (por ejemplo, en el último año).

Es una proporción (sin unidades, entre 0 y 1) y responde a **cuánta carga de enfermedad hay**. Sirve para planear servicios: cuántas camas, cuántos medicamentos, cuántos especialistas.

*Ejemplo:* en un municipio de 25.000 adultos, una encuesta encuentra 2.150 personas con diabetes. La prevalencia es $2.150/25.000 = 8{,}6\%$.

### La prevalencia depende de dos cosas
$$P \approx I \times D$$
(cuando la prevalencia es baja), donde $I$ es la incidencia y $D$ la duración media de la enfermedad.
- Una enfermedad muy frecuente pero breve (gripe) puede tener prevalencia baja en un día dado.
- Un tratamiento que **prolonga la vida** sin curar (antirretrovirales en VIH) **aumenta** la prevalencia aunque la incidencia baje. Una prevalencia creciente no siempre es una mala noticia.

### Por qué la prevalencia no sirve para estudiar causas
Los casos prevalentes son los que han **sobrevivido** con la enfermedad. Si un factor acorta la supervivencia, los casos expuestos desaparecen de la muestra y el factor parece protector (sesgo de Neyman o de prevalencia-incidencia). Para causas se usa la incidencia.
"""),
    L(3, 2, "3.2 Incidencia acumulada y tasa de incidencia", "lectura", r"""
### Incidencia acumulada (riesgo)
Proporción de personas **sin la enfermedad al inicio** que la desarrollan durante un periodo:
$$IA = \frac{\text{casos nuevos en el periodo}}{\text{población en riesgo al inicio}}$$
Siempre hay que decir el periodo: "el riesgo de infección del sitio operatorio a 30 días es 4%".

### Tasa de incidencia (densidad de incidencia)
Cuando las personas se siguen durante tiempos distintos (entran y salen de la cohorte, se pierden, mueren por otra causa), se usa el **tiempo-persona**:
$$TI = \frac{\text{casos nuevos}}{\text{suma del tiempo en riesgo de todas las personas}}$$
Sus unidades son casos por persona-tiempo (por 1.000 personas-año, por 1.000 días-paciente).

*Ejemplo:* en una UCI se registraron 18 infecciones asociadas a catéter durante 4.500 días-catéter:
$$TI = \frac{18}{4.500} = 4 \text{ por } 1.000 \text{ días-catéter}$$
Es el indicador que usan los programas de prevención de infecciones asociadas a la atención en salud (IAAS).

### Cómo se cuenta el tiempo-persona
| Paciente | Seguimiento | ¿Enfermó? | Aporta |
|---|---|---|---|
| A | 3 años completos | No | 3 años |
| B | Enfermó a los 1,5 años | Sí | 1,5 años (deja de estar en riesgo) |
| C | Se perdió a los 2 años | No | 2 años |
| D | Entró al año 1 y terminó el estudio | No | 2 años |

Total: 8,5 personas-año y 1 caso. $TI = 1/8{,}5 = 0{,}118$ por persona-año.

### Relación entre ambas
Para tasas bajas y constantes, $IA \approx TI \times t$. En general, $IA = 1 - e^{-TI \cdot t}$.
"""),
    L(3, 3, "3.3 Mortalidad, letalidad y años de vida perdidos", "lectura", r"""
### Tasas de mortalidad
| Medida | Fórmula | Ejemplo |
|---|---|---|
| Tasa bruta de mortalidad | Muertes / población a mitad de periodo | Por 1.000 habitantes |
| Mortalidad específica por causa | Muertes por una causa / población | Por 100.000 habitantes |
| Mortalidad infantil | Muertes de menores de 1 año / nacidos vivos | Por 1.000 nacidos vivos |
| Razón de mortalidad materna | Muertes maternas / nacidos vivos | Por 100.000 nacidos vivos |

En Colombia, el DANE produce las estadísticas vitales (nacimientos y defunciones) con las que se calculan estos indicadores.

### Letalidad
Proporción de **personas con la enfermedad** que mueren por ella:
$$\text{Letalidad} = \frac{\text{muertes por la enfermedad}}{\text{casos de la enfermedad}}$$
Mide la **gravedad**. Ojo con su cálculo en una epidemia en curso: si el denominador solo incluye los casos diagnosticados (los más graves se diagnostican más), la letalidad se sobreestima; si se calcula antes de que los casos recientes tengan tiempo de morir, se subestima.

### Mortalidad frente a letalidad
- La rabia tiene una letalidad cercana al 100% pero una mortalidad poblacional muy baja (hay muy pocos casos).
- Las enfermedades cardiovasculares tienen letalidad moderada pero son la primera causa de muerte por su frecuencia.

### Años de vida perdidos y AVAD
- **Años de vida potencialmente perdidos (AVPP):** suma, para cada muerte, de los años que faltaban hasta una edad de referencia. Pondera más las muertes jóvenes (violencia, accidentes de tránsito).
- **Años de vida ajustados por discapacidad (AVAD o DALY):** suman los años perdidos por muerte prematura y los vividos con discapacidad. Son la medida del estudio de Carga Global de Enfermedad y permiten comparar el peso de enfermedades muy distintas.
"""),
    L(3, 4, "3.4 Estandarización de tasas", "lectura", r"""
### El problema
El municipio A tiene una tasa bruta de mortalidad de 9 por 1.000 y el B de 6 por 1.000. ¿Es A menos saludable? No necesariamente: si A tiene una población mucho más **envejecida**, tendrá más muertes aunque cada grupo de edad tenga el mismo riesgo. La edad **confunde** la comparación.

### Estandarización directa
Se aplican las **tasas específicas por edad** de cada población a una **población estándar** común (la población mundial de la OMS, o la nacional):
$$\text{Tasa ajustada} = \frac{\sum_k t_k\,N_k^{std}}{\sum_k N_k^{std}}$$
El resultado responde: ¿qué tasa tendría esta población si tuviera la estructura de edad de la estándar? Exige conocer las tasas por edad de cada población.

### Estandarización indirecta y razón de mortalidad estandarizada
Cuando la población es pequeña y sus tasas por edad son inestables, se hace al revés: se aplican las tasas de una población de referencia a la estructura de edad de la población estudiada, y se obtienen las **muertes esperadas**:
$$RME = \frac{\text{muertes observadas}}{\text{muertes esperadas}}$$
- $RME = 1{,}25$: hubo 25% más muertes de las esperadas según la edad.
- Es la medida usada para comparar la mortalidad de una cohorte de trabajadores o de un hospital con la de la población general.

### Ejemplo (estandarización directa)
| Edad | Tasa A (por 1.000) | Tasa B (por 1.000) | Población estándar |
|---|---|---|---|
| 0–39 | 1 | 1,2 | 60.000 |
| 40–64 | 6 | 7 | 30.000 |
| 65 y más | 40 | 45 | 10.000 |
Tasa ajustada de A: $(60 + 180 + 400)/100 = 6{,}4$ por 1.000; de B: $(72 + 210 + 450)/100 = 7{,}32$ por 1.000. Con la misma estructura de edad, **B** tiene mayor mortalidad, al contrario de lo que sugerían las tasas brutas.

Las tasas estandarizadas solo sirven para **comparar**; su valor absoluto depende de la población estándar elegida.
"""),
    L(3, 5, "3.5 Práctica: tasas, tiempo-persona y estandarización", "practica", SETUP + r"""
### Enunciado
1. **Tiempo-persona:** se simula una cohorte de 500 adultos seguidos hasta 5 años, con riesgo constante de 0,04 por persona-año y pérdidas de seguimiento. Calcula la tasa de incidencia y la incidencia acumulada a 5 años.
2. **Estandarización directa:** con los datos de la lectura 3.4 (más las poblaciones de A y B), calcula las tasas brutas y las ajustadas.
3. **Estandarización indirecta:** si un hospital tuvo 52 muertes y, aplicando las tasas de referencia a su mezcla de pacientes, se esperaban 40, calcula la RME y su IC del 95% (aproximación de Poisson).

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(3)
n = 500
t_evento = rng.exponential(1 / 0.04, n)
t_perdida = rng.uniform(0, 12, n)
t_obs = np.minimum.reduce([t_evento, t_perdida, np.full(n, 5.0)])
evento = (t_evento <= t_obs)
print("Casos:", evento.sum(), "| tiempo-persona:", round(t_obs.sum(), 1), "años")
print("Tasa de incidencia:", round(1000 * evento.sum() / t_obs.sum(), 2), "por 1.000 personas-año")
print("Incidencia acumulada a 5 años (1 − e^(−TI·5)):", round(1 - np.exp(-evento.sum() / t_obs.sum() * 5), 4))

tasas_A = np.array([1, 6, 40]) / 1000; pob_A = np.array([20000, 30000, 25000])
tasas_B = np.array([1.2, 7, 45]) / 1000; pob_B = np.array([60000, 25000, 5000])
std = np.array([60000, 30000, 10000])
for nombre, t, p in [("A", tasas_A, pob_A), ("B", tasas_B, pob_B)]:
    bruta = 1000 * (t * p).sum() / p.sum()
    ajustada = 1000 * (t * std).sum() / std.sum()
    print(f"Municipio {nombre}: tasa bruta = {bruta:.2f} | tasa ajustada por edad = {ajustada:.2f} por 1.000")

obs, esp = 52, 40
rme = obs / esp
lo = stats.chi2.ppf(0.025, 2 * obs) / 2 / esp
hi = stats.chi2.ppf(0.975, 2 * (obs + 1)) / 2 / esp
print(f"RME = {rme:.3f} | IC 95%: ({lo:.3f}; {hi:.3f})")
```

**Interpretación:** en la cohorte, la tasa de incidencia estimada se acerca a la verdadera (40 por 1.000 personas-año) aunque muchas personas se perdieron antes de los 5 años: el tiempo-persona aprovecha lo que cada una aportó. El municipio A tiene una tasa bruta mucho mayor solo porque su población es más vieja; ajustada por edad, B es el de mayor mortalidad. La RME del hospital indica 30% más muertes de las esperadas, pero su IC (0,97 a 1,71) incluye el 1: con 52 muertes no hay evidencia concluyente de exceso, aunque tampoco se puede descartar uno importante.
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("Si un tratamiento prolonga la vida de los pacientes sin curarlos, la prevalencia:", ["Baja", "Sube", "No cambia", "Se vuelve cero"], 1, ""),
        Q("Se registraron 12 infecciones en 3.000 días-catéter. La tasa es:", ["0,4%", "4 por 1.000 días-catéter", "12%", "250 por 1.000"], 1, ""),
        Q("La proporción de enfermos que mueren por la enfermedad es la:", ["Mortalidad", "Letalidad", "Prevalencia", "Incidencia"], 1, ""),
        Q("Una RME de 0,8 significa que hubo:", ["80 muertes", "20% menos muertes de las esperadas", "20% más muertes", "Una mortalidad de 0,8 por 1.000"], 1, ""),
        Q("Para comparar la mortalidad de dos municipios con estructuras de edad muy distintas se usa:", ["La tasa bruta", "La tasa estandarizada por edad", "La letalidad", "La prevalencia"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4 (Básico): Medidas de Asociación y de Impacto", [
    L(4, 1, "4.1 La tabla 2 × 2 y el riesgo relativo", "lectura", r"""
### La tabla
| | Enfermos | Sanos | Total |
|---|---|---|---|
| **Expuestos** | $a$ | $b$ | $a + b$ |
| **No expuestos** | $c$ | $d$ | $c + d$ |

### Riesgo relativo (RR)
En una **cohorte** o un **ensayo**, se calcula el riesgo en cada grupo y se comparan:
$$R_1 = \frac{a}{a + b} \qquad R_0 = \frac{c}{c + d} \qquad RR = \frac{R_1}{R_0}$$
| RR | Interpretación |
|---|---|
| 1 | No hay asociación |
| > 1 | La exposición se asocia con mayor riesgo |
| < 1 | La exposición se asocia con menor riesgo (protectora) |

*Ejemplo:* en una cohorte de 2.000 trabajadores, 30 de 500 expuestos a un solvente y 45 de 1.500 no expuestos desarrollan una dermatitis.
$$R_1 = 0{,}06 \qquad R_0 = 0{,}03 \qquad RR = 2{,}0$$
Los expuestos tienen el doble de riesgo.

### Intervalo de confianza
Se calcula en escala logarítmica:
$$\mathrm{SE}(\ln RR) = \sqrt{\frac{1}{a} - \frac{1}{a+b} + \frac{1}{c} - \frac{1}{c+d}} \qquad IC = \exp(\ln RR \pm 1{,}96\,\mathrm{SE})$$
Aquí $\mathrm{SE} = \sqrt{1/30 - 1/500 + 1/45 - 1/1.500} = 0{,}230$, y el IC 95% es $(1{,}27;\ 3{,}14)$: no incluye el 1, así que la asociación es estadísticamente significativa.

### Diferencia de riesgos
$$DR = R_1 - R_0 = 0{,}06 - 0{,}03 = 0{,}03$$
Por cada 100 trabajadores expuestos, hay 3 casos más de dermatitis que si no estuvieran expuestos. El RR dice **cuántas veces** más; la DR dice **cuántos casos** más. Para decisiones de salud pública, la DR suele ser más útil.
"""),
    L(4, 2, "4.2 La razón de odds y los estudios de casos y controles", "lectura", r"""
### Odds
El *odds* (momio, oportunidad) de un evento es $p/(1 - p)$. Un riesgo de 0,2 equivale a un odds de 0,25 ("1 a 4").

### Razón de odds (OR)
$$OR = \frac{a/b}{c/d} = \frac{a\,d}{b\,c}$$

### Por qué el OR es la medida de los casos y controles
En un estudio de casos y controles, el investigador decide cuántos casos y cuántos controles incluye: **no se puede calcular el riesgo** de enfermar, porque la proporción de enfermos la fijó el diseño. Pero el OR de exposición en casos frente a controles es **igual** al OR de enfermedad en expuestos frente a no expuestos, y se puede estimar.

### Cuándo el OR se parece al RR
Si la enfermedad es **rara** (menos de 10% en los grupos), $OR \approx RR$. Si es frecuente, el OR **exagera** la asociación: con riesgos de 0,4 y 0,2, el RR es 2 pero el OR es $\frac{0{,}4/0{,}6}{0{,}2/0{,}8} = 2{,}67$. Reportar un OR como si fuera un RR es un error frecuente en artículos clínicos (Zhang y Yu, 1998).

### Intervalo de confianza (método de Woolf)
$$\mathrm{SE}(\ln OR) = \sqrt{\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d}}$$

### Ejemplo histórico
Doll y Hill (1950) compararon 649 hombres con cáncer de pulmón y 649 controles hospitalarios: 647 casos y 622 controles eran fumadores.
$$OR = \frac{647 \times 27}{2 \times 622} = 14{,}0$$
Una asociación tan fuerte, junto con la consistencia en otros estudios y el gradiente dosis-respuesta, fue el inicio de la evidencia de que el tabaco causa cáncer de pulmón.
"""),
    L(4, 3, "4.3 Medidas de impacto: NNT, riesgo atribuible y fracción atribuible", "lectura", r"""
### En un ensayo clínico
Si el tratamiento **reduce** el riesgo de un evento:
| Medida | Fórmula | Ejemplo: muerte 10% con placebo, 7% con tratamiento |
|---|---|---|
| Reducción absoluta del riesgo (RAR) | $R_0 - R_1$ | 0,10 − 0,07 = 0,03 |
| Reducción relativa del riesgo (RRR) | $1 - RR$ | 1 − 0,7 = 30% |
| **Número necesario a tratar (NNT)** | $1/RAR$ | 1/0,03 = 33,3 → 34 |

Hay que tratar a **34 pacientes** para evitar una muerte. Para efectos adversos se calcula el **número necesario para dañar (NND)**.

### La trampa de la reducción relativa
"El medicamento reduce el riesgo en 50%" suena igual si el riesgo baja de 2% a 1% (NNT = 100) que si baja de 40% a 20% (NNT = 5). La publicidad usa la RRR porque impresiona más; las decisiones clínicas necesitan la RAR y el NNT (Gigerenzer et al., 2007). El **riesgo basal** del paciente cambia todo.

### En estudios etiológicos
- **Riesgo atribuible en los expuestos:** $R_1 - R_0$. Casos en los expuestos que se deben a la exposición.
- **Fracción atribuible en los expuestos:** $\frac{R_1 - R_0}{R_1} = \frac{RR - 1}{RR}$. Con RR = 2, la mitad de los casos de los expuestos se debe a la exposición.
- **Fracción atribuible poblacional (FAP):** proporción de **todos** los casos de la población que se evitarían si se eliminara la exposición:
$$FAP = \frac{p_e(RR - 1)}{1 + p_e(RR - 1)}$$
donde $p_e$ es la prevalencia de la exposición en la población.

### Por qué la FAP orienta las políticas
Un factor con RR = 10 pero muy raro ($p_e = 0{,}1\%$) tiene una FAP de 0,9%. Un factor con RR = 1,5 pero muy común ($p_e = 40\%$) tiene una FAP de 16,7%. En salud pública, actuar sobre exposiciones frecuentes de riesgo moderado puede evitar muchos más casos (Rose, 1985).
"""),
    L(4, 4, "4.4 Interpretar las medidas con criterio", "lectura", r"""
### Elegir la medida según el diseño
| Diseño | Medidas válidas |
|---|---|
| Cohorte, ensayo clínico | RR, DR, NNT, OR, razón de tasas, HR |
| Casos y controles | OR (y FAP con la prevalencia de exposición en los controles) |
| Transversal | Razón de prevalencias (RP), OR de prevalencia |

### Significancia frente a relevancia
- Un RR de 1,08 con IC (1,03; 1,13) en un estudio de 500.000 personas es estadísticamente significativo pero puede ser clínicamente trivial, y fácil de explicar por una pequeña confusión residual.
- Un RR de 3 con IC (0,8; 11) en un estudio de 60 personas no es significativo, pero el estudio no puede descartar un efecto grande: es **impreciso**, no negativo.

### Asociaciones débiles en estudios observacionales
Las asociaciones observacionales con RR entre 0,7 y 1,5 son especialmente vulnerables a la confusión y a los sesgos. Muchas no se confirmaron en ensayos aleatorizados (el caso clásico: la terapia hormonal de reemplazo parecía proteger del infarto en cohortes y no lo hizo en el ensayo Women's Health Initiative, 2002).

### El valor E
VanderWeele y Ding (2017) propusieron el **valor E**: la fuerza mínima de asociación que un confusor no medido tendría que tener con la exposición y con el desenlace para explicar por completo un RR observado:
$$E = RR + \sqrt{RR(RR - 1)}$$
Con RR = 2, $E = 3{,}41$: un confusor tendría que triplicar tanto la exposición como el desenlace para anular la asociación. Con RR = 1,2, bastaría un confusor con fuerza de 1,69.

### Comunicar los resultados
Reportar siempre: la medida, su intervalo de confianza, el riesgo basal, y la diferencia absoluta o el NNT.
"""),
    L(4, 5, "4.5 Práctica: tabaco y cáncer de pulmón en ocho ciudades", "practica", SETUP + r"""
### Enunciado
La base `china_smoking` (Liu, 1992; incluida en statsmodels) tiene un estudio de **casos y controles** de cáncer de pulmón en 8 ciudades de China, con el número de fumadores y no fumadores entre los casos y entre los controles.
1. Construye la tabla 2 × 2 de Beijing y calcula el OR con su IC del 95%.
2. Calcula el OR de cada ciudad y el OR **crudo** sumando todas las ciudades.
3. ¿Por qué no se puede calcular el riesgo relativo con estos datos?
4. **Ensayo clínico (ilustrativo):** muerte 10% con placebo y 7% con tratamiento, 1.500 pacientes por grupo. Calcula RR, RRR, RAR, NNT y el IC del RR.

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.contingency_tables import Table2x2

d = sm.datasets.china_smoking.load_pandas().data
d.columns = ["fuma_caso", "fuma_control", "nofuma_caso", "nofuma_control"]

def tabla(fila):
    return np.array([[fila.fuma_caso, fila.fuma_control], [fila.nofuma_caso, fila.nofuma_control]])

t = Table2x2(tabla(d.loc["Beijing"]))
print("Beijing:\n", tabla(d.loc["Beijing"]))
print("OR =", round(t.oddsratio, 3), "| IC 95%:", np.round(t.oddsratio_confint(), 3))

d["OR"] = (d.fuma_caso * d.nofuma_control) / (d.fuma_control * d.nofuma_caso)
print("\nOR por ciudad:\n", d["OR"].round(3).to_string())
total = d[["fuma_caso", "fuma_control", "nofuma_caso", "nofuma_control"]].sum()
or_crudo = total.fuma_caso * total.nofuma_control / (total.fuma_control * total.nofuma_caso)
print("OR crudo (todas las ciudades sumadas):", round(or_crudo, 3))

a, n1, c, n0 = 105, 1500, 150, 1500           # muertes y total: tratamiento, placebo
r1, r0 = a / n1, c / n0
rr = r1 / r0
se = np.sqrt(1 / a - 1 / n1 + 1 / c - 1 / n0)
print(f"\nEnsayo: RR = {rr:.3f} | IC 95% ({np.exp(np.log(rr) - 1.96 * se):.3f}; {np.exp(np.log(rr) + 1.96 * se):.3f})")
print(f"RRR = {100 * (1 - rr):.1f}% | RAR = {r0 - r1:.3f} | NNT = {np.ceil(1 / (r0 - r1)):.0f}")
```

**Interpretación:** en todas las ciudades el OR es mayor que 1: los casos de cáncer de pulmón tienen más chance de haber fumado que los controles. El OR crudo resume todas las ciudades, pero sumar tablas de poblaciones distintas puede distorsionar la asociación si las ciudades difieren a la vez en tabaquismo y en la proporción de casos; en el Módulo 8 se combinan correctamente con el método de Mantel-Haenszel. El RR no se puede calcular porque el número de casos y de controles lo fijó el diseño. En el ensayo, una reducción relativa del 30% equivale a tratar a 34 pacientes para evitar una muerte.
"""),
    quiz(4, 6, "Quiz Módulo 4", [
        Q("En una cohorte, 20 de 200 expuestos y 10 de 400 no expuestos enferman. El RR es:", ["2", "4", "0,25", "10"], 1, "0,10 / 0,025 = 4."),
        Q("En un estudio de casos y controles, la medida de asociación válida es:", ["El riesgo relativo", "La razón de odds", "La incidencia", "El NNT"], 1, ""),
        Q("Si un tratamiento baja el riesgo de 5% a 4%, el NNT es:", ["20", "25", "100", "1"], 2, "RAR = 0,01."),
        Q("Con una enfermedad frecuente, el OR comparado con el RR:", ["Es igual", "Exagera la asociación", "La subestima siempre", "No se puede calcular"], 1, ""),
        Q("La fracción atribuible poblacional depende del RR y de:", ["La letalidad", "La prevalencia de la exposición", "El tamaño de muestra", "El valor p"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 5
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5 (Básico): Evaluación de Pruebas Diagnósticas", [
    L(5, 1, "5.1 Sensibilidad y especificidad", "lectura", r"""
### La tabla de la prueba diagnóstica
Se compara la prueba con un **patrón de referencia** (*gold standard*): biopsia, cultivo, seguimiento clínico.
| | Enfermos | Sanos |
|---|---|---|
| **Prueba positiva** | VP | FP |
| **Prueba negativa** | FN | VN |

### Las dos propiedades de la prueba
$$\text{Sensibilidad} = \frac{VP}{VP + FN} \qquad \text{Especificidad} = \frac{VN}{VN + FP}$$
- **Sensibilidad:** capacidad de detectar a los enfermos. Una prueba muy sensible, si sale **negativa**, descarta la enfermedad (*SnNout*).
- **Especificidad:** capacidad de reconocer a los sanos. Una prueba muy específica, si sale **positiva**, confirma la enfermedad (*SpPin*).

### Ejemplo
Una prueba rápida para una infección se aplica a 200 personas con diagnóstico por cultivo: 80 infectadas y 120 sanas. La prueba es positiva en 72 infectadas y en 12 sanas.
| | Infectados | Sanos |
|---|---|---|
| Positiva | 72 | 12 |
| Negativa | 8 | 108 |
Sensibilidad $= 72/80 = 90\%$; especificidad $= 108/120 = 90\%$.

### Sensibilidad y especificidad no dependen de la prevalencia...
...en principio, porque se calculan **dentro** de los enfermos y **dentro** de los sanos. En la práctica pueden cambiar con el **espectro** de pacientes: una prueba evaluada en pacientes muy graves frente a voluntarios sanos parece mejor de lo que funcionará en la consulta, donde los casos son leves y los sanos tienen otras enfermedades parecidas (sesgo de espectro; Ransohoff y Feinstein, 1978).

### Equilibrio
Si la prueba da un valor continuo (glucemia, PSA, troponina), mover el **punto de corte** cambia ambas: bajar el corte sube la sensibilidad y baja la especificidad.
"""),
    L(5, 2, "5.2 Valores predictivos y razones de verosimilitud", "lectura", r"""
### Lo que necesita el clínico
El paciente no pregunta "¿qué tan sensible es la prueba?", sino "**me salió positiva, ¿estoy enfermo?**".
$$VPP = \frac{VP}{VP + FP} \qquad VPN = \frac{VN}{VN + FN}$$

### Los valores predictivos sí dependen de la prevalencia
Con sensibilidad y especificidad de 90%, en 10.000 personas:
| Prevalencia | VPP | VPN |
|---|---|---|
| 40% (consulta especializada) | 85,7% | 93,1% |
| 5% (tamizaje poblacional) | 32,1% | 99,4% |
| 1% | 8,3% | 99,9% |

La misma prueba, en tamizaje masivo, produce mayoría de falsos positivos. Es el teorema de Bayes (curso de Estadística Aplicada, 6.4).

### Razones de verosimilitud (LR)
Resumen la prueba sin depender de la prevalencia y permiten actualizar la probabilidad de cada paciente:
$$LR^+ = \frac{\text{sensibilidad}}{1 - \text{especificidad}} \qquad LR^- = \frac{1 - \text{sensibilidad}}{\text{especificidad}}$$
| $LR^+$ | Cambio en la probabilidad |
|---|---|
| > 10 | Grande: casi confirma |
| 5 – 10 | Moderado |
| 2 – 5 | Pequeño |
| 1 | Ninguno |

### Actualizar con odds
$$\text{odds posprueba} = \text{odds preprueba} \times LR$$
*Ejemplo:* probabilidad clínica previa de 20% (odds 0,25). Con $LR^+ = 9$: odds posprueba $= 2{,}25$, es decir, probabilidad $2{,}25/3{,}25 = 69\%$. El **nomograma de Fagan** hace esta cuenta con una regla.

Combinar varias pruebas multiplicando sus LR solo es válido si son condicionalmente independientes, algo que rara vez se cumple del todo.
"""),
    L(5, 3, "5.3 Curva ROC y elección del punto de corte", "lectura", r"""
### Pruebas con resultado continuo
Para un biomarcador (por ejemplo, el tamaño de un tumor en la imagen o el nivel de un marcador en sangre), cada punto de corte produce un par (sensibilidad, especificidad). La **curva ROC** los grafica todos: sensibilidad en el eje vertical y $1 -$ especificidad en el horizontal.

### Área bajo la curva (AUC)
Probabilidad de que un enfermo elegido al azar tenga un valor más alto (más anormal) que un sano elegido al azar.
| AUC | Capacidad discriminativa |
|---|---|
| 0,5 | Ninguna |
| 0,7 – 0,8 | Aceptable |
| 0,8 – 0,9 | Buena |
| > 0,9 | Excelente |

### Elegir el punto de corte
- **Índice de Youden:** $J = \text{sensibilidad} + \text{especificidad} - 1$. El corte que lo maximiza es el punto de la curva más alejado de la diagonal.
- **Según las consecuencias:** si dejar pasar un enfermo es grave y el tratamiento es seguro (tamizaje neonatal), se privilegia la sensibilidad. Si un falso positivo lleva a una cirugía, se privilegia la especificidad.
- **Según la prevalencia y los costos:** el corte óptimo en una población de alto riesgo no es el mismo que en tamizaje masivo.

### Comparar pruebas
Dos pruebas aplicadas a los mismos pacientes se comparan con la prueba de **DeLong** para AUC correlacionadas. Una diferencia de AUC de 0,02 puede ser estadísticamente significativa y clínicamente irrelevante.

### Guía de reporte
Los estudios de exactitud diagnóstica se reportan con **STARD** (Bossuyt et al., 2015): cómo se seleccionaron los pacientes, si el patrón de referencia se aplicó a todos, si quien leía la prueba conocía el diagnóstico.
"""),
    L(5, 4, "5.4 Concordancia: kappa y Bland-Altman", "lectura", r"""
### Concordancia en variables categóricas: el kappa de Cohen
Dos radiólogos leen las mismas 100 radiografías. Coinciden en 85. ¿Es buena concordancia? Depende de cuánto coincidirían **por azar**.
$$\kappa = \frac{p_o - p_e}{1 - p_e}$$
- $p_o$: proporción de acuerdo observado.
- $p_e$: acuerdo esperado por azar (a partir de los totales de cada lector).

*Ejemplo:* acuerdo observado 0,85. Si cada lector clasifica 30% como anormal, el acuerdo esperado por azar es $0{,}3^2 + 0{,}7^2 = 0{,}58$, y $\kappa = (0{,}85 - 0{,}58)/(1 - 0{,}58) = 0{,}64$.

| $\kappa$ | Concordancia (Landis y Koch, 1977) |
|---|---|
| < 0,20 | Pobre |
| 0,21 – 0,40 | Débil |
| 0,41 – 0,60 | Moderada |
| 0,61 – 0,80 | Buena |
| > 0,80 | Muy buena |

Para escalas ordinales (grados de severidad) se usa el **kappa ponderado**, que castiga menos los desacuerdos de una sola categoría.

### Concordancia en variables continuas: Bland-Altman
Un tensiómetro digital nuevo y uno de referencia miden la presión de 80 pacientes. La **correlación** entre ambos puede ser 0,95 y aun así los aparatos no ser intercambiables: la correlación mide asociación, no acuerdo. Si un aparato siempre marca 10 mmHg más, la correlación es perfecta y el acuerdo es malo.

El método de **Bland y Altman (1986)**:
1. Para cada paciente, calcular la **diferencia** entre los dos métodos y su **promedio**.
2. Graficar diferencia contra promedio.
3. Calcular el **sesgo** (media de las diferencias) y los **límites de acuerdo**: sesgo $\pm 1{,}96 \times$ DE de las diferencias.

Si los límites de acuerdo son clínicamente aceptables (por ejemplo, ±5 mmHg), los métodos son intercambiables. Esa decisión es clínica, no estadística.
"""),
    L(5, 5, "5.5 Práctica: evaluar una prueba diagnóstica", "practica", SETUP + r"""
### Enunciado
Con la base *Breast Cancer Wisconsin* (569 tumores con diagnóstico por biopsia), usa el **radio medio** del tumor medido en la imagen como prueba diagnóstica de malignidad.
1. Con el punto de corte de 15, calcula sensibilidad, especificidad, VPP, VPN, LR+ y LR−.
2. Calcula el AUC y el punto de corte que maximiza el índice de Youden.
3. Recalcula el VPP si la prueba se usara en una población con prevalencia de malignidad de 5%.
4. **Concordancia:** simula dos lectores que clasifican 200 imágenes y calcula el kappa. **Bland-Altman:** simula dos tensiómetros en 80 pacientes y calcula el sesgo y los límites de acuerdo.

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import roc_auc_score, roc_curve, cohen_kappa_score
import matplotlib.pyplot as plt

d = load_breast_cancer()
radio = d.data[:, list(d.feature_names).index("mean radius")]
maligno = (d.target == 0).astype(int)
print("Tumores:", len(maligno), "| malignos:", maligno.sum(), f"| prevalencia: {maligno.mean():.3f}")

pos = radio >= 15
vp = np.sum(pos & (maligno == 1)); fn = np.sum(~pos & (maligno == 1))
fp = np.sum(pos & (maligno == 0)); vn = np.sum(~pos & (maligno == 0))
sens, esp = vp / (vp + fn), vn / (vn + fp)
print(f"Corte 15: VP={vp} FN={fn} FP={fp} VN={vn}")
print(f"Sensibilidad = {sens:.4f} | especificidad = {esp:.4f} | VPP = {vp / (vp + fp):.4f} | VPN = {vn / (vn + fn):.4f}")
print(f"LR+ = {sens / (1 - esp):.3f} | LR− = {(1 - sens) / esp:.4f}")

auc = roc_auc_score(maligno, radio)
fpr, tpr, cortes = roc_curve(maligno, radio)
j = np.argmax(tpr - fpr)
print(f"\nAUC = {auc:.4f} | corte de Youden = {cortes[j]:.2f} (sens {tpr[j]:.3f}, esp {1 - fpr[j]:.3f})")

prev = 0.05
vpp5 = sens * prev / (sens * prev + (1 - esp) * (1 - prev))
print(f"VPP con prevalencia 5%: {vpp5:.4f}")

rng = np.random.default_rng(5)
verdad = rng.binomial(1, 0.3, 200)
lector1 = np.where(rng.random(200) < 0.9, verdad, 1 - verdad)
lector2 = np.where(rng.random(200) < 0.85, verdad, 1 - verdad)
print(f"\nAcuerdo observado = {np.mean(lector1 == lector2):.3f} | kappa = {cohen_kappa_score(lector1, lector2):.3f}")

real = rng.normal(130, 18, 80)
a = real + rng.normal(0, 3, 80)
b = real + 4 + rng.normal(0, 4, 80)
dif, prom = b - a, (a + b) / 2
sesgo, de = dif.mean(), dif.std(ddof=1)
print(f"Correlación entre aparatos = {np.corrcoef(a, b)[0, 1]:.3f} | sesgo = {sesgo:.2f} mmHg | límites de acuerdo: ({sesgo - 1.96 * de:.2f}; {sesgo + 1.96 * de:.2f})")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(fpr, tpr); ax[0].plot([0, 1], [0, 1], "--", color="gray"); ax[0].scatter(fpr[j], tpr[j], color="red")
ax[0].set_xlabel("1 − especificidad"); ax[0].set_ylabel("Sensibilidad"); ax[0].set_title(f"Curva ROC del radio (AUC = {auc:.3f})")
ax[1].scatter(prom, dif, s=12); ax[1].axhline(sesgo, color="red")
for lim in (sesgo - 1.96 * de, sesgo + 1.96 * de): ax[1].axhline(lim, color="red", ls="--")
ax[1].set_xlabel("Promedio de los dos aparatos (mmHg)"); ax[1].set_ylabel("Diferencia B − A (mmHg)"); ax[1].set_title("Bland-Altman")
plt.show()
```

**Interpretación:** el radio del tumor discrimina muy bien (AUC cercano a 0,94). Con el corte de 15 la especificidad es alta (96%) pero se escapa casi uno de cada cuatro malignos; el corte de Youden (15,05) prácticamente coincide, así que si se quiere más sensibilidad hay que bajarlo aceptando más falsas alarmas. Con la misma prueba, el VPP cae de 93% a cerca de 52% si se aplica en una población con 5% de prevalencia. En la concordancia, los lectores coinciden en la mayoría de las imágenes, pero el kappa es bastante menor que el acuerdo bruto porque descuenta lo que coincidirían por azar. Los dos tensiómetros tienen una correlación altísima (0,98) y, aun así, el B marca en promedio casi 5 mmHg más y sus límites de acuerdo van de −4 a +14 mmHg: correlación no es acuerdo, y esos aparatos no serían intercambiables en la consulta.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("Una prueba muy sensible con resultado negativo:", ["Confirma la enfermedad", "Ayuda a descartar la enfermedad", "No aporta nada", "Indica falso positivo"], 1, ""),
        Q("Al aplicar la misma prueba en una población con menor prevalencia, el VPP:", ["Aumenta", "Disminuye", "No cambia", "Se vuelve 1"], 1, ""),
        Q("Con sensibilidad 80% y especificidad 95%, el LR+ es:", ["0,84", "16", "4", "1,25"], 1, "0,80 / 0,05 = 16."),
        Q("El índice de Youden es:", ["Sensibilidad × especificidad", "Sensibilidad + especificidad − 1", "VPP − VPN", "AUC − 0,5"], 1, ""),
        Q("Dos métodos de medición con correlación 0,98:", ["Son intercambiables", "Pueden tener mal acuerdo; hay que usar Bland-Altman", "Tienen kappa de 0,98", "No se pueden comparar"], 1, ""),
    ]),
])

MODULES = [M1, M2, M3, M4, M5]
