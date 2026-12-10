"""Nivel intermedio (II): Módulos 9 a 11 (composición y cambio, seaborn e interactividad, ggplot2 en R)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 9
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9 (Intermedio): Composición, Ranking y Cambio", [
    L(9, 1, "9.1 Partes de un todo", "lectura", r"""
### Las opciones
| Gráfico | Cuándo | Cuidado |
|---|---|---|
| **Barras ordenadas con %** | Casi siempre | Ninguno: es la opción segura |
| **Barra única apilada al 100%** | Una composición, pocas partes | Leer las partes intermedias |
| **Barras apiladas al 100% por grupo** | Comparar composiciones entre grupos | Solo los extremos tienen base común |
| **Circular** | 2 o 3 partes, una sola composición | Con más partes, comparamos mal |
| **Treemap** | Jerarquías (categoría > producto) con muchas partes | Áreas difíciles de comparar con precisión |
| **Waffle (10 × 10)** | Comunicar porcentajes al público general | Solo para cifras redondas |

### La pregunta de fondo
"¿Qué parte del total es cada categoría?" muchas veces esconde otra pregunta más útil: "¿cuál es la más grande?" (ranking, barras) o "¿cómo cambió la composición?" (evolución, Módulo 8). Antes de elegir un gráfico de composición conviene confirmar que la proporción es lo que interesa.

### Cifras que deben sumar 100
- Si las categorías no son excluyentes (una persona puede marcar varias opciones en una encuesta), los porcentajes no suman 100 y **no** se puede usar un gráfico de partes de un todo: se usan barras.
- Redondear cada parte puede hacer que el total sume 99% o 101%; conviene advertirlo o ajustar la parte más grande.
"""),
    L(9, 2, "9.2 Cascada: de un valor a otro", "lectura", r"""
### Qué responde
El gráfico de **cascada** (*waterfall*) muestra cómo se pasa de un valor inicial a uno final mediante aumentos y disminuciones sucesivas: del ingreso a la utilidad neta, del presupuesto aprobado al ejecutado, de las ventas de noviembre a las de diciembre por categoría.

### Construcción
1. Barra del valor inicial, desde cero.
2. Cada componente es una barra **flotante**: empieza donde terminó la anterior, sube (positiva, por ejemplo verde o azul) o baja (negativa, por ejemplo rojo o naranja).
3. Barra del valor final, desde cero, en un color distinto.
4. Opcionalmente, subtotales intermedios (utilidad bruta, utilidad operativa).

En matplotlib se construye con `ax.bar(x, altura, bottom=base)`; en Power BI y en Excel existe como visual propio.

### Buenas prácticas
- **Ordenar** los componentes con lógica (el orden del estado de resultados, o de mayor a menor impacto).
- **Etiquetar** cada barra con su valor y signo.
- **Colores** consistentes para aumentos y disminuciones, distinguibles también sin color (por ejemplo, con el signo en la etiqueta).
- Pocos componentes: más de 10 o 12 vuelven el gráfico difícil; los pequeños se agrupan en "Otros".
"""),
    L(9, 3, "9.3 Slope chart y dumbbell: dos momentos", "lectura", r"""
### Slope chart
Dos columnas verticales (antes y después) y una línea por categoría que las une. La pendiente comunica de inmediato quién subió, quién bajó y si cambió el orden. Funciona con 5 a 15 categorías; con más, se enreda.
- Resaltar con color las líneas que importan y dejar el resto en gris.
- Etiquetar a ambos lados con el nombre y el valor.
- Mismo eje vertical para los dos momentos.

### Dumbbell (pesas)
Una fila por categoría con dos puntos (antes y después, hombres y mujeres) unidos por un segmento. La longitud del segmento es la brecha. Es ideal para mostrar brechas y ordenarlas de mayor a menor.

### Barras divergentes
Para mostrar variaciones (positivas y negativas) de muchas categorías: barras horizontales que salen hacia la derecha o la izquierda de una línea en cero, con paleta divergente. Sirven también para encuestas tipo Likert: los "en desacuerdo" a la izquierda y los "de acuerdo" a la derecha, centrados en la opción neutral.

### Bump chart
Muestra la evolución del **ranking** (no del valor) en varios periodos: qué ciudad fue la primera en ventas cada mes. Útil cuando lo que importa es la posición relativa.
"""),
    L(9, 4, "9.4 Rankings honestos", "lectura", r"""
