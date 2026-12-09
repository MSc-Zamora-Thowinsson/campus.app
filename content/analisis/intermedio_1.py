"""Nivel intermedio (I): Módulos 6 a 8 (agregar y reorganizar, combinar tablas, SQL)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 6
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6 (Intermedio): Agrupar, Resumir y Reorganizar Datos", [
    L(6, 1, "6.1 Dividir, aplicar y combinar: groupby", "lectura", r"""
### La idea
Casi todas las preguntas de negocio son del tipo "X por Y": ventas por ciudad, clientes por segmento, tiempo de entrega por transportadora. Hadley Wickham (2011) llamó a este patrón **dividir-aplicar-combinar** (*split-apply-combine*):
1. **Dividir** las filas en grupos según una o más columnas.
2. **Aplicar** una función a cada grupo (sumar, contar, promediar).
3. **Combinar** los resultados en una tabla.

### Sintaxis
```
ventas.groupby("ciudad")["valor"].sum()
ventas.groupby(["ciudad", "canal"])["valor"].sum()
```

### Varias agregaciones con nombre
```
resumen = ventas.groupby("ciudad").agg(
    ventas=("valor", "sum"),
    pedidos=("venta_id", "count"),
    clientes=("cliente_id", "nunique"),
    ticket_medio=("valor", "mean"),
)
```
Las **agregaciones con nombre** dejan columnas legibles y evitan los encabezados de varios niveles.

### Funciones más usadas
| Función | Devuelve |
|---|---|
| `sum`, `mean`, `median` | Suma, promedio, mediana |
| `count` | Valores no faltantes |
| `size` | Filas (incluye faltantes) |
| `nunique` | Valores distintos |
| `min`, `max`, `first`, `last` | Extremos y primeros/últimos |
| `std`, `quantile(0.9)` | Dispersión y percentiles |

### Cuidado: count frente a nunique
"¿Cuántos clientes compraron en Cali?" es `nunique` sobre `cliente_id`, no `count`: `count` cuenta **pedidos**. Confundirlos infla cualquier indicador por cliente.

### Grupos con categorías
Si la columna de agrupación es de tipo `category`, conviene `observed=True` para no mostrar combinaciones vacías.
"""),
    L(6, 2, "6.2 transform, filter y ranking dentro de grupos", "lectura", r"""
### transform: un resultado por fila
`agg` devuelve una fila por grupo; `transform` devuelve un valor **por cada fila original**, alineado con ella. Sirve para comparar cada registro con su grupo:
```
ventas["total_ciudad"] = ventas.groupby("ciudad")["valor"].transform("sum")
ventas["participacion"] = ventas["valor"] / ventas["total_ciudad"]
ventas["desvio"] = ventas["valor"] - ventas.groupby("categoria")["valor"].transform("mean")
```
También es la forma correcta de **imputar por grupo**:
```
df["ingreso"] = df["ingreso"].fillna(df.groupby("ciudad")["ingreso"].transform("median"))
```

### filter: quedarse con grupos completos
```
clientes_frecuentes = ventas.groupby("cliente_id").filter(lambda g: len(g) >= 10)
```
Devuelve todas las filas de los clientes con 10 o más compras.

### Ranking y "top N por grupo"
```
ventas["rank_en_ciudad"] = ventas.groupby("ciudad")["valor"].rank(ascending=False, method="dense")
top3 = (por_producto.sort_values("valor", ascending=False)
        .groupby("ciudad").head(3))
```
"Los 3 productos más vendidos en cada ciudad" es una pregunta muy frecuente y se resuelve ordenando y tomando `head(3)` por grupo.

### Acumulados y diferencias dentro del grupo
```
df = df.sort_values(["cliente_id", "fecha"])
df["compra_n"] = df.groupby("cliente_id").cumcount() + 1         # 1.ª, 2.ª, 3.ª compra
df["dias_desde_anterior"] = df.groupby("cliente_id")["fecha"].diff().dt.days
df["acumulado"] = df.groupby("cliente_id")["valor"].cumsum()
```
Estas tres líneas son la base del análisis de recompra y de cohortes (Módulo 12).
"""),
    L(6, 3, "6.3 Tablas dinámicas y tablas de contingencia", "lectura", r"""
### pivot_table
La tabla dinámica de Excel, en código:
```
pd.pivot_table(ventas, index="ciudad", columns="canal", values="valor",
               aggfunc="sum", fill_value=0, margins=True, margins_name="Total")
```
- `index`: filas; `columns`: columnas; `values`: lo que se resume; `aggfunc`: cómo.
- `margins=True` agrega totales.
- `fill_value=0` reemplaza combinaciones vacías.

