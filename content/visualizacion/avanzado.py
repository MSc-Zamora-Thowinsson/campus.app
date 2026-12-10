"""Nivel avanzado: Módulos 12 a 16 (Power BI, mapas, storytelling, tableros, ética y proyecto integrador)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA, CIUDADES

# ---------------------------------------------------------------------------
# MÓDULO 12
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12 (Avanzado): Power BI para Visualizar", [
    L(12, 1, "12.1 El flujo de trabajo de Power BI", "lectura", r"""
### Las tres vistas
**Power BI Desktop** (gratuito para Windows) organiza el trabajo en tres vistas:
| Vista | Para |
|---|---|
| **Informe** | Diseñar las páginas con visuales, filtros y segmentaciones |
| **Datos (tabla)** | Revisar las tablas cargadas |
| **Modelo** | Relacionar las tablas (esquema en estrella) |

### Del dato al informe
1. **Obtener datos:** Excel, CSV, bases de datos, SharePoint, web.
2. **Transformar con Power Query:** limpiar, cambiar tipos, anular dinamización (igual que en el curso de Excel). Cada paso queda grabado y se repite al actualizar.
3. **Modelar:** una tabla de hechos (Ventas) relacionada con dimensiones (Clientes, Productos, Calendario).
4. **Medidas DAX:** los cálculos que alimentan los visuales.
5. **Visualizar:** páginas del informe.
6. **Publicar:** en el servicio de Power BI (requiere licencia Pro o capacidad de la organización para compartir) con actualización programada.

### Por qué el modelo importa para la visualización
En Power BI, un visual no es una tabla aislada: es una **consulta al modelo**. Al poner `Clientes[ciudad]` en el eje y `[Ventas Totales]` en los valores, el modelo filtra las ventas por la relación. Si el modelo está mal (relaciones ambiguas, tablas planas enormes), los visuales muestran cifras equivocadas sin avisar.

### La tabla calendario
Para cualquier visual en el tiempo, una tabla calendario marcada como tabla de fechas habilita jerarquías y funciones de inteligencia de tiempo (variación frente al año anterior, acumulado del año).
"""),
    L(12, 2, "12.2 Los visuales y su formato", "lectura", r"""
### Elegir el visual
Los principios del curso aplican igual: la pregunta decide el visual.
| Pregunta | Visual de Power BI |
|---|---|
| Comparar categorías | Gráfico de barras agrupadas (horizontal), ordenado por valor |
| Evolución | Gráfico de líneas con la jerarquía de fecha |
| Composición | Barras apiladas al 100% |
| De un valor a otro | Cascada |
| Una cifra clave | Tarjeta (o tarjeta nueva con varias cifras) |
| Detalle | Tabla o matriz con formato condicional |
| Geografía | Mapa o mapa coroplético (requiere servicio de mapas) |
| Distribución | No hay histograma nativo: se crea con agrupaciones (bins) en una columna |

### El panel de formato
Las mismas decisiones de diseño de matplotlib, con clics:
- Quitar títulos de ejes redundantes, cuadrículas y bordes.
- **Ordenar** el eje (menú «…» del visual > Ordenar por).
- **Etiquetas de datos** en lugar de eje.
- **Colores de datos:** un color base y el resalte por formato condicional.
- **Título** del visual con la conclusión (puede ser dinámico con una medida DAX).

### Temas
Un **tema** (archivo JSON) define la paleta, las fuentes y los estilos por defecto de todos los visuales: la forma de que todos los informes de la organización se vean coherentes. Ver > Temas > Personalizar el tema actual, o importar un JSON.

### Visuales personalizados
AppSource ofrece visuales adicionales (bullet chart, Sankey, gráficos de caja). Hay que revisar quién los publica: algunos envían datos fuera de la organización.
"""),
    L(12, 3, "12.3 DAX para visualizar mejor", "lectura", r"""
### Medidas que mejoran los gráficos
```
Ventas Totales := SUMX(Ventas; Ventas[cantidad] * RELATED(Productos[precio]))
% del Total := DIVIDE([Ventas Totales]; CALCULATE([Ventas Totales]; ALL(Clientes[ciudad])))
Ventas Mes Anterior := CALCULATE([Ventas Totales]; DATEADD(Calendario[Fecha]; -1; MONTH))
Variación % := DIVIDE([Ventas Totales] - [Ventas Mes Anterior]; [Ventas Mes Anterior])
```

### Color con lógica: formato condicional por medida
Una medida que devuelve un color permite el resalte:
```
Color Barra := IF(SELECTEDVALUE(Clientes[ciudad]) = "Bogotá"; "#2563EB"; "#9CA3AF")
```
En el visual: Colores de datos > *fx* > Formato por *valor del campo* > la medida `Color Barra`. Lo mismo con una variación positiva o negativa en verde o naranja.

### Títulos dinámicos
```
Título := "Ventas de " & SELECTEDVALUE(Calendario[NombreMes]; "todo el año") & ": " & FORMAT([Ventas Totales]; "#,0")
```
En el título del visual: *fx* > Valor del campo > la medida. El título cambia con los filtros y siempre dice lo que se está viendo.

### Línea de meta o de promedio
El panel **Análisis** de los gráficos de líneas y barras agrega líneas constantes, de promedio, de mediana o de tendencia, sin DAX.

### Cuidado con los totales
Las medidas se recalculan en cada celda **y** en el total: un promedio de porcentajes en una fila de total puede no ser lo que se espera. Hay que revisar los totales de las matrices.
"""),
    L(12, 4, "12.4 Interacción, publicación y buenas prácticas", "lectura", r"""
### Interacción entre visuales
Por defecto, hacer clic en una barra **filtra o resalta** los demás visuales de la página. Se controla en Formato > Editar interacciones: filtrar, resaltar o ninguno, por cada par de visuales. Las **segmentaciones** (slicers) filtran la página; con *Sincronizar segmentaciones* filtran varias páginas.

### Navegación
- **Obtener detalles** (*drill-through*): clic derecho en una ciudad > ver una página de detalle filtrada para esa ciudad.
- **Jerarquías:** año > trimestre > mes, con flechas para profundizar.
- **Marcadores y botones:** vistas guardadas y navegación entre páginas.
- **Información sobre herramientas** (*tooltips*) de página: un mini-informe al pasar el cursor.

### Publicar y compartir
- Publicar en el servicio de Power BI requiere cuenta organizacional; compartir con otros exige licencia Pro, Premium por usuario o una capacidad de la organización.
- **Seguridad de nivel de fila** (RLS): cada jefe de zona ve solo su región.
- **Publicar en la web** hace el informe público para cualquiera con el enlace: nunca con datos personales o confidenciales.

### Buenas prácticas
1. Una página, una pregunta principal.
2. Las tarjetas de KPI arriba, los filtros siempre en el mismo lugar.
3. Pocos visuales por página (5 a 7).
4. Revisar el informe en el diseño para teléfono si se consultará en el celular.
5. Documentar las medidas (descripción en el modelo).
"""),
    L(12, 5, "12.5 Práctica: el informe de ventas en Power BI (verificado en Python)", "practica", SETUP + r"""
