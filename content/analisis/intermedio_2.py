"""Nivel intermedio (II): Módulos 9 a 11 (análisis exploratorio, fechas y series de tiempo, gráficas para analizar)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 9
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9 (Intermedio): Análisis Exploratorio de Datos", [
    L(9, 1, "9.1 Qué es el análisis exploratorio", "lectura", r"""
### La propuesta de Tukey
John Tukey (1977, *Exploratory Data Analysis*) distinguió dos actitudes frente a los datos:
- **Confirmatoria:** probar una hipótesis definida de antemano.
- **Exploratoria:** mirar los datos con mente abierta para descubrir patrones, anomalías y preguntas nuevas.

El análisis exploratorio (EDA) no busca demostrar nada: busca **entender**. Es la fase en la que se descubre que una variable tiene un error de unidades, que un grupo se comporta distinto o que la pregunta original estaba mal planteada.

### Una secuencia práctica
1. **Estructura:** filas, columnas, tipos, granularidad (¿una fila es una venta, un cliente, un día?).
2. **Calidad:** faltantes, duplicados, rangos imposibles (Módulo 5).
3. **Univariado:** cada variable por separado: distribución, centro, dispersión, atípicos.
4. **Bivariado:** relaciones entre pares de variables, especialmente con la variable de interés.
5. **Multivariado:** ¿la relación cambia según una tercera variable?
6. **Preguntas nuevas:** anotar hipótesis para confirmar después.

### La granularidad, primero
Muchos errores de análisis vienen de no saber qué representa cada fila. Si la tabla tiene una fila por **línea de pedido**, contar filas no es contar pedidos, y promediar el valor por fila no es el ticket medio por pedido. Escriba en una frase: "cada fila es…" antes de calcular nada.

### Explorar no es pescar
Con suficientes cruces, siempre aparece algún patrón "interesante" por azar. Lo que se encuentra explorando son **hipótesis**, no conclusiones: deben confirmarse con datos nuevos, con un experimento (Módulo 13) o, al menos, con un análisis que tenga en cuenta cuántas comparaciones se hicieron.
"""),
    L(9, 2, "9.2 Explorar una variable", "lectura", r"""
### Variables numéricas
| Aspecto | Medidas | Gráfica |
|---|---|---|
| Centro | Media, mediana | Histograma, densidad |
| Dispersión | Desviación estándar, rango intercuartílico | Diagrama de caja |
| Forma | Asimetría, colas, varias modas | Histograma |
| Atípicos | Valores fuera de $Q_1 - 1{,}5\,RIC$ y $Q_3 + 1{,}5\,RIC$ | Diagrama de caja |

### Media frente a mediana
Si la media es mucho mayor que la mediana, la distribución tiene una cola a la derecha (salarios, ventas por cliente, precios de vivienda). En ese caso la mediana describe mejor al "cliente típico", y la media sirve para totales (media × número de clientes = ventas totales).

### Escala logarítmica
Variables positivas muy asimétricas (ingresos, población de municipios, valor de compras) se ven mejor en escala logarítmica: los multiplicativos se vuelven aditivos y la forma suele parecerse a una campana.

### Varias modas
Un histograma con dos picos suele indicar **dos grupos mezclados**: clientes hogar y empresa, días laborales y fines de semana. Es una pista para separar el análisis.

### Variables categóricas
- Frecuencias absolutas y relativas (`value_counts(normalize=True)`).
- Categorías raras: ¿errores de escritura o grupos reales pequeños? (agruparlas en "Otros" para graficar).
- Orden: las categorías ordinales (bajo, medio, alto) se ordenan por su lógica, no alfabéticamente.

### El histograma depende de los intervalos
Con pocos intervalos se esconden patrones; con muchos aparece ruido. Pruebe varios anchos antes de concluir.
"""),
    L(9, 3, "9.3 Relaciones entre variables", "lectura", r"""
### Según el tipo de variables
| Variables | Resumen | Gráfica |
|---|---|---|
| Numérica y numérica | Correlación | Dispersión |
| Numérica y categórica | Estadísticas por grupo | Cajas por grupo, barras de medias con su dispersión |
| Categórica y categórica | Tabla de contingencia con porcentajes | Barras apiladas al 100% |

### Correlación
- **Pearson** mide la relación **lineal**; es sensible a los atípicos.
- **Spearman** usa rangos y mide relaciones **monótonas**; es robusta a atípicos.
- Va de −1 a 1. Un valor cercano a 0 no significa "no hay relación": puede haber una relación curva.

`df.corr(numeric_only=True)` da la matriz de correlaciones; ordenarla por la correlación con la variable de interés es un buen punto de partida.

