"""Nivel intermedio (I): Módulos 6 a 8."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 6. ASINTÓTICA, FORMA FUNCIONAL Y PREDICCIÓN
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6 (Intermedio): Propiedades Asintóticas, Forma Funcional y Predicción", [
    L(6, 1, "6.1 Propiedades de MCO en muestras grandes", "lectura", r"""
### Consistencia
Bajo RLM.1–RLM.4, MCO es consistente: $\text{plim}\,\hat\beta_j = \beta_j$. Para la consistencia basta un supuesto más débil que la media condicional cero:
$$E(u) = 0, \qquad Cov(x_j, u) = 0 \text{ para todo } j$$

### Inconsistencia
En la regresión simple:
$$\text{plim}\,\hat\beta_1 - \beta_1 = \frac{Cov(x_1, u)}{Var(x_1)}$$
Si $x$ está correlacionada con el error, el problema **no se resuelve con más datos**: el estimador converge al valor equivocado.

### Normalidad asintótica
Bajo RLM.1–RLM.5 (sin necesidad de normalidad de los errores):
$$\frac{\hat\beta_j - \beta_j}{se(\hat\beta_j)} \xrightarrow{d} N(0,1)$$
Por eso las pruebas t y F son válidas en muestras grandes aunque los errores no sean normales. Además, $se(\hat\beta_j)$ se reduce aproximadamente a la tasa $1/\sqrt n$: para reducir el error estándar a la mitad hay que cuadruplicar la muestra.

### Prueba del multiplicador de Lagrange (LM)
Alternativa asintótica a la F: se regresan los residuos del modelo restringido sobre **todos** los regresores y $LM = nR^2_{\hat u} \sim \chi^2_q$.
"""),
    L(6, 2, "6.2 Más sobre formas funcionales: logaritmos, cuadráticas e interacciones", "lectura", r"""
### Logaritmos: la aproximación y el cálculo exacto
En $\log y = \beta_0 + \beta_1 x_1 + \dots$, $100\beta_1$ aproxima el cambio porcentual. La aproximación falla con coeficientes grandes; el cambio exacto es:
$$\%\Delta \hat y = 100\,[\exp(\hat\beta_1\,\Delta x_1) - 1]$$
Con $\hat\beta_1 = -0{,}297$ (brecha salarial por sexo en wage1) la aproximación da −29,7% y el cálculo exacto −25,7%.

### Términos cuadráticos
$$\log(salario) = \beta_0 + \beta_1 educ + \beta_2 exper + \beta_3 exper^2 + u$$
El efecto marginal depende del nivel: $\Delta \hat y / \Delta exper \approx \hat\beta_2 + 2\hat\beta_3\,exper$. Si $\hat\beta_2 > 0$ y $\hat\beta_3 < 0$, la relación tiene forma de U invertida con punto de giro en:
$$exper^* = \left|\frac{\hat\beta_2}{2\hat\beta_3}\right|$$
Con wage1: $0{,}0410$ y $-0{,}000714$ → punto de giro ≈ **28,7 años** de experiencia.

### Interacciones
$$y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \beta_3 x_1 x_2 + u \quad\Rightarrow\quad \frac{\partial y}{\partial x_1} = \beta_1 + \beta_3 x_2$$
El efecto de $x_1$ depende de $x_2$. $\beta_1$ solo es el efecto cuando $x_2 = 0$, que puede no tener sentido; por eso conviene **centrar** las variables en su media.

### Precios de vivienda (hprice1)
$$\widehat{\log(precio)} = -1{,}30 + 0{,}168\log(lote) + 0{,}700\log(área) + 0{,}037\,habitaciones$$
La elasticidad del precio respecto al área construida es 0,70: un 10% más de área se asocia con un precio 7% mayor.
"""),
    L(6, 3, "6.3 R² ajustado y selección de modelos", "lectura", r"""
### R² ajustado
$$\bar R^2 = 1 - \frac{SRC/(n - k - 1)}{STC/(n - 1)}$$
Penaliza agregar variables: solo aumenta si el $|t|$ de la variable nueva es mayor que 1. Puede ser negativo.