### crosstab
Para **contar** combinaciones de dos variables categóricas:
```
pd.crosstab(clientes["ciudad"], clientes["segmento"])
pd.crosstab(clientes["ciudad"], clientes["segmento"], normalize="index")   # % por fila
```
`normalize="index"` da porcentajes por fila (cada fila suma 100%), `"columns"` por columna y `"all"` sobre el total. Elegir bien el denominador es la mitad de la interpretación: "el 30% de los clientes de Cali son empresas" no es lo mismo que "el 30% de las empresas son de Cali".

### Formatear para presentar
```
(tabla / 1e6).round(1)                          # en millones
tabla.style.format("{:,.0f}")                   # en cuadernos
tabla.div(tabla.sum(axis=1), axis=0)            # participación por fila
```

### Variación entre periodos
```
mensual = ventas.groupby(ventas["fecha"].dt.to_period("M"))["valor"].sum()
mensual.pct_change()    # variación frente al mes anterior
```
"""),
    L(6, 4, "6.4 Datos ordenados (tidy): formato largo y ancho", "lectura", r"""
### Los principios de los datos ordenados
Wickham (2014, *Journal of Statistical Software*) propuso tres reglas:
1. Cada **variable** es una columna.
2. Cada **observación** es una fila.
3. Cada tipo de unidad observacional forma una tabla.

### Formato ancho frente a largo
Una tabla típica de un informe:
| ciudad | ene | feb | mar |
|---|---|---|---|
| Cali | 120 | 135 | 150 |

está en **formato ancho**: "mes" es una variable, pero sus valores son nombres de columna. En **formato largo**:
| ciudad | mes | ventas |
|---|---|---|
| Cali | ene | 120 |
| Cali | feb | 135 |

El largo es el que necesitan `groupby`, las gráficas por grupos y las herramientas de BI. El ancho es mejor para que un humano lea y compare.

### De ancho a largo: melt
```
largo = ancho.melt(id_vars="ciudad", var_name="mes", value_name="ventas")
```

### De largo a ancho: pivot
```
ancho = largo.pivot(index="ciudad", columns="mes", values="ventas")
```
`pivot` falla si hay combinaciones repetidas; en ese caso se usa `pivot_table` con una agregación.

### stack y unstack
Mueven niveles entre el índice y las columnas en tablas con índices de varios niveles:
```
ventas.groupby(["ciudad", "canal"])["valor"].sum().unstack()   # canal pasa a columnas
```

### Un caso típico de datos públicos
Las series del DANE o del Banco de la República suelen venir en formato ancho, con un año por columna y notas al pie. El primer paso del análisis es casi siempre: saltar encabezados, quitar las notas, `melt` y convertir la columna de periodo en fecha.
"""),
    L(6, 5, "6.5 Práctica: el tablero de ventas de Tienda Caribe", "practica", SETUP + r"""
### Enunciado
Con los datos de Tienda Caribe (6.000 ventas de 2025):
1. Calcula el valor de cada venta y un resumen por ciudad: ventas, pedidos, clientes únicos y ticket medio.
2. Construye una tabla dinámica de ventas por categoría y canal, en millones, con totales.
3. Calcula la participación de cada categoría dentro de su ciudad con `transform`.
4. Encuentra el producto más vendido en cada ciudad.
5. Pasa la tabla mensual por categoría a formato largo y de nuevo a ancho.

```python
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
print(f"Ventas totales 2025: {v['valor'].sum():,.0f}")

por_ciudad = (v.groupby("ciudad")
              .agg(ventas=("valor", "sum"), pedidos=("venta_id", "count"), clientes=("cliente_id", "nunique"), ticket_medio=("valor", "mean"))
              .sort_values("ventas", ascending=False))
print("\nResumen por ciudad:\n", por_ciudad.round(0))

tabla = pd.pivot_table(v, index="categoria", columns="canal", values="valor", aggfunc="sum", margins=True, margins_name="Total")
print("\nVentas por categoría y canal (millones):\n", (tabla / 1e6).round(2))

cat_ciudad = v.groupby(["ciudad", "categoria"], as_index=False)["valor"].sum()
cat_ciudad["part_en_ciudad"] = cat_ciudad["valor"] / cat_ciudad.groupby("ciudad")["valor"].transform("sum")
print("\nParticipación del café en cada ciudad:\n", cat_ciudad.query("categoria == 'Café'")[["ciudad", "part_en_ciudad"]].round(3).to_string(index=False))

top = (v.groupby(["ciudad", "producto_id"], as_index=False)["valor"].sum()
       .sort_values("valor", ascending=False).groupby("ciudad").head(1))
print("\nProducto más vendido por ciudad:\n", top.to_string(index=False))

ancho = (v.assign(mes=v["fecha"].dt.month).pivot_table(index="categoria", columns="mes", values="valor", aggfunc="sum") / 1e6).round(2)
largo = ancho.reset_index().melt(id_vars="categoria", var_name="mes", value_name="millones")
print("\nFormato ancho:", ancho.shape, "| formato largo:", largo.shape)
print(largo.head(3))
print("¿Ida y vuelta sin pérdida?", largo.pivot(index="categoria", columns="mes", values="millones").equals(ancho))
```