### Enunciado
**En Power BI Desktop:**
1. Carga las tablas Ventas, Productos y Clientes de Tienda Caribe (puedes exportarlas a CSV desde Python con `ventas.to_csv`) y crea una tabla Calendario con `CALENDARAUTO()`.
2. Relaciona Ventas con las tres dimensiones y crea las medidas `Ventas Totales`, `% del Total`, `Ventas Mes Anterior`, `Variación %` y `Color Barra`.
3. Construye una página con: 3 tarjetas (ventas, pedidos, ticket medio), barras de ventas por ciudad con Bogotá resaltada, líneas de ventas mensuales con línea de promedio, una matriz ciudad × canal con escala de colores y una segmentación de categoría.

**En Python**, verifica las cifras que debe mostrar el informe:

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
calendario = pd.DataFrame({"Fecha": pd.date_range("2025-01-01", "2025-12-31")})
v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad", "segmento"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
tot = v["valor"].sum()
print(f"Tarjetas → Ventas: {tot:,.0f} | Pedidos: {len(v):,} | Ticket medio: {tot / len(v):,.0f}")
ciudad = v.groupby("ciudad")["valor"].sum().sort_values(ascending=False)
print("% del Total por ciudad:", (100 * ciudad / tot).round(2).to_dict())
mes = v.groupby(v["fecha"].dt.month)["valor"].sum()
var = (mes / mes.shift(1) - 1).dropna()
print(f"Variación % mensual: mayor subida en el mes {var.idxmax()} ({var.max():+.1%}), mayor caída en el mes {var.idxmin()} ({var.min():+.1%})")
matriz = v.pivot_table(index="ciudad", columns="canal", values="valor", aggfunc="sum")
print("\nMatriz ciudad × canal (millones):\n", (matriz / 1e6).round(2))
cafe = v[v.categoria == "Café"]
print(f"\nCon la segmentación en Café: ventas {cafe['valor'].sum():,.0f}, ciudad líder {cafe.groupby('ciudad')['valor'].sum().idxmax()}")

fig = plt.figure(figsize=(14, 7))
for i, (t, x) in enumerate([("Ventas", f"{tot / 1e6:.1f} M"), ("Pedidos", f"{len(v):,}".replace(",", ".")), ("Ticket medio", f"{tot / len(v):,.0f}".replace(",", "."))]):
    a = fig.add_axes([0.04 + i * 0.32, 0.82, 0.28, 0.13]); a.axis("off")
    a.add_patch(plt.Rectangle((0, 0), 1, 1, color="#eff6ff", transform=a.transAxes))
    a.text(0.5, 0.65, t, ha="center", color="#475569", transform=a.transAxes); a.text(0.5, 0.22, x, ha="center", fontsize=20, weight="bold", color="#1e3a8a", transform=a.transAxes)
a1 = fig.add_axes([0.05, 0.08, 0.27, 0.62]); o = ciudad.sort_values()
a1.barh(o.index, o / 1e6, color=["#2563eb" if c == "Bogotá" else "#9ca3af" for c in o.index]); a1.set_title("Ventas por ciudad (M)")
a2 = fig.add_axes([0.38, 0.08, 0.3, 0.62]); a2.plot(mes.index, mes / 1e6, marker="o", color="#2563eb"); a2.axhline(mes.mean() / 1e6, ls="--", color="gray"); a2.set_title("Ventas mensuales y promedio (M)")
a3 = fig.add_axes([0.74, 0.08, 0.24, 0.62]); im = a3.imshow(matriz / 1e6, cmap="Blues")
a3.set_xticks(range(3), matriz.columns); a3.set_yticks(range(6), matriz.index)
for i in range(6):
    for j in range(3):
        a3.text(j, i, f"{matriz.iloc[i, j] / 1e6:.1f}", ha="center", va="center", fontsize=8, color="white" if matriz.iloc[i, j] > matriz.values.max() * 0.6 else "black")