### Criterios de información
$$AIC = -2\ln L + 2(k+1) \qquad BIC = -2\ln L + (k+1)\ln n$$
Se prefiere el modelo con **menor** criterio. El BIC penaliza más la complejidad y tiende a elegir modelos más pequeños (Akaike, 1974; Schwarz, 1978).

### Modelos no anidados
Si ninguno de los modelos es caso particular del otro (por ejemplo, $y$ en función de $x$ o de $\log x$), se comparan con $\bar R^2$, criterios de información o la prueba de Davidson y MacKinnon (1981).

### Advertencias
- No se elige el modelo maximizando $R^2$: el objetivo suele ser estimar un efecto causal, no ajustar los datos.
- **No controlar demasiado:** incluir variables que son consecuencia del tratamiento ("malos controles") sesga la estimación. Por ejemplo, al estimar el efecto de la educación sobre el salario no se controla por la ocupación, porque la ocupación es en parte resultado de la educación (Angrist y Pischke, 2009).
"""),
    L(6, 4, "6.4 Predicción y análisis de residuos", "lectura", r"""
### Dos objetos distintos
1. **Valor esperado** $E(y \mid x^0)$: intervalo de confianza basado en $se(\hat y^0)$.
2. **Valor individual** $y^0$: intervalo de predicción, mucho más ancho porque incluye la varianza del error:
$$se(\hat e^0) = \sqrt{se(\hat y^0)^2 + \hat\sigma^2}$$

Aunque la muestra crezca, el intervalo de predicción individual nunca se reduce a cero: siempre queda la incertidumbre de $u$.

### Predecir y cuando el modelo está en logaritmos
$\exp(\widehat{\log y})$ **subestima** sistemáticamente $E(y \mid x)$. Con errores normales:
$$\hat y = \exp(\hat\sigma^2/2)\,\exp(\widehat{\log y})$$
Sin normalidad se usa el estimador de *smearing* de Duan (1983): se multiplica por el promedio de $\exp(\hat u_i)$.

### Uso de los residuos
Los residuos sirven para detectar observaciones atípicas y para análisis aplicados: una vivienda con residuo muy negativo está "barata" respecto a sus características; un colegio con residuo positivo obtiene mejores resultados de lo esperado dado su contexto.
"""),
    L(6, 5, "6.5 Práctica: elasticidades, cuadráticas y selección", "practica", SETUP + r"""
### Enunciado
1. Con `hprice1`, estima el modelo log-log del precio de la vivienda y reporta la elasticidad respecto al área.
2. Con `wage1`, estima un modelo con experiencia al cuadrado y calcula el punto de giro.
3. Calcula el cambio porcentual exacto de la brecha salarial con $\hat\beta = -0{,}297$.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf

h = woo.data("hprice1")
m = smf.ols("np.log(price) ~ np.log(lotsize) + np.log(sqrft) + bdrms", data=h).fit()
print(m.params.round(4))           # log(sqrft) 0.7002
print("R²:", round(m.rsquared, 4), "| R² ajustado:", round(m.rsquared_adj, 4))   # 0.6430 | 0.6302

w = woo.data("wage1")
q = smf.ols("np.log(wage) ~ educ + exper + I(exper**2)", data=w).fit()
b2, b3 = q.params["exper"], q.params["I(exper ** 2)"]
print("Punto de giro:", round(-b2 / (2 * b3), 2))     # 28.74