### El cuarteto de Anscombe
Francis Anscombe (1973) construyó cuatro conjuntos de datos con **la misma media, la misma varianza, la misma correlación (0,82) y la misma recta de regresión**, pero formas completamente distintas: una relación lineal con ruido, una curva perfecta, una recta perfecta con un atípico y un grupo vertical con un solo punto alejado. La lección: **siempre grafique**. Las estadísticas resumen, pero también esconden.

### Correlación no es causalidad
Las ventas de helado y los ahogamientos están correlacionados (ambos suben con el calor). Una correlación puede deberse a:
1. Que X cause Y.
2. Que Y cause X.
3. Una tercera variable que cause ambas (confusión).
4. El azar (con muchas variables, siempre aparece alguna correlación alta).
5. La forma en que se seleccionaron los datos.

El análisis exploratorio encuentra asociaciones; afirmar causas exige diseño (experimentos) o métodos específicos (econometría, inferencia causal).
"""),
    L(9, 4, "9.4 Una tercera variable y el informe exploratorio", "lectura", r"""
### Cuando aparece una tercera variable
Una relación entre dos variables puede cambiar, desaparecer o invertirse al separar por una tercera. Ejemplo clásico: en las admisiones de posgrado de Berkeley (1973), las mujeres parecían admitidas en menor proporción en total, pero dentro de casi cada departamento les iba igual o mejor: se postulaban más a los departamentos más competidos. Es la **paradoja de Simpson** (el curso de Bioestadística la estudia a fondo).

### Herramientas
- Gráficas por grupos (**paneles pequeños**, *small multiples*): la misma gráfica repetida para cada valor de la tercera variable.
- Tablas dinámicas con dos dimensiones.
- Colorear los puntos de una dispersión según el grupo.

### Perfilamiento automático
Herramientas como `ydata-profiling` o `sweetviz` generan en segundos un informe con todas las variables. Son útiles para un primer vistazo, pero no reemplazan el pensamiento: no saben qué pregunta se quiere responder ni qué valores son imposibles en el negocio.

### El informe exploratorio
Un buen informe exploratorio, aunque sea interno, incluye:
1. **Descripción de los datos:** fuente, periodo, granularidad, número de registros.
2. **Calidad:** problemas encontrados y cómo se manejaron.
3. **Hallazgos principales:** 3 a 5, cada uno con su gráfica y una frase que diga qué se ve.
4. **Hipótesis y preguntas abiertas:** lo que conviene confirmar.
5. **Próximos pasos.**

Una frase como "el precio de la vivienda aumenta con el área, unos X dólares por pie cuadrado, pero la relación es más débil en las casas grandes" vale más que diez gráficas sin comentario.
"""),
    L(9, 5, "9.5 Práctica: exploración de precios de vivienda", "practica", SETUP + r"""
### Enunciado
La base `hprice1` (Wooldridge) tiene 88 casas vendidas en Boston: precio (miles de dólares), área construida y del lote (pies cuadrados), habitaciones, estilo colonial y la valoración catastral.
1. Describe el precio: media, mediana, asimetría y atípicos con la regla de Tukey.
2. Calcula las correlaciones de Pearson y Spearman de todas las variables con el precio.
3. Compara el precio por número de habitaciones y por estilo.
4. Reproduce el cuarteto de Anscombe: mismas estadísticas, formas distintas.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
import matplotlib.pyplot as plt

df = woo.data("hprice1")[["price", "sqrft", "lotsize", "bdrms", "colonial", "assess"]]
p = df["price"]
q1, q3 = p.quantile([0.25, 0.75]); ric = q3 - q1
print(f"Casas: {len(df)} | precio medio {p.mean():.1f} | mediana {p.median():.1f} | asimetría {p.skew():.2f}")
print(f"Atípicos de Tukey (> {q3 + 1.5 * ric:.1f}): {(p > q3 + 1.5 * ric).sum()} casas")

corr = pd.DataFrame({"Pearson": df.corr()["price"], "Spearman": df.corr(method="spearman")["price"]}).drop("price").round(3)
print("\nCorrelación con el precio:\n", corr.sort_values("Pearson", ascending=False))

print("\nPrecio por habitaciones:\n", df.groupby("bdrms")["price"].agg(["count", "median", "mean"]).round(1))
print("\nPrecio por estilo (1 = colonial):\n", df.groupby("colonial")["price"].agg(["count", "median", "mean"]).round(1))
print(f"\nPrecio por pie cuadrado: mediana {(df['price'] * 1000 / df['sqrft']).median():.1f} dólares")

