"""Nivel avanzado (II): Módulos 15 y 16 (muestreo de encuestas y métodos modernos)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 15. MUESTREO AVANZADO Y DISEÑO DE ENCUESTAS
# ---------------------------------------------------------------------------
M15 = module(15, "Módulo 15 (Avanzado): Diseño de Encuestas por Muestreo", [
    L(15, 1, "15.1 Muestreo aleatorio simple en poblaciones finitas", "lectura", r"""
### Enfoque de diseño
En la teoría de encuestas (Cochran, 1977; Lohr, 2022) la población de $N$ unidades es **fija** y lo aleatorio es **qué muestra se selecciona**. Las propiedades de los estimadores se evalúan sobre todas las muestras que el diseño puede producir.

### Estimadores en MAS sin reposición
| Parámetro | Estimador | Varianza estimada |
|---|---|---|
| Media $\bar{Y}$ | $\bar{y}$ | $\left(1 - \frac{n}{N}\right)\frac{s^2}{n}$ |
| Total $Y = N\bar{Y}$ | $\hat{Y} = N\bar{y}$ | $N^2\left(1 - \frac{n}{N}\right)\frac{s^2}{n}$ |
| Proporción $P$ | $\hat{p}$ | $\left(1 - \frac{n}{N}\right)\frac{\hat{p}(1-\hat{p})}{n - 1}$ |

$f = n/N$ es la **fracción de muestreo** y $1 - f$ la **corrección por población finita**.

### Ejemplo: auditoría de facturas
Una empresa tiene $N = 4.000$ facturas. Se revisa un MAS de $n = 200$; el valor promedio de los errores es $\bar{y} = 12.500$ pesos por factura con $s = 30.000$.
- Total estimado de errores: $\hat{Y} = 4.000 \times 12.500 = 50$ millones.
- $\mathrm{SE}(\hat{Y}) = 4.000\sqrt{0{,}95 \times 30.000^2/200} = 8{,}27$ millones.
- IC 95%: $50 \pm 1{,}96 \times 8{,}27 = (33{,}8;\ 66{,}2)$ millones.

### Probabilidades de inclusión
En MAS, cada unidad entra con probabilidad $\pi_i = n/N$. Su inverso, $w_i = 1/\pi_i = N/n$, es el **factor de expansión**: cada unidad de la muestra "representa" a $N/n$ unidades de la población. Esta idea se generaliza a cualquier diseño con el estimador de **Horvitz-Thompson** (1952):
$$\hat{Y}_{HT} = \sum_{i \in s} \frac{y_i}{\pi_i} = \sum_{i \in s} w_i\,y_i$$
que es insesgado para el total en **cualquier** diseño probabilístico con $\pi_i > 0$.
"""),
    L(15, 2, "15.2 Muestreo estratificado", "lectura", r"""
### Idea
Se divide la población en $H$ **estratos** homogéneos por dentro y distintos entre sí (estrato socioeconómico, región, tamaño de empresa), y se toma un MAS independiente en cada uno.

### Estimador
Con $W_h = N_h/N$ el peso de cada estrato:
$$\bar{y}_{st} = \sum_{h=1}^{H} W_h\,\bar{y}_h \qquad \widehat{\mathrm{Var}}(\bar{y}_{st}) = \sum_{h=1}^{H} W_h^2\left(1 - \frac{n_h}{N_h}\right)\frac{s_h^2}{n_h}$$
La varianza solo depende de la variabilidad **dentro** de los estratos: la variabilidad **entre** estratos desaparece del error. Por eso estratificar casi nunca empeora y suele mejorar mucho.

### Cómo repartir la muestra
- **Proporcional:** $n_h = n\,W_h$. Cada estrato recibe muestra según su tamaño; la muestra es autoponderada.
- **Óptima de Neyman (1934):** $n_h = n\,\dfrac{N_h S_h}{\sum_k N_k S_k}$. Más muestra donde hay más unidades **y** más variabilidad. Minimiza la varianza para un $n$ dado.
- **Con costos:** si encuestar en el estrato $h$ cuesta $c_h$, $n_h \propto N_h S_h/\sqrt{c_h}$.