print("Exacto:", round(100 * (np.exp(-0.2965) - 1), 2), "%")   # -25.66 %
```

**Interpretación:** un 10% más de área construida se asocia con un precio 7% mayor. El salario crece con la experiencia hasta cerca de 29 años y luego decrece. En la muestra hay pocas personas con más experiencia, así que la parte descendente debe interpretarse con cautela.
"""),
    quiz(6, 6, "Quiz Módulo 6", [
        Q("Si Cov(x, u) ≠ 0, aumentar el tamaño de la muestra:",
          ["Elimina el sesgo", "No corrige la inconsistencia", "Hace a MCO insesgado", "Reduce la correlación"], 1, ""),
        Q("Para reducir a la mitad un error estándar, aproximadamente hay que:",
          ["Duplicar n", "Cuadruplicar n", "Reducir n a la mitad", "Agregar variables"], 1, ""),
        Q("Con log(salario) = … + 0,041·exper − 0,000714·exper², el punto de giro es aprox.:",
          ["14 años", "28,7 años", "57 años", "41 años"], 1, ""),
        Q("El R² ajustado aumenta al agregar una variable si su |t| es:",
          ["Mayor que 1", "Mayor que 1,96", "Cualquiera", "Menor que 1"], 0, ""),
        Q("El intervalo de predicción para un valor individual es más ancho que el de la media porque:",
          ["Incluye la varianza del error", "Usa otra distribución", "n es menor", "Hay heterocedasticidad"], 0, ""),
        Q("Controlar por la ocupación al estimar el efecto de la educación sobre el salario es un ejemplo de:",
          ["Buen control", "Mal control (variable consecuencia del tratamiento)", "Instrumento", "Variable proxy"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7. VARIABLES BINARIAS
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7 (Intermedio): Variables Cualitativas (Binarias)", [
    L(7, 1, "7.1 Una variable binaria como regresor", "lectura", r"""
### Variables ficticias (dummies)
Toman valor 1 o 0: mujer, área urbana, sindicalizado, recibió el programa.
$$salario = \beta_0 + \delta_0\,mujer + \beta_1\,educ + u$$
- Hombres: $E(salario \mid educ) = \beta_0 + \beta_1 educ$.
- Mujeres: $E(salario \mid educ) = (\beta_0 + \delta_0) + \beta_1 educ$.

$\delta_0$ es la diferencia en el **intercepto**: la brecha salarial entre mujeres y hombres con la misma educación. El grupo con valor 0 es el **grupo base**.

### Con la variable dependiente en logaritmos
En wage1, controlando educación, experiencia, antigüedad y sus cuadrados:
$$\hat\delta_0 = -0{,}297 \quad\Rightarrow\quad 100[\exp(-0{,}297) - 1] = -25{,}7\%$$
Las mujeres ganan cerca de 26% menos que hombres con características observables iguales. Esto no prueba discriminación (pueden faltar variables), pero cuantifica una brecha no explicada por las variables incluidas.

### Evaluación de programas
Si $D$ indica haber recibido un programa, $\delta_0$ estima su efecto **solo si** la participación no está correlacionada con factores no observados (asignación aleatoria o selección en observables). Lo retomamos en el Módulo 14.
"""),
    L(7, 2, "7.2 Varias categorías y la trampa de las variables ficticias", "lectura", r"""
### Variables con varias categorías
Región: Caribe, Andina, Pacífica, Orinoquía-Amazonía. Se crean dummies para **todas menos una** (la categoría base). Cada coeficiente es la diferencia respecto a la base.

### Trampa de las variables ficticias
Incluir dummies para todas las categorías **y** el intercepto genera colinealidad perfecta (las dummies suman uno, igual que la columna del intercepto). MCO no se puede calcular.

### Variables ordinales
Nivel educativo (primaria, secundaria, técnico, universitario) o calificación crediticia. Incluir el código 1, 2, 3, 4 como número impone efectos iguales entre niveles. Usar dummies por nivel es más flexible, y la diferencia se puede probar con una prueba F.

### Interacciones entre dummies
$mujer \times casada$ permite que el "efecto" del matrimonio difiera entre hombres y mujeres. Con cuatro grupos (hombre soltero como base), los coeficientes dan las diferencias de cada grupo respecto a la base.
"""),
    L(7, 3, "7.3 Pendientes diferentes y la prueba de Chow", "lectura", r"""
### Interacción de una dummy con una variable continua
$$\log(salario) = \beta_0 + \delta_0\,mujer + \beta_1\,educ + \delta_1\,(mujer \cdot educ) + u$$
- $\delta_0$: diferencia de intercepto.
- $\delta_1$: diferencia en el **rendimiento de la educación** entre mujeres y hombres.

En wage1, $\hat\delta_1 = -0{,}0056$ con valor p de 0,67: no hay evidencia de que el rendimiento de la educación difiera por sexo, aunque sí hay una brecha en el nivel.

### Prueba de Chow (Chow, 1960)
¿Es el mismo modelo para dos grupos? Se prueba que **todas** las diferencias (intercepto y pendientes) sean cero:
$$F = \frac{[SRC_P - (SRC_1 + SRC_2)]/(k+1)}{(SRC_1 + SRC_2)/[n - 2(k+1)]}$$
$SRC_P$ es la suma de residuos de la regresión agrupada; $SRC_1$ y $SRC_2$, las de cada grupo por separado. En series de tiempo se usa para probar **cambios estructurales** (antes y después de una reforma o una crisis).
"""),
    L(7, 4, "7.4 Variable dependiente binaria: el modelo de probabilidad lineal", "lectura", r"""
### El modelo
Si $y \in \{0, 1\}$:
$$P(y = 1 \mid \mathbf{x}) = E(y \mid \mathbf{x}) = \beta_0 + \beta_1 x_1 + \dots + \beta_k x_k$$
$\beta_j$ es el cambio en la **probabilidad** de que $y = 1$ cuando $x_j$ aumenta en una unidad.

### Ejemplo: participación laboral femenina (mroz)
Cada hijo menor de 6 años reduce la probabilidad de que una mujer participe en el mercado laboral en **26,2 puntos porcentuales**; cada año de educación la aumenta en 3,8 puntos.

### Ventajas
Fácil de estimar e interpretar. En muchos casos los efectos promedio son muy parecidos a los de logit y probit (Módulo 13).

### Limitaciones
1. Las probabilidades predichas pueden salir de [0, 1].
2. El efecto marginal es constante, lo que es poco realista en los extremos.
3. **Heterocedasticidad por construcción:** $Var(y \mid x) = p(x)[1 - p(x)]$. Se deben usar errores estándar robustos.
"""),
    L(7, 5, "7.5 Práctica: brechas salariales y participación laboral", "practica", SETUP + r"""
### Enunciado
1. Con `wage1`, estima la brecha salarial por sexo controlando educación, experiencia y antigüedad (con sus cuadrados). Calcula la brecha exacta en porcentaje.
2. Agrega la interacción mujer × educación y reporta su valor p.
3. Con `mroz`, estima el modelo de probabilidad lineal de participación laboral.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf

w = woo.data("wage1")
base = "np.log(wage) ~ female + educ + exper + I(exper**2) + tenure + I(tenure**2)"
m = smf.ols(base, data=w).fit()
print("δ female:", round(m.params["female"], 4))                         # -0.2965
print("Brecha exacta %:", round(100 * (np.exp(m.params["female"]) - 1), 2))   # -25.66

mi = smf.ols(base.replace("female + educ", "female * educ"), data=w).fit()
print("Interacción:", round(mi.params["female:educ"], 4), "p =", round(mi.pvalues["female:educ"], 3))

mz = woo.data("mroz")
lpm = smf.ols("inlf ~ nwifeinc + educ + exper + I(exper**2) + age + kidslt6 + kidsge6",
              data=mz).fit(cov_type="HC1")
print(lpm.params[["educ", "kidslt6"]].round(4))     # educ 0.0380, kidslt6 -0.2618
print("Predicciones fuera de [0,1]:", int(((lpm.fittedvalues < 0) | (lpm.fittedvalues > 1)).sum()))
```

