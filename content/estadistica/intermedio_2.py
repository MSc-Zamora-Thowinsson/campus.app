"""Nivel intermedio (II): Módulos 9 a 11 (muestreo, estimación y pruebas)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 9. MUESTREO Y DISTRIBUCIONES MUESTRALES
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9 (Intermedio): Muestreo y Distribuciones Muestrales", [
    L(9, 1, "9.1 Diseños de muestreo probabilístico y no probabilístico", "lectura", r"""
### Muestreo probabilístico
Cada unidad de la población tiene una probabilidad **conocida y mayor que cero** de ser seleccionada. Solo así se pueden calcular errores de muestreo y hacer inferencia válida.

| Diseño | Cómo se selecciona | Ventaja | Ejemplo |
|---|---|---|---|
| **Aleatorio simple (MAS)** | Todas las muestras de tamaño $n$ son igualmente probables | Base teórica de todo lo demás | Sorteo de 200 facturas de una lista |
| **Sistemático** | Arranque aleatorio y luego cada $k = N/n$ unidades | Fácil en campo | Uno de cada 20 clientes que entran |
| **Estratificado** | La población se divide en estratos y se hace MAS dentro de cada uno | Más precisión y resultados por estrato | Muestra por estrato socioeconómico |
| **Por conglomerados** | Se seleccionan grupos (manzanas, colegios) y se encuesta a todos o a parte | Abarata el trabajo de campo | Encuesta escolar por colegios |
| **Polietápico** | Combina etapas: municipios → manzanas → viviendas | Es el diseño de las encuestas nacionales | GEIH del DANE |

### Riesgo del sistemático
Si la lista tiene un **patrón periódico** que coincide con $k$ (por ejemplo, apartamentos esquineros cada 10 en un edificio), la muestra puede quedar sesgada.

### Muestreo no probabilístico
Por conveniencia, por cuotas, bola de nieve, voluntarios. Es útil para estudios exploratorios o poblaciones difíciles de ubicar, pero **no permite calcular errores de muestreo** ni garantiza representatividad. Las encuestas en línea de "opine aquí" son de este tipo.

### Errores en una encuesta
- **Error de muestreo:** aparece porque se observa una muestra y no la población; se reduce aumentando $n$ y **se puede medir**.
- **Errores no muestrales:** cobertura del marco, no respuesta, preguntas mal formuladas, digitación. No se reducen con más muestra y a menudo son **mayores** que el error de muestreo.

El famoso fracaso de *Literary Digest* en 1936 (2,4 millones de respuestas y una predicción equivocada) fue un problema de marco y de no respuesta, no de tamaño de muestra.
"""),
    L(9, 2, "9.2 Distribución muestral de la media", "lectura", r"""
### La idea central
Un estadístico como $\bar{X}$ es una **variable aleatoria**: su valor depende de la muestra que nos toque. Su distribución, considerando todas las muestras posibles, es la **distribución muestral**.

### Media y error estándar
Si se toma un MAS de tamaño $n$ de una población con media $\mu$ y desviación $\sigma$:
$$E(\bar{X}) = \mu \qquad\qquad \mathrm{SE}(\bar{X}) = \frac{\sigma}{\sqrt{n}}$$
- $\bar{X}$ es **insesgado**: en promedio acierta.
- Su dispersión, el **error estándar**, disminuye con $\sqrt{n}$: para reducir el error a la mitad hay que **cuadruplicar** la muestra.

### Población finita
Si se muestrea sin reposición una fracción importante de una población de tamaño $N$:
$$\mathrm{SE}(\bar{X}) = \frac{\sigma}{\sqrt{n}}\sqrt{\frac{N - n}{N - 1}}$$
Si $n/N < 5\%$, la corrección es despreciable. Por eso, sorprendentemente, una encuesta de 1.500 personas tiene casi la misma precisión en Colombia (52 millones) que en Uruguay (3,4 millones): importa $n$, no $n/N$.

### Forma de la distribución
- Si la población es **normal**, $\bar{X}$ es exactamente normal para cualquier $n$.
- Si no lo es, el teorema del límite central (9.3) asegura que $\bar{X}$ es **aproximadamente** normal cuando $n$ es grande.

### Ejemplo
El tiempo de atención en una EPS tiene $\mu = 18$ min y $\sigma = 6$ min. Con muestras de $n = 36$ pacientes, $\mathrm{SE} = 6/6 = 1$ minuto. La probabilidad de que el promedio de una muestra supere 20 minutos es $P(Z > 2) = 0{,}023$.
"""),
    L(9, 3, "9.3 El teorema del límite central", "lectura", r"""
