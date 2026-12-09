"""Nivel intermedio (II): Módulos 9 a 11."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 9. ESPECIFICACIÓN Y PROBLEMAS DE DATOS
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9 (Intermedio): Especificación y Problemas de Datos", [
    L(9, 1, "9.1 Mala especificación de la forma funcional", "lectura", r"""
### El problema
Si la verdadera relación incluye $x^2$ o $\log x$ y estimamos una forma lineal, el término omitido queda en el error y sesga los coeficientes. Es un caso de variable omitida.

### Prueba RESET de Ramsey (1969)
1. Estimar el modelo y obtener $\hat y$.
2. Agregar $\hat y^2$ y $\hat y^3$ como regresores.
3. Probar con una F que sus coeficientes son cero.

$H_0$: la forma funcional es adecuada. Un rechazo indica que **algo** falla en la forma funcional, pero no dice qué.

### Ejemplo (hprice1)
- Modelo en niveles: $F = 4{,}67$, valor p = 0,012 → se rechaza.
- Modelo log-log: $F = 2{,}57$, valor p = 0,083 → no se rechaza al 5%.

### Modelos no anidados
Para elegir entre $y = \beta_0 + \beta_1 x + u$ y $y = \beta_0 + \beta_1\log x + u$: la prueba de Davidson-MacKinnon agrega los valores ajustados de un modelo en el otro y evalúa su t.

> **Idea clave:** RESET detecta problemas de forma funcional, no variables omitidas en general ni heterocedasticidad.
"""),
    L(9, 2, "9.2 Variables proxy para factores no observados", "lectura", r"""
### La idea
Si la habilidad no se observa, se usa una variable relacionada que sí se mide, como el coeficiente intelectual (IQ), como **proxy**:
$$\log(salario) = \beta_0 + \beta_1 educ + \beta_2 exper + \beta_3 IQ + u$$

### Condiciones para que funcione
1. La proxy no debe ser relevante una vez se controla por la variable no observada (redundante en la ecuación estructural).
2. La variable no observada, condicionada en la proxy, no debe estar correlacionada con los demás regresores.

Si se cumplen, el coeficiente de la educación ya no está contaminado por la habilidad. Si no se cumplen del todo, el sesgo suele reducirse aunque no desaparezca.

### Ejemplo (wage2, Wooldridge)
Al agregar IQ a la ecuación de salarios, el rendimiento estimado de la educación **cae**, consistente con que la habilidad omitida sesgaba al alza el coeficiente.

### Variable dependiente rezagada como proxy
En estudios de ciudades o empresas, incluir $y_{t-1}$ controla de forma general por factores históricos no observados (por ejemplo, el crimen del año anterior al estimar el efecto del gasto en policía).
"""),
    L(9, 3, "9.3 Error de medición", "lectura", r"""
### Error en la variable dependiente
Si observamos $y = y^* + e_0$ con $e_0$ no correlacionado con las $x$: MCO sigue siendo **insesgado y consistente**, solo con más varianza. *Ejemplo:* ahorro reportado con error.

### Error en una variable explicativa (errores clásicos en variables)
Observamos $x_1 = x_1^* + e_1$, con $e_1$ no correlacionado con $x_1^*$. Entonces $x_1$ queda correlacionada con el error compuesto y MCO es **inconsistente**:
$$\text{plim}\,\hat\beta_1 = \beta_1\left(\frac{\sigma^2_{x^*}}{\sigma^2_{x^*} + \sigma^2_{e}}\right)$$
El factor entre paréntesis es menor que 1: el estimador se acerca a cero. Es el **sesgo de atenuación**.

### Implicaciones
- Mientras más ruido tenga la medición respecto a la variación real, mayor es la atenuación.
- En regresión múltiple, el error de medición en una variable puede sesgar también los demás coeficientes.
- Las variables autorreportadas en encuestas (ingreso, horas trabajadas, años de experiencia) suelen tener error de medición. Una solución es usar variables instrumentales (Módulo 11), por ejemplo una segunda medición independiente.
"""),
    L(9, 4, "9.4 Datos faltantes, muestras no aleatorias y observaciones influyentes", "lectura", r"""
### Datos faltantes
Eliminar observaciones con datos faltantes no causa sesgo si la falta de datos es **aleatoria** respecto al error. Si quienes no reportan su ingreso son sistemáticamente distintos, sí.

