"""Nivel avanzado (II): Módulos 15 y 16 (flujo profesional y automatización; comunicación, ética y proyecto integrador)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 15
# ---------------------------------------------------------------------------
M15 = module(15, "Módulo 15 (Avanzado): Flujo de Trabajo Profesional y Automatización", [
    L(15, 1, "15.1 Organizar un proyecto de análisis", "lectura", r"""
### Una estructura que escala
```
proyecto_ventas/
├── datos/
│   ├── crudos/        # tal como llegaron; nunca se editan
│   └── procesados/    # resultados de la limpieza (Parquet)
├── notebooks/         # exploración
├── src/               # funciones reutilizables (.py)
├── informes/          # salidas: gráficas, Excel, PDF
├── requirements.txt   # bibliotecas y versiones
└── README.md          # qué es, cómo se ejecuta, de dónde vienen los datos
```
La regla: cualquiera debe poder clonar la carpeta, instalar las bibliotecas y regenerar todos los resultados desde los datos crudos.

### De cuaderno a script
Los cuadernos son excelentes para explorar, pero un proceso que se repite cada mes debe convertirse en funciones dentro de archivos `.py`:
- Se pueden probar y reutilizar.
- Se ejecutan en orden, sin celdas olvidadas.
- Se pueden programar para que corran solos.

### Control de versiones con Git
Git guarda la historia de cada cambio en el código: quién cambió qué, cuándo y por qué. Permite volver atrás y trabajar en equipo sin pisarse. Buenas prácticas:
- Mensajes de cambio que expliquen el porqué ("Excluye devoluciones del cálculo de ventas netas").
- No subir datos grandes ni datos personales al repositorio (usar `.gitignore`).
- **Nunca** subir contraseñas ni claves de API: se guardan en variables de entorno o en archivos que Git ignora.

### Documentar
Un `README` corto con: objetivo, fuentes de datos, cómo ejecutar, supuestos principales y contacto. Y comentarios en el código que expliquen **por qué** se hace algo, no qué hace (eso lo dice el código).
"""),
    L(15, 2, "15.2 Funciones, encadenamiento y tuberías de datos", "lectura", r"""
### Funciones con un solo propósito
```
def limpiar_ventas(df: pd.DataFrame) -> pd.DataFrame:
    # Elimina duplicados y devoluciones, y normaliza los canales
    return (df
            .drop_duplicates("venta_id")
            .query("cantidad > 0")
            .assign(canal=lambda d: d["canal"].str.strip().str.title()))
```
- Reciben un DataFrame y devuelven uno nuevo, sin modificar el original.
- Tienen un nombre que dice lo que hacen y una descripción corta (en un archivo .py, como *docstring*).
- Las anotaciones de tipo (`df: pd.DataFrame`) documentan y permiten detectar errores.

### Encadenar con pipe
`pipe` permite usar funciones propias dentro de una cadena:
```
resultado = (crudo
             .pipe(limpiar_ventas)
             .pipe(agregar_valor, productos=productos, clientes=clientes)
             .pipe(resumir_por, "ciudad"))
```
Se lee de arriba abajo como una receta: cada paso es una función probada por separado.

### El patrón ETL
| Etapa | Qué hace |
|---|---|
| **Extraer** | Leer de archivos, bases o API |
| **Transformar** | Limpiar, validar, integrar, agregar |
| **Cargar** | Guardar el resultado (Parquet, base de datos, Excel para el usuario) |

En analítica moderna también se habla de **ELT**: cargar primero los datos crudos al almacén y transformarlos allí con SQL (herramientas como dbt).

### Parámetros, no números mágicos
```
FECHA_CORTE = "2025-12-31"
UMBRAL_CLIENTE_ACTIVO = 90   # días
```
Las constantes al inicio del script, con nombre, hacen que el proceso se pueda ajustar sin buscar números escondidos en el código.
"""),
    L(15, 3, "15.3 Rendimiento: memoria y velocidad", "lectura", r"""