x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ans = {"I": (x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
       "II": (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
       "III": (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
       "IV": ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])}
print("\nCuarteto de Anscombe:")
fig, ax = plt.subplots(1, 4, figsize=(14, 3.2), sharey=True)
for a, (k, (xs, ys)) in zip(ax, ans.items()):
    xs, ys = np.array(xs), np.array(ys)
    b1, b0 = np.polyfit(xs, ys, 1)
    print(f"  {k:>3}: media x {xs.mean():.2f} | media y {ys.mean():.2f} | var y {ys.var(ddof=1):.2f} | r {np.corrcoef(xs, ys)[0, 1]:.3f} | recta y = {b0:.2f} + {b1:.3f}x")
    a.scatter(xs, ys); a.plot([3, 20], [b0 + b1 * 3, b0 + b1 * 20], color="red"); a.set_title(f"Conjunto {k}")
plt.tight_layout(); plt.show()
```

**Interpretación:** el precio medio (293.500 dólares) supera a la mediana (265.500) y la asimetría es positiva y alta (2,0): unas pocas casas muy caras, 6 de ellas atípicas según la regla de Tukey, jalan la media. La valoración catastral es la variable más correlacionada con el precio (0,91), seguida del área construida (0,79); el número de habitaciones pesa menos, porque en parte solo refleja el área. El tamaño del lote muestra una correlación de Spearman bastante mayor que la de Pearson (0,55 frente a 0,35): la relación es monótona pero no lineal, y algunos lotes enormes la deforman. El salto de precio aparece en las casas de 5 habitaciones; los grupos de 6 y 7 tienen una sola casa cada uno y no permiten concluir nada. Los cuatro conjuntos de Anscombe tienen las mismas medias, varianzas, correlación (0,82) y recta, pero las gráficas muestran formas completamente distintas.
"""),
    quiz(9, 6, "Quiz Módulo 9", [
        Q("El objetivo principal del análisis exploratorio es:", ["Probar hipótesis", "Entender los datos y generar preguntas", "Publicar resultados", "Predecir"], 1, ""),
        Q("Si la media es mucho mayor que la mediana, la distribución:", ["Es simétrica", "Tiene cola a la derecha", "Tiene cola a la izquierda", "Es uniforme"], 1, ""),
        Q("El cuarteto de Anscombe enseña que:", ["La correlación siempre basta", "Hay que graficar los datos", "La media es robusta", "Spearman es mejor"], 1, ""),
        Q("Para relaciones monótonas con atípicos conviene la correlación de:", ["Pearson", "Spearman", "Ninguna", "Covarianza"], 1, ""),
        Q("Un histograma con dos picos sugiere:", ["Un error de cálculo", "Dos grupos mezclados", "Normalidad", "Pocos datos"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10 (Intermedio): Fechas y Series de Tiempo", [
    L(10, 1, "10.1 Datos en el tiempo: índices de fecha y remuestreo", "lectura", r"""
### Una serie de tiempo
Una secuencia de observaciones ordenadas en el tiempo: ventas diarias, inflación mensual, número de visitas por hora. Su característica central es que **el orden importa**: el valor de hoy depende del de ayer.

### El índice de fechas
```
s = ventas.set_index("fecha")["valor"].sort_index()
s.loc["2025-03"]                  # todo marzo
s.loc["2025-03-01":"2025-03-15"]  # un rango
```

### Remuestreo (resample)
Cambiar la frecuencia de la serie:
```
diario = s.resample("D").sum()     # suma por día
mensual = s.resample("MS").sum()   # por mes (etiquetado al inicio del mes)
semanal = s.resample("W-MON").mean()
```
| Código | Frecuencia |
|---|---|
| `D` | Diaria |
| `W`, `W-MON` | Semanal (termina en domingo o en lunes) |
| `MS`, `ME` | Mensual, etiquetada al inicio o al final del mes |
| `QS`, `QE` | Trimestral |
| `YS`, `YE` | Anual |

### Días sin datos
Si un día no hubo ventas, no aparece en la tabla de transacciones. Al remuestrear con `sum()` aparece con 0, que es correcto; con `mean()` aparecería como faltante. En otras series (precios, temperaturas), un día sin dato no significa cero: se interpola o se arrastra el último valor (`ffill`).

### La agregación correcta
- Flujos (ventas, lluvias, visitas): se **suman**.
- Niveles (inventario, saldo, temperatura): se **promedian** o se toma el último valor.
- Tasas (inflación mensual): se **componen**, no se suman: $(1 + r_1)(1 + r_2)\cdots - 1$.
"""),
    L(10, 2, "10.2 Variaciones, rezagos y ventanas móviles", "lectura", r"""
### Rezagos (shift)
```
mensual.shift(1)     # el valor del mes anterior
mensual.shift(12)    # el del mismo mes del año anterior
```

### Variaciones
| Indicador | Fórmula | Uso |
|---|---|---|
| Variación mensual | `pct_change()` | Seguimiento de corto plazo |
| Variación anual | `pct_change(12)` | Compara con el mismo mes del año anterior; elimina la estacionalidad |
| Variación acumulada en el año | Suma del año hasta la fecha frente al mismo periodo del año anterior | Informes de gestión |
| Variación en puntos porcentuales | Diferencia simple entre dos porcentajes | Tasas (desempleo de 10% a 11% = +1 punto, no +10%) |

La variación mensual de una serie con estacionalidad engaña: que diciembre sea 60% mayor que noviembre no es una buena noticia, es diciembre.

### Ventanas móviles (rolling)
```
diario.rolling(7).mean()            # promedio móvil de 7 días
diario.rolling(7, center=True).mean()
diario.rolling(30).std()            # volatilidad
diario.expanding().mean()           # promedio acumulado desde el inicio
```
El promedio móvil de 7 días elimina el efecto del día de la semana, por eso se usa tanto en datos diarios (ventas, casos de una enfermedad, visitas a un sitio web).

### Índices con base 100
Para comparar series de distinto nivel:
```
indice = 100 * serie / serie.iloc[0]
```
Así, Bogotá (48 millones) y Cali (11 millones) se pueden comparar en crecimiento en una misma gráfica.

### Fuga de información
Al construir variables para un modelo predictivo, toda ventana debe usar **solo información pasada**. Un promedio móvil centrado usa días futuros: sirve para describir, no para predecir.
"""),
    L(10, 3, "10.3 Tendencia, estacionalidad y descomposición", "lectura", r"""
### Los componentes
Una serie se puede pensar como la combinación de:
- **Tendencia:** el movimiento de largo plazo.
- **Estacionalidad:** patrones que se repiten con periodo fijo (semana, año).
- **Ciclo:** fluctuaciones más largas y sin periodo fijo (ciclos económicos).
- **Residuo:** lo que queda.

### Aditiva o multiplicativa
- **Aditiva:** $Y = T + S + R$. La estacionalidad tiene el mismo tamaño absoluto todo el tiempo.
- **Multiplicativa:** $Y = T \times S \times R$. La estacionalidad crece con el nivel (diciembre es siempre 60% más que el promedio, sin importar cuánto crezca la empresa). Equivale a una descomposición aditiva del logaritmo.

### Descomposición clásica
`statsmodels.tsa.seasonal.seasonal_decompose(serie, model="additive", period=12)`:
1. Estima la tendencia con un promedio móvil centrado del tamaño del periodo.
2. Promedia la serie sin tendencia por posición del periodo (todos los eneros, todos los febreros) para obtener la estacionalidad.
3. El residuo es lo que sobra.

Métodos más robustos, como **STL** (Cleveland et al., 1990), permiten que la estacionalidad cambie lentamente y resisten mejor los atípicos.

### Desestacionalizar
Restar (o dividir por) el componente estacional permite ver si un mes fue realmente bueno. El DANE publica muchas series **desestacionalizadas** (por ejemplo, el desempleo y el PIB) justamente por eso.

### La curva de Keeling
La concentración de CO₂ medida en Mauna Loa (Hawái) desde 1958 es un ejemplo clásico: una tendencia creciente y una oscilación anual muy regular (la vegetación del hemisferio norte absorbe CO₂ en verano). La práctica de este módulo la descompone.
"""),
    L(10, 4, "10.4 Pronósticos de referencia y errores frecuentes", "lectura", r"""
### Empiece por los pronósticos ingenuos
Antes de cualquier modelo, calcule estos pronósticos de referencia (*baselines*):
| Método | Pronóstico |
|---|---|
| Ingenuo | El último valor observado |
| Ingenuo estacional | El valor del mismo periodo del año anterior |
| Promedio móvil | El promedio de los últimos $k$ periodos |
| Deriva | El último valor más la tendencia promedio |

Un modelo sofisticado que no supera al ingenuo estacional no agrega valor. En las competencias de pronóstico M de Makridakis, métodos simples y combinaciones han sido difíciles de superar durante décadas (Makridakis, Spiliotis y Assimakopoulos, 2018).

### Medir el error
- **MAE:** error absoluto medio, en las unidades de la serie.
- **MAPE:** error porcentual absoluto medio; fácil de comunicar, pero explota cuando hay valores cercanos a cero.
- Siempre se evalúa en un periodo **posterior** al usado para ajustar (validación temporal): nunca con una partición aleatoria, que mezcla futuro y pasado.

### Modelos más elaborados
Suavizamiento exponencial (Holt-Winters), ARIMA y SARIMA, modelos de regresión con variables de calendario, y métodos de aprendizaje automático. Son tema del curso de Econometría (series de tiempo) y de pronóstico; aquí basta saber que existen y que deben compararse con los de referencia.

### Errores frecuentes
1. Comparar meses de distinta duración o con distinto número de días hábiles y festivos.
2. Sumar tasas en lugar de componerlas.
3. No ajustar por inflación cuando se comparan valores de varios años (usar precios constantes con el IPC del DANE).
4. Leer la variación mensual de una serie estacional como si fuera tendencia.
5. Usar un promedio móvil centrado para "predecir".
6. Mezclar zonas horarias o fechas de registro con fechas del hecho.
"""),
    L(10, 5, "10.5 Práctica: CO₂ de Mauna Loa y ventas diarias", "practica", SETUP + r"""
### Enunciado
1. Con la serie semanal de CO₂ de Mauna Loa (statsmodels, 1958–2001): cuenta los faltantes, pásala a mensual, interpola y descompón en tendencia y estacionalidad.
2. Con las ventas de Tienda Caribe: construye la serie diaria, el promedio móvil de 7 días, la serie mensual y su variación, y compara diciembre con los otros meses.
3. Compara un pronóstico ingenuo con un promedio móvil para el último trimestre de CO₂.

```python
import statsmodels.api as sm
from statsmodels.tsa.seasonal import seasonal_decompose
import matplotlib.pyplot as plt
""" + TIENDA + r"""
co2 = sm.datasets.co2.load_pandas().data["co2"]
print(f"CO₂ semanal: {len(co2)} semanas, de {co2.index.min():%Y-%m-%d} a {co2.index.max():%Y-%m-%d} | faltantes: {co2.isna().sum()}")
m = co2.resample("MS").mean().interpolate()
print(f"Mensual: {len(m)} meses | primer año {m.iloc[:12].mean():.1f} ppm | último año {m.iloc[-12:].mean():.1f} ppm")
d = seasonal_decompose(m, model="additive", period=12)
est = d.seasonal.iloc[:12]
meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
print(f"Estacionalidad: máximo en {meses[est.idxmax().month - 1]} ({est.max():+.2f} ppm), mínimo en {meses[est.idxmin().month - 1]} ({est.min():+.2f} ppm)")
tend = d.trend.dropna()
print(f"Aumento de la tendencia por año: {(tend.iloc[-1] - tend.iloc[0]) / ((tend.index[-1] - tend.index[0]).days / 365.25):.2f} ppm")

prueba = m.iloc[-12:]
ingenuo = m.shift(12).iloc[-12:]
movil = m.rolling(12).mean().shift(1).iloc[-12:]
print(f"MAE del último año: ingenuo estacional {abs(prueba - ingenuo).mean():.2f} ppm | promedio móvil de 12 meses {abs(prueba - movil).mean():.2f} ppm")

v = ventas.merge(productos, on="producto_id")
v["valor"] = v["cantidad"] * v["precio"]
diario = v.set_index("fecha")["valor"].resample("D").sum()
mm7 = diario.rolling(7).mean()
mensual = diario.resample("MS").sum()
print(f"\nVentas diarias: {len(diario)} días | días sin ventas: {(diario == 0).sum()} | promedio {diario.mean():,.0f}")
print("Variación mensual (%):", (mensual.pct_change() * 100).round(1).dropna().tolist())
print(f"Diciembre frente al promedio de enero a noviembre: {mensual.iloc[-1] / mensual.iloc[:-1].mean() - 1:+.1%}")
print("Promedio por día de la semana:", diario.groupby(diario.index.dayofweek).mean().round(-3).tolist())

fig, ax = plt.subplots(3, 1, figsize=(11, 8))
ax[0].plot(m.index, m, lw=1); ax[0].plot(d.trend.index, d.trend, color="red"); ax[0].set_title("CO₂ en Mauna Loa (ppm) y su tendencia")
ax[1].plot(est.index.month, est.values, marker="o"); ax[1].set_title("Componente estacional del CO₂ por mes"); ax[1].axhline(0, color="gray")
ax[2].plot(diario.index, diario, lw=0.6, alpha=0.5, label="diario"); ax[2].plot(mm7.index, mm7, color="red", label="promedio móvil 7 días")
ax[2].set_title("Ventas diarias de Tienda Caribe"); ax[2].legend()
plt.tight_layout(); plt.show()
```

**Interpretación:** la serie de CO₂ tiene 59 semanas sin dato, que desaparecen al pasar a mensual e interpolar. La concentración subió de 315 a 371 ppm entre 1958 y 2001, unos 1,3 ppm por año de tendencia. La estacionalidad es muy regular: alcanza su máximo en mayo (casi +3 ppm) y su mínimo en octubre (−3 ppm), el ciclo de la vegetación del hemisferio norte. Para el último año, el pronóstico ingenuo estacional (el mismo mes del año anterior) se equivoca menos que el promedio móvil, porque este último no capta la estacionalidad. En Tienda Caribe hubo ventas todos los días; sábados y domingos venden más (unos 540.000 pesos frente a 410.000 a 470.000 entre semana). Las variaciones mensuales saltan con la estacionalidad: +41% en junio, −29% en julio y +58% en diciembre. Diciembre vende 59% más que el promedio de los otros meses, y por eso la variación mensual de diciembre no puede leerse como una mejora del negocio.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("Para pasar ventas diarias a mensuales se usa:", ["resample('MS').sum()", "resample('MS').mean()", "shift(30)", "rolling(30)"], 0, "Las ventas son un flujo: se suman."),
        Q("La variación frente al mismo mes del año anterior se calcula con:", ["pct_change(1)", "pct_change(12)", "diff()", "rolling(12)"], 1, ""),
        Q("El promedio móvil de 7 días en datos diarios sirve para:", ["Predecir el futuro", "Eliminar el efecto del día de la semana", "Sumar ventas", "Desestacionalizar el año"], 1, ""),
        Q("Si la estacionalidad crece con el nivel de la serie, el modelo es:", ["Aditivo", "Multiplicativo", "Lineal", "Ingenuo"], 1, ""),
        Q("Un pronóstico debe evaluarse con:", ["Una partición aleatoria", "Datos posteriores al periodo de ajuste", "Los mismos datos del ajuste", "El MAPE siempre"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11 (Intermedio): Gráficas para Analizar", [
    L(11, 1, "11.1 Elegir la gráfica según la pregunta", "lectura", r"""
### Exploratoria frente a explicativa
- Una gráfica **exploratoria** es para usted: rápida, muchas, para entender.
- Una gráfica **explicativa** es para otros: pocas, cuidadas, con un mensaje claro (el curso de Visualización de Datos profundiza en diseño y narrativa).

Este módulo se concentra en las primeras: cómo hacer en minutos las gráficas que revelan lo que hay en los datos.

### La pregunta decide la gráfica
| Pregunta | Gráfica |
|---|---|
| ¿Cómo se distribuye una variable? | Histograma, diagrama de caja, densidad |
| ¿Cómo se compara entre grupos? | Barras (para totales o conteos), cajas o puntos (para distribuciones) |
| ¿Cómo cambia en el tiempo? | Líneas |
| ¿Cómo se relacionan dos variables numéricas? | Dispersión |
| ¿Qué parte del total es cada grupo? | Barras ordenadas; barras apiladas al 100% para comparar composiciones |
| ¿Dónde ocurre? | Mapa |

### Barras ordenadas
Las barras se ordenan por su valor (salvo que la categoría tenga un orden natural, como meses o niveles educativos). Ordenar alfabéticamente obliga al lector a buscar.

### Las barras empiezan en cero
La longitud de la barra es el mensaje; si el eje empieza en otro valor, la comparación es engañosa. Las líneas y los puntos no necesitan empezar en cero, porque se lee la posición, no la longitud.

### ¿Y los gráficos circulares?
Las personas comparan longitudes mucho mejor que ángulos o áreas (Cleveland y McGill, 1984). Un circular con dos o tres porciones puede funcionar; con siete categorías, unas barras ordenadas siempre son más claras.
"""),
    L(11, 2, "11.2 matplotlib: figuras, ejes y la gráfica rápida de pandas", "lectura", r"""
### La anatomía
En matplotlib, una **figura** (`fig`) es el lienzo y cada **eje** (`ax`) es una gráfica dentro de ella. La forma recomendada de trabajar es la orientada a objetos:
```
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y)
ax.set_title("Ventas mensuales")
ax.set_xlabel("Mes"); ax.set_ylabel("Millones de pesos")
plt.show()
```

### Varias gráficas
```
fig, axs = plt.subplots(2, 3, figsize=(12, 6), sharey=True)
axs[0, 1].hist(datos)
```
`sharey=True` hace que todas compartan la escala vertical: imprescindible para comparar paneles.

### Gráficas desde pandas
pandas tiene atajos que llaman a matplotlib:
```
mensual.plot()                                    # línea
por_ciudad.sort_values().plot.barh()              # barras horizontales ordenadas
df["precio"].plot.hist(bins=30)
df.plot.scatter(x="area", y="precio", alpha=0.5)
df.boxplot(column="precio", by="habitaciones")
tabla.plot.bar(stacked=True)                      # tabla dinámica con barras apiladas
```
Para explorar, estos atajos son suficientes el 90% de las veces.

### Detalles que importan
- `alpha` (transparencia) en dispersiones con muchos puntos, para ver dónde se acumulan.
- Etiquetas de ejes **con unidades**.
- Formato de números grandes: `ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e6:.0f} M"))`.
- `plt.tight_layout()` para que los textos no se monten.

