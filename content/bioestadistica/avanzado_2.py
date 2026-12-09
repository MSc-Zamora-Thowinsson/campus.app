"""Nivel avanzado (II): Módulos 15 y 16 (metaanálisis, faltantes, propensión y proyecto integrador)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 15
# ---------------------------------------------------------------------------
M15 = module(15, "Módulo 15 (Avanzado): Revisiones Sistemáticas y Metaanálisis", [
    L(15, 1, "15.1 De la revisión narrativa a la revisión sistemática", "lectura", r"""
### El problema de la revisión narrativa
Un experto elige los estudios que conoce o que apoyan su opinión y los resume. No es reproducible y está expuesta a sesgos de selección.

### La revisión sistemática
Responde una pregunta precisa con un método **explícito, exhaustivo y reproducible**:
1. **Pregunta PICO:** Población, Intervención, Comparación, Desenlace (*Outcome*).
2. **Protocolo registrado** antes de empezar (en PROSPERO).
3. **Búsqueda exhaustiva** en varias bases (PubMed/MEDLINE, Embase, Cochrane CENTRAL, LILACS para la literatura latinoamericana), registros de ensayos y literatura gris.
4. **Selección** de estudios por dos revisores independientes, con criterios previos.
5. **Extracción** de datos por duplicado.
6. **Evaluación del riesgo de sesgo** de cada estudio: RoB 2 para ensayos, ROBINS-I para estudios no aleatorizados, QUADAS-2 para pruebas diagnósticas.
7. **Síntesis:** cualitativa y, si los estudios son suficientemente parecidos, cuantitativa (metaanálisis).
8. **Certeza de la evidencia** con GRADE (15.4).

### PRISMA 2020
La guía de reporte de revisiones sistemáticas (Page et al., 2021): una lista de 27 ítems y un diagrama de flujo que muestra los registros identificados, los duplicados eliminados, los estudios revisados por título y resumen, los evaluados en texto completo (con los motivos de exclusión) y los incluidos.

### El metaanálisis
Es la combinación **estadística** de los resultados de varios estudios en un único estimador con su IC. Aumenta la precisión y permite explorar por qué los resultados difieren. Pero un metaanálisis de estudios sesgados produce un resultado sesgado y **muy preciso**: "basura entra, basura sale" (Eysenck, 1978).
"""),
    L(15, 2, "15.2 Efectos fijos y efectos aleatorios", "lectura", r"""
### La idea común
Cada estudio $i$ aporta una estimación $\hat{\theta}_i$ (por ejemplo, el logaritmo del OR) con su varianza $v_i$. Se combinan con un **promedio ponderado por la inversa de la varianza**: los estudios más precisos pesan más.
$$\hat{\theta} = \frac{\sum w_i \hat{\theta}_i}{\sum w_i}, \qquad w_i = \frac{1}{v_i}, \qquad \mathrm{SE}(\hat{\theta}) = \frac{1}{\sqrt{\sum w_i}}$$

Se trabaja en escala **logarítmica** para OR, RR y HR, y al final se exponencia.

### Efecto fijo (común)
Supone que todos los estudios estiman **el mismo** efecto verdadero y que difieren solo por azar. Pregunta: ¿cuál es ese efecto común?

### Efectos aleatorios (DerSimonian y Laird, 1986)
Supone que cada estudio tiene su propio efecto verdadero (por diferencias en pacientes, dosis, seguimiento) y que esos efectos varían alrededor de una media con varianza $\tau^2$. Los pesos se vuelven
$$w_i^* = \frac{1}{v_i + \tau^2}$$
lo que da relativamente **más peso a los estudios pequeños** y un IC **más ancho**. Pregunta: ¿cuál es el efecto **promedio** en la distribución de efectos?

### ¿Cuál usar?
| Situación | Recomendación |
|---|---|
| Estudios casi idénticos (misma población, protocolo) | Efecto fijo es defendible |
| Estudios con diferencias clínicas razonables | Efectos aleatorios |
| Pocos estudios (menos de 5) | $\tau^2$ se estima muy mal; considerar el método de Hartung-Knapp para el IC |

DerSimonian-Laird subestima la incertidumbre con pocos estudios; el estimador REML de $\tau^2$ con el ajuste de Hartung-Knapp-Sidik-Jonkman es la alternativa recomendada actualmente (IntHout, Ioannidis y Borm, 2014).