### Medir primero
```
df.info(memory_usage="deep")
df.memory_usage(deep=True).sum() / 1e6     # MB
```
En un cuaderno, `%timeit` mide cuánto tarda una línea.

### Reducir memoria
| Técnica | Ahorro típico |
|---|---|
| Columnas de texto repetidas como `category` | Muy grande (de cientos de MB a pocos) |
| Enteros pequeños (`int32`, `int16`) y `float32` | 2 a 4 veces |
| Leer solo las columnas necesarias (`usecols`) | Proporcional a lo que se descarta |
| Guardar en Parquet en lugar de CSV | Lectura mucho más rápida, archivos más pequeños |

### Velocidad
1. **Vectorizar:** operaciones sobre columnas completas, no ciclos (Módulo 2).
2. **Evitar `apply` fila por fila** cuando hay alternativa vectorizada: `np.where`, `np.select`, `.str`, `.dt`, `merge` en lugar de buscar en un diccionario fila por fila.
3. **Filtrar temprano:** reducir filas y columnas antes de unir o agrupar.
4. **Agrupar en la base de datos** si los datos están allí (Módulo 8).

### Archivos más grandes que la memoria
- Leer por partes: `pd.read_csv(..., chunksize=100_000)` y agregar cada parte.
- Herramientas pensadas para volúmenes grandes: **DuckDB** (SQL sobre archivos sin cargarlos completos), **Polars** (DataFrames en paralelo, muy rápido) o **Spark** en clústeres.

### No optimizar antes de tiempo
Para la mayoría de los análisis (cientos de miles de filas), pandas es más que suficiente. Optimice cuando un proceso real sea lento, y mida antes y después.
"""),
    L(15, 4, "15.4 Pruebas de calidad y automatización de informes", "lectura", r"""
### Validar los datos en cada ejecución
Un proceso automático debe detenerse si los datos llegan mal, en lugar de publicar un informe equivocado. Se escriben **expectativas** sobre los datos:
- Columnas esperadas y sus tipos.
- Claves únicas y sin faltantes.
- Rangos válidos (cantidades positivas, fechas dentro del periodo).
- Volumen razonable (si llegan 10 ventas en lugar de 6.000, algo falló aguas arriba).
- Totales que cuadran con la fuente.

```
def validar(df):
    errores = []
    if not df["venta_id"].is_unique: errores.append("venta_id repetido")
    if (df["cantidad"] <= 0).any(): errores.append("cantidades no positivas")
    if len(df) < 1000: errores.append(f"solo {len(df)} filas")
    if errores:
        raise ValueError("; ".join(errores))
```
Bibliotecas como **pandera** permiten declarar estas reglas como un esquema; **Great Expectations** genera además documentación e informes de calidad.

### Probar las funciones
Las funciones de limpieza y cálculo se prueban con datos pequeños donde el resultado se conoce de antemano (con `pytest`): "si entra una venta duplicada, sale una sola".

### Automatizar el informe
Un informe que se repite cada semana se puede generar solo:
1. Un script lee los datos, valida, calcula y produce el resultado.
2. El resultado se guarda como Excel con varias hojas, un PDF o una página HTML.
3. El script se programa: el Programador de tareas de Windows, `cron` en Linux, o servicios en la nube y orquestadores (Airflow, Prefect) en organizaciones grandes.
4. Se envía o publica (correo, carpeta compartida, tablero).

### Registro (logging)
Cada ejecución deja constancia de qué hizo: cuántas filas leyó, cuántas descartó y por qué, cuánto tardó. Cuando un número del informe parece raro, ese registro permite reconstruir qué pasó.
"""),
    L(15, 5, "15.5 Práctica: una tubería de datos reproducible", "practica", SETUP + r"""
### Enunciado
Construye una tubería para el informe mensual de Tienda Caribe:
1. Funciones de limpieza, cálculo y resumen encadenadas con `pipe`.
2. Una función de validación que detenga el proceso si los datos llegan mal; pruébala con datos dañados.
3. Mide la memoria antes y después de optimizar los tipos, y compara la velocidad de `apply` con la versión vectorizada.
4. Genera un archivo de Excel con varias hojas en memoria, como lo haría el proceso automático.

