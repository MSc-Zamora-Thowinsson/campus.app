"""Nivel intermedio (II): Módulos 9 a 11 (Power Query, modelo de datos y DAX, análisis de hipótesis y finanzas)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA, INFORMES

# ---------------------------------------------------------------------------
# MÓDULO 9
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9 (Intermedio): Power Query: Obtener y Transformar Datos", [
    L(9, 1, "9.1 Qué es Power Query y por qué cambia el trabajo", "lectura", r"""
### El problema que resuelve
Cada mes llega el mismo informe con los mismos problemas: títulos que hay que borrar, columnas en otro orden, nombres escritos de tres formas, totales en medio de los datos. Limpiarlo a mano toma una hora y se repite cada mes, con el riesgo de equivocarse distinto cada vez.

### La solución
**Power Query** (Datos > Obtener y transformar datos) es un motor de transformación incluido en Excel (desde 2016) y en Power BI. Cada operación que se hace en su editor se **graba como un paso**; el mes siguiente, basta reemplazar el archivo y pulsar **Actualizar**: todos los pasos se repiten solos.

### El flujo
1. **Obtener:** conectarse a la fuente (libro de Excel, CSV, carpeta, base de datos, web, SharePoint).
2. **Transformar:** en el editor de Power Query, con clics: filtrar, quitar columnas, cambiar tipos, dividir, combinar, anular dinamización.
3. **Cargar:** a una tabla de Excel, solo como conexión, o al modelo de datos (Módulo 10).

### Pasos aplicados
El panel de la derecha lista cada paso. Se puede hacer clic en cualquiera para ver los datos en ese momento, renombrarlo, eliminarlo o insertar uno nuevo en medio. Es un registro de limpieza automático y auditable: exactamente lo que el Módulo 5 recomendaba documentar.

### Los datos originales no se tocan
Power Query **lee** la fuente y produce una copia transformada. El archivo original queda intacto, que es la primera regla de la reproducibilidad.

### Cuándo usarlo
| Situación | Herramienta |
|---|---|
| Un cálculo por fila sobre datos limpios | Fórmulas |
| Limpieza y preparación que se repite | **Power Query** |
| Unir decenas de archivos de una carpeta | **Power Query** |
| Datos de más de un millón de filas | Power Query + modelo de datos |
"""),
    L(9, 2, "9.2 Transformaciones esenciales", "lectura", r"""
### Limpieza
| Operación | Dónde |
|---|---|
| Quitar filas superiores (títulos) | Inicio > Quitar filas |
| Usar la primera fila como encabezado | Inicio > Usar la primera fila como encabezado |
| Quitar filas en blanco, errores o duplicados | Inicio > Quitar filas |
| Filtrar (quitar la fila TOTAL) | Flecha del encabezado de columna |
| Recortar y limpiar texto | Transformar > Formato > Recortar / Limpiar |
| Poner en mayúscula cada palabra | Transformar > Formato |
| Reemplazar valores ("Bogota" → "Bogotá") | Transformar > Reemplazar valores |
| Cambiar tipo de dato | Ícono del encabezado de la columna |

### Tipos de datos con configuración regional
Al importar un CSV con fechas día/mes/año o con coma decimal, use **Cambiar tipo > Usando configuración regional** y elija Español (Colombia). Es la solución al problema de las fechas ambiguas visto en el curso de Análisis de Datos.

### Columnas nuevas
- **Columna de ejemplos:** escriba el resultado esperado en dos filas y Power Query deduce la transformación (como el Relleno rápido, pero repetible).
- **Columna condicional:** reglas SI…ENTONCES sin escribir código.
- **Columna personalizada:** una fórmula en lenguaje M: `[cantidad] * [precio]`.

### Dividir y extraer
Dividir columna por delimitador o por número de caracteres; extraer texto antes o después de un delimitador; extraer año, mes o día de una fecha.

### Agrupar por
Inicio > Agrupar por resume dentro de Power Query (como una tabla dinámica que se carga como tabla). Útil para reducir millones de filas a un resumen antes de cargarlas.

### El orden de los pasos importa
Filtrar antes de transformar procesa menos filas. Y cambiar el tipo de dato **después** de limpiar el texto evita errores: si una columna tiene "1.250.000" con puntos de miles y se cambia a número antes de quitarlos, aparecen errores.
"""),
    L(9, 3, "9.3 Anular dinamización, anexar y combinar consultas", "lectura", r"""
### Anular dinamización (unpivot)
La operación estrella de Power Query. Convierte una tabla **ancha** (una columna por categoría o por mes) en una **larga** (una fila por combinación), el formato que necesitan las tablas dinámicas y los modelos:
| Sucursal | Café | Snacks | → | Sucursal | Categoría | Ventas |
|---|---|---|---|---|---|---|
| Cali | 1.259.000 | 859.000 | | Cali | Café | 1.259.000 |
| | | | | Cali | Snacks | 859.000 |

