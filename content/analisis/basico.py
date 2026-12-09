"""Nivel básico: Módulos 1 a 5 (el oficio, Python y NumPy, pandas, lectura de datos y limpieza)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 1
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1 (Básico): El Oficio del Análisis de Datos", [
    L(1, 1, "1.1 ¿Qué hace un analista de datos?", "lectura", r"""
### Definición
El **análisis de datos** es el proceso de inspeccionar, limpiar, transformar y modelar datos para encontrar información útil, sacar conclusiones y apoyar decisiones. La palabra clave es **decisiones**: un análisis que no cambia ni confirma ninguna decisión es un ejercicio, no un análisis.

### Cuatro preguntas, cuatro tipos de análisis
| Tipo | Pregunta | Ejemplo en una cadena de tiendas |
|---|---|---|
| **Descriptivo** | ¿Qué pasó? | Las ventas de noviembre fueron 13,2 millones |
| **Diagnóstico** | ¿Por qué pasó? | Cayeron porque se agotó el café en Bogotá |
| **Predictivo** | ¿Qué va a pasar? | En diciembre se venderán unos 22 millones |
| **Prescriptivo** | ¿Qué deberíamos hacer? | Subir el inventario de café 40% antes del 1 de diciembre |

La mayor parte del trabajo diario de un analista es descriptivo y diagnóstico. El predictivo y el prescriptivo se apoyan en esa base: un pronóstico construido sobre datos mal entendidos es una adivinanza con decimales.

### Analista, científico e ingeniero de datos
| Rol | Foco | Herramientas típicas |
|---|---|---|
| Analista de datos | Responder preguntas del negocio con los datos disponibles | SQL, Excel, Python, Power BI |
| Científico de datos | Construir modelos predictivos y experimentos | Python, R, aprendizaje automático |
| Ingeniero de datos | Construir y mantener las tuberías que mueven y almacenan los datos | SQL, Spark, nubes, orquestadores |

Los límites son difusos y en las empresas pequeñas una misma persona hace los tres papeles.

### La regla del 80/20 del oficio
Las encuestas a profesionales repiten una cifra: buena parte del tiempo (a menudo más de la mitad) se va en **conseguir, entender y limpiar los datos**, no en analizarlos. Por eso este curso dedica varios módulos a esas tareas: son las que separan un análisis confiable de uno que se cae en la primera pregunta del gerente.
"""),
    L(1, 2, "1.2 El ciclo de un proyecto: CRISP-DM", "lectura", r"""
### Un método para no perderse
**CRISP-DM** (*Cross-Industry Standard Process for Data Mining*, 1999–2000) sigue siendo el marco más usado para organizar proyectos de datos. Tiene seis fases que se recorren en ciclos, no en línea recta:

1. **Entender el negocio:** ¿qué decisión se quiere apoyar?, ¿cómo se medirá el éxito?, ¿qué restricciones hay?
2. **Entender los datos:** qué fuentes existen, qué significa cada campo, qué calidad tienen.
3. **Preparar los datos:** limpiar, integrar, transformar. Suele ser la fase más larga.
4. **Modelar:** desde una tabla dinámica hasta un modelo estadístico, según la pregunta.
5. **Evaluar:** ¿el resultado responde la pregunta del negocio?, ¿es confiable?
6. **Desplegar:** convertir el resultado en un informe, un tablero, una regla o un proceso.

### Volver atrás es normal
Al explorar los datos (fase 2) se descubre que la pregunta (fase 1) no se puede responder tal como estaba planteada; al evaluar (fase 5) aparece un error de limpieza (fase 3). Un buen analista **espera** esos regresos y los documenta.

### Otros marcos
- **OSEMN:** obtener, depurar (*scrub*), explorar, modelar, interpretar (*iNterpret*).
- **El ciclo de Wickham** (*R for Data Science*): importar, ordenar, y luego un ciclo de transformar, visualizar y modelar, y al final comunicar.

Todos dicen lo mismo con distintas palabras: empezar por la pregunta, invertir en entender y preparar los datos, y terminar comunicando algo útil.
"""),
    L(1, 3, "1.3 De la pregunta de negocio a la pregunta de datos", "lectura", r"""
### La pregunta mal planteada
"Quiero ver las ventas" no es una pregunta: es una petición de tabla. El analista debe convertirla en algo que se pueda responder y que lleve a una decisión.

| Petición inicial | Pregunta analítica |
|---|---|
| "Quiero ver las ventas" | ¿Qué categorías explican la caída de 8% en ventas de noviembre frente a octubre, por ciudad? |
| "¿Cómo van los clientes?" | ¿Qué porcentaje de los clientes que compraron por primera vez en enero volvió a comprar en los tres meses siguientes? |
| "¿Funciona la campaña?" | ¿La tasa de conversión de quienes recibieron el cupón es mayor que la de un grupo comparable que no lo recibió? |

### Preguntas que conviene hacer al solicitante
- ¿Qué decisión va a tomar con este resultado?
- ¿Qué haría distinto si el resultado fuera A o fuera B?
- ¿Para cuándo lo necesita y con qué nivel de precisión?
- ¿Quién más va a usar el resultado?

### Indicadores (KPI)
Un **indicador clave de desempeño** convierte un objetivo en un número que se puede seguir. Un buen KPI es:
- **Definido sin ambigüedad:** "cliente activo = compró al menos una vez en los últimos 90 días".
- **Accionable:** alguien puede hacer algo para moverlo.
- **Comparable:** contra una meta, el periodo anterior o un grupo de referencia.

El criterio **SMART** (específico, medible, alcanzable, relevante, con tiempo) ayuda a redactar metas, no indicadores: la meta es "subir la retención a 40% en el primer semestre"; el indicador es "tasa de retención a 90 días".

### Cuidado con la ley de Goodhart
"Cuando una medida se convierte en objetivo, deja de ser una buena medida." Si a un equipo de ventas se le premia solo por el número de pedidos, puede partir un pedido grande en varios pequeños. Por eso los KPI se acompañan de indicadores de contrapeso (valor promedio del pedido, devoluciones).
"""),
    L(1, 4, "1.4 Herramientas y reproducibilidad", "lectura", r"""
### El ecosistema
| Herramienta | Fortaleza | Limitación |
|---|---|---|
| **Excel** | Rápido para tablas pequeñas, lo conoce todo el mundo | Poco reproducible, límite de 1.048.576 filas, errores silenciosos |
| **SQL** | El lenguaje de las bases de datos; procesa millones de filas en el servidor | No sirve para gráficas ni modelos complejos |
| **Python (pandas)** | Limpieza, transformación, automatización, modelos | Requiere programar |
| **R** | Estadística y gráficas de calidad | Menos usado fuera de la academia y la investigación |
| **Power BI, Tableau, Looker Studio** | Tableros interactivos para usuarios finales | Transformaciones complejas se vuelven difíciles |

En la práctica se combinan: SQL para extraer, Python para limpiar y analizar, una herramienta de BI para publicar.

### Por qué Python
Es gratuito, tiene la biblioteca de análisis tabular más usada (**pandas**) y sirve para todo el ciclo: leer de una base, limpiar, analizar, graficar y automatizar el informe del lunes.

### Reproducibilidad
Un análisis es **reproducible** si otra persona (o usted mismo dentro de seis meses) puede obtener los mismos resultados a partir de los mismos datos. Las reglas básicas:
1. **Nunca editar los datos originales a mano.** Toda transformación queda en código.
2. **Fijar la semilla** de cualquier proceso aleatorio.
3. **Registrar las versiones** de las bibliotecas (`requirements.txt`).
4. **Separar** datos originales, datos procesados, código y resultados en carpetas distintas.
5. **Documentar** las decisiones (por qué se excluyeron ciertos registros, qué significa cada variable).

