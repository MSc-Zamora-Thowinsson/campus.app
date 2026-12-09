"""Nivel intermedio (I): Módulos 6 a 8 (inferencia clínica, comparación de grupos, confusión)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 6
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6 (Intermedio): Inferencia en Salud: Intervalos, Pruebas y Relevancia Clínica", [
    L(6, 1, "6.1 Intervalos de confianza para proporciones y medias clínicas", "lectura", r"""
### Por qué el intervalo importa más que el valor p
Un resultado clínico sin su intervalo de confianza es incompleto: "la tasa de complicaciones fue 4%" no dice si se basó en 25 o en 2.500 pacientes. El IC muestra la **precisión** y el rango de efectos compatibles con los datos (Gardner y Altman, 1986).

### Proporciones
- **Wilson:** el recomendado en general (ver Estadística Aplicada, 10.3).
- **Exacto de Clopper-Pearson:** basado en la binomial; conservador pero garantiza la cobertura. Muy usado con eventos raros.
- **Wald** ($\hat{p} \pm 1{,}96\sqrt{\hat{p}(1-\hat{p})/n}$): falla con $n$ pequeño o proporciones cercanas a 0 o 1. Evitarlo en eventos adversos.

### La regla del 3
Si en $n$ pacientes **no** se observa ningún evento adverso, el límite superior del IC del 95% para su frecuencia es aproximadamente
$$\frac{3}{n}$$
(Hanley y Lippman-Hand, 1983). Si ninguno de 300 pacientes tuvo una reacción grave, la frecuencia real podría llegar a 1%. "Cero casos" no significa "riesgo cero": por eso los efectos adversos raros solo aparecen después de la aprobación, en la farmacovigilancia.

### Medias
$$\bar{x} \pm t_{n-1}\,\frac{s}{\sqrt{n}}$$
Para variables asimétricas (estancia hospitalaria, costos), el IC de la media puede ser engañoso; conviene un IC para la **mediana** (por bootstrap o por el método de los rangos) o trabajar en escala logarítmica (la media geométrica).

### Intervalo de confianza frente a intervalo de referencia
- **IC del 95% de la media:** dónde está el **promedio** poblacional. Se estrecha al aumentar $n$.
- **Intervalo de referencia** ("valores normales" del laboratorio): dónde está el **95% de los individuos sanos**, $\bar{x} \pm 1{,}96\,s$ (o percentiles 2,5 y 97,5). No se estrecha con más muestra. Confundirlos es un error frecuente.
"""),
    L(6, 2, "6.2 Pruebas de hipótesis en contexto clínico", "lectura", r"""
### La lógica, en una frase
Se supone que el tratamiento no tiene efecto ($H_0$) y se calcula qué tan sorprendentes serían los datos si eso fuera cierto. El **valor p** es esa probabilidad (de obtener un resultado tan extremo o más, si $H_0$ fuera cierta).

### Errores en un ensayo clínico
| | El tratamiento no funciona | El tratamiento funciona |
|---|---|---|
| Se concluye que funciona | **Error tipo I** (α): aprobar algo inútil | Correcto |
| Se concluye que no funciona | Correcto | **Error tipo II** (β): descartar algo útil |

Las agencias regulatorias exigen controlar el error tipo I (habitualmente α = 0,05 bilateral) y los ensayos se diseñan con potencia de 80% a 90%.

### Lo que el valor p no dice
- No es la probabilidad de que el tratamiento no funcione.
- No mide el tamaño del efecto ni su importancia clínica.
- $p = 0{,}06$ no significa "no hay efecto"; $p = 0{,}04$ no significa "efecto importante".

La American Statistical Association (Wasserstein y Lazar, 2016) recomienda reportar siempre el **tamaño del efecto con su IC**.

### "Ausencia de evidencia no es evidencia de ausencia"
Altman y Bland (1995) insistieron en que un estudio "negativo" pequeño no prueba que el tratamiento no funcione. Si el IC del RR va de 0,6 a 1,5, los datos son compatibles con un beneficio importante y con un daño moderado: el estudio es **no concluyente**.

### Pruebas unilaterales
Solo se justifican si un efecto en la dirección contraria sería imposible o irrelevante, y deben declararse **antes** de ver los datos. Elegir una cola después de ver el resultado duplica el error tipo I.
"""),
    L(6, 3, "6.3 Relevancia clínica, equivalencia y no inferioridad", "lectura", r"""
### Diferencia mínima clínicamente importante (DMCI)
Es el cambio más pequeño que un paciente percibiría como beneficioso o que justificaría cambiar el tratamiento. Para la escala visual analógica de dolor (0 a 100 mm) suele citarse alrededor de 10 a 20 mm. La DMCI se fija con criterio clínico y evidencia, **antes** del estudio.