### Ejemplo
Ingreso de los hogares de una ciudad en tres estratos:
| Estrato | $N_h$ | $S_h$ (millones) | Proporcional ($n = 600$) | Neyman |
|---|---|---|---|---|
| Bajo | 60.000 | 0,8 | 360 | 188 |
| Medio | 30.000 | 1,5 | 180 | 176 |
| Alto | 10.000 | 6,0 | 60 | 236 |

Neyman lleva mucha más muestra al estrato alto porque allí el ingreso es muy disperso. Así la estimación del ingreso medio es mucho más precisa con el mismo costo.

### Cuidados
- Los estratos se definen **antes** de seleccionar la muestra, con información del marco.
- Con Neyman la muestra no es autoponderada: hay que usar los pesos $W_h$ en la estimación; promediar la muestra sin ponderar produce sesgo.
"""),
    L(15, 3, "15.3 Conglomerados, muestreo polietápico y efecto de diseño", "lectura", r"""
### Muestreo por conglomerados
Se seleccionan **grupos** de unidades (manzanas, colegios, veredas) y se observa a todos o a una parte de sus miembros. Es mucho más barato porque concentra el trabajo de campo y no necesita un listado de todas las personas, solo de los conglomerados.

### El costo estadístico: la correlación intraclase
Las personas de una misma manzana se parecen (ingreso, acceso a servicios). Cada persona adicional del mismo conglomerado aporta **menos información nueva**. Se mide con la correlación intraclase $\rho$.

### Efecto de diseño (Kish, 1965)
$$\mathrm{deff} = \frac{\mathrm{Var}_{\text{diseño}}(\hat{\theta})}{\mathrm{Var}_{\text{MAS}}(\hat{\theta})} \approx 1 + (m - 1)\rho$$
donde $m$ es el número promedio de unidades por conglomerado.

*Ejemplo:* con $m = 10$ hogares por manzana y $\rho = 0{,}15$, $\mathrm{deff} = 1 + 9 \times 0{,}15 = 2{,}35$. Una muestra de 2.350 hogares por conglomerados tiene la misma precisión que un MAS de 1.000. El **tamaño de muestra efectivo** es $n_{\text{ef}} = n/\mathrm{deff}$.

### Diseños polietápicos
Las encuestas nacionales combinan todo: estratificación de municipios, selección de unidades primarias con probabilidad proporcional al tamaño (PPT), luego manzanas, luego segmentos de viviendas. La **GEIH** del DANE usa un diseño probabilístico, estratificado, por conglomerados y multietápico.

### Consecuencia práctica fundamental
Analizar una encuesta compleja como si fuera un MAS **subestima los errores estándar**, a veces a la mitad o menos, y produce intervalos demasiado estrechos y falsas significancias. Hay que declarar el diseño (estratos, conglomerados, pesos) en el software: `survey` en R, `svy` en Stata, o `samplics` en Python. La varianza se estima por **linealización de Taylor** o por métodos de **replicación** (jackknife, bootstrap, BRR).
"""),
    L(15, 4, "15.4 Factores de expansión, no respuesta y estimadores de razón", "lectura", r"""
### Del peso de diseño al peso final
1. **Peso de diseño:** $d_i = 1/\pi_i$.
2. **Ajuste por no respuesta:** si en una clase de ajuste respondió solo el 80%, los respondientes de esa clase se multiplican por $1/0{,}8$. Supone que dentro de la clase quienes responden y quienes no son parecidos (**falta al azar** condicional a la clase).
3. **Calibración:** se ajustan los pesos para que la muestra reproduzca totales conocidos (población por sexo, edad y departamento según las proyecciones del Censo). El método más usado es la **posestratificación** o el *raking* (Deville y Särndal, 1992).