### Otras bibliotecas
**seaborn** simplifica gráficas estadísticas por grupos; **Altair** y **Plotly** producen gráficas interactivas (este campus usa Altair). La lógica es la misma: datos en formato largo, una columna para cada canal visual (eje x, eje y, color).
"""),
    L(11, 3, "11.3 Comparar grupos y paneles pequeños", "lectura", r"""
### Comparar distribuciones, no solo promedios
Dos tiendas con el mismo ticket promedio pueden tener clientes muy distintos. Para comparar grupos:
- **Diagramas de caja** lado a lado: mediana, cuartiles y atípicos de un vistazo.
- **Histogramas superpuestos** con transparencia (máximo dos o tres grupos).
- **Puntos con dispersión** (*strip plot*) cuando cada grupo tiene pocos datos.

### Paneles pequeños (small multiples)
Edward Tufte popularizó la idea: la misma gráfica, con la misma escala, repetida para cada grupo. Permite comparar formas sin el caos de diez líneas superpuestas.
```
fig, axs = plt.subplots(2, 3, figsize=(12, 6), sharex=True, sharey=True)
for ax, (ciudad, g) in zip(axs.flat, mensual_ciudad.groupby("ciudad")):
    ax.plot(g["mes"], g["ventas"]); ax.set_title(ciudad)
```