### Cuatro situaciones con el IC y la DMCI
| IC de la diferencia (ej., DMCI = 10) | Conclusión |
|---|---|
| (12; 25) | Significativo y clínicamente relevante |
| (2; 6) | Significativo pero clínicamente trivial |
| (−3; 22) | No concluyente: compatible con nada y con mucho |
| (−4; 4) | Sin diferencia relevante: los tratamientos son prácticamente equivalentes |

### Ensayos de no inferioridad
A veces no se busca un tratamiento **mejor**, sino uno **no peor** que el estándar pero más barato, seguro o cómodo (un antibiótico oral frente a uno intravenoso). Se define un **margen de no inferioridad** $\Delta$ y se concluye no inferioridad si el límite del IC de la diferencia no cruza $-\Delta$.

*Ejemplo:* curación 88% con el estándar y 86% con el oral; diferencia −2 puntos, IC 95% (−6; 2). Con margen $\Delta = 10$ puntos, el límite inferior (−6) no cruza −10: el oral es no inferior.

### Ensayos de equivalencia
Se exige que todo el IC quede dentro de $(-\Delta, +\Delta)$. Es el diseño de los estudios de **bioequivalencia** de medicamentos genéricos: la razón de medias geométricas de la concentración del fármaco (AUC y Cmáx) debe tener su IC del 90% entre 0,80 y 1,25.

### El riesgo de los márgenes amplios
Si el margen es muy grande, un tratamiento inferior puede declararse "no inferior". El margen se justifica con el efecto conocido del tratamiento estándar frente a placebo (CONSORT tiene una extensión específica para estos ensayos).
"""),
    L(6, 4, "6.4 Potencia y tamaño de muestra en estudios de salud", "lectura", r"""
### Qué se necesita
1. **α** (habitualmente 0,05 bilateral).
2. **Potencia** $1 - \beta$ (80% o 90%).
3. **El efecto que se quiere detectar:** la DMCI, no el efecto que uno "espera" ver.
4. **La variabilidad:** la DE (medias) o la proporción en el grupo control.

### Dos medias
$$n \text{ por grupo} = \frac{2\,(z_{1-\alpha/2} + z_{1-\beta})^2\,\sigma^2}{\delta^2}$$
Con α = 0,05 y potencia 80%, $(1{,}96 + 0{,}84)^2 = 7{,}85$. Para detectar 5 mmHg de diferencia en la presión sistólica con $\sigma = 15$:
$$n = \frac{2 \times 7{,}85 \times 225}{25} = 141{,}3 \Rightarrow 142 \text{ por grupo}$$

### Dos proporciones
$$n \text{ por grupo} = \frac{(z_{1-\alpha/2} + z_{1-\beta})^2\,[p_1(1-p_1) + p_2(1-p_2)]}{(p_1 - p_2)^2}$$
Para pasar de 20% a 15% de complicaciones (80% de potencia): $n = 7{,}85 \times (0{,}16 + 0{,}1275)/0{,}0025 = 903$ por grupo. Las reducciones absolutas pequeñas exigen ensayos grandes.

### Ajustes
- **Pérdidas de seguimiento:** dividir por $(1 - \text{tasa de pérdidas})$.
- **Varios grupos o desenlaces:** corregir α.
- **Diseños con conglomerados** (aleatorizar hospitales): multiplicar por el efecto de diseño $1 + (m - 1)\rho$.

### Estudios con potencia insuficiente
Un estudio sin potencia suficiente no es solo inútil: es **poco ético**, porque expone a los participantes a riesgos sin posibilidad real de responder la pregunta (Halpern, Karlawish y Berlin, 2002). Y cuando por azar da "significativo", tiende a **exagerar** el efecto.
"""),
    L(6, 5, "6.5 Práctica: intervalos, pruebas y tamaño de muestra", "practica", SETUP + r"""
### Enunciado
1. Con `bwght2`, calcula la proporción de bajo peso al nacer con IC del 95% por los métodos de Wald, Wilson y exacto.
2. Calcula el IC del 95% de la media del peso al nacer y el intervalo de referencia (percentiles 2,5 y 97,5). ¿Por qué son tan distintos?
3. Prueba si el peso medio al nacer difiere de 3.300 g.
4. **Regla del 3:** si en 300 pacientes no hubo ninguna reacción grave, compara 3/300 con el límite superior exacto.
5. Calcula los tamaños de muestra de los dos ejemplos de 6.4.