El resultado es el **factor de expansión** que acompaña a los microdatos del DANE (variable `FEX_C18` en la GEIH). Cualquier promedio, proporción o total que se quiera generalizar a la población debe calcularse **ponderado** por ese factor.

### Ejemplo de por qué importa ponderar
Si una encuesta sobrerrepresenta la zona rural para tener precisión allí, el promedio **sin ponderar** del acceso a internet subestimará el nacional. Ponderar devuelve a cada zona su peso real.

### Estimador de razón
Si se conoce el total poblacional $X$ de una variable auxiliar correlacionada con $Y$ (por ejemplo, el área sembrada según el censo agropecuario para estimar la producción):
$$\hat{Y}_R = \frac{\bar{y}}{\bar{x}}\,X$$
Es levemente sesgado, pero si $Y$ y $X$ están muy correlacionados, su varianza es mucho menor que la del estimador simple $N\bar{y}$. El **estimador de regresión** generaliza esta idea y es la base de la calibración.

### Dominios y áreas pequeñas
Estimar para subgrupos (un municipio) con pocas observaciones produce CV altos. Los métodos de **estimación en áreas pequeñas** (Fay y Herriot, 1979) combinan la encuesta con registros administrativos mediante modelos. El DANE los usa para producir indicadores de pobreza municipales.
"""),
    L(15, 5, "15.5 Práctica: comparar diseños muestrales por simulación", "practica", SETUP + r"""
### Enunciado
Se simula una ciudad de 100.000 hogares en 3 estratos y 2.000 manzanas de 50 hogares, con ingreso mensual en millones. Se compara la precisión de cuatro diseños con muestras de 600 hogares:
1. Muestreo aleatorio simple.
2. Estratificado con asignación proporcional.
3. Estratificado con asignación de Neyman.
4. Por conglomerados: 60 manzanas y 10 hogares por manzana.

Para cada diseño, repite el muestreo 2.000 veces y calcula el error estándar de la media estimada y el efecto de diseño respecto al MAS.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(2027)
manzanas = 2000
estrato_m = rng.choice([0, 1, 2], size=manzanas, p=[0.6, 0.3, 0.1])
efecto_m = rng.normal(0, 0.35, manzanas)            # hogares de la misma manzana se parecen
pob = pd.DataFrame({"manzana": np.repeat(np.arange(manzanas), 50)})
pob["estrato"] = estrato_m[pob["manzana"]]
media_e, disp_e = np.array([1.3, 3.0, 8.0]), np.array([0.45, 0.45, 0.65])
pob["ingreso"] = np.exp(np.log(media_e[pob["estrato"]]) + efecto_m[pob["manzana"]]
                        + rng.normal(0, disp_e[pob["estrato"]]))
N, n = len(pob), 600
mu = pob["ingreso"].mean()
resumen = pob.groupby("estrato")["ingreso"].agg(N_h="size", S_h="std")
print(f"Media poblacional: {mu:.4f}\n", resumen.round(3))

W = resumen["N_h"] / N
n_prop = np.round(n * W).astype(int)
n_ney = np.round(n * resumen["N_h"] * resumen["S_h"] / (resumen["N_h"] * resumen["S_h"]).sum()).astype(int)
print("Asignación proporcional:", n_prop.tolist(), "| Neyman:", n_ney.tolist())

y = pob["ingreso"].to_numpy(); est = pob["estrato"].to_numpy()
grupos = [np.flatnonzero(est == h) for h in range(3)]
por_manzana = y.reshape(manzanas, 50)

def mas():
    return y[rng.choice(N, n, replace=False)].mean()

def estratificado(asig):
    return sum(W[h] * y[rng.choice(grupos[h], asig[h], replace=False)].mean() for h in range(3))

def conglomerados(k=60, m=10):
    sel = rng.choice(manzanas, k, replace=False)
    return np.array([rng.choice(por_manzana[j], m, replace=False) for j in sel]).mean()