```python
import io
import time
""" + TIENDA + r"""
FECHA_INICIO, FECHA_FIN = "2025-12-01", "2025-12-31"

def validar(df):
    errores = []
    if not df["venta_id"].is_unique: errores.append("venta_id repetido")
    if (df["cantidad"] <= 0).any(): errores.append("cantidades no positivas")
    if df["producto_id"].isna().any(): errores.append("ventas sin producto")
    if len(df) < 1000: errores.append(f"solo {len(df)} filas")
    if errores:
        raise ValueError("; ".join(errores))
    return df

def agregar_valor(df, productos, clientes):
    out = (df.merge(productos, on="producto_id", how="left", validate="many_to_one")
             .merge(clientes[["cliente_id", "ciudad"]], on="cliente_id", how="left", validate="many_to_one"))
    return out.assign(valor=out["cantidad"] * out["precio"])

def filtrar_periodo(df, inicio, fin):
    return df[df["fecha"].between(inicio, fin)]

def resumir(df, por):
    return (df.groupby(por).agg(ventas=("valor", "sum"), pedidos=("venta_id", "count"), clientes=("cliente_id", "nunique"))
              .assign(ticket=lambda d: (d["ventas"] / d["pedidos"]).round(0)).sort_values("ventas", ascending=False))

det = (ventas.pipe(validar).pipe(agregar_valor, productos=productos, clientes=clientes).pipe(filtrar_periodo, FECHA_INICIO, FECHA_FIN))
print(f"Diciembre: {len(det)} ventas | {det['valor'].sum():,.0f} pesos")
print(det.pipe(resumir, "categoria"))

dañado = pd.concat([ventas, ventas.head(3)]).assign(cantidad=lambda d: d["cantidad"].where(d.index != 10, -2))
try:
    dañado.pipe(validar)
except ValueError as e:
    print("\nLa validación detuvo el proceso:", e)

grande = pd.concat([ventas] * 50, ignore_index=True)
antes = grande.memory_usage(deep=True).sum() / 1e6
opt = grande.astype({"cliente_id": "category", "producto_id": "category", "canal": "category", "cantidad": "int8", "venta_id": "int32"})
despues = opt.memory_usage(deep=True).sum() / 1e6
print(f"\n{len(grande):,} filas | memoria: {antes:.1f} MB → {despues:.1f} MB ({despues / antes:.0%} del original)")

t = time.perf_counter(); r1 = grande["cantidad"].apply(lambda q: "mayorista" if q >= 4 else "detal"); t1 = time.perf_counter() - t
t = time.perf_counter(); r2 = np.where(grande["cantidad"] >= 4, "mayorista", "detal"); t2 = time.perf_counter() - t
print(f"apply: {t1:.3f} s | np.where: {t2:.4f} s | {t1 / t2:.0f} veces más rápido | ¿iguales? {(r1.values == r2).all()}")

buf = io.BytesIO()
with pd.ExcelWriter(buf) as w:
    det.pipe(resumir, "ciudad").to_excel(w, sheet_name="Por ciudad")
    det.pipe(resumir, "canal").to_excel(w, sheet_name="Por canal")
    det.head(500).to_excel(w, sheet_name="Detalle", index=False)
hojas = pd.read_excel(io.BytesIO(buf.getvalue()), sheet_name=None)
print(f"\nExcel generado: {buf.getbuffer().nbytes / 1024:.0f} KB | hojas: {list(hojas)}")
```

