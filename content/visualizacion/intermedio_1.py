"""Nivel intermedio (I): Módulos 6 a 8 (distribuciones, relaciones, series de tiempo)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 6
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6 (Intermedio): Visualizar Distribuciones", [
    L(6, 1, "6.1 El histograma y el problema de los intervalos", "lectura", r"""
### Qué muestra
Un **histograma** divide el rango de una variable en intervalos (*bins*) y dibuja cuántas observaciones caen en cada uno. Responde: ¿dónde se concentran los datos?, ¿son simétricos o sesgados?, ¿hay uno o varios picos?, ¿hay valores extremos?

### El ancho del intervalo cambia la historia
Con intervalos muy anchos, se pierden detalles (dos picos se funden en uno); con intervalos muy angostos, aparece ruido que no significa nada. No hay un ancho "correcto", pero hay reglas de partida:
| Regla | Número de intervalos |
|---|---|
| **Sturges** | $k = 1 + \log_2 n$ (pensada para datos casi normales; subestima con $n$ grande) |
| **Freedman–Diaconis** | ancho $= 2 \cdot \text{RIC} \cdot n^{-1/3}$ (robusta a atípicos) |
| **Raíz cuadrada** | $k = \sqrt{n}$ |

En numpy y matplotlib, `bins="fd"` o `bins="sturges"` aplica estas reglas. Lo recomendable es probar varios anchos antes de concluir.

### Frecuencia o densidad
- **Frecuencia (conteo):** la altura es el número de casos.
- **Densidad:** el área total vale 1; permite comparar grupos de distinto tamaño y superponer una curva de densidad.

### Errores comunes
- Comparar histogramas de grupos con distinto número de casos usando conteos.
- Dejar espacios entre las barras (eso es un gráfico de barras de categorías, no un histograma).
- Usar escalas distintas en los paneles que se comparan.
"""),
    L(6, 2, "6.2 Densidad, caja y violín", "lectura", r"""
### Curva de densidad (KDE)
La **estimación de densidad por kernel** suaviza el histograma: coloca una pequeña "campana" sobre cada dato y las suma. Su parámetro clave es el **ancho de banda**: pequeño produce una curva ruidosa, grande la aplana demasiado. Es ideal para superponer dos o tres grupos, pero puede insinuar valores donde no hay datos (por ejemplo, salarios negativos).

### Diagrama de caja (boxplot)
Propuesto por John Tukey, resume la distribución en cinco números:
| Elemento | Representa |
|---|---|
| Línea central | Mediana |
| Caja | Del primer cuartil (Q1) al tercero (Q3): el 50% central |
| Bigotes | Hasta el dato más extremo dentro de 1,5 × RIC desde la caja |
| Puntos | Valores atípicos según esa regla |

Es compacto para comparar muchos grupos, pero **esconde la forma**: una distribución con dos picos y una unimodal pueden tener la misma caja.

### Violín
Combina caja y densidad: muestra la forma de la distribución en espejo. Útil con muchos datos; con pocos, la densidad puede engañar.

### Mostrar los datos
Con pocos datos (menos de 100 por grupo), lo más honesto es mostrar **todos los puntos**: un gráfico de puntos con desplazamiento aleatorio (*jitter*) o un *strip plot*, solo o encima de la caja. Weissgerber y colegas (2015) mostraron que las barras con error estándar, muy comunes en publicaciones, ocultan distribuciones muy distintas.
"""),
    L(6, 3, "6.3 Comparar distribuciones entre grupos", "lectura", r"""
### Las opciones
| Gráfico | Fortaleza | Cuidado |
|---|---|---|
| **Cajas lado a lado** | Muchos grupos en poco espacio | Esconde la forma |
| **Violines** | Forma y comparación | Con pocos datos inventa forma |
| **Histogramas en paneles** | Detalle de cada grupo | Ejes compartidos obligatorios |
| **Densidades superpuestas** | Dos o tres grupos, la comparación directa | Con más grupos se enreda |
| **Ridgeline (joyplot)** | Muchos grupos ordenados | Las curvas se tapan parcialmente |
| **ECDF** | Comparación precisa de todos los percentiles | Menos intuitiva para el público general |