Se seleccionan las columnas que **no** se deben deshacer (Sucursal) y se elige "Anular dinamización de **otras** columnas". Así, si el mes siguiente aparece una categoría nueva, también queda incluida.

### Anexar consultas (append)
Apila tablas con las mismas columnas una debajo de otra: los informes de enero, febrero y marzo en una sola tabla. Las columnas se emparejan **por nombre**, no por posición: "Lácteos" y "Lacteos" quedan como dos columnas distintas, con vacíos. Hay que normalizar los nombres antes de anexar, o después de anular la dinamización.

### Combinar consultas (merge)
Es el equivalente de BUSCARX o de un `merge` de pandas: une dos tablas por una columna clave.
| Tipo de combinación | Conserva |
|---|---|
| Externa izquierda | Todas las filas de la primera tabla |
| Interna | Solo las que coinciden |
| Externa completa | Todas las de ambas |
| Anti izquierda | Las de la primera sin pareja en la segunda |

Después de combinar, se **expande** la columna de la tabla unida para elegir qué campos traer. Igual que en el curso de Análisis de Datos, hay que verificar que la clave sea única en la tabla de búsqueda: si se repite, las filas se multiplican.

### Desde una carpeta
Obtener datos > Desde una carpeta combina todos los archivos de una carpeta con la misma estructura. Cada mes se agrega el archivo nuevo a la carpeta y se actualiza: el proceso que tomaba una mañana toma un clic.
"""),
    L(9, 4, "9.4 El lenguaje M, parámetros y buenas prácticas", "lectura", r"""
### Detrás de los clics: M
Cada paso de Power Query es una línea de **M** (Power Query Formula Language). En Vista > Editor avanzado se ve el código completo:
```
let
    Origen = Excel.CurrentWorkbook(){[Name="Enero"]}[Content],
    Encabezados = Table.PromoteHeaders(Origen),
    SinTotal = Table.SelectRows(Encabezados, each [Sucursal] <> "TOTAL"),
    Largo = Table.UnpivotOtherColumns(SinTotal, {"Sucursal"}, "Categoria", "Ventas"),
    Tipos = Table.TransformColumnTypes(Largo, {{"Ventas", Int64.Type}})
in
    Tipos
```
No hace falta escribir M para usar Power Query, pero leerlo ayuda a entender y a corregir pasos.

### Rasgos de M
- Distingue **mayúsculas y minúsculas**: `"Bogotá" <> "BOGOTÁ"`.
- `each [columna]` se refiere a la columna de la fila actual.
- Las funciones se organizan por familias: `Table.`, `Text.`, `Date.`, `List.`.

### Parámetros
Un **parámetro** (Inicio > Administrar parámetros) guarda un valor reutilizable: la ruta de la carpeta, el año de corte. Si la carpeta cambia de lugar, se cambia el parámetro y no cada consulta.

### Plegado de consultas
Cuando la fuente es una base de datos, Power Query intenta traducir los pasos a SQL y ejecutarlos en el servidor (*query folding*). Los primeros pasos (filtrar, quitar columnas) conviene hacerlos al principio, para que se "plieguen" y viajen menos datos.

### Buenas prácticas
1. Nombres descriptivos para consultas y pasos ("SinFilaTotal", no "Filas filtradas1").
2. Consultas de **staging** (solo conexión) para limpiar cada fuente, y consultas finales que las combinan.
3. Evitar pasos que dependan de posiciones fijas ("quitar la columna 4"): se rompen si cambia el orden.
4. Revisar la columna de **calidad de los datos** (Vista > Calidad de columna): porcentaje de valores válidos, errores y vacíos.
5. Documentar en la descripción de la consulta qué hace y de dónde vienen los datos.
"""),
    L(9, 5, "9.5 Práctica: consolidar los informes de tres meses", "practica", SETUP + r"""
### Enunciado
El libro trae tres hojas (**Enero**, **Febrero** y **Marzo**) con el informe de ventas por sucursal y categoría, tal como lo envía cada mes el área comercial: formato ancho, nombres de sucursal escritos de varias formas, la categoría "Lacteos" sin tilde en febrero, otro orden de columnas y una fila TOTAL al final. Con Power Query:
1. Convierte cada hoja en tabla y cárgala a Power Query (Datos > Desde tabla o rango).
2. En cada consulta: quita la fila TOTAL y la columna Total, recorta y pon en mayúscula cada palabra la sucursal, reemplaza "Bogota" y "Medellin", y agrega una columna `Mes`.
3. Anula la dinamización de las categorías (todas menos Sucursal y Mes) y corrige "Lacteos".
4. Anexa las tres consultas y carga el resultado como tabla.
5. Con una tabla dinámica sobre el resultado: total del trimestre, ventas de café en marzo y sucursal con más ventas.

