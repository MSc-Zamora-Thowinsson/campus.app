"""Nivel básico: Módulos 1 a 5 (por qué visualizar, percepción, elegir el gráfico, color, Matplotlib)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA, ANSCOMBE

# ---------------------------------------------------------------------------
# MÓDULO 1
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1 (Básico): Por Qué Visualizar Datos", [
    L(1, 1, "1.1 Ver lo que las tablas esconden", "lectura", r"""
### Cuatro conjuntos, las mismas estadísticas
En 1973 el estadístico Francis Anscombe publicó cuatro pequeños conjuntos de 11 puntos con propiedades casi idénticas: la misma media de $x$ (9) y de $y$ (7,50), la misma varianza, la misma correlación (0,816) y la misma recta de regresión, $\hat y = 3 + 0{,}5x$. Quien solo mira la tabla de resúmenes concluye que son iguales.

### Lo que muestra el gráfico
Al graficarlos aparecen cuatro historias distintas:
| Conjunto | Lo que se ve |
|---|---|
| I | Una relación lineal con ruido: la regresión describe bien los datos |
| II | Una curva: la relación no es lineal |
| III | Una recta perfecta con un solo dato atípico que mueve la regresión |
| IV | Todos los puntos en $x = 8$ salvo uno: ese único punto crea la "correlación" |

El mensaje de Anscombe sigue vigente: **los resúmenes numéricos pueden coincidir y los datos ser completamente distintos**. Graficar no es un adorno al final del análisis; es una forma de análisis.

### El Datasaurus
En 2017, Justin Matejka y George Fitzmaurice llevaron la idea al extremo con el *Datasaurus Dozen*: trece conjuntos con las mismas medias, desviaciones y correlación, uno de ellos con forma de dinosaurio. Los generaron moviendo puntos poco a poco sin cambiar las estadísticas.

### Visualizar para explorar y para comunicar
- **Exploración:** gráficos rápidos para uno mismo, para entender los datos, encontrar errores y formular preguntas. Muchos, feos y desechables.
- **Comunicación:** pocos gráficos, cuidados, pensados para que otra persona entienda una conclusión. Cada elemento está ahí por una razón.

Confundir los dos es un error común: presentar a la gerencia el gráfico exploratorio con veinte series, o perder una hora puliendo un gráfico que solo uno va a mirar.
"""),
    L(1, 2, "1.2 Una breve historia de la visualización", "lectura", r"""
### Antes de los computadores
La visualización de datos tiene más de dos siglos:
- **William Playfair (1786)** inventó el gráfico de líneas, el de barras y, en 1801, el circular, para mostrar el comercio y las finanzas de Inglaterra.
- **John Snow (1854)** marcó en un mapa de Londres las muertes por cólera y mostró que se concentraban alrededor de una bomba de agua en Broad Street. Es un ejemplo fundacional de la epidemiología y de la visualización como argumento.
- **Florence Nightingale (1858)** usó diagramas de área polar para mostrar que en la guerra de Crimea morían más soldados por enfermedades evitables que por heridas de combate, y así impulsó reformas sanitarias.
- **Charles Joseph Minard (1869)** dibujó la campaña de Napoleón en Rusia: en un solo gráfico muestra el tamaño del ejército, su recorrido, la dirección, la temperatura y las fechas.

### La era moderna
- **John Tukey (1977)**, en *Exploratory Data Analysis*, defendió graficar para descubrir, e inventó el diagrama de caja.
- **Jacques Bertin (1967)** sistematizó las "variables visuales" (posición, tamaño, color, forma…).
- **Edward Tufte (1983)**, en *The Visual Display of Quantitative Information*, propuso principios como la proporción de tinta de datos y la crítica al "chartjunk".
- **William Cleveland y Robert McGill (1984)** midieron experimentalmente qué tan bien percibimos distintas codificaciones (Módulo 2).
- **Leland Wilkinson (1999)** formuló la *gramática de los gráficos*, base de ggplot2 y Altair (Módulos 10 y 11).

### Por qué importa la historia
Casi todos los principios de este curso tienen evidencia detrás: no son gustos personales. Cuando alguien defiende un gráfico circular con doce porciones o un eje que no empieza en cero, se puede responder con estudios, no con opiniones.
"""),
    L(1, 3, "1.3 Las herramientas del curso: Python, R y Power BI", "lectura", r"""
### Tres herramientas, un mismo criterio
| Herramienta | Fortaleza | Cuándo elegirla |
|---|---|---|
| **Python** (matplotlib, seaborn, Altair, Plotly) | Control total, automatización, integración con el análisis | Informes reproducibles, gráficos a medida, ciencia de datos |
| **R** (ggplot2) | La gramática de gráficos más elegante y madura | Investigación, estadística, publicaciones académicas |
| **Power BI** | Tableros interactivos conectados a datos de la organización | Inteligencia de negocios, usuarios no programadores |

El curso usa Python para ejecutar y verificar todo; R y Power BI aparecen en sus módulos con código y pasos equivalentes. Lo que se aprende sobre percepción, color y narrativa es igual en las tres.

### El ecosistema de Python
- **matplotlib:** la base. Todo lo demás se construye sobre ella. Verbosa, pero controla cada detalle.
- **seaborn:** gráficos estadísticos con pocas líneas (distribuciones, relaciones, grupos).
- **Altair** y **Plotly:** gráficos interactivos y declarativos.
- **pandas:** `df.plot()` para exploración rápida.

### Un flujo de trabajo
1. **Pregunta:** ¿qué quiero saber o mostrar?
2. **Datos:** limpiarlos y darles forma (formato largo, Módulo 3).
3. **Exploración:** muchos gráficos rápidos.
4. **Selección:** el gráfico que mejor responde la pregunta.
5. **Diseño:** quitar lo que sobra, resaltar lo importante, titular con la conclusión.
6. **Revisión:** ¿lo entiende alguien que no conoce los datos?

### Reproducibilidad
Un gráfico hecho con código se puede regenerar cuando cambian los datos, revisar y corregir. Uno hecho a mano en un programa de dibujo, no. Por eso en este curso todo gráfico tiene su código.
"""),
    L(1, 4, "1.4 Qué hace bueno a un gráfico", "lectura", r"""
### Tres preguntas
Antes de cualquier decisión de diseño:
1. **¿Para quién es?** La gerencia, un comité técnico, el público general o uno mismo.
2. **¿Qué tiene que entender en cinco segundos?** Si no se puede decir en una frase, el gráfico aún no está listo.
3. **¿Qué decisión apoya?** Un gráfico que no cambia ninguna decisión es decoración.

