"""Nivel intermedio (II): Módulos 9 a 11 (regresión lineal, logística y de Poisson en salud)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 9
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9 (Intermedio): Correlación y Regresión Lineal en Salud", [
    L(9, 1, "9.1 Correlación y regresión simple con variables clínicas", "lectura", r"""
### Correlación
El coeficiente de Pearson $r$ mide la asociación **lineal** entre dos variables continuas (por ejemplo, edad y presión arterial sistólica). El de Spearman, la asociación **monótona**, y es preferible con escalas ordinales o datos asimétricos. Un $r$ alto no indica acuerdo (Módulo 5) ni causalidad.

### Regresión lineal simple
$$Y = \beta_0 + \beta_1 X + \varepsilon$$
*Ejemplo:* en 200 adultos, la regresión de la presión sistólica (mmHg) sobre la edad (años) da
$$\widehat{PAS} = 98{,}4 + 0{,}62 \times \text{edad}$$
- **Pendiente:** por cada año adicional de edad, la presión sistólica es en promedio 0,62 mmHg mayor; por cada **10 años**, 6,2 mmHg. Expresar la pendiente en una unidad clínicamente útil ayuda mucho al lector.
- **Intercepto:** la presión esperada a los 0 años, que no tiene sentido clínico porque está fuera del rango de los datos. Por eso a veces se **centra** la edad (por ejemplo, edad − 50) para que el intercepto sea la presión esperada a los 50 años.

### Inferencia
- IC del 95% de $\beta_1$ y prueba de $H_0: \beta_1 = 0$.
- $R^2$: proporción de la variabilidad de la presión que explica la edad. En biología, $R^2$ de 0,1 a 0,3 son comunes: hay mucha variabilidad individual que la edad no explica, y eso no invalida la asociación.

### Regresión hacia la media en la clínica
Si se selecciona a los pacientes por tener una medición **muy alta** (presión de 170 mmHg en el tamizaje), en la siguiente medición tenderán a tener valores más bajos **aunque no se haga nada**. Muchos "efectos" de intervenciones sin grupo control son solo regresión hacia la media (Barnett, van der Pols y Dobson, 2005). Por eso los estudios necesitan un grupo de comparación.
"""),
    L(9, 2, "9.2 Regresión múltiple: ajustar por confusores", "lectura", r"""
### El modelo
$$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \cdots + \beta_k X_k + \varepsilon$$
Cada $\beta_j$ es la diferencia promedio en $Y$ por unidad de $X_j$ **manteniendo constantes las demás variables del modelo**. Es la generalización de la estratificación del Módulo 8: compara personas "iguales" en las demás variables.

### Crudo frente a ajustado
| Modelo | Efecto de fumar en el peso al nacer |
|---|---|
| Crudo: peso ~ cigarrillos | −11,2 g por cigarrillo diario |
| Ajustado por edad, educación, controles prenatales y sexo del bebé | −10,5 g por cigarrillo diario |

Si el coeficiente cambia poco al ajustar, las variables incluidas no confundían mucho la asociación. Si cambia más de 10%, sí lo hacían. Ojo: que no cambie con los confusores **medidos** no descarta confusores **no medidos**.

### ¿Qué variables incluir?
- Las que el **DAG** (Módulo 8) señala como confusores.
- Variables que predicen fuertemente el desenlace, aunque no confundan: reducen el ruido y aumentan la precisión.
- **No** incluir mediadores ni colisionadores si se busca el efecto total.
- **No** elegir variables por su valor p ("paso a paso"): produce modelos inestables y valores p engañosos (Harrell, 2015).

### Cuántas variables caben
Una regla práctica: al menos **10 a 20 observaciones por cada parámetro** del modelo en regresión lineal. Con 60 pacientes, un modelo con 15 variables memoriza el ruido y no se reproducirá en otra muestra.

### Explicación frente a predicción
- **Explicativo (etiológico):** interesa un coeficiente (el efecto del tabaco) sin sesgo; las variables se eligen por razones causales.
- **Predictivo (pronóstico):** interesa predecir bien a pacientes nuevos; se evalúa con validación y las variables se eligen por su aporte predictivo. Mezclar ambos objetivos genera confusión en la interpretación.
"""),
    L(9, 3, "9.3 Variables categóricas, interacciones y relaciones no lineales", "lectura", r"""
### Variables categóricas
Se codifican con **indicadoras** (0/1) y una categoría de referencia. Para el estado nutricional (bajo peso, normal, sobrepeso, obesidad), con "normal" como referencia, cada coeficiente es la diferencia promedio frente a las personas con peso normal.