```python
import numpy as np
import wooldridge as woo
from scipy import stats
from statsmodels.stats.proportion import proportion_confint
from statsmodels.stats.power import TTestIndPower, NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

df = woo.data("bwght2")
k, n = int(df["lbw"].sum()), len(df)
for m in ["normal", "wilson", "beta"]:
    lo, hi = proportion_confint(k, n, method=m)
    print(f"Bajo peso {k}/{n} = {k / n:.4f} | IC 95% {m:7s}: ({lo:.4f}; {hi:.4f})")

x = df["bwght"]
m, s = x.mean(), x.std()
t = stats.t.ppf(0.975, len(x) - 1)
print(f"\nIC 95% de la media: ({m - t * s / np.sqrt(len(x)):.1f}; {m + t * s / np.sqrt(len(x)):.1f}) g")
print(f"Intervalo de referencia (P2,5 – P97,5): ({x.quantile(0.025):.0f}; {x.quantile(0.975):.0f}) g")
r = stats.ttest_1samp(x, 3300)
print(f"Prueba frente a 3.300 g: t = {r.statistic:.3f} | p = {r.pvalue:.2e}")

hi_exacto = proportion_confint(0, 300, method="beta")[1]
print(f"\nCero eventos en 300: regla del 3 = {3 / 300:.4f} | límite exacto (bilateral) = {hi_exacto:.4f}")

n_medias = TTestIndPower().solve_power(effect_size=5 / 15, alpha=0.05, power=0.8)
h = proportion_effectsize(0.20, 0.15)
n_prop = NormalIndPower().solve_power(effect_size=h, alpha=0.05, power=0.8)
print(f"n por grupo para 5 mmHg (σ = 15): {np.ceil(n_medias):.0f}")
print(f"n por grupo para 20% frente a 15%: {np.ceil(n_prop):.0f}")
```

**Interpretación:** con solo 30 casos de bajo peso, los tres intervalos difieren; el exacto es el más ancho y el de Wald el más estrecho. El IC de la media es muy angosto (apenas unos 50 g) porque $n$ es grande, mientras el intervalo de referencia abarca miles de gramos: uno describe la precisión del **promedio**, el otro la variabilidad de los **bebés**. El peso medio supera a 3.300 g con un valor p diminuto, pero la diferencia (unos 100 g) es pequeña clínicamente. La regla del 3 aproxima bien el límite exacto. Los tamaños de muestra coinciden con las fórmulas de 6.4: 143 por grupo para las medias (la fórmula con $z$ da 142; statsmodels usa la distribución $t$, que exige un paciente más) y 903 para las proporciones.
"""),
    quiz(6, 6, "Quiz Módulo 6", [
        Q("Si ninguno de 600 pacientes presentó un evento adverso, el límite superior aproximado del IC 95% es:", ["0%", "0,5%", "3%", "6%"], 1, "3/600 = 0,005."),
        Q("Un IC 95% de la diferencia de (−2; 18) mmHg, con DMCI de 10, indica un resultado:", ["Clínicamente relevante", "Trivial", "No concluyente", "De equivalencia"], 2, ""),
        Q("El intervalo de referencia de un laboratorio:", ["Se estrecha al aumentar n", "Describe dónde está el 95% de los individuos sanos", "Es el IC de la media", "Depende del valor p"], 1, ""),
        Q("En un ensayo de no inferioridad se concluye no inferioridad si:", ["p < 0,05", "El límite del IC de la diferencia no cruza el margen −Δ", "Las medias son iguales", "El IC incluye el cero"], 1, ""),
        Q("Para detectar una diferencia más pequeña con la misma potencia, el tamaño de muestra:", ["Disminuye", "Aumenta", "No cambia", "Se vuelve cero"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7 (Intermedio): Comparación de Grupos en Salud: Elegir la Prueba Correcta", [
    L(7, 1, "7.1 Cómo elegir la prueba estadística", "lectura", r"""
### Tres preguntas
1. **¿Qué tipo de desenlace?** Continuo, ordinal, binario, tiempo hasta un evento.
2. **¿Cuántos grupos?** Dos o más.
3. **¿Los grupos son independientes o relacionados?** Pacientes distintos, o el mismo paciente medido dos veces (antes y después, ojo derecho e izquierdo, pares emparejados).

### La tabla de decisión
| Desenlace | 2 grupos independientes | 2 grupos relacionados | 3 o más grupos independientes |
|---|---|---|---|
| Continuo, aproximadamente normal | t de Welch | t pareada | ANOVA (o ANOVA de Welch) |
| Continuo asimétrico u ordinal | Mann-Whitney | Wilcoxon de rangos con signo | Kruskal-Wallis |
| Binario | χ² o Fisher | McNemar | χ² de $k \times 2$ |
| Tiempo hasta el evento | Log-rank | — | Log-rank |

