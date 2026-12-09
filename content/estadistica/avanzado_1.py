"""Nivel avanzado (I): Módulos 12 a 14 (comparación de poblaciones, χ², ANOVA y regresión)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 12. INFERENCIA CON DOS POBLACIONES
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12 (Avanzado): Comparación de Dos Poblaciones", [
    L(12, 1, "12.1 Diferencia de medias con muestras independientes", "lectura", r"""
### Planteamiento
Dos grupos independientes (hombres y mujeres, tratamiento y control). Se prueba $H_0: \mu_1 - \mu_2 = 0$.

### Prueba t de Welch (recomendada)
$$t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\dfrac{s_1^2}{n_1} + \dfrac{s_2^2}{n_2}}}$$
con grados de libertad aproximados de Welch-Satterthwaite:
$$gl = \frac{\left(\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}\right)^2}{\frac{(s_1^2/n_1)^2}{n_1 - 1} + \frac{(s_2^2/n_2)^2}{n_2 - 1}}$$

### Prueba t con varianza combinada (clásica)
Supone $\sigma_1^2 = \sigma_2^2$ y usa
$$s_p^2 = \frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}, \qquad gl = n_1 + n_2 - 2$$
Si las varianzas son distintas y los tamaños desiguales, falla: el error tipo I real puede alejarse mucho del nominal. **Welch funciona bien en ambos casos**, por eso varios autores recomiendan usarla siempre (Delacre, Lakens y Leys, 2017). R la usa por defecto.

### Tamaño del efecto: d de Cohen
$$d = \frac{\bar{x}_1 - \bar{x}_2}{s_p}$$
Orientación (Cohen, 1988): 0,2 pequeño, 0,5 mediano, 0,8 grande. Permite comparar estudios con escalas distintas y es lo que alimenta los metaanálisis.

### Ejemplo
Puntaje de matemáticas en dos metodologías: grupo A ($n = 35$, $\bar{x} = 72{,}4$, $s = 9{,}1$), grupo B ($n = 30$, $\bar{x} = 66{,}9$, $s = 12{,}8$).
$$t = \frac{5{,}5}{\sqrt{9{,}1^2/35 + 12{,}8^2/30}} = \frac{5{,}5}{2{,}80} = 1{,}97, \quad gl \approx 51{,}3, \quad p = 0{,}055$$
La diferencia es de 5,5 puntos ($d \approx 0{,}50$), pero con estos tamaños de muestra no alcanza el 5%. Un estudio más grande es necesario antes de concluir.
"""),
    L(12, 2, "12.2 Muestras pareadas y comparación de proporciones", "lectura", r"""
### Muestras pareadas
Cuando cada observación de un grupo está **emparejada** con una del otro: el mismo paciente antes y después, gemelos, la misma tienda en dos meses. Se trabaja con las **diferencias** $d_i = x_{1i} - x_{2i}$:
$$t = \frac{\bar{d}}{s_d/\sqrt{n}} \sim t_{n-1}$$

### Por qué emparejar
Al restar, se elimina la variación **entre** unidades (cada persona es su propio control). Si las mediciones están correlacionadas positivamente,
$$\mathrm{Var}(\bar{d}) = \frac{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}{n}$$
es mucho menor que la de dos muestras independientes. Analizar datos pareados como independientes **desperdicia** esa ganancia y puede ocultar un efecto real.

*Ejemplo:* 10 empleados antes y después de una capacitación. Las diferencias en productividad tienen $\bar{d} = 3{,}1$ y $s_d = 2{,}88$: $t = 3{,}1/(2{,}88/\sqrt{10}) = 3{,}40$ con 9 g.l., $p = 0{,}008$.

### Diferencia de proporciones
$$z = \frac{\hat{p}_1 - \hat{p}_2}{\sqrt{\hat{p}(1-\hat{p})\left(\frac{1}{n_1} + \frac{1}{n_2}\right)}}, \qquad \hat{p} = \frac{x_1 + x_2}{n_1 + n_2}$$
Bajo $H_0$ las proporciones son iguales, así que se usa la proporción **combinada** $\hat{p}$.

*Prueba A/B:* la versión A de una página web convirtió 120 de 2.400 visitas (5,0%) y la B 156 de 2.400 (6,5%). $\hat{p} = 0{,}0575$; $z = \frac{0{,}015}{\sqrt{0{,}0575 \times 0{,}9425 \times 2/2.400}} = 2{,}23$, $p = 0{,}026$ (dos colas).