### La función de distribución acumulada empírica (ECDF)
La **ECDF** muestra, para cada valor $x$, la proporción de datos menores o iguales a $x$. No requiere elegir intervalos ni ancho de banda, y permite leer directamente percentiles: "el 75% de las mujeres gana menos de X". Cuando la curva de un grupo está siempre a la derecha de la de otro, ese grupo tiene valores mayores en toda la distribución.

### Ordenar los grupos
Ordenar las cajas o los violines por la mediana, no alfabéticamente, facilita ver el patrón.

### Mostrar el tamaño de cada grupo
Una caja calculada con 5 personas y otra con 500 se ven igual de sólidas. Anotar el $n$ de cada grupo evita conclusiones sobre grupos muy pequeños.
"""),
    L(6, 4, "6.4 Escalas logarítmicas y datos sesgados", "lectura", r"""
### Cuándo usar logaritmos
Salarios, ingresos, precios de vivienda, población de ciudades y ventas por cliente suelen estar **sesgados a la derecha**: muchos valores pequeños y unos pocos muy grandes. En escala lineal, la mayoría de los datos queda aplastada contra el eje y los pocos grandes dominan el gráfico.

Con escala **logarítmica**:
- Distancias iguales representan **proporciones** iguales (de 1 a 10 ocupa lo mismo que de 10 a 100).
- Las distribuciones sesgadas se vuelven más simétricas y legibles.
- Un crecimiento exponencial se ve como una recta.

### En el código
```python
ax.set_xscale("log")                     # matplotlib
ax.hist(np.log(salarios), bins=30)       # o transformar los datos
scale_x_log10()                          # ggplot2
```

### Comunicarlo bien
- Las marcas del eje deben mostrar los valores originales (1.000, 10.000, 100.000), no los logaritmos.
- Hay que advertir al público no técnico que la escala es logarítmica: la impresión visual de "crecimiento lento" puede ser engañosa.
- No sirve con ceros o negativos (habría que usar $\log(1 + x)$ o una escala simétrica).

### La pregunta de fondo
La escala lineal responde "¿cuánto más en unidades?"; la logarítmica, "¿cuántas veces más?". La elección depende de cuál es la pregunta.
"""),
    L(6, 5, "6.5 Práctica: la distribución de los salarios", "practica", SETUP + r"""
### Enunciado
Con la base `wage1` de Wooldridge (526 trabajadores de Estados Unidos, 1976; salario por hora en dólares):
1. Dibuja el histograma del salario con 5, 20 y la regla de Freedman–Diaconis. ¿Cuántos intervalos sugiere esa regla?
2. Compara hombres y mujeres con cajas, ECDF y el histograma del logaritmo del salario.
3. ¿Cuál es la mediana de cada grupo? ¿Qué proporción de las mujeres gana menos que la mediana de los hombres?
4. Calcula la asimetría del salario y del logaritmo del salario.

En **R**: `ggplot(wage1, aes(wage, fill = factor(female))) + geom_density(alpha = .5)` y `stat_ecdf()`.

```python
import numpy as np
import wooldridge
import matplotlib.pyplot as plt
w = wooldridge.data("wage1")[["wage", "female", "educ"]]
w["sexo"] = np.where(w["female"] == 1, "Mujeres", "Hombres")
fd = np.histogram_bin_edges(w["wage"], bins="fd")
print(f"Freedman–Diaconis sugiere {len(fd) - 1} intervalos de {fd[1] - fd[0]:.2f} dólares")
med = w.groupby("sexo")["wage"].median()
print("Mediana por grupo:", med.round(2).to_dict(), "| n:", w["sexo"].value_counts().to_dict())
prop = (w.loc[w.sexo == "Mujeres", "wage"] < med["Hombres"]).mean()
print(f"Mujeres que ganan menos que la mediana de los hombres: {prop:.1%}")
print(f"Asimetría del salario: {w['wage'].skew():.2f} | del logaritmo: {np.log(w['wage']).skew():.2f}")

fig, ax = plt.subplots(2, 3, figsize=(15, 8))
for a, b, t in zip(ax[0], [5, 20, fd], ["5 intervalos", "20 intervalos", f"Freedman–Diaconis ({len(fd) - 1})"]):
    a.hist(w["wage"], bins=b, color="#2563eb", edgecolor="white"); a.set_title(t); a.set_xlabel("Dólares por hora")
ax[1, 0].boxplot([w.loc[w.sexo == g, "wage"] for g in ["Hombres", "Mujeres"]], tick_labels=["Hombres", "Mujeres"])
ax[1, 0].set_title("Cajas: mediana y atípicos")
for g, c in [("Hombres", "#1e3a8a"), ("Mujeres", "#f97316")]:
    x = np.sort(w.loc[w.sexo == g, "wage"]); ax[1, 1].step(x, np.arange(1, len(x) + 1) / len(x), color=c, label=g)
    ax[1, 2].hist(np.log(w.loc[w.sexo == g, "wage"]), bins=25, alpha=0.6, color=c, label=g, density=True)
ax[1, 1].set_title("ECDF: la curva de los hombres va a la derecha"); ax[1, 1].legend()
ax[1, 2].set_title("Logaritmo del salario: casi simétrico"); ax[1, 2].legend()
plt.tight_layout(); plt.show()
```