a3.set_title("Matriz ciudad × canal (M)")
plt.show()
```

**Interpretación:** estas son las cifras que el informe de Power BI debe mostrar si el modelo y las medidas están bien construidos: 170.209.500 pesos en 6.000 pedidos, con un ticket medio de 28.368. La medida `% del Total` debe dar 28,55% para Bogotá y 6,37% para Cali, y la `Variación %` debe marcar la mayor subida en diciembre (+57,9%) y la mayor caída en julio (−29,0%), el regreso a la normalidad después de junio. En la matriz ciudad × canal, la escala de colores resalta las dos celdas más grandes, la tienda física de Bogotá y la de Barranquilla. Con la segmentación en Café, las ventas deben bajar a 53.477.400 con Bogotá como líder. Si una cifra del informe no coincide, el error suele estar en una relación o en el contexto de filtro de una medida.
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("En Power BI, un visual es en realidad:", ["Una imagen estática", "Una consulta al modelo de datos", "Un archivo de Excel", "Una macro"], 1, ""),
        Q("Para resaltar una barra con DAX se crea una medida que devuelve:", ["Un número", "Un color, usada en formato condicional", "Una tabla", "Una fecha"], 1, ""),
        Q("Power BI no tiene histograma nativo; se construye con:", ["Una cascada", "Agrupaciones (bins) de una columna", "Un mapa", "Una tarjeta"], 1, ""),
        Q("'Publicar en la web' en Power BI hace el informe:", ["Privado", "Público para cualquiera con el enlace", "Solo para administradores", "Imprimible"], 1, ""),
        Q("Un tema de Power BI sirve para:", ["Filtrar datos", "Definir la paleta y los estilos de todos los visuales", "Crear relaciones", "Calcular medidas"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 13
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13 (Avanzado): Mapas y Datos Geográficos", [
    L(13, 1, "13.1 Cuándo un mapa (y cuándo no)", "lectura", r"""
### La pregunta geográfica
Un mapa responde "¿dónde?": ¿en qué departamentos se concentra el fenómeno?, ¿hay patrones regionales?, ¿qué zonas están cerca de qué? Si la pregunta es "¿cuál es mayor?", unas barras ordenadas por departamento suelen ser más precisas que un mapa.

### Tipos de mapas
| Tipo | Codifica | Ejemplo |
|---|---|---|
| **Coroplético** | Color de cada área según un valor | Tasa de desempleo por departamento |
| **Símbolos proporcionales** | Tamaño de un círculo en cada lugar | Ventas por ciudad |
| **Puntos** | Una marca por evento | Ubicación de cada tienda o cada accidente |
| **Mapa de calor (densidad)** | Concentración de eventos | Zonas con más pedidos |
| **Cartograma** | Deforma las áreas según el valor | Población por país |
| **Flujos** | Líneas entre origen y destino | Migración, envíos |

### El problema del área
En un coroplético, las regiones grandes dominan visualmente aunque tengan poca población. En Colombia, departamentos extensos y poco poblados (como Amazonas o Vichada) ocupan mucho más espacio que Bogotá, que concentra cerca de la sexta parte de la población del país. El mapa sugiere una importancia que los datos no tienen. Alternativas: símbolos proporcionales, cartogramas o mapas de mosaicos (*tile maps*, una casilla igual por región).

### Proyecciones
La Tierra es una esfera y el mapa es plano: toda proyección distorsiona áreas, formas o distancias. La de Mercator (la de muchos mapas web) agranda las zonas lejanas al ecuador. Para Colombia, cerca del ecuador, la distorsión es menor, pero en mapas mundiales importa.
"""),
    L(13, 2, "13.2 Coropléticos honestos: normalizar y clasificar", "lectura", r"""
### Normalizar
Un mapa de **totales** casi siempre es un mapa de población: donde vive más gente hay más ventas, más delitos, más casos. Para comparar regiones hay que **normalizar**:
- Por población: tasa por cada 100.000 habitantes.
- Por número de clientes: ventas por cliente.
- Por área: densidad.

Los totales se muestran mejor con símbolos proporcionales; las tasas, con coropléticos.

### Clasificar los valores
Un coroplético puede usar una escala continua o dividir los valores en clases. La elección de los cortes cambia el mapa:
| Método | Cortes | Riesgo |
|---|---|---|
| **Intervalos iguales** | Rangos del mismo ancho | Con datos sesgados, casi todo cae en una clase |
| **Cuantiles** | Misma cantidad de regiones por clase | Junta valores muy distintos o separa casi iguales |
| **Cortes naturales (Jenks)** | Minimiza la variación dentro de las clases | Difícil de comparar entre mapas |
| **Cortes con significado** | Umbrales con sentido (meta, promedio nacional) | Requiere justificarlos |

Un mismo conjunto de datos puede mostrar "concentración en la costa" o "distribución pareja" según el método: hay que elegirlo con intención y mostrar la leyenda con los cortes.

### Color
Paleta **secuencial** para tasas; **divergente** solo si hay un punto medio con significado (el promedio nacional, una variación de cero). Cinco a siete clases como máximo.
"""),
    L(13, 3, "13.3 Datos geográficos: formas, códigos y coordenadas", "lectura", r"""
### Dos tipos de datos espaciales
- **Vectoriales:** puntos (una tienda), líneas (una vía) y polígonos (un departamento). Formatos: *Shapefile*, *GeoJSON*, *GeoPackage*.
- **Ráster:** cuadrículas de valores (imágenes satelitales, temperatura).

### Unir los datos al mapa
El paso más delicado de un coroplético es **unir** la tabla de datos con las formas geográficas. Los nombres fallan con facilidad ("Bogotá D.C." frente a "Bogota", "Norte de Santander" frente a "N. Santander", "San Andrés"…). Por eso se usan **códigos**: en Colombia, la **DIVIPOLA** del DANE asigna 2 dígitos a cada departamento y 5 a cada municipio (por ejemplo, 08 es Atlántico y 08001 Barranquilla). Siempre hay que verificar que todas las regiones se unieron.

### Coordenadas
Latitud y longitud en grados decimales (sistema WGS84, el del GPS). Barranquilla está cerca de 10,96° N y 74,80° O: en grados decimales, la longitud oeste es negativa (−74,80). Convertir direcciones en coordenadas (**geocodificación**) requiere servicios externos y puede fallar con direcciones colombianas incompletas.

### Fuentes de formas para Colombia
El DANE publica el Marco Geoestadístico Nacional con los límites de departamentos y municipios; el IGAC, cartografía oficial. Proyectos abiertos como Natural Earth y GADM ofrecen límites administrativos para muchos países.
"""),
    L(13, 4, "13.4 Mapas en Python, R y Power BI", "lectura", r"""
### Python
```python
import geopandas as gpd
deptos = gpd.read_file("departamentos.geojson")
mapa = deptos.merge(datos, left_on="DPTO_CCDGO", right_on="codigo", how="left")
mapa.plot(column="tasa", cmap="Blues", legend=True, scheme="quantiles", k=5)   # scheme requiere mapclassify
```
- **geopandas:** tablas con geometría; uniones, proyecciones y mapas estáticos.
- **folium:** mapas web interactivos sobre OpenStreetMap.
- **Plotly Express:** `px.choropleth` y `px.scatter_mapbox` interactivos.
- Sin formas, un **mapa de puntos** con latitud y longitud ya ubica los datos (es lo que hace la práctica).

### R
```r
library(sf); library(ggplot2)
deptos <- st_read("departamentos.geojson") |> left_join(datos, by = c("DPTO_CCDGO" = "codigo"))
ggplot(deptos) + geom_sf(aes(fill = tasa)) + scale_fill_distiller(palette = "Blues", direction = 1) + theme_void()
```

### Power BI
- **Mapa** (burbujas) y **mapa coroplético**: geocodifican por nombre con Bing; agregar el país al nombre ("Atlántico, Colombia") evita confusiones con lugares homónimos de otros países.
- **Azure Maps** y **ArcGIS for Power BI**: más opciones, pero pueden requerir habilitación del administrador.
- **Mapa de formas**: con un archivo TopoJSON propio, sin geocodificación.

### Privacidad
Un mapa de puntos con la ubicación de personas (domicilios de estudiantes, pacientes) puede identificarlas aunque no tenga nombres. Se agrega a una escala mayor (barrio, municipio) antes de publicar.
"""),
    L(13, 5, "13.5 Práctica: el mapa de ventas de Tienda Caribe", "practica", SETUP + r"""
### Enunciado
Con las coordenadas aproximadas de las seis ciudades:
1. Mapa de **símbolos proporcionales**: un círculo por ciudad con área proporcional a las ventas.
2. Calcula las **ventas por cliente** de cada ciudad y compáralas con las ventas totales: ¿cambia el orden?
3. Colorea los círculos por ventas por cliente con una paleta secuencial.
4. Grafica también la comparación con barras ordenadas: ¿qué gráfico responde mejor "cuál ciudad vende más por cliente"?

En **Power BI**: visual *Mapa* con `ciudad` (escrita como "Barranquilla, Colombia") en *Ubicación*, ventas en *Tamaño de burbuja* y ventas por cliente en saturación de color.

```python
import matplotlib.pyplot as plt
""" + TIENDA + CIUDADES + r"""
v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
geo = (v.groupby("ciudad").agg(ventas=("valor", "sum"), clientes=("cliente_id", "nunique")).reset_index()
       .merge(ciudades_geo, on="ciudad"))