```python
""" + INFORMES + r"""
partes = []
for mes, df in informes.items():
    d = df[df["Sucursal"] != "TOTAL"].drop(columns="Total")
    d["Sucursal"] = d["Sucursal"].str.strip().str.title().replace({"Bogota": "Bogotá", "Medellin": "Medellín"})
    d = d.melt(id_vars="Sucursal", var_name="Categoria", value_name="Ventas").assign(Mes=mes)
    partes.append(d)
largo = pd.concat(partes, ignore_index=True)
largo["Categoria"] = largo["Categoria"].replace({"Lacteos": "Lácteos"})
print("Filas de la tabla consolidada:", len(largo), "| sucursales:", sorted(largo["Sucursal"].unique()))
print(largo.head(6).to_string(index=False))

print(f"\nTotal del trimestre: {largo['Ventas'].sum():,.0f}")
print(f"Café en marzo: {largo[(largo['Mes'] == 'Marzo') & (largo['Categoria'] == 'Café')]['Ventas'].sum():,.0f}")
suc = largo.groupby("Sucursal")["Ventas"].sum().sort_values(ascending=False)
print(f"Sucursal con más ventas: {suc.index[0]} ({suc.iloc[0]:,.0f})")
print("\nTabla dinámica sucursal × mes (millones):\n", (largo.pivot_table(index="Sucursal", columns="Mes", values="Ventas", aggfunc="sum")[["Enero", "Febrero", "Marzo"]] / 1e6).round(2))

sin_corregir = pd.concat([df[df["Sucursal"] != "TOTAL"] for df in informes.values()])
print("\nSi se anexan sin normalizar: columnas =", list(sin_corregir.columns), "| sucursales distintas =", sin_corregir["Sucursal"].nunique())
```

**Interpretación:** los tres informes anchos (6 sucursales × 5 categorías cada uno) quedan en una sola tabla larga de 90 filas, con las 6 sucursales bien escritas. El trimestre suma 192.025.000 pesos; el café de marzo, 23.220.000; y Bogotá es la sucursal que más vende (56.519.000). La tabla dinámica muestra que todas las sucursales crecen mes a mes. La última línea muestra lo que pasa si se anexan las hojas sin normalizar: aparecen dos columnas de lácteos ("Lácteos" y "Lacteos"), la columna Total queda mezclada con los datos y hay 15 "sucursales" distintas en lugar de 6. Con Power Query, el mes siguiente basta pegar el informe nuevo y pulsar Actualizar: los pasos de limpieza se repiten solos.
"""),
    quiz(9, 6, "Quiz Módulo 9", [
        Q("La gran ventaja de Power Query frente a limpiar a mano es que:", ["Es más bonito", "Los pasos se graban y se repiten al actualizar", "Modifica el archivo original", "No necesita datos"], 1, ""),
        Q("Para convertir una tabla con una columna por categoría en formato largo se usa:", ["Anexar", "Anular dinamización", "Combinar", "Agrupar por"], 1, ""),
        Q("Al anexar consultas, las columnas se emparejan por:", ["Posición", "Nombre", "Tipo", "Color"], 1, ""),
        Q("Combinar consultas en Power Query equivale a:", ["Apilar tablas", "Una búsqueda (unir por una clave)", "Ordenar", "Filtrar"], 1, ""),
        Q("El lenguaje de Power Query se llama:", ["DAX", "M", "VBA", "SQL"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10 (Intermedio): Modelo de Datos, Power Pivot y DAX", [
    L(10, 1, "10.1 Del BUSCARX al modelo de datos", "lectura", r"""
### El límite de las búsquedas
Para analizar ventas por ciudad del cliente y categoría del producto, la solución tradicional es traer con BUSCARX la ciudad y la categoría a la tabla de ventas. Con 6.000 filas funciona; con 2 millones, el libro se vuelve lento, pesado y frágil, y además se repite la misma información miles de veces.

### El modelo de datos
El **modelo de datos** de Excel (el motor de Power Pivot, el mismo de Power BI) guarda varias tablas **relacionadas** en memoria, comprimidas:
- Supera el límite de 1.048.576 filas de una hoja.
- No hace falta traer columnas con BUSCARX: las relaciones conectan las tablas.
- Las tablas dinámicas pueden usar campos de varias tablas a la vez.

### Cómo agregar tablas al modelo
- Al crear una tabla dinámica, marcar "Agregar estos datos al modelo de datos".
- Desde Power Query: Cargar en > Agregar estos datos al modelo de datos.
- Desde la pestaña Power Pivot > Agregar al modelo de datos (Power Pivot viene en Excel para Windows de Microsoft 365 y en las versiones de escritorio para empresas).

### Relaciones
En la **vista de diagrama** de Power Pivot se arrastra la clave de una tabla a la otra: `Ventas[cliente_id]` → `Clientes[cliente_id]`. Cada relación es de **uno a varios**: en Clientes, cada cliente aparece una vez; en Ventas, muchas.