### Escala común o escala libre
- **Común** (`sharey=True`): para comparar niveles. Cali se ve pequeña frente a Bogotá, y eso es información.
- **Libre**: para comparar formas o tendencias, cuando los niveles son muy distintos. Hay que advertirlo en el título, porque el lector asume que la escala es la misma.

Alternativa: graficar índices con base 100 (Módulo 10) en una sola escala.

### Demasiadas categorías
Con 30 productos, una gráfica de barras ilegible no ayuda. Opciones: mostrar los 10 principales y agrupar el resto en "Otros", resaltar con color los que importan y dejar el resto en gris, o usar una tabla.
"""),
    L(11, 4, "11.4 Errores frecuentes en gráficas de análisis", "lectura", r"""
### Errores que distorsionan
| Error | Efecto | Solución |
|---|---|---|
| Barras con eje que no empieza en cero | Exagera las diferencias | Empezar en cero o usar puntos |
| Dos ejes verticales con escalas distintas | Sugiere relaciones arbitrarias (el cruce de las líneas depende de la escala elegida) | Dos paneles o índices base 100 |
| Áreas o volúmenes para cantidades | El lector percibe el área, no el lado: duplicar el lado cuadruplica el área | Barras |
| Gráficos 3D | Deforman las proporciones | 2D siempre |
| Promedios sin dispersión | Ocultan la variabilidad y el tamaño de los grupos | Cajas, puntos o intervalos |
| Valores acumulados presentados como si fueran del periodo | Siempre parece que todo crece | Indicar claramente "acumulado" |
| Ejes de tiempo irregulares | Intervalos desiguales parecen iguales | Usar fechas reales en el eje |