geo["por_cliente"] = geo["ventas"] / geo["clientes"]
geo["rank_total"] = geo["ventas"].rank(ascending=False).astype(int)
geo["rank_cliente"] = geo["por_cliente"].rank(ascending=False).astype(int)
print(geo[["ciudad", "ventas", "clientes", "por_cliente", "rank_total", "rank_cliente"]].sort_values("rank_total").to_string(index=False))
print(f"\nRazón entre la ciudad con más y menos ventas por cliente: {geo['por_cliente'].max() / geo['por_cliente'].min():.2f}"
      f" | entre la de más y menos ventas totales: {geo['ventas'].max() / geo['ventas'].min():.2f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 6), gridspec_kw={"width_ratios": [1.1, 1]})
sc = a1.scatter(geo["lon"], geo["lat"], s=geo["ventas"] / 40_000, c=geo["por_cliente"] / 1000, cmap="Blues", edgecolor="#1e3a8a", vmin=0)
for _, r in geo.iterrows():
    a1.text(r["lon"] + 0.35, r["lat"], r["ciudad"], va="center", fontsize=9)
a1.set_xlim(-79, -71); a1.set_ylim(2, 13); a1.set_aspect("equal"); a1.set_xlabel("Longitud"); a1.set_ylabel("Latitud")
a1.set_title("Tamaño: ventas totales · color: ventas por cliente (miles)"); fig.colorbar(sc, ax=a1, shrink=0.6)
o = geo.sort_values("por_cliente")
a2.barh(o["ciudad"], o["por_cliente"] / 1000, color="#2563eb"); a2.set_title("Ventas por cliente (miles de pesos)")
for i, x in enumerate(o["por_cliente"] / 1000):
    a2.text(x + 5, i, f"{x:.0f}", va="center")
plt.tight_layout(); plt.show()
```

**Interpretación:** el mapa de totales y el de ventas por cliente cuentan historias distintas. En ventas totales, Bogotá y Barranquilla dominan (48,6 y 45,1 millones), porque es donde la tienda tiene más clientes (88 y 118). Normalizado por cliente, el orden cambia: Cartagena es la primera (585.897 pesos por cliente), Bogotá la segunda y Barranquilla cae al quinto lugar (382.107). La diferencia entre extremos baja de 4,48 veces en los totales a 2,05 veces por cliente. Es exactamente el riesgo de los mapas de totales: muestran dónde hay más gente. Las barras ordenadas responden con más precisión "cuál vende más por cliente"; el mapa agrega dónde están las ciudades, que en este caso importa poco.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("Un coroplético de totales (no normalizados) suele mostrar:", ["La tasa real", "Dónde vive más gente", "La densidad", "Nada"], 1, ""),
        Q("Para mostrar totales en un mapa conviene:", ["Coroplético", "Símbolos proporcionales", "3D", "Radar"], 1, ""),
        Q("La clasificación por cuantiles pone:", ["Rangos del mismo ancho", "La misma cantidad de regiones en cada clase", "Cortes con significado", "Una sola clase"], 1, ""),
        Q("Para unir datos con formas de departamentos colombianos conviene usar:", ["El nombre escrito a mano", "El código DIVIPOLA del DANE", "El color", "La población"], 1, ""),
        Q("Un mapa de puntos con domicilios de personas:", ["Es siempre anónimo", "Puede identificarlas; conviene agregar a una escala mayor", "Es obligatorio", "No sirve"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14 (Avanzado): Contar Historias con Datos", [
    L(14, 1, "14.1 Del gráfico a la historia", "lectura", r"""
### Exploratorio frente a explicativo
Cole Nussbaumer Knaflic, en *Storytelling with Data* (2015), distingue el análisis **exploratorio** (buscar en los datos, cien gráficos) del **explicativo** (mostrar a otros lo que se encontró, pocos gráficos). Un informe falla cuando presenta la exploración: todos los gráficos que se hicieron, en el orden en que se hicieron.

### Las preguntas antes de diseñar
1. **¿Quién es la audiencia?** ¿Qué sabe, qué le importa, qué decide?
2. **¿Qué quiero que sepa o haga?** La "gran idea" en una frase: "Debemos reforzar el inventario de café en noviembre porque diciembre concentra el 13% de las ventas del año".
3. **¿Cómo lo muestro?** Solo los gráficos que sostienen esa idea.

### La estructura narrativa
Una historia tiene **inicio** (el contexto, la situación), **nudo** (el problema, la tensión, el hallazgo) y **desenlace** (qué hacer). En un informe:
| Parte | Contenido | Gráfico típico |
|---|---|---|
| Contexto | Cómo estamos | Tendencia general |
| Tensión | Qué cambió o qué preocupa | El dato que se sale, la comparación |
| Resolución | Qué proponemos | La proyección, el escenario, la meta |

### La regla de los 3 minutos
Si tuviera solo 3 minutos (o un párrafo) para contarlo, ¿qué diría? Esa versión corta es la columna vertebral del informe largo.
"""),
    L(14, 2, "14.2 Títulos, anotaciones y foco", "lectura", r"""
### El título dice la conclusión
| Título descriptivo | Título con conclusión |
|---|---|
| Ventas mensuales 2025 | Diciembre supera en 52% al promedio mensual |
| Participación por canal | La tienda física sigue aportando más de la mitad de las ventas |
| Salario por sexo | La brecha salarial aparece en todos los niveles educativos |

El subtítulo puede describir los datos (unidades, periodo, fuente); el título, la idea.

### Foco: guiar la mirada
Knaflic propone una secuencia: **quitar el desorden y luego enfocar la atención**.
- Todo en gris, el dato del mensaje en color.
- Una anotación junto al dato clave.
- Las palabras del título coloreadas como la serie que nombran.
- El dato más importante, arriba a la izquierda.

### Revelar por partes
En una presentación, mostrar el gráfico completo de una vez obliga a la audiencia a leer mientras el presentador habla. Construirlo por pasos (primero los ejes y el contexto en gris, luego la serie importante, luego la anotación) mantiene la atención en lo que se está diciendo.

### Texto e imagen juntos
El texto no repite lo que el gráfico ya muestra: explica por qué importa. "Las ventas subieron 58% en diciembre" ya está en el gráfico; "esto exige duplicar el inventario de café desde la segunda semana de noviembre" es lo que el lector necesita.
"""),
    L(14, 3, "14.3 Secuencias de gráficos y géneros narrativos", "lectura", r"""
### Los géneros de la visualización narrativa
Edward Segel y Jeffrey Heer (2010) analizaron decenas de visualizaciones de medios y propusieron siete géneros: estilo revista (gráfico con texto), gráfico anotado, póster particionado, diagrama de flujo, cómic, presentación por diapositivas y video o animación. También describieron estructuras narrativas:
| Estructura | Cómo funciona |
|---|---|
| **Copa de martini** | Un recorrido guiado por el autor (el "tallo") que termina en una exploración libre (la "copa") |
| **Drill-down** | Una vista general desde la que el lector elige qué detallar |
| **Diapositivas interactivas** | Pasos guiados con interacción dentro de cada uno |

### Scrollytelling
En muchos medios digitales, el gráfico cambia a medida que el lector desplaza la página: cada párrafo actualiza la visualización. Es efectivo, pero costoso de construir y difícil de usar en el celular si no se diseña con cuidado.

### Coherencia entre gráficos
En una secuencia:
- Los mismos colores para las mismas categorías.
- Las mismas escalas cuando se comparan gráficos.
- Un hilo conductor: cada gráfico responde una pregunta que el anterior dejó abierta.

### La diapositiva de cierre
Termine con la recomendación, no con "¿Preguntas?". La última imagen que ve la audiencia es la que recuerda.
"""),
    L(14, 4, "14.4 Audiencias, formatos y presentación", "lectura", r"""
### Una historia, varias versiones
| Audiencia | Necesita | Formato |
|---|---|---|
| **Gerencia** | La conclusión y la decisión | Una página, 2 o 3 gráficos, recomendación arriba |
| **Equipo técnico** | Método, supuestos, detalle | Informe con anexos, código reproducible |
| **Público general** | Contexto, ejemplos cercanos, cifras redondas | Gráficos simples, texto explicativo, sin jerga |
| **Medios o redes** | Una idea en segundos | Un gráfico con titular fuerte y fuente visible |

### Dar escala a las cifras
"170 millones de pesos" dice poco. "Lo que vende Tienda Caribe en un año equivale a X meses de nómina" o "uno de cada tres pesos de ventas viene del café" conecta la cifra con algo que la audiencia entiende.

### Presentar
- **Una idea por diapositiva**, con el título como conclusión.
- **Letra grande** (mínimo 18 a 24 puntos en los gráficos proyectados).
- **Menos texto** en la diapositiva: el presentador habla, la diapositiva muestra.
- Ensayar con alguien que no conozca los datos.

### El informe escrito
La **pirámide invertida** del periodismo: lo más importante primero (la conclusión y la recomendación), luego el sustento y al final el detalle. Quien lea solo el primer párrafo debe llevarse lo esencial.
"""),
    L(14, 5, "14.5 Práctica: una historia en tres gráficos", "practica", SETUP + r"""
### Enunciado
La gerencia de Tienda Caribe pregunta cómo prepararse para diciembre. Construye una historia de tres gráficos con títulos que digan la conclusión:
1. **Contexto:** las ventas mensuales del año, con diciembre resaltado.
2. **Tensión:** qué categorías explican el salto de noviembre a diciembre.
3. **Resolución:** cuántas unidades de café se vendieron en diciembre frente al promedio mensual, como base para el inventario.

Escribe además el mensaje central en una frase.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id")
v["valor"] = v["cantidad"] * v["precio"]; v["mes"] = v["fecha"].dt.month
mes = v.groupby("mes")["valor"].sum()
part_dic = mes[12] / mes.sum()
print(f"Diciembre: {mes[12]:,.0f} ({part_dic:.1%} del año) | promedio mensual: {mes.mean():,.0f}")
cambio = (v[v.mes == 12].groupby("categoria")["valor"].sum() - v[v.mes == 11].groupby("categoria")["valor"].sum()).sort_values()
print("Aporte al salto nov → dic (miles):", (cambio / 1000).round(0).to_dict())
cafe = v[v.categoria == "Café"].groupby("mes")["cantidad"].sum()
print(f"Café: {cafe[12]} unidades en diciembre frente a {cafe.mean():.0f} en promedio ({cafe[12] / cafe.mean() - 1:+.0%})")

nombres = ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
fig, ax = plt.subplots(1, 3, figsize=(16, 4.5))
ax[0].bar(nombres, mes / 1e6, color=["#2563eb" if m == 12 else "#d1d5db" for m in mes.index])
ax[0].set_title(f"Diciembre concentra el {100 * part_dic:.0f}% de las ventas del año".replace(".", ","), loc="left", fontsize=11, fontweight="bold"); ax[0].set_ylabel("Millones")
ax[1].barh(cambio.index, cambio / 1e6, color=["#2563eb" if c == cambio.idxmax() else "#93c5fd" for c in cambio.index])
ax[1].set_title("Aseo y café explican más de la mitad del salto", loc="left", fontsize=11, fontweight="bold"); ax[1].set_xlabel("Millones adicionales en diciembre")
ax[2].bar(nombres, cafe, color=["#2563eb" if m == 12 else "#d1d5db" for m in cafe.index]); ax[2].axhline(cafe.mean(), ls="--", color="gray")
ax[2].set_title(f"El café vende {cafe[12] / cafe.mean() - 1:.0%} más unidades en diciembre", loc="left", fontsize=11, fontweight="bold"); ax[2].set_ylabel("Unidades de café")
for a in ax:
    for s in ("top", "right"):
        a.spines[s].set_visible(False)
plt.tight_layout(); plt.show()
```

**Interpretación:** la historia se lee de corrido en tres pasos. Contexto: diciembre concentra el 12,6% de las ventas del año, 21,5 millones frente a un promedio mensual de 14,2. Tensión: el salto de noviembre a diciembre viene sobre todo del aseo (2,34 millones) y del café (2,11), que juntos explican el 56% del aumento. Resolución: el café vende 336 unidades en diciembre frente a 223 en un mes promedio, un 51% más, que es la base para el inventario. El mensaje central en una frase: «Para diciembre hay que tener cerca de un 50% más de café y reforzar el aseo, porque esas dos categorías explican más de la mitad del aumento de ventas». Cada título dice la conclusión de su gráfico y el color guía la mirada a lo mismo que dice el texto.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("Según Knaflic, un error común es presentar:", ["La conclusión primero", "El análisis exploratorio completo en lugar del explicativo", "Pocos gráficos", "Títulos con conclusiones"], 1, ""),
        Q("La 'gran idea' de un informe debe poder decirse en:", ["Una frase", "Diez diapositivas", "Una tabla", "Un anexo"], 0, ""),
        Q("La estructura 'copa de martini' (Segel y Heer) consiste en:", ["Solo exploración libre", "Un recorrido guiado que termina en exploración libre", "Un mapa", "Un video"], 1, ""),
        Q("La última diapositiva de una presentación debería ser:", ["¿Preguntas?", "La recomendación", "Los créditos", "Un gráfico 3D"], 1, ""),
        Q("La pirámide invertida pone primero:", ["El método", "Lo más importante: conclusión y recomendación", "Los anexos", "La bibliografía"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 15
# ---------------------------------------------------------------------------
M15 = module(15, "Módulo 15 (Avanzado): Diseño de Tableros", [
    L(15, 1, "15.1 Qué es (y qué no es) un tablero", "lectura", r"""
### La definición de Stephen Few
Stephen Few, en *Information Dashboard Design* (2006), definió un tablero como una presentación visual de la información más importante para lograr uno o más objetivos, consolidada en **una sola pantalla** para poder **monitorearla de un vistazo**. Las palabras clave: una pantalla, lo más importante, de un vistazo.

### Tipos de tableros
| Tipo | Usuario | Frecuencia | Ejemplo |
|---|---|---|---|
| **Estratégico** | Gerencia | Mensual o trimestral | Indicadores de la organización frente a metas |
| **Operativo** | Supervisores | Diario o en tiempo real | Pedidos del día, inventario |
| **Analítico** | Analistas | A demanda | Exploración con filtros y detalle |

Un error frecuente es pedir un solo tablero que sirva a todos: termina con 30 gráficos y no sirve a nadie.

### Lo que no es un tablero
- Un informe de 15 páginas.
- Una colección de todos los gráficos posibles.
- Un adorno con velocímetros y medidores 3D.

### Los errores de diseño que Few identificó
Exceder una pantalla, dar poco contexto a las cifras (un número sin comparación), mostrar detalle excesivo, elegir visuales inadecuados (medidores, circulares), decoración inútil, mal uso del color y una distribución desordenada. Siguen siendo los errores más comunes en los tableros de Power BI y Excel.
"""),
    L(15, 2, "15.2 Indicadores con contexto", "lectura", r"""
### Un número solo no dice nada
"Ventas: 21,5 millones" no permite saber si es bueno o malo. Un indicador útil tiene:
| Elemento | Ejemplo |
|---|---|
| Valor actual | 21,5 M |
| Comparación | +57,9% frente a noviembre; +12% frente a diciembre del año anterior |
| Referencia | Meta: 20 M (cumplida) |
| Tendencia | Minigráfico de los últimos 12 meses |

### Elegir los indicadores
- **Pocos:** 4 a 6 indicadores principales.
- **Accionables:** si el indicador cambia, alguien sabe qué hacer.
- **Definidos por escrito:** "Ventas = cantidad × precio, sin IVA, sin devoluciones". Sin definición, dos áreas reportan cifras distintas para "ventas".
- **Líderes y rezagados:** las ventas son un resultado (rezagado); las visitas a la tienda o las cotizaciones enviadas anticipan (líderes).

### El bullet graph
Few diseñó el **bullet graph** como reemplazo del velocímetro: una barra con el valor, una marca de la meta y bandas de fondo (malo, aceptable, bueno). Ocupa una fracción del espacio y permite apilar varios indicadores.

### Semáforos con cuidado
El rojo, amarillo y verde son comprensibles, pero fallan para el daltonismo y ocultan la magnitud: un indicador al 79% y uno al 30% pueden quedar ambos en rojo. Conviene mostrar el valor y usar el color como apoyo, no como única señal.
"""),
    L(15, 3, "15.3 Distribución, filtros e interacción", "lectura", r"""
### La cuadrícula
- **Arriba a la izquierda**, lo más importante: la lectura en Z o en F empieza ahí.
- **Fila superior:** las tarjetas de indicadores.
- **Centro:** el gráfico principal (normalmente la tendencia).
- **Abajo o a la derecha:** el detalle (tablas, top 10).
- **Filtros** en un lugar fijo (arriba o a la izquierda), y visibles: el usuario debe saber qué está filtrado.

### Alinear y agrupar
Los principios de la Gestalt (Módulo 2) aplican a la pantalla completa: los gráficos relacionados van juntos; un espacio o un fondo suave separa secciones. Todos los gráficos alineados a una cuadrícula invisible, con los mismos márgenes.

### Filtros e interacción
- **Filtros globales** (periodo, región) afectan todo el tablero; deben ser pocos.
- **Interacción cruzada:** hacer clic en una ciudad filtra los demás gráficos. Útil, pero debe ser evidente y fácil de deshacer.
- **Detalle a demanda:** tooltips y páginas de detalle, para no saturar la vista principal.

### Rendimiento
Un tablero que tarda 20 segundos en cargar no se usa. Agregar los datos antes (resúmenes por día o mes en lugar de millones de filas), limitar el número de visuales y evitar cálculos pesados en cada interacción.

### Probar con usuarios
Pedirle a un usuario real que responda tres preguntas con el tablero ("¿cumplimos la meta del mes?", "¿qué ciudad cayó?") revela más problemas que cualquier lista de verificación.
"""),
    L(15, 4, "15.4 Construir tableros: Power BI, Excel y Streamlit", "lectura", r"""
### Comparación
| Herramienta | Fortaleza | Limitación |
|---|---|---|
| **Power BI** | Modelo de datos, interacción, publicación con permisos | Licencias para compartir; personalización limitada |
| **Excel** | Disponible en todas partes; tablas dinámicas y segmentaciones | Volumen de datos, colaboración, actualización |
| **Streamlit (Python)** | Control total, cualquier cálculo o modelo, gratuito | Requiere programar y alojar la aplicación |
| **Tableau, Looker Studio** | Visualización potente / gratuito con Google | Licencias / dependencia del ecosistema |

### Un tablero en Streamlit
```python
import streamlit as st
st.set_page_config(layout="wide")
ciudad = st.sidebar.multiselect("Ciudad", ciudades, default=ciudades)
d = ventas[ventas.ciudad.isin(ciudad)]
c1, c2, c3 = st.columns(3)
c1.metric("Ventas", f"{d.valor.sum() / 1e6:.1f} M", f"{variacion:+.1%}")
c2.metric("Pedidos", len(d)); c3.metric("Ticket medio", f"{d.valor.mean():,.0f}")
st.altair_chart(grafico_mensual(d), use_container_width=True)
```
Este campus es una aplicación de Streamlit: los laboratorios usan exactamente estas piezas (`st.metric`, columnas, controles, gráficos de Altair).

### Mantener un tablero
- **Fuente única:** los datos vienen de un proceso automático (Power Query, una base de datos), no de copiar y pegar.
- **Fecha de actualización** visible.
- **Responsable** del tablero y de cada indicador.
- **Revisión periódica:** los indicadores que nadie mira se eliminan.
"""),
    L(15, 5, "15.5 Práctica: el tablero de una ciudad", "practica", SETUP + r"""
### Enunciado
Construye un tablero de una pantalla para la gerencia de Barranquilla (puedes cambiar la ciudad):
1. Cuatro indicadores con contexto: ventas del año, participación en el total de la cadena, ticket medio frente al de la cadena y variación del segundo frente al primer semestre.
2. Un bullet graph de las ventas de diciembre frente a una meta de 6 millones.
3. La tendencia mensual frente al promedio de la cadena (índice base 100 en enero).
4. El top 5 de productos de la ciudad.

En **Streamlit**, el mismo tablero se haría con `st.metric`, `st.columns` y un `st.selectbox` para la ciudad.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
CIUDAD, META_DIC = "Barranquilla", 6_000_000
v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]; v["mes"] = v["fecha"].dt.month
c = v[v.ciudad == CIUDAD]
k_ventas, k_part = c["valor"].sum(), c["valor"].sum() / v["valor"].sum()
k_ticket, ticket_cadena = c["valor"].mean(), v["valor"].mean()
s1, s2 = c.loc[c.mes <= 6, "valor"].sum(), c.loc[c.mes > 6, "valor"].sum()
dic = c.loc[c.mes == 12, "valor"].sum()
print(f"{CIUDAD}: ventas {k_ventas:,.0f} | participación {k_part:.1%} | ticket {k_ticket:,.0f} (cadena {ticket_cadena:,.0f}, {k_ticket / ticket_cadena - 1:+.1%})")
print(f"Segundo frente a primer semestre: {s2 / s1 - 1:+.1%} | diciembre {dic:,.0f} frente a la meta de {META_DIC:,.0f} ({dic / META_DIC:.0%})")
idx_c = c.groupby("mes")["valor"].sum(); idx_c = 100 * idx_c / idx_c.iloc[0]
idx_t = v.groupby("mes")["valor"].sum(); idx_t = 100 * idx_t / idx_t.iloc[0]
print(f"Índice de diciembre (enero = 100): {CIUDAD} {idx_c[12]:.0f}, cadena {idx_t[12]:.0f}")
top = c.groupby(["producto_id", "categoria"])["valor"].sum().sort_values(ascending=False).head(5)
print("Top 5 productos:", {f"{p} ({cat})": f"{x:,.0f}" for (p, cat), x in top.items()})

fig = plt.figure(figsize=(15, 8))
tarjetas = [("Ventas del año", f"{k_ventas / 1e6:.1f} M", ""), ("Participación en la cadena", f"{100 * k_part:.1f}%", ""),
            ("Ticket medio", f"{k_ticket:,.0f}".replace(",", "."), f"{k_ticket / ticket_cadena - 1:+.1%} vs cadena"), ("2.º vs 1.er semestre", f"{s2 / s1 - 1:+.1%}", "")]
for i, (t, x, sub) in enumerate(tarjetas):
    a = fig.add_axes([0.03 + i * 0.245, 0.83, 0.22, 0.13]); a.axis("off")
    a.add_patch(plt.Rectangle((0, 0), 1, 1, color="#eff6ff", transform=a.transAxes))
    a.text(0.5, 0.7, t, ha="center", color="#475569", transform=a.transAxes); a.text(0.5, 0.3, x, ha="center", fontsize=19, weight="bold", color="#1e3a8a", transform=a.transAxes)
    if sub: a.text(0.5, 0.08, sub, ha="center", fontsize=8, color="#475569", transform=a.transAxes)
b = fig.add_axes([0.05, 0.66, 0.9, 0.08])
for lim, col in [(META_DIC * 1.3, "#e5e7eb"), (META_DIC, "#d1d5db"), (META_DIC * 0.8, "#9ca3af")]:
    b.barh(0, lim / 1e6, height=0.8, color=col)
b.barh(0, dic / 1e6, height=0.3, color="#1e3a8a"); b.axvline(META_DIC / 1e6, color="#dc2626", lw=3)
b.set_yticks([]); b.set_title(f"Bullet graph: diciembre ({dic / 1e6:.1f} M) frente a la meta de {META_DIC / 1e6:.0f} M", loc="left")
a1 = fig.add_axes([0.05, 0.08, 0.55, 0.48]); a1.plot(idx_t.index, idx_t, color="#9ca3af", label="Cadena"); a1.plot(idx_c.index, idx_c, color="#2563eb", lw=2.5, label=CIUDAD)
a1.axhline(100, color="black", lw=0.6); a1.legend(); a1.set_title("Índice de ventas (enero = 100)", loc="left"); a1.set_xticks(range(1, 13))
a2 = fig.add_axes([0.68, 0.08, 0.29, 0.48]); t = top.sort_values()
a2.barh([f"{p} · {cat}" for p, cat in t.index], t / 1e6, color="#2563eb"); a2.set_title("Top 5 productos (M)", loc="left")
plt.show()
```

**Interpretación:** Barranquilla vende 45,1 millones, el 26,5% de la cadena. Su ticket medio (28.163) es prácticamente igual al de la cadena (−0,7%), así que su peso viene del número de clientes y no de compras más grandes. El segundo semestre supera al primero en 8,8%. El bullet graph muestra en una franja lo que un velocímetro mostraría en un círculo grande: diciembre llegó a 5,2 millones, el 87% de la meta de 6 millones. El índice base 100 permite comparar una ciudad con la cadena completa sin el problema del doble eje: Barranquilla crece hasta 165 en diciembre, por debajo de los 178 de la cadena. El top 5 lo dominan cuatro cafés y un producto de aseo. Cada indicador tiene una comparación: ninguna cifra queda sola.
"""),
    quiz(15, 6, "Quiz Módulo 15", [
        Q("Según Stephen Few, un tablero debe caber en:", ["Diez páginas", "Una sola pantalla", "Un PDF largo", "Una tabla"], 1, ""),
        Q("El bullet graph fue diseñado para reemplazar:", ["El histograma", "El velocímetro", "El mapa", "La tabla"], 1, ""),
        Q("Un indicador útil incluye, además del valor:", ["Una animación", "Comparación, referencia o tendencia", "Un 3D", "Todos los decimales"], 1, ""),
        Q("Los semáforos rojo-amarillo-verde tienen el problema de:", ["Ser muy precisos", "Fallar con daltonismo y ocultar la magnitud", "Ocupar poco espacio", "No existir en Power BI"], 1, ""),
        Q("Un tablero estratégico se consulta típicamente:", ["Cada segundo", "Mensual o trimestralmente", "Nunca", "Solo en papel"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 16
# ---------------------------------------------------------------------------
M16 = module(16, "Módulo 16 (Avanzado): Ética, Engaños e Incertidumbre", [
    L(16, 1, "16.1 Cómo mienten los gráficos", "lectura", r"""
### El factor de mentira
Tufte propuso medir la distorsión con el **factor de mentira**:
$$\text{factor de mentira} = \frac{\text{tamaño del efecto en el gráfico}}{\text{tamaño del efecto en los datos}}$$
Un gráfico honesto tiene un factor cercano a 1. Si un aumento del 10% en los datos se dibuja como una barra que crece 50%, el factor es 5.

### Las distorsiones más frecuentes
| Técnica | Efecto |
|---|---|
| **Eje de barras que no empieza en cero** | Diferencias pequeñas parecen enormes |
| **Doble eje vertical** | La relación aparente depende de las escalas elegidas |
| **Selección del periodo** (*cherry picking*) | Empezar en un valle o terminar en un pico |
| **Áreas o íconos 2D para datos 1D** | Duplicar el ancho y el alto cuadruplica el área |
| **3D y perspectiva** | Lo cercano parece mayor |
| **Escalas distintas en paneles comparados** | Paneles que parecen iguales no lo son |
| **Eje invertido** | Una subida parece caída (el caso de la gráfica de muertes por armas de fuego en Florida, 2014) |
| **Omitir el contexto** | Totales sin normalizar, sin el grupo de comparación |

### Engañar sin mentir en los datos
La mayoría de los gráficos engañosos tienen datos correctos: la distorsión está en la forma. Por eso la responsabilidad no termina en verificar las cifras.

### Cuándo el eje sí puede no empezar en cero
En **líneas y puntos**, donde se lee la posición o la pendiente, no hace falta el cero; en **barras y áreas**, donde se lee la longitud o el área, sí. Una temperatura corporal de 36 a 40 °C no se grafica desde cero.
"""),
    L(16, 2, "16.2 Mostrar la incertidumbre", "lectura", r"""
### Toda cifra tiene incertidumbre
Encuestas, muestras, pronósticos y estimaciones tienen un margen de error. Mostrar solo el valor puntual comunica una precisión que no existe: "el candidato A tiene 42% y el B 40%" con un margen de ±3 puntos es un empate estadístico.

### Formas de mostrarla
| Técnica | Cuándo |
|---|---|
| **Barras o intervalos de error** | Estimaciones por grupo (indicar si es error estándar o intervalo de 95%) |
| **Bandas de confianza** | Alrededor de una línea de tendencia o de un pronóstico |
| **Gráfico de abanico** | Pronósticos, con bandas que se abren con el horizonte (el Banco de Inglaterra lo popularizó para la inflación) |
| **Distribuciones completas** | Violines o densidades en lugar de un solo punto |
| **Gráficos de frecuencias** | "18 de cada 100" con íconos, más intuitivo que "18%" para el público general |
| **HOPs** | *Hypothetical outcome plots*: animaciones de resultados posibles |

### Advertencias
- Las barras con un "bigote" de error estándar suelen leerse mal: el público tiende a creer que todo lo que está dentro de la barra es igual de probable. Los puntos con intervalos funcionan mejor.
- Hay que decir siempre **qué** representa el intervalo (error estándar, 95% de confianza, rango).
- Dos intervalos que se superponen un poco no implican que la diferencia no sea significativa: la comparación correcta es el intervalo de la diferencia.

### Bootstrap
Cuando no hay una fórmula sencilla para el intervalo, el **bootstrap** remuestrea los datos muchas veces y usa la variación de la estimación (la práctica lo aplica).
"""),
    L(16, 3, "16.3 Responsabilidad: datos, personas y accesibilidad", "lectura", r"""
### Las personas detrás de los datos
Muchos conjuntos de datos son personas: pacientes, estudiantes, víctimas. Visualizarlos exige:
- **Privacidad:** no publicar datos que permitan identificar a alguien (un mapa de puntos de domicilios, una tabla con celdas de una o dos personas). En Colombia, la Ley 1581 de 2012 regula el tratamiento de datos personales.
- **Agregar** a niveles donde nadie quede expuesto y suprimir celdas pequeñas.
- **Dignidad:** las cifras sobre violencia, enfermedad o pobreza representan vidas; el tono, los íconos y los colores deben ser respetuosos.

### Sesgos en la representación
- **Lo que se mide y lo que no:** si una categoría no aparece en los datos (por ejemplo, población rural no encuestada), el gráfico la borra.
- **Orden y categorías:** poner siempre al mismo grupo primero o como "referencia" también comunica.
- **Lenguaje:** "dato atípico" sobre una persona, "otros" para agrupar minorías.

Catherine D'Ignazio y Lauren Klein, en *Data Feminism* (2020), analizan cómo las decisiones de visualización reflejan relaciones de poder.

### Accesibilidad como obligación
Resumen de lo visto en el curso:
1. Contraste suficiente (WCAG 4,5 : 1 para texto).
2. No depender solo del color.
3. Texto alternativo con la conclusión.
4. Tamaño de letra legible.
5. Tablas de datos disponibles para quien no puede ver el gráfico.

### La pregunta final
Antes de publicar: ¿este gráfico ayudaría a tomar una buena decisión a alguien que no conozco y que confía en mí?
"""),
    L(16, 4, "16.4 Proyecto integrador", "lectura", r"""
### El reto
El proyecto final integra todo el curso: a partir de un conjunto de datos real, construir una **historia visual** y un **tablero** para una audiencia definida.

### Opciones de datos
- **Tienda Caribe** (simulados, del curso).
- **Datos abiertos de Colombia** (datos.gov.co, DANE, Banco de la República): por ejemplo, mercado laboral, precios, educación o salud por departamento.
- **Datos de su trabajo o investigación**, anonimizados.

### Entregables
| Componente | Módulos | Evidencia |
|---|---|---|
| Pregunta, audiencia y gran idea en una frase | 1, 14 | Documento de una página |
| Exploración: al menos 8 gráficos exploratorios | 3, 6, 7, 8 | Notebook o script |
| Historia explicativa de 3 a 5 gráficos con títulos de conclusión | 2, 4, 9, 14 | Informe o presentación |
| Un mapa o un análisis de distribución con incertidumbre | 6, 13, 16 | Gráfico con intervalo o mapa normalizado |
| Tablero de una pantalla en Power BI o Streamlit | 12, 15 | Archivo .pbix o aplicación |
| Revisión de accesibilidad y ética | 4, 16 | Lista de verificación completa |
| El mismo gráfico principal en Python y en R | 5, 10, 11 | Código de ambos |

### Criterios de evaluación
| Criterio | Peso |
|---|---|
| Elección del gráfico según la pregunta | 20% |
| Veracidad (escalas, normalización, incertidumbre) | 20% |
| Diseño (foco, color, eliminación del desorden) | 20% |
| Narrativa (gran idea, secuencia, títulos) | 20% |
| Reproducibilidad (código, datos, documentación) | 10% |
| Accesibilidad | 10% |

### Presentación
Cinco minutos: la pregunta, tres gráficos, la recomendación. Sin leer las diapositivas.
"""),
    L(16, 5, "16.5 Práctica: medir el engaño y mostrar la incertidumbre", "practica", SETUP + r"""
### Enunciado
1. **Factor de mentira:** dos sucursales venden 98 y 100 millones. Dibuja las barras con el eje desde 0 y desde 97. Calcula el factor de mentira del segundo gráfico.
2. **Íconos 2D:** si un ícono representa 100 y otro 200 escalando ancho y alto, ¿cuántas veces más grande se ve el segundo?
3. **Incertidumbre:** con un bootstrap de 2.000 remuestreos, calcula el intervalo de 95% del ticket medio de cada ciudad de Tienda Caribe. ¿Qué ciudades tienen intervalos que se superponen con los de Bogotá?
4. Grafica los tickets con sus intervalos (puntos con intervalos, no barras).

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
a, b, base = 98, 100, 97
efecto_datos = b / a - 1
efecto_grafico = (b - base) / (a - base) - 1
print(f"Efecto en los datos: {efecto_datos:.2%} | en el gráfico con eje desde {base}: {efecto_grafico:.0%} | factor de mentira: {efecto_grafico / efecto_datos:.0f}")
print(f"Íconos 2D: el valor se duplica, pero el área se multiplica por {2 ** 2} (factor de mentira 3)")

v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
rng = np.random.default_rng(16)
res = {}
for ciudad, g in v.groupby("ciudad"):
    x = g["valor"].to_numpy()
    boot = rng.choice(x, size=(2000, len(x)), replace=True).mean(axis=1)
    res[ciudad] = (x.mean(), *np.percentile(boot, [2.5, 97.5]), len(x))
t = pd.DataFrame(res, index=["ticket", "li", "ls", "n"]).T.sort_values("ticket")
print("\n", t.round(0).astype(int).to_string())
bog = t.loc["Bogotá"]
solapan = [c for c in t.index if c != "Bogotá" and not (t.loc[c, "ls"] < bog["li"] or t.loc[c, "li"] > bog["ls"])]
print("Intervalos que se superponen con el de Bogotá:", solapan)
print(f"Ancho del intervalo: Bogotá {bog['ls'] - bog['li']:,.0f} (n = {int(bog['n'])}) | Cali {t.loc['Cali', 'ls'] - t.loc['Cali', 'li']:,.0f} (n = {int(t.loc['Cali', 'n'])})")

fig, ax = plt.subplots(1, 3, figsize=(16, 4.5))
ax[0].bar(["Sucursal A", "Sucursal B"], [a, b], color=["#9ca3af", "#2563eb"]); ax[0].set_ylim(0, 105); ax[0].set_title("Eje desde 0: casi iguales")
ax[1].bar(["Sucursal A", "Sucursal B"], [a, b], color=["#9ca3af", "#2563eb"]); ax[1].set_ylim(base, 100.5); ax[1].set_title(f"Eje desde {base}: B parece el triple")
ax[2].errorbar(t["ticket"] / 1000, t.index, xerr=[(t["ticket"] - t["li"]) / 1000, (t["ls"] - t["ticket"]) / 1000], fmt="o", color="#2563eb", capsize=4)
ax[2].set_title("Ticket medio por ciudad e intervalo de 95% (bootstrap)"); ax[2].set_xlabel("Miles de pesos")
plt.tight_layout(); plt.show()
```

**Interpretación:** la diferencia real entre las sucursales es de 2,04%, pero con el eje desde 97 la barra de B se ve el triple de alta que la de A (efecto visual de 200%): el factor de mentira es 98. Con íconos que escalan ancho y alto, un valor que se duplica se ve cuatro veces más grande (factor de mentira 3). En el bootstrap, el ticket medio va de 27.514 pesos en Medellín a 29.777 en Cali, pero los intervalos de 95% de las cinco ciudades se superponen con el de Bogotá: no hay evidencia de que el ticket difiera entre ciudades. El intervalo de Cali (5.311 pesos de ancho, con 364 ventas) es más del doble del de Bogotá (2.277, con 1.704), porque con menos datos la estimación es menos precisa. Un ranking de tickets sin intervalos habría presentado como "la mejor ciudad" una diferencia que puede ser puro azar.
"""),
    quiz(16, 6, "Quiz Módulo 16", [
        Q("Un gráfico honesto tiene un factor de mentira cercano a:", ["0", "1", "10", "100"], 1, ""),
        Q("El eje vertical debe empezar en cero obligatoriamente en:", ["Gráficos de líneas", "Gráficos de barras", "Dispersión", "Mapas"], 1, ""),
        Q("Si un ícono 2D duplica su ancho y su alto para representar el doble, su área se multiplica por:", ["2", "4", "8", "1"], 1, ""),
        Q("Al mostrar un intervalo de error hay que indicar:", ["El color", "Qué representa (error estándar, 95% de confianza…)", "El autor", "Nada"], 1, ""),
        Q("Un mapa con domicilios de pacientes:", ["Es anónimo por no tener nombres", "Puede identificarlos; hay que agregar los datos", "Es obligatorio", "No requiere cuidado"], 1, ""),
    ]),
])

MODULES = [M12, M13, M14, M15, M16]