### Enunciado
Si $X_1, \dots, X_n$ son independientes e idénticamente distribuidas con media $\mu$ y varianza finita $\sigma^2$, entonces, cuando $n$ crece,
$$\frac{\bar{X} - \mu}{\sigma/\sqrt{n}} \xrightarrow{d} N(0, 1)$$
Lo notable es que vale para **cualquier** distribución de la población: uniforme, exponencial, Bernoulli, asimétrica, discreta.

### ¿Qué tan grande debe ser $n$?
Depende de la forma de la población:
| Población | $n$ suficiente (orientativo) |
|---|---|
| Normal | Cualquiera |
| Simétrica, sin colas pesadas | 10 a 15 |
| Moderadamente asimétrica | 30 a 40 |
| Muy asimétrica (ingresos, siniestros) | Cientos o más |

La "regla de $n \ge 30$" es solo una convención: con distribuciones muy asimétricas puede ser insuficiente.

### Qué **no** dice el TCL
- No dice que los **datos** se vuelvan normales con muestras grandes: lo que se vuelve normal es la distribución del **promedio**.
- No aplica si la varianza es infinita (distribución de Cauchy) o si las observaciones están fuertemente correlacionadas.

### Consecuencias
- Justifica los intervalos y pruebas basados en la normal para medias y proporciones.
- Explica por qué muchas variables naturales, que son suma de muchos efectos pequeños (estatura, errores de medición), son aproximadamente normales.

La **ley de los grandes números** dice que $\bar{X}$ se acerca a $\mu$; el **TCL** dice cómo se distribuyen las desviaciones alrededor de $\mu$ y con qué rapidez se reducen.
"""),
    L(9, 4, "9.4 Distribución muestral de la proporción y de la varianza", "lectura", r"""
### Proporción muestral
Si $X$ cuenta los éxitos en un MAS de tamaño $n$ y $\hat{p} = X/n$:
$$E(\hat{p}) = p \qquad \mathrm{SE}(\hat{p}) = \sqrt{\frac{p(1-p)}{n}}$$
Por el TCL, $\hat{p}$ es aproximadamente normal si $np \ge 10$ y $n(1-p) \ge 10$.

*Ejemplo:* si 40% de los electores apoya a un candidato y se encuesta a 1.000, $\mathrm{SE} = \sqrt{0{,}24/1.000} = 0{,}0155$. Cerca del 95% de las encuestas darán entre 37% y 43%.

### Margen de error de una encuesta
El "margen de error de ±3,1 puntos" que publican las encuestas es $1{,}96 \times \sqrt{0{,}25/n}$ con $n = 1.000$, usando el peor caso $p = 0{,}5$. Corresponde a una **sola** proporción; la diferencia entre dos candidatos tiene un margen mayor (Módulo 12).

### Varianza muestral
Si la población es **normal**:
$$\frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$$
Así, $E(S^2) = \sigma^2$ y la distribución de $S^2$ es asimétrica a la derecha. Este resultado es **muy sensible** a la normalidad; con poblaciones de colas pesadas los intervalos para $\sigma^2$ basados en la $\chi^2$ fallan, aun con muestras grandes.

### Resumen de distribuciones muestrales
| Estadístico | Centro | Error estándar | Distribución (aprox.) |
|---|---|---|---|
| $\bar{X}$ | $\mu$ | $\sigma/\sqrt{n}$ | Normal (TCL) o $t_{n-1}$ con $s$ |
| $\hat{p}$ | $p$ | $\sqrt{p(1-p)/n}$ | Normal |
| $S^2$ | $\sigma^2$ | — | $\chi^2_{n-1}$ escalada (datos normales) |
| $\bar{X}_1 - \bar{X}_2$ | $\mu_1 - \mu_2$ | $\sqrt{\sigma_1^2/n_1 + \sigma_2^2/n_2}$ | Normal |
"""),
    L(9, 5, "9.5 Práctica: el teorema del límite central por simulación", "practica", SETUP + r"""
### Enunciado
Trata la base `ceosal1` (209 salarios de directivos) como si fuera una **población** completa.
1. Calcula su media $\mu$ y su desviación $\sigma$ poblacionales (divide por $N$).
2. Extrae 5.000 muestras aleatorias simples de tamaño 5, 30 y 100 (con reposición) y calcula la media de cada una.
3. Compara la desviación estándar de las 5.000 medias con $\sigma/\sqrt{n}$.
4. Calcula la asimetría de la distribución de las medias para cada $n$. ¿Con qué $n$ se parece a una normal?