### El esquema en estrella
Igual que en el curso de Análisis de Datos: una tabla de **hechos** (Ventas) en el centro y tablas de **dimensiones** alrededor (Clientes, Productos, Calendario). Es el diseño que hace los modelos rápidos y las medidas simples.
"""),
    L(10, 2, "10.2 La tabla calendario y las relaciones", "lectura", r"""
### Por qué una tabla calendario
Las agrupaciones automáticas de fechas sirven para empezar, pero un modelo serio necesita una **tabla calendario**: una fila por día, sin huecos, con las columnas que el negocio usa:
| Columna | Ejemplo |
|---|---|
| Fecha | 15/03/2026 |
| Año, Mes (número), Nombre del mes | 2026, 3, marzo |
| Trimestre, Semana | T1, 11 |
| Día de la semana, Fin de semana | domingo, VERDADERO |
| Festivo, Día hábil | FALSO, FALSO |
| Año fiscal, Periodo fiscal | Si difiere del calendario |

Se crea en Power Query, con DAX (`CALENDARAUTO()` o `CALENDAR(fecha_inicio; fecha_fin)`) o con una fórmula `SECUENCIA`. Debe marcarse como tabla de fechas (Power Pivot > Diseño > Marcar como tabla de fechas).

### Orden de los meses
"abril, agosto, diciembre…" es el orden alfabético. En Power Pivot, la columna Nombre del mes se ordena por la columna Mes (número) con "Ordenar por columna".

### Reglas de las relaciones
1. La columna del lado "uno" debe tener valores **únicos**.
2. Los tipos de datos deben coincidir (texto con texto, fecha con fecha).
3. La dirección del filtro va de la dimensión a los hechos: elegir una ciudad filtra las ventas.
4. Solo puede haber una relación **activa** entre dos tablas; las demás quedan inactivas y se activan en una medida con `USERELATIONSHIP` (por ejemplo, fecha de pedido y fecha de entrega).

### Problemas típicos
- Ventas con un `cliente_id` que no existe en Clientes: aparecen agrupadas como "(en blanco)" en la tabla dinámica. Es la versión visual del anti-join: hay que investigar esas filas.
- Fechas con hora (15/03/2026 10:32) que no coinciden con la fecha del calendario: hay que quitar la hora.
"""),
    L(10, 3, "10.3 DAX: medidas y columnas calculadas", "lectura", r"""
### Qué es DAX
**DAX** (*Data Analysis Expressions*) es el lenguaje de fórmulas del modelo de datos (y de Power BI). Se parece a las fórmulas de Excel, pero trabaja con **tablas y columnas**, no con celdas.

### Columna calculada frente a medida
| | Columna calculada | Medida |
|---|---|---|
| Se calcula | Una vez por fila, al actualizar | Al vuelo, según los filtros de la tabla dinámica |
| Se guarda | Ocupa memoria en el modelo | No ocupa memoria |
| Uso | Clasificar filas (rango de edad, categoría de venta) | Totales, promedios, porcentajes, comparaciones |
| Ejemplo | `= Ventas[cantidad] * RELATED(Productos[precio])` | `Ventas Totales := SUMX(Ventas; Ventas[cantidad] * RELATED(Productos[precio]))` |

La regla práctica: si el resultado se va a poner en **Valores** de una tabla dinámica, debe ser una **medida**.

### Medidas básicas
```
Ventas Totales := SUMX(Ventas; Ventas[cantidad] * RELATED(Productos[precio]))
Pedidos := COUNTROWS(Ventas)
Clientes := DISTINCTCOUNT(Ventas[cliente_id])
Ticket Medio := DIVIDE([Ventas Totales]; [Pedidos])
```
- `SUMX` recorre la tabla fila por fila y suma una expresión.
- `RELATED` trae un valor de la tabla del lado "uno" de la relación (el BUSCARX del modelo).
- `DIVIDE` evita el error de división por cero.
- Las medidas se reutilizan dentro de otras medidas: `[Ventas Totales]`.

En Excel en español, el separador de argumentos en DAX también suele ser el punto y coma, y las funciones conservan su nombre en inglés.

### El contexto de filtro
La misma medida `[Ventas Totales]` da un valor distinto en cada celda de la tabla dinámica: en la fila "Cali" y la columna "Web" se calcula **solo** con las ventas que cumplen ambas condiciones. Ese conjunto de filtros que llega a la medida se llama **contexto de filtro**, y es la idea central de DAX.
"""),
    L(10, 4, "10.4 CALCULATE e inteligencia de tiempo", "lectura", r"""
### CALCULATE: modificar el contexto
`CALCULATE(expresión; filtro1; filtro2; …)` evalúa una medida **cambiando** los filtros:
```
Ventas Web := CALCULATE([Ventas Totales]; Ventas[canal] = "Web")
Ventas Todas las Ciudades := CALCULATE([Ventas Totales]; ALL(Clientes[ciudad]))
% del Total := DIVIDE([Ventas Totales]; [Ventas Todas las Ciudades])
```
- Un filtro sobre una columna **reemplaza** el filtro que venía de la tabla dinámica sobre esa columna.
- `ALL` **quita** los filtros: es la base de los porcentajes del total.
- `FILTER` permite condiciones más complejas: `CALCULATE([Ventas Totales]; FILTER(Productos; Productos[precio] > 10000))`.