### Selección muestral
- **Selección exógena** (basada en las $x$): MCO sigue siendo consistente. *Ejemplo:* estudiar solo a personas mayores de 25 años.
- **Selección endógena** (basada en $y$ o en el error): sesgo. *Ejemplo:* estimar salarios solo con quienes trabajan (Heckman, 1979; Módulo 13).

### Atípicos e influencia
Una observación es **influyente** si al eliminarla cambian mucho los resultados. Depende de dos cosas:
- **Apalancamiento (leverage):** valor extremo en las $x$.
- **Residuo** grande.

La **distancia de Cook** combina ambos. MCO es sensible porque eleva los residuos al cuadrado.

### Qué hacer
1. Revisar si es un error de digitación (corregirlo).
2. Reportar resultados con y sin la observación.
3. Usar estimadores robustos como la **mínima desviación absoluta (LAD)**, que estima la mediana condicional y es menos sensible a valores extremos (Módulo 16).

Nunca se elimina una observación solo porque "molesta" al resultado.
"""),
    L(9, 5, "9.5 Práctica: RESET e influencia", "practica", SETUP + r"""
### Enunciado
Con `hprice1`:
1. Aplica la prueba RESET al modelo en niveles y al modelo log-log.
2. Calcula la distancia de Cook en el modelo en niveles e identifica la observación más influyente.

```python
import numpy as np
import wooldridge as woo
import statsmodels.formula.api as smf
from statsmodels.stats.diagnostic import linear_reset

h = woo.data("hprice1")
m = smf.ols("price ~ lotsize + sqrft + bdrms", data=h).fit()
r = linear_reset(m, power=3, use_f=True)
print(f"RESET niveles: F = {float(r.fvalue):.2f}, p = {float(r.pvalue):.4f}")    # 4.67, 0.0120

ml = smf.ols("np.log(price) ~ np.log(lotsize) + np.log(sqrft) + bdrms", data=h).fit()
rl = linear_reset(ml, power=3, use_f=True)
print(f"RESET log: F = {float(rl.fvalue):.2f}, p = {float(rl.pvalue):.4f}")      # 2.57, 0.0831

cook = m.get_influence().cooks_distance[0]
i = int(np.argmax(cook))
print("Observación más influyente (índice):", i, "| Cook:", round(cook[i], 2))
print(h.iloc[i][["price", "lotsize", "sqrft", "bdrms"]])
```

**Interpretación:** la forma lineal en niveles se rechaza; la log-log es más adecuada. La observación más influyente tiene un lote extraordinariamente grande: vale la pena reestimar sin ella para ver cuánto cambian los resultados.
"""),
    quiz(9, 6, "Quiz Módulo 9", [
        Q("La prueba RESET agrega al modelo:",
          ["Rezagos de y", "Potencias de los valores ajustados", "Residuos al cuadrado", "Variables instrumentales"], 1, ""),
        Q("El error de medición clásico en una variable explicativa produce:",
          ["Sesgo hacia cero (atenuación)", "Ningún sesgo", "Sesgo hacia el infinito", "Solo heterocedasticidad"], 0, ""),
        Q("El error de medición en la variable dependiente (no correlacionado con las x):",
          ["Sesga los coeficientes", "Solo aumenta la varianza", "Invalida MCO", "Genera multicolinealidad"], 1, ""),
        Q("Estimar salarios solo con personas que trabajan es un caso de:",
          ["Selección exógena", "Selección endógena", "Variable proxy", "Error de medición"], 1, ""),
        Q("La distancia de Cook combina:",
          ["R² y F", "Apalancamiento y tamaño del residuo", "Media y mediana", "t y p"], 1, ""),
        Q("Usar IQ como proxy de habilidad en una ecuación de salarios busca:",
          ["Aumentar el R²", "Reducir el sesgo por variable omitida", "Corregir heterocedasticidad", "Crear un instrumento"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10. SERIES DE TIEMPO (BÁSICO)
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10 (Intermedio): Regresión con Series de Tiempo", [
    L(10, 1, "10.1 Modelos estáticos y de rezagos distribuidos", "lectura", r"""
### Modelo estático
$$y_t = \beta_0 + \beta_1 z_t + u_t$$
El efecto de $z$ sobre $y$ es contemporáneo. *Ejemplo:* curva de Phillips estática, inflación y desempleo del mismo año.

