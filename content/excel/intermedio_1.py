"""Nivel intermedio (I): Módulos 6 a 8 (matrices dinámicas, tablas dinámicas, gráficos)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 6
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6 (Intermedio): Fórmulas de Matriz Dinámica", [
    L(6, 1, "6.1 El desbordamiento: una fórmula, muchos resultados", "lectura", r"""
### Un cambio de paradigma
Hasta 2018, cada fórmula de Excel devolvía **un** valor en **una** celda. Las **matrices dinámicas** (Microsoft 365, Excel 2021 y 2024) permiten que una fórmula devuelva una tabla completa que se **desborda** a las celdas vecinas.
```
=UNICOS(Ventas[ciudad])
```
escrita en una sola celda devuelve las seis ciudades, una debajo de otra.

### El rango desbordado
- Solo la primera celda contiene la fórmula; las demás muestran el resultado en gris en la barra de fórmulas.
- Se marca con un borde azul.
- Se referencia con el **operador de desbordamiento** `#`: si UNICOS está en H2, `=CONTARA(H2#)` cuenta las ciudades, y crece o se encoge con el resultado.

### #¡DESBORDAMIENTO!
Aparece cuando hay algo escrito en las celdas donde el resultado necesita desbordarse. Excel muestra con un borde punteado el área que necesita. La solución es liberar esas celdas, no mover la fórmula a un lugar con más espacio "por si acaso".

### Operaciones con rangos completos
Las operaciones entre rangos ahora devuelven rangos:
```
=Ventas[cantidad]*Ventas[precio]         → 6.000 valores
=SUMA(Ventas[cantidad]*Ventas[precio])   → el total, sin SUMAPRODUCTO
```
Ya no hace falta Ctrl + Mayús + Entrar.

### Compatibilidad
Un libro con matrices dinámicas abierto en Excel 2019 o anterior muestra las fórmulas como fórmulas de matriz antiguas (con llaves) y los resultados no se actualizan si cambia el tamaño. Si el libro va a circular entre versiones antiguas, hay que tenerlo en cuenta.

### La intersección implícita: @
En libros antiguos, una fórmula como `=A:A` en la fila 5 devolvía el valor de A5. Para mantener ese comportamiento, Excel moderno agrega `@` (`=@A:A`) cuando abre esos libros. Si ve un `@` inesperado, es por compatibilidad.
"""),
    L(6, 2, "6.2 FILTRAR, ORDENAR, ORDENARPOR y UNICOS", "lectura", r"""
### FILTRAR (FILTER)
`=FILTRAR(matriz;incluir;[si_vacío])`
```
=FILTRAR(Ventas;Ventas[canal]="Web";"Sin ventas")
=FILTRAR(Ventas;(Ventas[canal]="Web")*(MES(Ventas[fecha])=12))          → Y
=FILTRAR(Ventas;(Ventas[ciudad]="Cali")+(Ventas[ciudad]="Cartagena"))   → O
```
El filtro es una **fórmula**: si cambian los datos o el criterio (por ejemplo, una celda con una lista desplegable), el resultado se actualiza solo, sin volver a aplicar el autofiltro.

### ORDENAR (SORT) y ORDENARPOR (SORTBY)
```
=ORDENAR(FILTRAR(Ventas;Ventas[canal]="Web");7;-1)       → ordena por la columna 7, descendente
=ORDENARPOR(Productos[producto_id];Productos[precio];-1)  → ordena por otra columna, aunque no se muestre
```

### UNICOS (UNIQUE)
```
=UNICOS(Ventas[ciudad])                 → lista de valores distintos
=CONTARA(UNICOS(Ventas[cliente_id]))    → número de clientes distintos
=UNICOS(Ventas[cliente_id];;VERDADERO)  → los que aparecen una sola vez
```
Contar valores distintos era difícil antes de UNICOS; hoy es una línea.

### Combinarlas
Las funciones se anidan como piezas:
```
=ORDENAR(UNICOS(FILTRAR(Ventas[cliente_id];Ventas[ciudad]="Cali")))
```
devuelve, ordenados, los clientes distintos de Cali.

### Listas desplegables dinámicas
Una validación de datos (Módulo 5) cuya fuente es `=$H$2#` (el resultado de UNICOS) se actualiza sola cuando aparece una ciudad nueva.
"""),
    L(6, 3, "6.3 SECUENCIA, TOMAR, EXCLUIR, APILAR y ELEGIRCOLS", "lectura", r"""