### Proporciones pareadas
Si la misma persona responde dos veces (antes y después de una campaña), se usa la prueba de **McNemar**, que solo mira a quienes **cambiaron** de respuesta.
"""),
    L(12, 3, "12.3 Comparación de varianzas", "lectura", r"""
### Prueba F
Con dos poblaciones **normales**:
$$F = \frac{s_1^2}{s_2^2} \sim F_{n_1 - 1,\ n_2 - 1} \text{ bajo } H_0: \sigma_1^2 = \sigma_2^2$$
Por convención se pone la varianza mayor en el numerador.

*Ejemplo:* dos proveedores de tornillos. Proveedor 1: $n = 21$, $s = 0{,}12$ mm; proveedor 2: $n = 16$, $s = 0{,}07$ mm. $F = 0{,}0144/0{,}0049 = 2{,}94$ con (20, 15) g.l.; $p$ (dos colas) $= 0{,}04$. El proveedor 2 es más consistente.

### El problema de la prueba F
Es **muy sensible a la no normalidad**: con colas pesadas rechaza demasiado aunque las varianzas sean iguales (Box, 1953). Por eso no se recomienda como paso previo para decidir qué prueba t usar.

### Alternativas robustas
- **Levene:** aplica un ANOVA a las desviaciones absolutas respecto a la media de cada grupo.
- **Brown-Forsythe:** igual, pero respecto a la **mediana**. Es la más robusta y la recomendada en general.
- **Fligner-Killeen:** no paramétrica, basada en rangos.

### Por qué importa comparar varianzas
- En **control de calidad**, la variabilidad es tan importante como la media: un proceso centrado pero muy disperso produce muchas piezas defectuosas.
- En **finanzas**, la varianza es riesgo.
- En **evaluación de políticas**, un programa puede no cambiar el promedio pero sí reducir la desigualdad.
"""),
    L(12, 4, "12.4 Pruebas no paramétricas", "lectura", r"""
### Cuándo usarlas
Cuando no es razonable suponer normalidad y $n$ es pequeño, cuando hay **atípicos** fuertes o cuando los datos son **ordinales** (escalas Likert, rankings). Trabajan con los **rangos** de los datos.

### Wilcoxon de rangos con signo (una muestra o pareadas)
Alternativa a la t pareada. Se ordenan las diferencias por valor absoluto, se asignan rangos y se suman los rangos de las diferencias positivas. Contrasta si la distribución de las diferencias está centrada en cero.

### Mann-Whitney (Wilcoxon de suma de rangos)
Alternativa a la t de dos muestras independientes. Se ordenan **todos** los datos juntos y se compara la suma de rangos de cada grupo. Contrasta $H_0: P(X > Y) = 0{,}5$: que una observación al azar de un grupo tenga la misma probabilidad de superar a una del otro. Solo es una prueba de **medianas** si las dos distribuciones tienen la misma forma.

### Kruskal-Wallis
Generaliza Mann-Whitney a tres o más grupos; es la alternativa al ANOVA de un factor.

### Eficiencia
Si los datos sí son normales, Mann-Whitney tiene una eficiencia relativa asintótica de $3/\pi \approx 0{,}955$ frente a la t: pierde muy poco. Si las colas son pesadas, puede ser **mucho más** potente. Por eso son una opción segura.

| Situación | Paramétrica | No paramétrica |
|---|---|---|
| Una muestra o pareadas | t de una muestra / pareada | Wilcoxon de rangos con signo |
| Dos muestras independientes | t de Welch | Mann-Whitney |
| Tres o más grupos | ANOVA | Kruskal-Wallis |
| Asociación | Pearson | Spearman, Kendall |
"""),
    L(12, 5, "12.5 Práctica: brecha salarial por sexo", "practica", SETUP + r"""
### Enunciado
Con `wage1`:
1. Compara el salario medio de hombres y mujeres con la t de Welch y con la t de varianza combinada. Calcula la d de Cohen.
2. Compara las varianzas con la prueba F y con Brown-Forsythe (Levene con mediana).
3. Aplica Mann-Whitney. ¿Cambia la conclusión?
4. Prueba A/B: A = 120 conversiones de 2.400; B = 156 de 2.400. Prueba si las tasas difieren.
5. Prueba pareada: productividad antes y después de una capacitación en 10 empleados.