### Errores frecuentes en artículos clínicos
- Usar pruebas para grupos independientes con datos **pareados** (antes y después del mismo paciente): se pierde potencia y el resultado es incorrecto.
- Hacer muchas pruebas t en lugar de un ANOVA.
- Usar la prueba t con escalas ordinales cortas (de 1 a 5) y muestras pequeñas.
- Analizar los dos ojos o las dos rodillas de un paciente como si fueran pacientes distintos (se inflan $n$ y la significancia).
- Probar la normalidad con Shapiro-Wilk para decidir la prueba: con muestras grandes rechaza por desviaciones irrelevantes, y con pequeñas no tiene potencia. Mejor mirar la distribución y pensar en la naturaleza de la variable.

### Una advertencia sobre "no paramétrico"
Mann-Whitney no compara medianas a menos que las distribuciones tengan la misma forma: compara si los valores de un grupo tienden a ser mayores que los del otro. Si el interés es la diferencia de medianas, se reporta esa diferencia con su IC (por bootstrap o Hodges-Lehmann).
"""),
    L(7, 2, "7.2 Comparar mediciones continuas", "lectura", r"""
### Dos grupos independientes: t de Welch
$$t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{s_1^2/n_1 + s_2^2/n_2}}$$
Se reporta la **diferencia de medias con su IC**, no solo el valor p.

*Ejemplo:* hemoglobina glicada a los 6 meses en dos esquemas de educación en diabetes: 7,4% (DE 1,1; $n = 60$) frente a 7,9% (DE 1,3; $n = 58$). Diferencia −0,5 puntos; $\mathrm{SE} = \sqrt{1{,}21/60 + 1{,}69/58} = 0{,}222$; $t = -2{,}25$; IC 95% aproximado (−0,94; −0,06).

### Datos pareados: t pareada
Se trabaja con las diferencias de cada paciente. Es mucho más potente porque cada paciente es su propio control.

### Variables con distribución logarítmica
Muchos parámetros biológicos (carga viral, concentraciones de fármacos, triglicéridos, PSA) son **lognormales**. Se analiza el logaritmo y el resultado se reporta como **razón de medias geométricas**: "el tratamiento redujo la carga viral a la décima parte" es más natural que una diferencia aritmética.

### Medición basal y final: ANCOVA
En un ensayo con una medición antes y otra después del tratamiento, comparar solo las mediciones finales ignora la basal; comparar los **cambios** (final − basal) agrega ruido. Lo más eficiente es una regresión de la medición final sobre el grupo **ajustando por la basal** (ANCOVA; Vickers y Altman, 2001).

### Tres o más grupos
ANOVA de un factor, seguido de comparaciones con Tukey o con Dunnett (cada tratamiento contra el control). Con medidas repetidas en el tiempo (presión a los 0, 3, 6 y 12 meses) se usan **modelos mixtos** (Módulo 16).
"""),
    L(7, 3, "7.3 Escalas ordinales y pruebas no paramétricas en clínica", "lectura", r"""
### Las escalas ordinales son omnipresentes en salud
Apgar, Glasgow, escala de Rankin modificada, NYHA, estadio TNM, escalas Likert de satisfacción, escalas de dolor. Sus números son **rangos**, no cantidades: pasar de Rankin 5 a 4 no equivale a pasar de 1 a 0.

### Opciones de análisis
| Situación | Prueba |
|---|---|
| Dos grupos independientes | Mann-Whitney |
| El mismo paciente en dos momentos | Wilcoxon de rangos con signo |
| Tres o más grupos | Kruskal-Wallis, luego Dunn con corrección |
| Tendencia a lo largo de categorías ordenadas | Jonckheere-Terpstra |
| Asociación entre dos ordinales | Correlación de Spearman o tau de Kendall |
| Modelar con covariables | Regresión logística ordinal (odds proporcionales) |

### Ejemplo: Apgar al minuto y a los 5 minutos
Es el mismo recién nacido medido dos veces: datos **pareados**. La prueba adecuada es Wilcoxon de rangos con signo; una t para muestras independientes sería doblemente incorrecta (por ser ordinal y por ignorar el pareamiento).

### El tamaño del efecto en pruebas no paramétricas
- **Probabilidad de superioridad:** $P(X > Y)$, que se obtiene del estadístico de Mann-Whitney: $\hat{P} = U/(n_1 n_2)$. Un valor de 0,65 significa que un paciente del grupo A tiene 65% de probabilidad de tener un valor mayor que uno del grupo B.
- **Diferencia de medianas** con IC (Hodges-Lehmann o bootstrap).