**Interpretación:** la tubería se lee como una receta: validar, agregar el valor y la ciudad, filtrar el periodo y resumir. Diciembre tuvo 759 ventas por 21,5 millones de pesos; el café lidera en valor con pocas ventas pero de ticket alto, mientras que snacks y bebidas tienen muchas ventas de bajo valor. Con datos dañados (3 ventas repetidas y una cantidad negativa), la validación detiene el proceso y dice exactamente qué falló, en lugar de producir un informe equivocado. Pasar a `category` y a enteros pequeños reduce la memoria a 27% del original. Con pandas 3 el texto ya ocupa menos que en versiones anteriores, así que el ahorro frente a una base de pandas 2 sería aún mayor. La versión vectorizada da el mismo resultado varias veces más rápido que `apply`; con funciones más complejas por fila la diferencia crece mucho. El archivo de Excel con tres hojas se genera sin intervención: es lo que haría un proceso programado cada mes.
"""),
    quiz(15, 6, "Quiz Módulo 15", [
        Q("Los datos crudos de un proyecto deben:", ["Editarse a mano para corregirlos", "Guardarse tal como llegaron y no modificarse", "Borrarse después de limpiar", "Subirse siempre a GitHub"], 1, ""),
        Q("pipe sirve para:", ["Leer archivos", "Usar funciones propias dentro de una cadena de pasos", "Unir tablas", "Graficar"], 1, ""),
        Q("Convertir una columna de texto repetido a category suele:", ["Aumentar la memoria", "Reducir mucho la memoria", "Borrar datos", "Hacerla numérica"], 1, ""),
        Q("Las claves de API deben guardarse:", ["En el código", "En variables de entorno o archivos ignorados por Git", "En el README", "En el nombre del archivo"], 1, ""),
        Q("Una validación automática que encuentra cantidades negativas debe:", ["Ignorarlas", "Detener el proceso y avisar", "Convertirlas en positivas", "Publicar el informe"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 16
# ---------------------------------------------------------------------------
M16 = module(16, "Módulo 16 (Avanzado): Comunicar Resultados, Ética y Proyecto Integrador", [
    L(16, 1, "16.1 Del análisis a la recomendación", "lectura", r"""
### El análisis no termina en la tabla
Un análisis vale por la decisión que mejora. La última milla, comunicar, es donde se pierden muchos buenos análisis: informes que narran el proceso en lugar de responder la pregunta.

### La pirámide de Minto
Barbara Minto (*The Pyramid Principle*) propuso empezar por la conclusión:
1. **Respuesta principal:** la recomendación o el hallazgo central, en una frase.
2. **Argumentos de apoyo:** tres o cuatro razones.
3. **Evidencia:** los datos y gráficas que sostienen cada argumento.

El lector ocupado puede detenerse en el primer nivel; el escéptico puede bajar hasta la evidencia.

*Ejemplo:* "Recomendamos una campaña de reactivación para 33 clientes en riesgo, que representan 4% de las ventas y llevan más de un mes y medio sin comprar. (1) Antes compraban con frecuencia; (2) el costo de reactivar es menor que el de conseguir clientes nuevos; (3) la última campaña similar recuperó a uno de cada cuatro."

### La estructura del informe ejecutivo
1. Resumen ejecutivo (media página): pregunta, respuesta, recomendación, impacto esperado.
2. Contexto: por qué importa.
3. Hallazgos, cada uno con una gráfica y un título que diga la conclusión.
4. Recomendaciones con responsables y plazos.
5. Limitaciones y supuestos.
6. Anexo metodológico: fuentes, limpieza, definiciones.

### Hablar el idioma del negocio
- Cifras redondeadas y en unidades familiares ("13,6 millones", no "13.625.300,00").
- Comparaciones que den sentido ("equivale a las ventas de dos semanas de diciembre").
- Incertidumbre dicha con palabras ("probablemente entre 8% y 15%").
- Sin jerga: "la diferencia es demasiado pequeña para distinguirla del azar" en lugar de "p = 0,23".
"""),
    L(16, 2, "16.2 Tableros e indicadores", "lectura", r"""
### Informe frente a tablero
| | Informe | Tablero (dashboard) |
|---|---|---|
| Responde | Una pregunta específica | El estado de varios indicadores |
| Se usa | Una vez, para decidir | Con frecuencia, para seguir |
| Contiene | Argumento y recomendación | Indicadores actualizados y filtros |