**Interpretación:** Tienda Caribe vendió 170,2 millones de pesos en 2025. Bogotá vende más que Barranquilla con 30 clientes menos: cada cliente bogotano compra más veces. El ticket medio es casi igual en todas las ciudades (entre 27.500 y 29.800 pesos), así que las diferencias entre ciudades vienen del número de pedidos, no del valor de cada uno. Café y aseo suman más de la mitad de las ventas, y la tienda física aporta 56% en todas las categorías. El café pesa entre 27% (Cartagena) y 35% (Santa Marta) de las ventas de cada ciudad, y el producto P003 (un café) es el más vendido en cinco de las seis ciudades. La ida y vuelta entre formato ancho (5 × 12) y largo (60 filas) no pierde información.
"""),
    quiz(6, 6, "Quiz Módulo 6", [
        Q("Para contar clientes distintos por ciudad se usa:", ["count", "size", "nunique", "sum"], 2, ""),
        Q("transform devuelve:", ["Una fila por grupo", "Un valor por cada fila original", "Solo los grupos grandes", "Una tabla dinámica"], 1, ""),
        Q("crosstab con normalize='index' da porcentajes que suman 100% por:", ["Columna", "Fila", "Total", "Grupo aleatorio"], 1, ""),
        Q("Una tabla con un mes por columna está en formato:", ["Largo", "Ancho", "Ordenado", "JSON"], 1, ""),
        Q("Para pasar de formato ancho a largo se usa:", ["pivot", "melt", "merge", "cut"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7 (Intermedio): Combinar Tablas sin Perder ni Duplicar Datos", [
    L(7, 1, "7.1 Tablas relacionadas y claves", "lectura", r"""
### Por qué los datos vienen en varias tablas
En una base de datos bien diseñada, cada cosa se guarda una sola vez: los datos del cliente en la tabla de clientes, los del producto en la de productos, y cada venta solo con las referencias (`cliente_id`, `producto_id`). Es la **normalización**: evita contradicciones (que el mismo cliente aparezca con dos ciudades) y ahorra espacio. Para analizar, hay que volver a juntar las tablas.

### Claves
- **Clave primaria:** identifica cada fila de una tabla de forma única (`cliente_id` en clientes).
- **Clave foránea:** columna que referencia la clave primaria de otra tabla (`cliente_id` en ventas).

### Tipos de relación
| Relación | Ejemplo |
|---|---|
| Uno a uno | Cliente y su configuración de cuenta |
| Uno a muchos | Un cliente tiene muchas ventas |
| Muchos a muchos | Productos y promociones (necesita una tabla intermedia) |

### Tablas de hechos y dimensiones
En analítica se habla de un **esquema en estrella**: una tabla de **hechos** (ventas, con medidas numéricas y claves) rodeada de **dimensiones** (clientes, productos, fechas, tiendas, con atributos descriptivos). Power BI y casi todas las herramientas de BI esperan los datos así.

### Antes de unir, verifique las claves
```
clientes["cliente_id"].is_unique                       # ¿la clave es única?
ventas["cliente_id"].isin(clientes["cliente_id"]).mean()   # ¿todas las ventas tienen cliente?
```
Diez segundos de verificación evitan los dos errores más comunes de un análisis: perder filas sin darse cuenta y multiplicarlas sin darse cuenta.
"""),
    L(7, 2, "7.2 merge: los cuatro tipos de unión", "lectura", r"""
### La sintaxis
```
pd.merge(ventas, clientes, on="cliente_id", how="left")
ventas.merge(clientes, left_on="id_cli", right_on="cliente_id", how="inner")
```

### Los tipos
| `how` | Conserva | Uso típico |
|---|---|---|
| `inner` | Solo las filas con clave en **ambas** tablas | Análisis donde ambos datos son indispensables |
| `left` | Todas las filas de la izquierda | Enriquecer la tabla de hechos con atributos |
| `right` | Todas las de la derecha | Raro: se reescribe como `left` invirtiendo el orden |
| `outer` | Todas las de ambas | Conciliar dos fuentes y ver qué falta en cada una |
| `cross` | Todas las combinaciones | Construir una grilla (todas las tiendas × todos los días) |