### Empates
Las escalas cortas producen muchos empates (muchos recién nacidos con Apgar 9). Las pruebas de rangos los manejan con una corrección, pero con demasiados empates pierden potencia; en ese caso la regresión ordinal es una mejor opción.
"""),
    L(7, 4, "7.4 Comparar proporciones: χ², Fisher y McNemar", "lectura", r"""
### χ² de Pearson
Compara las frecuencias observadas con las esperadas bajo independencia en una tabla de contingencia (ver Estadística Aplicada, Módulo 13). Válida si todas las frecuencias **esperadas** son al menos 5.

### Prueba exacta de Fisher
Calcula la probabilidad exacta de la tabla con los totales fijos (distribución hipergeométrica). Se usa con muestras pequeñas o eventos raros: complicaciones poco frecuentes, efectos adversos, enfermedades raras. Con los computadores actuales se puede usar siempre en tablas 2 × 2.

### McNemar: proporciones pareadas
El mismo paciente evaluado dos veces (antes y después de una intervención educativa, o con dos pruebas diagnósticas). Solo importan los pacientes que **cambiaron**:
| | Después: sí | Después: no |
|---|---|---|
| **Antes: sí** | $a$ | $b$ |
| **Antes: no** | $c$ | $d$ |
$$\chi^2_{McNemar} = \frac{(b - c)^2}{b + c}$$
*Ejemplo:* de 150 pacientes, 30 pasaron de no adherente a adherente ($c$) y 10 de adherente a no adherente ($b$). $\chi^2 = 400/40 = 10$, $p = 0{,}0016$.

### Tendencia: Cochran-Armitage
Si la exposición tiene niveles ordenados (no fuma, fuma poco, fuma mucho), la prueba de tendencia evalúa si la proporción de enfermos **aumenta** con el nivel. Es más potente que la χ² general y aporta evidencia de **gradiente dosis-respuesta**, uno de los criterios de Bradford Hill.

### Reportar
Junto al valor p, la **diferencia de proporciones** o el **RR con su IC**. "El 12% frente al 8% (diferencia de 4 puntos; IC 95%: 0,5 a 7,5)" informa mucho más que "p = 0,03".
"""),
    L(7, 5, "7.5 Práctica: comparar grupos con datos de nacimientos", "practica", SETUP + r"""
### Enunciado
Con `bwght2`:
1. Compara el peso al nacer de hijos de madres fumadoras y no fumadoras: diferencia de medias con IC (Welch) y Mann-Whitney con la probabilidad de superioridad.
2. Compara el Apgar al minuto y a los 5 minutos del mismo recién nacido con Wilcoxon de rangos con signo.
3. Compara la proporción de bajo peso según tabaquismo con χ² y con Fisher. ¿Cuál es más adecuada?
4. Compara el peso al nacer entre tres grupos de controles prenatales (menos de 8, 8 a 12, más de 12) con Kruskal-Wallis.
5. **McNemar:** usa el ejemplo de adherencia de 7.4.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
from scipy import stats
from statsmodels.stats.contingency_tables import mcnemar

df = woo.data("bwght2").dropna(subset=["cigs"])
f = df.loc[df.cigs > 0, "bwght"]; nf = df.loc[df.cigs == 0, "bwght"]
w = stats.ttest_ind(f, nf, equal_var=False)
ic = w.confidence_interval()
print(f"Diferencia de medias (fumadora − no fumadora) = {f.mean() - nf.mean():.1f} g | IC 95% ({ic.low:.1f}; {ic.high:.1f}) | p = {w.pvalue:.2e}")
U = stats.mannwhitneyu(nf, f)
print(f"Mann-Whitney p = {U.pvalue:.2e} | P(peso no fumadora > peso fumadora) = {U.statistic / (len(nf) * len(f)):.3f}")

ap = woo.data("bwght2").dropna(subset=["omaps", "fmaps"])
print(f"\nApgar: mediana 1 min = {ap.omaps.median():.0f}, 5 min = {ap.fmaps.median():.0f} | mejoraron: {(ap.fmaps > ap.omaps).sum()} | empeoraron: {(ap.fmaps < ap.omaps).sum()}")
print("Wilcoxon de rangos con signo p =", f"{stats.wilcoxon(ap.fmaps, ap.omaps).pvalue:.2e}")

t = pd.crosstab(df.cigs > 0, df.lbw)
print("\nTabla tabaquismo × bajo peso:\n", t)
chi = stats.chi2_contingency(t, correction=False)
print(f"χ² p = {chi.pvalue:.4f} | mínima esperada = {chi.expected_freq.min():.2f} | Fisher p = {stats.fisher_exact(t).pvalue:.4f}")