Es la función más importante y más incomprendida de DAX; la mayoría de los cálculos de negocio son variaciones de CALCULATE.

### Inteligencia de tiempo
Con una tabla calendario marcada como tabla de fechas:
```
Ventas Mes Anterior := CALCULATE([Ventas Totales]; DATEADD(Calendario[Fecha]; -1; MONTH))
Variación % := DIVIDE([Ventas Totales] - [Ventas Mes Anterior]; [Ventas Mes Anterior])
Ventas Acumuladas Año := TOTALYTD([Ventas Totales]; Calendario[Fecha])
Ventas Año Anterior := CALCULATE([Ventas Totales]; SAMEPERIODLASTYEAR(Calendario[Fecha]))
```

### Variables en DAX
Igual que LET en Excel:
```
Variación % :=
VAR actual = [Ventas Totales]
VAR anterior = [Ventas Mes Anterior]
RETURN DIVIDE(actual - anterior; anterior)
```

### KPI y jerarquías
Power Pivot permite definir **KPI** (una medida con su meta y umbrales de semáforo) y **jerarquías** (Año > Trimestre > Mes > Día) para navegar en las tablas dinámicas.

### Excel y Power BI
Todo lo aprendido aquí (Power Query, modelo, relaciones, DAX) es exactamente lo que usa Power BI. Un modelo de Excel se puede importar en Power BI Desktop: Excel es la mejor puerta de entrada al análisis de negocio profesional.
"""),
    L(10, 5, "10.5 Práctica: un modelo de ventas con medidas DAX", "practica", SETUP + r"""
### Enunciado
El libro trae las tablas `Ventas`, `Productos` y `Clientes` (sin columnas traídas con BUSCARX) y una tabla `Calendario` de 2025.
1. Agrega las cuatro tablas al modelo de datos y crea las relaciones: Ventas–Productos, Ventas–Clientes y Ventas–Calendario.
2. Crea las medidas: `Ventas Totales`, `Pedidos`, `Clientes`, `Ticket Medio`, `Ventas Web`, `% Web` y `Ventas Mes Anterior`.
3. Construye una tabla dinámica con el mes en filas y las medidas en valores.
4. Responde: ¿cuál es el ticket medio del año?, ¿qué porcentaje vende el canal web?, ¿cuánto compran los clientes del segmento Empresa?, ¿cuántos clientes distintos compraron en diciembre?, ¿cuál fue la variación de diciembre frente a noviembre?

```python
""" + TIENDA + r"""
calendario = pd.DataFrame({"Fecha": pd.date_range("2025-01-01", "2025-12-31")})
calendario["Mes"] = calendario["Fecha"].dt.month
modelo = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "segmento"]], on="cliente_id").merge(calendario, left_on="fecha", right_on="Fecha")
modelo["valor"] = modelo["cantidad"] * modelo["precio"]           # SUMX(Ventas; cantidad * RELATED(precio))

ventas_tot = modelo["valor"].sum()
pedidos = len(modelo)
print(f"Ventas Totales: {ventas_tot:,.0f} | Pedidos: {pedidos} | Clientes: {modelo['cliente_id'].nunique()}")
print(f"Ticket Medio: {ventas_tot / pedidos:,.2f}")
web = modelo.loc[modelo["canal"] == "Web", "valor"].sum()
print(f"Ventas Web: {web:,.0f} | % Web: {web / ventas_tot:.2%}")
print(f"Ventas segmento Empresa: {modelo.loc[modelo['segmento'] == 'Empresa', 'valor'].sum():,.0f}")

por_mes = modelo.groupby("Mes").agg(ventas=("valor", "sum"), pedidos=("venta_id", "count"), clientes=("cliente_id", "nunique"))
por_mes["ticket"] = (por_mes["ventas"] / por_mes["pedidos"]).round(0)
por_mes["mes_anterior"] = por_mes["ventas"].shift(1)
por_mes["variacion_%"] = (100 * (por_mes["ventas"] / por_mes["mes_anterior"] - 1)).round(2)
print("\n", por_mes.to_string())
print(f"\nClientes distintos en diciembre: {por_mes.loc[12, 'clientes']}")
```