```python
import numpy as np
import wooldridge as woo
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest

w = woo.data("wage1")
h = w.loc[w.female == 0, "wage"]; m = w.loc[w.female == 1, "wage"]
print(f"Hombres: n={len(h)}, media={h.mean():.3f}, DE={h.std():.3f} | Mujeres: n={len(m)}, media={m.mean():.3f}, DE={m.std():.3f}")
welch = stats.ttest_ind(h, m, equal_var=False)
clas = stats.ttest_ind(h, m, equal_var=True)
print("Welch: t =", round(welch.statistic, 3), "p =", f"{welch.pvalue:.2e}", "| clásica: t =", round(clas.statistic, 3))
sp = np.sqrt(((len(h)-1)*h.var() + (len(m)-1)*m.var()) / (len(h)+len(m)-2))
print("d de Cohen:", round((h.mean() - m.mean()) / sp, 3))

F = h.var() / m.var()
pF = 2 * stats.f.sf(F, len(h)-1, len(m)-1)
print("F =", round(F, 3), "| p =", f"{pF:.2e}", "| Brown-Forsythe p =", f"{stats.levene(h, m, center='median').pvalue:.2e}")
print("Mann-Whitney p =", f"{stats.mannwhitneyu(h, m).pvalue:.2e}")

z, p = proportions_ztest([156, 120], [2400, 2400])
print("A/B: z =", round(z, 3), "| p =", round(p, 4))

antes = np.array([52, 47, 60, 55, 49, 58, 61, 45, 50, 57])
despues = np.array([55, 49, 66, 54, 52, 63, 62, 52, 49, 63])
r = stats.ttest_rel(despues, antes)
print("Pareada: media de la diferencia =", (despues - antes).mean(), "| t =", round(r.statistic, 3), "| p =", round(r.pvalue, 4))
print("Si se analizara como independiente: p =", round(stats.ttest_ind(despues, antes).pvalue, 4))
```