g = woo.data("bwght2").dropna(subset=["npvis"])
g["controles"] = pd.cut(g.npvis, [-1, 7, 12, 99], labels=["<8", "8–12", ">12"])
print("\nMediana del peso por controles:", g.groupby("controles", observed=True)["bwght"].median().to_dict())
print("Kruskal-Wallis p =", f"{stats.kruskal(*[x['bwght'] for _, x in g.groupby('controles', observed=True)]).pvalue:.2e}")

r = mcnemar(np.array([[60, 10], [30, 50]]), exact=False, correction=False)
print(f"\nMcNemar: χ² = {r.statistic:.2f} | p = {r.pvalue:.4f}")
```

**Interpretación:** los bebés de madres fumadoras pesan en promedio unos 213 g menos, con un IC que excluye el cero; Mann-Whitney coincide y dice que un bebé de madre no fumadora tiene alrededor de 62% de probabilidad de pesar más que uno de madre fumadora. El Apgar sube del minuto a los 5 minutos en la mayoría de los recién nacidos (la prueba pareada lo confirma). En la tabla de bajo peso hay frecuencias esperadas menores que 5, así que la χ² no es confiable y la prueba de Fisher es la adecuada: la diferencia no es significativa, en buena parte porque hay muy pocos casos. El peso al nacer difiere según el número de controles prenatales, pero ese resultado no es causal: las embarazadas con complicaciones también tienen más controles, y los partos prematuros tienen menos porque el embarazo duró menos.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("Para comparar la presión arterial del mismo paciente antes y después de un tratamiento se usa:", ["t de Welch", "t pareada", "χ²", "Mann-Whitney"], 1, ""),
        Q("Para comparar la escala de Rankin (ordinal) entre dos grupos independientes conviene:", ["t de Student", "Mann-Whitney", "McNemar", "Correlación de Pearson"], 1, ""),
        Q("En una tabla 2 × 2 con una frecuencia esperada de 2, se recomienda:", ["χ² sin corrección", "Prueba exacta de Fisher", "t de Student", "ANOVA"], 1, ""),
        Q("En la prueba de McNemar solo cuentan:", ["Todos los pacientes", "Los pacientes que cambiaron de categoría", "Los que no cambiaron", "Los controles"], 1, ""),
        Q("Para una medición final con medición basal, el análisis más eficiente es:", ["Comparar solo los valores finales", "Comparar los cambios", "ANCOVA ajustando por la basal", "χ²"], 2, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8 (Intermedio): Confusión, Paradoja de Simpson y Análisis Estratificado", [
    L(8, 1, "8.1 ¿Qué es un factor de confusión?", "lectura", r"""
### Definición
Un **confusor** es una variable que distorsiona la asociación entre la exposición y el desenlace porque:
1. está asociado con la **exposición**,
2. es un factor de riesgo (o un marcador) del **desenlace**, independientemente de la exposición,
3. y **no** es un paso intermedio en el camino causal entre ambos.

### Ejemplo clásico
En una cohorte se observa que las personas que **toman café** tienen más infartos. Pero los bebedores de café **fuman** más, y el tabaco causa infarto. El tabaquismo confunde la asociación: al comparar fumadores con fumadores y no fumadores con no fumadores, la asociación del café con el infarto desaparece o se reduce mucho.

### Confusión frente a interacción
| | Confusión | Modificación de efecto (interacción) |
|---|---|---|
| Qué es | Una distorsión que hay que **eliminar** | Una característica real que hay que **describir** |
| Cómo se ve | La medida cruda difiere de las específicas por estrato, que son parecidas entre sí | Las medidas específicas por estrato son distintas entre sí |
| Qué se reporta | La medida ajustada | Las medidas por estrato |

*Ejemplo de modificación de efecto:* el asbesto multiplica por 5 el riesgo de cáncer de pulmón en no fumadores y por mucho más en fumadores. No hay un único "efecto del asbesto".

### Cómo se controla la confusión
| Etapa | Método |
|---|---|
| Diseño | Aleatorización, restricción (estudiar solo no fumadores), emparejamiento |
| Análisis | Estratificación (Mantel-Haenszel), regresión multivariable, puntaje de propensión |

Solo la **aleatorización** controla también los confusores **no medidos**. Los métodos de análisis solo ajustan por lo que se midió, y lo que se midió con error deja **confusión residual**.
"""),
    L(8, 2, "8.2 La paradoja de Simpson", "lectura", r"""
### Un ejemplo real: cálculos renales
Charig et al. (1986) compararon dos tratamientos para cálculos renales: cirugía abierta (A) y nefrolitotomía percutánea (B).
| | Tratamiento A | Tratamiento B |
|---|---|---|
| Cálculos pequeños | 81/87 (93%) | 234/270 (87%) |
| Cálculos grandes | 192/263 (73%) | 55/80 (69%) |
| **Total** | **273/350 (78%)** | **289/350 (83%)** |

**A es mejor en los cálculos pequeños y en los grandes, pero B parece mejor en el total.**

### ¿Qué pasó?
El tamaño del cálculo es un confusor:
- Los cálculos **grandes** tienen peor pronóstico con cualquier tratamiento.
- Los médicos daban el tratamiento A (más invasivo) sobre todo a los cálculos **grandes** (263 de 350 pacientes de A) y el B a los pequeños (270 de 350).

Al sumar, A carga con los casos difíciles y su tasa global baja. La comparación correcta es **dentro** de cada estrato.

### ¿Cuándo hay que estratificar y cuándo no?
La respuesta no está en los datos, sino en la **estructura causal**:
- Si la variable de estrato es una **causa común** de la exposición y del desenlace (el tamaño del cálculo influye en qué tratamiento se elige y en el resultado), hay que estratificar.
- Si la variable es una **consecuencia** de la exposición (un mediador), estratificar por ella **elimina parte del efecto** que se quiere medir.

Por eso es indispensable pensar en las relaciones causales antes de ajustar (8.4).

### La lección para leer artículos
Un resultado crudo puede invertirse al ajustar. Antes de creer una comparación entre hospitales, médicos o tratamientos, pregunte: ¿atendieron al mismo tipo de pacientes?
"""),
    L(8, 3, "8.3 El método de Mantel-Haenszel", "lectura", r"""
### Combinar estratos
Si el efecto es parecido en todos los estratos, se quiere un **único** estimador ajustado. No sirve promediar los OR de cada estrato sin más, ni sumar las tablas (eso devuelve la medida cruda y la confusión).

### El OR de Mantel-Haenszel (1959)
Para estratos $k$ con tablas $(a_k, b_k, c_k, d_k)$ y total $n_k$:
$$OR_{MH} = \frac{\sum_k a_k d_k / n_k}{\sum_k b_k c_k / n_k}$$
Es un promedio ponderado de los OR de cada estrato que da más peso a los estratos con más información. Funciona bien incluso con estratos pequeños, donde los OR individuales son inestables. Existe la versión equivalente para el RR y para las razones de tasas.

### Procedimiento
1. Calcular la medida **cruda**.
2. Calcular la medida en **cada estrato**.
3. Evaluar si las medidas de los estratos son **homogéneas** (prueba de **Breslow-Day** para el OR).
   - Si **no** son homogéneas: hay **modificación de efecto**; se reportan por estrato.
   - Si son homogéneas: se calcula el **OR de Mantel-Haenszel**.
4. Comparar el ajustado con el crudo: si difieren más de 10% (criterio práctico), la variable confunde.
5. Probar la asociación ajustada con la **prueba de Cochran-Mantel-Haenszel**.

### Limitaciones
- Con varios confusores a la vez, los estratos se multiplican y muchos quedan vacíos (con 4 variables de 3 categorías: 81 estratos). Ahí se usa **regresión** (Módulos 9 a 11), que es la generalización natural de este método.
- Las variables continuas hay que categorizarlas, y cada categoría ancha deja confusión residual.
"""),
    L(8, 4, "8.4 Diagramas causales (DAG): confusores, mediadores y colisionadores", "lectura", r"""
### Pensar antes de ajustar
Un **grafo acíclico dirigido** (DAG) dibuja con flechas las relaciones causales supuestas entre las variables (Pearl, 2009; Hernán y Robins, 2020). Sirve para decidir **qué ajustar y qué no**.

### Tres estructuras básicas
| Estructura | Diagrama | ¿Ajustar? | Por qué |
|---|---|---|---|
| **Confusor** | E ← C → D | **Sí** | Abre un camino no causal entre E y D |
| **Mediador** | E → M → D | **No** (si se quiere el efecto total) | Ajustarlo elimina parte del efecto real |
| **Colisionador** | E → K ← D | **No** | Ajustarlo **crea** una asociación falsa |

### El sesgo por colisionador
Ejemplo clásico: en pacientes **hospitalizados**, dos enfermedades independientes en la población parecen asociadas negativamente, porque tener cualquiera de las dos aumenta la probabilidad de ser hospitalizado (sesgo de Berkson, 1946). Seleccionar o ajustar por "estar hospitalizado" (el colisionador) fabrica la asociación.

### La paradoja del peso al nacer
Los hijos de madres fumadoras con **bajo peso al nacer** tienen **menor** mortalidad que los hijos de no fumadoras con bajo peso. ¿El tabaco protege? No: el bajo peso es un colisionador (lo causan el tabaco y otras condiciones graves, como malformaciones, que también aumentan la mortalidad). Entre los bebés de bajo peso, los de madres no fumadoras tienen más probabilidad de tener esas otras causas, mucho más letales (Hernández-Díaz, Schisterman y Hernán, 2006).

### Regla práctica
Ajustar por las variables que son **causas comunes** de la exposición y del desenlace (o marcadores de ellas), y **no** ajustar por variables que son consecuencia de la exposición. "Ajustar por todo lo disponible" puede introducir sesgos en lugar de quitarlos.
"""),
    L(8, 5, "8.5 Práctica: Mantel-Haenszel y la paradoja de Simpson", "practica", SETUP + r"""
### Enunciado
1. Con `china_smoking`, trata cada ciudad como un estrato: calcula el OR de Mantel-Haenszel con su IC, la prueba de homogeneidad de Breslow-Day y la prueba de Cochran-Mantel-Haenszel. Compara con el OR crudo.
2. Reproduce la paradoja de Simpson de los cálculos renales: tasas de éxito por tratamiento, crudas y por tamaño del cálculo, y el OR de Mantel-Haenszel de éxito de A frente a B.

```python
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.contingency_tables import StratifiedTable