### Modelo de rezagos distribuidos finitos (RDF)
$$y_t = \alpha_0 + \delta_0 z_t + \delta_1 z_{t-1} + \delta_2 z_{t-2} + u_t$$
- **Propensión de impacto:** $\delta_0$, el efecto inmediato.
- **Propensión de largo plazo:** $\delta_0 + \delta_1 + \delta_2$, el efecto acumulado de un cambio permanente.

*Ejemplo:* el efecto de la tasa de política del Banco de la República sobre la inflación se transmite con rezagos de varios trimestres.

### Ejemplo: tasas de interés y déficit (intdef, EE. UU., 1948–2003)
$$\widehat{i3}_t = 1{,}73 + 0{,}606\,inf_t + 0{,}513\,deficit_t$$
Un punto más de inflación se asocia con 0,61 puntos más en la tasa de las letras del Tesoro a 3 meses, consistente con el efecto Fisher incompleto en el corto plazo.
"""),
    L(10, 2, "10.2 Supuestos, tendencias y estacionalidad", "lectura", r"""
### Exogeneidad estricta
En series de tiempo, la insesgadez de MCO requiere que el error no esté correlacionado con los regresores de **ningún** periodo: pasado, presente ni futuro.
$$E(u_t \mid \mathbf{X}) = 0 \text{ para todo } t$$
Falla si hay retroalimentación: si el Banco Central ajusta la tasa en respuesta a la inflación pasada, la tasa no es estrictamente exógena. Con muestras grandes basta la **exogeneidad contemporánea**, siempre que las series sean estables (Módulo 15).

### Tendencias y regresión espuria
Dos series con tendencia (el PIB colombiano y la población de otro país) pueden mostrar un $R^2$ alto sin relación causal. Soluciones:
- Incluir una **tendencia lineal** $t$ como regresor: equivale a quitar la tendencia a todas las variables.
- Trabajar con **variaciones** (crecimientos).

### Estacionalidad
Las series mensuales o trimestrales tienen patrones de temporada (diciembre en el comercio, cosechas). Se agregan **dummies estacionales** o se usan series desestacionalizadas (el DANE publica ambas).

> **Idea clave:** con tendencias, el $R^2$ puede ser engañosamente alto. Hay que preguntarse si $x$ explica las desviaciones de $y$ respecto a su tendencia.
"""),
    L(10, 3, "10.3 Autocorrelación: consecuencias y pruebas", "lectura", r"""
### Definición
Los errores de distintos periodos están correlacionados: $Corr(u_t, u_s) \neq 0$. El caso típico es AR(1):
$$u_t = \rho\,u_{t-1} + e_t, \quad |\rho| < 1$$

### Consecuencias
Similares a la heterocedasticidad: con regresores estrictamente exógenos, MCO sigue siendo **insesgado**, pero los errores estándar usuales son **inválidos**; con $\rho > 0$ suelen subestimar la incertidumbre, lo que lleva a rechazar con demasiada frecuencia. Si hay una variable dependiente rezagada entre los regresores, la autocorrelación además hace **inconsistente** a MCO.

### Pruebas
- **Durbin-Watson (1950):** $DW \approx 2(1 - \hat\rho)$. Valores cercanos a 2 indican ausencia de autocorrelación; cercanos a 0, autocorrelación positiva. Requiere exogeneidad estricta.
- **Breusch-Godfrey (1978):** regresar $\hat u_t$ sobre los regresores y $\hat u_{t-1}, \dots, \hat u_{t-q}$; $LM = (n-q)R^2 \sim \chi^2_q$. Válida con regresores no estrictamente exógenos y para órdenes superiores.

### Ejemplo (intdef)
$DW = 0{,}72$ y Breusch-Godfrey con $LM = 20{,}15$ (p < 0,001): fuerte autocorrelación positiva.
"""),
    L(10, 4, "10.4 Corrección: errores HAC y MCG factibles", "lectura", r"""
### Errores estándar HAC (Newey-West, 1987)
Robustos a heterocedasticidad **y** autocorrelación. Requieren elegir un número de rezagos $g$; una regla práctica es $g \approx 4(n/100)^{2/9}$. Es la opción más usada hoy porque no exige modelar la autocorrelación.