### Errores que confunden
- Colores sin significado (cada barra de un color distinto).
- Leyendas lejos de los datos: mejor etiquetar las líneas directamente.
- Títulos que describen la gráfica ("Ventas por mes") en lugar de decir el hallazgo ("Diciembre concentra 13% de las ventas del año").
- Demasiados decimales en las etiquetas.

### Color con sentido
- **Categórico:** colores distintos para grupos sin orden.
- **Secuencial:** de claro a oscuro para cantidades.
- **Divergente:** dos colores desde un punto medio (variaciones positivas y negativas).
- Alrededor de 1 de cada 12 hombres tiene alguna forma de daltonismo: evite depender solo del rojo frente al verde.

### Lista de verificación antes de compartir
¿El título dice el hallazgo?, ¿los ejes tienen unidades?, ¿las barras empiezan en cero?, ¿la escala es la misma en todos los paneles (o se advierte)?, ¿se indica la fuente y el periodo?
"""),
    L(11, 5, "11.5 Práctica: un panel de gráficas exploratorias", "practica", SETUP + r"""
### Enunciado
Con los datos de Tienda Caribe, construye un panel de 6 gráficas exploratorias:
1. Barras horizontales ordenadas de ventas por ciudad.
2. Histograma del gasto anual por cliente, en escala normal y logarítmica.
3. Cajas del valor por venta según canal.
4. Líneas de ventas mensuales por categoría.
5. Paneles pequeños: ventas mensuales por ciudad con escala común.
6. Bogotá y Cali en índice base 100, la alternativa correcta a una gráfica con dos ejes verticales.