### Interacción (modificación de efecto)
Si se sospecha que el efecto del tabaco en el peso al nacer es distinto en niños y en niñas, se agrega un término de interacción:
$$\text{peso} = \beta_0 + \beta_1\,\text{cigs} + \beta_2\,\text{varón} + \beta_3\,(\text{cigs} \times \text{varón})$$
- En niñas, el efecto de cada cigarrillo es $\beta_1$.
- En niños, es $\beta_1 + \beta_3$.

Las interacciones se plantean por hipótesis previas, no buscándolas en todas las combinaciones: con muchas pruebas aparecen interacciones falsas (los análisis de subgrupos son una fuente famosa de hallazgos espurios; en ISIS-2, la aspirina "no funcionaba" en los pacientes nacidos bajo los signos de Géminis y Libra).

### Transformaciones
- **Logaritmo del desenlace:** con variables positivas y asimétricas (costos, biomarcadores). Un coeficiente $\beta$ se interpreta aproximadamente como un cambio de $100(e^{\beta} - 1)\%$ en $Y$.
- **Logaritmo de una predictora:** cuando el efecto es proporcional (duplicar la dosis).

### Relaciones no lineales
Muchas relaciones biológicas tienen forma de U o de J: la mortalidad frente al índice de masa corporal o frente al consumo de alcohol. Opciones:
- Términos cuadráticos ($x$ y $x^2$).
- **Splines cúbicos restringidos:** curvas suaves y flexibles; son la recomendación actual para variables continuas en modelos clínicos (Harrell, 2015).
- Lo que **no** se recomienda es categorizar en dos grupos (Módulo 2).
"""),
    L(9, 4, "9.4 Supuestos, diagnóstico y reporte", "lectura", r"""
### Supuestos de la regresión lineal
1. **Linealidad** de la relación entre cada predictora y el desenlace.
2. **Independencia** de las observaciones. Se viola con medidas repetidas del mismo paciente o con pacientes agrupados en hospitales: se usan modelos mixtos o errores estándar robustos por conglomerado.
3. **Homocedasticidad:** varianza constante de los residuos.
4. **Normalidad de los residuos** (importa con muestras pequeñas; con muestras grandes el TCL protege la inferencia sobre los coeficientes).

### Diagnóstico
| Herramienta | Qué revisa |
|---|---|
| Residuos frente a valores ajustados | Linealidad y homocedasticidad |
| Gráfico Q-Q de los residuos | Normalidad |
| Distancia de Cook | Observaciones influyentes (un paciente que cambia la conclusión) |
| Factor de inflación de la varianza (VIF) | Multicolinealidad (peso e IMC en el mismo modelo) |

### Colinealidad en variables clínicas
Peso, IMC y circunferencia abdominal; presión sistólica y diastólica; colesterol total y LDL: están muy correlacionadas. Incluirlas juntas infla los errores estándar y produce coeficientes de signo inesperado. Hay que elegir la variable que tenga más sentido clínico.

### Qué reportar
- El número de observaciones analizadas (y cuántas se excluyeron por datos faltantes).
- Los coeficientes con su IC del 95% en unidades clínicas.
- Las variables de ajuste y **por qué** se eligieron.
- El diagnóstico de supuestos.

Las guías **STROBE** (estudios observacionales) y **TRIPOD** (modelos de predicción) detallan los elementos mínimos de reporte.
"""),
    L(9, 5, "9.5 Práctica: tabaco y peso al nacer, crudo y ajustado", "practica", SETUP + r"""
### Enunciado
Con `bwght2` (casos completos):
1. Estima la regresión cruda del peso al nacer sobre los cigarrillos diarios.
2. Ajusta por edad materna, educación materna, controles prenatales y sexo del bebé. ¿Cuánto cambia el coeficiente del tabaco?
3. Expresa el efecto para 10 cigarrillos diarios con su IC.
4. Agrega una interacción entre cigarrillos y sexo del bebé.
5. Revisa los VIF y grafica los residuos.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
import matplotlib.pyplot as plt

df = woo.data("bwght2").dropna(subset=["cigs", "npvis", "meduc"])
print("Casos completos:", len(df))

crudo = smf.ols("bwght ~ cigs", df).fit()
ajust = smf.ols("bwght ~ cigs + mage + meduc + npvis + male", df).fit()
for nombre, m in [("Crudo", crudo), ("Ajustado", ajust)]:
    lo, hi = m.conf_int().loc["cigs"]
    print(f"{nombre:9s}: β(cigs) = {m.params['cigs']:.2f} g | IC 95% ({lo:.2f}; {hi:.2f}) | R² = {m.rsquared:.4f}")