### El ranking simplifica (y a veces engaña)
Ordenar es una de las operaciones más útiles para leer datos, pero un ranking muestra posiciones, no distancias: entre el primero y el segundo puede haber una diferencia enorme o despreciable.

### Mostrar la magnitud con la posición
- Barras ordenadas con el valor, en lugar de una tabla con "1°, 2°, 3°".
- Un **gráfico de puntos** con intervalos de confianza cuando los valores son estimaciones: si los intervalos se superponen, el orden puede ser fruto del azar.

### El caso de las tasas con muestras pequeñas
Comparar tasas (de reprobación, de mortalidad, de conversión) entre grupos de tamaños muy distintos produce rankings engañosos: los grupos pequeños aparecen en los extremos por pura variabilidad. Es el fenómeno que Howard Wainer analizó con las "escuelas pequeñas": tanto las mejores como las peores escuelas del ranking eran pequeñas. El **gráfico de embudo** (*funnel plot*) pone la tasa contra el tamaño del grupo con los límites esperados por azar, y muestra cuáles grupos se salen de verdad.

### Top N y "Otros"
Mostrar los 10 primeros y agrupar el resto en "Otros" es honesto si "Otros" se muestra (al final, en gris). Ocultarlo puede exagerar la concentración.
"""),
    L(9, 5, "9.5 Práctica: composición y cambio en Tienda Caribe", "practica", SETUP + r"""
### Enunciado
1. **Composición:** participación de cada canal en las ventas de cada ciudad (barras apiladas al 100%, ordenadas por la participación web).
2. **Cascada:** de las ventas de noviembre a las de diciembre, por categoría.
3. **Slope chart:** ventas por ciudad en el primer y el segundo semestre. ¿Alguna ciudad cambia de posición?
4. **Barras divergentes:** variación porcentual de cada categoría entre los dos semestres.

En **Power BI**: visual *Cascada* con *categoría* en *Desglose* y la medida de diferencia entre meses.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
v["mes"] = v["fecha"].dt.month
v["semestre"] = np.where(v["mes"] <= 6, "S1", "S2")
comp = v.pivot_table(index="ciudad", columns="canal", values="valor", aggfunc="sum")
comp = comp.div(comp.sum(axis=1), axis=0).sort_values("Web")
print("Participación web por ciudad (%):", (100 * comp["Web"]).round(1).to_dict())
cas = (v[v.mes == 12].groupby("categoria")["valor"].sum() - v[v.mes == 11].groupby("categoria")["valor"].sum()).sort_values(ascending=False)
print("Aporte al cambio nov → dic (miles):", (cas / 1000).round(1).to_dict(), "| total:", f"{cas.sum():,.0f}")
sem = v.pivot_table(index="ciudad", columns="semestre", values="valor", aggfunc="sum")
rk = sem.rank(ascending=False).astype(int)
print("Ranking por semestre:", rk.to_dict("index"))
print("Ciudades que cambian de posición:", list(rk.index[rk["S1"] != rk["S2"]]) or "ninguna")
var_cat = v.pivot_table(index="categoria", columns="semestre", values="valor", aggfunc="sum")
var_cat = (var_cat["S2"] / var_cat["S1"] - 1).sort_values()
print("Variación S2 frente a S1 por categoría (%):", (100 * var_cat).round(1).to_dict())

fig, ax = plt.subplots(2, 2, figsize=(14, 9))
izq = np.zeros(len(comp))
for canal, c in zip(["Web", "WhatsApp", "Tienda"], ["#2563eb", "#93c5fd", "#d1d5db"]):
    ax[0, 0].barh(comp.index, 100 * comp[canal], left=izq, color=c, label=canal); izq += 100 * comp[canal].values
ax[0, 0].legend(ncol=3, fontsize=8, loc="lower right"); ax[0, 0].set_title("Composición por canal (%)")
base = v[v.mes == 11]["valor"].sum() / 1e6; pos = base
ax[0, 1].bar(0, base, color="#6b7280")
for i, (c, d) in enumerate(cas.items(), start=1):
    ax[0, 1].bar(i, d / 1e6, bottom=pos, color="#16a34a" if d > 0 else "#dc2626"); pos += d / 1e6