Un caso que se cita mucho: el artículo de Reinhart y Rogoff (2010) sobre deuda pública y crecimiento tenía un error de rango en una hoja de Excel que excluía países; lo descubrió un estudiante que intentó reproducirlo (Herndon, Ash y Pollin, 2013).

### Cuadernos
Jupyter y Google Colab mezclan código, resultados y texto. Son ideales para explorar, pero el orden de ejecución de las celdas puede crear resultados imposibles de reproducir: antes de entregar, reinicie y ejecute todo de principio a fin.
"""),
    L(1, 5, "1.5 Práctica: primer contacto con una base de datos", "practica", SETUP + r"""
### Enunciado
La base `wage1` (Wooldridge) tiene datos de 526 trabajadores de Estados Unidos en 1976: salario por hora, años de educación, experiencia, antigüedad, sexo y otras características.
1. Carga la base y revisa sus dimensiones, sus primeras filas y los tipos de datos.
2. Calcula el resumen estadístico de salario, educación y experiencia.
3. Plantea una pregunta analítica y respóndela con una tabla: ¿cuánto gana en promedio una persona según su nivel de educación?

```python
import pandas as pd
import wooldridge as woo

df = woo.data("wage1")
print("Filas y columnas:", df.shape)
print("\nPrimeras columnas:", list(df.columns[:12]))
print(df[["wage", "educ", "exper", "tenure", "female"]].head())
print("\nTipos de datos:\n", df[["wage", "educ", "female"]].dtypes)
print("\nResumen:\n", df[["wage", "educ", "exper"]].describe().round(2))

df["nivel"] = pd.cut(df["educ"], [-1, 11, 12, 15, 18], labels=["Sin bachillerato", "Bachillerato", "Universidad incompleta", "Universidad o más"])
tabla = df.groupby("nivel", observed=True)["wage"].agg(["count", "mean", "median"]).round(2)
print("\nSalario por hora según educación:\n", tabla)
print(f"\nMujeres en la base: {df['female'].mean():.1%}")
```

**Interpretación:** la base tiene 526 personas y 24 variables. El salario promedio por hora es 5,90 dólares, con una mediana menor (4,65): la distribución es asimétrica, con pocos salarios muy altos. El salario sube con cada nivel educativo: quienes tienen universidad completa ganan en promedio más del doble que quienes no terminaron el bachillerato. Ojo: esta tabla describe, no explica; quienes estudian más también difieren en experiencia, ocupación y otras cosas (separar esos efectos es tarea de la econometría).
"""),
    quiz(1, 6, "Quiz Módulo 1", [
        Q("'¿Por qué cayeron las ventas en noviembre?' es una pregunta de análisis:", ["Descriptivo", "Diagnóstico", "Predictivo", "Prescriptivo"], 1, ""),
        Q("En CRISP-DM, la fase que suele tomar más tiempo es:", ["Entender el negocio", "Preparar los datos", "Desplegar", "Evaluar"], 1, ""),
        Q("Un buen KPI debe ser, entre otras cosas:", ["Lo más complejo posible", "Definido sin ambigüedad y accionable", "Secreto", "Distinto cada mes"], 1, ""),
        Q("La ley de Goodhart advierte que:", ["Los datos grandes son mejores", "Una medida que se vuelve objetivo deja de medir bien", "Excel es reproducible", "Los KPI no sirven"], 1, ""),
        Q("Una regla básica de reproducibilidad es:", ["Editar los datos originales a mano para corregirlos", "Dejar toda transformación en código", "No usar semillas", "Guardar solo los resultados"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2 (Básico): Python y NumPy para el Análisis", [
    L(2, 1, "2.1 Lo esencial de Python para analistas", "lectura", r"""
### Tipos básicos
| Tipo | Ejemplo | Uso |
|---|---|---|
| `int`, `float` | `3`, `4.75` | Números |
| `str` | `"Barranquilla"` | Texto |
| `bool` | `True`, `False` | Condiciones |
| `None` | `None` | Ausencia de valor |

### Colecciones
- **Lista:** secuencia ordenada y modificable. `ciudades = ["Bogotá", "Cali", "Medellín"]`
- **Tupla:** secuencia que no cambia. `coordenadas = (10.96, -74.78)`
- **Diccionario:** pares clave-valor. `precio = {"café": 18000, "leche": 5200}`
- **Conjunto:** elementos únicos. `set(["Cali", "Cali", "Bogotá"])` da `{"Cali", "Bogotá"}`

### Control de flujo
```
for ciudad in ciudades:
    if ciudad.startswith("B"):
        print(ciudad)
```

### Funciones
Una función empaqueta una tarea para no repetir código:
```
def variacion(actual, anterior):
    return (actual - anterior) / anterior
```
La regla práctica: si copia y pega el mismo bloque tres veces, conviértalo en función.

### Comprensiones
Crean listas o diccionarios en una línea:
```
cuadrados = [x ** 2 for x in range(10)]
precios_con_iva = {k: v * 1.19 for k, v in precio.items()}
```

### f-strings para reportar
`f"Ventas: {ventas:,.0f} | variación: {var:.1%}"` produce "Ventas: 13,186,000 | variación: -2.9%". En los informes en español conviene cambiar los separadores (lo haremos en el Módulo 16).

### Errores comunes al empezar
- Confundir `=` (asignar) con `==` (comparar).
- Olvidar que Python cuenta desde **0**: el primer elemento de una lista es `lista[0]`.
- La indentación no es estética: define qué código pertenece a un `for`, un `if` o una función.
"""),
    L(2, 2, "2.2 NumPy: arreglos y vectorización", "lectura", r"""
### Por qué NumPy
Las listas de Python son flexibles pero lentas para cálculos numéricos: cada elemento es un objeto independiente. Un **arreglo de NumPy** (`ndarray`) guarda números del mismo tipo en un bloque continuo de memoria, y las operaciones se ejecutan en código compilado. pandas está construido sobre esa idea.

### Crear arreglos
```
import numpy as np
precios = np.array([18000, 6500, 4500, 12000])
np.zeros(5); np.arange(0, 10, 2); np.linspace(0, 1, 11)
```

### Vectorización
En lugar de recorrer elemento por elemento:
```
con_iva = []
for p in precios:
    con_iva.append(p * 1.19)
```
se opera sobre todo el arreglo:
```
con_iva = precios * 1.19
```
Además de ser más corto, es entre decenas y cientos de veces más rápido con muchos datos (la práctica 2.5 lo mide).

### Funciones universales y agregaciones
`np.sqrt`, `np.log`, `np.exp` actúan elemento por elemento. `arr.sum()`, `arr.mean()`, `arr.std()`, `arr.max()`, `np.percentile(arr, 90)` resumen.

### Selección con condiciones
```
precios[precios > 10000]          # filtra
np.where(precios > 10000, "alto", "bajo")   # condicional vectorizado
```

### Matrices y ejes
En un arreglo de dos dimensiones (filas = tiendas, columnas = meses), `axis=0` opera **a lo largo de las filas** (un resultado por columna) y `axis=1` a lo largo de las columnas (un resultado por fila):
```
ventas.sum(axis=0)   # total por mes
ventas.sum(axis=1)   # total por tienda
```
"""),
    L(2, 3, "2.3 Broadcasting, tipos y valores faltantes", "lectura", r"""