### El gráfico de bosque (*forest plot*)
Cada estudio es un cuadrado (tamaño proporcional a su peso) con una línea horizontal para su IC; el resultado combinado es un rombo. La línea vertical marca la ausencia de efecto (OR = 1).
"""),
    L(15, 3, "15.3 Heterogeneidad y sesgo de publicación", "lectura", r"""
### Medir la heterogeneidad
- **Q de Cochran:** $Q = \sum w_i(\hat{\theta}_i - \hat{\theta})^2$, que bajo homogeneidad sigue una $\chi^2_{k-1}$. Tiene poca potencia con pocos estudios.
- **$I^2$** (Higgins y Thompson, 2002): el porcentaje de la variabilidad entre estudios que se debe a heterogeneidad real y no al azar:
$$I^2 = \max\left(0, \frac{Q - (k - 1)}{Q}\right) \times 100\%$$
Referencias orientativas: 25% baja, 50% moderada, 75% alta. $I^2$ es una proporción, no una medida absoluta: con estudios muy grandes, diferencias pequeñas dan $I^2$ alto.
- **$\tau^2$** y el **intervalo de predicción**: el rango en el que estaría el efecto de un **nuevo** estudio. Es más informativo para la práctica que el IC del efecto promedio.

### Explorar la heterogeneidad
- **Análisis de subgrupos** (por calidad del estudio, población, dosis), definidos de antemano.
- **Metarregresión:** el efecto de cada estudio como desenlace y sus características como predictoras. Con pocos estudios, pura especulación.
- **Análisis de sensibilidad:** excluir los estudios con alto riesgo de sesgo o uno a la vez (*leave-one-out*).

### Sesgo de publicación
Los estudios con resultados "positivos" se publican más, más rápido y en mejores revistas. El metaanálisis de lo publicado sobrestima el efecto. El caso de la reboxetina es emblemático: los datos no publicados en manos del fabricante mostraban que el antidepresivo no superaba al placebo (Eyding et al., 2010).

### Cómo detectarlo
- **Gráfico de embudo** (*funnel plot*): el efecto de cada estudio frente a su precisión. Sin sesgo, tiene forma de embudo simétrico; si faltan los estudios pequeños con resultados nulos, se ve asimétrico.
- **Prueba de Egger:** regresión que evalúa la asimetría. Con menos de 10 estudios no tiene potencia suficiente.
- La asimetría también puede deberse a heterogeneidad real o a que los estudios pequeños son de peor calidad.

La mejor prevención es el **registro obligatorio** de los ensayos y la búsqueda de estudios no publicados.
"""),
    L(15, 4, "15.4 GRADE: calificar la certeza de la evidencia", "lectura", r"""
### Qué es GRADE
*Grading of Recommendations Assessment, Development and Evaluation*: el sistema más usado en el mundo para calificar la **certeza** de un conjunto de evidencia y la **fuerza** de las recomendaciones. Lo usan la OMS, Cochrane, NICE y el Ministerio de Salud de Colombia en sus guías de práctica clínica (con el Instituto de Evaluación Tecnológica en Salud, IETS).

### Cuatro niveles de certeza
| Nivel | Significado |
|---|---|
| **Alta** | Es muy poco probable que nueva investigación cambie la estimación |
| **Moderada** | Nueva investigación probablemente tendrá un impacto importante |
| **Baja** | Es muy probable que nueva investigación cambie la estimación |
| **Muy baja** | Cualquier estimación es muy incierta |

### El punto de partida
Los ensayos aleatorizados empiezan en **alta**; los estudios observacionales, en **baja**.

### Cinco razones para bajar
1. **Riesgo de sesgo** de los estudios.
2. **Inconsistencia:** heterogeneidad no explicada.
3. **Evidencia indirecta:** otra población, otra intervención o desenlaces sustitutos.
4. **Imprecisión:** IC amplios, pocos eventos.
5. **Sesgo de publicación.**

### Tres razones para subir (en estudios observacionales)
1. Efecto **muy grande** (RR > 2 o > 5).
2. **Gradiente dosis-respuesta.**
3. Todos los confusores plausibles **reducirían** el efecto observado.