R = 2000
sims = {"MAS": [mas() for _ in range(R)],
        "Estratificado proporcional": [estratificado(n_prop) for _ in range(R)],
        "Estratificado Neyman": [estratificado(n_ney) for _ in range(R)],
        "Conglomerados 60×10": [conglomerados() for _ in range(R)]}
var_mas = np.var(sims["MAS"])
for nombre, v in sims.items():
    v = np.array(v)
    print(f"{nombre:28s} sesgo = {v.mean() - mu:+.4f} | error estándar = {v.std():.4f} | deff = {v.var() / var_mas:.2f}")
```

**Interpretación:** los cuatro diseños son prácticamente insesgados, pero su precisión es muy distinta. Estratificar reduce el error estándar porque elimina la variación entre estratos, y la asignación de Neyman lo reduce aún más al concentrar muestra en el estrato alto, el más disperso. Los conglomerados son el diseño más barato en campo, pero el más impreciso: su efecto de diseño es mucho mayor que 1 porque los hogares de una misma manzana se parecen. Esto explica por qué las encuestas reales combinan estratificación (para ganar precisión) con conglomerados (para reducir costos), y por qué hay que declarar el diseño al estimar los errores estándar.
"""),
    quiz(15, 6, "Quiz Módulo 15", [
        Q("El factor de expansión de una unidad seleccionada con probabilidad 1/250 es:", ["1/250", "250", "25", "0,004"], 1, ""),
        Q("La asignación de Neyman lleva más muestra a los estratos:", ["Más pequeños", "Más grandes y más variables", "Más baratos solamente", "Con menor varianza"], 1, ""),
        Q("Con 20 hogares por conglomerado y correlación intraclase 0,05, el efecto de diseño aproximado es:", ["1,05", "1,95", "2,0", "20"], 1, "1 + 19 × 0,05 = 1,95."),
        Q("Analizar una encuesta por conglomerados como si fuera un MAS tiende a:", ["Sobreestimar los errores estándar", "Subestimar los errores estándar", "No cambiar nada", "Sesgar las medias"], 1, ""),
        Q("Para estimar la tasa de desempleo nacional con microdatos de la GEIH hay que:", ["Promediar sin pesos", "Ponderar por el factor de expansión", "Usar solo la zona urbana", "Eliminar a los inactivos"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 16. MÉTODOS COMPUTACIONALES, BAYESIANOS Y PROYECTO
# ---------------------------------------------------------------------------
M16 = module(16, "Módulo 16 (Avanzado): Bootstrap, Inferencia Bayesiana y Proyecto Integrador", [
    L(16, 1, "16.1 Bootstrap y pruebas de permutación", "lectura", r"""
### El bootstrap (Efron, 1979)
¿Cuál es el error estándar de la mediana, de un coeficiente de Gini o de una razón? Muchas veces no hay fórmula sencilla. El bootstrap la sustituye por **cómputo**:
1. Tratar la muestra como si fuera la población.
2. Extraer $B$ (por ejemplo, 5.000) remuestras de tamaño $n$ **con reposición**.
3. Calcular el estadístico en cada remuestra.
4. La dispersión de esos $B$ valores aproxima la distribución muestral del estadístico.

### Intervalos bootstrap
- **Percentil:** los percentiles 2,5 y 97,5 de las réplicas.
- **BCa** (corregido por sesgo y acelerado): ajusta por sesgo y asimetría; es el recomendado en general (Efron y Tibshirani, 1993).

### Cuándo falla
- Con muestras **muy pequeñas** (la muestra representa mal a la población).
- Para estadísticos de **extremos** (el máximo).
- Con datos **dependientes** (series de tiempo, conglomerados) si no se remuestrea por bloques o por conglomerados.

### Pruebas de permutación (Fisher, 1935)
Para comparar dos grupos sin suponer normalidad:
1. Calcular la diferencia observada de medias.
2. Si $H_0$ es cierta (los grupos no difieren), las etiquetas son intercambiables: **barajarlas** al azar muchas veces y recalcular la diferencia.
3. El valor p es la proporción de permutaciones con una diferencia tan extrema o más que la observada.

Es una prueba **exacta** bajo $H_0$ de intercambiabilidad y funciona con cualquier estadístico (mediana, varianza, una correlación).
"""),
    L(16, 2, "16.2 Comparaciones múltiples, reproducibilidad y buenas prácticas", "lectura", r"""
### El problema de las pruebas múltiples
Con $m$ pruebas independientes y todas las nulas ciertas, la probabilidad de al menos un falso positivo es $1 - (1 - \alpha)^m$. Con $m = 100$ y $\alpha = 0{,}05$: 99,4%.

### Dos formas de controlar el error
- **Tasa de error por familia (FWER):** probabilidad de al menos un falso positivo.
  - **Bonferroni:** rechazar si $p_i \le \alpha/m$. Simple y conservador.
  - **Holm (1979):** versión escalonada, uniformemente más potente que Bonferroni.
- **Tasa de falsos descubrimientos (FDR):** proporción esperada de falsos positivos **entre los rechazos**.
  - **Benjamini-Hochberg (1995):** ordenar los valores p $p_{(1)} \le \dots \le p_{(m)}$ y rechazar hasta el mayor $k$ con $p_{(k)} \le \frac{k}{m}\alpha$. Es el estándar en genómica, neuroimágenes y análisis con muchas variables.

### La crisis de replicación
Muchos resultados publicados no se replican (Open Science Collaboration, 2015, logró replicar cerca de 36% de 100 estudios de psicología). Causas estadísticas:
- **p-hacking:** probar análisis hasta que algo dé $p < 0{,}05$.
- **HARKing:** formular la hipótesis después de ver los resultados.
- Muestras pequeñas con baja potencia: los efectos "significativos" que encuentran están **inflados**.
- Sesgo de publicación: los resultados nulos no se publican.

### Buenas prácticas
1. **Preregistrar** hipótesis y plan de análisis.
2. Calcular la **potencia** antes de recoger datos.
3. Reportar **tamaños de efecto e intervalos**, no solo valores p.
4. Corregir por comparaciones múltiples.
5. Compartir datos y código para que el análisis sea **reproducible**.
"""),
    L(16, 3, "16.3 Inferencia bayesiana", "lectura", r"""
### Otra forma de pensar la probabilidad
En el enfoque bayesiano, los parámetros se tratan como **inciertos** y se describe esa incertidumbre con distribuciones de probabilidad. El teorema de Bayes actualiza lo que se sabe con los datos:
$$\underbrace{p(\theta \mid \text{datos})}_{\text{posterior}} \propto \underbrace{p(\text{datos} \mid \theta)}_{\text{verosimilitud}} \times \underbrace{p(\theta)}_{\text{a priori}}$$

### Ejemplo: el modelo beta-binomial
Interesa la tasa de conversión $\theta$ de una campaña. La **distribución a priori** $\text{Beta}(a, b)$ resume lo que se sabía; si luego se observan $k$ conversiones en $n$ visitas, la **posterior** es
$$\theta \mid \text{datos} \sim \text{Beta}(a + k,\ b + n - k)$$
- A priori $\text{Beta}(2, 38)$: se creía que la tasa rondaba 5%.
- Datos: 18 conversiones en 200 visitas (9%).
- Posterior: $\text{Beta}(20, 220)$, con media $20/240 = 8{,}3\%$.

La posterior es un **compromiso** entre la creencia previa y los datos; con más datos, los datos dominan.

### Intervalos de credibilidad
El intervalo con 95% de la probabilidad posterior **sí** se interpreta como "hay 95% de probabilidad de que $\theta$ esté aquí", dados el modelo y la *a priori*. Es la interpretación que mucha gente le da erróneamente al intervalo de confianza frecuentista.

### Ventajas y críticas
| Ventajas | Críticas y cuidados |
|---|---|
| Respuestas directas: $P(\theta_B > \theta_A \mid \text{datos})$ | La *a priori* introduce subjetividad |
| Incorpora información previa | Exige cómputo (MCMC) en modelos complejos |
| Funciona bien con muestras pequeñas y modelos jerárquicos | Hay que analizar la sensibilidad a la *a priori* |

Con *a prioris* poco informativas y muestras grandes, los resultados bayesianos y frecuentistas suelen coincidir numéricamente. Herramientas: PyMC y Stan.
"""),
    L(16, 4, "16.4 Proyecto integrador: guía y rúbrica", "lectura", r"""
### Objetivo
Realizar un estudio estadístico completo con datos reales de Colombia, desde la pregunta hasta la comunicación de resultados.

### Fuentes de datos sugeridas
- **DANE:** GEIH (mercado laboral), ECV (calidad de vida), ENPH (presupuestos de los hogares), Encuesta Nacional de Uso del Tiempo.
- **ICFES:** resultados de las pruebas Saber 11 y Saber Pro.
- **Datos Abiertos Colombia** (datos.gov.co): salud, educación, seguridad, contratación.
- **Ministerio de Salud (SISPRO):** indicadores de salud.

### Estructura del informe (10 a 15 páginas)
1. **Introducción:** pregunta, relevancia y antecedentes.
2. **Datos:** fuente, diseño muestral, población, variables y su escala, tratamiento de faltantes y atípicos. Si es una encuesta compleja, cómo se usan los factores de expansión.
3. **Análisis descriptivo:** tablas y gráficas honestas con medidas de centro, dispersión y forma.
4. **Análisis inferencial:** al menos tres procedimientos de los Módulos 10 a 16 (intervalos, pruebas de dos grupos, χ², ANOVA, regresión, bootstrap), con verificación de supuestos.
5. **Resultados y discusión:** magnitud de los efectos, intervalos, limitaciones (sesgos, causalidad, errores no muestrales).
6. **Conclusiones** comprensibles para un público no técnico.
7. **Anexo reproducible:** código y datos (o instrucciones para obtenerlos).

### Rúbrica
| Criterio | Peso |
|---|---|
| Pregunta clara y pertinente | 10% |
| Calidad y documentación de los datos | 15% |
| Análisis descriptivo y visualización | 15% |
| Elección y aplicación correcta de los métodos inferenciales | 25% |
| Verificación de supuestos y robustez | 10% |
| Interpretación y discusión de limitaciones | 15% |
| Reproducibilidad y redacción | 10% |

### Errores que restan puntos
Usar promedios sin factor de expansión en encuestas del DANE; afirmar causalidad con datos observacionales; reportar valores p sin tamaño del efecto; gráficas sin fuente o con ejes engañosos; borrar atípicos sin justificación.
"""),
    L(16, 5, "16.5 Práctica: bootstrap, permutaciones, FDR y Bayes", "practica", SETUP + r"""
### Enunciado
1. Con `ceosal1`, calcula un IC del 95% bootstrap (percentil y BCa) para la **mediana** del salario de los directivos.
2. Con `wage1`, prueba con permutaciones si la diferencia de **medianas** salariales entre hombres y mujeres es distinta de cero.
3. Simula 1.000 pruebas t: 900 con $H_0$ cierta y 100 con un efecto real. Compara cuántos rechazos y falsos positivos produce no corregir, Bonferroni y Benjamini-Hochberg.
4. Bayes: con *a priori* $\text{Beta}(2, 38)$ y 18 conversiones en 200 visitas, calcula la media posterior y el intervalo de credibilidad del 95%. Si la versión B tuvo 30 conversiones en 220 visitas, ¿cuál es $P(\theta_B > \theta_A)$?

```python
import numpy as np
import wooldridge as woo
from scipy import stats
from statsmodels.stats.multitest import multipletests