### Generar
| Función | Inglés | Ejemplo |
|---|---|---|
| SECUENCIA | SEQUENCE | `=SECUENCIA(12)` → 1 a 12 |
| MATRIZALEAT | RANDARRAY | `=MATRIZALEAT(5;3)` → 5 × 3 aleatorios |

Un calendario del mes: `=FECHA(2026;3;1)+SECUENCIA(31;1;0)`; los meses del año: `=FECHA(2026;SECUENCIA(1;12);1)` (en una fila).

### Recortar y elegir
| Función | Inglés | Qué hace |
|---|---|---|
| TOMAR | TAKE | Las primeras (o últimas, con negativo) n filas o columnas |
| EXCLUIR | DROP | Quita las primeras o últimas n |
| ELEGIRCOLS | CHOOSECOLS | Elige columnas por número: `=ELEGIRCOLS(Ventas;1;3;7)` |
| ELEGIRFILAS | CHOOSEROWS | Elige filas |

El "top 5" en una fórmula:
```
=TOMAR(ORDENAR(Resumen;2;-1);5)
```

### Combinar
| Función | Inglés | Qué hace |
|---|---|---|
| APILARV | VSTACK | Une rangos uno debajo de otro |
| APILARH | HSTACK | Une rangos uno al lado del otro |

Unir las hojas de enero, febrero y marzo con encabezado único:
```
=APILARV(Ene!A1:F200;EXCLUIR(Feb!A1:F200;1);EXCLUIR(Mar!A1:F200;1))
```
(Para procesos repetidos con muchos archivos, Power Query es más robusto: Módulo 9.)

### Reorganizar
- `AJUSTARFILAS` / `AJUSTARCOLS` (WRAPROWS / WRAPCOLS): convierten una lista en una tabla de n columnas.
- `ENFILA` / `ENCOL` (TOROW / TOCOL): convierten una tabla en una sola fila o columna, y pueden ignorar vacíos y errores.
- `TRANSPONER` (TRANSPOSE): filas por columnas.
"""),
    L(6, 4, "6.4 LET: fórmulas legibles y eficientes", "lectura", r"""
### El problema
Una fórmula larga repite cálculos y es difícil de leer:
```
=SI(SUMA(FILTRAR(Ventas[valor];Ventas[ciudad]=J2))>5000000;SUMA(FILTRAR(Ventas[valor];Ventas[ciudad]=J2))*0,02;0)
```
El FILTRAR se calcula dos veces y cualquier cambio hay que hacerlo en dos lugares.

### LET
`=LET(nombre1;valor1;nombre2;valor2;…;cálculo)` asigna nombres a resultados intermedios **dentro** de la fórmula:
```
=LET(
    ventas_ciudad; SUMA(FILTRAR(Ventas[valor];Ventas[ciudad]=J2));
    meta; 5000000;
    SI(ventas_ciudad>meta;ventas_ciudad*0,02;0)
)
```

### Ventajas
1. **Legibilidad:** los nombres explican qué es cada parte.
2. **Eficiencia:** cada cálculo se hace una sola vez.
3. **Mantenimiento:** un cambio en un solo lugar.

### Escribir en varias líneas
Alt + Entrar dentro de la barra de fórmulas inserta saltos de línea; la barra se puede ampliar. Una fórmula LET bien indentada se lee como un pequeño programa.

### Un ejemplo completo: resumen por ciudad en una fórmula
```
=LET(
    ciudades; ORDENAR(UNICOS(Ventas[ciudad]));
    totales; SUMAR.SI.CONJUNTO(Ventas[valor];Ventas[ciudad];ciudades);
    APILARH(ciudades;totales;totales/SUMA(totales))
)
```
Devuelve una tabla de tres columnas (ciudad, ventas, participación) que se actualiza sola. En Microsoft 365, AGRUPARPOR (Módulo 7) lo hace con una función.

### Cuándo no
Si el cálculo es corto, LET no aporta. Si se vuelve un programa de 30 líneas, quizá es momento de una columna auxiliar, de Power Query o de LAMBDA (Módulo 13).
"""),
    L(6, 5, "6.5 Práctica: análisis de ventas con matrices dinámicas", "practica", SETUP + r"""