### Broadcasting
NumPy permite operar arreglos de formas distintas si son compatibles. Restar a cada columna su media:
```
X = np.array([[1, 200], [2, 400], [3, 600]])
X - X.mean(axis=0)
```
`X.mean(axis=0)` tiene forma (2,) y se "estira" a cada una de las 3 filas. La regla: las dimensiones se comparan desde la derecha y deben ser iguales o una de ellas valer 1.

### Tipos de datos (dtype)
| dtype | Uso | Memoria por valor |
|---|---|---|
| `int64` | Enteros | 8 bytes |
| `float64` | Decimales | 8 bytes |
| `int8`, `int16`, `float32` | Versiones compactas | 1, 2, 4 bytes |
| `bool` | Verdadero/falso | 1 byte |

Elegir tipos más pequeños reduce la memoria (Módulo 15). Pero cuidado con el **desbordamiento**: un `int8` solo va de −128 a 127.

### El valor faltante: NaN
`np.nan` (*Not a Number*) representa un dato faltante en arreglos de decimales. Tiene un comportamiento que confunde al principio:
- Cualquier operación con `NaN` da `NaN`: `np.mean([1, np.nan, 3])` devuelve `nan`.
- `np.nan == np.nan` es `False`. Para detectarlo se usa `np.isnan()`.
- Las versiones `np.nanmean`, `np.nansum` ignoran los faltantes.

pandas maneja los faltantes de forma más cómoda (por defecto los ignora en las agregaciones), pero es importante saber que existen, porque **ignorar los faltantes es una decisión**, no un detalle técnico (Módulo 5).

### Precisión de los decimales
`0.1 + 0.2 == 0.3` es `False` en Python (y en Excel): los decimales se guardan en binario con pequeños errores de redondeo. Para comparar se usa `np.isclose(a, b)`; para dinero, se trabaja en centavos enteros o se redondea al final.
"""),
    L(2, 4, "2.4 Simulación y números aleatorios", "lectura", r"""
### Para qué simular
La simulación permite responder preguntas difíciles de calcular a mano: ¿qué tan probable es quedarse sin inventario?, ¿cuánto varía la ganancia si la demanda es incierta?, ¿cuántas encuestas necesito? También sirve para crear datos de prueba con propiedades conocidas, como los de Tienda Caribe en este curso.

### El generador moderno de NumPy
```
rng = np.random.default_rng(42)     # 42 es la semilla
rng.integers(1, 7, size=10)         # 10 lanzamientos de un dado
rng.normal(100, 15, size=1000)      # normal con media 100 y DE 15
rng.choice(["A", "B"], size=5, p=[0.7, 0.3])
rng.poisson(3, size=30)             # conteos
```
Con la misma semilla se obtienen siempre los mismos números: es lo que hace reproducible una simulación.

### Método de Monte Carlo
1. Definir las fuentes de incertidumbre y su distribución.
2. Simular miles de escenarios.
3. Calcular el resultado en cada escenario.
4. Resumir la distribución de resultados (promedio, percentiles, probabilidad de pérdida).

*Ejemplo:* una tienda vende en promedio 40 unidades diarias de café (con variación tipo Poisson) y tiene 1.300 unidades para 30 días. Simulando 10.000 meses se estima la probabilidad de quedarse sin café antes de fin de mes.

### Cuántas simulaciones
El error de una proporción estimada por simulación es aproximadamente $\sqrt{p(1-p)/n}$. Con 10.000 simulaciones y $p$ cerca de 0,1, el error es de unos 0,003: suficiente para la mayoría de decisiones.
"""),
    L(2, 5, "2.5 Práctica: vectorización y simulación de inventario", "practica", SETUP + r"""
### Enunciado
1. Mide cuánto tarda calcular el IVA de un millón de precios con un ciclo `for` y con NumPy.
2. Usa broadcasting para restar a cada columna de una matriz de ventas (4 tiendas × 3 meses) su promedio.
3. **Monte Carlo:** una tienda vende en promedio 40 unidades diarias de café (Poisson) y tiene 1.300 unidades para 30 días. Simula 10.000 meses y estima la probabilidad de agotarse y el inventario necesario para que esa probabilidad sea de 5%.

```python
import time
import numpy as np

rng = np.random.default_rng(7)
precios = rng.uniform(1000, 50000, 1_000_000)

t = time.perf_counter()
con_iva_lista = [p * 1.19 for p in precios]
t_for = time.perf_counter() - t
t = time.perf_counter()
con_iva = precios * 1.19
t_np = time.perf_counter() - t
print(f"Ciclo for: {t_for:.3f} s | NumPy: {t_np:.4f} s | NumPy es unas {t_for / t_np:.0f} veces más rápido")
print("¿Mismo resultado?", np.allclose(con_iva_lista, con_iva))

ventas = np.array([[120, 135, 150], [80, 90, 70], [200, 210, 260], [60, 65, 75]])
print("\nPromedio por mes:", ventas.mean(axis=0))
print("Total por tienda:", ventas.sum(axis=1))
print("Desviación frente al promedio del mes:\n", ventas - ventas.mean(axis=0))

dem = rng.poisson(40, size=(10_000, 30)).sum(axis=1)
p_agotar = (dem > 1300).mean()
print(f"\nDemanda mensual simulada: media {dem.mean():.1f} | DE {dem.std():.1f}")
print(f"Probabilidad de agotarse con 1.300 unidades: {p_agotar:.4f}")
print(f"Inventario para 5% de riesgo (percentil 95): {np.percentile(dem, 95):.0f} unidades")
```

**Interpretación:** el resultado es idéntico y NumPy es decenas o cientos de veces más rápido (el número exacto depende del computador). La demanda mensual promedio es 1.200 unidades con una desviación de unas 35: con 1.300 unidades, el riesgo de agotarse es muy bajo (cerca de 0,2%). Para un riesgo de 5% bastan unas 1.257 unidades, así que 1.300 unidades implican algo de inventario inmovilizado. La decisión depende del costo de quedarse sin café frente al de tenerlo guardado.
"""),
    quiz(2, 6, "Quiz Módulo 2", [
        Q("Para guardar el precio de cada producto por su nombre conviene un:", ["Lista", "Diccionario", "Conjunto", "Booleano"], 1, ""),
        Q("En una matriz de tiendas (filas) por meses (columnas), sum(axis=0) da:", ["El total por tienda", "El total por mes", "Un solo número", "Un error"], 1, ""),
        Q("np.mean([1, np.nan, 3]) devuelve:", ["2", "nan", "1,33", "Un error"], 1, ""),
        Q("Fijar la semilla del generador aleatorio sirve para:", ["Acelerar el cálculo", "Obtener siempre los mismos números", "Evitar los NaN", "Usar menos memoria"], 1, ""),
        Q("La vectorización consiste en:", ["Escribir ciclos for más cortos", "Operar sobre todo el arreglo a la vez", "Convertir a texto", "Usar listas"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3 (Básico): pandas, la Herramienta Central", [
    L(3, 1, "3.1 Series y DataFrames", "lectura", r"""
### Las dos estructuras
- Una **Series** es una columna con etiquetas (un índice). `pd.Series([18000, 6500], index=["café", "snack"])`
- Un **DataFrame** es una tabla: un conjunto de Series que comparten el mismo índice. Cada columna tiene un tipo de dato.

### Crear un DataFrame
```
df = pd.DataFrame({
    "producto": ["Café", "Leche", "Galletas"],
    "precio": [18000, 5200, 6500],
    "categoria": ["Café", "Lácteos", "Snacks"],
})
```

