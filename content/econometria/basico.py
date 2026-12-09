"""Nivel básico: Módulos 1 a 5."""
from ._helpers import lesson as L, quiz, Q, module

SETUP = """
> **Entorno:** el código de cada práctica se puede ejecutar aquí mismo con el botón «▶ Ejecutar este código en el campus»; las librerías ya están instaladas. Si prefieres trabajarlo en tu computador o en Google Colab: `pip install wooldridge statsmodels linearmodels scikit-learn`
"""

# ---------------------------------------------------------------------------
# MÓDULO 1. INTRODUCCIÓN
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1 (Básico): ¿Qué es la Econometría?", [
    L(1, 1, "1.1 La econometría y sus usos", "lectura", r"""
### Definición
La **econometría** aplica métodos estadísticos a datos económicos para **estimar relaciones**, **contrastar teorías**, **pronosticar** y **evaluar políticas**. El término se consolidó con la fundación de la *Econometric Society* (1930) y la revista *Econometrica* (1933), impulsadas por Ragnar Frisch. El trabajo de Trygve Haavelmo (1944) sentó la base probabilística de la disciplina.

### Del modelo económico al modelo econométrico
La teoría del capital humano (Becker, 1964) dice que el salario depende de la educación y la experiencia:
$$\text{salario} = f(\text{educ}, \text{exper})$$
El modelo econométrico especifica una forma funcional y agrega un **término de error** $u$:
$$\text{salario} = \beta_0 + \beta_1\,\text{educ} + \beta_2\,\text{exper} + u$$

- $\beta_0, \beta_1, \beta_2$ son **parámetros** desconocidos que queremos estimar.
- $u$ recoge todo lo que afecta el salario y no observamos: habilidad, calidad de la educación, contactos, suerte.

### Cuatro usos
| Uso | Pregunta típica |
|---|---|
| Estimar relaciones | ¿Cuánto aumenta el salario un año más de educación? |
| Contrastar teorías | ¿Se cumple la paridad de tasas de interés? |
| Pronosticar | ¿Cuál será la inflación el próximo trimestre? |
| Evaluar políticas | ¿Redujo la deserción un programa de transferencias? |

> **Idea clave:** el término de error no es un estorbo; es donde vive todo lo que no medimos. Gran parte de la econometría consiste en preguntarse qué hay dentro de $u$ y si está relacionado con las variables explicativas.
"""),
    L(1, 2, "1.2 La estructura de los datos económicos", "lectura", r"""
### Corte transversal
Muchas unidades (personas, hogares, empresas, municipios) en **un momento** del tiempo. Normalmente se supone **muestreo aleatorio**.
*Ejemplo:* la Gran Encuesta Integrada de Hogares (GEIH) del DANE en un mes dado.

### Series de tiempo
Una unidad observada a lo largo del **tiempo**: PIB trimestral, inflación mensual, TRM diaria. Las observaciones **no son independientes** (lo que pasó ayer influye en hoy), y aparecen tendencias y estacionalidad.

### Combinación de cortes transversales
Cortes transversales independientes de **distintos periodos** (la GEIH de 2015 y la de 2024): personas distintas en cada año. Permite estudiar cambios en el tiempo o el efecto de una política.

### Datos de panel (longitudinales)
Las **mismas unidades** observadas en varios periodos. *Ejemplo:* la Encuesta Longitudinal Colombiana de la Universidad de los Andes (ELCA), que sigue a los mismos hogares en varias rondas. Permite controlar características no observadas que no cambian en el tiempo (Módulo 12).

| Estructura | Unidades | Tiempo | Ejemplo |
|---|---|---|---|
| Corte transversal | Muchas | Uno | GEIH de un mes |
| Serie de tiempo | Una | Muchos | PIB trimestral |
| Cortes combinados | Distintas en cada periodo | Varios | GEIH 2015 y 2024 |
| Panel | Las mismas | Varios | ELCA |
"""),
    L(1, 3, "1.3 Causalidad y la noción de ceteris paribus", "lectura", r"""
### Correlación no es causalidad
Los municipios con más policías tienen más crímenes. ¿Los policías causan crimen? No: se asignan más policías donde hay más crimen. Una correlación puede deberse a:
1. **Causalidad** de x a y.
2. **Causalidad inversa** (de y a x).
3. Un **factor de confusión** que afecta a ambas.

### Ceteris paribus
La mayoría de preguntas económicas son causales: ¿qué le pasa a $y$ si cambia $x$ **manteniendo todo lo demás constante**? El problema es que en datos observacionales "lo demás" casi nunca se mantiene constante.

### El experimento ideal
Si pudiéramos asignar **al azar** años de educación a las personas, la educación no estaría relacionada con la habilidad ni con el entorno familiar, y la diferencia de salarios mediría el efecto causal. Como casi nunca podemos experimentar, la econometría busca métodos para acercarse a ese ideal: controlar variables (Módulos 4 y 9), variables instrumentales (Módulo 11), datos de panel (Módulo 12) y diseños cuasi-experimentales (Módulo 14).

### Diagramas causales
Los **grafos acíclicos dirigidos** (DAG; Pearl, 2009) representan los supuestos causales con flechas. Si una variable $C$ afecta a $x$ y a $y$, es un **confusor**: si no se controla, el efecto estimado de $x$ sobre $y$ está sesgado.
"""),
    L(1, 4, "1.4 Cómo se hace un análisis empírico", "lectura", r"""
### Las etapas
1. **Pregunta** precisa y relevante (¿cuál es el retorno de la educación en Colombia?).
2. **Modelo económico** (teoría del capital humano) y **modelo econométrico** (ecuación con error).
3. **Datos:** fuente, unidad de observación, periodo, definición de variables, limpieza.
4. **Estimación:** elegir el método según los supuestos que sean creíbles.
5. **Diagnóstico:** verificar supuestos (heterocedasticidad, especificación, endogeneidad).
6. **Interpretación:** magnitud económica, incertidumbre y limitaciones.

### Reproducibilidad
Un análisis serio se puede repetir: código guardado, datos documentados, semillas aleatorias fijas. Las revistas de economía exigen hoy paquetes de replicación.

### Software
Python (`statsmodels`, `linearmodels`), R (`fixest`, `AER`), Stata y EViews son los más usados. En este curso trabajamos con Python y las bases de datos del libro de Wooldridge, *Introductory Econometrics: A Modern Approach*, una referencia estándar en la enseñanza de la econometría.

> **Idea clave:** la técnica más sofisticada no rescata una mala pregunta ni datos mal medidos. Primero la pregunta y los datos; después el método.
"""),
    L(1, 5, "1.5 Práctica: explorar una base de datos de salarios", "practica", SETUP + r"""
### Enunciado
La base `wage1` contiene 526 trabajadores de EE. UU. (Current Population Survey, 1976) con salario por hora (`wage`, dólares), educación (`educ`, años), experiencia (`exper`), antigüedad (`tenure`) y sexo (`female`).
1. ¿Cuántas observaciones hay?
2. ¿Cuál es el salario promedio y la educación promedio?
3. ¿Cuál es la correlación entre salario y educación?
4. ¿Qué proporción de la muestra son mujeres?

```python
import wooldridge as woo
import matplotlib.pyplot as plt

df = woo.data("wage1")
print(df.shape)                                   # (526, 24)
print(df[["wage", "educ", "exper", "tenure"]].describe().round(2))
print("Correlación salario-educación:", round(df["wage"].corr(df["educ"]), 4))   # 0.4059
print("Proporción de mujeres:", round(df["female"].mean(), 4))                   # 0.4791

df.plot.scatter(x="educ", y="wage", alpha=0.5, title="Salario por hora vs. años de educación")
plt.show()
```

**Interpretación:** la correlación de 0,41 indica una relación positiva moderada. Pero todavía no sabemos si es causal: las personas con más educación pueden diferir en habilidad o entorno familiar. Esa es la pregunta que recorre todo el curso.
"""),
    quiz(1, 6, "Quiz Módulo 1", [
        Q("El término de error u en un modelo econométrico representa:",
          ["Un error de cálculo", "Los factores que afectan a y y no se observan", "La variable independiente", "El R²"], 1, ""),
        Q("Observar a los mismos hogares en 2010, 2013 y 2016 produce datos de:",
          ["Corte transversal", "Serie de tiempo", "Panel", "Cortes combinados"], 2, ""),
        Q("Que los municipios con más policías tengan más crimen se explica mejor por:",
          ["Causalidad de policía a crimen", "Causalidad inversa", "Error de medición", "Heterocedasticidad"], 1, ""),
        Q("Un confusor es una variable que:",
          ["Solo afecta a y", "Solo afecta a x", "Afecta a x y a y", "No afecta a ninguna"], 2, ""),
        Q("El experimento ideal para estimar el efecto causal de x asigna x:",
          ["Según el ingreso", "Al azar", "Según la habilidad", "A los voluntarios"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2. REPASO DE PROBABILIDAD E INFERENCIA
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2 (Básico): Repaso de Probabilidad y Estadística", [
    L(2, 1, "2.1 Esperanza, varianza, covarianza y esperanza condicional", "lectura", r"""
### Esperanza y varianza
$$E(aX + b) = aE(X) + b \qquad Var(aX + b) = a^2 Var(X)$$
$$Var(X + Y) = Var(X) + Var(Y) + 2\,Cov(X, Y)$$

### Covarianza y correlación
$$Cov(X,Y) = E[(X-\mu_X)(Y-\mu_Y)] \qquad \rho_{XY} = \frac{Cov(X,Y)}{\sigma_X\,\sigma_Y} \in [-1, 1]$$
La correlación mide asociación **lineal**. Si $X$ e $Y$ son independientes, $Cov = 0$; lo contrario no siempre es cierto ($Y = X^2$ con $X$ simétrica alrededor de cero tiene covarianza cero).

### Esperanza condicional
$E(Y \mid X = x)$ es el valor promedio de $Y$ para cada valor de $X$. Es el objeto central de la regresión: **la regresión poblacional es la esperanza condicional**.
$$E(\text{salario} \mid \text{educ}) = \beta_0 + \beta_1\,\text{educ}$$

Propiedades clave:
1. $E[c(X) \mid X] = c(X)$.
2. **Ley de esperanzas iteradas:** $E(Y) = E[E(Y \mid X)]$.
3. Si $E(u \mid X) = 0$, entonces $Cov(X, u) = 0$. Este supuesto es la base de la insesgadez de MCO (Módulo 3).
"""),
    L(2, 2, "2.2 Las distribuciones de la inferencia: normal, t, chi-cuadrado y F", "lectura", r"""
### Normal
$X \sim N(\mu, \sigma^2)$. Si $Z = (X - \mu)/\sigma$, entonces $Z \sim N(0,1)$. Combinaciones lineales de normales independientes son normales.

### Chi-cuadrado
Si $Z_1, \dots, Z_k$ son normales estándar independientes, $\sum Z_i^2 \sim \chi^2_k$. Solo toma valores positivos; aparece en varianzas y pruebas de múltiples restricciones.

### t de Student
$$T = \frac{Z}{\sqrt{\chi^2_k/k}} \sim t_k$$
Es simétrica como la normal pero con **colas más pesadas**; cuando $k \to \infty$ converge a $N(0,1)$. Aparece porque reemplazamos $\sigma$ desconocida por su estimación.

### F de Fisher
$$F = \frac{\chi^2_{k_1}/k_1}{\chi^2_{k_2}/k_2} \sim F_{k_1, k_2}$$
Se usa para probar **varias restricciones a la vez** (Módulo 5). Además, $t_k^2 = F_{1,k}$.

| Distribución | Uso en el curso |
|---|---|
| Normal | Distribución de los estimadores (exacta o asintótica) |
| t | Pruebas sobre un coeficiente |
| F | Pruebas conjuntas |
| χ² | Pruebas LM, Wald y razón de verosimilitud |
"""),
    L(2, 3, "2.3 Estimadores y sus propiedades", "lectura", r"""
### Estimador y estimación
Un **estimador** es una regla (fórmula) que asigna a cada muestra un valor: $\bar Y = \frac{1}{n}\sum Y_i$. La **estimación** es el número que resulta con una muestra concreta. Como la muestra es aleatoria, el estimador es una **variable aleatoria** con su propia distribución muestral.

### Propiedades en muestras finitas
- **Insesgadez:** $E(\hat\theta) = \theta$. En promedio, sobre muchas muestras, acierta.
- **Eficiencia:** entre los insesgados, el de menor varianza.
- **Error cuadrático medio:** $ECM = Var(\hat\theta) + \text{Sesgo}^2$. Un estimador sesgado pero muy preciso puede tener menor ECM.

### Propiedades asintóticas (n → ∞)
- **Consistencia:** $\text{plim}\,\hat\theta = \theta$. Con muestras cada vez más grandes, el estimador se concentra en el verdadero valor.
- **Ley de los grandes números:** $\bar Y \xrightarrow{p} \mu$.
- **Teorema central del límite:** $\sqrt{n}(\bar Y - \mu)/\sigma \xrightarrow{d} N(0,1)$, sin importar la distribución de $Y$ (con varianza finita).

> **Idea clave:** insesgadez habla del promedio en muchas muestras; consistencia habla de lo que pasa cuando la muestra crece. Un estimador puede ser sesgado pero consistente.
"""),
    L(2, 4, "2.4 Intervalos de confianza y pruebas de hipótesis", "lectura", r"""
### Intervalo de confianza
Para la media con $\sigma$ desconocida:
$$\bar Y \pm t_{n-1,\,0{,}025}\cdot\frac{s}{\sqrt n}$$
Interpretación correcta: si repitiéramos el muestreo muchas veces, el 95% de los intervalos construidos así contendrían a $\mu$. **No** significa que $\mu$ tenga 95% de probabilidad de estar en *este* intervalo.

### Prueba de hipótesis
1. $H_0: \mu = \mu_0$ frente a $H_1: \mu \neq \mu_0$ (dos colas) o $\mu > \mu_0$ (una cola).
2. Estadístico: $t = (\bar Y - \mu_0)/se(\bar Y)$.
3. Se rechaza $H_0$ si $|t|$ supera el valor crítico.

### Errores
| | $H_0$ verdadera | $H_0$ falsa |
|---|---|---|
| Rechazar | Error tipo I (probabilidad α) | Correcto (potencia) |
| No rechazar | Correcto | Error tipo II |

### Valor p
Probabilidad, si $H_0$ fuera cierta, de obtener un estadístico al menos tan extremo como el observado. Un valor p pequeño es evidencia contra $H_0$. **No** es la probabilidad de que $H_0$ sea verdadera. La American Statistical Association (Wasserstein y Lazar, 2016) advirtió contra el uso mecánico del umbral de 0,05.
"""),
    L(2, 5, "2.5 Práctica: intervalos y pruebas con datos de salarios", "practica", SETUP + r"""
### Enunciado
Con `wage1`:
1. Calcula el error estándar del salario medio y un intervalo de confianza del 95%.
2. Prueba $H_0: \mu = 6$ dólares contra la alternativa de dos colas.
3. Compara el salario medio de hombres y mujeres con una prueba t de diferencia de medias.

```python
import wooldridge as woo
from scipy import stats

df = woo.data("wage1")
w = df["wage"]
se = stats.sem(w)
ic = stats.t.interval(0.95, len(w) - 1, loc=w.mean(), scale=se)
print(f"Media = {w.mean():.4f}, EE = {se:.4f}, IC95% = ({ic[0]:.4f}, {ic[1]:.4f})")

t = stats.ttest_1samp(w, 6)
print(f"t = {t.statistic:.4f}, p = {t.pvalue:.4f}")

h, m = w[df.female == 0], w[df.female == 1]
print(f"Hombres: {h.mean():.3f} | Mujeres: {m.mean():.3f}")
print("t diferencia:", round(stats.ttest_ind(h, m).statistic, 3))
```

**Interpretación:** no se puede rechazar que el salario medio sea 6 dólares (p ≈ 0,52). En cambio, la diferencia entre hombres (7,10) y mujeres (4,59) es estadísticamente muy significativa (t ≈ 8,28). Ojo: esta diferencia no controla por educación ni experiencia; lo haremos en el Módulo 7.
"""),
    quiz(2, 6, "Quiz Módulo 2", [
        Q("Si Var(X) = 4, entonces Var(3X + 5) es:",
          ["12", "17", "36", "41"], 2, "Var(aX + b) = a²Var(X) = 9·4."),
        Q("La regresión poblacional corresponde a:",
          ["La correlación", "La esperanza condicional E(Y|X)", "La varianza de Y", "El valor p"], 1, ""),
        Q("Un estimador es consistente si:",
          ["Su esperanza es el parámetro en toda muestra", "Converge en probabilidad al parámetro cuando n crece",
           "Tiene varianza cero", "Es lineal"], 1, ""),
        Q("Un valor p de 0,03 significa que:",
          ["H₀ es falsa con 97% de probabilidad",
           "Si H₀ fuera cierta, la probabilidad de un resultado igual o más extremo es 3%",
           "El efecto es grande", "Hay 3% de error en los datos"], 1, ""),
        Q("La distribución t tiene, frente a la normal:",
          ["Colas más pesadas", "Colas más livianas", "Asimetría", "Solo valores positivos"], 0, ""),
        Q("Rechazar H₀ cuando es verdadera es:",
          ["Error tipo I", "Error tipo II", "Potencia", "Consistencia"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3. REGRESIÓN LINEAL SIMPLE
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3 (Básico): El Modelo de Regresión Lineal Simple", [
    L(3, 1, "3.1 El modelo y el supuesto de media condicional cero", "lectura", r"""
### El modelo
$$y = \beta_0 + \beta_1 x + u$$
- $y$: variable dependiente (explicada).
- $x$: variable independiente (explicativa, regresor).
- $u$: error, todo lo demás que afecta a $y$.
- $\beta_1$: cambio en $y$ cuando $x$ aumenta en una unidad, **si $u$ no cambia**: $\Delta y = \beta_1 \Delta x$ cuando $\Delta u = 0$.

### El supuesto crucial
$$E(u \mid x) = 0$$
El promedio de los factores no observados es el mismo para cualquier valor de $x$. En el ejemplo de salario y educación, exige que la habilidad promedio sea igual para quienes tienen 8, 12 o 16 años de educación. Si las personas más hábiles estudian más, el supuesto **falla** y $\beta_1$ no mide un efecto causal.

### Función de regresión poblacional
Con $E(u \mid x) = 0$:
$$E(y \mid x) = \beta_0 + \beta_1 x$$
Para cada $x$, el promedio de $y$ está sobre la recta; los valores individuales se dispersan a su alrededor.
"""),
    L(3, 2, "3.2 Mínimos cuadrados ordinarios (MCO)", "lectura", r"""
### La idea
Elegir $\hat\beta_0, \hat\beta_1$ para que la recta quede lo más cerca posible de los datos, minimizando la **suma de residuos al cuadrado**:
$$\min_{b_0, b_1} \sum_{i=1}^n (y_i - b_0 - b_1 x_i)^2$$

### Solución
$$\hat\beta_1 = \frac{\sum (x_i - \bar x)(y_i - \bar y)}{\sum (x_i - \bar x)^2} = \frac{\widehat{Cov}(x,y)}{\widehat{Var}(x)} \qquad \hat\beta_0 = \bar y - \hat\beta_1 \bar x$$
Solo exige que $x$ varíe en la muestra.

### Valores ajustados y residuos
$$\hat y_i = \hat\beta_0 + \hat\beta_1 x_i \qquad \hat u_i = y_i - \hat y_i$$

### Propiedades algebraicas (se cumplen siempre)
1. $\sum \hat u_i = 0$: los residuos suman cero.
2. $\sum x_i \hat u_i = 0$: residuos y regresor no están correlacionados en la muestra.
3. El punto $(\bar x, \bar y)$ está sobre la recta.

### Ejemplo (wage1)
$$\widehat{salario} = -0{,}905 + 0{,}541\,educ$$
Cada año adicional de educación se asocia con 54 centavos más por hora. El intercepto negativo no tiene interpretación útil: casi nadie tiene cero años de educación.
"""),
    L(3, 3, "3.3 Bondad de ajuste, unidades y forma funcional", "lectura", r"""
### Descomposición de la variación
$$\underbrace{\sum (y_i - \bar y)^2}_{STC} = \underbrace{\sum (\hat y_i - \bar y)^2}_{SEC} + \underbrace{\sum \hat u_i^2}_{SRC}$$

### Coeficiente de determinación
$$R^2 = \frac{SEC}{STC} = 1 - \frac{SRC}{STC}$$
Proporción de la variación de $y$ explicada por $x$. En el ejemplo de salarios, $R^2 = 0{,}165$: la educación explica el 16,5% de la variación salarial. Un $R^2$ bajo **no** implica que $\hat\beta_1$ esté mal estimado; un $R^2$ alto **no** implica causalidad.

### Cambio de unidades
Si $y$ se multiplica por $c$, ambos coeficientes se multiplican por $c$. Si $x$ se multiplica por $c$, la pendiente se divide por $c$. El $R^2$ no cambia.

### Formas funcionales con logaritmos
| Modelo | Ecuación | Interpretación de β₁ |
|---|---|---|
| Nivel-nivel | $y = \beta_0 + \beta_1 x$ | $\Delta y = \beta_1 \Delta x$ |
| Log-nivel | $\log y = \beta_0 + \beta_1 x$ | $\%\Delta y \approx 100\beta_1 \Delta x$ |
| Nivel-log | $y = \beta_0 + \beta_1 \log x$ | $\Delta y \approx (\beta_1/100)\%\Delta x$ |
| Log-log | $\log y = \beta_0 + \beta_1 \log x$ | Elasticidad: $\%\Delta y = \beta_1\,\%\Delta x$ |

Con wage1: $\widehat{\log(salario)} = 0{,}584 + 0{,}083\,educ$. Un año más de educación se asocia con un salario **8,3% mayor**. Es el **rendimiento de la educación** de la ecuación de Mincer (1974).
"""),
    L(3, 4, "3.4 Supuestos y propiedades estadísticas de MCO", "lectura", r"""
### Supuestos del modelo de regresión simple (RLS)
| | Supuesto |
|---|---|
| RLS.1 | Lineal en parámetros: $y = \beta_0 + \beta_1 x + u$ |
| RLS.2 | Muestreo aleatorio |
| RLS.3 | Variación muestral de $x$ |
| RLS.4 | Media condicional cero: $E(u \mid x) = 0$ |
| RLS.5 | Homocedasticidad: $Var(u \mid x) = \sigma^2$ |

### Insesgadez
Bajo RLS.1–RLS.4: $E(\hat\beta_0) = \beta_0$ y $E(\hat\beta_1) = \beta_1$. Si falla RLS.4, MCO está **sesgado**.

### Varianza
Bajo RLS.1–RLS.5:
$$Var(\hat\beta_1) = \frac{\sigma^2}{\sum (x_i - \bar x)^2} = \frac{\sigma^2}{STC_x}$$
La precisión aumenta con menos ruido ($\sigma^2$ pequeña) y con más variación de $x$ (por eso ayudan muestras grandes y diversas).

### Estimación de σ²
$$\hat\sigma^2 = \frac{SRC}{n - 2} \qquad se(\hat\beta_1) = \frac{\hat\sigma}{\sqrt{STC_x}}$$
Se divide por $n-2$ porque se estimaron dos parámetros (grados de libertad).
"""),
    L(3, 5, "3.5 Práctica: rendimiento de la educación", "practica", SETUP + r"""
### Enunciado
1. Estima $salario = \beta_0 + \beta_1 educ + u$ con `wage1`.
2. ¿Qué salario predice el modelo para alguien con 12 años de educación?
3. Estima el modelo log-nivel e interpreta.
4. Verifica la fórmula $\hat\beta_1 = \widehat{Cov}(x,y)/\widehat{Var}(x)$.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf

df = woo.data("wage1")
m = smf.ols("wage ~ educ", data=df).fit()
print(m.summary().tables[1])
print("R²:", round(m.rsquared, 4))                         # 0.1648
print("Predicción con educ=12:", round(m.predict({"educ": [12]})[0], 4))   # 5.5915

m_log = smf.ols("np.log(wage) ~ educ", data=df).fit()
print("β1 log-nivel:", round(m_log.params["educ"], 4))    # 0.0827

b1 = np.cov(df.educ, df.wage)[0, 1] / np.var(df.educ, ddof=1)
print("β1 manual:", round(b1, 4))                          # 0.5414
```

**Interpretación:** un año adicional de educación se asocia con 0,54 dólares más por hora, o con un salario aproximadamente 8,3% mayor. Recuerda que esto es una **asociación**: el supuesto $E(u \mid educ) = 0$ es dudoso si la habilidad no observada está correlacionada con la educación.
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("El estimador MCO de la pendiente es:",
          ["Cov(x,y)/Var(y)", "Cov(x,y)/Var(x)", "Var(x)/Cov(x,y)", "Corr(x,y)"], 1, ""),
        Q("Una propiedad algebraica de MCO es que:",
          ["Los residuos suman cero", "El R² es 1", "Los errores son normales", "No hay intercepto"], 0, ""),
        Q("En log(salario) = 0,584 + 0,083·educ, un año más de educación se asocia con:",
          ["0,083 dólares más", "8,3% más de salario", "83% más", "0,83% más"], 1, ""),
        Q("En un modelo log-log, β₁ es:",
          ["Una semielasticidad", "Una elasticidad", "Un cambio en niveles", "El R²"], 1, ""),
        Q("La insesgadez de MCO requiere sobre todo que:",
          ["R² sea alto", "E(u|x) = 0", "n > 1.000", "Los errores sean normales"], 1, ""),
        Q("La varianza de β̂₁ disminuye cuando:",
          ["Aumenta σ²", "Aumenta la variación de x", "Disminuye n", "Se agregan unidades a y"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4. REGRESIÓN MÚLTIPLE
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4 (Básico): Regresión Lineal Múltiple — Estimación", [
    L(4, 1, "4.1 Por qué necesitamos más de una variable", "lectura", r"""
### El modelo
$$y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_k x_k + u$$
Incluir más variables permite **controlar** factores que de otro modo estarían en $u$ y harían fallar $E(u \mid x) = 0$.

### Interpretación ceteris paribus
$\beta_j$ es el efecto de $x_j$ sobre $y$ **manteniendo constantes las demás variables incluidas**:
$$\Delta \hat y = \hat\beta_1 \Delta x_1 \quad \text{si } \Delta x_2 = \dots = \Delta x_k = 0$$
La regresión múltiple hace en los datos lo que no podemos hacer en un experimento: comparar personas con igual experiencia y antigüedad que difieren en educación.

### Ejemplo (wage1)
$$\widehat{\log(salario)} = 0{,}284 + 0{,}092\,educ + 0{,}0041\,exper + 0{,}022\,tenure$$
Manteniendo fijas la experiencia y la antigüedad, un año más de educación se asocia con un salario 9,2% mayor (frente al 8,3% de la regresión simple).

### Interpretación de "dejar fuera el efecto" (Frisch-Waugh-Lovell)
$\hat\beta_1$ es igual a la pendiente de regresar $y$ sobre los **residuos** de regresar $x_1$ sobre las demás variables. Es decir, usa solo la parte de $x_1$ que no está explicada por los otros regresores (Frisch y Waugh, 1933; Lovell, 1963).
"""),
    L(4, 2, "4.2 MCO en forma matricial y bondad de ajuste", "lectura", r"""
### Notación matricial
$$\mathbf{y} = \mathbf{X}\boldsymbol\beta + \mathbf{u}$$
con $\mathbf{X}$ de dimensión $n \times (k+1)$ (una columna de unos para el intercepto).

### Estimador
Minimizando $(\mathbf{y} - \mathbf{X}\mathbf{b})'(\mathbf{y} - \mathbf{X}\mathbf{b})$:
$$\hat{\boldsymbol\beta} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{y}$$
Requiere que $\mathbf{X}'\mathbf{X}$ sea invertible: **ninguna variable puede ser combinación lineal exacta de las demás**.

### Propiedades algebraicas
$\mathbf{X}'\hat{\mathbf{u}} = \mathbf{0}$: los residuos son ortogonales a todos los regresores.

### R² en la regresión múltiple
$R^2 = 1 - SRC/STC$. **Nunca disminuye** al agregar una variable, aunque sea irrelevante. Por eso no se usa para decidir qué variables incluir (veremos el $R^2$ ajustado en el Módulo 6).

### Matriz de varianzas
Bajo homocedasticidad:
$$Var(\hat{\boldsymbol\beta} \mid \mathbf{X}) = \sigma^2 (\mathbf{X}'\mathbf{X})^{-1} \qquad \hat\sigma^2 = \frac{SRC}{n - k - 1}$$
"""),
    L(4, 3, "4.3 Sesgo por variable omitida", "lectura", r"""
### El problema
Modelo verdadero: $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + u$. Estimamos sin $x_2$:
$$\tilde y = \tilde\beta_0 + \tilde\beta_1 x_1$$

### La fórmula del sesgo
$$E(\tilde\beta_1) = \beta_1 + \beta_2\,\tilde\delta_1$$
donde $\tilde\delta_1$ es la pendiente de regresar $x_2$ sobre $x_1$. El sesgo es $\beta_2\,\tilde\delta_1$ y desaparece solo si $\beta_2 = 0$ (la variable no importa) o si $x_1$ y $x_2$ no están correlacionadas.

### Dirección del sesgo
| | $Corr(x_1, x_2) > 0$ | $Corr(x_1, x_2) < 0$ |
|---|---|---|
| $\beta_2 > 0$ | Sesgo positivo | Sesgo negativo |
| $\beta_2 < 0$ | Sesgo negativo | Sesgo positivo |

### Ejemplo: habilidad omitida
En $\log(salario) = \beta_0 + \beta_1 educ + \beta_2 habil + u$, la habilidad aumenta el salario ($\beta_2 > 0$) y se correlaciona positivamente con la educación. Omitirla **sobreestima** el rendimiento de la educación.

### Incluir variables irrelevantes
No genera sesgo, pero puede aumentar la varianza de los estimadores. Omitir una variable relevante genera sesgo; incluir una irrelevante solo cuesta precisión.
"""),
    L(4, 4, "4.4 Varianza, multicolinealidad y teorema de Gauss-Markov", "lectura", r"""
### Varianza de un coeficiente
$$Var(\hat\beta_j) = \frac{\sigma^2}{STC_j\,(1 - R_j^2)}$$
- $STC_j$: variación total de $x_j$.
- $R_j^2$: $R^2$ de regresar $x_j$ sobre los **demás** regresores.

### Multicolinealidad
Cuando $R_j^2$ es cercano a 1, $x_j$ está muy correlacionada con las demás variables y su coeficiente se estima con poca precisión. **No** viola ningún supuesto ni sesga los estimadores; solo los hace imprecisos.

**Factor de inflación de la varianza (VIF):**
$$VIF_j = \frac{1}{1 - R_j^2}$$
Una regla práctica señala preocupación con VIF > 10, pero el umbral es arbitrario: lo que importa es si el error estándar permite responder la pregunta.

### Supuestos del modelo de regresión múltiple (RLM)
RLM.1 linealidad, RLM.2 muestreo aleatorio, RLM.3 **sin colinealidad perfecta**, RLM.4 $E(u \mid x_1, \dots, x_k) = 0$, RLM.5 homocedasticidad.

### Teorema de Gauss-Markov
Bajo RLM.1–RLM.5, MCO es el **Mejor Estimador Lineal Insesgado (MELI)**: entre todos los estimadores lineales e insesgados, tiene la menor varianza. Si falla la homocedasticidad, MCO sigue siendo insesgado pero deja de ser el mejor (Módulo 8).
"""),
    L(4, 5, "4.5 Práctica: regresión múltiple y sesgo por variable omitida", "practica", SETUP + r"""
### Enunciado
1. Estima $\log(salario) = \beta_0 + \beta_1 educ + \beta_2 exper + \beta_3 tenure + u$.
2. Compara el coeficiente de educación con el de la regresión simple.
3. Calcula los VIF.
4. Simula el sesgo por variable omitida.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor as vif

df = woo.data("wage1")
m = smf.ols("np.log(wage) ~ educ + exper + tenure", data=df).fit()
print(m.params.round(4))        # educ 0.0920, exper 0.0041, tenure 0.0221
print("R²:", round(m.rsquared, 4))    # 0.3160

X = sm.add_constant(df[["educ", "exper", "tenure"]])
print({c: round(vif(X.values, i), 3) for i, c in enumerate(X.columns) if c != "const"})

# Simulación del sesgo por variable omitida
rng = np.random.default_rng(42)
n = 2000
habil = rng.normal(size=n)
educ = 12 + 2 * habil + rng.normal(size=n)          # habilidad y educación correlacionadas
lw = 1 + 0.08 * educ + 0.10 * habil + rng.normal(scale=0.4, size=n)
sim = pd.DataFrame({"lw": lw, "educ": educ, "habil": habil})
print("Con habilidad:", round(smf.ols("lw ~ educ + habil", sim).fit().params["educ"], 4))
print("Sin habilidad:", round(smf.ols("lw ~ educ", sim).fit().params["educ"], 4))
```

**Interpretación:** con controles, el rendimiento de la educación es 9,2%. Los VIF son bajos (1,11; 1,48; 1,35): no hay multicolinealidad preocupante. En la simulación, omitir la habilidad infla el coeficiente de la educación, como predice la fórmula del sesgo.
"""),
    quiz(4, 6, "Quiz Módulo 4", [
        Q("En regresión múltiple, β₁ mide el efecto de x₁:",
          ["Sin importar las demás variables", "Manteniendo constantes las demás variables incluidas",
           "Solo si R² > 0,5", "Sobre el error"], 1, ""),
        Q("Si se omite x₂ con β₂ > 0 y Corr(x₁, x₂) < 0, el sesgo de β̃₁ es:",
          ["Positivo", "Negativo", "Cero", "Indeterminado"], 1, ""),
        Q("La multicolinealidad alta (no perfecta):",
          ["Sesga a MCO", "Aumenta la varianza de los estimadores", "Viola Gauss-Markov", "Hace el R² negativo"], 1, ""),
        Q("Si R²ⱼ = 0,9, el VIF de xⱼ es:",
          ["0,9", "1,9", "10", "90"], 2, "1/(1 − 0,9) = 10."),
        Q("El teorema de Gauss-Markov dice que, bajo sus supuestos, MCO es:",
          ["Consistente aunque haya endogeneidad", "El mejor estimador lineal insesgado",
           "Normal en muestras pequeñas", "Robusto a heterocedasticidad"], 1, ""),
        Q("Agregar una variable irrelevante al modelo:",
          ["Sesga los demás coeficientes", "No sesga pero puede aumentar la varianza",
           "Reduce siempre el R²", "Viola RLM.3"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 5. INFERENCIA
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5 (Básico): Inferencia en la Regresión Múltiple", [
    L(5, 1, "5.1 Distribución muestral de los estimadores", "lectura", r"""
### Supuesto de normalidad (RLM.6)
$u$ es independiente de las $x$ y $u \sim N(0, \sigma^2)$. Los supuestos RLM.1–RLM.6 forman el **modelo lineal clásico**.

### Consecuencia
$$\hat\beta_j \sim N\big(\beta_j,\ Var(\hat\beta_j)\big) \quad\Rightarrow\quad \frac{\hat\beta_j - \beta_j}{se(\hat\beta_j)} \sim t_{n-k-1}$$
Usamos $t$ y no la normal porque $\sigma$ se estima.

### ¿Y si los errores no son normales?
Con muestras grandes no importa: por el teorema central del límite, el estadístico t es **asintóticamente normal** bajo RLM.1–RLM.5 (Módulo 6). La normalidad exacta solo es relevante en muestras pequeñas.
"""),
    L(5, 2, "5.2 La prueba t sobre un coeficiente", "lectura", r"""
### Estadístico
Para $H_0: \beta_j = 0$:
$$t = \frac{\hat\beta_j}{se(\hat\beta_j)}$$

### Regla de decisión (nivel α)
| Alternativa | Rechazar H₀ si |
|---|---|
| $H_1: \beta_j \neq 0$ | $|t| > c_{\alpha/2}$ |
| $H_1: \beta_j > 0$ | $t > c_\alpha$ |
| $H_1: \beta_j < 0$ | $t < -c_\alpha$ |

Con muchos grados de libertad, el valor crítico de dos colas al 5% es ≈ 1,96.

### Probar otros valores
$H_0: \beta_j = a$ → $t = (\hat\beta_j - a)/se(\hat\beta_j)$. Por ejemplo, en un modelo log-log se puede probar si una elasticidad es igual a 1.

### Ejemplo (wage1)
Para educación: $\hat\beta = 0{,}0920$, $se = 0{,}0073$, $t = 12{,}56$: se rechaza con holgura que la educación no tenga relación con el salario.

### Significancia estadística vs. económica
Un coeficiente puede ser estadísticamente significativo pero económicamente irrelevante (con muestras enormes casi todo es "significativo"), o importante pero impreciso. Siempre se reportan la **magnitud** y el **intervalo de confianza**, no solo los asteriscos (McCloskey y Ziliak, 1996).
"""),
    L(5, 3, "5.3 Intervalos de confianza y combinaciones lineales", "lectura", r"""
### Intervalo de confianza
$$\hat\beta_j \pm c_{0{,}025}\cdot se(\hat\beta_j)$$
Para educación en wage1: $[0{,}0776;\ 0{,}1064]$. Contiene todos los valores de $\beta_j$ que no se rechazarían al 5% con una prueba de dos colas.

### Probar una combinación lineal
¿Rinde igual un año de universidad técnica que uno de universidad profesional? $H_0: \beta_1 = \beta_2$.
$$t = \frac{\hat\beta_1 - \hat\beta_2}{se(\hat\beta_1 - \hat\beta_2)}, \qquad se(\hat\beta_1 - \hat\beta_2) = \sqrt{Var(\hat\beta_1) + Var(\hat\beta_2) - 2Cov(\hat\beta_1, \hat\beta_2)}$$
La covarianza entre estimadores **importa**. Un truco práctico es reparametrizar el modelo para que la combinación aparezca como un solo coeficiente.
"""),
    L(5, 4, "5.4 La prueba F de restricciones múltiples", "lectura", r"""
### Planteamiento
¿Son conjuntamente irrelevantes $q$ variables? $H_0: \beta_{k-q+1} = \dots = \beta_k = 0$.

### Estadístico
Se comparan el modelo **no restringido** (todas las variables) y el **restringido** (sin las $q$):
$$F = \frac{(SRC_r - SRC_{nr})/q}{SRC_{nr}/(n - k - 1)} \sim F_{q,\ n-k-1}$$
Equivalente en términos de $R^2$ (si la variable dependiente es la misma):
$$F = \frac{(R^2_{nr} - R^2_r)/q}{(1 - R^2_{nr})/(n - k - 1)}$$

### Por qué no basta con pruebas t individuales
Variables muy correlacionadas pueden ser individualmente no significativas y **conjuntamente** muy significativas: la multicolinealidad infla los errores estándar individuales, pero no impide detectar el efecto conjunto.

### Significancia global
La prueba F que reporta todo software prueba que **todos** los coeficientes (menos el intercepto) son cero.

### Ejemplo (wage1)
$H_0$: experiencia y antigüedad no afectan el salario ($q = 2$). $F = 49{,}69$, valor p ≈ 0: se rechaza.
"""),
    L(5, 5, "5.5 Práctica: pruebas t, F e intervalos", "practica", SETUP + r"""
### Enunciado
Con el modelo $\log(salario) = \beta_0 + \beta_1 educ + \beta_2 exper + \beta_3 tenure + u$:
1. Reporta el estadístico t y el intervalo de confianza del 95% de la educación.
2. Prueba conjuntamente $H_0: \beta_2 = \beta_3 = 0$.
3. Calcula el t de la antigüedad.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf

df = woo.data("wage1")
m = smf.ols("np.log(wage) ~ educ + exper + tenure", data=df).fit()
print("t educ:", round(m.tvalues["educ"], 3))                  # 12.555
print("IC95% educ:", m.conf_int().loc["educ"].round(4).tolist())  # [0.0776, 0.1064]
print("t tenure:", round(m.tvalues["tenure"], 3))              # 7.133

f = m.f_test("exper = 0, tenure = 0")
print("F =", round(float(f.fvalue), 2), " p =", float(f.pvalue))   # 49.69, ≈ 0

# Versión manual con modelos restringido y no restringido
r = smf.ols("np.log(wage) ~ educ", data=df).fit()
F = ((r.ssr - m.ssr) / 2) / (m.ssr / m.df_resid)
print("F manual:", round(F, 2))
```

**Interpretación:** la educación es muy significativa y el intervalo indica un rendimiento entre 7,8% y 10,6%. La experiencia y la antigüedad son conjuntamente significativas.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("Con β̂ = 0,5 y se = 0,2, el estadístico t para H₀: β = 0 es:",
          ["0,1", "2,5", "0,4", "0,7"], 1, ""),
        Q("Con muchos grados de libertad, el valor crítico de dos colas al 5% es aproximadamente:",
          ["1,64", "1,96", "2,58", "3,00"], 1, ""),
        Q("Un intervalo de confianza del 95% para βⱼ que no contiene el cero implica:",
          ["Que se rechaza H₀: βⱼ = 0 al 5% (dos colas)", "Que βⱼ es grande",
           "Que el modelo es causal", "Nada"], 0, ""),
        Q("La prueba F se usa para:",
          ["Probar un solo coeficiente", "Probar varias restricciones a la vez", "Medir heterocedasticidad", "Calcular el R²"], 1, ""),
        Q("Dos variables muy correlacionadas pueden ser:",
          ["Individualmente no significativas pero conjuntamente significativas",
           "Siempre significativas", "Siempre irrelevantes", "Causa de sesgo"], 0, ""),
        Q("Para probar H₀: β₁ = β₂ se necesita, además de las varianzas:",
          ["El R²", "La covarianza entre β̂₁ y β̂₂", "La media de y", "Nada más"], 1, ""),
    ]),
])

MODULES = [M1, M2, M3, M4, M5]
