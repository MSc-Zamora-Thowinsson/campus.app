"""Nivel avanzado (II): Módulos 15 y 16."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 15. SERIES DE TIEMPO AVANZADAS
# ---------------------------------------------------------------------------
M15 = module(15, "Módulo 15 (Avanzado): Series de Tiempo — Estacionariedad, Raíces Unitarias, VAR y Volatilidad", [
    L(15, 1, "15.1 Estacionariedad y modelos ARMA", "lectura", r"""
### Estacionariedad (débil)
Una serie es estacionaria si su media y su varianza son constantes y la covarianza entre $y_t$ y $y_{t-h}$ depende solo de $h$. Además, se requiere **dependencia débil**: la correlación desaparece al aumentar $h$. Es la condición para que la LGN y el TCL funcionen en series de tiempo.

### Procesos básicos
- **Ruido blanco:** media cero, varianza constante, sin correlación.
- **AR(1):** $y_t = c + \phi y_{t-1} + e_t$, estacionario si $|\phi| < 1$. Media $c/(1 - \phi)$.
- **MA(1):** $y_t = \mu + e_t + \theta e_{t-1}$.
- **ARMA(p, q):** combina ambos.

### Identificación (Box y Jenkins, 1970)
| Proceso | Autocorrelación (ACF) | Autocorrelación parcial (PACF) |
|---|---|---|
| AR(p) | Decae gradualmente | Se corta después del rezago p |
| MA(q) | Se corta después del rezago q | Decae gradualmente |
| ARMA | Decae | Decae |

### Metodología Box-Jenkins
1. Identificar (ACF, PACF, criterios AIC y BIC).
2. Estimar (máxima verosimilitud).
3. Diagnosticar: los residuos deben ser ruido blanco (prueba de Ljung-Box, 1978).
4. Pronosticar.

### Ejemplo (phillips, desempleo de EE. UU. 1948–2003)
Un AR(1) estima $\hat\phi = 0{,}75$: el desempleo es persistente pero vuelve a su media.
"""),
    L(15, 2, "15.2 Raíces unitarias y regresión espuria", "lectura", r"""
### Caminata aleatoria
$$y_t = y_{t-1} + e_t$$
Es un AR(1) con $\phi = 1$ (**raíz unitaria**). Los choques son **permanentes**, la varianza crece con el tiempo y la serie no vuelve a una media. Se dice integrada de orden 1, I(1): su primera diferencia es estacionaria.

### Regresión espuria (Granger y Newbold, 1974)
Regresar una caminata aleatoria sobre otra **independiente** produce con frecuencia estadísticos t "significativos" y $R^2$ altos. La inferencia usual no sirve con series I(1). Phillips (1986) dio la explicación teórica.

### Prueba de Dickey-Fuller aumentada (Dickey y Fuller, 1979)
$$\Delta y_t = \alpha + \theta y_{t-1} + \sum_{j=1}^p \gamma_j \Delta y_{t-j} + e_t$$
$H_0: \theta = 0$ (raíz unitaria) frente a $H_1: \theta < 0$ (estacionaria). El estadístico t **no** sigue la distribución t usual: se usan valores críticos de Dickey-Fuller (al 5%, cerca de −2,86 con constante). Se puede agregar una tendencia.

### KPSS (Kwiatkowski, Phillips, Schmidt y Shin, 1992)
Invierte las hipótesis: $H_0$ es estacionariedad. Usar ADF y KPSS juntos da una conclusión más robusta.

### Ejemplo (phillips)
ADF del desempleo: −2,87 (p = 0,049); de la inflación: −3,15 (p = 0,023). Con 56 observaciones anuales, la evidencia contra la raíz unitaria es moderada. Las pruebas tienen poca potencia en muestras pequeñas.

### Regla práctica
Si una serie es I(1), se trabaja en diferencias, salvo que haya **cointegración**.
"""),
    L(15, 3, "15.3 Cointegración y modelo de corrección de errores", "lectura", r"""
### Definición (Engle y Granger, 1987)
Dos series I(1) están **cointegradas** si alguna combinación lineal $y_t - \beta x_t$ es estacionaria. Comparten una tendencia estocástica común y mantienen una relación de **equilibrio de largo plazo**.