### Inspeccionar
| Método | Qué muestra |
|---|---|
| `df.shape` | Filas y columnas |
| `df.head()`, `df.tail()`, `df.sample(5)` | Algunas filas |
| `df.info()` | Columnas, tipos, no nulos y memoria |
| `df.describe()` | Resumen numérico |
| `df["col"].value_counts()` | Frecuencias de una variable |
| `df.dtypes` | Tipo de cada columna |

### El índice
Cada fila tiene una etiqueta. Por defecto es 0, 1, 2…, pero puede ser un código de cliente o una fecha. El índice sirve para alinear datos: si se suman dos Series, pandas suma los elementos **con la misma etiqueta**, no los que están en la misma posición. Es poderoso y es fuente de sorpresas si no se tiene presente.

### Tipos de datos en pandas
| Tipo | Contenido |
|---|---|
| `int64`, `float64` | Números |
| `str` | Texto (por defecto desde pandas 3.0) |
| `bool` | Verdadero/falso |
| `datetime64` | Fechas y horas |
| `category` | Pocas categorías repetidas (ahorra memoria) |

Una columna numérica que aparece como texto suele indicar un problema de datos (un "N/A" escrito a mano, una coma decimal): `df.dtypes` es lo primero que se revisa.
"""),
    L(3, 2, "3.2 Seleccionar y filtrar", "lectura", r"""
### Columnas
```
df["precio"]                  # una columna (Series)
df[["producto", "precio"]]    # varias columnas (DataFrame)
```

### Filas y columnas con loc e iloc
- `loc` usa **etiquetas**: `df.loc[5, "precio"]`, `df.loc[df["precio"] > 10000, ["producto", "precio"]]`
- `iloc` usa **posiciones**: `df.iloc[0:3, 1]`

Con `loc` el final de un rango **se incluye** (`df.loc[2:5]` trae 4 filas si el índice es 0, 1, 2…); con `iloc` **no** (`df.iloc[2:5]` trae 3). Es una fuente clásica de errores.

### Filtros booleanos
```
df[df["categoria"] == "Café"]
df[(df["precio"] > 5000) & (df["categoria"] != "Aseo")]
df[df["ciudad"].isin(["Barranquilla", "Cartagena"])]
df[df["precio"].between(5000, 10000)]
```
Se usan `&` (y), `|` (o) y `~` (no), con **paréntesis** alrededor de cada condición. Las palabras `and` y `or` de Python no funcionan con Series.

### query
Una sintaxis más legible para filtros largos:
```
df.query("precio > 5000 and categoria != 'Aseo'")
```

### Ordenar
```
df.sort_values("precio", ascending=False)
df.sort_values(["categoria", "precio"], ascending=[True, False])
df.nlargest(5, "precio")
```

### Contar y resumir lo filtrado
Una pregunta típica: ¿cuántos trabajadores ganan más de 10 dólares por hora y qué proporción son mujeres?
```
altos = df[df["wage"] > 10]
len(altos), altos["female"].mean()
```
"""),
    L(3, 3, "3.3 Crear y modificar columnas", "lectura", r"""
### Operaciones vectorizadas
```
df["precio_iva"] = df["precio"] * 1.19
df["margen"] = df["precio"] - df["costo"]
df["margen_pct"] = df["margen"] / df["precio"]
```

### Condiciones
```
df["tipo"] = np.where(df["precio"] > 10000, "Premium", "Estándar")
df["rango"] = pd.cut(df["precio"], bins=[0, 5000, 10000, np.inf], labels=["Bajo", "Medio", "Alto"])
df["cuartil"] = pd.qcut(df["ventas"], 4, labels=["Q1", "Q2", "Q3", "Q4"])
```
`cut` usa límites fijos; `qcut` usa cuantiles (grupos del mismo tamaño).

### Reemplazar y mapear
```
df["segmento"] = df["segmento"].map({"H": "Hogar", "E": "Empresa"})
df["ciudad"] = df["ciudad"].replace({"Bquilla": "Barranquilla"})
```
Con `map`, los valores que no están en el diccionario quedan como faltantes; con `replace`, se dejan como estaban.

### assign y encadenamiento
`assign` crea columnas y devuelve un DataFrame nuevo, lo que permite **encadenar** pasos de forma legible:
```
resultado = (df
    .query("precio > 0")
    .assign(precio_iva=lambda d: d["precio"] * 1.19)
    .sort_values("precio_iva", ascending=False)
)
```

### Renombrar y eliminar
```
df = df.rename(columns={"wage": "salario"})
df = df.drop(columns=["columna_vieja"])
```

### Evite apply cuando pueda
`df["x"].apply(funcion)` ejecuta una función de Python fila por fila: es cómodo pero lento. Casi siempre existe una alternativa vectorizada (`np.where`, `.str`, `.dt`, operaciones aritméticas).
"""),
    L(3, 4, "3.4 Copias, vistas y lo que cambió en pandas 3", "lectura", r"""
### pandas 3.0
La versión 3.0 (enero de 2026) es la primera versión mayor en casi tres años. Trae dos cambios que afectan código escrito para versiones anteriores.

### 1. Copy-on-Write (copiar al escribir)
Antes, el resultado de una selección podía ser una **vista** (que comparte memoria con el original) o una **copia**, y no siempre era predecible. Eso producía la famosa advertencia `SettingWithCopyWarning`. Desde pandas 3.0, **cualquier resultado de una selección se comporta como una copia**: modificarlo nunca cambia el DataFrame original.

Consecuencia práctica: la **asignación encadenada ya no funciona**.
```
df[df["ciudad"] == "Cali"]["precio"] = 0        # no hace nada en pandas 3
df.loc[df["ciudad"] == "Cali", "precio"] = 0    # forma correcta
```
La regla: para modificar un DataFrame, use **un solo** `loc` con la condición y la columna.

### 2. Tipo de texto dedicado (str)
Las columnas de texto ya no son de tipo `object` (que podía guardar cualquier cosa) sino de un tipo `str` propio, más rápido y que usa menos memoria (con PyArrow instalado). Código que preguntaba `df["col"].dtype == object` para detectar texto debe actualizarse; la forma robusta es `pd.api.types.is_string_dtype(df["col"])`.

### Otros detalles
- Las fechas pueden tener otra resolución (microsegundos en lugar de nanosegundos), lo que no afecta el uso diario.
- Se eliminaron funciones que llevaban tiempo marcadas como obsoletas.

### Cómo migrar
La recomendación oficial es actualizar primero a pandas 2.3, corregir todas las advertencias y luego pasar a 3.0. Si un código antiguo "deja de funcionar" sin error, sospeche de la asignación encadenada.

### Buenas prácticas que no cambian
- No modificar el DataFrame original durante la exploración: trabajar con `df_limpio = df.copy()` o con cadenas de `assign`.
- Revisar `df.dtypes` y `df.shape` después de cada paso importante.
"""),
    L(3, 5, "3.5 Práctica: explorar y transformar una base de salarios", "practica", SETUP + r"""
### Enunciado
Con `wage1`:
1. Selecciona salario, educación, experiencia, sexo y región. Renombra las columnas al español.
2. Filtra: ¿cuántas personas ganan más de 10 dólares por hora?, ¿qué proporción son mujeres?
3. Crea una columna de salario mensual (salario × 40 horas × 4,33 semanas) y otra de rango de experiencia.
4. Demuestra el cambio de pandas 3: intenta una asignación encadenada y luego la forma correcta con `loc`.
5. Muestra las 5 personas con mayor salario.