print(f"Cambio relativo del coeficiente al ajustar: {100 * (ajust.params['cigs'] - crudo.params['cigs']) / crudo.params['cigs']:.1f}%")
lo, hi = 10 * ajust.conf_int().loc["cigs"]
print(f"Efecto de 10 cigarrillos diarios: {10 * ajust.params['cigs']:.1f} g | IC 95% ({lo:.1f}; {hi:.1f})")
print("\n", ajust.summary().tables[1])

inter = smf.ols("bwght ~ cigs * male + mage + meduc + npvis", df).fit()
print(f"\nInteracción cigs × varón: β = {inter.params['cigs:male']:.2f} | p = {inter.pvalues['cigs:male']:.3f}")

X = df[["cigs", "mage", "meduc", "npvis", "male"]].assign(const=1).values
print("VIF:", [round(variance_inflation_factor(X, i), 2) for i in range(5)])

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].scatter(ajust.fittedvalues, ajust.resid, s=6, alpha=0.4); ax[0].axhline(0, color="red")
ax[0].set_xlabel("Valores ajustados (g)"); ax[0].set_ylabel("Residuos (g)"); ax[0].set_title("Residuos frente a ajustados")
import scipy.stats as stats
stats.probplot(ajust.resid, plot=ax[1]); ax[1].set_title("Q-Q de los residuos")
plt.show()
```

**Interpretación:** cada cigarrillo diario se asocia con unos 10 a 11 g menos de peso al nacer; 10 cigarrillos, con unos 105 g menos (IC 95%: 40 a 170 g). El coeficiente cambia apenas 6% al ajustar: las variables incluidas no confundían mucho la asociación, aunque podría haber confusores no medidos (nutrición, nivel socioeconómico). El $R^2$ es muy bajo, como es habitual: el peso al nacer depende de muchísimas cosas además del tabaco, y eso no le resta importancia al efecto. No hay evidencia de que el efecto difiera entre niños y niñas, los VIF son bajos y el gráfico Q-Q muestra una cola izquierda pesada (los bebés prematuros), que con 1.644 observaciones no compromete la inferencia sobre los coeficientes.
"""),
    quiz(9, 6, "Quiz Módulo 9", [
        Q("Si β(edad) = 0,62 mmHg por año, el efecto de 10 años de edad es:", ["0,62 mmHg", "6,2 mmHg", "62 mmHg", "1,62 mmHg"], 1, ""),
        Q("Un R² de 0,15 en un estudio clínico significa que:", ["El modelo no sirve", "La variable explica el 15% de la variabilidad del desenlace", "La asociación no es significativa", "Hay un error"], 1, ""),
        Q("Para elegir los confusores de un modelo explicativo conviene:", ["Usar selección paso a paso por valor p", "Basarse en el conocimiento causal (DAG)", "Incluir todo lo disponible", "Incluir solo variables significativas"], 1, ""),
        Q("Incluir peso e IMC en el mismo modelo causa sobre todo:", ["Heterocedasticidad", "Colinealidad", "Falta de normalidad", "Sesgo de selección"], 1, ""),
        Q("Pacientes seleccionados por una presión muy alta tienden a tener valores más bajos en la siguiente medición por:", ["El tratamiento siempre", "Regresión hacia la media", "Sesgo de publicación", "Colinealidad"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10 (Intermedio): Regresión Logística en Salud", [
    L(10, 1, "10.1 El modelo logístico y la razón de odds ajustada", "lectura", r"""
### Desenlaces binarios
Muerte sí/no, complicación sí/no, enfermedad sí/no: son los desenlaces más frecuentes en salud. La regresión logística modela el **logaritmo del odds** como una función lineal de las predictoras:
$$\ln\frac{p}{1 - p} = \beta_0 + \beta_1 X_1 + \cdots + \beta_k X_k$$
y la probabilidad es $p = \frac{1}{1 + e^{-(\beta_0 + \beta_1 X_1 + \cdots)}}$.

### Interpretación
$e^{\beta_j}$ es la **razón de odds ajustada (ORa)**: cuántas veces se multiplica el odds del desenlace por cada unidad de $X_j$, manteniendo constantes las demás variables.
| Predictora | Coeficiente $\beta$ | ORa | Lectura |
|---|---|---|---|
| Fumar (sí/no) | 0,436 | 1,55 | Las fumadoras tienen 55% más odds de bajo peso al nacer |
| Controles prenatales (por control) | −0,087 | 0,92 | Cada control adicional reduce el odds en 8% |
| Edad (por 10 años) | $10 \times \beta$ | $e^{10\beta}$ | Se reescala para que tenga sentido clínico |

### Conexión con el Módulo 4
Con una sola predictora binaria, el OR de la regresión logística es **exactamente** el OR de la tabla 2 × 2. Con varias, es el equivalente "ajustado" del OR de Mantel-Haenszel.

### Estimación
Por **máxima verosimilitud**. La significancia de cada coeficiente se prueba con la prueba de Wald (o, mejor, con la razón de verosimilitudes), y el IC del OR se obtiene exponenciando el IC del coeficiente:
$$IC = \exp\left(\hat{\beta} \pm 1{,}96\,\mathrm{SE}\right)$$
Es asimétrico alrededor del OR, como corresponde a una razón.
"""),
    L(10, 2, "10.2 OR frente a RR cuando el desenlace es frecuente", "lectura", r"""
### El problema
El OR se parece al RR solo si el desenlace es raro (menos de 10%). Con desenlaces frecuentes (complicaciones posoperatorias en 30% de los pacientes, adherencia, satisfacción), un ORa de 3 puede corresponder a un RR de apenas 1,8. Interpretar el OR como si fuera un RR **exagera** la asociación, y es uno de los errores más comunes en la literatura clínica.

### La relación aproximada (Zhang y Yu, 1998)
$$RR \approx \frac{OR}{1 - P_0 + P_0 \times OR}$$
donde $P_0$ es el riesgo en el grupo de referencia. Con $OR = 3$ y $P_0 = 0{,}3$: $RR \approx 3/(0{,}7 + 0{,}9) = 1{,}88$.

### Alternativas para estimar el RR directamente
- **Regresión log-binomial:** modela $\ln(p)$ en lugar del logit; da RR directamente, pero a veces no converge.
- **Regresión de Poisson con errores estándar robustos** (Zou, 2004): estima el RR de forma consistente con desenlaces binarios y casi siempre converge. Es la opción práctica más usada en estudios de cohorte y transversales.

### En estudios transversales
Con la prevalencia como desenlace, la medida natural es la **razón de prevalencias**, que se estima con los mismos métodos (log-binomial o Poisson robusto). Usar el OR de prevalencia con desenlaces frecuentes sobrestima la asociación (Barros y Hirakata, 2003).

### ¿Entonces para qué la logística?
- Es la medida natural en **casos y controles** (donde no se puede estimar el RR).
- Para **predicción** de probabilidades individuales funciona muy bien.
- Sus propiedades matemáticas la hacen estable y fácil de extender.
"""),
    L(10, 3, "10.3 Evaluar un modelo de predicción clínica", "lectura", r"""
### Modelos de predicción en salud
Escalas como Framingham (riesgo cardiovascular a 10 años), APACHE (mortalidad en UCI), CURB-65 (gravedad de la neumonía) o la de Apgar son modelos de predicción. Se evalúan en dos dimensiones.

### Discriminación
¿El modelo asigna más riesgo a quienes tienen el evento que a quienes no? Se mide con el **estadístico C**, que es el AUC de la curva ROC (Módulo 5). Un C de 0,75 es aceptable para la mayoría de modelos clínicos.

### Calibración
¿Las probabilidades predichas coinciden con lo observado? Si el modelo predice 20% de mortalidad en un grupo de pacientes, ¿muere aproximadamente el 20%?
- **Gráfico de calibración:** se agrupan los pacientes por deciles de riesgo predicho y se compara el riesgo predicho medio con la proporción observada. Debe seguir la diagonal.
- **Prueba de Hosmer-Lemeshow:** compara observados y esperados por deciles; con muestras grandes rechaza por diferencias mínimas y con pequeñas no tiene potencia, así que el gráfico es más informativo.

Un modelo puede discriminar bien y estar mal calibrado: es lo que pasa cuando un modelo desarrollado en otro país se aplica a una población con distinto riesgo basal. Debe **recalibrarse** antes de usarse.

### Sobreajuste y eventos por variable
Con pocos eventos, el modelo memoriza la muestra. La regla clásica pide al menos **10 eventos por cada parámetro** (Peduzzi et al., 1996); los criterios actuales de Riley et al. (2020) calculan el tamaño de muestra necesario según el número de predictores, la prevalencia y el $R^2$ esperado.

### Validación
- **Interna:** bootstrap o validación cruzada para estimar el optimismo.
- **Externa:** en pacientes de otro hospital, otra época u otro país. Sin validación externa, un modelo no debería usarse para decisiones clínicas.

La guía **TRIPOD+AI** (Collins et al., 2024) indica qué reportar en estudios de modelos de predicción, incluidos los basados en aprendizaje automático.
"""),
    L(10, 4, "10.4 Extensiones: regresión logística condicional, ordinal y multinomial", "lectura", r"""
### Logística condicional
En los estudios de **casos y controles emparejados** (cada caso con 1 a 4 controles de la misma edad y sexo), la logística común sesga los resultados. La **logística condicional** compara cada caso con sus propios controles, eliminando las variables de emparejamiento.

### Logística ordinal (odds proporcionales)
Para desenlaces ordinales (escala de Rankin tras un ataque cerebrovascular, gravedad de una enfermedad en tres niveles). Estima un único OR que se interpreta como el cambio en el odds de estar en una categoría **peor** frente a todas las mejores. Supone que ese OR es el mismo en todos los puntos de corte (supuesto de **odds proporcionales**), que debe verificarse.

Analizar el Rankin completo con regresión ordinal es más potente que dicotomizarlo en "independiente/dependiente", y muchos ensayos de ictus lo hacen así.

### Logística multinomial
Para desenlaces con categorías **no ordenadas** (tipo de tratamiento elegido, causa de muerte). Estima un conjunto de OR para cada categoría frente a una de referencia.

### Medidas repetidas y conglomerados
Si el mismo paciente aporta varias observaciones binarias (crisis asmáticas mes a mes) o los pacientes están agrupados en hospitales, se usan **ecuaciones de estimación generalizadas (GEE)** o **modelos mixtos** (Módulo 16).

### Elegir el modelo según el desenlace
| Desenlace | Modelo |
|---|---|
| Continuo | Regresión lineal |
| Binario | Logística (OR) o Poisson robusto (RR) |
| Ordinal | Logística ordinal |
| Nominal | Logística multinomial |
| Conteo o tasa | Poisson o binomial negativa (Módulo 11) |
| Tiempo hasta el evento | Cox (Módulo 13) |
"""),
    L(10, 5, "10.5 Práctica: factores asociados al bajo peso al nacer", "practica", SETUP + r"""
### Enunciado
Con `bwght2` define bajo peso al nacer como menos de 2.500 g (la definición de la OMS).
1. Ajusta una regresión logística con tabaquismo materno (sí/no), edad materna, controles prenatales y sexo del bebé. Reporta los ORa con IC del 95%.
2. Calcula los eventos por variable.
3. Evalúa la discriminación (estadístico C) y la calibración por deciles.
4. Estima la razón de riesgos del tabaquismo con Poisson robusto y compárala con el OR.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.metrics import roc_auc_score
import matplotlib.pyplot as plt

df = woo.data("bwght2").dropna(subset=["cigs", "npvis"]).copy()
df["bajo"] = (df.bwght < 2500).astype(int)
df["fuma"] = (df.cigs > 0).astype(int)
print("Pacientes:", len(df), "| casos de bajo peso:", df.bajo.sum(), f"| prevalencia: {df.bajo.mean():.4f}")

m = smf.logit("bajo ~ fuma + mage + npvis + male", df).fit(disp=0)
tabla = pd.DataFrame({"ORa": np.exp(m.params), "IC 2,5%": np.exp(m.conf_int()[0]), "IC 97,5%": np.exp(m.conf_int()[1]), "p": m.pvalues}).round(3)
print(tabla.drop("Intercept"))
print("Eventos por variable:", round(df.bajo.sum() / 4, 1))

p = m.predict(df)
print(f"\nEstadístico C (AUC): {roc_auc_score(df.bajo, p):.3f}")
df["decil"] = pd.qcut(p, 10, labels=False, duplicates="drop")
cal = df.assign(p=p).groupby("decil").agg(predicho=("p", "mean"), observado=("bajo", "mean"), n=("bajo", "size"))
print(cal.round(3).to_string())

rr = smf.glm("bajo ~ fuma + mage + npvis + male", df, family=sm.families.Poisson()).fit(cov_type="HC0")
lo, hi = np.exp(rr.conf_int().loc["fuma"])
print(f"\nPoisson robusto: RR(fuma) = {np.exp(rr.params['fuma']):.3f} | IC 95% ({lo:.3f}; {hi:.3f})")
print(f"Logística: OR(fuma) = {np.exp(m.params['fuma']):.3f}")

plt.plot([0, cal.predicho.max() * 1.1], [0, cal.predicho.max() * 1.1], "--", color="gray")
plt.scatter(cal.predicho, cal.observado, s=cal.n)
plt.xlabel("Riesgo predicho"); plt.ylabel("Proporción observada"); plt.title("Calibración por deciles")
plt.show()
```