ax[0, 1].bar(len(cas) + 1, pos, color="#1e3a8a"); ax[0, 1].set_xticks(range(len(cas) + 2), ["Nov"] + list(cas.index) + ["Dic"])
ax[0, 1].set_title("Cascada: de noviembre a diciembre (millones)")
for ciudad, fila in sem.iterrows():
    ax[1, 0].plot([0, 1], fila.values / 1e6, marker="o", color="#2563eb" if ciudad == sem["S2"].idxmax() else "#9ca3af")
    ax[1, 0].text(1.03, fila["S2"] / 1e6, ciudad, va="center", fontsize=9)
ax[1, 0].set_xticks([0, 1], ["1.er semestre", "2.º semestre"]); ax[1, 0].set_xlim(-0.2, 1.5); ax[1, 0].set_title("Slope chart: ventas por ciudad (millones)")
ax[1, 1].barh(var_cat.index, 100 * var_cat.values, color=["#2563eb" if x > 0 else "#f97316" for x in var_cat.values])
ax[1, 1].axvline(0, color="black", lw=0.8); ax[1, 1].set_title("Variación del 2.º frente al 1.er semestre (%)")
plt.tight_layout(); plt.show()
```

**Interpretación:** la participación web va de 27,3% en Bogotá a 34,3% en Cartagena; ordenar las barras apiladas por esa participación convierte una composición difícil de leer en un ranking claro. La cascada descompone el salto de 7,89 millones entre noviembre y diciembre: todas las categorías suben, con el aseo (2,34 millones) y el café (2,11) como mayores aportes. En el slope chart, Bogotá, Barranquilla, Medellín y Cali conservan su posición entre semestres, mientras Cartagena y Santa Marta se intercambian el cuarto y el quinto lugar. Las barras divergentes muestran que en el segundo semestre crecen los lácteos (+30,9%), el café (+15,0%), las bebidas y los snacks, mientras el aseo cae (−3,6%): esa caída quedaría oculta en el total anual.
"""),
    quiz(9, 6, "Quiz Módulo 9", [
        Q("Si los porcentajes de una encuesta de opción múltiple no suman 100, se debe usar:", ["Circular", "Barras", "Treemap", "Waffle"], 1, ""),
        Q("En un gráfico de cascada, las barras intermedias:", ["Empiezan siempre en cero", "Flotan desde donde terminó la anterior", "Son circulares", "Están apiladas al 100%"], 1, ""),
        Q("Un slope chart sirve para:", ["Mostrar distribuciones", "Comparar dos momentos y ver cambios de posición", "Mapas", "Correlaciones"], 1, ""),
        Q("Los rankings de tasas con grupos muy pequeños tienden a:", ["Ser más confiables", "Poner a los grupos pequeños en los extremos por azar", "No variar", "Sumar 100"], 1, ""),
        Q("El gráfico de embudo (funnel plot) pone la tasa frente a:", ["El tiempo", "El tamaño del grupo, con límites esperados por azar", "El color", "La mediana"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10 (Intermedio): Seaborn, Altair y Gráficos Interactivos", [
    L(10, 1, "10.1 La gramática de los gráficos", "lectura", r"""
### Una idea de Leland Wilkinson
En *The Grammar of Graphics* (1999), Wilkinson propuso que todo gráfico se describe con los mismos componentes, como una oración se describe con sujeto y verbo:
| Componente | Pregunta | Ejemplo |
|---|---|---|
| **Datos** | ¿Qué tabla? | Ventas de Tienda Caribe |
| **Estéticas (mapeos)** | ¿Qué variable va a qué canal visual? | mes → x, ventas → y, canal → color |
| **Geometrías (marcas)** | ¿Con qué forma se dibuja? | Línea, punto, barra |
| **Escalas** | ¿Cómo se traducen los valores a la visual? | Lineal, logarítmica, paleta |
| **Facetas** | ¿Se divide en paneles? | Un panel por ciudad |
| **Estadísticas** | ¿Se transforma antes? | Suma, media, densidad |
| **Coordenadas** | ¿Qué sistema? | Cartesiano, polar, mapa |

### Por qué importa
Con matplotlib se dibuja "a mano": cada barra, cada color, cada leyenda. Con una gramática se **declara** qué se quiere ("canal al color") y la herramienta resuelve el resto: colores, leyenda, escalas. Cambiar de barras a puntos es cambiar una palabra.

### Las herramientas
- **ggplot2** (R, Hadley Wickham, 2005): la implementación más influyente (Módulo 11).
- **Altair** (Python): gramática basada en Vega-Lite, interactiva.
- **plotnine** (Python): una copia casi exacta de ggplot2.
- **seaborn** (Python): no es una gramática completa, pero comparte la idea de mapear columnas a estéticas.
- **Power BI**: arrastrar campos a "Eje", "Leyenda" y "Valores" es mapear estéticas.
"""),
    L(10, 2, "10.2 Seaborn: gráficos estadísticos con pocas líneas", "lectura", r"""
### La idea
Seaborn trabaja con DataFrames en formato largo y mapea columnas a estéticas con los parámetros `x`, `y`, `hue` (color), `size`, `style`, `col` y `row` (facetas).

### Las funciones por familia
| Familia | Función de figura | Funciones de eje |
|---|---|---|
| Relaciones | `relplot` | `scatterplot`, `lineplot` |
| Distribuciones | `displot` | `histplot`, `kdeplot`, `ecdfplot` |
| Categorías | `catplot` | `barplot`, `boxplot`, `violinplot`, `stripplot` |
| Regresión | `lmplot` | `regplot` |
| Matrices | — | `heatmap`, `clustermap` |
| Varias variables | `pairplot`, `jointplot` | — |

Las funciones "de figura" (`relplot`, `displot`, `catplot`) crean paneles automáticamente con `col=` y `row=`.

### Ejemplos
```python
import seaborn as sns
sns.histplot(data=w, x="wage", hue="sexo", element="step", stat="density", common_norm=False)
sns.boxplot(data=w, x="sexo", y="wage")
sns.relplot(data=v, x="mes", y="ventas", hue="canal", col="ciudad", kind="line", col_wrap=3)
sns.heatmap(df.corr(), cmap="RdBu", vmin=-1, vmax=1, annot=True)
```

### Cuidados
- `barplot` dibuja por defecto la **media** con un intervalo de confianza, no la suma: para totales hay que agregar antes o usar `estimator="sum"`.
- Las paletas por defecto son buenas, pero el resalte (gris + un color) hay que hacerlo explícitamente.
- Seaborn devuelve ejes de matplotlib: se puede seguir personalizando con todo lo del Módulo 5.
"""),
    L(10, 3, "10.3 Interactividad: cuándo aporta", "lectura", r"""
### Lo que agrega
Un gráfico interactivo permite al lector:
- **Ver el detalle** al pasar el cursor (*tooltip*): el valor exacto, el nombre del punto.
- **Filtrar y resaltar:** hacer clic en una categoría de la leyenda para aislarla.
- **Acercar** (*zoom*) una zona densa o un periodo.
- **Vincular** gráficos: seleccionar en uno filtra los demás (*brushing and linking*).

### Lo que no resuelve
La interactividad no reemplaza un buen diseño. Estudios sobre visualizaciones de medios de comunicación (Archie Tse, *The New York Times*, 2016) encontraron que la mayoría de los lectores **no interactúa**: lo importante debe verse sin hacer clic. La interactividad es para quien quiere profundizar.

### Cuándo vale la pena
| Situación | Interactivo |
|---|---|
| Tablero de seguimiento que se consulta a diario | Sí |
| Exploración de muchos datos (miles de puntos con nombre) | Sí |
| Informe impreso o PDF | No funciona |
| Presentación con una conclusión clara | Mejor estático y anotado |

### Herramientas en Python
- **Altair:** gramática declarativa; selecciones y filtros vinculados con pocas líneas.
- **Plotly Express:** `px.scatter(df, x=..., y=..., color=..., hover_name=...)`, con tooltips y zoom por defecto.
- **Streamlit:** `st.altair_chart`, `st.plotly_chart` y controles (`st.slider`, `st.selectbox`) para construir aplicaciones como este campus.
"""),
    L(10, 4, "10.4 Altair en la práctica", "lectura", r"""
### La estructura
```python
import altair as alt
alt.Chart(df).mark_line(point=True).encode(
    x=alt.X("mes:O", title="Mes"),
    y=alt.Y("ventas:Q", title="Millones"),
    color="canal:N",
    tooltip=["canal", "mes", "ventas"],
)
```
Los sufijos indican el tipo de dato: `:Q` cuantitativo, `:N` nominal, `:O` ordinal, `:T` temporal. Altair elige la escala y la leyenda según el tipo.

### Componer gráficos
- `grafico1 + grafico2` superpone capas (puntos y línea, barras y regla de meta).
- `grafico1 | grafico2` los pone lado a lado; `grafico1 & grafico2`, uno encima del otro.
- `.facet(column="ciudad")` crea paneles.

### Interacción en pocas líneas
```python
sel = alt.selection_point(fields=["canal"], bind="legend")
alt.Chart(df).mark_line().encode(
    x="mes:O", y="ventas:Q", color="canal:N",
    opacity=alt.condition(sel, alt.value(1), alt.value(0.15)),
).add_params(sel)
```
Al hacer clic en la leyenda, la serie elegida se resalta y las demás se atenúan: la estrategia "gris + resalte" controlada por el lector.

### Límites
Altair envía los datos al navegador: con más de 5.000 filas exige configurar el límite o agregar antes. Para millones de puntos se usan herramientas como Datashader o se agrega previamente.

Los laboratorios de este campus están construidos con Altair dentro de Streamlit.
"""),
    L(10, 5, "10.5 Práctica: los mismos datos con seaborn", "practica", SETUP + r"""
### Enunciado
1. Con `wage1`, reproduce con seaborn en una sola figura: histograma por sexo (densidad), caja por nivel educativo agrupado, dispersión de educación contra salario con una recta por sexo y el mapa de calor de correlaciones.
2. Calcula el salario medio por grupo educativo (hasta 11 años, 12, 13–15, 16 o más) y sexo.
3. Escribe el gráfico equivalente en Altair (no se ejecuta aquí): ventas mensuales por canal con leyenda interactiva.

```python
import numpy as np
import pandas as pd
import wooldridge
import seaborn as sns
import matplotlib.pyplot as plt
w = wooldridge.data("wage1")[["wage", "educ", "exper", "tenure", "female"]]
w["sexo"] = np.where(w["female"] == 1, "Mujeres", "Hombres")
w["nivel"] = pd.cut(w["educ"], [-1, 11, 12, 15, 30], labels=["≤11", "12", "13–15", "16+"])
tabla = w.pivot_table(index="nivel", columns="sexo", values="wage", aggfunc="mean", observed=True).round(2)
tabla["brecha_%"] = (100 * (1 - tabla["Mujeres"] / tabla["Hombres"])).round(1)
print(tabla)
print("\nCorrelación con el salario:", w[["wage", "educ", "exper", "tenure"]].corr()["wage"].drop("wage").round(3).to_dict())