```python
import numpy as np
import wooldridge as woo
from scipy import stats
import matplotlib.pyplot as plt

pob = woo.data("ceosal1")["salary"].to_numpy()
mu, sigma = pob.mean(), pob.std(ddof=0)
print(f"Población: N = {pob.size}, μ = {mu:.2f}, σ = {sigma:.2f}, asimetría = {stats.skew(pob):.2f}")

rng = np.random.default_rng(42)
fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
for a, n in zip(ax, [5, 30, 100]):
    medias = rng.choice(pob, size=(5000, n), replace=True).mean(axis=1)
    print(f"n = {n:3d}: media de las medias = {medias.mean():8.2f} | DE de las medias = {medias.std():7.2f}"
          f" | σ/√n = {sigma / np.sqrt(n):7.2f} | asimetría = {stats.skew(medias):.2f}")
    a.hist(medias, bins=50, edgecolor="white")
    a.set_title(f"Medias con n = {n}")
plt.show()
```

**Interpretación:** el promedio de las medias coincide con $\mu$ (la media muestral es insesgada) y su desviación estándar coincide con $\sigma/\sqrt{n}$. Como la población es muy asimétrica (asimetría cercana a 7), con $n = 5$ la distribución de las medias sigue muy sesgada y aun con $n = 30$ conserva una asimetría notable; con $n = 100$ se acerca más a la normal, pero no del todo. Es la demostración práctica de que la "regla de 30" no basta con poblaciones muy asimétricas.
"""),
    quiz(9, 6, "Quiz Módulo 9", [
        Q("Para reducir el error estándar de la media a la mitad, el tamaño de muestra debe:", ["Duplicarse", "Triplicarse", "Cuadruplicarse", "Reducirse a la mitad"], 2, ""),
        Q("El teorema del límite central afirma que, con n grande:", ["Los datos son normales", "La media muestral es aproximadamente normal", "La varianza es cero", "La población es normal"], 1, ""),
        Q("Seleccionar al azar 30 colegios y encuestar a todos sus estudiantes es un muestreo:", ["Estratificado", "Por conglomerados", "Sistemático", "Por cuotas"], 1, ""),
        Q("El margen de error máximo (95%) de una proporción con n = 1.000 es aproximadamente:", ["±1%", "±3,1%", "±5%", "±10%"], 1, ""),
        Q("Los errores no muestrales:", ["Desaparecen al aumentar n", "Pueden ser mayores que el error de muestreo", "Solo existen en los censos", "Se miden con el error estándar"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10. ESTIMACIÓN
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10 (Intermedio): Estimación Puntual e Intervalos de Confianza", [
    L(10, 1, "10.1 Estimadores y sus propiedades", "lectura", r"""
### Estimador y estimación
Un **estimador** es una regla (una fórmula) para calcular un parámetro a partir de la muestra; la **estimación** es el número que resulta. $\bar{X}$ es un estimador de $\mu$; $\bar{x} = 23{,}4$ es una estimación.

### Propiedades deseables
1. **Insesgadez:** $E(\hat{\theta}) = \theta$. En promedio, sobre todas las muestras, acierta.
2. **Eficiencia:** entre los insesgados, el de **menor varianza**. Con datos normales, la media tiene menor varianza que la mediana (la varianza de la mediana es unas $\pi/2 \approx 1{,}57$ veces mayor).
3. **Consistencia:** $\hat{\theta}$ se concentra en $\theta$ cuando $n \to \infty$.

### Error cuadrático medio
$$\mathrm{ECM}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2] = \mathrm{Var}(\hat{\theta}) + \mathrm{Sesgo}^2$$
Un estimador con un poco de sesgo pero mucha menos varianza puede tener **menor ECM**. Esta idea sostiene la regularización en *machine learning* (ridge, LASSO).

### Ejemplos
| Parámetro | Estimador | ¿Insesgado? |
|---|---|---|
| $\mu$ | $\bar{X}$ | Sí |
| $p$ | $\hat{p}$ | Sí |
| $\sigma^2$ | $S^2$ (divide por $n-1$) | Sí |
| $\sigma^2$ | $\frac{1}{n}\sum (X_i - \bar{X})^2$ | No (sesgo $-\sigma^2/n$), pero consistente |
| $\sigma$ | $S$ | No (levemente sesgado hacia abajo) |