**Interpretación:** con 81 casos y 4 predictoras hay unos 20 eventos por variable, suficiente para un modelo estable. Cada control prenatal adicional se asocia con un odds de bajo peso cerca de 8% menor, y el tabaquismo con un odds mayor, aunque su IC incluye el 1: con 141 fumadoras el estudio no tiene precisión para confirmarlo. La discriminación es pobre (C cercano a 0,59), y la calibración por deciles es irregular salvo en el decil de mayor riesgo: estas variables no bastan para predecir qué bebé nacerá con bajo peso. Con un desenlace raro (5%), el RR de Poisson robusto y el OR prácticamente coinciden. Recuerde la advertencia del Módulo 8: los controles prenatales pueden estar afectados por la propia duración del embarazo (los partos prematuros alcanzan a tener menos controles), así que su coeficiente no debe leerse como un efecto causal.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("Si β = 0,693 en una regresión logística, el OR es:", ["0,693", "2", "0,5", "1,693"], 1, "e^0,693 = 2."),
        Q("Con un desenlace que ocurre en 40% de los pacientes, interpretar el OR como RR:", ["Es correcto", "Exagera la asociación", "La subestima siempre", "No importa"], 1, ""),
        Q("Que un modelo prediga 20% de mortalidad y muera el 20% de esos pacientes se refiere a su:", ["Discriminación", "Calibración", "Sensibilidad", "Colinealidad"], 1, ""),
        Q("Con 40 eventos, según la regla de 10 eventos por variable, el modelo admite unos:", ["40 parámetros", "4 parámetros", "10 parámetros", "1 parámetro"], 1, ""),
        Q("Para un estudio de casos y controles emparejados se usa:", ["Logística común", "Logística condicional", "Regresión lineal", "Kaplan-Meier"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11 (Intermedio): Regresión de Poisson y Binomial Negativa para Tasas", [
    L(11, 1, "11.1 Conteos y tasas: el modelo de Poisson", "lectura", r"""
### Cuándo se usa
Cuando el desenlace es un **número de eventos**: infecciones en un servicio, crisis epilépticas en un paciente, consultas a urgencias, casos de dengue por municipio y semana.

### El modelo
$$\ln E(Y) = \beta_0 + \beta_1 X_1 + \cdots + \beta_k X_k$$
El logaritmo garantiza que el número esperado de eventos sea positivo. $e^{\beta_j}$ es la **razón de tasas de incidencia** (IRR): cuántas veces se multiplica la tasa de eventos por cada unidad de $X_j$.

### El tiempo de exposición: el offset
Si un servicio tuvo 18 infecciones en 4.500 días-paciente y otro 6 en 1.200, comparar 18 con 6 no tiene sentido: hay que comparar **tasas**. Se incluye el logaritmo del tiempo de exposición como un término con coeficiente fijo igual a 1 (**offset**):
$$\ln E(Y) = \ln(\text{días-paciente}) + \beta_0 + \beta_1 X_1 + \cdots$$
que equivale a modelar $\ln\left(\frac{E(Y)}{\text{días-paciente}}\right)$, es decir, la tasa.

### Ejemplo
| Servicio | Infecciones | Días-catéter | Tasa por 1.000 |
|---|---|---|---|
| UCI adultos | 18 | 4.500 | 4,0 |
| Hospitalización | 6 | 3.000 | 2,0 |

El modelo de Poisson con offset estima $IRR = 2{,}0$: la tasa de infección en UCI es el doble. Con varias variables (tipo de catéter, días de uso, adherencia al protocolo), el IRR de cada una queda ajustado por las demás.

### Supuesto clave
En la distribución de Poisson la **varianza es igual a la media**. Si los datos tienen más variabilidad (lo habitual), los errores estándar del modelo son demasiado pequeños (11.2).
"""),
    L(11, 2, "11.2 Sobredispersión y regresión binomial negativa", "lectura", r"""
### La sobredispersión
En datos reales de salud, los conteos suelen variar **más** de lo que permite la Poisson: unos pocos pacientes tienen muchas crisis o muchas consultas, y la mayoría pocas o ninguna. Es la **sobredispersión**.

### Cómo detectarla
- Comparar la media y la varianza de los conteos (dentro de grupos similares).
- Razón de dispersión: $\frac{\text{chi-cuadrado de Pearson}}{\text{grados de libertad}}$. Valores claramente mayores que 1 (por ejemplo, 1,5 o más) indican sobredispersión.

### Consecuencia
Los coeficientes de la Poisson siguen siendo razonables, pero sus **errores estándar son demasiado pequeños**: intervalos demasiado estrechos y valores p falsamente significativos.

### Soluciones
| Opción | Idea |
|---|---|
| Errores estándar robustos (sándwich) | Mantener la Poisson pero corregir la varianza |
| Cuasi-Poisson | Multiplicar la varianza por un factor de dispersión |
| **Binomial negativa** | Modelar explícitamente la variabilidad extra: $\mathrm{Var}(Y) = \mu + \alpha\mu^2$ |

La binomial negativa es la opción estándar para conteos sobredispersos. Si $\alpha = 0$, se reduce a la Poisson.

### Exceso de ceros
Si hay muchos más ceros de los esperados (muchos pacientes que **nunca** consultan porque no tienen la enfermedad, y otros que consultan muchas veces), se usan modelos de **ceros inflados** o **de valla** (*hurdle*), que separan el proceso que genera los ceros del que genera los conteos.
"""),
    L(11, 3, "11.3 Poisson robusto para estimar riesgos relativos", "lectura", r"""
### Una herramienta muy útil para desenlaces binarios
Aunque el desenlace sea binario (0/1), la regresión de Poisson **con errores estándar robustos** estima de forma consistente el **riesgo relativo** ajustado (Zou, 2004). Es la solución al problema del OR con desenlaces frecuentes (Módulo 10).

### Por qué los errores robustos
Con un desenlace binario, la varianza no es igual a la media (para una Bernoulli es $p(1 - p) < p$): la Poisson común sobrestima la varianza y da intervalos demasiado anchos. El estimador sándwich lo corrige.

### Ejemplo
En una cohorte de 2.000 pacientes operados, 30% presenta alguna complicación. Un modelo logístico da ORa = 2,4 para la diabetes; el de Poisson robusto da RRa = 1,6. El segundo es el que se puede comunicar como "los diabéticos tienen 60% más riesgo de complicaciones".

### Cuándo usar cada modelo con desenlace binario
| Diseño | Desenlace | Modelo recomendado |
|---|---|---|
| Casos y controles | Cualquiera | Logística (OR) |
| Cohorte o ensayo | Raro (< 10%) | Logística o Poisson robusto (OR ≈ RR) |
| Cohorte o ensayo | Frecuente | Poisson robusto o log-binomial (RR) |
| Transversal | Prevalencia frecuente | Poisson robusto (razón de prevalencias) |
| Predicción de probabilidades | Cualquiera | Logística |

### Una limitación
El modelo de Poisson puede predecir "probabilidades" mayores que 1 para algunos pacientes. Para estimar el RR no importa; para predecir el riesgo individual, la logística es preferible.
"""),
    L(11, 4, "11.4 Series de casos en vigilancia y estudios ecológicos", "lectura", r"""
### Conteos en el tiempo
La vigilancia epidemiológica produce series de casos por semana o por mes (dengue, infección respiratoria aguda, intentos de suicidio). Se modelan con Poisson o binomial negativa incluyendo:
- **Tendencia** (término de tiempo).
- **Estacionalidad** (indicadoras de mes o términos de seno y coseno).
- **Offset** con la población.

### Canales endémicos y detección de brotes
El **canal endémico** compara los casos de la semana actual con la distribución de los casos de las mismas semanas en los años anteriores (por ejemplo, entre los percentiles 25 y 75, o la media geométrica con su IC). Si los casos superan el límite superior, hay una señal de alerta. El Instituto Nacional de Salud los usa en los boletines epidemiológicos semanales. Métodos más formales (Farrington y colaboradores, 1996) modelan los años anteriores con regresión de Poisson sobredispersa para calcular el umbral esperado.

### Series de tiempo interrumpidas
Para evaluar el efecto de una política (impuesto a las bebidas azucaradas, ley de tránsito, campaña de vacunación) cuando no hay grupo control: se modela la serie **antes** de la intervención y se compara con lo observado **después**, estimando el cambio de nivel y el cambio de tendencia (Bernal, Cummins y Gasparrini, 2017).

### Estudios ecológicos
Con tasas por municipio (mortalidad, cobertura de vacunación, pobreza), la regresión de Poisson con offset de la población relaciona las tasas con características de los municipios. Recuerde la **falacia ecológica** (Módulo 1): las asociaciones entre municipios no se trasladan a las personas. Y los municipios pequeños tienen tasas muy inestables; los **modelos de suavizamiento bayesiano** (como el de Besag, York y Mollié, 1991) estabilizan las estimaciones para hacer mapas de riesgo.
"""),
    L(11, 5, "11.5 Práctica: tasas de infección hospitalaria", "practica", SETUP + r"""
### Enunciado
Se simulan los registros mensuales de infecciones asociadas a catéter de 8 servicios durante 24 meses, con días-catéter variables, un efecto de la UCI y un efecto de un protocolo de prevención que empieza en el mes 13.
1. Ajusta una regresión de Poisson con offset del logaritmo de los días-catéter. Reporta las razones de tasas (IRR) de la UCI y del protocolo.
2. Calcula la razón de dispersión. ¿Hay sobredispersión?
3. Ajusta una binomial negativa y compara los errores estándar.
4. Calcula la tasa observada por 1.000 días-catéter antes y después del protocolo.

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

rng = np.random.default_rng(11)
filas = []
for s in range(8):
    uci = int(s < 3)
    fragilidad = rng.gamma(4, 0.25)                       # diferencias no medidas entre servicios
    for mes in range(1, 25):
        dias = int(rng.uniform(300, 700) * (1.5 if uci else 1))
        protocolo = int(mes >= 13)
        tasa = 0.002 * np.exp(0.8 * uci - 0.4 * protocolo) * fragilidad * rng.gamma(3, 1 / 3)
        filas.append({"servicio": s, "uci": uci, "mes": mes, "protocolo": protocolo, "dias": dias, "casos": rng.poisson(tasa * dias)})
df = pd.DataFrame(filas)
print("Registros:", len(df), "| infecciones:", df.casos.sum(), "| días-catéter:", df.dias.sum())

po = smf.glm("casos ~ uci + protocolo", df, family=sm.families.Poisson(), offset=np.log(df.dias)).fit()
for v in ["uci", "protocolo"]:
    lo, hi = np.exp(po.conf_int().loc[v])
    print(f"Poisson   IRR({v}) = {np.exp(po.params[v]):.3f} | IC 95% ({lo:.3f}; {hi:.3f}) | SE = {po.bse[v]:.4f}")
print(f"Razón de dispersión (χ² de Pearson / gl) = {po.pearson_chi2 / po.df_resid:.3f}")

nb = smf.negativebinomial("casos ~ uci + protocolo", df, offset=np.log(df.dias)).fit(disp=0)
for v in ["uci", "protocolo"]:
    lo, hi = np.exp(nb.conf_int().loc[v])
    print(f"Bin. neg. IRR({v}) = {np.exp(nb.params[v]):.3f} | IC 95% ({lo:.3f}; {hi:.3f}) | SE = {nb.bse[v]:.4f}")
print(f"α (dispersión) = {nb.params['alpha']:.3f}")

t = df.groupby("protocolo").agg(casos=("casos", "sum"), dias=("dias", "sum"))
t["tasa por 1.000"] = 1000 * t.casos / t.dias
print("\n", t.round(2))
```

**Interpretación:** la tasa pasa de 2,7 a 1,9 infecciones por 1.000 días-catéter con el protocolo (IRR cercano a 0,68, una reducción de alrededor de 32%), y la UCI muestra una tasa cerca de 30% mayor. La razón de dispersión (1,39) indica sobredispersión moderada: los servicios difieren en factores no medidos (la "fragilidad" simulada) y la Poisson subestima la incertidumbre. Observe la consecuencia práctica: con Poisson el efecto de la UCI parece significativo (IC de 1,00 a 1,64); con la binomial negativa, que da errores estándar unos 20% mayores, el IC incluye el 1. El efecto del protocolo se mantiene en ambos modelos. Atención: sin un grupo control, la reducción después del mes 13 podría deberse a otros cambios en el hospital; un diseño de **serie de tiempo interrumpida** con varios años de datos o con servicios de comparación sería más convincente.
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("En una regresión de Poisson, e^β es:", ["Un OR", "Una razón de tasas de incidencia", "Una diferencia de medias", "Un HR"], 1, ""),
        Q("El offset en un modelo de tasas es:", ["El intercepto", "El logaritmo del tiempo de exposición con coeficiente 1", "Una interacción", "El error"], 1, ""),
        Q("Una razón de dispersión de 3,2 indica:", ["Datos subdispersos", "Sobredispersión", "Buen ajuste de la Poisson", "Colinealidad"], 1, ""),
        Q("Para estimar un RR ajustado con un desenlace binario frecuente en una cohorte se recomienda:", ["Logística", "Poisson con errores robustos", "Regresión lineal", "Kaplan-Meier"], 1, ""),
        Q("El canal endémico se usa para:", ["Estimar la letalidad", "Detectar semanas con casos por encima de lo esperado", "Calcular el NNT", "Estandarizar tasas"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11]