**Interpretación:** con 5 intervalos el histograma solo dice "la mayoría gana poco"; con 20 y con Freedman–Diaconis (28 intervalos de 0,87 dólares) aparece la forma real: una concentración entre 3 y 6 dólares y una cola larga hacia la derecha. La asimetría es de 2,01, y al pasar a logaritmos baja a 0,39: la distribución se vuelve casi simétrica y se comparan mejor los grupos. La mediana de los hombres es de 6,00 dólares por hora y la de las mujeres de 3,75. La ECDF lo muestra de forma más precisa: la curva de los hombres va a la derecha en casi todo el rango, y el 77,8% de las mujeres gana menos que la mediana de los hombres. Es una descripción de 1976 que no controla educación ni experiencia (eso se estudia en el curso de Econometría).
"""),
    quiz(6, 6, "Quiz Módulo 6", [
        Q("Si el histograma usa intervalos demasiado anchos:", ["Aparece ruido", "Se pueden perder detalles como dos picos", "Cambia la media", "Se vuelve 3D"], 1, ""),
        Q("En un diagrama de caja, la caja representa:", ["El rango completo", "El 50% central de los datos (Q1 a Q3)", "La media ± una desviación", "Los atípicos"], 1, ""),
        Q("Una desventaja del boxplot es que:", ["No muestra la mediana", "Esconde la forma (por ejemplo, dos picos)", "No sirve para grupos", "Requiere 3D"], 1, ""),
        Q("La ECDF permite leer directamente:", ["La moda", "Percentiles: qué proporción está por debajo de un valor", "El ancho de banda", "El número de intervalos"], 1, ""),
        Q("La escala logarítmica conviene cuando los datos están:", ["Centrados en cero", "Muy sesgados a la derecha", "Siempre negativos", "En categorías"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7 (Intermedio): Visualizar Relaciones", [
    L(7, 1, "7.1 El diagrama de dispersión", "lectura", r"""
### La herramienta básica
El **diagrama de dispersión** ubica cada observación por dos variables cuantitativas. Permite ver:
- **Dirección:** positiva, negativa o ninguna.
- **Forma:** lineal, curva, en escalones.
- **Fuerza:** qué tan cerca están los puntos de un patrón.
- **Atípicos** y **grupos** (clústeres).

### Convenciones
- La variable que "explica" (el área de una casa) va en el eje horizontal; la que se quiere explicar (el precio), en el vertical.
- Los ejes no tienen que empezar en cero: lo que importa son las posiciones relativas.
- Una tercera variable puede ir en el **color** (categórica) o en el **tamaño** (cantidad, como en el gráfico de burbujas).

### Correlación no es causalidad (y no es todo)
El coeficiente de correlación de Pearson resume la fuerza de la relación **lineal**. El cuarteto de Anscombe (Módulo 1) muestra por qué hay que graficar antes de calcular: la misma correlación puede venir de patrones muy distintos. Y una relación fuerte puede deberse a una tercera variable: en hprice1, las casas con más habitaciones valen más, en buena parte porque son más grandes.

### Gráfico de burbujas
El tamaño de la burbuja debe ser proporcional al **área**, no al radio: si el radio crece con el valor, una burbuja con el doble de valor se ve cuatro veces más grande. En matplotlib, el parámetro `s` de `scatter` ya es el área.
"""),
    L(7, 2, "7.2 Sobreploteo: cuando hay demasiados puntos", "lectura", r"""