**Interpretación:** los hombres de la muestra ganan en promedio unos 2,5 dólares más por hora (efecto grande, d ≈ 0,7), con un valor p diminuto. Las varianzas también difieren, lo que justifica Welch; con estos tamaños de muestra las dos t dan prácticamente lo mismo. Mann-Whitney confirma la conclusión sin suponer normalidad. Esto describe una brecha, **no** su causa: hombres y mujeres de la muestra difieren en educación, experiencia y ocupación (el Módulo 14 controla por algunas de esas variables). En el ejemplo de capacitación, la prueba pareada detecta el efecto, pero si se ignora el emparejamiento el valor p sube mucho y el efecto se pierde.
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("Para comparar dos grupos independientes cuyas varianzas pueden diferir, se recomienda:", ["t con varianza combinada", "t de Welch", "t pareada", "Prueba F"], 1, ""),
        Q("Medir la presión arterial de 20 pacientes antes y después de un tratamiento requiere:", ["t de Welch", "t pareada", "Mann-Whitney", "χ²"], 1, ""),
        Q("La prueba F para comparar varianzas es problemática porque:", ["Es muy sensible a la no normalidad", "Solo sirve para medias", "Exige muestras pareadas", "No tiene valor p"], 0, ""),
        Q("La alternativa no paramétrica a la t de dos muestras independientes es:", ["Wilcoxon de rangos con signo", "Mann-Whitney", "Kruskal-Wallis", "McNemar"], 1, ""),
        Q("Una d de Cohen de 0,8 se considera un efecto:", ["Despreciable", "Pequeño", "Mediano", "Grande"], 3, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 13. CHI-CUADRADO Y ANOVA
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13 (Avanzado): Pruebas Chi-cuadrado y Análisis de Varianza", [
    L(13, 1, "13.1 Prueba de bondad de ajuste", "lectura", r"""
### Pregunta
¿Se ajustan las frecuencias observadas de una variable categórica a una distribución teórica?

### Estadístico (Pearson, 1900)
$$\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i} \sim \chi^2_{k - 1 - m}$$
donde $O_i$ son las frecuencias observadas, $E_i = n\,p_i$ las esperadas bajo $H_0$ y $m$ el número de parámetros estimados con los datos.

### Ejemplo: ¿el dado está cargado?
Se lanza 120 veces:
| Cara | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $O_i$ | 14 | 22 | 18 | 16 | 31 | 19 |
| $E_i$ | 20 | 20 | 20 | 20 | 20 | 20 |

$$\chi^2 = \frac{36 + 4 + 4 + 16 + 121 + 1}{20} = 9{,}1$$
Con 5 g.l., el valor crítico al 5% es 11,07 y $p = 0{,}105$. No hay evidencia suficiente de que el dado esté cargado, aunque el 5 aparece bastante.

### Condiciones
- Observaciones independientes.
- Frecuencias **esperadas** de al menos 5 en cada celda (Cochran, 1954). Si no, se agrupan categorías o se usa una prueba exacta.

### Usos
- Verificar si una muestra reproduce la composición conocida de la población (por sexo, región, estrato): una forma de evaluar la **representatividad** de una encuesta.
- Contrastar si unos conteos siguen una Poisson o una binomial (restando un g.l. por cada parámetro estimado).
- La **ley de Benford** para detectar fraude contable: el primer dígito de muchas cifras reales sigue $P(d) = \log_{10}(1 + 1/d)$.
"""),
    L(13, 2, "13.2 Prueba de independencia en tablas de contingencia", "lectura", r"""
### Pregunta
¿Están asociadas dos variables categóricas?

### Frecuencias esperadas bajo independencia
Si las variables son independientes, $P(A \cap B) = P(A)P(B)$, así que
$$E_{ij} = \frac{(\text{total fila } i)(\text{total columna } j)}{n}$$
$$\chi^2 = \sum_{i,j}\frac{(O_{ij} - E_{ij})^2}{E_{ij}} \sim \chi^2_{(r-1)(c-1)}$$

### Ejemplo (tabla del Módulo 5)
| | Fuma | No fuma | Total |
|---|---|---|---|
| Hombre | 180 (135) | 320 (365) | 500 |
| Mujer | 90 (135) | 410 (365) | 500 |
| Total | 270 | 730 | 1.000 |

Entre paréntesis las esperadas. $\chi^2 = \frac{45^2}{135} \times 2 + \frac{45^2}{365} \times 2 = 30 + 11{,}1 = 41{,}1$ con 1 g.l.: $p < 0{,}0001$. Hay asociación entre sexo y hábito de fumar.

### Medir la fuerza de la asociación
El $\chi^2$ crece con $n$, así que no mide la fuerza. Se usa la **V de Cramér**:
$$V = \sqrt{\frac{\chi^2}{n\,(\min(r, c) - 1)}}$$
Aquí $V = \sqrt{41{,}1/1.000} = 0{,}20$: asociación débil a moderada.

### Residuos
Los **residuos estandarizados ajustados** indican qué celdas generan la asociación: valores mayores que 2 en valor absoluto señalan celdas con más (o menos) casos de los esperados.

### Tablas pequeñas
Si alguna esperada es menor que 5 en una tabla 2×2, se usa la **prueba exacta de Fisher**. La corrección de continuidad de Yates es conservadora y hoy se usa menos.

### Homogeneidad
El mismo cálculo responde otra pregunta: si varias poblaciones muestreadas por separado tienen la **misma distribución** de una variable categórica (por ejemplo, la intención de voto en tres ciudades).
"""),
    L(13, 3, "13.3 ANOVA de un factor", "lectura", r"""
### Pregunta
¿Difieren las medias de $k \ge 3$ grupos? $H_0: \mu_1 = \mu_2 = \cdots = \mu_k$.

### ¿Por qué no hacer muchas pruebas t?
Con 5 grupos hay 10 comparaciones por pares; con $\alpha = 0{,}05$ en cada una, la probabilidad de al menos un falso positivo se acerca a 40%. El ANOVA (Fisher, 1925) hace **una sola prueba global**.

### Descomposición de la variabilidad
$$\underbrace{\sum_{i,j}(x_{ij} - \bar{x})^2}_{SC_{\text{total}}} = \underbrace{\sum_i n_i(\bar{x}_i - \bar{x})^2}_{SC_{\text{entre}}} + \underbrace{\sum_{i,j}(x_{ij} - \bar{x}_i)^2}_{SC_{\text{dentro}}}$$

### Tabla ANOVA
| Fuente | SC | g.l. | CM = SC/g.l. | F |
|---|---|---|---|---|
| Entre grupos | $SC_E$ | $k - 1$ | $CM_E$ | $CM_E/CM_D$ |
| Dentro de grupos | $SC_D$ | $N - k$ | $CM_D$ | |
| Total | $SC_T$ | $N - 1$ | | |

Si $H_0$ es cierta, $CM_E$ y $CM_D$ estiman la misma varianza y $F \approx 1$. Si las medias difieren, $CM_E$ crece y $F$ es grande.

### Tamaño del efecto
$$\eta^2 = \frac{SC_E}{SC_T}$$
Es la proporción de la variabilidad explicada por los grupos (análogo al $R^2$).

### Supuestos
1. **Independencia** (el más importante; lo garantiza el diseño).
2. **Normalidad** dentro de cada grupo (robusto con $n$ moderado).
3. **Varianzas iguales.** Si fallan, usar el **ANOVA de Welch**; si hay atípicos o datos ordinales, **Kruskal-Wallis**.

El ANOVA de un factor es un caso particular de la regresión con variables indicadoras (Módulo 14).
"""),
    L(13, 4, "13.4 Comparaciones múltiples y ANOVA de dos factores", "lectura", r"""
### Después de rechazar H₀
El ANOVA dice que **alguna** media difiere, no cuál. Las pruebas *post hoc* controlan el error en el conjunto de comparaciones:
- **Tukey (HSD):** todas las comparaciones por pares; es la opción estándar.
- **Bonferroni:** usa $\alpha/m$ en cada una de $m$ comparaciones; simple y conservadora.
- **Dunnett:** cada tratamiento contra un control.
- **Games-Howell:** cuando las varianzas son distintas.

### ANOVA de dos factores
Estudia dos factores a la vez, por ejemplo, tipo de fertilizante (A) y tipo de riego (B) sobre el rendimiento:
$$x_{ijk} = \mu + \alpha_i + \beta_j + (\alpha\beta)_{ij} + \varepsilon_{ijk}$$
Se prueban tres hipótesis: efecto principal de A, efecto principal de B y **interacción** A×B.

### La interacción
Hay interacción si el efecto de un factor **depende** del nivel del otro: el fertilizante 1 rinde más con riego por goteo, pero el 2 rinde más con aspersión. En el **gráfico de interacción** (medias de cada combinación unidas por líneas), las líneas paralelas indican ausencia de interacción; las que se cruzan o se separan, interacción.

**Si la interacción es significativa, los efectos principales no se interpretan solos:** decir "el fertilizante 1 es mejor" es engañoso si depende del riego.

### Diseños experimentales relacionados
- **Bloques completos al azar:** un factor de interés y un factor de bloqueo (lote, día, operario) para quitar ruido.
- **Medidas repetidas:** el mismo sujeto en varias condiciones (generaliza la t pareada).
- **Factoriales $2^k$:** muchos factores con dos niveles; muy usados en la industria para optimizar procesos (Box, Hunter y Hunter, 2005).
"""),
    L(13, 5, "13.5 Práctica: χ² y ANOVA", "practica", SETUP + r"""
### Enunciado
1. Bondad de ajuste: prueba si el dado (14, 22, 18, 16, 31, 19 en 120 lanzamientos) es equilibrado.
2. Independencia: con `bwght`, prueba si el bajo peso al nacer está asociado con que la madre fume. Calcula la V de Cramér y la prueba exacta de Fisher.
3. ANOVA: con `wage1`, crea la variable "nivel educativo" (menos de 12 años, 12 años, 13 a 15, 16 o más) y prueba si el salario medio difiere entre niveles. Calcula $\eta^2$, aplica Tukey y Kruskal-Wallis.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd

print(stats.chisquare([14, 22, 18, 16, 31, 19]))

b = woo.data("bwght")
tabla = pd.crosstab(b["cigs"] > 0, b["bwght"] * 28.35 < 2500)
chi2, p, gl, esperadas = stats.chi2_contingency(tabla, correction=False)
print(tabla, "\nχ² =", round(chi2, 3), "| gl =", gl, "| p =", round(p, 4))
print("Mínima esperada:", round(esperadas.min(), 2), "| V de Cramér:", round(np.sqrt(chi2 / tabla.values.sum()), 4))
print("Fisher exacta p =", round(stats.fisher_exact(tabla).pvalue, 4))

w = woo.data("wage1")
w["nivel"] = pd.cut(w["educ"], [-1, 11, 12, 15, 30], labels=["<12", "12", "13-15", "16+"])
print(w.groupby("nivel", observed=True)["wage"].agg(["count", "mean", "std"]).round(3))
modelo = smf.ols("wage ~ C(nivel)", data=w).fit()
tabla_anova = sm.stats.anova_lm(modelo)
print(tabla_anova.round(4))
print("η² =", round(tabla_anova["sum_sq"].iloc[0] / tabla_anova["sum_sq"].sum(), 4))
print(pairwise_tukeyhsd(w["wage"], w["nivel"].astype(str)))
grupos = [g["wage"] for _, g in w.groupby("nivel", observed=True)]
print("Kruskal-Wallis:", stats.kruskal(*grupos))
```

**Interpretación:** el dado no muestra evidencia suficiente de estar cargado. La asociación entre fumar y bajo peso es significativa al 5% pero débil según la V de Cramér; como hay pocos casos de bajo peso, la prueba exacta de Fisher es un buen respaldo. En el ANOVA, el nivel educativo explica cerca de una quinta parte de la variabilidad del salario; Tukey muestra qué pares de niveles difieren (todos, salvo 12 años frente a 13–15), y Kruskal-Wallis confirma el resultado sin suponer normalidad, importante porque el salario es asimétrico y las varianzas crecen con el nivel educativo.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("En una tabla de contingencia 3 × 4, la prueba de independencia tiene:", ["12 g.l.", "7 g.l.", "6 g.l.", "11 g.l."], 2, "(3 − 1)(4 − 1) = 6."),
        Q("La frecuencia esperada de una celda bajo independencia es:", ["El promedio de la tabla", "Total fila × total columna / n", "Fila + columna", "n / número de celdas"], 1, ""),
        Q("En el ANOVA, un estadístico F cercano a 1 sugiere que:", ["Las medias son muy distintas", "La variación entre grupos es similar a la de dentro de los grupos", "Hay interacción", "Los datos no son normales"], 1, ""),
        Q("Después de un ANOVA significativo con 5 grupos, para saber qué pares difieren se usa:", ["Otra ANOVA", "Tukey", "χ²", "Shapiro-Wilk"], 1, ""),
        Q("Si la interacción A × B es significativa:", ["Se ignora", "Los efectos principales no deben interpretarse por separado", "Se elimina el factor B", "El ANOVA es inválido"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14. REGRESIÓN Y CORRELACIÓN INFERENCIAL
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14 (Avanzado): Regresión Lineal e Inferencia", [
    L(14, 1, "14.1 El modelo de regresión lineal simple", "lectura", r"""
### Del ajuste descriptivo al modelo
En el Módulo 5 la recta de mínimos cuadrados describía los datos. Ahora se supone un **modelo poblacional**:
$$Y_i = \beta_0 + \beta_1 X_i + \varepsilon_i$$
- $\beta_0, \beta_1$: parámetros desconocidos.
- $\varepsilon_i$: error aleatorio, lo que $X$ no explica.

### Supuestos clásicos (LINE)
1. **L**inealidad: $E(Y \mid X) = \beta_0 + \beta_1 X$.
2. **I**ndependencia de los errores.
3. **N**ormalidad de los errores (necesaria para inferencia exacta con $n$ pequeño).
4. **E**qual variance (homocedasticidad): $\mathrm{Var}(\varepsilon_i) = \sigma^2$ constante.

### Estimadores de mínimos cuadrados
$$\hat{\beta}_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} \qquad \hat{\beta}_0 = \bar{y} - \hat{\beta}_1\bar{x}$$
Bajo los supuestos 1, 2 y 4, son los **mejores estimadores lineales insesgados** (teorema de Gauss-Markov).

### Varianza del error
$$\hat{\sigma}^2 = s_e^2 = \frac{\sum e_i^2}{n - 2} = \frac{SCE}{n - 2}$$
Se pierden dos grados de libertad porque se estimaron dos parámetros. $s_e$ es el **error estándar de la regresión**: el tamaño típico de un residuo.

### Descomposición y R²
$$SCT = SCR + SCE, \qquad R^2 = \frac{SCR}{SCT} = 1 - \frac{SCE}{SCT}$$
En regresión simple, $R^2 = r^2$. Un $R^2$ bajo no invalida el modelo si el objetivo es estimar $\beta_1$; uno alto no garantiza causalidad ni buena especificación.
"""),
    L(14, 2, "14.2 Inferencia sobre los coeficientes y predicción", "lectura", r"""
### Error estándar de la pendiente
$$\mathrm{SE}(\hat{\beta}_1) = \frac{s_e}{\sqrt{\sum (x_i - \bar{x})^2}}$$
Es menor cuando hay menos ruido ($s_e$ pequeño), más datos y **más variación en $X$**.

### Prueba t
$$t = \frac{\hat{\beta}_1 - 0}{\mathrm{SE}(\hat{\beta}_1)} \sim t_{n-2}$$
$H_0: \beta_1 = 0$ (no hay relación lineal). En regresión simple es equivalente a probar $\rho = 0$:
$$t = \frac{r\sqrt{n - 2}}{\sqrt{1 - r^2}}$$

### Intervalo de confianza para la pendiente
$$\hat{\beta}_1 \pm t_{\alpha/2,\ n-2}\,\mathrm{SE}(\hat{\beta}_1)$$

### Dos intervalos distintos para un valor $x_0$
- **Intervalo de confianza para la media** $E(Y \mid x_0)$: ¿cuál es el salario **promedio** de las personas con 16 años de educación?
$$\hat{y}_0 \pm t\,s_e\sqrt{\frac{1}{n} + \frac{(x_0 - \bar{x})^2}{\sum (x_i - \bar{x})^2}}$$
- **Intervalo de predicción** para una observación nueva: ¿cuánto ganará **esta** persona?
$$\hat{y}_0 \pm t\,s_e\sqrt{1 + \frac{1}{n} + \frac{(x_0 - \bar{x})^2}{\sum (x_i - \bar{x})^2}}$$

El de predicción es **mucho más ancho** porque incluye la variabilidad individual (el "1" dentro de la raíz). Ambos se ensanchan al alejarse de $\bar{x}$: predecir lejos del centro de los datos es más incierto.

### Prueba F global
En regresión simple, $F = t^2$. En regresión múltiple, la F prueba si **todos** los coeficientes de pendiente son cero a la vez.
"""),
    L(14, 3, "14.3 Diagnóstico: residuos, atípicos e influencia", "lectura", r"""
### Los residuos hablan
Antes de creer las pruebas, hay que verificar los supuestos con los residuos $e_i = y_i - \hat{y}_i$.

| Gráfico | Qué buscar | Problema que revela |
|---|---|---|
| Residuos frente a valores ajustados | Nube sin patrón alrededor de cero | Curvatura (no linealidad), embudo (heterocedasticidad) |
| Q-Q de los residuos | Puntos sobre la recta | Colas pesadas, asimetría |
| Residuos frente al orden o al tiempo | Sin rachas | Autocorrelación |
| Escala-ubicación | Banda horizontal | Varianza no constante |

### Tres tipos de puntos problemáticos
- **Atípico:** residuo grande; $y$ inusual dado su $x$. Se detecta con residuos **estudentizados** mayores que 3 en valor absoluto.
- **Punto de palanca (leverage):** $x$ inusual. Su palanca $h_{ii}$ supera $2(k+1)/n$.
- **Punto influyente:** al eliminarlo, la recta cambia mucho. Se mide con la **distancia de Cook**; valores mayores que $4/n$ (o que 1) merecen revisión.

Un punto con mucha palanca y residuo grande es el más peligroso: puede **dominar** toda la regresión (el cuarteto de Anscombe, Módulo 5).

### Remedios
- **No linealidad:** transformar ($\log$, polinomios) o modelos no lineales.
- **Heterocedasticidad:** errores estándar robustos (White, 1980), transformar $Y$, o mínimos cuadrados ponderados.
- **No normalidad con $n$ grande:** el TCL protege la inferencia sobre los coeficientes; con $n$ pequeño, bootstrap.
- **Influencia:** reportar resultados con y sin el punto; usar regresión robusta (M-estimadores de Huber).
"""),
    L(14, 4, "14.4 Regresión múltiple y variables categóricas", "lectura", r"""
### El modelo
$$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \cdots + \beta_k X_k + \varepsilon$$
$\beta_j$ es el cambio esperado en $Y$ por unidad de $X_j$, **manteniendo constantes las demás variables**. Es la forma estadística de "comparar lo comparable".

### R² ajustado
El $R^2$ nunca baja al añadir variables, aunque sean irrelevantes. El ajustado penaliza el número de regresores:
$$\bar{R}^2 = 1 - \frac{SCE/(n - k - 1)}{SCT/(n - 1)}$$

### Variables categóricas
Una variable con $c$ categorías se incluye con $c - 1$ **variables indicadoras** (0/1); la categoría omitida es la **referencia**. Incluir las $c$ produce colinealidad perfecta (la trampa de las variables ficticias). El coeficiente de cada indicadora es la diferencia promedio respecto a la referencia, con las demás variables constantes.

### Multicolinealidad
Si los regresores están muy correlacionados entre sí, los coeficientes se estiman con poca precisión (errores estándar grandes) aunque el modelo prediga bien. Se diagnostica con el **factor de inflación de la varianza**:
$$VIF_j = \frac{1}{1 - R_j^2}$$
Un VIF mayor que 10 suele considerarse problemático.

### Sesgo por variable omitida
Si se omite una variable que afecta a $Y$ y está correlacionada con $X_1$, el coeficiente de $X_1$ absorbe parte de su efecto. Por eso la brecha salarial "bruta" por sexo cambia al controlar por educación y experiencia. El curso de **Econometría** del campus profundiza en este tema, en la inferencia causal y en las extensiones del modelo.

### Selección de variables
Elegir variables por su valor p ("paso a paso") produce modelos sobreajustados y valores p engañosos. Es preferible partir de la **teoría** del problema, y para predicción usar validación cruzada o regularización.
"""),
    L(14, 5, "14.5 Práctica: regresión con inferencia y diagnóstico", "practica", SETUP + r"""
### Enunciado
Con `wage1`:
1. Estima la regresión simple del salario sobre la educación. Reporta $\hat{\beta}_1$, su error estándar, $t$, el IC del 95% y $R^2$.
2. Para alguien con 16 años de educación, calcula el IC del 95% de la media y el intervalo de predicción.
3. Estima el modelo con $\log(\text{salario})$ y agrega experiencia, antigüedad (`tenure`) y sexo. ¿Cuánto cambia la brecha por sexo frente a la diferencia bruta?
4. Calcula los VIF y el número de observaciones con distancia de Cook mayor que $4/n$.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
import matplotlib.pyplot as plt

w = woo.data("wage1")
m1 = smf.ols("wage ~ educ", data=w).fit()
print(m1.summary().tables[1])
print("R² =", round(m1.rsquared, 4), "| IC 95% de educ:", m1.conf_int().loc["educ"].round(4).tolist())

pred = m1.get_prediction(pd.DataFrame({"educ": [16]})).summary_frame(alpha=0.05)
print(pred[["mean", "mean_ci_lower", "mean_ci_upper", "obs_ci_lower", "obs_ci_upper"]].round(3))

m0 = smf.ols("np.log(wage) ~ female", data=w).fit()
m2 = smf.ols("np.log(wage) ~ educ + exper + tenure + female", data=w).fit()
print(m2.summary().tables[1])
print("Brecha bruta (log):", round(m0.params["female"], 4), "| controlada:", round(m2.params["female"], 4))
print("Brecha controlada en %:", round(100 * (np.exp(m2.params["female"]) - 1), 2))

X = w[["educ", "exper", "tenure", "female"]].assign(const=1)
print("VIF:", {c: round(variance_inflation_factor(X.values, i), 2) for i, c in enumerate(X.columns) if c != "const"})
cook = m2.get_influence().cooks_distance[0]
print("Observaciones con Cook > 4/n:", int((cook > 4 / len(w)).sum()))

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
ax[0].scatter(m1.fittedvalues, m1.resid, alpha=0.4); ax[0].axhline(0, color="red")
ax[0].set_title("Salario en niveles: embudo"); ax[0].set_xlabel("Ajustados")
ax[1].scatter(m2.fittedvalues, m2.resid, alpha=0.4, color="tab:green"); ax[1].axhline(0, color="red")
ax[1].set_title("log(salario): más homogéneo"); ax[1].set_xlabel("Ajustados")
plt.show()
```

**Interpretación:** cada año de educación se asocia con unos 54 centavos más por hora, con un intervalo estrecho. El intervalo de predicción para una persona con 16 años de educación es muchísimo más ancho que el de la media: predecir a un individuo es mucho más incierto que estimar un promedio. Al controlar por educación, experiencia y antigüedad, la brecha por sexo se reduce algo pero sigue siendo grande (cerca de 26% menos para las mujeres con las mismas características observadas). Los VIF son bajos y el gráfico de residuos muestra por qué conviene usar el logaritmo: en niveles los residuos forman un embudo.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("En regresión simple con n = 30, la prueba t de la pendiente tiene:", ["30 g.l.", "29 g.l.", "28 g.l.", "1 g.l."], 2, ""),
        Q("El intervalo de predicción para un individuo, comparado con el IC para la media en el mismo x₀, es:", ["Más angosto", "Igual", "Más ancho", "No comparable"], 2, ""),
        Q("Un gráfico de residuos contra ajustados con forma de embudo indica:", ["No linealidad", "Heterocedasticidad", "Normalidad", "Multicolinealidad"], 1, ""),
        Q("Para incluir una variable con 4 categorías en la regresión se usan:", ["4 indicadoras", "3 indicadoras", "1 variable codificada 1–4", "2 indicadoras"], 1, ""),
        Q("Un VIF de 15 sugiere:", ["Heterocedasticidad", "Multicolinealidad fuerte", "Un atípico", "Buen ajuste"], 1, ""),
    ]),
])

MODULES = [M12, M13, M14]