En intdef, el error estándar de la inflación pasa de 0,082 a 0,101 con Newey-West (2 rezagos).

### MCG factibles para AR(1)
Si $u_t = \rho u_{t-1} + e_t$, la ecuación cuasi-diferenciada elimina la autocorrelación:
$$y_t - \rho y_{t-1} = \beta_0(1 - \rho) + \beta_1(x_t - \rho x_{t-1}) + e_t$$
- **Cochrane-Orcutt (1949):** estima $\hat\rho$ y omite la primera observación.
- **Prais-Winsten (1954):** conserva la primera observación con una transformación especial.

Son más eficientes si el modelo AR(1) es correcto, pero exigen exogeneidad estricta.

### Diferenciar
Si $\rho$ es cercano a 1, trabajar en primeras diferencias elimina buena parte de la autocorrelación y de los problemas de persistencia (Módulo 15).
"""),
    L(10, 5, "10.5 Práctica: tasas de interés, inflación y déficit", "practica", SETUP + r"""
### Enunciado
Con `intdef` (EE. UU., 1948–2003):
1. Estima $i3_t = \beta_0 + \beta_1 inf_t + \beta_2 deficit_t + u_t$.
2. Calcula el estadístico de Durbin-Watson y la prueba de Breusch-Godfrey de orden 1.
3. Compara el error estándar de la inflación usual y Newey-West con 2 rezagos.

```python
import wooldridge as woo
import statsmodels.formula.api as smf
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.diagnostic import acorr_breusch_godfrey

d = woo.data("intdef").rename(columns={"inf": "infl", "def": "deficit"})   # "inf" choca con infinito
m = smf.ols("i3 ~ infl + deficit", data=d).fit()
print(m.params.round(4))                         # 1.7333, 0.6059, 0.5131
print("DW:", round(durbin_watson(m.resid), 3))   # 0.716
lm, p, _, _ = acorr_breusch_godfrey(m, nlags=1)
print(f"BG: LM = {lm:.2f}, p = {p:.6f}")         # 20.15

nw = smf.ols("i3 ~ infl + deficit", data=d).fit(cov_type="HAC", cov_kwds={"maxlags": 2})
print("se usual:", round(m.bse["infl"], 4), "| se Newey-West:", round(nw.bse["infl"], 4))
```