### Las cualidades de un buen gráfico
Alberto Cairo, en *The Truthful Art*, propone que un buen gráfico es:
| Cualidad | Significa |
|---|---|
| **Veraz** | No distorsiona los datos ni oculta lo que contradice el mensaje |
| **Funcional** | La forma elegida permite hacer la comparación que importa |
| **Bello** | Agradable sin adornos que distraigan |
| **Revelador** | Muestra algo que no era evidente |
| **Ilustrativo** | Ayuda a entender, no solo a ver |

### Errores frecuentes
- Elegir el gráfico por costumbre ("siempre uso circulares") y no por la pregunta.
- Dejar todo lo que el programa pone por defecto: leyendas innecesarias, cuadrículas fuertes, colores al azar.
- Títulos descriptivos ("Ventas por mes") en lugar de conclusiones ("Las ventas se duplicaron en diciembre").
- Demasiada información en un solo gráfico.
- Ejes y escalas que exageran o esconden diferencias (Módulo 16).

### La prueba final
Muestre el gráfico a alguien que no conoce los datos, durante cinco segundos, y pregúntele qué entendió. Si su respuesta coincide con su mensaje, el gráfico funciona.
"""),
    L(1, 5, "1.5 Práctica: el cuarteto de Anscombe", "practica", SETUP + r"""
### Enunciado
1. Calcula para cada conjunto del cuarteto: media y varianza de $x$ y de $y$, correlación y la recta de regresión.
2. Grafica los cuatro conjuntos en una cuadrícula de 2 × 2 con la recta ajustada.
3. ¿En cuál conjunto un solo punto determina la regresión? ¿Cuánto cambia la pendiente del conjunto III si se elimina su dato atípico?

En **R**:
```r
library(ggplot2)
ggplot(anscombe_largo, aes(x, y)) + geom_point() + geom_smooth(method = "lm", se = FALSE) + facet_wrap(~conjunto)
```

```python
import matplotlib.pyplot as plt
""" + ANSCOMBE + r"""
res = anscombe.groupby("conjunto").apply(lambda g: pd.Series({
    "media_x": g.x.mean(), "var_x": g.x.var(), "media_y": g.y.mean(), "var_y": g.y.var(),
    "r": g.x.corr(g.y), "pendiente": np.polyfit(g.x, g.y, 1)[0], "intercepto": np.polyfit(g.x, g.y, 1)[1]}))
print(res.round(3))

g3 = anscombe[anscombe.conjunto == "III"]
sin_atipico = g3[g3.y < 12]
print(f"\nConjunto III: pendiente {np.polyfit(g3.x, g3.y, 1)[0]:.3f} con todos los puntos, "
      f"{np.polyfit(sin_atipico.x, sin_atipico.y, 1)[0]:.3f} sin el atípico (r = {sin_atipico.x.corr(sin_atipico.y):.4f})")

fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True, sharey=True)
for ax, (nombre, g) in zip(axes.flat, anscombe.groupby("conjunto")):
    ax.scatter(g.x, g.y, color="#2563eb", s=40)
    xs = np.array([3, 20]); b, a = np.polyfit(g.x, g.y, 1)
    ax.plot(xs, a + b * xs, color="#dc2626")
    ax.set_title(f"Conjunto {nombre}")
fig.suptitle("Mismas estadísticas, cuatro historias distintas")
plt.tight_layout(); plt.show()
```

**Interpretación:** los cuatro conjuntos tienen, con dos o tres decimales, la misma media de $x$ (9) y de $y$ (7,50), la misma varianza, la misma correlación (0,816) y la misma recta, $\hat y = 3 + 0{,}5x$. Los gráficos cuentan cuatro historias: el I es lineal con ruido, el II es una curva, el III es una recta perfecta con un atípico y en el IV un único punto crea toda la relación. En el conjunto III, ese atípico sube la pendiente de 0,345 a 0,500 y baja la correlación de 1 a 0,816. Ninguna tabla de resúmenes habría mostrado esto: hay que graficar.
"""),
    quiz(1, 6, "Quiz Módulo 1", [
        Q("La lección principal del cuarteto de Anscombe es que:", ["La correlación siempre es útil", "Los resúmenes numéricos pueden coincidir y los datos ser muy distintos", "La regresión nunca funciona", "Hay que usar más decimales"], 1, ""),
        Q("Los gráficos exploratorios se caracterizan por ser:", ["Pocos y muy cuidados", "Muchos, rápidos y para uno mismo", "Siempre interactivos", "Para la gerencia"], 1, ""),
        Q("¿Quién inventó el gráfico de barras y el de líneas?", ["John Snow", "William Playfair", "Edward Tufte", "John Tukey"], 1, ""),
        Q("El mapa del cólera de John Snow mostró que las muertes se concentraban alrededor de:", ["Un hospital", "Una bomba de agua", "Un puerto", "Una fábrica"], 1, ""),
        Q("Un buen título de gráfico para comunicar:", ["Describe los ejes", "Dice la conclusión", "Tiene el nombre del archivo", "Es opcional"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2 (Básico): Percepción Visual", [
    L(2, 1, "2.1 Cómo vemos: atributos preatentivos", "lectura", r"""
### La vista procesa antes de pensar
Algunos atributos visuales se perciben en menos de un cuarto de segundo, sin esfuerzo consciente: son los **atributos preatentivos**. Un punto rojo entre cien grises se encuentra al instante; un 7 entre cien números, no.

### Los atributos más útiles
| Atributo | Ejemplo de uso |
|---|---|
| **Color (tono)** | Resaltar la categoría que importa |
| **Intensidad** | Gris para el contexto, color fuerte para el foco |
| **Tamaño** | Burbujas proporcionales a la población |
| **Posición** | El dato fuera de la línea |
| **Forma** | Marcadores distintos por grupo |
| **Orientación, encierro, movimiento** | Usos más puntuales |

### Usarlos con intención
El color de resalte funciona porque es **escaso**. Si cada barra tiene un color distinto, ninguna resalta. La estrategia más efectiva en gráficos de comunicación es: **todo en gris, lo importante en color**.

### Los límites
- La vista distingue bien unos pocos tonos a la vez; más de 6 u 8 categorías con colores distintos se vuelven ilegibles.
- Combinar dos atributos preatentivos (por ejemplo, color y forma) para buscar un elemento que tenga ambos ya no es instantáneo: la búsqueda "conjunta" exige atención.
- Lo que resalta primero es lo que el lector creerá que es el mensaje: si resalta algo secundario, desvía la lectura.
"""),
    L(2, 2, "2.2 La jerarquía de Cleveland y McGill", "lectura", r"""
### El experimento
En 1984, William Cleveland y Robert McGill pidieron a participantes que estimaran qué porcentaje era un valor de otro, usando distintas codificaciones visuales. Midieron el error de cada una. El resultado es una jerarquía, de más a menos precisa:
1. **Posición sobre una escala común** (barras alineadas, puntos sobre el mismo eje).
2. **Posición sobre escalas no alineadas** (paneles separados).
3. **Longitud**, dirección, ángulo.
4. **Área**.
5. **Volumen**, curvatura.
6. **Sombreado y saturación del color**.