### El problema
Con miles de puntos, la dispersión se convierte en una mancha: no se sabe si en una zona hay 10 o 1.000 observaciones superpuestas. Pasa también con variables discretas (años de educación, número de habitaciones), donde muchos puntos caen exactamente en el mismo lugar.

### Soluciones
| Técnica | Cómo | Cuándo |
|---|---|---|
| **Transparencia** | `alpha=0.2`: las zonas densas se ven más oscuras | Cientos a pocos miles de puntos |
| **Jitter** | Desplazamiento aleatorio pequeño | Variables discretas |
| **Puntos más pequeños** | `s=5` | Muchos datos |
| **Hexbin** | Hexágonos coloreados según el conteo: `ax.hexbin(x, y, gridsize=30)` | Miles o millones de puntos |
| **Densidad 2D** | Curvas de nivel de la densidad conjunta | Ver dónde se concentran los datos |
| **Muestra aleatoria** | Graficar un subconjunto | Exploración rápida con millones de filas |

### El jitter con honestidad
El desplazamiento debe ser menor que la distancia entre valores posibles (por ejemplo, ±0,3 años de educación) para que no se confundan las categorías. Es un recurso visual: las cifras se calculan con los datos originales.

### Agregar con una línea de tendencia
Sobre una nube densa, una línea de medias por grupo (por ejemplo, el salario promedio para cada año de educación) muestra el patrón que el ojo no logra extraer de la nube.
"""),
    L(7, 3, "7.3 Líneas de tendencia y suavizado", "lectura", r"""
### Recta de regresión
Ajustar una recta por mínimos cuadrados sobre la dispersión resume la relación lineal: $\hat y = a + b x$. En el gráfico conviene agregar la **banda de confianza** de la recta, que muestra la incertidumbre del ajuste (más ancha donde hay pocos datos).

### Suavizado local (LOESS)
Cuando la relación no es lineal, un suavizado **LOESS** (*locally estimated scatterplot smoothing*, Cleveland, 1979) ajusta regresiones en ventanas móviles y muestra la forma de la relación sin imponer una recta. Es el suavizado por defecto de `geom_smooth()` en ggplot2 para muestras pequeñas.

### Cuidados
- **Extrapolar** la recta fuera del rango de los datos no tiene respaldo.
- Una línea de tendencia sobre datos con **grupos** puede esconder relaciones opuestas dentro de cada grupo (la **paradoja de Simpson**): la relación general es positiva, pero dentro de cada grupo es negativa, o al revés. Colorear por grupo y ajustar una recta por grupo lo revela.
- El $R^2$ no se lee en el gráfico, pero la dispersión de los puntos alrededor de la recta lo sugiere.

### En el código
```python
b, a = np.polyfit(x, y, 1)                  # recta
import seaborn as sns
sns.regplot(data=df, x="sqrft", y="price")  # recta con banda de confianza
sns.lmplot(data=df, x="x", y="y", hue="grupo")  # una recta por grupo
```
"""),
    L(7, 4, "7.4 Muchas variables a la vez", "lectura", r"""
### Matriz de dispersión
Una **matriz de dispersión** (*pair plot*) muestra todas las combinaciones de dos variables en una cuadrícula, con histogramas en la diagonal. Con 4 o 5 variables es una forma rápida de explorar; con 15, se vuelve ilegible.

### Mapa de calor de correlaciones
Una matriz de correlaciones coloreada con una **paleta divergente centrada en cero** (azul positivo, rojo negativo, blanco cero) resume muchas variables. Reglas:
- Fijar la escala de $-1$ a $1$ para que el blanco signifique exactamente cero.
- Mostrar solo la mitad (es simétrica).
- Anotar los valores dentro de las celdas si son pocas variables.
- Ordenar las variables para agrupar las correlacionadas (por ejemplo, con agrupamiento jerárquico).

### Coordenadas paralelas
Cada variable es un eje vertical y cada observación una línea que los cruza. Sirve para ver perfiles y grupos con muchas variables, pero exige interacción (resaltar un grupo) para no volverse una maraña.