### Encontrar lo que no cruza
El parámetro `indicator=True` agrega la columna `_merge` con los valores `both`, `left_only` y `right_only`:
```
m = ventas.merge(productos, on="producto_id", how="left", indicator=True)
m["_merge"].value_counts()
huerfanas = m[m["_merge"] == "left_only"]       # ventas de productos que no están en el catálogo
```
Un **anti-join** (filas de A sin pareja en B) responde preguntas como "¿qué clientes registrados nunca compraron?":
```
sin_compras = clientes[~clientes["cliente_id"].isin(ventas["cliente_id"])]
```

### Columnas con el mismo nombre
Si ambas tablas tienen una columna `ciudad` que no es la clave, pandas crea `ciudad_x` y `ciudad_y`. Se controla con `suffixes=("_venta", "_cliente")` o, mejor, seleccionando antes solo las columnas necesarias.
"""),
    L(7, 3, "7.3 El problema de la explosión de filas", "lectura", r"""
### Qué pasa con claves repetidas
Si la tabla de la derecha tiene **dos filas** con la misma clave, cada fila de la izquierda que la usa **se duplica**. Ejemplo: la tabla de clientes trae al cliente C0101 dos veces (una con la dirección vieja y otra con la nueva). Al unir con ventas, todas las ventas de C0101 aparecen dos veces y el total de ventas sube sin que nadie lo note.

### El síntoma
```
len(ventas), len(ventas.merge(clientes, on="cliente_id", how="left"))
```
Después de un `left` hacia una tabla de dimensión, el número de filas **debe ser idéntico**. Si aumenta, hay claves repetidas.

### La protección: validate
```
ventas.merge(clientes, on="cliente_id", how="left", validate="many_to_one")
```
Si `clientes` tiene claves repetidas, pandas lanza un error en lugar de duplicar en silencio. Las opciones son `"one_to_one"`, `"one_to_many"`, `"many_to_one"` y `"many_to_many"`.

### Uniones de muchos a muchos
A veces la duplicación es correcta pero hay que entenderla: si se unen ventas con promociones vigentes por producto y hay dos promociones simultáneas, cada venta aparece dos veces. Sumar el valor de la venta después de esa unión cuenta doble. La solución es agregar antes de unir o decidir qué promoción aplica.

### Regla práctica
1. Verificar unicidad de la clave en la tabla de dimensión.
2. Unir con `validate` y `indicator=True`.
3. Comparar el número de filas y los totales antes y después.
4. Revisar las filas que no cruzaron.

Es lo que en contabilidad se llama **conciliar**: un análisis serio cuadra sus totales en cada paso.
"""),
    L(7, 4, "7.4 Concatenar, uniones por proximidad y fuentes distintas", "lectura", r"""
### concat: apilar tablas
```
todo = pd.concat([ventas_2024, ventas_2025], ignore_index=True)
```
Útil cuando los datos llegan en un archivo por mes o por tienda. Las columnas se alinean **por nombre**: si un archivo tiene `Valor` y otro `valor`, aparecen dos columnas con faltantes. Normalice los nombres antes (`df.columns = df.columns.str.strip().str.lower()`).

Para leer muchos archivos de una carpeta:
```
from pathlib import Path
todo = pd.concat([pd.read_csv(f).assign(archivo=f.name) for f in Path("datos").glob("*.csv")], ignore_index=True)
```
La columna `archivo` permite rastrear de dónde vino cada fila.

### merge_asof: unir por el valor más cercano
Cuando la clave es una fecha y no hay coincidencia exacta: asignar a cada venta la tasa de cambio vigente ese día, o el precio de lista vigente en la fecha del pedido.
```
pd.merge_asof(ventas.sort_values("fecha"), tasas.sort_values("fecha"), on="fecha", direction="backward")
```
`direction="backward"` toma el último valor conocido antes de cada fecha, que es lo correcto cuando se quiere evitar usar información del futuro.

### Unir fuentes que no comparten identificador
Una base del DANE usa el código del municipio y otra el nombre ("Bogotá, D.C.", "BOGOTA", "Santafé de Bogotá"). Opciones:
1. Construir una **tabla de equivalencias** revisada a mano (lo más confiable).
2. Normalizar el texto (minúsculas, sin tildes, sin espacios extra) y unir.
3. Coincidencia aproximada (*fuzzy matching*, con distancias como la de Levenshtein), siempre con revisión manual de los casos dudosos.

### Unir por rangos
Asignar a cada cliente un rango de edad o un nivel de ingreso según una tabla de rangos: `pd.cut` con los límites de la tabla suele ser más simple que un `merge`.
"""),
    L(7, 5, "7.5 Práctica: integrar y conciliar tablas", "practica", SETUP + r"""