### Enunciado
Con la tabla `Ventas` del libro (ya trae precio, categoría, ciudad y valor):
1. `=UNICOS(Ventas[ciudad])` y `=CONTARA(UNICOS(Ventas[cliente_id]))`: ¿cuántas ciudades y cuántos clientes distintos?
2. `=SUMA(FILTRAR(Ventas[valor];(Ventas[canal]="Web")*(MES(Ventas[fecha])=12)))`: ventas web de diciembre.
3. Los 5 clientes con más compras: `=TOMAR(ORDENAR(APILARH(UNICOS(Ventas[cliente_id]);SUMAR.SI.CONJUNTO(Ventas[valor];Ventas[cliente_id];UNICOS(Ventas[cliente_id])));2;-1);5)`. Reescríbela con LET.
4. ¿Cuántos productos distintos de café se vendieron? `=CONTARA(UNICOS(FILTRAR(Ventas[producto_id];Ventas[categoria]="Café")))`.
5. Un calendario de diciembre de 2025 con `SECUENCIA` y, al lado, las ventas de cada día con SUMAR.SI.CONJUNTO.

```python
""" + TIENDA + r"""
v = (ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id"))
v["valor"] = v["cantidad"] * v["precio"]
print("Ciudades:", sorted(v["ciudad"].unique()), "| clientes distintos:", v["cliente_id"].nunique())
web_dic = v[(v["canal"] == "Web") & (v["fecha"].dt.month == 12)]
print(f"Ventas web de diciembre: {web_dic['valor'].sum():,.0f} ({len(web_dic)} ventas)")
top5 = v.groupby("cliente_id")["valor"].sum().sort_values(ascending=False).head(5)
print("Top 5 clientes:\n", top5)
print("Productos distintos de café vendidos:", v.loc[v["categoria"] == "Café", "producto_id"].nunique())
dic = pd.date_range("2025-12-01", "2025-12-31")
por_dia = v.groupby("fecha")["valor"].sum().reindex(dic, fill_value=0)
print(f"\nDiciembre: día de mayor venta {por_dia.idxmax():%d/%m/%Y} ({por_dia.max():,.0f}) | menor {por_dia.idxmin():%d/%m/%Y} ({por_dia.min():,.0f})")
```

**Interpretación:** Tienda Caribe vende en 6 ciudades a 380 clientes distintos, cifras que antes de UNICOS exigían una tabla dinámica o una columna auxiliar. Las ventas web de diciembre suman 6.204.900 pesos en 214 ventas. El top 5 muestra la concentración: el primer cliente (C0064) compró 12,8 millones, más del doble del segundo. Se vendieron los 6 productos de café del catálogo. En el calendario de diciembre, el día de mayor venta fue el domingo 7 (1.198.600 pesos) y el de menor, el 26 (294.100), justo después de Navidad. Todas estas fórmulas se recalculan solas si cambia la tabla de ventas: no hay que volver a filtrar ni a copiar nada.
"""),
    quiz(6, 6, "Quiz Módulo 6", [
        Q("El error #¡DESBORDAMIENTO! significa que:", ["La fórmula está mal escrita", "Hay celdas ocupadas donde el resultado necesita desbordarse", "Falta un dato", "Se dividió por cero"], 1, ""),
        Q("Si UNICOS está en H2, el rango completo de su resultado se referencia con:", ["H2:H", "H2#", "H2@", "$H$2"], 1, ""),
        Q("Para filtrar con condición O en FILTRAR se:", ["Multiplican las condiciones", "Suman las condiciones", "Usa Y()", "Usan dos FILTRAR"], 1, ""),
        Q("=TOMAR(ORDENAR(rango;2;-1);5) devuelve:", ["Las 5 últimas filas", "Las 5 filas con mayor valor en la columna 2", "5 columnas", "Un error"], 1, ""),
        Q("La principal ventaja de LET es:", ["Usar menos memoria siempre", "Nombrar cálculos intermedios y no repetirlos", "Crear gráficos", "Proteger la hoja"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7 (Intermedio): Tablas Dinámicas y Resúmenes con Fórmulas", [
    L(7, 1, "7.1 Crear una tabla dinámica", "lectura", r"""
### Qué es
Una **tabla dinámica** (PivotTable) resume miles de filas en segundos arrastrando campos: ventas por ciudad, por mes, por categoría, sin escribir fórmulas. Es probablemente la herramienta de análisis más poderosa por esfuerzo invertido.

### Requisitos de los datos
Datos en formato tabla (Módulo 5): una fila por registro, encabezados únicos, sin filas en blanco ni subtotales. Lo ideal es crear la tabla dinámica **desde una tabla de Excel** (Insertar > Tabla dinámica con una celda de la tabla seleccionada), para que al actualizar incluya las filas nuevas.

### Las cuatro áreas
| Área | Para qué |
|---|---|
| **Filas** | Las categorías que aparecen hacia abajo (ciudad) |
| **Columnas** | Las categorías que aparecen hacia la derecha (canal) |
| **Valores** | Lo que se resume (suma de valor, cuenta de venta_id) |
| **Filtros** | Filtrar todo el informe (solo 2025, solo hogares) |