*Ejemplos:* consumo e ingreso, tasas de interés de corto y largo plazo, precios de un mismo bien en dos mercados (paridad del poder adquisitivo).

### Prueba de Engle-Granger
1. Regresar $y_t$ sobre $x_t$ por MCO.
2. Aplicar Dickey-Fuller a los residuos, con valores críticos especiales (más negativos que los de ADF).

Con más de dos variables se usa el procedimiento de **Johansen (1988)**, que permite varios vectores de cointegración.

### Modelo de corrección de errores (MCE)
$$\Delta y_t = \alpha_0 + \gamma \Delta x_t + \delta\,(y_{t-1} - \beta x_{t-1}) + e_t, \qquad \delta < 0$$
- $\gamma$: efecto de corto plazo.
- $\beta$: relación de largo plazo.
- $\delta$: **velocidad de ajuste**. Si $y$ está por encima de su equilibrio, tiende a bajar.

Engle y Granger recibieron el Nobel en 2003: Engle por la volatilidad (ARCH) y Granger por la cointegración.
"""),
    L(15, 4, "15.4 VAR, causalidad de Granger y volatilidad (ARCH-GARCH)", "lectura", r"""
### Vectores autorregresivos (Sims, 1980)
Cada variable se explica por sus rezagos y los rezagos de las demás:
$$\mathbf{y}_t = \mathbf{c} + \mathbf{A}_1 \mathbf{y}_{t-1} + \dots + \mathbf{A}_p \mathbf{y}_{t-p} + \mathbf{e}_t$$
Tratan todas las variables como endógenas. Son la herramienta estándar de los bancos centrales para estudiar la transmisión de la política monetaria.

- **Funciones de impulso-respuesta:** trayectoria de cada variable ante un choque. Requieren supuestos de identificación (por ejemplo, ordenamiento recursivo de Cholesky).
- **Descomposición de la varianza:** qué porcentaje de la variación de cada variable se debe a cada choque.

### Causalidad de Granger (Granger, 1969)
$x$ "causa en el sentido de Granger" a $y$ si los rezagos de $x$ mejoran el pronóstico de $y$ dados los rezagos de $y$. Es **precedencia predictiva**, no causalidad en el sentido de los Módulos 11 y 14.

### Volatilidad condicional
Los rendimientos financieros muestran **agrupamiento de volatilidad**: periodos agitados seguidos de periodos agitados.
- **ARCH(q)** (Engle, 1982): $\sigma_t^2 = \alpha_0 + \alpha_1 e_{t-1}^2 + \dots$
- **GARCH(1,1)** (Bollerslev, 1986): $\sigma_t^2 = \omega + \alpha e_{t-1}^2 + \beta \sigma_{t-1}^2$. Si $\alpha + \beta$ está cerca de 1, la volatilidad es muy persistente.

Se usan para medir el riesgo (valor en riesgo), valorar opciones y estudiar la volatilidad de la TRM o de las acciones de la Bolsa de Valores de Colombia.
"""),
    L(15, 5, "15.5 Práctica: raíces unitarias, AR(1) y la tasa natural de desempleo", "practica", SETUP + r"""
### Enunciado
Con `phillips` (EE. UU., 1948–2003):
1. Aplica la prueba ADF (con constante y 1 rezago) al desempleo y a la inflación.
2. Estima un AR(1) para el desempleo y pronostica el siguiente año.
3. Estima la curva de Phillips aumentada con expectativas $\Delta inf_t = \beta_0 + \beta_1 unem_t + e_t$ y calcula la tasa natural $-\hat\beta_0/\hat\beta_1$.

```python
import wooldridge as woo
import statsmodels.formula.api as smf
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.arima.model import ARIMA

p = woo.data("phillips")
for v in ["unem", "inf"]:
    stat, pval, *_ = adfuller(p[v], regression="c", maxlag=1, autolag=None)
    print(f"ADF {v}: {stat:.3f} (p = {pval:.3f})")           # unem -2.868 | inf -3.149

ar = ARIMA(p["unem"].values, order=(1, 0, 0)).fit()
print("φ:", round(ar.params[1], 4), "| pronóstico:", round(float(ar.forecast(1)[0]), 3))   # 0.7493 | 5.890

ph = smf.ols("cinf ~ unem", data=p.dropna(subset=["cinf"])).fit()
print(ph.params.round(4))                                      # 2.8282, -0.5176
print("Tasa natural:", round(-ph.params["Intercept"] / ph.params["unem"], 2))   # 5.46
```