```python
import numpy as np
import pandas as pd
import wooldridge as woo

df = (woo.data("wage1")[["wage", "educ", "exper", "female", "northcen", "south", "west"]]
      .rename(columns={"wage": "salario", "educ": "educacion", "exper": "experiencia", "female": "mujer"}))
df["region"] = np.select([df.northcen == 1, df.south == 1, df.west == 1], ["Centro-norte", "Sur", "Oeste"], "Noreste")
df = df.drop(columns=["northcen", "south", "west"])
print(df.head(), "\n")

altos = df[df["salario"] > 10]
print(f"Ganan más de 10 USD/hora: {len(altos)} de {len(df)} ({len(altos) / len(df):.1%})")
print(f"Mujeres entre ellos: {altos['mujer'].mean():.1%} (en toda la base: {df['mujer'].mean():.1%})")

df = df.assign(salario_mes=lambda d: (d["salario"] * 40 * 4.33).round(0),
               rango_exp=lambda d: pd.cut(d["experiencia"], [-1, 5, 15, 30, 60], labels=["0–5", "6–15", "16–30", "Más de 30"]))
print("\nPersonas por rango de experiencia:\n", df["rango_exp"].value_counts().sort_index())

copia = df.copy()
copia[copia["region"] == "Sur"]["salario"] = 0          # asignación encadenada: no tiene efecto
print("\nSalarios en cero tras la asignación encadenada:", (copia["salario"] == 0).sum())
copia.loc[copia["region"] == "Sur", "salario"] = 0      # forma correcta
print("Salarios en cero con loc:", (copia["salario"] == 0).sum())

print("\nLos 5 salarios más altos:\n", df.nlargest(5, "salario")[["salario", "educacion", "experiencia", "mujer", "region"]])
print("\nSalario medio por región:\n", df.groupby("region")["salario"].mean().round(2).sort_values(ascending=False))
```