### Métodos para construir estimadores
- **Momentos:** igualar momentos muestrales y poblacionales.
- **Máxima verosimilitud** (Fisher, 1922): elegir el valor del parámetro que hace más probables los datos observados. Bajo condiciones generales es consistente, asintóticamente normal y eficiente. Se retoma en el Módulo 16.
"""),
    L(10, 2, "10.2 Intervalos de confianza para la media", "lectura", r"""
### La idea
Una estimación puntual casi nunca es exactamente igual al parámetro. Un **intervalo de confianza** da un rango de valores plausibles con un **nivel de confianza** $1 - \alpha$:
$$\text{estimación} \pm (\text{valor crítico}) \times (\text{error estándar})$$

### Con σ conocida
$$\bar{x} \pm z_{\alpha/2}\,\frac{\sigma}{\sqrt{n}}$$

### Con σ desconocida (el caso real)
$$\bar{x} \pm t_{\alpha/2,\ n-1}\,\frac{s}{\sqrt{n}}$$
Requiere población aproximadamente normal o $n$ suficientemente grande (TCL).

*Ejemplo:* en 25 hogares el gasto mensual en servicios públicos es $\bar{x} = 285$ mil pesos con $s = 60$ mil. Con 95% de confianza, $t_{0{,}025;\,24} = 2{,}064$:
$$285 \pm 2{,}064 \times \frac{60}{5} = 285 \pm 24{,}8 \Rightarrow (260{,}2;\ 309{,}8)$$

### Qué significa "95% de confianza"
Si repitiéramos el muestreo muchas veces y construyéramos un intervalo con cada muestra, **cerca del 95% de esos intervalos contendría a $\mu$**. La confianza es una propiedad del **procedimiento**, no de un intervalo particular.

Es **incorrecto** decir "hay 95% de probabilidad de que $\mu$ esté entre 260,2 y 309,8": $\mu$ es fijo y el intervalo ya calculado lo contiene o no lo contiene. Esa lectura probabilística sí es válida para los intervalos de credibilidad **bayesianos** (Módulo 16).

### Qué hace más angosto un intervalo
| Cambio | Efecto en el ancho |
|---|---|
| Aumentar $n$ | Disminuye (como $1/\sqrt{n}$) |
| Aumentar la confianza (95% → 99%) | Aumenta |
| Mayor variabilidad de los datos | Aumenta |
"""),
    L(10, 3, "10.3 Intervalos para proporciones, varianzas y diferencias", "lectura", r"""