Estudios posteriores, como el de Heer y Bostock (2010), replicaron estos resultados con miles de participantes en línea.

### Consecuencias prácticas
- Las **barras** y los **puntos** sobre un eje común son la forma más precisa de comparar cantidades.
- El **gráfico circular** codifica con ángulo y área: comparamos peor sus porciones. Funciona para "una parte frente al todo" con dos o tres categorías, no para comparar muchas.
- Las **burbujas** y los **mapas de calor** sirven para patrones generales, no para comparaciones exactas.
- Los gráficos **3D** suman volumen y perspectiva: dos de las codificaciones menos precisas, más la distorsión.

### Codificar lo importante con lo más preciso
La variable principal de la comparación debe ir en **posición**. Las variables secundarias pueden ir en color o tamaño. Por ejemplo, para comparar ventas por ciudad y por canal: ciudades en el eje, ventas en la longitud de la barra, canal en color.
"""),
    L(2, 3, "2.3 Principios de la Gestalt", "lectura", r"""
### El cerebro agrupa
La psicología de la Gestalt (principios de comienzos del siglo XX) describe cómo organizamos lo que vemos en grupos y formas. En visualización, esos principios explican por qué un gráfico se lee de una forma u otra.

### Los principios
| Principio | Qué dice | En un gráfico |
|---|---|---|
| **Proximidad** | Lo que está cerca parece del mismo grupo | Agrupar barras por categoría con espacio entre grupos |
| **Similitud** | Lo que se parece (color, forma) se agrupa | Mismo color para la misma serie en todos los gráficos |
| **Encierro** | Lo que está dentro de un borde forma un grupo | Un rectángulo suave para marcar un periodo |
| **Conexión** | Lo unido por líneas se percibe relacionado | Las líneas en series de tiempo; el slope chart |
| **Continuidad** | El ojo sigue líneas suaves | Ordenar las barras ayuda a leer la tendencia |
| **Cierre** | Completamos formas incompletas | Se pueden quitar bordes de las gráficas sin perder la forma |

### Aplicaciones
- **Etiquetar directamente** al final de cada línea (proximidad) elimina la leyenda y el ir y venir de los ojos.
- **Quitar bordes y cuadrículas** funciona porque el ojo cierra la forma por sí mismo.
- **Usar el mismo color** para "Bogotá" en todos los gráficos de un informe crea coherencia por similitud.

### Un error frecuente
Separar mucho las barras de una misma categoría y juntar las de categorías distintas hace que el lector agrupe mal. El espacio también comunica.
"""),
    L(2, 4, "2.4 Carga cognitiva y tinta de datos", "lectura", r"""
### Cada elemento cuesta
Cada elemento de un gráfico exige atención: cuadrículas, bordes, leyendas, etiquetas, sombras. Si no aporta información, compite con los datos. Es la **carga cognitiva extraña**.

### La proporción de tinta de datos
Edward Tufte propuso maximizar la proporción de "tinta" que representa datos frente a la total:
$$\text{data-ink ratio} = \frac{\text{tinta que muestra datos}}{\text{tinta total del gráfico}}$$
No es una fórmula para calcular, sino una guía: **quitar lo que se pueda quitar sin perder información**.

### Qué quitar (y en qué orden)
1. Fondos de color y bordes del área del gráfico.
2. Efectos 3D, sombras, degradados.
3. Líneas de cuadrícula fuertes (dejarlas suaves o eliminarlas).
4. Leyenda, si se puede etiquetar directamente.
5. Decimales y marcas de eje innecesarias.
6. El eje completo, si las barras llevan su valor.

### Chartjunk
Tufte llamó *chartjunk* a la decoración que no informa: ilustraciones, texturas, iconos. Hay matices: Bateman y colegas (2010) encontraron que gráficos con imágenes se recordaban mejor a largo plazo, sin pérdida de comprensión. La decoración no está prohibida; lo que importa es que no distorsione ni distraiga del mensaje.

### Menos, pero no vacío
El objetivo no es el gráfico más austero posible, sino el más claro. A veces agregar algo ayuda: una anotación, una línea de meta, un título con la conclusión. La regla: todo lo que esté, debe ganarse su lugar.
"""),
    L(2, 5, "2.5 Práctica: barras frente a circular", "practica", SETUP + r"""
### Enunciado
Con las ventas de Tienda Caribe por categoría:
1. Calcula la participación de cada categoría.
2. Dibuja la misma información como gráfico circular y como barras horizontales ordenadas.
3. ¿Qué tan distintas son las dos categorías más parecidas? ¿Se nota esa diferencia en el circular?
4. Repite con las ventas de los 40 productos: ¿cuántas porciones tendría el circular?

En **Power BI**: inserte un gráfico de anillos y uno de barras agrupadas con *categoría* en el eje y *suma de valor* en valores, y compárelos.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id")
v["valor"] = v["cantidad"] * v["precio"]
cat = v.groupby("categoria")["valor"].sum().sort_values(ascending=False)
part = cat / cat.sum()
print("Participación por categoría (%):", (100 * part).round(2).to_dict())
dif = part.sort_values().diff().dropna()
par = dif.idxmin()
orden_asc = part.sort_values()
i = list(orden_asc.index).index(par)
print(f"Las dos categorías más parecidas ({orden_asc.index[i - 1]} y {par}) se diferencian en {100 * dif.min():.2f} puntos porcentuales")
print("Número de productos (porciones de un circular por producto):", v["producto_id"].nunique())

fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.5))
a1.pie(cat, labels=cat.index, startangle=90, counterclock=False)
a1.set_title("Circular: ¿qué categoría es mayor?")
orden = cat.sort_values()
a2.barh(orden.index, 100 * orden / cat.sum(), color=["#2563eb" if c == cat.index[0] else "#9ca3af" for c in orden.index])
for i, val in enumerate(100 * orden / cat.sum()):
    a2.text(val + 0.4, i, f"{val:.1f}%", va="center")
a2.set_title("Barras ordenadas: la comparación es inmediata"); a2.set_xlabel("% de las ventas")
for s in ("top", "right"):
    a2.spines[s].set_visible(False)