```python
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
v["mes"] = v["fecha"].dt.month
millones = FuncFormatter(lambda x, _: f"{x / 1e6:.0f} M")

fig, ax = plt.subplots(2, 3, figsize=(15, 8))
por_ciudad = v.groupby("ciudad")["valor"].sum().sort_values()
ax[0, 0].barh(por_ciudad.index, por_ciudad.values, color="#2563eb"); ax[0, 0].xaxis.set_major_formatter(millones)
ax[0, 0].set_title("Bogotá y Barranquilla suman 55% de las ventas")
gasto = v.groupby("cliente_id")["valor"].sum()
ax[0, 1].hist(gasto, bins=40, color="#9ca3af"); ax[0, 1].set_title("Gasto anual por cliente: muy asimétrico")
ax[0, 2].hist(np.log10(gasto), bins=30, color="#0d9488"); ax[0, 2].set_title("El mismo gasto en escala log10")
ax[1, 0].boxplot([v.loc[v.canal == c, "valor"] for c in ["Tienda", "Web", "WhatsApp"]], showfliers=False)
ax[1, 0].set_xticks([1, 2, 3], ["Tienda", "Web", "WhatsApp"]); ax[1, 0].set_title("Valor por venta según canal (sin atípicos)")
v.pivot_table(index="mes", columns="categoria", values="valor", aggfunc="sum").plot(ax=ax[1, 1], marker=".")
ax[1, 1].yaxis.set_major_formatter(millones); ax[1, 1].set_title("Junio y diciembre suben en todas las categorías")
m = v.pivot_table(index="mes", columns="ciudad", values="valor", aggfunc="sum")
idx = 100 * m / m.iloc[0]
idx[["Bogotá", "Cali"]].plot(ax=ax[1, 2]); ax[1, 2].axhline(100, color="gray", lw=0.8)
ax[1, 2].set_title("Bogotá y Cali en índice (enero = 100)")
plt.tight_layout(); plt.show()

fig2, axs = plt.subplots(2, 3, figsize=(13, 6), sharex=True, sharey=True)
for a, ciudad in zip(axs.flat, por_ciudad.sort_values(ascending=False).index):
    a.plot(m.index, m[ciudad], color="#2563eb"); a.set_title(ciudad); a.yaxis.set_major_formatter(millones)
fig2.suptitle("Ventas mensuales por ciudad, con la misma escala"); plt.tight_layout(); plt.show()

print(f"Participación de Bogotá y Barranquilla: {por_ciudad[['Bogotá', 'Barranquilla']].sum() / por_ciudad.sum():.1%}")
print(f"Gasto por cliente: media {gasto.mean():,.0f} | mediana {gasto.median():,.0f} | máximo {gasto.max():,.0f}")
print("Mediana del valor por venta según canal:", v.groupby("canal")["valor"].median().to_dict())
print("Índice de diciembre (enero = 100):", idx.iloc[-1].round(0).to_dict())
```