### Tabla de resumen de hallazgos
Presenta, para cada desenlace importante, el riesgo en el grupo control, el riesgo con la intervención, el efecto relativo con su IC, el número de participantes y estudios, y la certeza GRADE. Es el formato que leen los tomadores de decisiones.

### De la evidencia a la recomendación
La fuerza de una recomendación (fuerte o condicional) depende de la certeza, del balance entre beneficios y daños, de los valores de los pacientes, de los costos y de la factibilidad. Puede haber una recomendación fuerte con evidencia baja (cuando el daño potencial es grave) y una condicional con evidencia alta.
"""),
    L(15, 5, "15.5 Práctica: metaanálisis de tabaquismo y cáncer de pulmón", "practica", SETUP + r"""
### Enunciado
Trata las 8 ciudades de `china_smoking` como 8 estudios de casos y controles.
1. Calcula el logaritmo del OR y su error estándar en cada estudio.
2. Combínalos con efecto fijo y con efectos aleatorios (DerSimonian-Laird). Reporta $Q$, $I^2$ y $\tau^2$.
3. Calcula el intervalo de predicción.
4. Dibuja el gráfico de bosque y el de embudo, y aplica la prueba de Egger.

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
import matplotlib.pyplot as plt

d = sm.datasets.china_smoking.load_pandas().data
a, b, c, e = [d.iloc[:, i].astype(float).values for i in range(4)]
y = np.log(a * e / (b * c))
v = 1 / a + 1 / b + 1 / c + 1 / e
se = np.sqrt(v)
k = len(y)

w = 1 / v
fijo = np.sum(w * y) / w.sum(); se_f = 1 / np.sqrt(w.sum())
Q = np.sum(w * (y - fijo) ** 2)
I2 = max(0, (Q - (k - 1)) / Q)
tau2 = max(0, (Q - (k - 1)) / (w.sum() - np.sum(w ** 2) / w.sum()))
ws = 1 / (v + tau2)
alea = np.sum(ws * y) / ws.sum(); se_a = 1 / np.sqrt(ws.sum())

print(pd.DataFrame({"OR": np.exp(y), "IC inf": np.exp(y - 1.96 * se), "IC sup": np.exp(y + 1.96 * se), "peso fijo %": 100 * w / w.sum()}, index=d.index).round(3))
print(f"\nEfecto fijo:        OR = {np.exp(fijo):.3f} | IC 95% ({np.exp(fijo - 1.96 * se_f):.3f}; {np.exp(fijo + 1.96 * se_f):.3f})")
print(f"Efectos aleatorios: OR = {np.exp(alea):.3f} | IC 95% ({np.exp(alea - 1.96 * se_a):.3f}; {np.exp(alea + 1.96 * se_a):.3f})")
print(f"Q = {Q:.2f} (gl = {k - 1}, p = {stats.chi2.sf(Q, k - 1):.3f}) | I² = {100 * I2:.1f}% | τ² = {tau2:.4f}")
t = stats.t.ppf(0.975, k - 2)
pi = np.sqrt(tau2 + se_a ** 2)
print(f"Intervalo de predicción 95%: ({np.exp(alea - t * pi):.3f}; {np.exp(alea + t * pi):.3f})")