fig, ax = plt.subplots(2, 2, figsize=(13, 9))
sns.histplot(data=w, x="wage", hue="sexo", stat="density", common_norm=False, element="step", ax=ax[0, 0]); ax[0, 0].set_title("Salario por sexo (densidad)")
sns.boxplot(data=w, x="nivel", y="wage", hue="sexo", ax=ax[0, 1]); ax[0, 1].set_title("Salario por nivel educativo y sexo")
for g, c in [("Hombres", "#1e3a8a"), ("Mujeres", "#f97316")]:
    sns.regplot(data=w[w.sexo == g], x="educ", y="wage", x_jitter=0.3, scatter_kws={"alpha": 0.3, "s": 12}, color=c, label=g, ax=ax[1, 0])
ax[1, 0].legend(); ax[1, 0].set_title("Educación y salario: una recta por sexo")
sns.heatmap(w[["wage", "educ", "exper", "tenure"]].corr(), cmap="RdBu", vmin=-1, vmax=1, annot=True, fmt=".2f", ax=ax[1, 1]); ax[1, 1].set_title("Correlaciones")
plt.tight_layout(); plt.show()
```

El equivalente en **Altair**:
```
sel = alt.selection_point(fields=["canal"], bind="legend")
alt.Chart(mensual).mark_line(point=True).encode(x="mes:O", y="ventas:Q", color="canal:N",
    opacity=alt.condition(sel, alt.value(1), alt.value(0.15)), tooltip=["canal", "mes", "ventas"]).add_params(sel)