**Interpretación:** Bogotá y Barranquilla concentran 55% de las ventas. El gasto anual por cliente es muy asimétrico: la mediana (223.000 pesos) es la mitad de la media (448.000), y el cliente más grande gasta 12,8 millones. En escala logarítmica la distribución se vuelve aproximadamente simétrica y se ve con claridad. El valor por venta es casi igual en los tres canales (medianas entre 20.800 y 22.000 pesos): los canales se diferencian en el volumen de ventas, no en el valor de cada una. Todas las categorías suben en junio y diciembre. Los paneles con escala común muestran la diferencia de tamaño entre ciudades, y los índices base 100 permiten comparar el crecimiento sin un segundo eje: en diciembre, Santa Marta vende más del doble que en enero (224), mientras que Cali crece menos (160).
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("Para mostrar cómo cambian las ventas mes a mes conviene:", ["Un gráfico circular", "Un gráfico de líneas", "Un histograma", "Un mapa"], 1, ""),
        Q("En un gráfico de barras, el eje vertical debe:", ["Empezar en el mínimo de los datos", "Empezar en cero", "Ser logarítmico", "No tener etiquetas"], 1, ""),
        Q("Los paneles pequeños con sharey=True sirven para:", ["Ahorrar espacio", "Comparar niveles entre grupos con la misma escala", "Ocultar diferencias", "Usar más colores"], 1, ""),
        Q("Un problema de las gráficas con dos ejes verticales es que:", ["No se pueden hacer en Python", "El cruce de las líneas depende de las escalas elegidas", "Usan muchos colores", "Son lentas"], 1, ""),
        Q("Un buen título de gráfica de análisis:", ["Describe los ejes", "Dice el hallazgo", "Es muy largo", "Repite la leyenda"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11]