**Interpretación:** la brecha condicional es de 25,7%. No hay evidencia de que el rendimiento de la educación difiera por sexo. En el modelo de probabilidad lineal, algunas probabilidades predichas salen del rango [0, 1], una de sus limitaciones conocidas.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("Con 5 regiones y un intercepto, ¿cuántas dummies de región se incluyen?",
          ["5", "4", "6", "1"], 1, "Una categoría queda como base."),
        Q("Si δ̂ = −0,297 en un modelo con log(salario), la brecha exacta es:",
          ["−29,7%", "−25,7%", "−0,297%", "−34,6%"], 1, ""),
        Q("La interacción mujer × educ mide:",
          ["La brecha en el intercepto", "La diferencia en el rendimiento de la educación", "El R²", "La varianza"], 1, ""),
        Q("La prueba de Chow contrasta:",
          ["Normalidad", "Que el modelo sea el mismo para dos grupos", "Heterocedasticidad", "Autocorrelación"], 1, ""),
        Q("Una desventaja del modelo de probabilidad lineal es:",
          ["No se puede estimar con MCO", "Puede predecir probabilidades fuera de [0,1]",
           "No tiene interpretación", "Requiere máxima verosimilitud"], 1, ""),
        Q("En el modelo de probabilidad lineal los errores son:",
          ["Homocedásticos por construcción", "Heterocedásticos por construcción", "Normales", "Autocorrelacionados"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8. HETEROCEDASTICIDAD
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8 (Intermedio): Heterocedasticidad", [
    L(8, 1, "8.1 Qué es y qué consecuencias tiene", "lectura", r"""
### Definición
Hay **heterocedasticidad** cuando $Var(u \mid \mathbf{x})$ cambia con $\mathbf{x}$. Es la norma en datos de corte transversal: la variación del gasto en alimentos es mayor entre hogares de ingresos altos; la de los precios de vivienda, entre viviendas grandes.

### Consecuencias
| | Con heterocedasticidad |
|---|---|
| Insesgadez de MCO | Se mantiene |
| Consistencia de MCO | Se mantiene |
| $R^2$ | Sigue siendo válido |
| Fórmulas usuales de $Var(\hat\beta_j)$ | **Inválidas** |
| Pruebas t y F usuales | **Inválidas** (incluso en muestras grandes) |
| Gauss-Markov (MELI) | **Deja de cumplirse** |

> **Idea clave:** la heterocedasticidad no sesga los coeficientes; daña la inferencia. El problema está en los errores estándar.
"""),
    L(8, 2, "8.2 Inferencia robusta a la heterocedasticidad", "lectura", r"""
### Errores estándar robustos (White, 1980)
En la regresión simple:
$$\widehat{Var}(\hat\beta_1) = \frac{\sum (x_i - \bar x)^2 \hat u_i^2}{STC_x^2}$$
En forma matricial (estimador "sándwich"):
$$\widehat{Var}(\hat{\boldsymbol\beta}) = (\mathbf{X}'\mathbf{X})^{-1}\Big(\sum \hat u_i^2 \mathbf{x}_i'\mathbf{x}_i\Big)(\mathbf{X}'\mathbf{X})^{-1}$$
Son válidos con o sin heterocedasticidad (asintóticamente).

### Variantes
HC0 (White), HC1 (corrección por grados de libertad, la de Stata con `robust`), HC2 y HC3 (mejores en muestras pequeñas; MacKinnon y White, 1985).

### Práctica recomendada
En corte transversal se reportan **siempre** errores robustos. Pueden ser mayores o menores que los usuales. En el ejemplo de precios de vivienda (hprice1), el error estándar del tamaño del lote pasa de 0,00064 a 0,00125 al usar HC1: casi se duplica.

Las pruebas F robustas se calculan con la forma de Wald usando la matriz robusta.
"""),
    L(8, 3, "8.3 Cómo detectar la heterocedasticidad", "lectura", r"""
### Prueba de Breusch-Pagan (1979)
1. Estimar el modelo por MCO y obtener $\hat u_i^2$.
2. Regresar $\hat u^2$ sobre los regresores $x_1, \dots, x_k$ y obtener $R^2_{\hat u^2}$.
3. $LM = n \cdot R^2_{\hat u^2} \sim \chi^2_k$ (o usar el estadístico F).

$H_0$: homocedasticidad. Un valor p pequeño indica heterocedasticidad.

### Prueba de White (1980)
Agrega cuadrados y productos cruzados de los regresores (detecta formas más generales). Versión abreviada: regresar $\hat u^2$ sobre $\hat y$ y $\hat y^2$.

### Ejemplo (hprice1)
- Precio en niveles: $LM = 14{,}09$, valor p = 0,003 → heterocedasticidad.
- Precio en logaritmos: $LM = 4{,}22$, valor p = 0,24 → no se rechaza homocedasticidad.

Usar logaritmos con frecuencia **reduce** la heterocedasticidad, otra razón para preferir esa forma funcional con variables monetarias.

### Advertencia
Una prueba significativa también puede reflejar una forma funcional mal especificada. Ver el gráfico de residuos contra valores ajustados siempre ayuda.
"""),
    L(8, 4, "8.4 Mínimos cuadrados ponderados y factibles", "lectura", r"""
### Si conocemos la forma de la varianza
Si $Var(u \mid \mathbf{x}) = \sigma^2 h(\mathbf{x})$, dividir toda la ecuación por $\sqrt{h(\mathbf{x})}$ produce errores homocedásticos. Equivale a **mínimos cuadrados ponderados (MCP)** con pesos $1/h(\mathbf{x})$: las observaciones con más varianza pesan menos.

*Ejemplo:* si los datos son promedios de grupos de distinto tamaño $m_i$, $Var(\bar u_i) = \sigma^2/m_i$, y los pesos son $m_i$.

### MCG factibles (MCGF)
Si no conocemos $h$, la estimamos:
1. Regresar $\log(\hat u^2)$ sobre los regresores y obtener $\hat g$.
2. $\hat h = \exp(\hat g)$.
3. Estimar por MCP con pesos $1/\hat h$.

MCGF es consistente y asintóticamente más eficiente que MCO si la varianza está bien modelada.

### En la práctica
La recomendación moderna es estimar por MCO con errores robustos y reservar MCP/MCGF para cuando la ganancia de eficiencia sea importante. Si la función de varianza está mal especificada, también conviene usar errores robustos sobre MCP (Wooldridge, 2010).
"""),
    L(8, 5, "8.5 Práctica: detectar y corregir la heterocedasticidad", "practica", SETUP + r"""
### Enunciado
Con `hprice1`:
1. Estima $precio = \beta_0 + \beta_1 lote + \beta_2 área + \beta_3 habitaciones + u$ y aplica la prueba de Breusch-Pagan.
2. Compara el error estándar usual y el robusto (HC1) del tamaño del lote.
3. Repite la prueba en el modelo log-log.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf
from statsmodels.stats.diagnostic import het_breuschpagan

h = woo.data("hprice1")
m = smf.ols("price ~ lotsize + sqrft + bdrms", data=h).fit()
lm, p, f, fp = het_breuschpagan(m.resid, m.model.exog)
print(f"BP: LM = {lm:.2f}, p = {p:.4f}")                          # 14.09, 0.0028

mr = smf.ols("price ~ lotsize + sqrft + bdrms", data=h).fit(cov_type="HC1")
print("se usual:", round(m.bse["lotsize"], 6), "| se robusto:", round(mr.bse["lotsize"], 6))

ml = smf.ols("np.log(price) ~ np.log(lotsize) + np.log(sqrft) + bdrms", data=h).fit()
lm2, p2, _, _ = het_breuschpagan(ml.resid, ml.model.exog)
print(f"BP log: LM = {lm2:.2f}, p = {p2:.4f}")                    # 4.22, 0.2383
```

**Interpretación:** en niveles hay heterocedasticidad clara y el error estándar del lote casi se duplica al hacerlo robusto. En logaritmos no se rechaza la homocedasticidad.
"""),
    quiz(8, 6, "Quiz Módulo 8", [
        Q("Con heterocedasticidad, los estimadores MCO son:",
          ["Sesgados", "Insesgados, pero sus errores estándar usuales son inválidos", "Inconsistentes", "Iguales a MCP"], 1, ""),
        Q("La prueba de Breusch-Pagan regresa:",
          ["y sobre x", "Los residuos al cuadrado sobre los regresores", "x sobre y", "Los residuos sobre su rezago"], 1, ""),
        Q("En hprice1, pasar el precio a logaritmos:",
          ["Aumenta la heterocedasticidad", "Hace que no se rechace la homocedasticidad", "Sesga los coeficientes", "No cambia nada"], 1, ""),
        Q("En MCP, las observaciones con más varianza:",
          ["Pesan más", "Pesan menos", "Se eliminan", "Pesan igual"], 1, ""),
        Q("La práctica recomendada en corte transversal es:",
          ["Ignorar la heterocedasticidad", "Reportar errores estándar robustos", "Usar siempre MCGF", "Eliminar datos atípicos"], 1, ""),
        Q("El estimador de varianza de White se conoce como:",
          ["Estimador sándwich", "Estimador de Durbin", "Estimador de Wald", "Estimador de Lagrange"], 0, ""),
    ]),
])

MODULES = [M6, M7, M8]