### Proporción: intervalo de Wald
$$\hat{p} \pm z_{\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$
Es el más conocido, pero su cobertura real es **mala** con $n$ pequeño o con $\hat{p}$ cerca de 0 o 1 (Brown, Cai y DasGupta, 2001).

### Proporción: intervalo de Wilson (recomendado)
$$\frac{\hat{p} + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}$$
Una aproximación práctica es el intervalo de **Agresti-Coull**: sumar 2 éxitos y 2 fracasos y aplicar Wald. Con 3 éxitos en 40, Wald da (−0,7%; 15,7%), con un límite inferior **negativo**, absurdo; Wilson da (2,6%; 19,9%).

### Varianza (datos normales)
$$\left(\frac{(n-1)s^2}{\chi^2_{\alpha/2,\,n-1}},\ \frac{(n-1)s^2}{\chi^2_{1-\alpha/2,\,n-1}}\right)$$
No es simétrico alrededor de $s^2$ y depende mucho del supuesto de normalidad. En control de calidad se usa para la variabilidad de un proceso.

### Diferencia de medias (muestras independientes)
$$(\bar{x}_1 - \bar{x}_2) \pm t\,\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$$
con los grados de libertad de Welch (Módulo 12). Si el intervalo **no contiene el cero**, hay evidencia de diferencia al nivel correspondiente.

### Diferencia de proporciones
$$(\hat{p}_1 - \hat{p}_2) \pm z\sqrt{\frac{\hat{p}_1(1-\hat{p}_1)}{n_1} + \frac{\hat{p}_2(1-\hat{p}_2)}{n_2}}$$

> Que dos intervalos individuales **se traslapen no implica** que la diferencia no sea significativa. Para comparar, construye el intervalo de la **diferencia**.
"""),
    L(10, 4, "10.4 Tamaño de muestra", "lectura", r"""
### Para estimar una media
Si se quiere un margen de error máximo $E$ con confianza $1 - \alpha$:
$$n = \left(\frac{z_{\alpha/2}\,\sigma}{E}\right)^2$$
$\sigma$ se toma de un estudio previo, de una prueba piloto o de la regla $\sigma \approx \text{rango}/4$.

*Ejemplo:* estimar el gasto medio en transporte con margen de ±5 mil pesos al 95%, si $\sigma \approx 40$ mil: $n = (1{,}96 \times 40/5)^2 = 245{,}9 \Rightarrow 246$ hogares. Siempre se **redondea hacia arriba**.

### Para estimar una proporción
$$n = \frac{z_{\alpha/2}^2\,p(1-p)}{E^2}$$
Sin información previa se usa $p = 0{,}5$, el caso más exigente. Con $E = 3$ puntos y 95%: $n = 1{,}96^2 \times 0{,}25/0{,}03^2 = 1.067{,}1 \Rightarrow 1.068$.

| Margen de error | $n$ (95%, $p = 0{,}5$) |
|---|---|
| ±5% | 385 |
| ±3% | 1.068 |
| ±2% | 2.401 |
| ±1% | 9.604 |

### Corrección por población finita
Si la población es pequeña:
$$n^* = \frac{n}{1 + \frac{n - 1}{N}}$$
Para una empresa con $N = 800$ empleados y $n = 385$: $n^* = 385/1{,}48 = 260$.

### Ajustes en la vida real
1. **No respuesta:** si se espera 20% de no respuesta, $n_{\text{final}} = n/0{,}8$.
2. **Efecto de diseño:** el muestreo por conglomerados aumenta la varianza; se multiplica por el $\mathrm{deff}$ (Módulo 15).
3. **Subgrupos:** si se necesitan resultados por región, el cálculo se hace para **cada** región.

Para pruebas de hipótesis, el tamaño de muestra depende además de la **potencia** deseada (Módulo 11).
"""),
    L(10, 5, "10.5 Práctica: intervalos de confianza y su cobertura", "practica", SETUP + r"""
### Enunciado
1. Con `wage1`, construye el IC del 95% para el salario medio por hora usando la $t$.
2. Construye el IC del 95% para la proporción de mujeres con Wald y con Wilson.
3. Construye el IC del 95% para la varianza del salario (suponiendo normalidad) y comenta si el supuesto es creíble.
4. **Cobertura:** simula 10.000 muestras de tamaño 40 de una Bernoulli con $p = 0{,}075$ y calcula qué porcentaje de intervalos de Wald y de Wilson contiene a $p$.
5. Calcula el tamaño de muestra para estimar una proporción con margen de ±3% al 95% y corrígelo para una población de 5.000.

```python
import numpy as np
import wooldridge as woo
from scipy import stats
from statsmodels.stats.proportion import proportion_confint

w = woo.data("wage1")
x = w["wage"]; n = len(x)
m, s = x.mean(), x.std()
t = stats.t.ppf(0.975, n - 1)
print(f"IC 95% salario medio: ({m - t*s/np.sqrt(n):.3f}; {m + t*s/np.sqrt(n):.3f})")

k = int(w["female"].sum())
print("Wald:  ", np.round(proportion_confint(k, n, method="normal"), 4))
print("Wilson:", np.round(proportion_confint(k, n, method="wilson"), 4))

chi_lo, chi_hi = stats.chi2.ppf([0.025, 0.975], n - 1)
print(f"IC 95% varianza: ({(n-1)*s**2/chi_hi:.3f}; {(n-1)*s**2/chi_lo:.3f}) | s² = {s**2:.3f}")
print("Curtosis en exceso del salario:", round(stats.kurtosis(x), 2))

rng = np.random.default_rng(10)
p, nn = 0.075, 40
k_sim = rng.binomial(nn, p, size=10_000)
for metodo in ["normal", "wilson"]:
    lo, hi = proportion_confint(k_sim, nn, method=metodo)
    print(f"Cobertura real de {metodo:6s}: {100*np.mean((lo <= p) & (p <= hi)):.2f}%")

n0 = np.ceil(1.96**2 * 0.25 / 0.03**2)
print("n para ±3%:", int(n0), "| corregido N = 5.000:", int(np.ceil(n0 / (1 + (n0 - 1) / 5000))))
```

**Interpretación:** con $n = 526$, el intervalo para la media es angosto. Wald y Wilson casi coinciden para la proporción de mujeres porque $n$ es grande y $\hat{p}$ está cerca de 0,5. El intervalo de la varianza no es confiable: el salario tiene colas mucho más pesadas que la normal. La simulación muestra la falla de Wald: con $p$ pequeño y $n = 40$, su cobertura real queda bastante por debajo del 95% anunciado, mientras que Wilson se mantiene cerca o por encima del 95%. Por eso los software modernos recomiendan Wilson.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("Un IC del 95% para μ es (12; 18). La interpretación correcta es:",
          ["P(12 < μ < 18) = 0,95", "El 95% de los datos está entre 12 y 18", "El procedimiento captura μ en el 95% de las muestras", "μ = 15 con 95% de probabilidad"], 2, ""),
        Q("Si se pasa de 95% a 99% de confianza con la misma muestra, el intervalo:", ["Se angosta", "Se ensancha", "No cambia", "Se desplaza"], 1, ""),
        Q("El tamaño de muestra para estimar una proporción con ±5% al 95% sin información previa es:", ["100", "385", "1.068", "2.401"], 1, ""),
        Q("Con 2 éxitos en 30 ensayos, el intervalo más recomendable para la proporción es:", ["Wald", "Wilson", "t de Student", "Chi-cuadrado"], 1, ""),
        Q("Un estimador sesgado puede preferirse a uno insesgado si:", ["Tiene menor error cuadrático medio", "Tiene mayor varianza", "Es más difícil de calcular", "Nunca"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11. PRUEBAS DE HIPÓTESIS
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11 (Intermedio): Pruebas de Hipótesis", [
    L(11, 1, "11.1 La lógica de una prueba de hipótesis", "lectura", r"""
### El razonamiento
Una prueba de hipótesis es un argumento **por contradicción** con incertidumbre:
1. Se supone que una afirmación (la **hipótesis nula**, $H_0$) es cierta.
2. Se calcula qué tan raros serían los datos observados si $H_0$ fuera cierta.
3. Si serían muy raros, se rechaza $H_0$ a favor de la **alternativa** $H_1$.

### Hipótesis
- $H_0$: la afirmación de "no efecto" o "status quo", con un signo de igualdad: $\mu = 500$.
- $H_1$: lo que se quiere demostrar: $\mu \ne 500$ (dos colas), $\mu > 500$ o $\mu < 500$ (una cola).

La alternativa se fija **antes de ver los datos**, por la pregunta de investigación. Elegir una cola después de mirar el resultado duplica en la práctica la probabilidad de error.

### El juicio como analogía
| Juicio | Prueba de hipótesis |
|---|---|
| Presunción de inocencia | $H_0$ |
| Pruebas "más allá de toda duda razonable" | Evidencia contra $H_0$ con $\alpha$ pequeño |
| "Culpable" | Rechazar $H_0$ |
| "No culpable" (no es lo mismo que inocente) | No rechazar $H_0$ |

**No rechazar $H_0$ no prueba que sea cierta.** Puede ser que no haya efecto o que la muestra sea muy pequeña para detectarlo.

### Los cinco pasos
1. Plantear $H_0$ y $H_1$.
2. Fijar el nivel de significancia $\alpha$ (habitualmente 5%).
3. Calcular el **estadístico de prueba** (por ejemplo, $t$).
4. Obtener el **valor p** o comparar con el valor crítico.
5. Decidir y **concluir en el contexto** del problema, con la magnitud del efecto.
"""),
    L(11, 2, "11.2 Errores tipo I y II, potencia y valor p", "lectura", r"""
### Dos tipos de error
| | $H_0$ es cierta | $H_0$ es falsa |
|---|---|---|
| Rechazar $H_0$ | **Error tipo I** (probabilidad $\alpha$) | Decisión correcta (**potencia** $1 - \beta$) |
| No rechazar $H_0$ | Decisión correcta | **Error tipo II** (probabilidad $\beta$) |

Con $n$ fijo, reducir $\alpha$ aumenta $\beta$. La única forma de reducir ambos es **aumentar la muestra** o reducir el ruido.

### Potencia
La probabilidad de detectar un efecto que **sí existe**. Aumenta con:
- el tamaño del efecto real,
- el tamaño de muestra,
- un $\alpha$ mayor,
- menor variabilidad de los datos.

Convencionalmente se busca una potencia de 80% (Cohen, 1988). Para comparar dos medias con una diferencia de 0,5 desviaciones estándar, $\alpha = 0{,}05$ y potencia 80%, se necesitan unas **64 personas por grupo**.

### Valor p
El **valor p** es la probabilidad, **suponiendo $H_0$ cierta**, de obtener un estadístico tan extremo o más que el observado. Se rechaza $H_0$ si $p \le \alpha$.

### Lo que el valor p **no** es (ASA, 2016)
1. No es la probabilidad de que $H_0$ sea cierta.
2. No es la probabilidad de que los resultados se deban al azar.
3. No mide el tamaño ni la importancia del efecto.
4. $p = 0{,}051$ y $p = 0{,}049$ representan prácticamente la misma evidencia.
5. Por sí solo no es una buena medida de evidencia: debe acompañarse del tamaño del efecto y su intervalo de confianza.

### Significancia estadística frente a importancia práctica
Con $n = 1.000.000$, una diferencia de 0,1 puntos en un examen de 500 puede ser "significativa" sin importar a nadie. Con $n = 20$, una diferencia enorme puede no serlo. **Reporta siempre la magnitud.**
"""),
    L(11, 3, "11.3 Pruebas para una media", "lectura", r"""
### Prueba z (σ conocida)
$$z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$$

### Prueba t (σ desconocida)
$$t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} \sim t_{n-1} \text{ bajo } H_0$$

### Ejemplo
Una embotelladora afirma que sus botellas contienen 500 ml. Una muestra de 16 botellas da $\bar{x} = 496{,}8$ ml y $s = 5{,}2$ ml. ¿Hay evidencia de que el contenido medio es menor ($\alpha = 0{,}05$)?
- $H_0: \mu = 500$ frente a $H_1: \mu < 500$.
- $t = \dfrac{496{,}8 - 500}{5{,}2/4} = -2{,}46$.
- Valor crítico: $-t_{0{,}05;\,15} = -1{,}753$. Como $-2{,}46 < -1{,}753$, se rechaza $H_0$.
- Valor p $= P(t_{15} < -2{,}46) = 0{,}013$.

**Conclusión:** hay evidencia de que las botellas contienen en promedio menos de 500 ml; la diferencia estimada es de 3,2 ml (0,6%). La empresa debe decidir si esa magnitud importa legal o comercialmente.

### Relación con los intervalos de confianza
Una prueba de dos colas al nivel $\alpha$ rechaza $H_0: \mu = \mu_0$ **si y solo si** $\mu_0$ queda fuera del IC de $1 - \alpha$. El intervalo da más información: dice qué valores son compatibles con los datos.

### Supuestos
- Muestra aleatoria e independiente.
- Población aproximadamente normal **o** $n$ grande. La prueba $t$ es robusta a desviaciones moderadas de normalidad, pero no a atípicos extremos ni a una fuerte asimetría con $n$ pequeño. En esos casos se usan pruebas no paramétricas (Módulo 12) o bootstrap (Módulo 16).
"""),
    L(11, 4, "11.4 Pruebas para proporciones y varianzas", "lectura", r"""
### Proporción
$$z = \frac{\hat{p} - p_0}{\sqrt{p_0(1 - p_0)/n}}$$
El error estándar usa $p_0$ (el valor bajo $H_0$), no $\hat{p}$. Requiere $np_0 \ge 10$ y $n(1 - p_0) \ge 10$; si no, se usa la **prueba binomial exacta**.

*Ejemplo:* una campaña afirma que más del 60% de los clientes está satisfecho. En una muestra de 250, 162 lo están ($\hat{p} = 0{,}648$).
$$z = \frac{0{,}648 - 0{,}60}{\sqrt{0{,}24/250}} = \frac{0{,}048}{0{,}031} = 1{,}55$$
Valor p (cola derecha) $= 0{,}061$. Con $\alpha = 0{,}05$ no se rechaza $H_0$: la evidencia sugiere más de 60%, pero no es concluyente.

### Varianza (datos normales)
$$\chi^2 = \frac{(n-1)s^2}{\sigma_0^2} \sim \chi^2_{n-1}$$
*Ejemplo:* una máquina está bien calibrada si la desviación del llenado es como máximo 2 ml. Con $n = 20$ y $s = 2{,}8$:
$$\chi^2 = \frac{19 \times 7{,}84}{4} = 37{,}24$$
El valor crítico $\chi^2_{0{,}05;\,19} = 30{,}14$; se rechaza $H_0$: el proceso es más variable de lo permitido (valor p = 0,007).

### Elegir la prueba
| Parámetro | Situación | Estadístico |
|---|---|---|
| Media | σ conocida | $z$ |
| Media | σ desconocida | $t_{n-1}$ |
| Proporción | $n$ grande | $z$ con $p_0$ |
| Proporción | $n$ pequeño | Binomial exacta |
| Varianza | Datos normales | $\chi^2_{n-1}$ |

### Múltiples pruebas
Si se hacen 20 pruebas independientes con $\alpha = 0{,}05$ y todas las nulas son ciertas, la probabilidad de al menos un falso positivo es $1 - 0{,}95^{20} = 64\%$. El Módulo 16 presenta las correcciones de Bonferroni y Benjamini-Hochberg.
"""),
    L(11, 5, "11.5 Práctica: pruebas para una muestra", "practica", SETUP + r"""
### Enunciado
1. Con `wage1`, prueba si el salario medio por hora es distinto de 6 dólares ($\alpha = 0{,}05$). Reporta $t$, valor p y el IC del 95%.
2. Prueba si la proporción de casados es mayor que 0,6 con la prueba $z$ y con la binomial exacta.
3. Prueba de la embotelladora: con $\bar{x} = 496{,}8$, $s = 5{,}2$ y $n = 16$, calcula $t$ y el valor p de cola izquierda.
4. **Potencia:** ¿cuántas personas por grupo se necesitan para detectar una diferencia de 0,5 desviaciones estándar con $\alpha = 0{,}05$ y potencia de 80%?
5. **Error tipo I por simulación:** genera 10.000 muestras de tamaño 20 de una normal con $\mu = 0$, prueba $H_0: \mu = 0$ y calcula el porcentaje de rechazos.

```python
import numpy as np
import wooldridge as woo
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest
from statsmodels.stats.power import TTestIndPower

w = woo.data("wage1")
res = stats.ttest_1samp(w["wage"], popmean=6)
print("t =", round(res.statistic, 4), "| p =", round(res.pvalue, 4), "| IC 95%:", np.round(res.confidence_interval(), 3))

k, n = int(w["married"].sum()), len(w)
z, p = proportions_ztest(k, n, value=0.6, alternative="larger", prop_var=0.6)
print("p̂ =", round(k / n, 4), "| z =", round(z, 4), "| p =", round(p, 4))
print("Binomial exacta p =", round(stats.binomtest(k, n, 0.6, alternative="greater").pvalue, 4))

t = (496.8 - 500) / (5.2 / np.sqrt(16))
print("Embotelladora: t =", round(t, 3), "| p =", round(stats.t.cdf(t, 15), 4))

n_grupo = TTestIndPower().solve_power(effect_size=0.5, alpha=0.05, power=0.8)
print("n por grupo para d = 0,5:", int(np.ceil(n_grupo)))

rng = np.random.default_rng(1)
datos = rng.normal(0, 1, size=(10_000, 20))
pv = stats.ttest_1samp(datos, 0, axis=1).pvalue
print("% de rechazos con H0 cierta:", round(100 * (pv < 0.05).mean(), 2))
```

**Interpretación:** el salario medio es menor que 6 dólares, pero la evidencia no es suficiente para rechazar $H_0$ al 5%; el IC incluye el 6. La proporción muestral de casados (60,8%) apenas supera 0,6: ni la prueba $z$ ni la binomial exacta rechazan $H_0$, y con $n$ grande ambas dan valores p muy parecidos. Superar el valor de $H_0$ en la muestra no basta para afirmar que se supera en la población. La simulación confirma el significado de $\alpha$: cuando $H_0$ es cierta, se rechaza cerca del 5% de las veces. Y el cálculo de potencia muestra que detectar efectos moderados exige muestras de decenas de personas por grupo; con 15 por grupo la probabilidad de detectar ese efecto es apenas de 26%.
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("El error tipo I consiste en:", ["No rechazar H₀ falsa", "Rechazar H₀ verdadera", "Calcular mal el estadístico", "Usar una cola en lugar de dos"], 1, ""),
        Q("Un valor p de 0,03 significa que:",
          ["H₀ es cierta con probabilidad 0,03", "Si H₀ fuera cierta, un resultado tan extremo o más ocurriría con probabilidad 0,03", "El efecto es pequeño", "H₁ es cierta con probabilidad 0,97"], 1, ""),
        Q("Si el IC del 95% para μ es (4,2; 5,8), al probar H₀: μ = 6 con dos colas al 5%:", ["Se rechaza H₀", "No se rechaza H₀", "No se puede saber", "Se acepta H₀"], 0, ""),
        Q("La potencia de una prueba aumenta si:", ["Disminuye n", "Disminuye α", "Aumenta el tamaño del efecto", "Aumenta la variabilidad"], 2, ""),
        Q("No rechazar H₀ significa que:", ["H₀ es verdadera", "No hay evidencia suficiente contra H₀", "H₁ es falsa", "El estudio fue un error"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11]