### Configurar los valores
Clic derecho > Configuración de campo de valor:
- **Resumir por:** suma, cuenta, promedio, máximo, mínimo, **recuento distinto** (este último requiere agregar los datos al modelo de datos, Módulo 10).
- **Formato de número:** se aplica al campo, no a las celdas, y se conserva al actualizar.

### Actualizar
Una tabla dinámica **no se recalcula sola** al cambiar los datos: hay que actualizar (clic derecho > Actualizar, o Datos > Actualizar todo; Alt + F5). Olvidarlo es la fuente de muchos informes con cifras viejas. Se puede configurar para que se actualice al abrir el libro.

### Diseño
Pestaña Diseño: formato tabular (las etiquetas en columnas separadas, ideal para seguir trabajando con los datos), repetir etiquetas, subtotales y totales generales activados o no, estilos con filas con bandas.
"""),
    L(7, 2, "7.2 Agrupar, mostrar valores como y campos calculados", "lectura", r"""
### Agrupar fechas
Al poner un campo de fecha en filas, Excel lo agrupa automáticamente por años, trimestres y meses (se puede cambiar con clic derecho > Agrupar). Para agrupar por semana, se agrupa por días con intervalo de 7.

### Agrupar números y texto
- Números: rangos de valor (0–20.000, 20.000–40.000…) con clic derecho > Agrupar.
- Texto: seleccionar varios elementos y agruparlos ("Costa" = Barranquilla, Cartagena, Santa Marta).

### Mostrar valores como
Sin cambiar los datos, el mismo campo se puede mostrar como:
| Opción | Responde |
|---|---|
| % del total general | ¿Qué parte del total es cada celda? |
| % del total de columnas / filas | Composición dentro de cada columna o fila |
| % del total del elemento primario | Participación dentro del grupo superior |
| Diferencia de / % de diferencia de | Variación frente al mes anterior o a una categoría base |
| Total en | Acumulado (por ejemplo, ventas acumuladas del año) |
| Clasificar de mayor a menor | Ranking |

Un truco frecuente: arrastrar el **mismo campo** dos veces a Valores, uno como suma y otro como % del total.

### Campos y elementos calculados
- **Campo calculado** (Analizar > Campos, elementos y conjuntos): una fórmula entre campos, por ejemplo `=valor/cantidad` (precio promedio). Opera sobre las **sumas**, no fila por fila: `=precio*cantidad` como campo calculado multiplica la suma de precios por la suma de cantidades, un resultado sin sentido. Esos cálculos van en una columna de la tabla de origen.
- Las **medidas DAX** del modelo de datos (Módulo 10) son la forma moderna y correcta de crear cálculos en tablas dinámicas.

### Ver el detalle
Doble clic en cualquier valor de la tabla dinámica crea una hoja nueva con las filas que lo componen: la mejor forma de verificar una cifra sospechosa.
"""),
    L(7, 3, "7.3 Segmentaciones, escalas de tiempo y gráficos dinámicos", "lectura", r"""
### Segmentaciones de datos
Las **segmentaciones** (Insertar > Segmentación de datos) son botones para filtrar: uno por cada ciudad, canal o categoría. Ventajas sobre el filtro de la tabla dinámica:
- Se ve qué está filtrado.
- Se puede conectar **una** segmentación a **varias** tablas dinámicas (clic derecho > Conexiones de informe), siempre que provengan de la misma fuente.
- Son táctiles y fáciles de usar para quien no conoce Excel.

### Escalas de tiempo
Una **escala de tiempo** es una segmentación para fechas: se arrastra para elegir días, meses, trimestres o años.

### Gráficos dinámicos
Un gráfico dinámico (Insertar > Gráfico dinámico) está conectado a la tabla dinámica: cambia con sus filtros y segmentaciones. Con dos o tres tablas dinámicas, sus gráficos y segmentaciones compartidas se arma un **tablero** básico (Módulo 15).

### Buenas prácticas
- Una tabla dinámica por pregunta, en una hoja de cálculos; el tablero en otra hoja.
- Nombre cada tabla dinámica (Analizar > Nombre) para reconocerla al conectar segmentaciones.
- Desactive "Autoajustar el ancho de las columnas al actualizar" para que el diseño del tablero no se mueva.
- Fije el orden de los meses y las categorías: Excel ordena alfabéticamente si el campo es texto.