**Interpretación:** el desempleo es persistente (φ ≈ 0,75). La curva de Phillips aumentada implica una tasa natural de desempleo cercana a 5,5%: cuando el desempleo está por debajo de ese nivel, la inflación tiende a acelerarse.
"""),
    quiz(15, 6, "Quiz Módulo 15", [
        Q("Un AR(1) con φ = 1 es:",
          ["Estacionario", "Una caminata aleatoria (raíz unitaria)", "Ruido blanco", "Un MA(1)"], 1, ""),
        Q("La hipótesis nula de la prueba ADF es:",
          ["Estacionariedad", "Raíz unitaria", "Normalidad", "Homocedasticidad"], 1, ""),
        Q("Regresar dos caminatas aleatorias independientes suele producir:",
          ["R² cercano a 0", "Una regresión espuria con t significativos", "Cointegración", "Errores normales"], 1, ""),
        Q("Dos series I(1) están cointegradas si:",
          ["Son independientes", "Una combinación lineal de ellas es estacionaria", "Tienen la misma media", "Son ruido blanco"], 1, ""),
        Q("La causalidad de Granger mide:",
          ["Efectos causales experimentales", "Precedencia predictiva", "Correlación contemporánea", "Cointegración"], 1, ""),
        Q("Un GARCH(1,1) modela:",
          ["La media condicional", "La varianza condicional (volatilidad)", "La tendencia", "La estacionalidad"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 16. FRONTERAS: ECONOMETRÍA Y MACHINE LEARNING + PROYECTO
# ---------------------------------------------------------------------------
M16 = module(16, "Módulo 16 (Avanzado): Regresión Cuantílica, Machine Learning y Proyecto Final", [
    L(16, 1, "16.1 Regresión cuantílica", "lectura", r"""
### Más allá de la media
MCO estima la media condicional. La **regresión cuantílica** (Koenker y Bassett, 1978) estima cualquier cuantil condicional $Q_\tau(y \mid \mathbf{x})$, minimizando una suma ponderada de desviaciones absolutas:
$$\min_{\boldsymbol\beta} \sum_i \rho_\tau(y_i - \mathbf{x}_i\boldsymbol\beta), \qquad \rho_\tau(u) = u\,(\tau - \mathbf{1}[u < 0])$$
Con $\tau = 0{,}5$ es la regresión de mediana (LAD), robusta a valores atípicos.

### Para qué sirve
- Estudiar si un efecto difiere a lo largo de la distribución: ¿el rendimiento de la educación es igual para quienes ganan poco que para quienes ganan mucho?
- Analizar desigualdad, brechas salariales en la parte alta (techo de cristal) y baja (pisos pegajosos) de la distribución.

### Ejemplo (wage1)
Rendimiento de la educación (con experiencia y antigüedad):
| Cuantil | 0,10 | 0,50 | 0,90 |
|---|---|---|---|
| Coeficiente | 0,053 | 0,095 | 0,098 |

La educación rinde menos en la parte baja de la distribución salarial.

### Cuidado con la interpretación
La regresión cuantílica condicional describe cómo cambia el cuantil de la distribución **condicional**, no el resultado de un individuo que se mantiene en el mismo cuantil.
"""),
    L(16, 2, "16.2 Predicción, sesgo-varianza y regularización", "lectura", r"""
### Dos objetivos distintos
- **Inferencia** (estimar $\hat\beta$ con significado causal): el foco de este curso.
- **Predicción** ($\hat y$ preciso fuera de la muestra): el foco del aprendizaje automático (*machine learning*).

Mullainathan y Spiess (2017) lo resumen así: el machine learning es bueno para $\hat y$, no necesariamente para $\hat\beta$.