### Enunciado
1. Verifica las claves de clientes y productos antes de unir.
2. Simula un problema real: el catálogo trae un producto repetido y faltan dos productos que sí aparecen en ventas. Mide el efecto de unir sin precauciones.
3. Usa `indicator=True` y `validate` para detectar los problemas.
4. Encuentra los clientes registrados que nunca compraron.
5. Asigna a cada venta la tasa de cambio vigente con `merge_asof`.

```python
""" + TIENDA + r"""
print("¿Clave de clientes única?", clientes["cliente_id"].is_unique, "| ¿de productos?", productos["producto_id"].is_unique)
v = ventas.merge(productos, on="producto_id", how="left", validate="many_to_one")
v["valor"] = v["cantidad"] * v["precio"]
total_bueno = v["valor"].sum()
print(f"Filas: ventas = {len(ventas)}, tras unir = {len(v)} | total = {total_bueno:,.0f}")

cat_malo = pd.concat([productos[productos["producto_id"] != "P040"].iloc[:-1], productos[productos["producto_id"] == "P001"]])
cat_malo = cat_malo.assign(precio=lambda d: d["precio"].where(~d.duplicated("producto_id"), d["precio"] * 1.1))
print("\nCatálogo defectuoso: filas =", len(cat_malo), "| P001 repetido:", (cat_malo["producto_id"] == "P001").sum(), "| faltan:", sorted(set(productos["producto_id"]) - set(cat_malo["producto_id"])))
malo = ventas.merge(cat_malo, on="producto_id", how="inner")
malo["valor"] = malo["cantidad"] * malo["precio"]
print(f"Unión ingenua (inner): filas = {len(malo)} | total = {malo['valor'].sum():,.0f} | diferencia = {malo['valor'].sum() - total_bueno:+,.0f}")

try:
    ventas.merge(cat_malo, on="producto_id", how="left", validate="many_to_one")
except Exception as e:
    print("validate detecta el problema:", type(e).__name__)
chk = ventas.merge(cat_malo.drop_duplicates("producto_id"), on="producto_id", how="left", indicator=True)
print("Resultado de indicator:", chk["_merge"].value_counts().to_dict())
print("Ventas sin producto en el catálogo:", chk.loc[chk["_merge"] == "left_only", "producto_id"].value_counts().to_dict())

sin_compras = clientes[~clientes["cliente_id"].isin(ventas["cliente_id"])]
print(f"\nClientes registrados sin compras en 2025: {len(sin_compras)} de {len(clientes)}")
print(sin_compras["ciudad"].value_counts().to_dict())

tasas = pd.DataFrame({"fecha": pd.to_datetime(["2025-01-01", "2025-04-01", "2025-07-01", "2025-10-01"]), "trm": [4320.5, 4180.2, 4050.8, 3910.4]})
vt = pd.merge_asof(v.sort_values("fecha"), tasas, on="fecha", direction="backward")
vt["valor_usd"] = vt["valor"] / vt["trm"]
print(f"\nVentas en dólares con la tasa vigente: {vt['valor_usd'].sum():,.0f}")
print(vt.groupby(vt["fecha"].dt.quarter)[["trm"]].first().T)
```