### IMPORTARDATOSDINAMICOS
Al hacer clic en una celda de una tabla dinámica mientras se escribe una fórmula, Excel genera `=IMPORTARDATOSDINAMICOS("valor";$A$3;"ciudad";"Cali")` (GETPIVOTDATA). Es útil porque la referencia no se rompe si la tabla cambia de forma. Si se prefiere la referencia simple, se desactiva en Analizar > Opciones > Generar GetPivotData.
"""),
    L(7, 4, "7.4 AGRUPARPOR y PIVOTARPOR: la tabla dinámica en una fórmula", "lectura", r"""
### Dos funciones nuevas
Desde septiembre y octubre de 2024, Microsoft 365 incluye dos funciones que construyen resúmenes con una fórmula, sin actualizar:
- **AGRUPARPOR** (GROUPBY): agrupa por filas.
- **PIVOTARPOR** (PIVOTBY): agrupa por filas y columnas.

### Sintaxis básica
```
=AGRUPARPOR(Ventas[ciudad];Ventas[valor];SUMA)
=PIVOTARPOR(Ventas[categoria];Ventas[canal];Ventas[valor];SUMA)
```
Tres argumentos bastan: por qué agrupar, qué valores resumir y con qué función. La función (SUMA, PROMEDIO, CONTARA, MAX…) se pasa como argumento, sin paréntesis: es una **función LAMBDA** (Módulo 13).

### Argumentos opcionales
- Encabezados, totales y subtotales.
- **Orden:** `-2` ordena por la segunda columna del resultado, descendente.
- **Filtro:** `(Ventas[canal]<>"WhatsApp")` resume solo lo que cumple la condición.
- **PERCENTOF** como función: `=AGRUPARPOR(Ventas[ciudad];Ventas[valor];PERCENTOF)` da la participación de cada ciudad.

### Tabla dinámica o AGRUPARPOR
| Aspecto | Tabla dinámica | AGRUPARPOR / PIVOTARPOR |
|---|---|---|
| Actualización | Manual | Automática |
| Interactividad | Arrastrar campos, segmentaciones | Editar la fórmula |
| Combinar con otras fórmulas | Difícil | Natural (dentro de LET, FILTRAR…) |
| Disponibilidad | Todas las versiones | Solo Microsoft 365 |
| Grandes volúmenes y modelo de datos | Sí | Limitada al libro |

Son complementarias: la tabla dinámica para explorar arrastrando, AGRUPARPOR para un resumen fijo que forma parte de un cálculo más grande o de un tablero que debe actualizarse solo.

### Equivalente en versiones anteriores
Una matriz de SUMAR.SI.CONJUNTO con UNICOS en filas y TRANSPONER(UNICOS) en columnas produce el mismo resultado con un poco más de trabajo.
"""),
    L(7, 5, "7.5 Práctica: tablas dinámicas de ventas", "practica", SETUP + r"""
### Enunciado
Con la tabla `Ventas` del libro:
1. Crea una tabla dinámica con ciudad en filas, categoría en columnas y suma de valor.
2. Agrega el valor por segunda vez como **% del total general**. ¿Qué participación tiene Bogotá?
3. Pon la fecha en filas agrupada por meses: ¿cuál es el mes de mayor venta y cuánto vendió?
4. Con **Mostrar valores como > % de diferencia de** (mes anterior): ¿cuánto creció diciembre frente a noviembre?
5. Agrega segmentaciones de canal y de segmento. ¿Cuánto vende el café en Barranquilla?
6. Reproduce el resumen por ciudad con `=AGRUPARPOR(Ventas[ciudad];Ventas[valor];SUMA;;;-2)` y el de ciudad por canal con `PIVOTARPOR`.

```python
""" + TIENDA + r"""
v = (ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad", "segmento"]], on="cliente_id"))
v["valor"] = v["cantidad"] * v["precio"]
td = v.pivot_table(index="ciudad", columns="categoria", values="valor", aggfunc="sum", margins=True, margins_name="Total general")
print((td / 1e6).round(2))
part = v.groupby("ciudad")["valor"].sum() / v["valor"].sum()
print("\n% del total por ciudad:", (100 * part).round(2).sort_values(ascending=False).to_dict())

mes = v.groupby(v["fecha"].dt.month)["valor"].sum()
print(f"\nMes de mayor venta: {mes.idxmax()} con {mes.max():,.0f}")
print(f"Diciembre frente a noviembre: {mes[12] / mes[11] - 1:+.2%}")
print(f"Café en Barranquilla: {v[(v['categoria'] == 'Café') & (v['ciudad'] == 'Barranquilla')]['valor'].sum():,.0f}")
print("\nAGRUPARPOR ordenado (-2):\n", v.groupby("ciudad")["valor"].sum().sort_values(ascending=False))
print("\nPIVOTARPOR ciudad × canal (millones):\n", (v.pivot_table(index="ciudad", columns="canal", values="valor", aggfunc="sum") / 1e6).round(2))
```