### El dilema sesgo-varianza
$$E[(y - \hat f(x))^2] = \text{Sesgo}^2 + \text{Varianza} + \sigma^2$$
Modelos muy flexibles ajustan el ruido de la muestra (**sobreajuste**): tienen poco sesgo y mucha varianza, y predicen mal datos nuevos.

### Validación cruzada
Dividir los datos en $K$ partes; estimar con $K-1$ y evaluar en la restante; repetir. Se elige la complejidad que minimiza el error fuera de muestra.

### Regularización
Se penaliza el tamaño de los coeficientes:
- **Ridge:** $\min \sum (y_i - \mathbf{x}_i\boldsymbol\beta)^2 + \lambda\sum\beta_j^2$. Reduce los coeficientes hacia cero.
- **LASSO** (Tibshirani, 1996): penalización $\lambda\sum|\beta_j|$. Lleva algunos coeficientes **exactamente a cero**: selecciona variables.
- **Elastic net:** combina ambas.

$\lambda$ se elige por validación cruzada. Antes hay que **estandarizar** las variables.

### Otros métodos
Árboles de decisión, bosques aleatorios, *boosting* y redes neuronales capturan no linealidades e interacciones sin especificarlas.
"""),
    L(16, 3, "16.3 Machine learning para inferencia causal", "lectura", r"""
### El problema
Si se usa LASSO para elegir los controles y luego se estima el efecto con MCO, la inferencia puede ser inválida: LASSO puede descartar un confusor que predice poco a $y$ pero mucho al tratamiento.

### Doble selección (Belloni, Chernozhukov y Hansen, 2014)
1. LASSO de $y$ sobre los controles.
2. LASSO del tratamiento $D$ sobre los controles.
3. MCO de $y$ sobre $D$ y la **unión** de los controles seleccionados.

Así se protege contra omitir confusores importantes.

### Double/Debiased Machine Learning (Chernozhukov et al., 2018)
Generaliza la idea de Frisch-Waugh-Lovell:
1. Predecir $y$ con los controles usando cualquier método de ML (con *cross-fitting*) y obtener residuos $\tilde y$.
2. Predecir $D$ con los controles y obtener residuos $\tilde D$.
3. Regresar $\tilde y$ sobre $\tilde D$.

Da estimaciones $\sqrt n$-consistentes y normales del efecto, aunque los modelos de ML converjan más lento.

### Efectos heterogéneos
Los **bosques causales** (Wager y Athey, 2018) estiman cómo varía el efecto según las características: ¿a quién beneficia más un programa?

### Método generalizado de momentos (GMM)
Hansen (1982, Nobel 2013) unificó MCO, VI, MC2E y MV como casos de estimadores basados en condiciones de momentos $E[g(\mathbf{w}_i, \boldsymbol\theta)] = 0$, con ponderación óptima. Es la base de los paneles dinámicos y de muchos modelos macroeconómicos.
"""),
    L(16, 4, "16.4 Guía del proyecto final: un estudio empírico", "lectura", r"""
### Producto
Un artículo corto (12 a 18 páginas) con código reproducible, que responda una pregunta empírica con datos colombianos.

### Ideas de preguntas
- Rendimiento de la educación y brecha salarial por sexo con la GEIH (ecuación de Mincer, regresión cuantílica).
- Determinantes de la informalidad laboral (modelo logit o probit).
- Efecto de un programa o política con datos municipales (diferencias en diferencias o regresión discontinua).
- Transmisión de la tasa de política del Banco de la República a las tasas de crédito (series de tiempo, VAR).
- Determinantes del rendimiento en las pruebas Saber 11 (ICFES) con datos de panel de colegios.

### Estructura
1. **Introducción:** pregunta, motivación, resultado principal.
2. **Literatura:** 5 a 10 trabajos relevantes.
3. **Datos:** fuente, muestra, definición de variables, estadísticas descriptivas.
4. **Estrategia empírica:** ecuación, supuestos de identificación y por qué son creíbles.
5. **Resultados:** tabla principal con errores estándar adecuados (robustos, agrupados o HAC), interpretación económica.
6. **Robustez:** especificaciones alternativas, pruebas de diagnóstico, placebos.
7. **Conclusiones y limitaciones.**
8. **Referencias y anexo de código.**