### Diseñar un tablero útil
1. **Para quién y para qué decisión:** un tablero gerencial (pocos indicadores, tendencias) es distinto de uno operativo (detalle, alertas diarias).
2. **Pocos indicadores principales** arriba, con su comparación (meta, periodo anterior, mismo periodo del año anterior).
3. **Del resumen al detalle:** de arriba abajo y de izquierda a derecha.
4. **Definiciones visibles:** qué es "cliente activo", de dónde salen los datos, a qué fecha están actualizados.
5. **Coherencia:** los mismos colores para lo mismo en todas las páginas.

### Tarjetas de indicador
Cada indicador principal muestra: el valor actual, la comparación (flecha y porcentaje), una pequeña línea de tendencia y, si existe, la meta. Un número solo, sin comparación, no dice si es bueno o malo.

### Herramientas
Power BI, Tableau y Looker Studio son las más usadas en empresas; en Python, Streamlit (con el que está hecho este campus) y Dash permiten construir tableros a la medida. El curso de Visualización de Datos profundiza en su diseño.

### El tablero no reemplaza el análisis
Un tablero muestra **qué** pasó; el análisis explica **por qué** y recomienda **qué hacer**. Cuando un indicador del tablero se mueve, empieza el trabajo del analista.
"""),
    L(16, 3, "16.3 Ética, privacidad y protección de datos", "lectura", r"""
### La Ley 1581 de 2012
Es el régimen general de protección de datos personales en Colombia (reglamentado, entre otros, por el Decreto 1377 de 2013, hoy compilado en el Decreto 1074 de 2015). Sus principios incluyen:
- **Finalidad:** los datos se usan solo para el propósito informado al titular.
- **Libertad:** se necesita autorización previa, expresa e informada.
- **Seguridad y confidencialidad:** medidas técnicas para proteger los datos.
- **Acceso y circulación restringida:** solo quienes los necesitan.

Los **datos sensibles** (salud, origen étnico, orientación sexual, convicciones religiosas o políticas, datos biométricos) tienen protección reforzada. La Superintendencia de Industria y Comercio vigila el cumplimiento y puede imponer multas.

### Prácticas del analista
- **Minimización:** usar solo las variables necesarias para la pregunta.
- **Seudonimización:** reemplazar nombres y documentos por códigos; guardar la tabla de equivalencias aparte y con acceso restringido.
- **Anonimización:** eliminar o generalizar los datos hasta que no se pueda identificar a nadie. Es más difícil de lo que parece: Latanya Sweeney mostró que la fecha de nacimiento, el sexo y el código postal bastaban para identificar a la gran mayoría de los estadounidenses.
- **k-anonimato:** cada combinación de variables que podrían identificar a alguien (edad, municipio, sexo) debe aparecer al menos $k$ veces. Se logra generalizando (rangos de edad en lugar de edad exacta) o suprimiendo casos.
- **Agregación con umbral:** no publicar celdas con menos de, por ejemplo, 5 personas.

### Sesgos y equidad
Los datos reflejan decisiones pasadas, con sus sesgos. Un análisis que decide quién recibe crédito, una oferta o una atención debe revisarse por grupos (sexo, edad, región) para detectar diferencias injustificadas (el curso de Inteligencia Artificial trata las métricas de equidad).

### Honestidad analítica
- No elegir solo los periodos, segmentos o gráficas que favorecen la conclusión deseada.
- Reportar las limitaciones y los resultados que no apoyan la hipótesis.
- Distinguir siempre correlación de causalidad.
- Si el resultado no le gusta a quien lo pidió, el resultado no cambia: cambia, si acaso, la forma de comunicarlo.
"""),
    L(16, 4, "16.4 Proyecto integrador", "lectura", r"""
### Objetivo
Realizar un análisis de datos completo, de la pregunta a la recomendación, con datos reales de tu entorno profesional o de fuentes abiertas.