rng = np.random.default_rng(16)
sal = woo.data("ceosal1")["salary"].to_numpy()
for metodo in ["percentile", "BCa"]:
    r = stats.bootstrap((sal,), np.median, n_resamples=5000, method=metodo, random_state=1)
    print(f"Mediana {np.median(sal)} | IC {metodo}: ({r.confidence_interval.low:.1f}; {r.confidence_interval.high:.1f})")

w = woo.data("wage1")
h, m = w.loc[w.female == 0, "wage"].to_numpy(), w.loc[w.female == 1, "wage"].to_numpy()
dif_med = lambda a, b: np.median(a) - np.median(b)
perm = stats.permutation_test((h, m), dif_med, n_resamples=10_000, random_state=1)
print("Diferencia de medianas:", round(dif_med(h, m), 3), "| p de permutación:", round(perm.pvalue, 4))

nulos = rng.normal(0, 1, (900, 30))
efectos = rng.normal(0.6, 1, (100, 30))
p = stats.ttest_1samp(np.vstack([nulos, efectos]), 0, axis=1).pvalue
real = np.r_[np.zeros(900, bool), np.ones(100, bool)]
for nombre, rech in [("Sin corregir", p < 0.05),
                     ("Bonferroni", multipletests(p, 0.05, "bonferroni")[0]),
                     ("Benjamini-Hochberg", multipletests(p, 0.05, "fdr_bh")[0])]:
    print(f"{nombre:20s} rechazos = {rech.sum():4d} | falsos positivos = {(rech & ~real).sum():3d} | verdaderos = {(rech & real).sum():3d}")