### Rúbrica
| Criterio | Peso |
|---|---|
| Pregunta y motivación | 10% |
| Calidad de los datos y descriptivas | 15% |
| Estrategia de identificación | 25% |
| Estimación, diagnóstico y robustez | 25% |
| Interpretación y redacción | 15% |
| Reproducibilidad del código | 10% |
"""),
    L(16, 5, "16.5 Práctica: regresión cuantílica y LASSO", "practica", SETUP + r"""
### Enunciado
1. Con `wage1`, estima la regresión cuantílica de $\log(salario)$ sobre educación, experiencia y antigüedad para τ = 0,1; 0,5 y 0,9. Compara el coeficiente de la educación.
2. Con `wage2` (sin datos faltantes), aplica LASSO con validación cruzada de 5 particiones para predecir $\log(salario)$ con 15 variables estandarizadas.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf
from sklearn.linear_model import LassoCV
from sklearn.preprocessing import StandardScaler

w = woo.data("wage1")
for tau in [0.1, 0.5, 0.9]:
    q = smf.quantreg("np.log(wage) ~ educ + exper + tenure", w).fit(q=tau)
    print(f"τ = {tau}: educ = {q.params['educ']:.4f}")     # 0.0526 | 0.0950 | 0.0975

w2 = woo.data("wage2").dropna()
X_cols = ["hours", "IQ", "KWW", "educ", "exper", "tenure", "age", "married", "black",
          "south", "urban", "sibs", "brthord", "meduc", "feduc"]
X = StandardScaler().fit_transform(w2[X_cols])
lasso = LassoCV(cv=5, random_state=0).fit(X, w2["lwage"])
print("n =", len(w2), "| λ óptimo:", round(lasso.alpha_, 5))
print(dict(zip(X_cols, lasso.coef_.round(4))))
```

**Interpretación:** el rendimiento de la educación es menor en el decil inferior (≈ 5,3%) que en la mediana y el decil superior (≈ 9,5–9,8%). En LASSO, con un λ óptimo pequeño, casi ninguna variable se elimina. Prueba valores mayores de λ para ver cómo se van anulando coeficientes y compara el error de validación.
"""),
    quiz(16, 6, "Evaluación final integradora", [
        Q("Si se omite una variable correlacionada con x y relevante para y, MCO es:",
          ["Insesgado", "Sesgado", "Más eficiente", "Igual a VI"], 1, ""),
        Q("La heterocedasticidad afecta principalmente:",
          ["Los coeficientes", "Los errores estándar", "El R²", "La forma funcional"], 1, ""),
        Q("Con datos de panel y heterogeneidad correlacionada con x, se prefiere:",
          ["MCO agrupado", "Efectos aleatorios", "Efectos fijos", "Logit"], 2, ""),
        Q("Un instrumento débil produce:",
          ["Estimaciones VI precisas", "Sesgo hacia MCO e inferencia poco confiable", "Mayor R²", "Homocedasticidad"], 1, ""),
        Q("El supuesto de diferencias en diferencias es:",
          ["Tendencias paralelas", "Aleatorización", "Instrumento válido", "Raíz unitaria"], 0, ""),
        Q("En un probit, para interpretar magnitudes se reportan:",
          ["Los coeficientes", "Los efectos parciales promedio", "El pseudo R²", "Los residuos"], 1, ""),
        Q("Regresar dos caminatas aleatorias independientes suele dar:",
          ["Una regresión espuria", "Cointegración", "R² = 0", "Errores HAC"], 0, ""),
        Q("LASSO se diferencia de Ridge en que:",
          ["Puede llevar coeficientes exactamente a cero", "No penaliza", "Es MCO", "No requiere estandarizar"], 0, ""),
        Q("La regresión cuantílica con τ = 0,5 estima:",
          ["La media condicional", "La mediana condicional", "La varianza", "El R²"], 1, ""),
        Q("La causalidad de Granger indica:",
          ["Un efecto causal experimental", "Que los rezagos de x ayudan a predecir y", "Cointegración", "Exogeneidad"], 1, ""),
    ]),
])

MODULES = [M15, M16]