d = sm.datasets.china_smoking.load_pandas().data
tablas = [np.array([[r.iloc[0], r.iloc[1]], [r.iloc[2], r.iloc[3]]]) for _, r in d.iterrows()]
st_ = StratifiedTable(tablas)
print(f"OR de Mantel-Haenszel = {st_.oddsratio_pooled:.3f} | IC 95%: {np.round(st_.oddsratio_pooled_confint(), 3)}")
print(f"Breslow-Day (homogeneidad): p = {st_.test_equal_odds().pvalue:.4f}")
print(f"Cochran-Mantel-Haenszel (asociación): χ² = {st_.test_null_odds().statistic:.2f} | p < 0,001")
total = sum(tablas)
print(f"OR crudo = {total[0, 0] * total[1, 1] / (total[0, 1] * total[1, 0]):.3f}")

calculos = {"Pequeños": np.array([[81, 87 - 81], [234, 270 - 234]]),
            "Grandes": np.array([[192, 263 - 192], [55, 80 - 55]])}
print("\nÉxito por tratamiento (filas: A, B):")
for k, t in calculos.items():
    print(f"  {k}: A = {t[0, 0] / t[0].sum():.3f} | B = {t[1, 0] / t[1].sum():.3f}")
tot = sum(calculos.values())
print(f"  Total: A = {tot[0, 0] / tot[0].sum():.3f} | B = {tot[1, 0] / tot[1].sum():.3f}")
sc = StratifiedTable(list(calculos.values()))
print(f"OR crudo de éxito A/B = {tot[0, 0] * tot[1, 1] / (tot[0, 1] * tot[1, 0]):.3f} | OR de Mantel-Haenszel = {sc.oddsratio_pooled:.3f}")
```

**Interpretación:** los OR de las ocho ciudades son homogéneos (Breslow-Day no rechaza), así que tiene sentido resumirlos con Mantel-Haenszel: fumar se asocia con algo más del doble de odds de cáncer de pulmón, con un IC estrecho. Aquí el OR ajustado casi coincide con el crudo: la ciudad **no** es un confusor importante de esta asociación. En los cálculos renales ocurre lo contrario: el OR crudo sugiere que A es peor (menor que 1) y, ajustado por el tamaño del cálculo, A resulta mejor (mayor que 1). La dirección de la conclusión depende de ajustar o no por el confusor correcto.
"""),
    quiz(8, 6, "Quiz Módulo 8", [
        Q("Una variable que está en el camino causal entre la exposición y el desenlace es un:", ["Confusor", "Mediador", "Colisionador", "Instrumento"], 1, ""),
        Q("Si los OR de cada estrato son muy distintos entre sí, hay:", ["Confusión", "Modificación de efecto", "Sesgo de selección", "Error aleatorio"], 1, ""),
        Q("El único método que controla también los confusores no medidos es:", ["Mantel-Haenszel", "La regresión", "La aleatorización", "El emparejamiento"], 2, ""),
        Q("Ajustar por un colisionador:", ["Elimina la confusión", "Puede crear una asociación falsa", "Es siempre necesario", "No cambia nada"], 1, ""),
        Q("Si el OR crudo es 2,5 y el ajustado por edad es 1,4:", ["La edad confunde la asociación", "Hay interacción", "La edad es un mediador siempre", "No hay asociación"], 0, ""),
    ]),
])

MODULES = [M6, M7, M8]