post_A = stats.beta(2 + 18, 38 + 200 - 18)
post_B = stats.beta(2 + 30, 38 + 220 - 30)
print("A: media posterior =", round(post_A.mean(), 4), "| IC credibilidad 95%:", np.round(post_A.ppf([0.025, 0.975]), 4))
sA, sB = post_A.rvs(200_000, random_state=1), post_B.rvs(200_000, random_state=2)
print("P(θ_B > θ_A | datos) =", round((sB > sA).mean(), 4))
```

**Interpretación:** el bootstrap da un intervalo para la mediana sin necesidad de fórmulas; el BCa corrige el sesgo y la asimetría; aquí ambos coinciden porque la mediana de estos datos solo puede tomar unos pocos valores. La prueba de permutación confirma la brecha salarial usando medianas, sin suponer normalidad. En la simulación de pruebas múltiples, no corregir produce decenas de falsos positivos; Bonferroni casi los elimina pero pierde muchos efectos reales; Benjamini-Hochberg consigue un equilibrio. El análisis bayesiano responde directamente la pregunta del negocio: la probabilidad de que B convierta más que A.
"""),
    quiz(16, 6, "Quiz Módulo 16", [
        Q("En el bootstrap, las remuestras se extraen:", ["Sin reposición y de tamaño n/2", "Con reposición y de tamaño n", "De la población real", "De una normal"], 1, ""),
        Q("Con 10 pruebas y α = 0,05, Bonferroni rechaza H₀ en cada prueba si:", ["p ≤ 0,05", "p ≤ 0,005", "p ≤ 0,5", "p ≤ 0,01"], 1, ""),
        Q("Benjamini-Hochberg controla:", ["La probabilidad de al menos un falso positivo", "La proporción esperada de falsos descubrimientos", "La potencia", "El error tipo II"], 1, ""),
        Q("Con a priori Beta(1, 1) y 7 éxitos en 10 ensayos, la posterior es:", ["Beta(7, 3)", "Beta(8, 4)", "Beta(1, 1)", "Beta(10, 7)"], 1, ""),
        Q("Un intervalo de credibilidad bayesiano del 95% permite afirmar que:",
          ["El procedimiento acierta 95% de las veces", "Dado el modelo y la a priori, θ está en el intervalo con probabilidad 0,95", "El valor p es 0,05", "Los datos son normales"], 1, ""),
    ]),
])

MODULES = [M15, M16]