### Fuentes sugeridas
- **datos.gov.co:** contratación pública (SECOP), movilidad, educación, salud, seguridad.
- **DANE:** Gran Encuesta Integrada de Hogares, censo económico, precios (IPC), comercio exterior.
- **ICFES:** resultados de las pruebas Saber 11 por colegio y municipio.
- **Banco de la República:** tasas de cambio, inflación y series macroeconómicas.
- Datos de tu organización, **seudonimizados** y con autorización.

### Entregables
1. **Planteamiento:** pregunta de negocio y su traducción a preguntas de datos; indicadores; decisión que apoya.
2. **Datos:** fuentes, diccionario de datos, granularidad, periodo.
3. **Limpieza:** registro de problemas encontrados y decisiones tomadas, con validaciones automáticas.
4. **Integración y transformación:** uniones conciliadas (número de filas y totales antes y después).
5. **Análisis:** exploratorio y al menos dos técnicas del curso (series de tiempo, cohortes, RFM, experimento, texto, SQL).
6. **Comunicación:** informe ejecutivo con estructura de pirámide y un tablero o panel de gráficas.
7. **Reproducibilidad:** código en una estructura de proyecto con README; debe ejecutarse de principio a fin.
8. **Ética:** cómo se protegieron los datos personales y qué limitaciones tiene el análisis.

### Rúbrica
| Criterio | Peso |
|---|---|
| Pregunta clara y conectada con una decisión | 15% |
| Calidad, limpieza documentada y validación de los datos | 20% |
| Corrección técnica de las transformaciones y del análisis | 25% |
| Comunicación: hallazgos claros, gráficas bien elegidas, recomendación accionable | 20% |
| Reproducibilidad del código | 10% |
| Ética, privacidad y limitaciones | 10% |

### Errores que restan puntos
Uniones que cambian el número de filas sin explicación; promedios de variables muy asimétricas sin la mediana; gráficas sin título ni unidades; afirmar causas con datos observacionales; informes que narran el proceso en lugar de responder la pregunta.
"""),
    L(16, 5, "16.5 Práctica: informe ejecutivo y anonimización", "practica", SETUP + r"""
### Enunciado
1. Genera automáticamente el resumen ejecutivo de diciembre de Tienda Caribe: cifras clave con formato colombiano, comparación con noviembre y un hallazgo principal.
2. Seudonimiza los identificadores de clientes con un hash con sal.
3. Evalúa el k-anonimato de una base de clientes con edad, sexo y ciudad; generaliza la edad en rangos hasta lograr k ≥ 5.