**Interpretación:** Bogotá es la ciudad que más vende (28,55% del total), seguida muy de cerca por Barranquilla (26,49%); Cali es la más pequeña (6,37%). El café es la primera categoría en casi todas las ciudades, excepto en Cartagena, donde vende más el aseo. Diciembre es el mes de mayor venta (21.515.600 pesos), un 57,91% más que noviembre. El café en Barranquilla suma 14.610.000 pesos. AGRUPARPOR con orden `-2` reproduce la tabla por ciudad ordenada de mayor a menor, y PIVOTARPOR la de ciudad por canal, que muestra que la tienda física aporta más de la mitad de las ventas en todas las ciudades. A diferencia de la tabla dinámica, estas fórmulas no hay que actualizarlas.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("Después de agregar filas a los datos, una tabla dinámica:", ["Se actualiza sola", "Debe actualizarse (Alt + F5)", "Se elimina", "Da error"], 1, ""),
        Q("Para ver la participación de cada ciudad sin cambiar los datos se usa:", ["Un campo calculado", "Mostrar valores como % del total general", "Una segmentación", "Quitar duplicados"], 1, ""),
        Q("Un campo calculado =precio*cantidad en una tabla dinámica:", ["Calcula bien el valor de cada venta", "Multiplica las sumas, no fila por fila", "Da error", "Cuenta ventas"], 1, ""),
        Q("Una segmentación puede filtrar varias tablas dinámicas si:", ["Están en el mismo libro y provienen de la misma fuente", "Tienen el mismo nombre", "Son gráficos", "Nunca"], 0, ""),
        Q("La principal diferencia de AGRUPARPOR frente a una tabla dinámica es que:", ["Es más lenta", "Se recalcula automáticamente como cualquier fórmula", "Funciona en Excel 2010", "Tiene segmentaciones"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8 (Intermedio): Gráficos que Comunican", [
    L(8, 1, "8.1 Elegir el gráfico adecuado", "lectura", r"""
### La pregunta decide el gráfico
| Pregunta | Gráfico en Excel |
|---|---|
| ¿Cómo cambia en el tiempo? | Líneas (o columnas si son pocos periodos) |
| ¿Cómo se comparan categorías? | Barras (horizontales si los nombres son largos), **ordenadas** |
| ¿Qué parte del total es cada una? | Barras apiladas al 100%; circular solo con 2 o 3 partes |
| ¿Cómo se distribuye una variable? | Histograma, cuadro y bigotes |
| ¿Se relacionan dos variables? | Dispersión (XY) |
| ¿Cómo se pasa de un valor a otro? | Cascada |
| ¿Cuánto aporta cada categoría al acumulado? | Pareto |
| ¿Dónde ocurre? | Mapa coroplético |

### Gráficos recomendados
Insertar > Gráficos recomendados propone opciones según los datos. Es un buen punto de partida, pero la decisión debe salir de la pregunta.

### Combinados y eje secundario
El gráfico combinado muestra, por ejemplo, ventas en columnas y margen (%) en línea con un eje secundario. Úselo con cuidado: dos ejes con escalas distintas sugieren relaciones que dependen de la escala elegida. Cuando las magnitudes son comparables, un solo eje o dos gráficos separados comunican mejor.

### Gráficos que conviene evitar
- **3D:** deforman las proporciones.
- **Circulares con muchas porciones:** el ojo compara mal ángulos y áreas.
- **Radiales** para el público general.
- **Barras con el eje que no empieza en cero:** exageran diferencias.
"""),
    L(8, 2, "8.2 Dar formato: menos es más", "lectura", r"""
### El principio
Edward Tufte llamó *data-ink ratio* a la proporción de "tinta" que muestra datos frente a la decoración. Excel, por defecto, agrega elementos que no aportan; un buen gráfico de negocio se logra **quitando**:
1. Leyenda: si hay una sola serie, elimínela; si hay varias, etiquete las líneas directamente.
2. Líneas de división: más suaves o ninguna.
3. Bordes, sombras, degradados y efectos: fuera.
4. Decimales en las etiquetas: los mínimos necesarios.
5. Ejes: si se ponen etiquetas de datos, el eje vertical puede sobrar.

### El título dice la conclusión
En lugar de "Ventas por mes", "Diciembre concentró 13% de las ventas del año". El lector sabe qué mirar antes de mirar.

### Color con intención
- Un color base (gris o azul suave) para todo, y un color de **resalte** para lo importante (el mes actual, la categoría que cayó).
- Colores consistentes: si "Web" es naranja en un gráfico, lo es en todos.
- Evitar depender solo del rojo frente al verde.

### Formatos de número en gráficos
En el eje y las etiquetas, `#.##0,,"M"` muestra millones ("13M") sin cambiar los datos: cada coma al final divide entre mil.

### Plantillas
Un gráfico bien formateado se guarda como plantilla (clic derecho > Guardar como plantilla) y se aplica a los demás: consistencia en todo el informe sin repetir el trabajo.

### Accesibilidad
Clic derecho > Editar texto alternativo: una descripción del gráfico para lectores de pantalla. En informes públicos es una obligación de buena práctica.
"""),
    L(8, 3, "8.3 Gráficos especiales: cascada, Pareto, histograma y mapas", "lectura", r"""
### Cascada (waterfall)
Muestra cómo un valor inicial llega a un final por aumentos y disminuciones: de las ventas al margen neto (menos costos, menos gastos, menos impuestos), o del presupuesto a la ejecución. Los totales intermedios se marcan con "Establecer como total".

### Pareto
Barras ordenadas de mayor a menor con una línea de porcentaje acumulado. Responde "¿qué pocas causas explican la mayoría del efecto?": productos que concentran las ventas, motivos de reclamo más frecuentes.

### Histograma y cuadro y bigotes
- **Histograma:** distribución de una variable (valor de las ventas, salarios). Se ajusta el ancho de los intervalos (bins).
- **Cuadro y bigotes:** mediana, cuartiles y atípicos; varios cuadros comparan grupos.

### Mapas
El **mapa coroplético** colorea regiones según un valor: ventas por departamento. Excel geocodifica los nombres con un servicio en línea (Bing): los nombres deben ser claros ("Atlántico, Colombia") y requiere conexión. Para mapas con precisión o muchos municipios, Power BI o un SIG son mejores opciones.

### Embudo y rectángulos
- **Embudo:** etapas de un proceso de conversión.
- **Rectángulos (treemap) y proyección solar:** jerarquías (categoría > producto). Atractivos, pero más difíciles de leer que unas barras: úselos para dar una idea general, no para comparaciones precisas.

### Gráfico de velocímetro
Muy pedido en tableros, pero ocupa mucho espacio para mostrar un solo número. Una tarjeta con el valor, la meta y una pequeña barra de progreso comunica lo mismo mejor (Módulo 15).
"""),
    L(8, 4, "8.4 Minigráficos, gráficos dinámicos e interactividad", "lectura", r"""
### Minigráficos (sparklines)
Un **minigráfico** es un gráfico diminuto dentro de una celda (Insertar > Minigráficos): línea, columna o ganancia/pérdida. Una columna de minigráficos al lado de una tabla de ciudades muestra la tendencia de cada una sin ocupar espacio. Opciones útiles: marcar el punto máximo y mínimo, y usar el mismo eje vertical para todos los minigráficos cuando se quiere comparar niveles.

### Rangos dinámicos para gráficos
Un gráfico basado en una **tabla** se amplía solo cuando llegan datos nuevos. Si el gráfico se basa en el resultado de una fórmula de matriz dinámica (por ejemplo, los últimos 12 meses con `TOMAR(...;-12)`), se usa un nombre definido que apunte al rango desbordado (`=Hoja1!$H$2#`) como serie.

### Interactividad sin macros
- **Segmentaciones** conectadas a gráficos dinámicos.
- **Listas desplegables** (validación de datos) que alimentan fórmulas como FILTRAR o BUSCARX, y un gráfico basado en ese resultado: el usuario elige una ciudad y el gráfico cambia.
- **Controles de formulario** (pestaña Programador): casillas, botones de opción y barras de desplazamiento vinculados a celdas.

### Copiar a PowerPoint y Word
Pegado especial con vínculo mantiene el gráfico conectado al libro: al actualizar el Excel, se actualiza la presentación. Útil para informes mensuales, pero frágil si el archivo cambia de ubicación; para informes que se comparten, pegar como imagen es más seguro.

### Formato de los gráficos en tableros
Mismos tamaños, alineados (Alt mientras se arrastra los ajusta a la cuadrícula), mismos colores y una sola fuente. La pestaña Formato > Alinear y Distribuir ordena varios gráficos a la vez.
"""),
    L(8, 5, "8.5 Práctica: los gráficos del informe de ventas", "practica", SETUP + r"""
### Enunciado
Con la tabla `Ventas` del libro, construye cuatro gráficos para el informe anual:
1. **Líneas:** ventas mensuales por canal. Título con la conclusión.
2. **Barras ordenadas:** ventas por categoría, con el café resaltado en otro color.
3. **Pareto** de las ventas por producto: ¿cuántos productos suman el 50% de las ventas?
4. **Cascada:** de las ventas de noviembre a las de diciembre, por categoría.
5. **Minigráficos** de línea con la tendencia mensual de cada ciudad, con el mismo eje vertical.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
v = (ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id"))
v["valor"] = v["cantidad"] * v["precio"]
v["mes"] = v["fecha"].dt.month
canal = v.pivot_table(index="mes", columns="canal", values="valor", aggfunc="sum") / 1e6
cat = v.groupby("categoria")["valor"].sum().sort_values()
prod = v.groupby("producto_id")["valor"].sum().sort_values(ascending=False)
acum = prod.cumsum() / prod.sum()
cas = (v[v.mes == 12].groupby("categoria")["valor"].sum() - v[v.mes == 11].groupby("categoria")["valor"].sum()).sort_values(ascending=False)

print("Participación por canal:", (100 * v.groupby("canal")["valor"].sum() / v["valor"].sum()).round(1).to_dict())
print(f"Productos que suman el 50% de las ventas: {(acum < 0.5).sum() + 1} de {len(prod)}")
print("Aporte de cada categoría al cambio de noviembre a diciembre:", (cas / 1e6).round(2).to_dict())

fig, ax = plt.subplots(2, 2, figsize=(13, 8))
canal.plot(ax=ax[0, 0], marker="o"); ax[0, 0].set_title("La tienda física lidera todo el año; diciembre sube en los tres canales"); ax[0, 0].set_ylabel("Millones")
ax[0, 1].barh(cat.index, cat.values / 1e6, color=["#2563eb" if c == "Café" else "#9ca3af" for c in cat.index]); ax[0, 1].set_title("El café es la categoría que más vende")
ax[1, 0].bar(range(len(prod)), prod.values / 1e6, color="#2563eb"); ax2 = ax[1, 0].twinx(); ax2.plot(range(len(prod)), acum.values * 100, color="#dc2626"); ax2.set_ylim(0, 105)
ax[1, 0].set_title("Pareto de productos"); ax[1, 0].set_xlabel("Productos ordenados")
base = v[v.mes == 11]["valor"].sum() / 1e6
pos = base
for i, (c, d) in enumerate(cas.items()):
    ax[1, 1].bar(i + 1, d / 1e6, bottom=pos, color="#16a34a" if d > 0 else "#dc2626"); pos += d / 1e6
ax[1, 1].bar(0, base, color="#6b7280"); ax[1, 1].bar(len(cas) + 1, pos, color="#1e3a8a")
ax[1, 1].set_xticks(range(len(cas) + 2), ["Nov"] + list(cas.index) + ["Dic"]); ax[1, 1].set_title("De noviembre a diciembre por categoría")
plt.tight_layout(); plt.show()
```

**Interpretación:** la tienda física aporta 55,6% de las ventas, la web 29,5% y WhatsApp 14,9%, y los tres canales siguen el mismo patrón estacional, con picos en junio y diciembre. El café lidera las categorías, y resaltarlo con color mientras las demás quedan en gris dirige la mirada sin necesidad de leyenda. En el Pareto, 11 de los 40 productos suman la mitad de las ventas: la concentración es moderada. La cascada muestra que el salto de diciembre viene de todas las categorías, con el aseo (+2,34 millones) y el café (+2,11 millones) como los mayores aportes. Cada título dice la conclusión, no solo lo que muestra el gráfico.
"""),
    quiz(8, 6, "Quiz Módulo 8", [
        Q("Para mostrar la evolución mensual de las ventas conviene un gráfico de:", ["Circular", "Líneas", "Radial", "Rectángulos"], 1, ""),
        Q("Un gráfico de cascada sirve para:", ["Mostrar una distribución", "Mostrar cómo se pasa de un valor inicial a uno final", "Relacionar dos variables", "Mostrar un mapa"], 1, ""),
        Q("El formato #.##0,,\"M\" en un eje muestra los valores en:", ["Miles", "Millones", "Porcentaje", "Moneda"], 1, ""),
        Q("Un minigráfico es:", ["Un gráfico pequeño dentro de una celda", "Un gráfico 3D", "Una tabla dinámica", "Una segmentación"], 0, ""),
        Q("El título de un gráfico de informe debería:", ["Repetir los nombres de los ejes", "Decir la conclusión", "Estar en mayúsculas", "Omitirse"], 1, ""),
    ]),
])

MODULES = [M6, M7, M8]