egger = sm.OLS(y / se, sm.add_constant(1 / se)).fit()
print(f"Egger: intercepto = {egger.params[0]:.3f} | p = {egger.pvalues[0]:.3f}")

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
pos = np.arange(k, 0, -1)
ax[0].errorbar(np.exp(y), pos, xerr=[np.exp(y) - np.exp(y - 1.96 * se), np.exp(y + 1.96 * se) - np.exp(y)], fmt="none", color="gray")
ax[0].scatter(np.exp(y), pos, s=300 * w / w.max(), marker="s", color="#1f77b4")
ax[0].scatter([np.exp(alea)], [0], marker="D", s=120, color="#d62728")
ax[0].axvline(1, color="black", lw=0.8); ax[0].set_xscale("log")
ax[0].set_yticks(list(pos) + [0]); ax[0].set_yticklabels(list(d.index) + ["Combinado (aleatorios)"])
ax[0].set_xlabel("OR (escala log)"); ax[0].set_title("Gráfico de bosque")
ax[1].scatter(y, se); ax[1].invert_yaxis(); ax[1].axvline(fijo, color="red")
s = np.linspace(0, se.max() * 1.1, 50)
ax[1].plot(fijo - 1.96 * s, s, "--", color="gray"); ax[1].plot(fijo + 1.96 * s, s, "--", color="gray")
ax[1].set_xlabel("ln(OR)"); ax[1].set_ylabel("Error estándar"); ax[1].set_title("Gráfico de embudo")
plt.tight_layout(); plt.show()
```

**Interpretación:** las 8 ciudades muestran OR entre aproximadamente 1,6 y 2,9, todos mayores que 1. Shanghái y Shenyang, con miles de participantes, concentran la mayor parte del peso. El OR combinado es 2,17 (IC 95%: 1,98 a 2,38) y no hay heterogeneidad detectable ($Q$ = 5,2 con 7 grados de libertad, menor que lo esperado por azar, así que $I^2 = 0\%$), coherente con la prueba de Breslow-Day del Módulo 8. Con $\tau^2 = 0$, efectos fijos y aleatorios dan exactamente lo mismo, y el intervalo de predicción (1,94 a 2,44) indica que un estudio en otra ciudad muy probablemente también encontraría una asociación positiva. Fíjese además en que el combinado coincide con el OR de Mantel-Haenszel del Módulo 8: son dos caminos hacia el mismo resumen. La prueba de Egger con 8 estudios tiene muy poca potencia: su resultado no permite descartar ni confirmar sesgo de publicación.
"""),
    quiz(15, 6, "Quiz Módulo 15", [
        Q("En un metaanálisis con efectos aleatorios, frente al de efecto fijo:", ["Los estudios grandes pesan más", "El IC es más ancho y los estudios pequeños pesan relativamente más", "No se calcula τ²", "Se ignora la heterogeneidad"], 1, ""),
        Q("Un I² de 80% indica:", ["Heterogeneidad baja", "Heterogeneidad alta", "Ausencia de efecto", "Sesgo de publicación"], 1, ""),
        Q("La guía para reportar revisiones sistemáticas es:", ["CONSORT", "PRISMA 2020", "STARD", "STROBE"], 1, ""),
        Q("En GRADE, los ensayos aleatorizados empiezan con certeza:", ["Baja", "Moderada", "Alta", "Muy baja"], 2, ""),
        Q("Un gráfico de embudo asimétrico puede deberse a:", ["Solo sesgo de publicación", "Sesgo de publicación, heterogeneidad o peor calidad de los estudios pequeños", "Un error de cálculo", "Efectos fijos"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 16
# ---------------------------------------------------------------------------
M16 = module(16, "Módulo 16 (Avanzado): Datos Faltantes, Puntaje de Propensión y Proyecto Integrador", [
    L(16, 1, "16.1 Imputación múltiple", "lectura", r"""
### Por qué no basta con los casos completos
Con datos **MAR** (Módulo 2), analizar solo los casos completos puede sesgar los resultados y siempre desperdicia información. Imputar una sola vez (con la media o con una regresión) trata los valores inventados como si fueran observados: los errores estándar quedan **demasiado pequeños**.

### La imputación múltiple (Rubin, 1987)
1. **Imputar** $m$ veces (habitualmente 20 o más) cada valor faltante, sacando valores al azar de su distribución predictiva dados los demás datos. Cada conjunto imputado es plausible y distinto.
2. **Analizar** cada conjunto con el modelo de interés.
3. **Combinar** con las **reglas de Rubin**:
$$\bar{Q} = \frac{1}{m}\sum_{j} \hat{Q}_j, \qquad T = \bar{U} + \left(1 + \frac{1}{m}\right)B$$
donde $\bar{U}$ es la varianza promedio dentro de cada imputación y $B$ la varianza **entre** imputaciones. Esta última agrega la incertidumbre por no conocer los valores faltantes.

### MICE: ecuaciones encadenadas
El método más usado: se imputa cada variable con su propio modelo (lineal, logístico, ordinal) a partir de las demás, en ciclos, hasta que se estabiliza (van Buuren, 2018).

### Reglas de buena práctica (Sterne et al., 2009)
- El modelo de imputación debe incluir el **desenlace** y todas las variables del modelo de análisis (omitir el desenlace sesga los coeficientes hacia cero).
- Incluir **variables auxiliares** que predigan la falta de datos o los valores faltantes.
- Respetar interacciones y transformaciones del modelo de análisis.
- Reportar cuántos datos faltaban en cada variable y comparar con el análisis de casos completos.
- Si los datos son **MNAR**, ninguna imputación estándar lo resuelve: se hacen **análisis de sensibilidad** suponiendo distintos escenarios.
"""),
    L(16, 2, "16.2 El puntaje de propensión", "lectura", r"""
### La idea (Rosenbaum y Rubin, 1983)
En un estudio observacional, los tratados y los no tratados difieren en muchas características. El **puntaje de propensión** es la probabilidad de recibir el tratamiento dadas las covariables medidas, $e(X) = P(T = 1 \mid X)$, y se estima habitualmente con regresión logística.

Su propiedad clave: entre personas con el **mismo puntaje**, la distribución de las covariables medidas es la misma en tratados y no tratados, como en un ensayo aleatorizado, **pero solo para las variables medidas**.

### Cuatro formas de usarlo
| Método | Idea |
|---|---|
| **Emparejamiento** | A cada tratado se le busca un no tratado con un puntaje parecido |
| **Estratificación** | Se agrupa por quintiles del puntaje y se combinan los estratos |
| **Ponderación por la inversa de la probabilidad (IPTW)** | Tratados con peso $1/e$, no tratados con $1/(1 - e)$; se crea una "pseudopoblación" balanceada |
| **Ajuste por covariable** | Se incluye el puntaje en el modelo |

### Verificar el balance
El objetivo no es predecir bien el tratamiento, sino **balancear las covariables**. Después de emparejar o ponderar se revisan las **diferencias estandarizadas de medias (SMD)**: todas deberían quedar por debajo de 0,1 (Austin, 2009). El estadístico C del modelo de propensión **no** mide la calidad del balance.

### Supuestos
1. **No hay confusores no medidos** (supuesto fuerte e imposible de verificar con los datos).
2. **Positividad:** todos tienen alguna probabilidad de recibir y de no recibir el tratamiento. Puntajes cercanos a 0 o 1 producen pesos enormes e inestables.
3. Modelo de propensión bien especificado.

### Ventajas y límites
Separa el diseño (lograr balance) del análisis del desenlace y permite ver si los grupos son comparables. Pero no es mágico: ajusta por lo mismo que una regresión bien especificada. La **emulación del ensayo objetivo** (Hernán y Robins, 2016), que diseña el análisis observacional como si fuera un ensayo (criterios de elegibilidad, tiempo cero, estrategias comparadas), evita errores más graves que la elección entre regresión y propensión.
"""),
    L(16, 3, "16.3 Datos correlacionados: modelos mixtos y GEE", "lectura", r"""
### Cuándo los datos no son independientes
- **Medidas repetidas:** la presión arterial del mismo paciente cada mes.
- **Agrupamiento:** pacientes del mismo hospital, estudiantes de la misma escuela, bebés de la misma madre.
- **Pares:** los dos ojos, las dos rodillas.

Ignorar la correlación subestima los errores estándar (en datos agrupados) o desperdicia información (en medidas repetidas).

### Modelos mixtos (efectos aleatorios)
Agregan un efecto aleatorio por paciente o por hospital:
$$Y_{ij} = \beta_0 + \beta_1 X_{ij} + u_j + \varepsilon_{ij}, \qquad u_j \sim N(0, \sigma_u^2)$$
- El **intercepto aleatorio** $u_j$ capta que algunos hospitales tienen sistemáticamente mejores o peores resultados.
- Una **pendiente aleatoria** permite que la evolución en el tiempo varíe por paciente.
- El **coeficiente de correlación intraclase** $\rho = \sigma_u^2/(\sigma_u^2 + \sigma_\varepsilon^2)$ indica qué tan parecidos son los pacientes de un mismo hospital.
- Manejan bien los datos faltantes en medidas repetidas si son MAR (usan todas las mediciones disponibles de cada paciente).

### GEE (ecuaciones de estimación generalizadas)
Estiman el efecto **promedio poblacional** con errores estándar robustos a la correlación, sin modelar explícitamente la variabilidad entre grupos. Son robustas a una mala especificación de la estructura de correlación, pero requieren datos faltantes MCAR para ser válidas sin ajustes.

### Diferencia en la interpretación
| | Modelo mixto | GEE |
|---|---|---|
| Efecto | Condicional (para un paciente o un hospital concreto) | Promedio poblacional |
| Con desenlace continuo | Coinciden | Coinciden |
| Con desenlace binario (logístico) | OR más alejado de 1 | OR más cercano a 1 |

### Ejemplo en salud
Comparar la mortalidad de 30 hospitales ajustando por la gravedad de sus pacientes: un modelo mixto **encoge** hacia la media las estimaciones de los hospitales pequeños, evitando que un hospital con 5 pacientes y 2 muertes aparezca como "el peor del país" por puro azar.
"""),
    L(16, 4, "16.4 Proyecto integrador: análisis de un estudio en salud", "lectura", r"""
### Objetivo
Diseñar y analizar un estudio en salud con datos reales o públicos, aplicando las herramientas del curso, y reportarlo según la guía correspondiente (STROBE, CONSORT o STARD).

### Fuentes de datos sugeridas
- Datos del curso: `bwght2`, `heart`, `china_smoking`, `breast_cancer`.
- **SIVIGILA** (Instituto Nacional de Salud): eventos de notificación obligatoria por semana y municipio.
- **Estadísticas vitales del DANE:** nacimientos y defunciones con causa básica.
- **Encuesta Nacional de Demografía y Salud (ENDS)** y la **ENSIN** (situación nutricional).
- **Datos abiertos de Colombia** (datos.gov.co) y el **Observatorio Nacional de Salud**.

### Entregables
1. **Pregunta y diseño** (PICO o PECO), con el DAG de las variables.
2. **Protocolo breve:** población, variables, desenlace principal, tamaño de muestra o potencia, plan de análisis y consideraciones éticas (categoría de riesgo según la Resolución 8430 de 1993 y manejo de datos según la Ley 1581 de 2012).
3. **Tabla 1** descriptiva por grupos con SMD.
4. **Análisis principal** con el modelo adecuado al desenlace (lineal, logístico, Poisson o Cox) y medidas de efecto con IC.
5. **Análisis de sensibilidad:** al menos uno (casos completos frente a imputación, otro conjunto de confusores, E-value).
6. **Informe** con la lista de verificación de la guía de reporte.

### Rúbrica
| Criterio | Peso |
|---|---|
| Pregunta clara, diseño y DAG coherentes | 15% |
| Calidad y descripción de los datos (incluidos los faltantes) | 15% |
| Elección y aplicación correcta de los métodos | 25% |
| Interpretación clínica (no solo estadística) de los resultados, con IC | 20% |
| Análisis de sensibilidad y discusión de sesgos | 15% |
| Reporte según la guía y consideraciones éticas | 10% |

### Errores que restan puntos
Hablar de "efecto" en un estudio observacional sin discutir la confusión; reportar solo valores p; interpretar el OR como RR con un desenlace frecuente; dicotomizar variables continuas; no informar cuántos datos se perdieron.
"""),
    L(16, 5, "16.5 Práctica: imputación múltiple y puntaje de propensión", "practica", SETUP + r"""
### Enunciado
Con `bwght2`:
1. Cuenta los datos faltantes en las variables del modelo.
2. Estima el efecto de los cigarrillos sobre el peso al nacer con casos completos y con imputación múltiple (MICE, 20 imputaciones).
3. Construye un puntaje de propensión para fumar (sí/no) con edad, educación materna, controles prenatales y edad del padre; revisa el balance con SMD antes y después de ponderar (IPTW).
4. Estima la diferencia de peso al nacer entre hijos de fumadoras y no fumadoras con IPTW y compárala con la diferencia cruda.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.imputation.mice import MICEData, MICE

df = woo.data("bwght2")[["bwght", "cigs", "mage", "meduc", "npvis", "fage", "male"]]
print("Datos faltantes por variable:\n", df.isna().sum()[lambda s: s > 0])

cc = smf.ols("bwght ~ cigs + mage + meduc + npvis + male", df.dropna()).fit()
print(f"\nCasos completos (n = {int(cc.nobs)}): β(cigs) = {cc.params['cigs']:.2f} | SE = {cc.bse['cigs']:.2f}")
np.random.seed(16)
imp = MICEData(df)
res = MICE("bwght ~ cigs + mage + meduc + npvis + male", sm.OLS, imp).fit(n_burnin=10, n_imputations=20)
i = list(res.model.exog_names).index("cigs")
print(f"MICE (n = {len(df)}):          β(cigs) = {res.params[i]:.2f} | SE = {res.bse[i]:.2f}")

d = df.dropna(subset=["cigs", "meduc", "npvis", "fage"]).copy()
d["fuma"] = (d.cigs > 0).astype(int)
cov = ["mage", "meduc", "npvis", "fage"]
ps = smf.logit("fuma ~ " + " + ".join(cov), d).fit(disp=0).predict(d)
d["w"] = np.where(d.fuma == 1, 1 / ps, 1 / (1 - ps))
print(f"\nPuntaje de propensión: rango ({ps.min():.3f}; {ps.max():.3f}) | peso máximo = {d.w.max():.1f}")

def smd(x, t, w=None):
    w = np.ones(len(x)) if w is None else w
    m1, m0 = np.average(x[t == 1], weights=w[t == 1]), np.average(x[t == 0], weights=w[t == 0])
    v1 = np.average((x[t == 1] - m1) ** 2, weights=w[t == 1]); v0 = np.average((x[t == 0] - m0) ** 2, weights=w[t == 0])
    return (m1 - m0) / np.sqrt((v1 + v0) / 2)

print(pd.DataFrame({"SMD antes": [smd(d[c].values, d.fuma.values) for c in cov],
                    "SMD después (IPTW)": [smd(d[c].values, d.fuma.values, d.w.values) for c in cov]}, index=cov).round(3))

crudo = d.loc[d.fuma == 1, "bwght"].mean() - d.loc[d.fuma == 0, "bwght"].mean()
iptw = smf.wls("bwght ~ fuma", d, weights=d.w).fit(cov_type="HC1")
lo, hi = iptw.conf_int().loc["fuma"]
print(f"\nDiferencia cruda: {crudo:.1f} g | IPTW: {iptw.params['fuma']:.1f} g | IC 95% robusto ({lo:.1f}; {hi:.1f})")
```