```

**Interpretación:** con cuatro funciones de seaborn salen cuatro gráficos estadísticos que en matplotlib puro tomarían varias veces más código. La tabla muestra la brecha salarial de 1976 en cada nivel educativo: es mayor entre quienes tienen 12 años de educación (39,7%) y menor entre quienes tienen 16 o más (22,7%), aunque en ningún nivel desaparece. Las rectas por sexo suben con pendientes parecidas y separadas, y el mapa de calor confirma que la educación es la variable más correlacionada con el salario (0,406), seguida de la antigüedad en el empleo (0,347). El código de Altair muestra cómo la misma estrategia de resalte puede quedar en manos del lector con una leyenda interactiva.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("En la gramática de los gráficos, asignar la variable 'canal' al color es definir una:", ["Geometría", "Estética (mapeo)", "Faceta", "Coordenada"], 1, ""),
        Q("Por defecto, sns.barplot dibuja:", ["La suma", "La media con un intervalo de confianza", "La mediana", "El máximo"], 1, ""),
        Q("En Altair, el sufijo ':N' indica una variable:", ["Numérica", "Nominal", "Normal", "Nula"], 1, ""),
        Q("Según la experiencia de medios como The New York Times, la mayoría de los lectores:", ["Interactúa siempre", "No interactúa: lo importante debe verse sin clic", "Prefiere 3D", "Solo usa móvil"], 1, ""),
        Q("Para crear paneles por ciudad en seaborn se usa:", ["hue='ciudad'", "col='ciudad'", "size='ciudad'", "style='ciudad'"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11 (Intermedio): ggplot2 en R", [
    L(11, 1, "11.1 La estructura de ggplot2", "lectura", r"""
### Capas que se suman
En ggplot2 un gráfico se construye sumando capas con `+`:
```r
library(ggplot2)
ggplot(datos, aes(x = mes, y = ventas, color = canal)) +   # datos y estéticas
  geom_line() +                                              # geometría
  geom_point() +                                             # otra geometría
  scale_color_brewer(palette = "Set2") +                     # escala
  facet_wrap(~ ciudad) +                                     # facetas
  labs(title = "Ventas mensuales", x = NULL, y = "Millones") + # etiquetas
  theme_minimal()                                            # tema