**Interpretación:** con el catálogo correcto, unir no cambia el número de filas (6.000) y el total es 170,2 millones. Con el catálogo defectuoso, el `inner` hace dos daños a la vez: **pierde** las 288 ventas de los productos P039 y P040, que no están en el catálogo, y **duplica** las 153 ventas de P001. El resultado neto es un total 8,6 millones **mayor** que el real: los errores no se cancelan, se mezclan, y el número final puede parecer verosímil. `validate` detiene la unión con un error en lugar de duplicar en silencio, e `indicator` muestra exactamente qué ventas no encontraron producto. Hay 20 clientes registrados que no compraron en 2025, la mitad en Bogotá y Barranquilla: una lista concreta para una campaña de reactivación. `merge_asof` asigna a cada venta la tasa vigente desde el inicio del trimestre, sin usar tasas posteriores a la fecha de la venta.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("Para enriquecer cada venta con los datos del cliente sin perder ventas se usa:", ["inner", "left (ventas a la izquierda)", "right", "cross"], 1, ""),
        Q("Si después de un left join el número de filas aumenta, probablemente:", ["Todo está bien", "La tabla de la derecha tiene claves repetidas", "Faltan claves", "Se usó concat"], 1, ""),
        Q("validate='many_to_one' sirve para:", ["Acelerar la unión", "Detectar claves repetidas en la tabla de la derecha", "Eliminar faltantes", "Ordenar"], 1, ""),
        Q("Los clientes registrados que nunca compraron se obtienen con:", ["Un inner join", "Un anti-join", "Un cross join", "concat"], 1, ""),
        Q("Para asignar la tasa de cambio vigente en cada fecha se usa:", ["merge exacto", "merge_asof", "melt", "crosstab"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8 (Intermedio): SQL para Analistas", [
    L(8, 1, "8.1 Consultas básicas: SELECT, WHERE y ORDER BY", "lectura", r"""
### Por qué SQL
SQL (*Structured Query Language*) es el lenguaje de las bases de datos relacionales desde los años setenta y sigue siendo la habilidad técnica más pedida en ofertas de analistas. Los datos de una empresa viven en bases de datos; SQL permite filtrarlos y resumirlos **donde están**, sin descargar millones de filas.

### La estructura
```
SELECT ciudad, segmento
FROM clientes
WHERE ciudad IN ('Barranquilla', 'Cartagena')
  AND fecha_registro >= '2024-06-01'
ORDER BY fecha_registro DESC
LIMIT 10;
```

### Elementos
| Cláusula | Qué hace | Equivalente en pandas |
|---|---|---|
| `SELECT` | Elige columnas (o calcula nuevas) | `df[["a", "b"]]`, `assign` |
| `FROM` | Tabla de origen | el DataFrame |
| `WHERE` | Filtra filas | `df[cond]`, `query` |
| `ORDER BY` | Ordena | `sort_values` |
| `LIMIT` | Limita filas | `head` |
| `DISTINCT` | Elimina repetidos | `drop_duplicates` |

### Columnas calculadas y alias
```
SELECT venta_id, cantidad * precio AS valor
FROM ventas
```

### Condiciones útiles
- `BETWEEN 10 AND 20`, `IN (...)`, `LIKE 'Bar%'` (empieza por "Bar")
- `IS NULL` / `IS NOT NULL` (nunca `= NULL`: en SQL, NULL no es igual a nada, ni siquiera a sí mismo)
- `CASE WHEN precio > 10000 THEN 'Alto' ELSE 'Bajo' END`

### El orden lógico
SQL se escribe en un orden pero se **ejecuta** en otro: `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY` → `LIMIT`. Por eso un alias definido en `SELECT` no se puede usar en `WHERE` (aún no existe cuando se filtra), pero sí en `ORDER BY`.
"""),
    L(8, 2, "8.2 Agregaciones y uniones: GROUP BY, HAVING y JOIN", "lectura", r"""
### GROUP BY
```
SELECT ciudad, COUNT(*) AS pedidos, COUNT(DISTINCT cliente_id) AS clientes, SUM(valor) AS ventas
FROM ventas_detalle
GROUP BY ciudad
ORDER BY ventas DESC;
```
Toda columna del `SELECT` que no esté dentro de una agregación debe estar en el `GROUP BY`.

### WHERE frente a HAVING
- `WHERE` filtra **filas** antes de agrupar.
- `HAVING` filtra **grupos** después de agrupar.
```
SELECT cliente_id, SUM(valor) AS total
FROM ventas_detalle
WHERE canal = 'Web'            -- solo ventas web
GROUP BY cliente_id
HAVING SUM(valor) > 1000000;   -- solo clientes que superan el millón
```

### JOIN
```
SELECT v.venta_id, v.fecha, c.ciudad, p.categoria, v.cantidad * p.precio AS valor
FROM ventas v
JOIN productos p ON v.producto_id = p.producto_id
LEFT JOIN clientes c ON v.cliente_id = c.cliente_id;
```
`JOIN` (o `INNER JOIN`) y `LEFT JOIN` funcionan igual que los `merge` del Módulo 7, con los mismos riesgos: claves repetidas multiplican filas y un `INNER JOIN` descarta lo que no cruza.

### NULL en agregaciones
`COUNT(*)` cuenta filas; `COUNT(columna)` cuenta valores no nulos; `AVG` ignora los nulos. Un promedio de ingresos calculado con `AVG` es el promedio **de quienes respondieron**.

### Dialectos
El SQL básico es igual en todas las bases, pero las funciones de fecha y texto cambian: en SQLite `strftime('%m', fecha)`, en PostgreSQL `EXTRACT(MONTH FROM fecha)` o `DATE_TRUNC('month', fecha)`, en SQL Server `MONTH(fecha)`. Busque siempre la documentación del motor que usa.
"""),
    L(8, 3, "8.3 Subconsultas, CTE y funciones de ventana", "lectura", r"""
### Subconsultas
Una consulta dentro de otra:
```
SELECT * FROM clientes
WHERE cliente_id NOT IN (SELECT DISTINCT cliente_id FROM ventas);
```
(Clientes sin compras: el anti-join en SQL.)

### CTE: consultas por pasos
La cláusula `WITH` define tablas temporales con nombre. Hace legibles las consultas largas:
```
WITH por_cliente AS (
    SELECT cliente_id, SUM(valor) AS total, COUNT(*) AS compras
    FROM ventas_detalle
    GROUP BY cliente_id
)
SELECT c.segmento, AVG(total) AS gasto_medio, AVG(compras) AS compras_medias
FROM por_cliente pc
JOIN clientes c USING (cliente_id)
GROUP BY c.segmento;
```

### Funciones de ventana
Calculan algo **sobre un grupo de filas sin colapsarlas**: el equivalente de `transform` en pandas.
```
SELECT cliente_id, fecha, valor,
       ROW_NUMBER() OVER (PARTITION BY cliente_id ORDER BY fecha) AS n_compra,
       SUM(valor)   OVER (PARTITION BY cliente_id ORDER BY fecha) AS acumulado,
       LAG(fecha)   OVER (PARTITION BY cliente_id ORDER BY fecha) AS compra_anterior,
       RANK()       OVER (PARTITION BY ciudad ORDER BY valor DESC) AS rank_en_ciudad
FROM ventas_detalle;
```
| Función | Para qué |
|---|---|
| `ROW_NUMBER`, `RANK`, `DENSE_RANK` | Numerar y clasificar dentro de grupos (top N) |
| `LAG`, `LEAD` | Valor de la fila anterior o siguiente (días entre compras) |
| `SUM ... OVER (ORDER BY ...)` | Acumulados |
| `AVG ... OVER (ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)` | Promedios móviles |

### El patrón "top N por grupo"
```
WITH r AS (
  SELECT ciudad, producto_id, SUM(valor) AS ventas,
         ROW_NUMBER() OVER (PARTITION BY ciudad ORDER BY SUM(valor) DESC) AS rn
  FROM ventas_detalle GROUP BY ciudad, producto_id
)
SELECT * FROM r WHERE rn <= 3;
```
"""),
    L(8, 4, "8.4 SQL desde Python y buenas prácticas", "lectura", r"""
### SQLite: una base de datos en un archivo
SQLite viene incluida en Python y no necesita servidor. Es ideal para aprender y para proyectos pequeños (este campus guarda sus datos en SQLite).
```
import sqlite3
con = sqlite3.connect(":memory:")            # base en memoria
ventas.to_sql("ventas", con, index=False)    # cargar un DataFrame
pd.read_sql("SELECT ...", con)               # consultar y traer un DataFrame
```
Para PostgreSQL, SQL Server o MySQL se usa SQLAlchemy (`create_engine`) con el mismo `pd.read_sql`.

### ¿SQL o pandas?
| Situación | Mejor opción |
|---|---|
| Filtrar y agregar millones de filas en un servidor | SQL |
| Transformaciones complejas, texto, fechas, gráficas | pandas |
| Un proceso que otros mantendrán en la base | SQL (vistas, procedimientos) |
| Exploración rápida de un archivo | pandas |

Lo habitual: SQL para extraer un subconjunto agregado, pandas para el resto. Herramientas como **DuckDB** permiten incluso escribir SQL directamente sobre DataFrames y archivos Parquet.

### Seguridad: consultas parametrizadas
Nunca arme una consulta pegando texto que viene del usuario:
```
pd.read_sql(f"SELECT * FROM clientes WHERE ciudad = '{ciudad}'", con)     # vulnerable
pd.read_sql("SELECT * FROM clientes WHERE ciudad = ?", con, params=(ciudad,))   # correcto
```
La primera permite la **inyección SQL**: un valor malicioso puede modificar o borrar la base.

### Buenas prácticas de escritura
- Palabras clave en mayúsculas, una cláusula por línea, alias cortos y claros.
- Comentarios (`--`) que expliquen el **porqué** de los filtros.
- Evitar `SELECT *` en consultas que se guardan: traer solo lo necesario.
- Verificar el número de filas después de cada `JOIN`, como en pandas.
"""),
    L(8, 5, "8.5 Práctica: consultas SQL sobre Tienda Caribe", "practica", SETUP + r"""
### Enunciado
Carga las tablas de Tienda Caribe en una base SQLite en memoria y responde con SQL:
1. Ventas, pedidos y clientes por ciudad.
2. Clientes del canal web que superan el millón de pesos (HAVING).
3. Gasto medio por cliente según segmento (CTE).
4. Los 2 productos más vendidos en cada ciudad (función de ventana).
5. Días promedio entre compras por cliente (LAG).
6. Verifica que el total de SQL coincide con el de pandas.

```python
import sqlite3
""" + TIENDA + r"""
con = sqlite3.connect(":memory:")
ventas.assign(fecha=ventas["fecha"].dt.strftime("%Y-%m-%d")).to_sql("ventas", con, index=False)
productos.to_sql("productos", con, index=False)
clientes.assign(fecha_registro=clientes["fecha_registro"].dt.strftime("%Y-%m-%d")).to_sql("clientes", con, index=False)
con.execute('''CREATE VIEW detalle AS
    SELECT v.*, p.categoria, p.precio, c.ciudad, c.segmento, v.cantidad * p.precio AS valor
    FROM ventas v JOIN productos p USING (producto_id) LEFT JOIN clientes c USING (cliente_id)''')

q = lambda sql, *p: pd.read_sql(sql, con, params=p)
print(q('''SELECT ciudad, ROUND(SUM(valor) / 1e6, 2) AS millones, COUNT(*) AS pedidos, COUNT(DISTINCT cliente_id) AS clientes
           FROM detalle GROUP BY ciudad ORDER BY millones DESC'''), "\n")

web = q('''SELECT cliente_id, SUM(valor) AS total_web FROM detalle WHERE canal = ?
           GROUP BY cliente_id HAVING SUM(valor) > 1000000 ORDER BY total_web DESC''', "Web")
print("Clientes web con más de 1 millón:", len(web)); print(web.head(3), "\n")

print(q('''WITH por_cliente AS (SELECT cliente_id, segmento, SUM(valor) AS total, COUNT(*) AS compras FROM detalle GROUP BY cliente_id, segmento)
           SELECT segmento, COUNT(*) AS clientes, ROUND(AVG(total)) AS gasto_medio, ROUND(AVG(compras), 1) AS compras_medias
           FROM por_cliente GROUP BY segmento'''), "\n")

print(q('''WITH r AS (SELECT ciudad, producto_id, categoria, SUM(valor) AS ventas,
                  ROW_NUMBER() OVER (PARTITION BY ciudad ORDER BY SUM(valor) DESC) AS rn
           FROM detalle GROUP BY ciudad, producto_id, categoria)
           SELECT ciudad, rn, producto_id, categoria, ventas FROM r WHERE rn <= 2 ORDER BY ciudad, rn''').head(6), "\n")

gaps = q('''WITH o AS (SELECT cliente_id, fecha, LAG(fecha) OVER (PARTITION BY cliente_id ORDER BY fecha) AS anterior FROM ventas)
            SELECT cliente_id, AVG(julianday(fecha) - julianday(anterior)) AS dias_entre_compras, COUNT(*) AS compras
            FROM o WHERE anterior IS NOT NULL GROUP BY cliente_id''')
print(f"Días promedio entre compras (mediana entre clientes): {gaps['dias_entre_compras'].median():.1f}")

total_sql = q("SELECT SUM(valor) AS t FROM detalle")["t"].iloc[0]
v = ventas.merge(productos, on="producto_id")
print(f"Total SQL: {total_sql:,.0f} | total pandas: {(v['cantidad'] * v['precio']).sum():,.0f}")
```

**Interpretación:** las consultas reproducen los resultados de pandas del Módulo 6, y el total de SQL coincide al peso con el de pandas (170.209.500): es la verificación que siempre conviene hacer al pasar de una herramienta a otra. Solo 3 clientes superan el millón de pesos en compras web, y el primero concentra más del doble del segundo. Las empresas gastan en promedio algo más que los hogares (506.000 frente a 433.000 pesos) y compran un poco más seguido. La función de ventana confirma que los dos productos más vendidos son cafés (P001 y P003) en todas las ciudades mostradas. Entre compras de un mismo cliente pasan típicamente unos 34 días, un dato útil para programar recordatorios. La consulta del canal web usa un parámetro (`?`) en lugar de pegar el texto en la consulta.
"""),
    quiz(8, 6, "Quiz Módulo 8", [
        Q("Para filtrar grupos después de agregar se usa:", ["WHERE", "HAVING", "ORDER BY", "LIMIT"], 1, ""),
        Q("La condición correcta para buscar valores nulos es:", ["= NULL", "IS NULL", "== NULL", "LIKE NULL"], 1, ""),
        Q("Una función de ventana se diferencia de GROUP BY en que:", ["No usa columnas", "No colapsa las filas", "Es más lenta siempre", "Solo cuenta"], 1, ""),
        Q("LAG(fecha) OVER (PARTITION BY cliente_id ORDER BY fecha) devuelve:", ["La fecha siguiente", "La fecha de la compra anterior del cliente", "La primera fecha", "El número de compras"], 1, ""),
        Q("Para evitar la inyección SQL se deben usar:", ["Consultas armadas con f-strings", "Consultas parametrizadas", "Mayúsculas", "Vistas"], 1, ""),
    ]),
])

MODULES = [M6, M7, M8]