```python
import hashlib
""" + TIENDA + r"""
def cop(x, dec=0):
    return "$" + f"{x:,.{dec}f}".replace(",", "|").replace(".", ",").replace("|", ".")
def pct(x):
    return f"{100 * x:+.1f}%".replace(".", ",")

v = ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
v["valor"] = v["cantidad"] * v["precio"]
v["mes"] = v["fecha"].dt.month
dic, nov = v[v.mes == 12], v[v.mes == 11]
var_ciudad = (dic.groupby("ciudad")["valor"].sum() / nov.groupby("ciudad")["valor"].sum() - 1).sort_values(ascending=False)
print("RESUMEN EJECUTIVO · DICIEMBRE DE 2025")
print(f"• Ventas: {cop(dic['valor'].sum() / 1e6, 1)} millones ({pct(dic['valor'].sum() / nov['valor'].sum() - 1)} frente a noviembre)")
print(f"• Clientes activos: {dic['cliente_id'].nunique()} ({pct(dic['cliente_id'].nunique() / nov['cliente_id'].nunique() - 1)})")
print(f"• Ticket medio: {cop(dic['valor'].mean())} ({pct(dic['valor'].mean() / nov['valor'].mean() - 1)})")
print(f"• Mayor crecimiento: {var_ciudad.index[0]} ({pct(var_ciudad.iloc[0])}); menor: {var_ciudad.index[-1]} ({pct(var_ciudad.iloc[-1])})")
print("• Hallazgo: el aumento viene de más clientes y más compras por cliente, no de un ticket mayor.")

SAL = "cambiar-esta-sal-y-guardarla-aparte"
seud = lambda x: hashlib.sha256((SAL + x).encode()).hexdigest()[:12]
publico = v[["cliente_id", "fecha", "categoria", "valor"]].assign(cliente=lambda d: d["cliente_id"].map(seud)).drop(columns="cliente_id")
print("\nBase seudonimizada:\n", publico.head(3).to_string(index=False))
print("¿Mismo cliente, mismo código?", seud("C0001") == seud("C0001"), "| clientes distintos:", publico["cliente"].nunique())

rng2 = np.random.default_rng(16)
base = clientes[["cliente_id", "ciudad"]].assign(edad=rng2.integers(18, 80, 400), sexo=rng2.choice(["F", "M"], 400))
def k_anon(df, cuasi):
    g = df.groupby(cuasi, observed=True).size()
    return int(g.min()), int((g < 5).sum()), int(g[g < 5].sum())
for nombre, edad in [("Edad exacta", base["edad"]),
                     ("Rangos de 10 años", pd.cut(base["edad"], range(10, 91, 10))),
                     ("Rangos de 20 años", pd.cut(base["edad"], [17, 39, 59, 80]))]:
    k, grupos, personas = k_anon(base.assign(e=edad), ["ciudad", "sexo", "e"])
    print(f"{nombre:18s}: k = {k} | grupos con menos de 5 personas: {grupos} | personas en riesgo: {personas}")
gen = base.assign(e=pd.cut(base["edad"], [17, 39, 59, 80], labels=["18–39", "40–59", "60–79"]))
tam = gen.groupby(["ciudad", "sexo", "e"], observed=True)["cliente_id"].transform("size")
final = gen[tam >= 5]
print(f"Rangos de 20 años y supresión de grupos pequeños: k = {k_anon(final, ['ciudad', 'sexo', 'e'])[0]} | personas suprimidas: {len(gen) - len(final)} ({(len(gen) - len(final)) / len(gen):.1%})")
```

**Interpretación:** el resumen ejecutivo se arma solo y con formato colombiano: 21,5 millones en diciembre, 58% más que en noviembre, con 18% más clientes y el ticket prácticamente igual. El hallazgo principal queda escrito como conclusión, no como tabla. Santa Marta más que duplica sus ventas, mientras que Barranquilla crece 14%: una diferencia que merece una pregunta al equipo comercial antes de sacar conclusiones. La seudonimización conserva la utilidad analítica (el mismo cliente siempre recibe el mismo código y se pueden seguir contando 380 clientes), pero quien tenga la sal y la lista de clientes podría revertirla: por eso la sal se guarda aparte y con acceso restringido. Con edad exacta, sexo y ciudad, cada persona es prácticamente única (k = 1): la base no es anónima aunque no tenga nombres. Generalizar la edad en rangos de 20 años deja solo 6 personas en grupos de menos de 5; suprimir esas 6 (1,5% de la base) logra k = 5. El costo de proteger la privacidad es perder detalle, y esa decisión debe documentarse.
"""),
    quiz(16, 6, "Quiz Módulo 16", [
        Q("Según la pirámide de Minto, un informe debe empezar por:", ["La metodología", "La conclusión o recomendación", "Los datos crudos", "Las limitaciones"], 1, ""),
        Q("Un indicador en un tablero debería mostrarse:", ["Solo como número", "Con una comparación (meta o periodo anterior)", "Con muchos decimales", "Sin unidades"], 1, ""),
        Q("Los datos de salud, según la Ley 1581 de 2012, son:", ["Públicos", "Sensibles, con protección reforzada", "Semiprivados", "Libres de autorización"], 1, ""),
        Q("Una base cumple k-anonimato con k = 5 si:", ["Tiene 5 columnas", "Cada combinación de cuasiidentificadores aparece al menos 5 veces", "Tiene 5 filas", "Elimina 5 variables"], 1, ""),
        Q("Reemplazar el documento de identidad por un código, guardando la equivalencia aparte, es:", ["Anonimización completa", "Seudonimización", "Agregación", "Encriptación de la base"], 1, ""),
    ]),
])

MODULES = [M15, M16]