```

### Las geometrías más usadas
| Geometría | Gráfico |
|---|---|
| `geom_point()` | Dispersión |
| `geom_line()` | Líneas |
| `geom_col()` / `geom_bar()` | Barras (con valores / contando filas) |
| `geom_histogram()`, `geom_density()` | Distribuciones |
| `geom_boxplot()`, `geom_violin()` | Cajas y violines |
| `geom_smooth()` | Tendencia (lm o loess) |
| `geom_text()`, `geom_label()` | Texto |
| `geom_hline()`, `geom_vline()` | Líneas de referencia |

### Estéticas dentro o fuera de aes()
- Dentro de `aes()` se **mapea** una variable: `aes(color = canal)` → un color por canal y leyenda.
- Fuera se **fija** un valor: `geom_point(color = "steelblue")` → todos azules, sin leyenda.

Confundirlas es el error más común al empezar: `aes(color = "steelblue")` crea una leyenda absurda con la palabra "steelblue".
"""),
    L(11, 2, "11.2 Preparar los datos con dplyr y tidyr", "lectura", r"""
### El tidyverse
ggplot2 forma parte del **tidyverse**, un conjunto de paquetes que comparten la idea de datos ordenados (*tidy*). Antes de graficar casi siempre hay que transformar:
```r
library(dplyr); library(tidyr)
mensual <- ventas |>
  mutate(mes = lubridate::month(fecha), valor = cantidad * precio) |>
  group_by(mes, canal) |>
  summarise(ventas = sum(valor) / 1e6, .groups = "drop")