### Paneles condicionados
Graficar la relación entre dos variables **dentro de cada nivel** de una tercera (por ejemplo, precio contra área para casas de 2, 3 y 4 habitaciones) es muchas veces más claro que meter todo en un solo gráfico. Es la idea de los *small multiples* (Módulo 8).
"""),
    L(7, 5, "7.5 Práctica: precio y tamaño de las viviendas", "practica", SETUP + r"""
### Enunciado
Con la base `hprice1` de Wooldridge (88 viviendas; precio en miles de dólares):
1. Dispersión de precio contra área, con la recta de regresión y su ecuación.
2. Colorea por número de habitaciones y ajusta una recta por grupo (3 y 4 habitaciones).
3. Mapa de calor de correlaciones entre precio, área, habitaciones, tamaño del lote y evaluación catastral.
4. Con `wage1`, muestra el sobreploteo de educación contra salario y corrígelo con jitter y transparencia.

```python
import numpy as np
import wooldridge
import matplotlib.pyplot as plt
h = wooldridge.data("hprice1")[["price", "sqrft", "bdrms", "lotsize", "assess"]]
b, a = np.polyfit(h["sqrft"], h["price"], 1)
print(f"Recta: precio = {a:.2f} + {b:.4f} × área | r = {h['price'].corr(h['sqrft']):.3f}")
for k in (3, 4):
    g = h[h.bdrms == k]
    print(f"  {k} habitaciones (n = {len(g)}): pendiente {np.polyfit(g['sqrft'], g['price'], 1)[0]:.4f}")
corr = h.corr().round(2)
print("\nCorrelaciones con el precio:", corr["price"].drop("price").to_dict())
w = wooldridge.data("wage1")
puntos = w.groupby(["educ", "wage"]).size()
print(f"\nwage1: {len(w)} trabajadores en {len(puntos)} posiciones distintas; la posición más repetida tiene {puntos.max()} puntos")

rng = np.random.default_rng(1)
fig, ax = plt.subplots(2, 2, figsize=(13, 9))
ax[0, 0].scatter(h["sqrft"], h["price"], color="#2563eb"); xs = np.array([1000, 4000])
ax[0, 0].plot(xs, a + b * xs, color="#dc2626"); ax[0, 0].set_title(f"Precio = {a:.1f} + {b:.3f} × área"); ax[0, 0].set_xlabel("Área (pies²)"); ax[0, 0].set_ylabel("Precio (miles USD)")
for k, c in [(2, "#9ca3af"), (3, "#2563eb"), (4, "#f97316"), (5, "#16a34a"), (6, "#7c3aed"), (7, "#111827")]:
    g = h[h.bdrms == k]; ax[0, 1].scatter(g["sqrft"], g["price"], color=c, label=f"{k} hab.", s=30)
ax[0, 1].legend(fontsize=8); ax[0, 1].set_title("Color: número de habitaciones")
im = ax[1, 0].imshow(corr, cmap="RdBu", vmin=-1, vmax=1)
ax[1, 0].set_xticks(range(5), corr.columns, rotation=45); ax[1, 0].set_yticks(range(5), corr.columns)
for i in range(5):
    for j in range(5):
        ax[1, 0].text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=9)
ax[1, 0].set_title("Correlaciones (paleta divergente de -1 a 1)"); fig.colorbar(im, ax=ax[1, 0])
ax[1, 1].scatter(w["educ"] + rng.uniform(-0.3, 0.3, len(w)), w["wage"], alpha=0.3, s=12, color="#2563eb")
media = w.groupby("educ")["wage"].mean(); ax[1, 1].plot(media.index, media.values, color="#dc2626", lw=2)
ax[1, 1].set_title("wage1 con jitter y transparencia; línea: salario medio"); ax[1, 1].set_xlabel("Años de educación")
plt.tight_layout(); plt.show()
```