**Interpretación:** el modelo reproduce sin una sola columna de BUSCARX los totales de los módulos anteriores: 170.209.500 pesos en 6.000 pedidos de 380 clientes, con un ticket medio de 28.368 pesos. El canal web vende 29,48% y el segmento Empresa compra 39.444.200 pesos. La tabla por mes, que es lo que muestra la tabla dinámica con las medidas, deja ver que diciembre tiene a la vez más pedidos (759) y más clientes distintos (240), mientras el ticket casi no cambia (28.347): el pico de diciembre viene de **más compras**, no de compras más grandes. La variación de diciembre frente a noviembre es +57,91%, y la de julio, −28,96%, es el regreso a la normalidad después del pico de junio.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("Una ventaja del modelo de datos es que:", ["Elimina la necesidad de datos", "Supera el límite de filas de una hoja y relaciona tablas sin BUSCARX", "Solo funciona en Mac", "No permite tablas dinámicas"], 1, ""),
        Q("En una relación de uno a varios, la columna del lado 'uno' debe:", ["Tener valores repetidos", "Tener valores únicos", "Ser numérica siempre", "Estar vacía"], 1, ""),
        Q("Para poner un total en Valores de una tabla dinámica del modelo se crea:", ["Una columna calculada", "Una medida", "Una segmentación", "Un parámetro"], 1, ""),
        Q("CALCULATE sirve para:", ["Sumar celdas", "Evaluar una medida modificando los filtros", "Crear relaciones", "Importar datos"], 1, ""),
        Q("Para las funciones de inteligencia de tiempo se necesita:", ["Una tabla calendario marcada como tabla de fechas", "Macros", "Una tabla dinámica clásica", "Power Query obligatoriamente"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11 (Intermedio): Análisis de Hipótesis y Funciones Financieras", [
    L(11, 1, "11.1 Buscar objetivo y tablas de datos", "lectura", r"""
### ¿Qué pasaría si…?
El análisis de hipótesis responde preguntas como: ¿cuánto debo vender para no perder?, ¿qué cuota pagaría con otra tasa?, ¿cómo cambia la ganancia con el precio y la cantidad?

### Buscar objetivo
Datos > Análisis de hipótesis > **Buscar objetivo**: Excel cambia **una** celda de entrada hasta que una fórmula llega al valor deseado.

*Ejemplo de punto de equilibrio:* precio 25.000, costo variable 15.000, costos fijos 12.000.000. La utilidad es `=(precio - costo_variable) * cantidad - costos_fijos`. Con Buscar objetivo: definir la celda de utilidad, con el valor 0, cambiando la cantidad → 1.200 unidades. Se verifica con álgebra: $12.000.000 / (25.000 - 15.000) = 1.200$.

Buscar objetivo resuelve **una** incógnita y no deja rastro: el resultado reemplaza el valor de la celda. Anote el resultado o use una fórmula cuando exista una solución algebraica.

### Tablas de datos
Datos > Análisis de hipótesis > **Tabla de datos** calcula una fórmula para muchos valores de una o dos entradas:
- **De una variable:** la cuota del crédito para tasas de 18%, 20%, 22%, 24%…
- **De dos variables:** la utilidad para combinaciones de precio (filas) y cantidad (columnas).

La fórmula a evaluar va en la esquina superior izquierda; las entradas en la primera fila y la primera columna; y se indica qué celda del modelo reemplaza cada una. Excel llena la tabla con la función `TABLA()` (TABLE), que se recalcula sola.

Las tablas de datos recalculan todo el modelo por cada celda y pueden volver lento el libro: Fórmulas > Opciones de cálculo > **Automático excepto en las tablas de datos** lo evita.

### Con matrices dinámicas
Muchas tablas de datos se pueden reemplazar por una fórmula que opere con rangos: `=PAGO(tasas/12;36;-30000000)`, con `tasas` una columna de valores, devuelve todas las cuotas a la vez.
"""),
    L(11, 2, "11.2 Escenarios y Solver", "lectura", r"""
### Administrador de escenarios
Un **escenario** guarda un conjunto de valores para varias celdas de entrada: pesimista, base y optimista (crecimiento de ventas, inflación, tasa de cambio). El administrador permite mostrar cada escenario y generar un **informe resumen** que compara los resultados.

Es útil para presentar, pero los escenarios quedan "escondidos" en el menú. Una alternativa más transparente es una tabla de supuestos con una columna por escenario y una celda selectora (`=ELEGIR(escenario;pesimista;base;optimista)` o BUSCARX).

### Solver
**Solver** (complemento que se activa en Archivo > Opciones > Complementos) resuelve problemas de **optimización**: encontrar los valores de varias celdas que maximizan o minimizan un objetivo, respetando restricciones.

*Ejemplo de mezcla de producción:* una empresa produce dos productos con utilidades de 40.000 y 30.000 por unidad; cada uno usa horas de máquina y de mano de obra limitadas. ¿Cuántas unidades de cada uno maximizan la utilidad?
1. **Celda objetivo:** la utilidad total (maximizar).
2. **Celdas variables:** las cantidades de cada producto.
3. **Restricciones:** horas usadas ≤ horas disponibles; cantidades ≥ 0; enteras si corresponde.
4. **Método:** Simplex LP para problemas lineales (rápido y exacto), GRG no lineal para curvas, Evolutionary para problemas difíciles.

### Usos típicos
Asignación de presupuesto entre canales, mezcla de productos, rutas de distribución, programación de turnos, carteras de inversión.

### Cuidados
- Revise que el modelo sea lineal antes de elegir Simplex.
- Un resultado de Solver es tan bueno como sus restricciones: si se olvida que las cantidades deben ser enteras o que hay un mínimo de producción, la "solución óptima" puede ser imposible en la práctica.
- Guarde el modelo de Solver (se guarda con la hoja) y documente las restricciones.
"""),
    L(11, 3, "11.3 Valor del dinero en el tiempo: tasas y créditos", "lectura", r"""
### Tasas en Colombia
En Colombia las tasas se expresan casi siempre como **efectivas anuales** (EA). Para trabajar con cuotas mensuales hay que convertirlas:
$$i_{mensual} = (1 + i_{EA})^{1/12} - 1$$
Una tasa de 24% EA equivale a 1,808% mensual, no a 2% (24/12). En Excel: `=(1+24%)^(1/12)-1`.

La tasa **nominal** anual mes vencido (NMV) sí se divide por 12: 24% NMV = 2% mensual, que equivale a $(1{,}02)^{12} - 1 = 26{,}82\%$ EA. Confundir EA con nominal es un error frecuente al comparar créditos.

### Las cinco variables
| Función | Inglés | Calcula |
|---|---|---|
| PAGO | PMT | La cuota periódica |
| VA | PV | El valor presente |
| VF | FV | El valor futuro |
| TASA | RATE | La tasa de interés |
| NPER | NPER | El número de periodos |

```
=PAGO(tasa_mensual;36;-30000000)
```
La convención de signos: el dinero que **recibe** (el préstamo) y el que **paga** (las cuotas) tienen signos opuestos. Por eso el monto va con signo negativo si se quiere ver la cuota positiva.

### La tabla de amortización
| Columna | Fórmula |
|---|---|
| Interés del mes | `=saldo_anterior * tasa_mensual` |
| Abono a capital | `=cuota - interés` |
| Saldo | `=saldo_anterior - abono` |

`PAGOINT` (IPMT) y `PAGOPRIN` (PPMT) dan el interés y el abono de un periodo específico sin construir la tabla. Al final de la tabla el saldo debe ser 0: es la verificación.

### Abonos extraordinarios
Con la tabla construida, un abono extra en un mes reduce el saldo; se puede recalcular con menor plazo (misma cuota) o con menor cuota (mismo plazo). Es uno de los análisis más útiles para las finanzas personales.

En los créditos reales, la cuota incluye además seguros y otros cargos; la tasa que permite comparar créditos es la que incluye todos los costos.
"""),
    L(11, 4, "11.4 Evaluación de proyectos: VNA y TIR", "lectura", r"""
### Flujo de caja de un proyecto
Una inversión inicial (negativa) seguida de flujos esperados (positivos o negativos) en el tiempo:
| Año | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Flujo | −80.000.000 | 18.000.000 | 22.000.000 | 25.000.000 | 27.000.000 | 30.000.000 |

### Valor presente neto (VPN)
Trae todos los flujos al presente con una tasa de descuento (el costo de oportunidad del dinero):
$$VPN = \sum_{t=0}^{n} \frac{F_t}{(1 + r)^t}$$
En Excel: `=VNA(tasa;flujos_año_1_a_n) + flujo_año_0` (NPV).

**Cuidado:** VNA supone que el primer flujo ocurre al final del periodo 1. Si se incluye la inversión del año 0 dentro del rango, se descuenta un año de más. Es uno de los errores más comunes en evaluación de proyectos en Excel.

### Tasa interna de retorno (TIR)
Es la tasa que hace el VPN igual a cero: `=TIR(flujos_año_0_a_n)` (IRR). Aquí sí se incluye el año 0.

### Criterios de decisión
- **VPN > 0:** el proyecto genera más que la tasa exigida: conviene.
- **TIR > tasa de descuento:** equivalente cuando los flujos son "convencionales" (un solo cambio de signo).

La TIR puede engañar: con varios cambios de signo puede haber varias TIR, y no sirve para comparar proyectos de distinto tamaño. Ante conflicto, manda el VPN.

### Fechas irregulares
Si los flujos no son anuales o regulares, `VNA.NO.PER` (XNPV) y `TIR.NO.PER` (XIRR) usan las fechas reales de cada flujo.

### Sensibilidad
Una tabla de datos de dos variables (tasa de descuento y crecimiento de los flujos) muestra en qué escenarios el VPN se vuelve negativo: la información que más le interesa a quien decide.
"""),
    L(11, 5, "11.5 Práctica: crédito, proyecto y punto de equilibrio", "practica", SETUP + r"""
### Enunciado
1. **Crédito:** 30.000.000 de pesos a 24% EA, a 36 meses. Calcula la tasa mensual, la cuota con PAGO, construye la tabla de amortización y obtén los intereses totales y el saldo después de 12 cuotas.
2. **Comparar tasas:** ¿qué cuota tendría el mismo crédito con 24% NMV? (Crea una tabla de datos de tasas de 18% a 30% EA.)
3. **Proyecto:** con los flujos de 11.4 y una tasa de descuento de 15%, calcula el VPN (VNA + año 0) y la TIR. ¿Qué VPN se obtiene si por error se incluye el año 0 dentro de VNA?
4. **Punto de equilibrio:** precio 25.000, costo variable 15.000 y costos fijos 12.000.000. Usa Buscar objetivo para encontrar la cantidad de equilibrio y el precio que daría una utilidad de 6.000.000 vendiendo 1.500 unidades.

```python
import numpy as np

P, ea, n = 30_000_000, 0.24, 36
im = (1 + ea) ** (1 / 12) - 1
cuota = P * im / (1 - (1 + im) ** -n)
saldo, filas = P, []
for k in range(1, n + 1):
    interes = saldo * im
    abono = cuota - interes
    saldo -= abono
    filas.append((k, interes, abono, saldo))
tabla = np.array(filas)
print(f"Tasa mensual equivalente: {im:.5%} | cuota: {cuota:,.0f}")
print(f"Intereses totales: {tabla[:, 1].sum():,.0f} | saldo después de 12 cuotas: {tabla[11, 3]:,.0f} | saldo final: {tabla[-1, 3]:,.2f}")
nmv = 0.24 / 12
print(f"Cuota con 24% NMV (2% mensual): {P * nmv / (1 - (1 + nmv) ** -n):,.0f} | equivale a {(1 + nmv) ** 12 - 1:.2%} EA")
for t in [0.18, 0.21, 0.24, 0.27, 0.30]:
    m = (1 + t) ** (1 / 12) - 1
    print(f"  {t:.0%} EA → cuota {P * m / (1 - (1 + m) ** -n):,.0f}")

flujos = np.array([-80e6, 18e6, 22e6, 25e6, 27e6, 30e6])
r = 0.15
vpn = sum(f / (1 + r) ** t for t, f in enumerate(flujos))
vpn_mal = sum(f / (1 + r) ** (t + 1) for t, f in enumerate(flujos))
lo, hi = 0.0, 1.0
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if sum(f / (1 + mid) ** t for t, f in enumerate(flujos)) > 0 else (lo, mid)
print(f"\nVPN al 15%: {vpn:,.0f} | TIR: {mid:.2%} | VPN con el error de incluir el año 0 en VNA: {vpn_mal:,.0f}")

precio, cv, cf = 25_000, 15_000, 12_000_000
print(f"\nCantidad de equilibrio: {cf / (precio - cv):,.0f} unidades")
print(f"Precio para ganar 6.000.000 con 1.500 unidades: {(6_000_000 + cf) / 1500 + cv:,.0f}")
```

**Interpretación:** el 24% EA equivale a 1,809% mensual y da una cuota de 1.141.142 pesos; en tres años se pagan 11.081.106 pesos de intereses, y después de 12 cuotas todavía se deben 22.058.450 (el saldo final de la tabla es 0, que es la verificación). El mismo 24% expresado como NMV sube la cuota a 1.176.986, porque en realidad equivale a 26,82% EA: por eso los créditos se comparan siempre en EA. El proyecto **no** pasa: con una tasa de descuento de 15%, el VPN es −922.120 y la TIR (14,55%) queda por debajo de la tasa exigida; las dos medidas dicen lo mismo. Incluir el año 0 dentro de VNA cambia el resultado a −801.843: aquí no cambia la decisión, pero el error descuenta todos los flujos un año de más y en otros proyectos sí la cambia. El punto de equilibrio es de 1.200 unidades, y para ganar 6.000.000 vendiendo 1.500 unidades el precio tendría que subir a 27.000.
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("Buscar objetivo cambia:", ["Varias celdas a la vez con restricciones", "Una celda de entrada para que una fórmula llegue a un valor", "El formato", "Los datos de origen"], 1, ""),
        Q("Una tasa de 24% EA equivale mensualmente a:", ["2%", "Aproximadamente 1,81%", "24%", "0,24%"], 1, "(1,24)^(1/12) − 1."),
        Q("En =VNA(tasa;rango), el flujo del año 0 debe:", ["Incluirse dentro del rango", "Sumarse por fuera de VNA", "Omitirse", "Multiplicarse por la tasa"], 1, ""),
        Q("Para maximizar la utilidad con restricciones de recursos se usa:", ["Buscar objetivo", "Solver", "Tabla dinámica", "Formato condicional"], 1, ""),
        Q("Si el VPN y la TIR dan recomendaciones contrarias entre dos proyectos, manda:", ["La TIR", "El VPN", "El plazo", "El primero calculado"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11]