plt.tight_layout(); plt.show()
```

**Interpretación:** el café lleva 31,42% de las ventas y el aseo 27,20%; les siguen snacks (19,54%), bebidas (12,75%) y lácteos (9,08%). Las dos categorías más parecidas, lácteos y bebidas, se diferencian en 3,67 puntos porcentuales: en el circular esa diferencia casi no se percibe, porque comparamos mal ángulos y áreas, mientras en las barras ordenadas se ve al instante y la etiqueta da la cifra. Con 40 productos, un circular tendría 40 porciones ilegibles; las barras siguen funcionando.
"""),
    quiz(2, 6, "Quiz Módulo 2", [
        Q("Según Cleveland y McGill, la codificación más precisa para comparar cantidades es:", ["El área", "El color", "La posición sobre una escala común", "El volumen"], 2, ""),
        Q("Un atributo preatentivo se caracteriza por:", ["Requerir lectura", "Percibirse casi instantáneamente", "Ser siempre de color", "Aparecer solo en 3D"], 1, ""),
        Q("Etiquetar directamente las líneas en lugar de usar leyenda aprovecha el principio de:", ["Cierre", "Proximidad", "Volumen", "Simetría"], 1, ""),
        Q("La proporción de tinta de datos sugiere:", ["Usar más colores", "Quitar lo que no aporta información", "Agregar sombras", "Usar 3D"], 1, ""),
        Q("Un gráfico circular es más defendible cuando:", ["Hay 15 categorías", "Se comparan 2 o 3 partes de un todo", "Hay valores negativos", "Se muestra una tendencia"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3 (Básico): Elegir el Gráfico Adecuado", [
    L(3, 1, "3.1 Tipos de variables y formato de los datos", "lectura", r"""
### Qué tipo de dato es
| Tipo | Ejemplos | Codificaciones naturales |
|---|---|---|
| **Cuantitativa continua** | Salario, temperatura, ventas | Posición, longitud |
| **Cuantitativa discreta** | Número de hijos, unidades | Posición, longitud |
| **Categórica nominal** | Ciudad, canal, producto | Posición en un eje categórico, color (tono) |
| **Categórica ordinal** | Nivel educativo, satisfacción 1–5 | Posición ordenada, intensidad de color |
| **Temporal** | Fecha, mes | Eje horizontal, de izquierda a derecha |
| **Geográfica** | Departamento, coordenadas | Mapa |

Una regla útil: el **color en tono** (rojo, azul, verde) es para categorías sin orden; la **intensidad** (claro a oscuro) es para cantidades u ordinales.

### Formato largo y ancho
Casi todas las herramientas modernas (ggplot2, seaborn, Altair, Power BI) trabajan mejor con datos en **formato largo** (*tidy*): una fila por observación y una columna por variable.
| Formato ancho | | | Formato largo | | |
|---|---|---|---|---|---|
| mes | Web | Tienda | mes | canal | ventas |
| Ene | 4,2 | 6,8 | Ene | Web | 4,2 |
| | | | Ene | Tienda | 6,8 |

En formato largo, "canal" es una variable que se puede asignar al color o a los paneles con una sola instrucción. En pandas, `melt` pasa de ancho a largo y `pivot_table` de largo a ancho.

### Agregar antes de graficar
Graficar 6.000 ventas individuales rara vez sirve. Primero se agrega al nivel de la pregunta (por mes, por ciudad) y después se grafica el resultado.
"""),
    L(3, 2, "3.2 La pregunta decide el gráfico", "lectura", r"""
### Seis familias de preguntas
| Pregunta | Familia | Gráficos |
|---|---|---|
| ¿Cómo se comparan las categorías? | **Comparación** | Barras (ordenadas), puntos, lollipop |
| ¿Cómo se distribuye una variable? | **Distribución** | Histograma, densidad, caja, violín |
| ¿Se relacionan dos variables? | **Relación** | Dispersión, burbujas, mapa de calor |
| ¿Qué parte del total es cada una? | **Composición** | Barras apiladas al 100%, circular (2–3 partes), treemap |
| ¿Cómo cambia en el tiempo? | **Evolución** | Líneas, áreas, slope chart |
| ¿Dónde ocurre? | **Geografía** | Coroplético, puntos, burbujas en mapa |

### Del dato a la pregunta, no al revés
Un mismo conjunto de ventas admite todas las familias: ventas por ciudad (comparación), valor de cada venta (distribución), precio contra cantidad (relación), participación de cada canal (composición), ventas mensuales (evolución) y ventas por ciudad en el mapa (geografía). El gráfico correcto depende de qué se quiere responder.

### Catálogos de referencia
- El *Financial Times Visual Vocabulary* clasifica decenas de gráficos por relación (desviación, correlación, ranking, distribución, cambio en el tiempo, magnitud, parte del todo, espacial, flujo).
- *From Data to Viz* (Holtz y Healy) guía la elección según el tipo y número de variables.

### Combinar familias
Muchas preguntas reales combinan dos: "¿cómo cambió la participación de cada canal?" es composición y evolución a la vez (barras apiladas al 100% por mes, o líneas de participación).
"""),
    L(3, 3, "3.3 Comparación y ranking", "lectura", r"""
### Las barras: el caballo de batalla
Las barras comparan magnitudes con longitud desde una línea base común, la codificación más precisa después de la posición. Reglas:
- **Empiezan en cero.** La longitud es el dato; si el eje empieza en otro valor, la barra miente (Módulo 16).
- **Se ordenan** de mayor a menor (salvo que haya un orden natural, como meses o niveles).
- **Horizontales** cuando los nombres son largos o hay muchas categorías.
- **Un color** para todas, y un color de resalte para la que importa.

### Alternativas a las barras
| Gráfico | Cuándo |
|---|---|
| **Puntos (dot plot)** | Muchas categorías o cuando el cero no es relevante (por ejemplo, tasas entre 70% y 90%) |
| **Lollipop** | Como barras, con menos tinta |
| **Barras agrupadas** | Comparar dos o tres series por categoría |
| **Dumbbell** | Dos momentos o dos grupos por categoría (antes y después, hombres y mujeres) |
| **Slope chart** | Cambio de ranking entre dos periodos |

### Barras agrupadas o paneles
Con más de tres series por categoría, las barras agrupadas se vuelven difíciles de leer. Es mejor separar en **paneles** (*small multiples*, Módulo 8) o elegir qué comparación es la principal.

### El top N
Con 40 productos, mostrar todos aplana la información. Se muestran los 10 primeros y, si importa, una barra "Otros" al final con el resto.
"""),
    L(3, 4, "3.4 Gráficos que conviene evitar (y sus reemplazos)", "lectura", r"""
### No son prohibidos, pero casi siempre hay algo mejor
| Gráfico | Problema | Mejor opción |
|---|---|---|
| **Circular con muchas porciones** | Comparamos mal ángulos y áreas | Barras ordenadas |
| **Anillo (donut)** | Igual que el circular, con menos referencia | Barras o una cifra grande |
| **3D** | Perspectiva que distorsiona las proporciones | El mismo gráfico en 2D |
| **Radar** | Difícil de leer, el área depende del orden de los ejes | Barras agrupadas o puntos |
| **Doble eje vertical** | La relación aparente depende de las escalas elegidas | Dos gráficos alineados, o índices base 100 |
| **Barras apiladas con muchas series** | Solo la primera serie tiene línea base común | Paneles o barras agrupadas |
| **Velocímetro** | Mucho espacio para un número | Tarjeta con valor, meta y una barra de progreso |
| **Nube de palabras** | Codifica frecuencia con tamaño de letra y largo de palabra | Barras de frecuencia |

### Por qué siguen apareciendo
Porque son llamativos y los programas los ofrecen. En exploración no hacen daño; en comunicación, cuestan precisión.

### Cuándo sí
- Un **circular** con dos partes ("el 72% de las ventas es presencial") es claro.
- Un **doble eje** puede servir para una audiencia técnica que entiende la convención, si se advierte que las escalas son arbitrarias.
- Un **mapa de calor** con muchas categorías es útil para ver patrones generales, aunque no para leer valores exactos.

La pregunta no es "¿está permitido?", sino "¿hay una forma más precisa de mostrar lo mismo?".
"""),
    L(3, 5, "3.5 Práctica: seis preguntas, seis gráficos", "practica", SETUP + r"""
### Enunciado
Con las ventas de Tienda Caribe, responde cada pregunta con el gráfico de su familia:
1. **Comparación:** ventas por ciudad (barras ordenadas).
2. **Distribución:** valor de cada venta (histograma).
3. **Relación:** precio del producto frente a unidades vendidas por producto (dispersión).
4. **Composición:** participación de cada canal en cada ciudad (barras apiladas al 100%).
5. **Evolución:** ventas mensuales (líneas).
6. Pasa las ventas mensuales por canal de formato ancho a largo con `melt`.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
ciudad = v.groupby("ciudad")["valor"].sum().sort_values()
prod = v.groupby("producto_id").agg(precio=("precio", "first"), unidades=("cantidad", "sum"))
comp = v.pivot_table(index="ciudad", columns="canal", values="valor", aggfunc="sum")
comp = comp.div(comp.sum(axis=1), axis=0)
mes = v.groupby(v["fecha"].dt.month)["valor"].sum()
print(f"Ciudad con más ventas: {ciudad.idxmax()} ({ciudad.max():,.0f}) | con menos: {ciudad.idxmin()} ({ciudad.min():,.0f})")
print(f"Valor de la venta: mediana {v['valor'].median():,.0f}, media {v['valor'].mean():,.0f}, máximo {v['valor'].max():,.0f}")
print(f"Correlación precio–unidades por producto: {prod['precio'].corr(prod['unidades']):.3f}")
print("Participación de la tienda física por ciudad (%):", (100 * comp["Tienda"]).round(1).to_dict())
ancho = v.pivot_table(index=v["fecha"].dt.month, columns="canal", values="valor", aggfunc="sum")
largo = ancho.reset_index().melt(id_vars="fecha", var_name="canal", value_name="ventas")
print(f"Formato ancho: {ancho.shape} → formato largo: {largo.shape}")

fig, ax = plt.subplots(2, 3, figsize=(15, 8))
ax[0, 0].barh(ciudad.index, ciudad / 1e6, color="#2563eb"); ax[0, 0].set_title("Comparación: ventas por ciudad (M)")
ax[0, 1].hist(v["valor"] / 1000, bins=40, color="#2563eb"); ax[0, 1].set_title("Distribución: valor de la venta (miles)")
ax[0, 2].scatter(prod["precio"] / 1000, prod["unidades"], color="#2563eb"); ax[0, 2].set_title("Relación: precio (miles) y unidades")
izq = np.zeros(len(comp))
for canal, col in zip(comp.columns, ["#93c5fd", "#2563eb", "#1e3a8a"]):
    ax[1, 0].barh(comp.index, comp[canal], left=izq, color=col, label=canal); izq += comp[canal].values
ax[1, 0].legend(fontsize=8); ax[1, 0].set_title("Composición: canal por ciudad")
ax[1, 1].plot(mes.index, mes / 1e6, marker="o", color="#2563eb"); ax[1, 1].set_title("Evolución: ventas mensuales (M)")
for canal, g in largo.groupby("canal"):
    ax[1, 2].plot(g["fecha"], g["ventas"] / 1e6, label=canal)
ax[1, 2].legend(fontsize=8); ax[1, 2].set_title("Formato largo: una línea por canal")
plt.tight_layout(); plt.show()
```