**Interpretación:** la recta $\text{precio} = 11{,}20 + 0{,}1402 \times \text{área}$ indica que cada pie cuadrado adicional se asocia con unos 140 dólares más, con una correlación de 0,788. Al separar por habitaciones, las pendientes cambian (0,079 para casas de 3 habitaciones y 0,117 para las de 4): el color revela que la relación no es igual en todos los grupos. En el mapa de calor, la evaluación catastral es la variable más correlacionada con el precio (0,91), seguida del área (0,79); el número de habitaciones (0,51) en buena parte refleja el tamaño. En wage1, los 526 trabajadores caen en solo 380 posiciones distintas y hay hasta 11 superpuestos en un mismo punto: el jitter y la transparencia los separan, y la línea del salario medio por año de educación muestra la tendencia que la nube sola no deja ver.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("En un gráfico de burbujas, el valor debe ser proporcional al:", ["Radio", "Área", "Diámetro", "Color"], 1, ""),
        Q("Para miles de puntos superpuestos conviene:", ["Puntos más grandes", "Transparencia o hexbin", "3D", "Colores al azar"], 1, ""),
        Q("La paradoja de Simpson ocurre cuando:", ["La correlación es cero", "La relación general se invierte dentro de los grupos", "Hay pocos datos", "Se usa escala log"], 1, ""),
        Q("Un mapa de calor de correlaciones debe usar una paleta:", ["Arcoíris", "Divergente centrada en cero", "Cualitativa", "Secuencial desde -1"], 1, ""),
        Q("El jitter consiste en:", ["Quitar atípicos", "Un desplazamiento aleatorio pequeño para separar puntos superpuestos", "Cambiar la escala", "Suavizar la curva"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8 (Intermedio): Visualizar el Tiempo", [
    L(8, 1, "8.1 Líneas, áreas y la proporción del gráfico", "lectura", r"""
### La línea: el gráfico del tiempo
El tiempo va en el eje horizontal, de izquierda a derecha, y una línea conecta los valores: la conexión sugiere continuidad (por eso no se usan líneas entre categorías sin orden). Las **columnas** son una alternativa con pocos periodos o cuando cada periodo es un total independiente (ventas de cada mes).

### El eje vertical
En los gráficos de líneas el eje **no tiene que empezar en cero**: lo que se lee es la pendiente, no la altura. Pero hay que elegir un rango que no exagere ni aplane las variaciones, y advertirlo si el cero no aparece. En las áreas y las columnas, sí debe empezar en cero, porque la altura es el dato.

### La proporción importa
Cleveland propuso "inclinar a 45 grados": elegir la relación de aspecto (ancho/alto) para que las pendientes promedio queden cerca de 45°, donde mejor se perciben los cambios. Un gráfico muy alto exagera las variaciones; uno muy ancho y bajo las aplana. La misma serie puede parecer una crisis o una calma según el tamaño del gráfico.

### Áreas apiladas
Muestran cómo se compone un total en el tiempo. Solo la serie de abajo y el total tienen línea base común; las intermedias son difíciles de leer. Con muchas series, es mejor paneles o líneas separadas.

### Muchas series
Más de 4 o 5 líneas superpuestas se vuelven un "espagueti". Opciones: resaltar una o dos y dejar el resto en gris, o pasar a *small multiples*.
"""),
    L(8, 2, "8.2 Tendencia, estacionalidad y ruido", "lectura", r"""
### Los componentes de una serie
Una serie de tiempo suele combinar:
| Componente | Ejemplo |
|---|---|
| **Tendencia** | El CO₂ atmosférico sube año tras año |
| **Estacionalidad** | Las ventas suben cada diciembre; el CO₂ baja cada verano boreal |
| **Ciclo** | Expansiones y recesiones de varios años |
| **Ruido** | Variación irregular |

### Visualizar cada componente
- **Media móvil:** suaviza el ruido y la estacionalidad. Una media móvil de 12 meses en datos mensuales elimina la estacionalidad anual y deja la tendencia.
- **Gráfico estacional:** una línea por año con los meses en el eje horizontal: muestra si el patrón se repite y si cambia de nivel.
- **Subseries por mes** (*cycle plot*): un mini-gráfico por mes con su evolución a lo largo de los años.
- **Descomposición:** separar la serie en tendencia, estacionalidad y residuo (`statsmodels.tsa.seasonal_decompose` o STL).

### El caso Mauna Loa
La curva de Keeling, registrada en el observatorio de Mauna Loa (Hawái) desde 1958, es una de las series científicas más conocidas: muestra la tendencia creciente del CO₂ con una oscilación anual por el ciclo de la vegetación del hemisferio norte. Es el ejemplo de la práctica.

### Cuidado con los periodos elegidos
Empezar o terminar una serie en un pico o en un valle cambia la impresión de la tendencia. Mostrar suficiente historia es parte de la honestidad del gráfico (Módulo 16).
"""),
    L(8, 3, "8.3 Small multiples y comparaciones en el tiempo", "lectura", r"""
### La idea de Tufte
Los **small multiples** (múltiplos pequeños) son una cuadrícula de gráficos pequeños con la misma escala y el mismo diseño, cada uno para un subconjunto de los datos (una ciudad, un producto, un país). Tufte los llamó una de las mejores soluciones de diseño: el ojo aprende a leer el primero y compara el resto sin esfuerzo.

### Reglas
- **Misma escala** en todos los paneles (`sharey=True`), salvo que se advierta explícitamente que se compara la forma y no el nivel.
- **Mismo orden** y diseño.
- **Ordenar los paneles** con sentido (por total, por región, alfabético como último recurso).
- Mostrar en gris, de fondo, las demás series en cada panel: así se ve cada una frente al conjunto.

### Índices base 100
Para comparar el crecimiento de series con niveles muy distintos (las ventas de Bogotá y de Cali), se dividen por su valor en un periodo base y se multiplican por 100. Todas parten de 100 y se compara el crecimiento relativo. Es la alternativa honesta al doble eje vertical.

### Comparar periodos
- **Slope chart:** dos momentos por categoría unidos por una línea (enero frente a diciembre).
- **Variación porcentual** frente al mismo periodo del año anterior, en barras con paleta divergente.
- **Gráfico de abanico** para pronósticos, con la incertidumbre creciente.
"""),
    L(8, 4, "8.4 Fechas en el código", "lectura", r"""
### pandas y las fechas
```python
df["fecha"] = pd.to_datetime(df["fecha"], dayfirst=True)   # día/mes/año
mensual = df.set_index("fecha")["valor"].resample("MS").sum()   # total por mes
movil = mensual.rolling(3).mean()                          # media móvil de 3 meses
indice = 100 * serie / serie.iloc[0]                       # base 100
```

### Ejes de fecha en matplotlib
```python
import matplotlib.dates as mdates
ax.plot(mensual.index, mensual.values)
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
```
Los nombres de los meses dependen de la configuración regional; para que salgan en español sin depender del servidor, se pueden poner las etiquetas manualmente.

### En R
```r
ggplot(df, aes(fecha, valor)) + geom_line() +
  scale_x_date(date_breaks = "2 months", date_labels = "%b %Y")
```

### En Power BI
Una **tabla calendario** marcada como tabla de fechas permite jerarquías (año > trimestre > mes) y funciones de inteligencia de tiempo. Sin ella, Power BI crea jerarquías automáticas que no siempre se comportan como se espera.

### Huecos y frecuencia
Si faltan periodos, la línea los une sin aviso. Es mejor reindexar la serie para que cada periodo exista (con cero o vacío según corresponda) y que la línea se corte donde no hay datos.
"""),
    L(8, 5, "8.5 Práctica: la curva de Keeling", "practica", SETUP + r"""
### Enunciado
Con la serie semanal de CO₂ de Mauna Loa incluida en statsmodels (`co2`, partes por millón, 1958–2001):
1. Agrégala a promedios mensuales y completa los meses faltantes por interpolación.
2. Grafica la serie con su media móvil de 12 meses.
3. Haz el gráfico estacional (una línea por década seleccionada) y calcula la amplitud media del ciclo anual.
4. ¿Cuánto subió el CO₂ entre el primer y el último año completos? Grafica la misma serie en un gráfico muy alto y en uno muy ancho.

```python
import matplotlib.pyplot as plt
import statsmodels.api as sm
co2 = sm.datasets.co2.load_pandas().data["co2"]
m = co2.resample("MS").mean().interpolate()
print(f"Meses: {len(m)} ({m.index[0]:%Y-%m} a {m.index[-1]:%Y-%m}) | faltantes rellenados: {int(co2.resample('MS').mean().isna().sum())}")
anual = m.groupby(m.index.year).mean()
completos = m.groupby(m.index.year).size()
anual = anual[completos == 12]
print(f"Promedio {anual.index[0]}: {anual.iloc[0]:.2f} ppm | {anual.index[-1]}: {anual.iloc[-1]:.2f} ppm | aumento: {anual.iloc[-1] - anual.iloc[0]:.2f} ppm ({anual.iloc[-1] / anual.iloc[0] - 1:.1%})")
mm = m.rolling(12, center=True).mean()
ciclo = (m - mm).groupby(m.index.month).mean()
print(f"Ciclo anual: máximo en el mes {ciclo.idxmax()} ({ciclo.max():+.2f} ppm), mínimo en el mes {ciclo.idxmin()} ({ciclo.min():+.2f} ppm); amplitud {ciclo.max() - ciclo.min():.2f} ppm")

fig = plt.figure(figsize=(14, 8))
a1 = fig.add_subplot(2, 2, (1, 2))
a1.plot(m.index, m.values, color="#9ca3af", lw=1, label="Promedio mensual")
a1.plot(mm.index, mm.values, color="#dc2626", lw=2, label="Media móvil de 12 meses")
a1.set_ylabel("CO₂ (ppm)"); a1.legend(); a1.set_title("La tendencia sube sin pausa; la oscilación es el ciclo anual de la vegetación", loc="left")
a2 = fig.add_subplot(2, 2, 3)
for anio, c in [(1960, "#93c5fd"), (1970, "#60a5fa"), (1980, "#2563eb"), (1990, "#1e40af"), (2000, "#172554")]:
    s = m[m.index.year == anio]; a2.plot(s.index.month, s.values, marker="o", color=c, label=str(anio))
a2.set_xticks(range(1, 13)); a2.legend(fontsize=8); a2.set_title("Gráfico estacional: mismo ciclo, nivel cada vez más alto")
a3 = fig.add_subplot(2, 2, 4)
a3.bar(ciclo.index, ciclo.values, color=["#2563eb" if v > 0 else "#f97316" for v in ciclo.values])
a3.set_xticks(range(1, 13)); a3.set_title("Desviación media de cada mes frente a la tendencia (ppm)")
plt.tight_layout(); plt.show()

fig, (b1, b2) = plt.subplots(1, 2, figsize=(13, 4), gridspec_kw={"width_ratios": [1, 4]})
b1.plot(anual.index, anual.values, color="#2563eb"); b1.set_title("Alto y angosto: alarma")
b2.plot(anual.index, anual.values, color="#2563eb"); b2.set_ylim(0, 400); b2.set_title("Ancho y desde cero: calma aparente")
plt.tight_layout(); plt.show()
```

**Interpretación:** la serie mensual tiene 526 meses, de marzo de 1958 a diciembre de 2001 (5 meses faltantes se completaron por interpolación). El promedio anual pasó de 316,00 ppm en 1959 a 370,85 en 2001: 54,85 ppm más, un 17,4%. La media móvil de 12 meses elimina la oscilación y deja ver una tendencia que sube sin pausa. El gráfico estacional muestra que el ciclo se repite cada año con la misma forma, pero cada década más arriba: el máximo llega en mayo (+2,98 ppm sobre la tendencia) y el mínimo en octubre (−3,09 ppm), una amplitud de 6,07 ppm que corresponde al crecimiento de la vegetación del hemisferio norte. La última figura muestra la misma serie en dos proporciones: alto y angosto parece una alarma; ancho y con el eje desde cero parece calma. Ninguno miente en los datos, pero la proporción y el rango cambian la impresión.
"""),
    quiz(8, 6, "Quiz Módulo 8", [
        Q("En un gráfico de líneas, el eje vertical:", ["Siempre debe empezar en cero", "No tiene que empezar en cero, pero el rango debe ser honesto", "Debe ser logarítmico", "No se muestra"], 1, ""),
        Q("Una media móvil de 12 meses en datos mensuales sirve para:", ["Mostrar la estacionalidad", "Quitar la estacionalidad anual y ver la tendencia", "Aumentar el ruido", "Pronosticar"], 1, ""),
        Q("La regla esencial de los small multiples es:", ["Colores distintos por panel", "La misma escala y el mismo diseño en todos los paneles", "Un panel por gráfico circular", "Ejes libres"], 1, ""),
        Q("Para comparar el crecimiento de series con niveles muy distintos conviene:", ["Doble eje", "Índices base 100", "3D", "Barras apiladas"], 1, ""),
        Q("La relación de aspecto (ancho/alto) de un gráfico de líneas:", ["No importa", "Cambia la percepción de las pendientes", "Solo afecta el color", "Debe ser siempre 1:1"], 1, ""),
    ]),
])

MODULES = [M6, M7, M8]