**Interpretación:** hay autocorrelación positiva fuerte. Los coeficientes no cambian, pero los errores estándar Newey-West son mayores y reflejan mejor la incertidumbre.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("En y = α + δ₀z_t + δ₁z_{t−1} + δ₂z_{t−2}, la propensión de largo plazo es:",
          ["δ₀", "δ₂", "δ₀ + δ₁ + δ₂", "α"], 2, ""),
        Q("Un estadístico Durbin-Watson cercano a 0 indica:",
          ["Ausencia de autocorrelación", "Autocorrelación positiva", "Autocorrelación negativa", "Heterocedasticidad"], 1, ""),
        Q("Con autocorrelación y regresores estrictamente exógenos, MCO es:",
          ["Insesgado con errores estándar inválidos", "Sesgado", "Inconsistente", "MELI"], 0, ""),
        Q("Los errores estándar de Newey-West son robustos a:",
          ["Solo heterocedasticidad", "Heterocedasticidad y autocorrelación", "Endogeneidad", "Error de medición"], 1, ""),
        Q("Dos series con tendencia sin relación causal pueden mostrar:",
          ["R² cercano a cero", "Una regresión espuria con R² alto", "Errores normales", "DW = 2"], 1, ""),
        Q("La prueba de Breusch-Godfrey, a diferencia de DW:",
          ["Solo sirve para AR(1)", "Es válida con regresores no estrictamente exógenos", "No usa residuos", "Requiere normalidad"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11. VARIABLES INSTRUMENTALES
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11 (Intermedio): Endogeneidad y Variables Instrumentales", [
    L(11, 1, "11.1 Endogeneidad: de dónde viene", "lectura", r"""
### Definición
Un regresor es **endógeno** si está correlacionado con el error: $Cov(x, u) \neq 0$. En ese caso MCO es sesgado e inconsistente.

### Tres fuentes
1. **Variables omitidas:** la habilidad en la ecuación de salarios.
2. **Error de medición** en las explicativas (Módulo 9).
3. **Simultaneidad:** $x$ y $y$ se determinan al mismo tiempo.

### Simultaneidad: oferta y demanda
$$\text{Demanda: } q = \alpha_0 + \alpha_1 p + u_d \qquad \text{Oferta: } q = \beta_0 + \beta_1 p + u_s$$
Los datos observados son **equilibrios**. Regresar $q$ sobre $p$ no estima ni la demanda ni la oferta, sino una mezcla. Para identificar la curva de oferta se necesita algo que **desplace solo la demanda** (un instrumento): así los equilibrios recorren la oferta.

Este es el problema de identificación que estudiaron Working (1927) y la Comisión Cowles en los años cuarenta, y el origen de las variables instrumentales (Wright, 1928).
"""),
    L(11, 2, "11.2 El estimador de variables instrumentales", "lectura", r"""
### Condiciones de un instrumento $z$
1. **Relevancia:** $Cov(z, x) \neq 0$. Se puede comprobar con los datos.
2. **Exogeneidad (exclusión):** $Cov(z, u) = 0$. $z$ afecta a $y$ **solo a través de** $x$. No se puede comprobar con un solo instrumento; se argumenta con teoría y conocimiento del contexto.

### Estimador
$$\hat\beta_1^{VI} = \frac{\widehat{Cov}(z, y)}{\widehat{Cov}(z, x)}$$
Es consistente si se cumplen ambas condiciones. Si $z$ es binaria, es el **estimador de Wald**: la diferencia de medias de $y$ dividida por la diferencia de medias de $x$ entre los grupos $z = 1$ y $z = 0$.

### Ejemplos clásicos
| Pregunta | Instrumento | Referencia |
|---|---|---|
| Rendimiento de la educación | Trimestre de nacimiento | Angrist y Krueger (1991) |
| Rendimiento de la educación | Cercanía a una universidad | Card (1995) |
| Efecto de las instituciones en el desarrollo | Mortalidad de los colonos | Acemoglu, Johnson y Robinson (2001) |

### Costo
El estimador VI tiene **mayor varianza** que MCO. Con instrumentos poco correlacionados con $x$, la pérdida de precisión es enorme.

### Ejemplo (mroz, mujeres que trabajan)
MCO: rendimiento de la educación 10,9%. VI con la educación del padre como instrumento: **5,9%** (se 0,035).
"""),
    L(11, 3, "11.3 Mínimos cuadrados en dos etapas (MC2E)", "lectura", r"""
### Con varios instrumentos
Si hay más instrumentos que variables endógenas, se combinan de forma óptima mediante MC2E:

**Primera etapa:** regresar la variable endógena sobre **todos** los instrumentos y las exógenas:
$$educ = \pi_0 + \pi_1\,educmadre + \pi_2\,educpadre + \pi_3\,exper + \pi_4\,exper^2 + v$$

**Segunda etapa:** reemplazar $educ$ por su valor ajustado $\widehat{educ}$ y estimar la ecuación de interés.

### Advertencia
Hacer las dos etapas "a mano" da los coeficientes correctos pero **errores estándar incorrectos**. Siempre se usa un comando de MC2E (`IV2SLS` en Python, `ivregress` en Stata).

### Identificación
- **Exactamente identificado:** tantos instrumentos como variables endógenas.
- **Sobreidentificado:** más instrumentos que endógenas, lo que permite probar la validez de los instrumentos adicionales.

### Ejemplo (mroz)
Con educación de la madre y del padre como instrumentos y controles de experiencia: MC2E = **6,1%** frente a MCO = 10,7%.
"""),
    L(11, 4, "11.4 Instrumentos débiles, pruebas y la interpretación LATE", "lectura", r"""
### Instrumentos débiles
Si la correlación entre $z$ y $x$ es baja, el estimador VI tiene un sesgo hacia MCO, una distribución muy dispersa e inferencia poco confiable (Bound, Jaeger y Baker, 1995).
- Regla tradicional: **F de la primera etapa > 10** (Staiger y Stock, 1997; Stock y Yogo, 2005).
- Investigación reciente (Lee, McCrary, Moreira y Porter, 2022) muestra que para que la prueba t usual al 5% sea confiable con un instrumento hace falta una F mucho mayor (cerca de 104,7) o usar inferencia robusta a instrumentos débiles, como la prueba de Anderson-Rubin.

En mroz, la F de la primera etapa con la educación del padre es 88,8: el instrumento es fuerte.

### Prueba de endogeneidad (Hausman, 1978; Wu, 1973)
Compara MCO y VI. Si no difieren significativamente, MCO es preferible (más eficiente). En mroz con dos instrumentos: estadístico de Wu-Hausman 2,79, valor p 0,095: evidencia débil de endogeneidad.

### Prueba de sobreidentificación (Sargan, 1958; Hansen, 1982)
Con más instrumentos que endógenas, se prueba si los instrumentos adicionales son consistentes con los demás. En mroz: Sargan 0,38, valor p 0,54, no se rechaza la validez. Ojo: si todos los instrumentos son inválidos de la misma manera, la prueba no lo detecta.

### Qué estima VI: el LATE
Con efectos heterogéneos, VI estima el **efecto local promedio del tratamiento** para los "cumplidores": quienes cambian su tratamiento porque cambió el instrumento (Imbens y Angrist, 1994). No necesariamente es el efecto para toda la población.
"""),
    L(11, 5, "11.5 Práctica: rendimiento de la educación con VI y MC2E", "practica", SETUP + r"""
### Enunciado
Con `mroz`, solo mujeres que trabajan (`inlf == 1`, n = 428):
1. Estima por MCO $\log(salario) = \beta_0 + \beta_1 educ + u$.
2. Estima por VI usando la educación del padre. Reporta la F de la primera etapa.
3. Estima por MC2E con educación de madre y padre como instrumentos, controlando experiencia y su cuadrado. Aplica las pruebas de Wu-Hausman y Sargan.

```python
import wooldridge as woo
import statsmodels.formula.api as smf
from linearmodels.iv import IV2SLS

m = woo.data("mroz")
m = m[m.inlf == 1].copy()

print("MCO:", round(smf.ols("lwage ~ educ", m).fit().params["educ"], 4))          # 0.1086
fs = smf.ols("educ ~ fatheduc", m).fit()
print("F primera etapa:", round(fs.fvalue, 1))                                     # 88.8
iv = IV2SLS.from_formula("lwage ~ 1 + [educ ~ fatheduc]", m).fit(cov_type="unadjusted")
print("VI:", round(iv.params["educ"], 4), "se:", round(iv.std_errors["educ"], 4))  # 0.0592, 0.0351

tsls = IV2SLS.from_formula("lwage ~ 1 + exper + I(exper**2) + [educ ~ motheduc + fatheduc]",
                           m).fit(cov_type="unadjusted")
print("MC2E:", round(tsls.params["educ"], 4))                                      # 0.0614
print(tsls.wu_hausman())     # estadístico 2.79, p 0.095
print(tsls.sargan)           # estadístico 0.38, p 0.54
```

**Interpretación:** VI y MC2E dan un rendimiento cercano a 6%, frente a 10,7–10,9% con MCO, consistente con un sesgo positivo por habilidad omitida. Pero los intervalos de VI son amplios, y la prueba de Hausman solo da evidencia débil de que la diferencia sea significativa.
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("Un instrumento válido debe ser:",
          ["Correlacionado con x y con u", "Correlacionado con x y no correlacionado con u",
           "No correlacionado con x", "Igual a y"], 1, ""),
        Q("¿Cuál condición del instrumento se puede comprobar directamente con los datos?",
          ["Exogeneidad", "Relevancia", "Ambas", "Ninguna"], 1, ""),
        Q("Hacer MC2E 'a mano' en dos regresiones produce:",
          ["Coeficientes y errores estándar correctos", "Coeficientes correctos y errores estándar incorrectos",
           "Coeficientes incorrectos", "El mismo resultado que MCO"], 1, ""),
        Q("La regla tradicional para descartar instrumentos débiles pide una F de primera etapa mayor que:",
          ["1", "3,84", "10", "100"], 2, ""),
        Q("La prueba de Sargan sirve para:",
          ["Probar la relevancia", "Probar la validez de instrumentos sobreidentificados", "Probar normalidad", "Probar heterocedasticidad"], 1, ""),
        Q("Con efectos heterogéneos, VI estima:",
          ["El efecto promedio para toda la población", "El efecto local promedio para los cumplidores (LATE)",
           "El efecto en los tratados", "El sesgo de MCO"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11]