```

### Los verbos de dplyr
| Verbo | Hace | Equivalente en pandas |
|---|---|---|
| `filter()` | Filtrar filas | `df[df.x > 0]`, `query` |
| `select()` | Elegir columnas | `df[["a", "b"]]` |
| `mutate()` | Crear columnas | `assign`, `df["c"] = ...` |
| `group_by()` + `summarise()` | Agregar por grupo | `groupby().agg()` |
| `arrange()` | Ordenar | `sort_values` |
| `left_join()` | Unir tablas | `merge(how="left")` |

### De ancho a largo
```r
largo <- ancho |> pivot_longer(cols = c(Web, Tienda, WhatsApp), names_to = "canal", values_to = "ventas")
```
Es el `melt` de pandas. Una vez en formato largo, `color = canal` funciona directamente.

### El operador tubería
`|>` (desde R 4.1) o `%>%` (magrittr) pasan el resultado de un paso al siguiente: se lee de arriba abajo como una receta.

### Ordenar categorías
ggplot2 ordena alfabéticamente las variables de texto. Para ordenar las barras por valor: `aes(x = reorder(ciudad, ventas))` o `forcats::fct_reorder()`.
"""),
    L(11, 3, "11.3 Escalas, temas y etiquetas", "lectura", r"""
### Escalas
Cada estética tiene sus escalas:
```r
scale_y_continuous(labels = scales::label_number(big.mark = ".", decimal.mark = ",", suffix = " M"))
scale_x_log10()
scale_color_manual(values = c(Bogotá = "#2563eb"), na.value = "grey75")
scale_fill_viridis_c()
scale_fill_distiller(palette = "RdBu", limits = c(-1, 1))
```
El paquete **scales** da formatos de número con separadores colombianos, porcentajes y monedas.

### Temas
`theme_minimal()`, `theme_classic()`, `theme_bw()` cambian el aspecto general; `theme()` ajusta cada elemento:
```r
theme_minimal(base_size = 12) +
theme(panel.grid.minor = element_blank(),
      plot.title = element_text(face = "bold"),
      legend.position = "none")
```

### Etiquetas y anotaciones
```r
labs(title = "Bogotá lidera las ventas", subtitle = "Ventas de 2025, millones de pesos",
     caption = "Fuente: Tienda Caribe", x = NULL, y = NULL)
annotate("text", x = 12, y = 21.5, label = "Pico de diciembre", hjust = 1)
```
El paquete **ggrepel** (`geom_text_repel`) separa automáticamente etiquetas que se superponen.

### Guardar
```r
ggsave("ventas.png", width = 8, height = 4.5, dpi = 300)
```
"""),
    L(11, 4, "11.4 Facetas, extensiones y R Markdown", "lectura", r"""
### Facetas
- `facet_wrap(~ ciudad, ncol = 3)`: un panel por ciudad, en cuadrícula.
- `facet_grid(segmento ~ canal)`: filas por una variable, columnas por otra.
- `scales = "free_y"` libera las escalas (solo cuando se compara la forma y no el nivel; hay que advertirlo).

### Extensiones útiles
| Paquete | Para |
|---|---|
| **patchwork** | Combinar gráficos: `g1 + g2`, `g1 / g2` |
| **ggrepel** | Etiquetas sin superposición |
| **gghighlight** | Resaltar series y dejar el resto en gris |
| **ggridges** | Gráficos ridgeline |
| **plotly** (`ggplotly`) | Convertir un ggplot en interactivo |
| **sf** + **ggplot2** | Mapas (Módulo 13) |
| **gganimate** | Animaciones en el tiempo |

### R Markdown y Quarto
Un documento **R Markdown** o **Quarto** mezcla texto, código y gráficos, y se exporta a HTML, PDF o Word: el informe se regenera completo cuando cambian los datos. Quarto también funciona con Python. Es la forma más sólida de producir informes reproducibles.

### Python y R
plotnine permite escribir casi el mismo código de ggplot2 en Python:
```python
from plotnine import ggplot, aes, geom_line, facet_wrap
ggplot(df, aes("mes", "ventas", color="canal")) + geom_line() + facet_wrap("~ciudad")
```
"""),
    L(11, 5, "11.5 Práctica: el mismo gráfico en ggplot2 y en Python", "practica", SETUP + r"""
### Enunciado
1. En **R** (RStudio o posit.cloud), con `wooldridge::wage1`:
```r
library(ggplot2); library(dplyr)
data("wage1", package = "wooldridge")
wage1 |>
  mutate(sexo = ifelse(female == 1, "Mujeres", "Hombres")) |>
  group_by(educ, sexo) |> summarise(salario = mean(wage), n = n(), .groups = "drop") |>
  filter(n >= 5) |>
  ggplot(aes(educ, salario, color = sexo)) + geom_line() + geom_point(aes(size = n)) +
  scale_color_manual(values = c(Hombres = "#1e3a8a", Mujeres = "#f97316")) +
  labs(title = "El salario medio sube con la educación en ambos grupos", x = "Años de educación", y = "Dólares por hora") +
  theme_minimal()