**Interpretación:** cada pregunta tiene su forma. Las barras ordenadas muestran que Bogotá vende 4,5 veces lo de Cali (48,6 frente a 10,8 millones). El histograma revela una distribución sesgada a la derecha: la mediana de una venta es 22.000 pesos y la media 28.368, empujada por pocas ventas grandes de hasta 141.000. La dispersión muestra que el precio de un producto casi no se relaciona con las unidades que vende (correlación de 0,027). Las barras apiladas al 100% muestran que la tienda física aporta entre 52,6% (Cartagena) y 58,9% (Santa Marta) en todas las ciudades. La serie mensual deja ver los picos de junio y diciembre. Pasar las ventas por canal de formato ancho (12 × 3) a largo (36 filas) es lo que permite asignar "canal" al color con una sola instrucción.
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("Para mostrar cómo se distribuyen los salarios conviene un:", ["Circular", "Histograma", "Gráfico de líneas", "Mapa"], 1, ""),
        Q("En formato largo (tidy) cada fila es:", ["Una variable", "Una observación", "Un gráfico", "Un mes"], 1, ""),
        Q("Las barras de un gráfico de barras deben:", ["Empezar en cero", "Tener colores distintos", "Ser 3D", "Estar en orden alfabético siempre"], 0, ""),
        Q("Para ver el cambio de ranking entre dos años conviene un:", ["Radar", "Slope chart", "Circular", "Velocímetro"], 1, ""),
        Q("El color en tono (rojo, azul, verde) es más adecuado para variables:", ["Continuas", "Categóricas sin orden", "Temporales", "Ordinales"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4 (Básico): El Color con Intención", [
    L(4, 1, "4.1 Tres tipos de paletas", "lectura", r"""
### Cada tipo de dato, su paleta
| Paleta | Para | Ejemplo |
|---|---|---|
| **Cualitativa** | Categorías sin orden | Ciudades, canales: tonos distintos con luminosidad parecida |
| **Secuencial** | Cantidades de menor a mayor | Ventas por departamento: de claro a oscuro en un tono |
| **Divergente** | Desviaciones de un punto medio con significado | Variación frente al año anterior: rojo (cae) – blanco (0) – azul (sube) |

Usar una paleta de colores distintos (arcoíris) para una cantidad continua es uno de los errores más comunes: el ojo percibe "saltos" donde cambia el tono y no ve orden.

### El problema del arcoíris (jet)
La paleta arcoíris no es perceptualmente uniforme: pasos iguales en los datos no se ven como pasos iguales en el color, el amarillo parece más claro que el resto y crea bordes falsos. Por eso matplotlib cambió en 2015 su mapa de color por defecto de *jet* a **viridis**, diseñado para ser perceptualmente uniforme, legible en escala de grises y apto para daltonismo.

### Paletas recomendadas
- **Cualitativas:** *Okabe-Ito* (apta para daltonismo), *Tableau 10*, *ColorBrewer Set2*.
- **Secuenciales:** *viridis*, *cividis*, *Blues*, *Greens*.
- **Divergentes:** *RdBu*, *PuOr*, *BrBG* de ColorBrewer.

ColorBrewer (Cynthia Brewer) fue diseñado originalmente para mapas y sigue siendo la referencia.

### Cuántos colores
Más allá de 6 u 8 tonos en una paleta cualitativa, las categorías dejan de distinguirse. Si hay más, se agrupan, se resaltan solo algunas o se pasa a paneles.
"""),
    L(4, 2, "4.2 Color para resaltar y para dar coherencia", "lectura", r"""
### La estrategia gris + resalte
La forma más efectiva de usar el color en un gráfico de comunicación:
1. Todo en gris medio.
2. El dato o la serie del mensaje en un color fuerte.
3. Opcionalmente, un segundo color para un contraste ("nuestra empresa" frente a "el promedio del sector").

El resultado: el lector va directo a lo importante y el resto queda como contexto.

### Color con significado
- **Semántico:** rojo para pérdidas o alertas, verde para crecimiento, en contextos financieros. Cuidado: en algunas culturas y mercados (por ejemplo, las bolsas de China) los significados se invierten.
- **De marca:** los colores de la organización para "nosotros", grises para la competencia.
- **Coherente:** si "Web" es naranja en el primer gráfico, es naranja en todos. Cambiarlo obliga a releer leyendas.

### El texto también es color
- Un subtítulo con palabras coloreadas como las series reemplaza la leyenda: "Las ventas **web** crecieron más que las de **tienda**".
- Las etiquetas de los datos resaltados pueden ir en el mismo color de la serie.

### Errores frecuentes
- Usar el color solo porque el programa lo asigna.
- Colores muy saturados para el fondo o para áreas grandes: cansan.
- Rojo y verde como única diferencia entre dos series (ver daltonismo, 4.3).
- Demasiados colores de resalte: si todo resalta, nada resalta.
"""),
    L(4, 3, "4.3 Accesibilidad: daltonismo y contraste", "lectura", r"""
### Cuántas personas
Alrededor del **8% de los hombres** y del **0,5% de las mujeres** de ascendencia europea tienen algún tipo de deficiencia en la visión de los colores; la más común es la dificultad para distinguir el rojo del verde (deuteranomalía y protanomalía). En un salón de 40 personas, lo más probable es que alguien no vea la diferencia entre la serie roja y la verde.

### Cómo diseñar para todos
1. **No depender solo del color:** sumar forma de marcador, tipo de línea o etiqueta directa.
2. **Usar paletas aptas:** Okabe-Ito, viridis, cividis, o pares azul–naranja en lugar de rojo–verde.
3. **Variar la luminosidad:** dos colores con distinta claridad se distinguen incluso sin percibir el tono.
4. **Probar el gráfico:** simuladores de daltonismo (Coblis, Color Oracle) o convertirlo a escala de grises.

### Contraste del texto
Las pautas de accesibilidad web **WCAG 2.1** piden una relación de contraste mínima de **4,5 : 1** entre texto normal y fondo (3 : 1 para texto grande). El contraste se calcula a partir de la luminancia relativa $L$ de cada color:
$$\text{contraste} = \frac{L_{claro} + 0{,}05}{L_{oscuro} + 0{,}05}$$
El gris claro sobre blanco que se ve "elegante" en pantalla muchas veces no cumple.

### Texto alternativo
En documentos digitales y páginas web, cada gráfico necesita una descripción para lectores de pantalla: qué muestra y cuál es la conclusión, no "gráfico de barras azul".
"""),
    L(4, 4, "4.4 Color en Python, R y Power BI", "lectura", r"""
### Python
```python
import matplotlib.pyplot as plt
plt.bar(x, y, color="#9ca3af")                      # un color
colores = ["#2563eb" if c == "Café" else "#9ca3af" for c in categorias]
plt.scatter(x, y, c=z, cmap="viridis")              # mapa de color continuo
import seaborn as sns
sns.color_palette("colorblind")                      # paleta apta para daltonismo
```
Un **mapa de color** (*colormap*) asigna colores a valores continuos; con `vmin`, `vmax` y `TwoSlopeNorm` se fija el punto medio de una paleta divergente en cero.

### R (ggplot2)
```r
ggplot(df, aes(ciudad, ventas, fill = destacado)) + geom_col() +
  scale_fill_manual(values = c("TRUE" = "#2563eb", "FALSE" = "grey70"), guide = "none")
scale_fill_viridis_c()                 # continua
scale_fill_brewer(palette = "Set2")    # cualitativa
scale_fill_distiller(palette = "RdBu") # divergente
```

### Power BI
- **Formato > Colores de datos** para asignar colores por categoría.
- **Formato condicional > Color de fondo o de fuente** con escala de colores (secuencial o divergente con punto medio).
- **Temas** (archivo JSON) para fijar la paleta de toda la organización y mantener coherencia entre informes.

### Códigos de color
Los colores se especifican en hexadecimal (`#2563eb`), RGB (`rgb(37, 99, 235)`) o HSL. Guardar la paleta del curso o de la organización en un solo lugar (una lista en Python, un tema en Power BI) evita inconsistencias.
"""),
    L(4, 5, "4.5 Práctica: contraste y paletas", "practica", SETUP + r"""
### Enunciado
1. Programa la fórmula de contraste de WCAG y calcula el contraste de estos pares texto/fondo: negro sobre blanco, gris `#9ca3af` sobre blanco, gris `#6b7280` sobre blanco, blanco sobre azul `#2563eb` y amarillo `#facc15` sobre blanco. ¿Cuáles cumplen 4,5 : 1?
2. Convierte a escala de grises (luminancia) los pares rojo `#dc2626` / verde `#16a34a` y azul `#2563eb` / naranja `#f97316`. ¿Cuál par se distingue mejor sin color?
3. Grafica las ventas mensuales por ciudad con la paleta por defecto y con gris + resalte en Bogotá.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
def lin(c):
    c = c / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def luminancia(hexa):
    r, g, b = (int(hexa.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    return float(0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b))
def contraste(a, b):
    la, lb = sorted([luminancia(a), luminancia(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

pares = {"negro / blanco": ("#000000", "#ffffff"), "gris 9ca3af / blanco": ("#9ca3af", "#ffffff"),
         "gris 6b7280 / blanco": ("#6b7280", "#ffffff"), "blanco / azul 2563eb": ("#ffffff", "#2563eb"),
         "amarillo facc15 / blanco": ("#facc15", "#ffffff")}
for nombre, (t, f) in pares.items():
    c = contraste(t, f)
    print(f"{nombre:26s} contraste {c:5.2f} : 1  {'cumple' if c >= 4.5 else 'NO cumple'} 4,5 : 1")
for a, b, n in [("#dc2626", "#16a34a", "rojo/verde"), ("#2563eb", "#f97316", "azul/naranja")]:
    print(f"Luminancia {n}: {luminancia(a):.3f} vs {luminancia(b):.3f} | diferencia {abs(luminancia(a) - luminancia(b)):.3f}")

v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
t = v.pivot_table(index=v["fecha"].dt.month, columns="ciudad", values="valor", aggfunc="sum") / 1e6
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 4.5), sharey=True)
t.plot(ax=a1); a1.set_title("Por defecto: seis colores compiten")
for c in t.columns:
    a2.plot(t.index, t[c], color="#2563eb" if c == "Bogotá" else "#d1d5db", lw=3 if c == "Bogotá" else 1.5)
a2.text(12.2, t["Bogotá"].iloc[-1], "Bogotá", color="#2563eb", va="center", fontweight="bold")
a2.set_title("Gris + resalte: Bogotá lidera todo el año"); a1.set_ylabel("Millones")
plt.tight_layout(); plt.show()
```

**Interpretación:** solo tres de los cinco pares cumplen el mínimo de 4,5 : 1: negro sobre blanco (21 : 1), el gris oscuro `#6b7280` (4,83 : 1) y el blanco sobre azul (5,17 : 1). El gris claro `#9ca3af`, muy usado en diseños "elegantes", llega apenas a 2,54 : 1, y el amarillo sobre blanco a 1,53 : 1: sirven para elementos decorativos, no para texto. En escala de grises, el par azul–naranja se separa más (diferencia de luminancia de 0,171) que el rojo–verde (0,101), y además no depende de la distinción rojo–verde que falla en el daltonismo más común. El gráfico con gris y un solo color responde de inmediato quién lidera; el de seis colores obliga a buscar en la leyenda.
"""),
    quiz(4, 6, "Quiz Módulo 4", [
        Q("Para mostrar la variación frente al año anterior (con caídas y subidas) conviene una paleta:", ["Cualitativa", "Secuencial", "Divergente", "Arcoíris"], 2, ""),
        Q("matplotlib reemplazó el mapa de color jet por viridis porque viridis:", ["Es más brillante", "Es perceptualmente uniforme y apto para daltonismo", "Tiene más colores", "Es rojo y verde"], 1, ""),
        Q("La relación de contraste mínima de WCAG para texto normal es:", ["2 : 1", "3 : 1", "4,5 : 1", "10 : 1"], 2, ""),
        Q("Para que un gráfico sea legible para personas con daltonismo conviene:", ["Usar rojo y verde", "No depender solo del color", "Usar más colores", "Usar 3D"], 1, ""),
        Q("La estrategia 'gris + resalte' consiste en:", ["Todo en colores vivos", "Todo en gris y lo importante en color", "Fondos grises", "Solo escala de grises"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 5
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5 (Básico): Fundamentos de Matplotlib", [
    L(5, 1, "5.1 Anatomía de una figura", "lectura", r"""
### Figura y ejes
En matplotlib todo gráfico vive en una **figura** (`Figure`), el lienzo, que contiene uno o varios **ejes** (`Axes`), cada uno un gráfico con su sistema de coordenadas.
```python
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4))   # una figura con un eje, 8 × 4 pulgadas
ax.plot(meses, ventas)
ax.set_title("Ventas mensuales")
ax.set_xlabel("Mes"); ax.set_ylabel("Millones")
plt.show()
```

### Las partes de un eje
| Elemento | Se controla con |
|---|---|
| Título | `ax.set_title()` |
| Etiquetas de los ejes | `ax.set_xlabel()`, `ax.set_ylabel()` |
| Límites | `ax.set_xlim()`, `ax.set_ylim()` |
| Marcas y sus etiquetas | `ax.set_xticks()`, `ax.tick_params()` |
| Bordes del área (*spines*) | `ax.spines["top"].set_visible(False)` |
| Cuadrícula | `ax.grid(axis="y", alpha=0.3)` |
| Leyenda | `ax.legend()` |
| Texto y anotaciones | `ax.text()`, `ax.annotate()` |

### Dos estilos de programación
- **Interfaz pyplot** (`plt.plot`, `plt.title`): rápida, actúa sobre el "eje actual".
- **Orientada a objetos** (`fig, ax = plt.subplots()`, `ax.plot`): explícita, la recomendada cuando hay varios gráficos o se quiere control fino.

En este curso usamos la orientada a objetos.

### Varios gráficos
`plt.subplots(2, 3)` crea una cuadrícula de 2 × 3 ejes; `sharex=True` y `sharey=True` comparten escalas, lo que es indispensable para comparar paneles honestamente.
"""),
    L(5, 2, "5.2 Los gráficos básicos en código", "lectura", r"""
### Las funciones principales
| Gráfico | Función |
|---|---|
| Líneas | `ax.plot(x, y)` |
| Barras verticales / horizontales | `ax.bar(x, h)`, `ax.barh(y, w)` |
| Dispersión | `ax.scatter(x, y, s=tamaño, c=color)` |
| Histograma | `ax.hist(datos, bins=30)` |
| Caja | `ax.boxplot(listas)` |
| Área | `ax.fill_between(x, y1, y2)` |
| Línea horizontal o vertical | `ax.axhline(y)`, `ax.axvline(x)` |
| Rango sombreado | `ax.axvspan(x1, x2, alpha=0.1)` |

### Parámetros que se repiten
- `color`: un color (`"#2563eb"`) o una lista, uno por elemento.
- `alpha`: transparencia de 0 a 1 (útil con muchos puntos superpuestos).
- `lw` (*linewidth*), `ls` (*linestyle*: `"-"`, `"--"`, `":"`), `marker` (`"o"`, `"s"`, `"^"`).
- `label`: el nombre de la serie para la leyenda.
- `zorder`: qué se dibuja encima.

### Con pandas
```python
df.plot(x="mes", y="ventas")                      # líneas
df.groupby("ciudad")["ventas"].sum().plot.barh()   # barras
df["valor"].plot.hist(bins=40)                      # histograma
```
`df.plot` devuelve un eje de matplotlib, así que después se puede seguir personalizando con `ax.set_title`, etc.

### Guardar
`fig.savefig("ventas.png", dpi=200, bbox_inches="tight")` guarda en alta resolución sin márgenes sobrantes; en formato `.svg` o `.pdf` el gráfico es vectorial y no pierde calidad al ampliarse.
"""),
    L(5, 3, "5.3 Personalizar: del gráfico por defecto al gráfico de informe", "lectura", r"""
### Los cinco pasos del "makeover"
1. **Quitar** bordes superior y derecho, cuadrícula fuerte y leyenda innecesaria.
2. **Ordenar** las categorías.
3. **Resaltar** lo importante con color; el resto en gris.
4. **Etiquetar** directamente los valores o las series.
5. **Titular** con la conclusión y agregar la fuente.

### En código
```python
fig, ax = plt.subplots(figsize=(8, 4))
orden = ventas.sort_values()
colores = ["#2563eb" if c == orden.idxmax() else "#9ca3af" for c in orden.index]
ax.barh(orden.index, orden.values, color=colores)
for i, v in enumerate(orden.values):
    ax.text(v, i, f" {v:,.1f} M", va="center")
for s in ("top", "right", "bottom"):
    ax.spines[s].set_visible(False)
ax.set_xticks([])
ax.set_title("Bogotá concentra la mayor parte de las ventas", loc="left", fontweight="bold")
fig.text(0.01, -0.02, "Fuente: Tienda Caribe, ventas de 2025", fontsize=8, color="gray")
```

### Estilos globales
`plt.rcParams` cambia los valores por defecto para todos los gráficos de una sesión:
```python
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 11, "axes.titleweight": "bold"})
```
También existen hojas de estilo (`plt.style.use("seaborn-v0_8-whitegrid")`) y se pueden crear propias.

### Formato de números
`matplotlib.ticker.FuncFormatter` controla cómo se muestran los números de los ejes, por ejemplo en millones con separador de miles colombiano.
"""),
    L(5, 4, "5.4 Anotaciones: guiar la lectura", "lectura", r"""
### Por qué anotar
Una anotación responde la pregunta que el lector se hace al ver un pico, una caída o un dato raro: "¿qué pasó ahí?". Es la forma más directa de convertir un gráfico en una historia (Módulo 14).

### Tipos de anotación
| Tipo | Ejemplo | Código |
|---|---|---|
| Texto junto al dato | "Pico de diciembre: 21,5 M" | `ax.annotate(texto, xy=(x, y), xytext=(x2, y2), arrowprops=dict(arrowstyle="->"))` |
| Línea de referencia | Meta, promedio, umbral | `ax.axhline(meta, ls="--")` |
| Periodo sombreado | Pandemia, campaña, temporada | `ax.axvspan(inicio, fin, alpha=0.1)` |
| Etiqueta de serie | Nombre al final de cada línea | `ax.text(x_final, y_final, "Web")` |

### Buenas prácticas
- Pocas anotaciones: dos o tres por gráfico, en lo que importa.
- Texto corto, en el mismo idioma y tono del informe.
- Cerca del dato, sin tapar otros datos.
- Flechas solo cuando la distancia lo exige.

### Contexto que cambia la lectura
Una caída del 30% en un mes se lee distinto si una anotación dice "cierre por inventario". Sin el contexto, el lector inventa su propia explicación, y probablemente sea otra.
"""),
    L(5, 5, "5.5 Práctica: el makeover de un gráfico", "practica", SETUP + r"""
### Enunciado
1. Grafica las ventas mensuales de Tienda Caribe con los valores por defecto de matplotlib.
2. Haz el makeover: quita bordes, agrega la línea del promedio, resalta el mes máximo, anota el pico, formatea el eje en millones y escribe un título con la conclusión.
3. ¿Cuánto es el pico frente al promedio mensual? ¿Qué meses están por encima del promedio?

```python
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id")
v["valor"] = v["cantidad"] * v["precio"]
mes = v.groupby(v["fecha"].dt.month)["valor"].sum()
prom = mes.mean()
print(f"Promedio mensual: {prom:,.0f} | mes máximo: {mes.idxmax()} con {mes.max():,.0f} ({mes.max() / prom - 1:+.1%} frente al promedio)")
print("Meses por encima del promedio:", list(mes[mes > prom].index))

nombres = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 4.5))
a1.plot(mes.index, mes.values); a1.set_title("Por defecto")
a2.plot(nombres, mes.values / 1e6, color="#9ca3af", lw=2)
a2.scatter(nombres, mes.values / 1e6, color=["#2563eb" if m == mes.idxmax() else "#9ca3af" for m in mes.index], zorder=3, s=50)
a2.axhline(prom / 1e6, ls="--", color="#6b7280", lw=1)
a2.text(0, prom / 1e6 + 0.25, f"Promedio: {prom / 1e6:.1f} M".replace(".", ","), color="#6b7280", fontsize=9)
a2.annotate(f"Diciembre: {mes.max() / 1e6:.1f} M".replace(".", ","), xy=(11, mes.max() / 1e6), xytext=(7.3, mes.max() / 1e6 - 1),
            arrowprops=dict(arrowstyle="->", color="#2563eb"), color="#2563eb", fontweight="bold")
a2.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f} M"))
for s in ("top", "right"):
    a2.spines[s].set_visible(False)
a2.set_title("Diciembre supera en 52% al promedio mensual", loc="left", fontweight="bold")
plt.tight_layout(); plt.show()
```

**Interpretación:** el promedio mensual es de 14,18 millones y diciembre llega a 21,52, un 51,7% por encima; junio y diciembre son los únicos meses sobre el promedio. El gráfico por defecto muestra la misma información, pero el lector tiene que descubrir solo qué mirar. El makeover hace ese trabajo por él: la línea del promedio da la referencia, el color resalta el pico, la anotación da la cifra y el título dice la conclusión. Ningún dato cambió; cambió la facilidad de leerlo.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("En matplotlib, el lienzo que contiene uno o varios gráficos es la:", ["Axes", "Figure", "Spine", "Legend"], 1, ""),
        Q("Para que varios paneles se comparen honestamente conviene:", ["Escalas distintas", "sharex/sharey=True", "Colores distintos", "3D"], 1, ""),
        Q("ax.axhline(meta, ls='--') sirve para:", ["Dibujar una línea de referencia horizontal", "Cambiar el título", "Guardar la figura", "Crear un histograma"], 0, ""),
        Q("Guardar en .svg o .pdf produce un gráfico:", ["Más pesado y pixelado", "Vectorial, que no pierde calidad al ampliarlo", "En blanco y negro", "Interactivo"], 1, ""),
        Q("Una buena anotación:", ["Explica un dato importante cerca de él", "Cubre los datos", "Repite el título", "Se pone en todos los puntos"], 0, ""),
    ]),
])

MODULES = [M1, M2, M3, M4, M5]