**Interpretación:** faltan 110 datos de tabaquismo, 68 de controles prenatales y 30 de educación: el análisis de casos completos descarta 193 de los 1.832 nacimientos. Con imputación múltiple el coeficiente del tabaco cambia poco (de −9,8 a −10,7 g por cigarrillo), lo que da tranquilidad sobre ese resultado. Antes de ponderar, las fumadoras eran claramente distintas: más jóvenes y, sobre todo, con menos educación (SMD de −0,61). Después de IPTW el balance mejora mucho, pero la educación materna (−0,12) y la edad del padre (0,10) quedan en el límite de 0,1: en un estudio real habría que mejorar el modelo de propensión (términos no lineales, interacciones) antes de seguir. El peso máximo de 32 indica algunas fumadoras con muy baja probabilidad de fumar, que pesan mucho; conviene revisar la positividad o recortar los pesos. Al ponderar, la diferencia baja de unos 200 g a unos 160 g: una parte de la diferencia cruda se explicaba por las diferencias en educación y edad. Lo que no se midió (nutrición, ingresos, alcohol) sigue sin controlarse.
"""),
    quiz(16, 6, "Quiz Módulo 16", [
        Q("La varianza total en la imputación múltiple incluye:", ["Solo la varianza dentro de cada imputación", "La varianza dentro y la varianza entre imputaciones", "Solo la varianza entre imputaciones", "La varianza de los casos completos"], 1, ""),
        Q("El modelo de imputación debe incluir:", ["Solo las predictoras", "También el desenlace", "Solo variables sin faltantes", "Solo la exposición"], 1, ""),
        Q("Después de ponderar por IPTW, el balance se considera adecuado si las SMD son:", ["Mayores que 0,5", "Menores que 0,1", "Iguales a 1", "Significativas"], 1, ""),
        Q("El supuesto más fuerte del puntaje de propensión es:", ["Normalidad", "Que no hay confusores no medidos", "Homocedasticidad", "Independencia de los errores"], 1, ""),
        Q("Para estimar la mortalidad de hospitales con pocos pacientes conviene:", ["Usar la tasa cruda de cada hospital", "Un modelo mixto que encoge las estimaciones hacia la media", "Eliminar los hospitales pequeños", "Una prueba t"], 1, ""),
    ]),
])

MODULES = [M15, M16]