```
2. Reproduce el mismo gráfico en Python y verifica las cifras: ¿en cuántos niveles de educación hay al menos 5 personas en ambos grupos? ¿Cuál es la brecha en 12 y en 16 años de educación?
3. Haz un `facet_wrap` (en Python, una figura por grupo de experiencia: menos de 10 años, 10 a 24, 25 o más).

```python
import numpy as np
import pandas as pd
import wooldridge
import matplotlib.pyplot as plt
w = wooldridge.data("wage1")
w["sexo"] = np.where(w["female"] == 1, "Mujeres", "Hombres")
g = w.groupby(["educ", "sexo"]).agg(salario=("wage", "mean"), n=("wage", "size")).reset_index()
g = g[g["n"] >= 5]
ambos = g.pivot(index="educ", columns="sexo", values="salario").dropna()
print(f"Niveles de educación con al menos 5 personas en ambos grupos: {len(ambos)} -> {list(ambos.index)}")
for e in (12, 16):
    print(f"  {e} años: hombres {ambos.loc[e, 'Hombres']:.2f}, mujeres {ambos.loc[e, 'Mujeres']:.2f}, brecha {1 - ambos.loc[e, 'Mujeres'] / ambos.loc[e, 'Hombres']:.1%}")
w["exp_g"] = pd.cut(w["exper"], [-1, 9, 24, 60], labels=["< 10 años", "10–24 años", "25+ años"])
print("Personas por grupo de experiencia:", w["exp_g"].value_counts().sort_index().to_dict())

fig, ax = plt.subplots(1, 4, figsize=(17, 4), sharey=True)
for s, c in [("Hombres", "#1e3a8a"), ("Mujeres", "#f97316")]:
    d = g[g.sexo == s]; ax[0].plot(d["educ"], d["salario"], color=c); ax[0].scatter(d["educ"], d["salario"], s=d["n"] * 3, color=c, label=s)
ax[0].legend(); ax[0].set_title("El salario medio sube con la educación"); ax[0].set_xlabel("Años de educación")
for a, (grupo, d) in zip(ax[1:], w.groupby("exp_g", observed=True)):
    for s, c in [("Hombres", "#1e3a8a"), ("Mujeres", "#f97316")]:
        m = d[d.sexo == s].groupby("educ")["wage"].mean(); a.plot(m.index, m.values, color=c, marker="o", ms=3)
    a.set_title(f"Experiencia {grupo}")
plt.tight_layout(); plt.show()
```

**Interpretación:** el gráfico de R y el de Python muestran lo mismo, porque la gramática es la misma aunque cambie el código. Solo 10 niveles de educación (de 8 a 18 años) tienen al menos 5 personas en ambos grupos; filtrar los niveles con muy pocos casos evita que un promedio de dos personas parezca una tendencia, y el tamaño del punto proporcional a $n$ lo hace visible. La brecha es de 39,7% con 12 años de educación y de 32,0% con 16. Los paneles por experiencia (206, 173 y 147 personas) muestran que el patrón se repite en los tres grupos: es la idea de los small multiples aplicada con `facet_wrap`.
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("En ggplot2, las capas de un gráfico se combinan con:", ["%>%", "+", "|", "&"], 1, ""),
        Q("aes(color = canal) dentro de ggplot:", ["Pinta todo de un color", "Mapea la variable canal al color y crea una leyenda", "Da error", "Cambia el tema"], 1, ""),
        Q("Para pasar de formato ancho a largo en R se usa:", ["pivot_longer()", "summarise()", "arrange()", "filter()"], 0, ""),
        Q("facet_wrap(~ ciudad) crea:", ["Una leyenda", "Un panel por ciudad", "Un mapa", "Una animación"], 1, ""),
        Q("Para ordenar barras por su valor en ggplot2 se usa:", ["sort()", "reorder() o fct_reorder()", "rank()", "theme()"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11]