**Interpretación:** solo 52 de las 526 personas (9,9%) ganan más de 10 dólares por hora, y entre ellas apenas 15% son mujeres, frente a casi la mitad (48%) en toda la base: los salarios altos están muy concentrados en hombres. La asignación encadenada no cambia ningún valor (en pandas 3 la selección es una copia); con `loc` sí se modifican las filas del Sur, y la cifra coincide con el número de personas de esa región. Entre los 5 salarios más altos solo hay una mujer, y el salario medio más bajo está en el Sur (5,39 dólares frente a 6,61 en el Oeste).
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("df.loc[2:5] con índice 0, 1, 2… devuelve:", ["3 filas", "4 filas", "5 filas", "Un error"], 1, "loc incluye el final."),
        Q("Para filtrar con dos condiciones se escribe:", ["df[a and b]", "df[(cond1) & (cond2)]", "df[cond1, cond2]", "df.and(cond1, cond2)"], 1, ""),
        Q("En pandas 3, df[df.x > 0]['y'] = 1:", ["Modifica df", "No tiene efecto sobre df", "Elimina filas", "Produce un error siempre"], 1, ""),
        Q("pd.qcut divide una variable en grupos:", ["De límites fijos", "Del mismo tamaño (cuantiles)", "Al azar", "Por texto"], 1, ""),
        Q("Con map, un valor que no está en el diccionario queda como:", ["El valor original", "Faltante", "Cero", "Error"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4 (Básico): Obtener Datos: Archivos, Formatos y Fuentes Abiertas", [
    L(4, 1, "4.1 Archivos de texto: CSV y sus trampas", "lectura", r"""
### El formato más común
Un **CSV** es texto plano con una fila por registro y un separador entre columnas. Parece simple, pero tiene muchas variantes.

### Parámetros clave de read_csv
| Parámetro | Problema que resuelve |
|---|---|
| `sep=";"` | En Colombia y otros países con coma decimal, Excel guarda los CSV con punto y coma |
| `decimal=","` | Números como `4.500,75` |
| `thousands="."` | Separador de miles |
| `encoding="latin-1"` | Archivos antiguos de Windows: tildes y eñes que aparecen como `Ã±` |
| `dtype={"codigo": str}` | Códigos con ceros a la izquierda (`08001`, el código DANE de Barranquilla) que se perderían como número |
| `parse_dates=["fecha"]` y `dayfirst=True` | Fechas en formato día/mes/año |
| `na_values=["N/A", "-", "sin dato"]` | Formas en que alguien escribió "no hay dato" |
| `usecols`, `nrows` | Leer solo lo necesario de un archivo grande |

### El caso de los códigos DANE
Los códigos de departamento y municipio tienen ceros a la izquierda: Atlántico es `08` y Barranquilla `08001`. Si se leen como número, quedan `8` y `8001`, y luego no cruzan con otras tablas. **Los identificadores se leen siempre como texto**, aunque parezcan números.

### Codificación
UTF-8 es el estándar actual. Si un archivo muestra caracteres raros, pruebe `encoding="latin-1"` o `"cp1252"`. Al guardar para que Excel lo abra bien en español, use `encoding="utf-8-sig"`.

### Escribir
```
df.to_csv("resultado.csv", index=False, sep=";", decimal=",", encoding="utf-8-sig")
```
`index=False` evita una columna extra con el índice.
"""),
    L(4, 2, "4.2 Excel, JSON y Parquet", "lectura", r"""
### Excel
```
pd.read_excel("archivo.xlsx", sheet_name="Ventas", skiprows=3, usecols="A:F")
pd.read_excel("archivo.xlsx", sheet_name=None)   # todas las hojas en un diccionario
```
Los archivos de Excel "para humanos" traen títulos, celdas combinadas, totales y notas al pie. Hay que saltar filas, quitar totales y revisar que los encabezados queden bien. Requiere la biblioteca `openpyxl`.

Para escribir varias hojas:
```
with pd.ExcelWriter("informe.xlsx") as w:
    resumen.to_excel(w, sheet_name="Resumen")
    detalle.to_excel(w, sheet_name="Detalle", index=False)
```

### JSON
Es el formato de casi todas las API web. Tiene estructura anidada (objetos dentro de objetos):
```
{"pedido": 101, "cliente": {"id": "C01", "ciudad": "Cali"}, "items": [{"sku": "P1", "cant": 2}]}
```
`pd.json_normalize` aplana la estructura: `cliente.id`, `cliente.ciudad`. Con `record_path="items"` crea una fila por cada ítem del pedido.

### Parquet
Formato **columnar** y comprimido, el estándar en ingeniería de datos:
- Guarda los tipos de datos (las fechas siguen siendo fechas, los códigos siguen siendo texto).
- Ocupa mucho menos que un CSV y se lee mucho más rápido.
- Permite leer solo algunas columnas.
```
df.to_parquet("ventas.parquet"); pd.read_parquet("ventas.parquet", columns=["fecha", "valor"])
```
Requiere `pyarrow`. Para guardar resultados intermedios de un análisis, es mucho mejor que el CSV.

### ¿Qué formato usar?
| Necesidad | Formato |
|---|---|
| Intercambiar con cualquier persona | CSV |
| Entregar a usuarios de negocio | Excel |
| Datos de una API | JSON |
| Guardar datos procesados para seguir trabajando | Parquet |
"""),
    L(4, 3, "4.3 Bases de datos, API y datos abiertos", "lectura", r"""
### Bases de datos
La mayoría de los datos de una empresa están en bases relacionales (PostgreSQL, SQL Server, MySQL, Oracle) o en almacenes en la nube (BigQuery, Snowflake). Desde Python:
```
import sqlite3
con = sqlite3.connect("tienda.db")
df = pd.read_sql("SELECT * FROM ventas WHERE fecha >= '2025-01-01'", con)
```
Para otros motores se usa SQLAlchemy con el controlador de cada base. La regla: **filtrar y agregar en la base** y traer a Python solo lo necesario (Módulo 8).

### API
Una API web entrega datos en respuesta a una solicitud HTTP, casi siempre en JSON:
```
import requests
r = requests.get(url, params={"$limit": 1000})
datos = pd.DataFrame(r.json())
```
Cuidados: límites de solicitudes, paginación (los datos llegan por partes), claves de acceso (nunca escritas en el código ni subidas a GitHub).

### Datos abiertos en Colombia
| Fuente | Qué ofrece |
|---|---|
| **datos.gov.co** | Portal nacional de datos abiertos, con API (plataforma Socrata) |
| **DANE** | Censos, encuestas (GEIH, ECV), estadísticas vitales, microdatos |
| **Banco de la República** | Tasas de cambio, inflación, tasas de interés, series históricas |
| **SIVIGILA (INS)** | Eventos de salud pública de notificación obligatoria |
| **SECOP** | Contratación pública |
| **ICFES** | Resultados de las pruebas Saber |

### El diccionario de datos
Antes de analizar una base, hay que conseguir o construir su **diccionario**: el nombre de cada campo, su significado, su tipo, sus unidades, sus valores posibles y cómo se codifican los faltantes. Sin él, un campo `estado = 3` no significa nada. Muchas fuentes públicas lo publican como "metadatos" o "ficha técnica".

### Raspado web
Extraer datos de páginas web (con `requests` y `BeautifulSoup`, o `pd.read_html` para tablas) es posible, pero hay que revisar los términos de uso del sitio, respetar `robots.txt` y no saturar el servidor. Si existe una API o un archivo descargable, siempre es mejor opción.
"""),
    L(4, 4, "4.4 Fechas, horas y zonas horarias", "lectura", r"""
### Convertir texto a fecha
```
df["fecha"] = pd.to_datetime(df["fecha"], dayfirst=True)       # 05/03/2025 = 5 de marzo
df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y")   # más rápido y estricto
df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")     # lo que no se entienda queda como NaT
```
El formato estadounidense es mes/día/año: `03/05/2025` es 5 de marzo en Colombia y 3 de mayo en Estados Unidos. Una fecha ambigua mal leída no produce error: produce **datos equivocados**. Por eso conviene indicar el formato explícitamente y luego verificar (¿hay fechas futuras?, ¿el mes 13 aparece?).

El estándar internacional **ISO 8601** (`2025-03-05`) elimina la ambigüedad y se ordena bien como texto: úselo al guardar.

### Fechas guardadas como número en Excel
Excel guarda las fechas como días desde 1900: `45658` es el 1 de enero de 2025. Para convertir:
```
pd.to_datetime(45658, unit="D", origin="1899-12-30")
```

### Extraer partes con .dt
```
df["anio"] = df["fecha"].dt.year
df["mes"] = df["fecha"].dt.month
df["dia_semana"] = df["fecha"].dt.day_name()
df["trimestre"] = df["fecha"].dt.quarter
df["fin_de_semana"] = df["fecha"].dt.dayofweek >= 5
```

### Diferencias de tiempo
```
df["dias_entrega"] = (df["entrega"] - df["pedido"]).dt.days
```

### Zonas horarias
Colombia usa UTC−5 todo el año (sin horario de verano). Los sistemas en la nube suelen registrar en UTC: una venta a las 9 p. m. del 31 de diciembre en Barranquilla queda registrada a las 2 a. m. del 1 de enero en UTC, y cambia de año. Convertir:
```
df["fecha"] = df["fecha"].dt.tz_localize("UTC").dt.tz_convert("America/Bogota")
```

### Festivos
Los análisis de ventas o de demanda deben considerar los festivos (Colombia tiene unos 18 al año, muchos trasladados al lunes por la Ley Emiliani). La biblioteca `holidays` los trae calculados.
"""),
    L(4, 5, "4.5 Práctica: leer datos con formato colombiano", "practica", SETUP + r"""
### Enunciado
1. Lee un archivo CSV con punto y coma, coma decimal, puntos de miles, códigos DANE con ceros y fechas día/mes/año. Compara con una lectura descuidada.
2. Aplana un JSON de pedidos anidado con `json_normalize`.
3. Convierte fechas en formato número de Excel.
4. Guarda una tabla en Parquet y en Excel en memoria y compara tamaños con el CSV.

```python
import io
import json
import pandas as pd

texto = '''codigo_mpio;municipio;fecha_corte;poblacion;ingreso_medio
08001;Barranquilla;31/01/2025;1.326.588;1.845.300,50
08758;Soledad;31/01/2025;698.852;1.210.450,75
13001;Cartagena;28/02/2025;1.059.626;1.598.700,00
05001;Medellín;31/03/2025;2.616.335;2.150.900,25
'''
mal = pd.read_csv(io.StringIO(texto))
print("Lectura descuidada:", mal.shape, "| columnas:", list(mal.columns)[:1])

bien = pd.read_csv(io.StringIO(texto), sep=";", decimal=",", thousands=".",
                   dtype={"codigo_mpio": str}, parse_dates=["fecha_corte"], dayfirst=True)
print("\nLectura correcta:\n", bien)
print("\nTipos:\n", bien.dtypes)
print("Población total:", f"{bien['poblacion'].sum():,}".replace(",", "."))

pedidos = json.loads('''[
 {"pedido": 101, "fecha": "2025-03-05", "cliente": {"id": "C01", "ciudad": "Cali"}, "items": [{"sku": "P01", "cant": 2, "precio": 18000}, {"sku": "P07", "cant": 1, "precio": 6500}]},
 {"pedido": 102, "fecha": "2025-03-06", "cliente": {"id": "C02", "ciudad": "Barranquilla"}, "items": [{"sku": "P03", "cant": 5, "precio": 4500}]}
]''')
print("\nUna fila por pedido:\n", pd.json_normalize(pedidos).drop(columns="items"))
items = pd.json_normalize(pedidos, record_path="items", meta=["pedido", ["cliente", "ciudad"]])
items["valor"] = items["cant"] * items["precio"]
print("\nUna fila por ítem:\n", items)

print("\nFechas de Excel:", pd.to_datetime(pd.Series([45658, 45716, 46022]), unit="D", origin="1899-12-30").dt.strftime("%Y-%m-%d").tolist())

grande = pd.concat([bien] * 2000, ignore_index=True)
csv_b = grande.to_csv(index=False).encode()
pq_b = io.BytesIO(); grande.to_parquet(pq_b)
xl_b = io.BytesIO(); grande.to_excel(xl_b, index=False)
print(f"\n{len(grande)} filas | CSV: {len(csv_b) / 1024:.0f} KB | Parquet: {pq_b.getbuffer().nbytes / 1024:.0f} KB | Excel: {xl_b.getbuffer().nbytes / 1024:.0f} KB")
print("Tipo del código DANE tras volver a leer el Parquet:", pd.read_parquet(io.BytesIO(pq_b.getvalue()))["codigo_mpio"].dtype)
```

**Interpretación:** la lectura descuidada mete todo en una sola columna, porque busca comas y el archivo usa punto y coma. Con los parámetros correctos, los códigos DANE conservan su cero inicial (`08001`), la población y el ingreso quedan como números y las fechas se interpretan como día/mes/año. `json_normalize` produce una tabla por pedido o, con `record_path`, una por ítem, lista para calcular el valor de cada línea. El número 45658 corresponde al 1 de enero de 2025. Parquet ocupa una fracción mínima del CSV y conserva los tipos: el código DANE sigue siendo texto al volver a leerlo.
"""),
    quiz(4, 6, "Quiz Módulo 4", [
        Q("Un CSV guardado por Excel en español suele usar como separador:", ["Coma", "Punto y coma", "Tabulador", "Espacio"], 1, ""),
        Q("El código DANE 08001 debe leerse como:", ["Entero", "Decimal", "Texto", "Fecha"], 2, ""),
        Q("Para aplanar un JSON anidado se usa:", ["pd.melt", "pd.json_normalize", "pd.cut", "pd.concat"], 1, ""),
        Q("Una ventaja de Parquet frente a CSV es que:", ["Se abre en el bloc de notas", "Conserva los tipos de datos y ocupa menos", "No necesita bibliotecas", "Admite fórmulas"], 1, ""),
        Q("'03/05/2025' leído con dayfirst=True es:", ["5 de marzo", "3 de mayo", "Un error", "Ambiguo siempre"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 5
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5 (Básico): Limpieza y Calidad de Datos", [
    L(5, 1, "5.1 Dimensiones de la calidad de los datos", "lectura", r"""
### No hay datos limpios, hay datos revisados
Toda base real tiene problemas. La pregunta no es si los tiene, sino cuáles, qué tan graves son para la pregunta que se quiere responder y cómo se manejaron.

### Las dimensiones clásicas
| Dimensión | Pregunta | Ejemplo de problema |
|---|---|---|
| **Completitud** | ¿Están todos los datos que deberían estar? | 15% de clientes sin ciudad |
| **Unicidad** | ¿Hay registros repetidos? | La misma venta cargada dos veces |
| **Validez** | ¿Los valores respetan el formato y el rango? | Edad de 230 años; correo sin @ |
| **Consistencia** | ¿Los datos coinciden entre sí y entre sistemas? | Fecha de entrega anterior a la del pedido |
| **Exactitud** | ¿Reflejan la realidad? | Dirección vieja del cliente |
| **Oportunidad** | ¿Están disponibles a tiempo? | El cierre de ventas llega 15 días tarde |

Estas dimensiones aparecen, con pequeñas variaciones, en el marco de gestión de datos de DAMA y en normas como ISO 8000.

### El perfil de los datos
Antes de limpiar, se hace un **perfilamiento**: para cada columna, su tipo, el número y porcentaje de faltantes, los valores únicos, los más frecuentes, el mínimo y el máximo. Con eso se arma la lista de problemas.

### Registrar lo que se hace
Cada decisión de limpieza se documenta: qué se encontró, cuántos registros afectó y qué se hizo. Un buen informe dice, por ejemplo: "se eliminaron 37 ventas duplicadas (0,6% del total) y se excluyeron 12 con cantidad negativa, que corresponden a devoluciones". Sin ese registro, nadie puede evaluar si la limpieza cambió las conclusiones.

### Corregir en la fuente
El analista limpia para poder trabajar, pero los problemas de calidad deben reportarse a quien produce los datos. Limpiar el mismo error cada mes es más caro que corregir el formulario que lo genera.
"""),
    L(5, 2, "5.2 Duplicados, texto y categorías", "lectura", r"""
### Duplicados
```
df.duplicated().sum()                              # filas idénticas
df.duplicated(subset=["cliente_id", "fecha", "valor"]).sum()   # mismo cliente, día y valor
df = df.drop_duplicates()
```
No todo lo repetido es un error: un cliente puede comprar dos veces lo mismo el mismo día. Hay que definir qué combinación de campos identifica un registro único (la **clave**) y verificarla.

### Limpieza de texto con .str
| Problema | Solución |
|---|---|
| Espacios sobrantes | `.str.strip()` |
| Mayúsculas inconsistentes | `.str.lower()`, `.str.title()` |
| Tildes inconsistentes ("Bogotá" y "Bogota") | Normalizar con `unicodedata` o un diccionario de equivalencias |
| Variantes ("Bquilla", "B/quilla") | `replace` con un diccionario |
| Extraer partes | `.str.extract(r"(\d+)")`, `.str.split("-")` |
| Buscar patrones | `.str.contains("café", case=False)` |

### Expresiones regulares en dos minutos
| Patrón | Significa |
|---|---|
| `\d` | Un dígito |
| `\s` | Un espacio |
| `+`, `*`, `?` | Una o más, cero o más, cero o una veces |
| `^`, `$` | Inicio y fin del texto |
| `[A-Z]` | Una letra mayúscula |
| `(...)` | Grupo que se captura |

Ejemplo: quitar todo lo que no sea dígito en un teléfono: `.str.replace(r"\D", "", regex=True)`.

### Categorías
Antes de agrupar, revise siempre `value_counts()` de las variables categóricas: allí aparecen "Barranquilla", "barranquilla ", "BARRANQUILLA" y "Bquilla" como cuatro ciudades distintas. Después de unificarlas, conviene convertir la columna a tipo `category` y fijar las categorías válidas: cualquier valor nuevo fuera de la lista quedará como faltante y será fácil de detectar.
"""),
    L(5, 3, "5.3 Valores faltantes", "lectura", r"""
### Detectarlos
```
df.isna().sum()                   # por columna
df.isna().mean().sort_values()    # proporción
df[df["ciudad"].isna()]           # ver los registros
```
Además de los `NaN` reales, hay **faltantes disfrazados**: "N/A", "-", "sin dato", 0 en una edad, 99999 en un ingreso, fechas 1900-01-01. Se convierten a faltante con `replace` o con `na_values` al leer.

### ¿Por qué faltan?
- **Completamente al azar (MCAR):** se perdió un formulario por accidente.
- **Al azar dado lo observado (MAR):** los clientes de la tienda web no registran la ciudad, pero sabemos el canal.
- **No al azar (MNAR):** las personas de ingresos altos no responden el ingreso.

El mecanismo decide qué tan peligroso es ignorarlos (los detalles estadísticos están en el curso de Bioestadística, Módulo 16).

### Opciones
| Estrategia | Cuándo | Riesgo |
|---|---|---|
| Eliminar filas (`dropna`) | Pocos faltantes, MCAR | Sesgo si no es MCAR; pérdida de datos |
| Eliminar la columna | La mayoría falta y no es esencial | Perder una variable útil |
| Imputar con una constante ("Sin dato") | Variables categóricas | Crear una categoría artificial (pero honesta) |
| Imputar con media o mediana | Análisis rápidos | Reduce la variabilidad; distorsiona relaciones |
| Imputar por grupo (`groupby().transform("median")`) | La variable depende de otra | Mejor que la global, pero sigue siendo una estimación |
| Rellenar hacia adelante (`ffill`) | Series de tiempo (un precio vigente hasta que cambia) | Inválido si el dato no "persiste" |
| Imputación múltiple | Análisis inferenciales serios | Más complejo |

### Regla de oro
Agregue una columna indicadora (`ingreso_faltante = 1`) antes de imputar, y reporte el porcentaje de faltantes de cada variable usada. A veces el hecho de que falte es información: los clientes sin correo registrado compran distinto.
"""),
    L(5, 4, "5.4 Valores atípicos y reglas de validación", "lectura", r"""
### Atípico no es sinónimo de error
Un valor atípico puede ser:
- Un **error** (una venta de 1.800.000 unidades en lugar de 18, una edad de 230).
- Un **caso real pero extraordinario** (el gran cliente empresarial que compra 50 veces más que el resto).

Lo segundo no se borra: muchas veces es lo más importante del análisis.

### Cómo detectarlos
- **Rango intercuartílico (Tukey):** atípicos por debajo de $Q_1 - 1{,}5\,RIC$ o por encima de $Q_3 + 1{,}5\,RIC$. Útil y robusto, pero con distribuciones asimétricas (ingresos, ventas) marca muchos valores normales de la cola.
- **Puntaje z:** $|z| > 3$. Sensible a los propios atípicos, que inflan la media y la desviación.
- **Reglas de negocio:** las más importantes. Una cantidad no puede ser negativa (salvo devoluciones), un descuento no puede superar el 100%, la fecha de entrega no puede ser anterior a la del pedido.
- **Gráficas:** el diagrama de caja y el histograma muestran lo que ninguna regla automática anticipa.

### Qué hacer
| Situación | Acción |
|---|---|
| Error evidente con corrección conocida | Corregir y documentar |
| Error sin corrección posible | Marcar como faltante |
| Valor real extremo | Mantener; analizar con medianas o en escala logarítmica |
| Valor real que distorsiona un promedio | Reportar con y sin él, o **winsorizar** (recortar al percentil 1 y 99) |

### Validar con código
Las reglas se escriben como pruebas que se ejecutan cada vez que llegan datos nuevos:
```
assert df["cantidad"].ge(0).all(), "Hay cantidades negativas"
assert df["venta_id"].is_unique, "Hay ventas duplicadas"
assert (df["entrega"] >= df["pedido"]).all(), "Entregas antes del pedido"
```
Si una regla falla, el proceso se detiene y alguien revisa, en lugar de publicar un informe con datos malos. Bibliotecas como **pandera** o **Great Expectations** formalizan esta idea (Módulo 15).
"""),
    L(5, 5, "5.5 Práctica: limpiar una base de clientes", "practica", SETUP + r"""
### Enunciado
Una base de clientes exportada de un sistema de ventas trae problemas típicos. Construye el perfil de calidad y límpiala:
1. Cuenta faltantes reales y disfrazados, duplicados y valores inválidos.
2. Unifica las ciudades, limpia los teléfonos y convierte las fechas y los montos.
3. Aplica reglas de validación y documenta cuántos registros afectó cada paso.

```python
import io
import numpy as np
import pandas as pd

texto = '''id,nombre,ciudad,telefono,fecha_registro,compras_2025,edad
101, Ana Pérez ,Barranquilla,300 123 4567,05/01/2025,"1.250.000",34
102,LUIS GÓMEZ,barranquilla ,(300) 765-4321,12/02/2025,"890.500",41
103,María Ruiz,Bquilla,3001112233,2025-03-15,"2.100.000",29
104,Carlos Díaz,Bogota,N/A,20/03/2025,"-",230
105,Sofía Mora,BOGOTÁ,310-222-3333,02/04/2025,"450.000",
101, Ana Pérez ,Barranquilla,300 123 4567,05/01/2025,"1.250.000",34
106,Pedro Ríos,Medellín,315 444 5555,31/13/2025,"3.400.000",52
107,Lucía Vega,medellin,sin dato,18/05/2025,"0",27
108,Jorge Peña,Cali,302 999 8888,07/06/2025,"75.000.000",45
'''
df = pd.read_csv(io.StringIO(texto), dtype=str, na_values=["N/A", "sin dato", "-", ""])
registro = []
print("Perfil inicial:", df.shape, "| faltantes por columna:", df.isna().sum().to_dict())

n0 = len(df); df = df.drop_duplicates(); registro.append(("Duplicados exactos eliminados", n0 - len(df)))
df["nombre"] = df["nombre"].str.strip().str.title()
equivalencias = {"bquilla": "Barranquilla", "barranquilla": "Barranquilla", "bogota": "Bogotá", "bogotá": "Bogotá", "medellin": "Medellín", "medellín": "Medellín", "cali": "Cali"}
df["ciudad"] = df["ciudad"].str.strip().str.lower().map(equivalencias)
df["telefono"] = df["telefono"].str.replace(r"\D", "", regex=True)
tel_invalido = df["telefono"].notna() & ~df["telefono"].str.fullmatch(r"3\d{9}", na=False)
registro.append(("Teléfonos inválidos", int(tel_invalido.sum())))

f1 = pd.to_datetime(df["fecha_registro"], format="%d/%m/%Y", errors="coerce")
f2 = pd.to_datetime(df["fecha_registro"], format="%Y-%m-%d", errors="coerce")
df["fecha_registro"] = f1.fillna(f2)
registro.append(("Fechas imposibles convertidas a faltante", int(df["fecha_registro"].isna().sum())))
df["compras_2025"] = pd.to_numeric(df["compras_2025"].str.replace(".", "", regex=False), errors="coerce")
df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
edad_invalida = ~df["edad"].between(18, 100) & df["edad"].notna()
df.loc[edad_invalida, "edad"] = np.nan
registro.append(("Edades fuera de 18–100 convertidas a faltante", int(edad_invalida.sum())))

q1, q3 = df["compras_2025"].quantile([0.25, 0.75])
lim = q3 + 1.5 * (q3 - q1)
df["compra_atipica"] = df["compras_2025"] > lim
registro.append((f"Compras atípicas (> {lim:,.0f}) marcadas, no eliminadas", int(df["compra_atipica"].sum())))

assert df["id"].is_unique, "ids repetidos"
assert df["ciudad"].isin(["Barranquilla", "Bogotá", "Medellín", "Cali"]).all()
print("\nRegistro de limpieza:")
for paso, n in registro:
    print(f"  - {paso}: {n}")
print("\nBase limpia:\n", df.to_string())
print("\nClientes por ciudad:", df["ciudad"].value_counts().to_dict())
```

**Interpretación:** de 9 filas, una era un duplicado exacto. Las 8 formas de escribir las ciudades quedan reducidas a 4 ciudades válidas. Los teléfonos quedan con solo dígitos y todos cumplen el formato de celular colombiano (10 dígitos que empiezan por 3); los dos que faltaban siguen faltando. La fecha "31/13/2025" no existe y queda como faltante, igual que la edad de 230 años y el monto "-". Las compras de 75 millones superan el límite de Tukey y quedan **marcadas**, no borradas: puede ser un error de digitación o un gran cliente, y eso se pregunta al área de ventas. Las validaciones finales confirman que no quedan identificadores repetidos ni ciudades fuera de la lista.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("Una fecha de entrega anterior a la del pedido es un problema de:", ["Completitud", "Unicidad", "Consistencia", "Oportunidad"], 2, ""),
        Q("Un ingreso registrado como 99999 para indicar 'no responde' es:", ["Un atípico real", "Un faltante disfrazado", "Un duplicado", "Válido"], 1, ""),
        Q("Ante un valor extremo que es real, lo recomendado es:", ["Eliminarlo", "Mantenerlo y usar medidas robustas o reportar con y sin él", "Reemplazarlo por la media", "Ignorar la variable"], 1, ""),
        Q("Antes de imputar conviene:", ["Borrar la columna", "Crear una columna que indique qué valores faltaban", "Ordenar la base", "Convertir a texto"], 1, ""),
        Q("El patrón regex \\D representa:", ["Un dígito", "Cualquier carácter que no sea dígito", "Un espacio", "El fin del texto"], 1, ""),
    ]),
])

MODULES = [M1, M2, M3, M4, M5]
