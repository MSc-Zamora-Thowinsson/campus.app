"""Nivel avanzado (I): Módulos 12 a 14 (estadística y pronóstico, LAMBDA y REGEX, automatización)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

SERIE = r"""import numpy as np
import pandas as pd

rng = np.random.default_rng(12)
meses = pd.date_range("2023-01-01", periods=36, freq="MS")
estacional = np.array([0.92, 0.88, 0.97, 0.95, 1.00, 1.35, 1.00, 0.97, 0.98, 0.99, 1.02, 1.55])
ventas_mes = pd.Series((11_000_000 * (1 + 0.012) ** np.arange(36) * np.tile(estacional, 3) * rng.normal(1, 0.03, 36)).round(-3), index=meses, name="ventas")
"""

# ---------------------------------------------------------------------------
# MÓDULO 12
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12 (Avanzado): Estadística, Regresión y Pronósticos", [
    L(12, 1, "12.1 Estadística descriptiva en Excel", "lectura", r"""
### Las funciones básicas
| Medida | Español | Inglés |
|---|---|---|
| Media | PROMEDIO | AVERAGE |
| Mediana | MEDIANA | MEDIAN |
| Moda | MODA.UNO | MODE.SNGL |
| Desviación estándar muestral | DESVEST.M | STDEV.S |
| Varianza muestral | VAR.S | VAR.S |
| Cuartiles | CUARTIL.INC | QUARTILE.INC |
| Percentiles | PERCENTIL.INC | PERCENTILE.INC |
| Correlación | COEF.DE.CORREL | CORREL |
| Asimetría | COEFICIENTE.ASIMETRIA | SKEW |

**.M frente a .P:** DESVEST.M divide entre $n-1$ (muestra); DESVEST.P entre $n$ (población). Con datos de una muestra, que es lo habitual, se usa .M.

### Por grupos
`=PROMEDIO.SI.CONJUNTO(...)` da medias por grupo, pero no hay MEDIANA.SI. Con matrices dinámicas se resuelve:
```
=MEDIANA(FILTRAR(Nomina[salario];Nomina[cargo]="Analista"))
```
o, en Microsoft 365, `=AGRUPARPOR(Nomina[cargo];Nomina[salario];MEDIANA)`.

### Herramientas para análisis
El complemento **Herramientas para análisis** (Analysis ToolPak; Archivo > Opciones > Complementos) agrega en Datos > Análisis de datos: estadística descriptiva, histograma, correlación, pruebas t, ANOVA y regresión. Produce tablas de **valores fijos**: si cambian los datos, hay que volver a ejecutarlo. Las funciones, en cambio, se recalculan.

### Pruebas de hipótesis
`PRUEBA.T` (T.TEST) devuelve directamente el valor p de una prueba t; `INTERVALO.CONFIANZA.T` (CONFIDENCE.T) el margen de error de una media. Excel sirve para pruebas sencillas; para análisis estadísticos serios, el curso de Estadística y R o Python son más apropiados, porque dejan registro y verifican supuestos.

### Las trampas
- Las celdas vacías se ignoran, pero los ceros cuentan: un 0 que significa "sin dato" baja el promedio.
- Los números guardados como texto se ignoran en silencio (Módulo 2).
- Histórico: hasta Excel 2003, algunas funciones estadísticas tenían imprecisiones numéricas documentadas (McCullough y Wilson). Las versiones actuales corrigieron la mayoría, pero el principio queda: verificar con otra herramienta los resultados críticos.
"""),
    L(12, 2, "12.2 Regresión lineal: de la línea de tendencia a ESTIMACION.LINEAL", "lectura", r"""
### Tres formas
1. **Línea de tendencia** en un gráfico de dispersión: clic derecho > Agregar línea de tendencia > Mostrar ecuación y R². Rápida, pero solo con una variable.
2. **Funciones sueltas:** `PENDIENTE` (SLOPE), `INTERSECCION.EJE` (INTERCEPT), `COEFICIENTE.R2` (RSQ), `PRONOSTICO.LINEAL` (FORECAST.LINEAR).
3. **ESTIMACION.LINEAL** (LINEST): regresión múltiple con estadísticas.

### ESTIMACION.LINEAL
```
=ESTIMACION.LINEAL(y;x1:x2;VERDADERO;VERDADERO)
```
Devuelve (desbordada) una matriz de 5 filas:
| Fila | Contenido |
|---|---|
| 1 | Coeficientes, **en orden inverso** a las columnas de X, y al final el intercepto |
| 2 | Errores estándar de cada coeficiente |
| 3 | R² y error estándar de la estimación |
| 4 | Estadístico F y grados de libertad |
| 5 | Suma de cuadrados de la regresión y de los residuos |

El orden inverso es una fuente clásica de errores: con X = sqrft, bdrms, el primer número es el coeficiente de **bdrms**. `=INDICE(ESTIMACION.LINEAL(...);1;1)` extrae uno específico.

### Del coeficiente al valor p
Excel no da el valor p en ESTIMACION.LINEAL, pero se calcula: $t = \hat\beta / ee$, y `=DISTR.T.2C(ABS(t);gl)` (T.DIST.2T) es el valor p. La herramienta Regresión de Herramientas para análisis sí lo entrega, junto con residuos y gráficos.

### Interpretar
En el curso de Econometría se estudia en detalle; aquí, lo esencial:
- El coeficiente de una variable es el cambio esperado en Y por una unidad más de esa X, **manteniendo las demás constantes**.
- R² mide el ajuste, no la causalidad ni la calidad del modelo.
- Regresión no es causalidad: un modelo de precios de vivienda describe asociaciones en esos datos.

### Logaritmos
`=LN(precio)` como Y convierte los coeficientes en cambios porcentuales aproximados. Funciona igual en ESTIMACION.LINEAL.
"""),
    L(12, 3, "12.3 Pronósticos: tendencia, suavizado y PRONOSTICO.ETS", "lectura", r"""
### Pronóstico lineal
`=PRONOSTICO.LINEAL(x_nuevo;y_conocidos;x_conocidos)` proyecta una tendencia recta. Sirve para series sin estacionalidad y a corto plazo; con estacionalidad, el pronóstico pasa por el medio de los picos y los valles y falla en ambos.

### Suavizado exponencial: PRONOSTICO.ETS
Desde Excel 2016, `PRONOSTICO.ETS` (FORECAST.ETS) usa el algoritmo **AAA** (*Additive error, Additive trend, Additive seasonality*), una versión del suavizado exponencial triple de Holt-Winters:
```
=PRONOSTICO.ETS(fecha_objetivo;valores;fechas;[estacionalidad];[completar_datos];[agregación])
```
- **Estacionalidad:** 1 (o vacío) la detecta automáticamente; 12 la fija en meses; 0 sin estacionalidad.
- Las fechas deben tener un intervalo regular (mensual, diario).
- Necesita al menos dos ciclos completos para estimar bien la estacionalidad: con datos mensuales, 24 meses como mínimo.

Funciones compañeras:
| Función | Inglés | Da |
|---|---|---|
| PRONOSTICO.ETS.CONFINT | FORECAST.ETS.CONFINT | El margen del intervalo de confianza |
| PRONOSTICO.ETS.ESTACIONALIDAD | FORECAST.ETS.SEASONALITY | La longitud del ciclo detectado |
| PRONOSTICO.ETS.STAT | FORECAST.ETS.STAT | Los parámetros del modelo (alfa, beta, gamma, errores) |

### Hoja de previsión
Datos > **Previsión > Hoja de previsión** crea en un clic una tabla con el pronóstico, los límites de confianza y un gráfico. Es PRONOSTICO.ETS con interfaz.

### Evaluar un pronóstico
Un pronóstico sin medida de error es una opinión. Lo correcto:
1. Separar los últimos meses (por ejemplo, 6) como prueba.
2. Pronosticarlos con los datos anteriores.
3. Comparar con lo real: **MAPE** (error porcentual absoluto medio) $= \text{promedio}(|real - pronóstico| / real)$.

### Límites
ETS proyecta el patrón pasado. Una pandemia, un cambio de precio o la apertura de un competidor no están en los datos. El intervalo de confianza se abre con el horizonte: pronosticar 3 meses es razonable; 24, mucho menos.
"""),
    L(12, 4, "12.4 Simulación y Monte Carlo en Excel", "lectura", r"""
### Por qué simular
Un modelo financiero con supuestos fijos da **un** número. En la realidad, las ventas, los costos y las tasas son inciertos. La simulación de **Monte Carlo** repite el cálculo miles de veces con supuestos aleatorios y entrega una **distribución** de resultados: no "la utilidad será de 6 millones", sino "hay un 22% de probabilidad de pérdida".

### Generar aleatorios
| Distribución | Fórmula |
|---|---|
| Uniforme entre a y b | `=ALEATORIO.ENTRE(a;b)` o `=a+(b-a)*ALEATORIO()` |
| Normal | `=DISTR.NORM.INV(ALEATORIO();media;desv)` (NORM.INV) |
| Triangular (mínimo, más probable, máximo) | Con una fórmula a partir de ALEATORIO() |
| Muchos a la vez | `=MATRIZALEAT(10000;1)` |

### Construir la simulación
1. Una fila del modelo por iteración: con matrices dinámicas, `=DISTR.NORM.INV(MATRIZALEAT(10000);1500;200)` genera 10.000 cantidades de una vez y la utilidad se calcula sobre todo el rango.
2. Resumir: media, percentiles 5 y 95, y probabilidad de pérdida con `=CONTAR.SI(utilidad;"<0")/10000`.
3. Histograma de los resultados.

Antes de las matrices dinámicas se usaba una **tabla de datos** de una columna con 1.000 filas vacías: cada fila recalcula el modelo con aleatorios nuevos.

### Volatilidad
ALEATORIO() se recalcula con **cada** cambio del libro. Para fijar un resultado: copiar y pegar como valores, o pasar el cálculo a Python en Excel (Módulo 16), que permite una semilla.

### Cuidado con la independencia
Simular ventas y costos como si fueran independientes, cuando en realidad se mueven juntos, subestima o sobreestima el riesgo. Si hay correlación entre supuestos, hay que modelarla.
"""),
    L(12, 5, "12.5 Práctica: precios de vivienda y pronóstico de ventas", "practica", SETUP + r"""
### Enunciado
**Parte A.** La hoja `Viviendas` trae 88 ventas de casas (precio en miles de dólares, área en pies cuadrados, habitaciones), un conjunto clásico de Wooldridge (`hprice1`).
1. Media, mediana y desviación estándar del precio. ¿Es simétrica la distribución?
2. `=ESTIMACION.LINEAL(precio;area:habitaciones;VERDADERO;VERDADERO)`: coeficientes, R² y valor p de habitaciones.
3. ¿Cuánto vale una casa de 2.000 pies cuadrados y 4 habitaciones según el modelo?

**Parte B.** La hoja `Serie` trae las ventas mensuales de Tienda Caribe de 2023 a 2025.
4. Pronostica 2025 con `PRONOSTICO.LINEAL` y con `PRONOSTICO.ETS` usando solo 2023–2024, y calcula el MAPE de cada uno frente a lo real.
5. Con `PRONOSTICO.ETS` sobre los 36 meses, pronostica diciembre de 2026.

```python
import wooldridge
import statsmodels.api as sm
from statsmodels.tsa.holtwinters import ExponentialSmoothing
casas = wooldridge.data("hprice1")[["price", "sqrft", "bdrms"]]
print(f"Precio: media {casas['price'].mean():.2f} | mediana {casas['price'].median():.2f} | desv. {casas['price'].std():.2f} | asimetría {casas['price'].skew():.2f}")
X = sm.add_constant(casas[["sqrft", "bdrms"]])
m = sm.OLS(casas["price"], X).fit()
print("Coeficientes (ESTIMACION.LINEAL los muestra al revés: bdrms, sqrft, intercepto):", m.params.round(4).to_dict())
print(f"R2 = {m.rsquared:.4f} | valor p de habitaciones = {m.pvalues['bdrms']:.4f} | valor p del área = {m.pvalues['sqrft']:.2e}")
print(f"Casa de 2.000 pies² y 4 habitaciones: {m.params['const'] + 2000 * m.params['sqrft'] + 4 * m.params['bdrms']:.2f} miles de dólares")

""" + SERIE + r"""
ent, prueba = ventas_mes[:24], ventas_mes[24:]
t = np.arange(36)
b, a = np.polyfit(t[:24], ent.values, 1)
lin = a + b * t[24:]
ets = ExponentialSmoothing(ent, trend="add", seasonal="add", seasonal_periods=12).fit().forecast(12)
mape = lambda real, pron: np.mean(np.abs(real - pron) / real)
print(f"\nMAPE 2025 — lineal: {mape(prueba.values, lin):.2%} | ETS (Holt-Winters aditivo): {mape(prueba.values, ets.values):.2%}")
completo = ExponentialSmoothing(ventas_mes, trend="add", seasonal="add", seasonal_periods=12).fit().forecast(12)
print(f"Pronóstico ETS de diciembre de 2026: {completo.iloc[-1]:,.0f} | diciembre de 2025 real: {ventas_mes.iloc[-1]:,.0f}")

import matplotlib.pyplot as plt
plt.figure(figsize=(11, 4))
plt.plot(ventas_mes.index, ventas_mes / 1e6, "o-", color="#374151", label="Real")
plt.plot(prueba.index, lin / 1e6, "--", color="#dc2626", label="Lineal (con 2023-2024)")
plt.plot(prueba.index, ets / 1e6, "--", color="#2563eb", label="ETS (con 2023-2024)")
plt.plot(completo.index, completo / 1e6, ":", color="#16a34a", label="ETS 2026")
plt.ylabel("Millones"); plt.legend(); plt.title("El pronóstico con estacionalidad sigue los picos de junio y diciembre"); plt.show()
```

*El algoritmo AAA de Excel y el Holt-Winters de statsmodels estiman los parámetros de forma distinta: los pronósticos y el MAPE de Excel serán cercanos, no idénticos. Los resultados de la regresión sí coinciden exactamente.*

**Interpretación:** el precio medio (293,55 mil dólares) supera a la mediana (265,50) y la asimetría es 2,03: unas pocas casas muy caras jalan el promedio hacia arriba, y la mediana describe mejor la casa típica. En la regresión, cada pie cuadrado adicional se asocia con 0,128 mil dólares más (unos 128 dólares), manteniendo constantes las habitaciones; el área es claramente significativa (p ≈ 1,4 × 10⁻¹⁴). Una habitación adicional suma 15,2 mil dólares, pero con p = 0,113 no se puede descartar que el efecto sea cero una vez se controla el área: lo que se paga es el espacio, no el número de cuartos. El modelo explica 63% de la variación del precio y estima 298,35 mil dólares para una casa de 2.000 pies² y 4 habitaciones. En el pronóstico, la tendencia lineal falla 18,91% en promedio porque pasa por el medio de los picos de junio y diciembre; el suavizado con estacionalidad baja el error a 3,17%. Con los 36 meses, ETS proyecta para diciembre de 2026 unos 26,3 millones, cerca del diciembre real de 2025 (25,7 millones) más la tendencia de crecimiento.
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("Con datos de una muestra, la desviación estándar se calcula con:", ["DESVEST.P", "DESVEST.M", "VAR.P", "PROMEDIO"], 1, ""),
        Q("En ESTIMACION.LINEAL con X = área, habitaciones, el primer coeficiente devuelto es el de:", ["Área", "Habitaciones", "El intercepto", "R²"], 1, "Excel devuelve los coeficientes en orden inverso."),
        Q("PRONOSTICO.ETS es preferible a PRONOSTICO.LINEAL cuando la serie tiene:", ["Pocos datos", "Estacionalidad", "Valores de texto", "Un solo periodo"], 1, ""),
        Q("Para evaluar un pronóstico se debe:", ["Mirar el R² de la línea de tendencia", "Compararlo con datos reales que no se usaron para estimarlo", "Usar más decimales", "Hacer un gráfico 3D"], 1, ""),
        Q("Una simulación de Monte Carlo entrega:", ["Un único resultado exacto", "Una distribución de resultados posibles", "Una tabla dinámica", "Una macro"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 13
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13 (Avanzado): LAMBDA, Funciones Propias, REGEX y Auditoría", [
    L(13, 1, "13.1 LAMBDA: crear funciones sin programar", "lectura", r"""
### La idea
**LAMBDA** (Microsoft 365) permite definir funciones propias con fórmulas, sin VBA:
```
=LAMBDA(precio;tasa;precio*(1+tasa))(100000;19%)     → 119.000
```
Escrita así sola tiene poca utilidad. Su poder aparece al **guardarla con un nombre** en el Administrador de nombres (Fórmulas > Administrador de nombres > Nuevo):
- Nombre: `CONIVA`
- Hace referencia a: `=LAMBDA(precio;tasa;precio*(1+tasa))`

Desde ese momento, `=CONIVA(B2;19%)` funciona en todo el libro como cualquier función de Excel.

### Un ejemplo útil
La tasa mensual equivalente desde una efectiva anual (Módulo 11):
```
TASA.MENSUAL = LAMBDA(ea; (1+ea)^(1/12)-1)
```
Ya nadie divide la EA entre 12 por error: la regla queda escrita una vez, con nombre.

### Con LET dentro
```
DIGITO.VERIFICACION = LAMBDA(nit;
    LET(d; EXTRAE(TEXTO(nit;"000000000000000");SECUENCIA(15);1)*1;
        pesos; {71;67;59;53;47;43;41;37;29;23;19;17;13;7;3};
        r; RESIDUO(SUMAPRODUCTO(d;pesos);11);
        SI(r>1;11-r;r)))
```
calcula el dígito de verificación de un NIT con el algoritmo de módulo 11 de la DIAN.

### Documentar
El Administrador de nombres tiene un campo **Comentario**: escriba allí qué hace la función y qué argumentos espera. En el editor avanzado de fórmulas (complemento gratuito **Advanced Formula Environment** de Microsoft) se pueden escribir y organizar varias LAMBDA como código.

### Llevarlas a otros libros
Las LAMBDA viven en el libro donde se definen. Para reutilizarlas: copiar una hoja que las use a otro libro (los nombres viajan con ella) o importarlas desde el Advanced Formula Environment.
"""),
    L(13, 2, "13.2 MAP, BYROW, BYCOL, REDUCE y SCAN", "lectura", r"""
### Funciones que reciben funciones
Las funciones auxiliares de LAMBDA aplican una LAMBDA a cada elemento, fila o columna de un rango.

| Función | Qué hace | Ejemplo |
|---|---|---|
| **MAP** | Aplica la función a cada elemento | `=MAP(A2:A100;LAMBDA(x;ESPACIOS(NOMPROPIO(x))))` |
| **BYROW** | Un resultado por fila | `=BYROW(B2:M40;LAMBDA(f;MAX(f)))` → el máximo de cada fila |
| **BYCOL** | Un resultado por columna | `=BYCOL(B2:M40;LAMBDA(c;PROMEDIO(c)))` |
| **REDUCE** | Acumula en un único valor | `=REDUCE(0;rango;LAMBDA(acum;x;acum+x^2))` |
| **SCAN** | Como REDUCE, pero devuelve cada paso | `=SCAN(0;ventas;LAMBDA(a;x;a+x))` → acumulado |
| **MAKEARRAY** | Construye una matriz con una regla | Tablas de multiplicar, matrices de distancias |

Los nombres de estas funciones aparecen en inglés en la documentación; escriba las primeras letras en la barra de fórmulas y el autocompletado mostrará el nombre que usa su versión de Excel.

### Por qué no basta con operar rangos
`=MAX(B2:M40)` da un solo máximo de todo el rango. Para el máximo **de cada fila** (cada empleado, cada producto) sin columnas auxiliares se necesita BYROW. Lo mismo pasa con cualquier función que "colapsa" un rango: SUMA, PROMEDIO, CONCAT, UNIRCADENAS.

### Funciones abreviadas
En Microsoft 365, cuando la función es simple, se puede pasar su nombre: `=BYROW(B2:M40;MAX)` equivale a `=BYROW(B2:M40;LAMBDA(f;MAX(f)))`, igual que en AGRUPARPOR.

### SCAN para saldos
El saldo de una cuenta con depósitos y retiros, el inventario después de cada movimiento, las ventas acumuladas: todos son SCAN.

### Advertencia de rendimiento
MAP y BYROW sobre decenas de miles de filas pueden ser lentos. Si el cálculo se puede expresar como operación de rangos (`=B2:B10000*C2:C10000`), esa forma es mucho más rápida.
"""),
    L(13, 3, "13.3 Expresiones regulares: REGEXTEST, REGEXEXTRACT y REGEXREPLACE", "lectura", r"""
### Qué son
Una **expresión regular** (regex) es un patrón para buscar texto. En lugar de "buscar la palabra Bogotá", se busca "tres dígitos, un espacio y siete dígitos más". Microsoft 365 incluye tres funciones:
| Función | Para qué |
|---|---|
| `REGEXTEST(texto;patrón)` | ¿El texto cumple el patrón? (VERDADERO/FALSO) |
| `REGEXEXTRACT(texto;patrón;[modo])` | Extrae lo que coincide (la primera, todas o los grupos) |
| `REGEXREPLACE(texto;patrón;reemplazo)` | Reemplaza lo que coincide |

Estas funciones aparecen documentadas con su nombre en inglés; si su Excel las muestra con un nombre traducido, el autocompletado lo indicará. Usan la sintaxis PCRE2, la misma de Python, R y la mayoría de los lenguajes.

### Lo esencial de la sintaxis
| Patrón | Significa |
|---|---|
| `\d` | Un dígito |
| `\s` | Un espacio |
| `[A-Za-z]` | Una letra |
| `+` / `*` / `?` | Uno o más / cero o más / opcional |
| `{3}` / `{7,10}` | Exactamente 3 / entre 7 y 10 |
| `^` / `$` | Inicio / fin del texto |
| `( )` | Grupo (para extraer partes) |
| `\|` | O |

### Ejemplos prácticos
| Tarea | Fórmula |
|---|---|
| ¿Es un celular colombiano? | `=REGEXTEST(A2;"^3\d{9}$")` |
| Extraer el celular de un texto libre | `=REGEXEXTRACT(A2;"3\d{2}[\s-]?\d{3}[\s-]?\d{4}")` |
| Validar un correo (versión simple) | `=REGEXTEST(A2;"^[\w.+-]+@[\w-]+\.[\w.]+$")` |
| Dejar solo los dígitos | `=REGEXREPLACE(A2;"\D";"")` |
| Quitar espacios repetidos | `=REGEXREPLACE(A2;"\s+";" ")` |

### Antes de REGEX
Las mismas tareas exigían combinaciones largas de EXTRAE, HALLAR y SUSTITUIR, o VBA. El Relleno rápido (Módulo 2) sigue siendo útil para casos simples sin fórmula.

### Cuidado
Un patrón de correo "perfecto" no existe: la versión simple acepta casi todos los correos reales y rechaza los errores evidentes. Validar no es verificar: un correo bien escrito puede no existir.
"""),
    L(13, 4, "13.4 Auditoría de fórmulas y control de errores", "lectura", r"""
### Las hojas de cálculo tienen errores
Los estudios de Raymond Panko (Universidad de Hawái) sobre auditorías de hojas de cálculo reales encontraron errores en la gran mayoría de las hojas examinadas, y tasas de error de alrededor de 1% a 5% de las celdas con fórmulas. El caso Reinhart-Rogoff (Módulo 1) y las pérdidas de JPMorgan con el "London Whale" muestran el costo. La auditoría no es desconfianza: es control de calidad.

### Las herramientas de Excel
En Fórmulas > Auditoría de fórmulas:
| Herramienta | Para qué |
|---|---|
| **Rastrear precedentes / dependientes** | Flechas que muestran de dónde viene y a dónde va un valor |
| **Mostrar fórmulas** (Ctrl + ´) | Ver todas las fórmulas en lugar de los resultados |
| **Evaluar fórmula** | Ejecutar una fórmula paso a paso |
| **Comprobación de errores** | Recorre las celdas con error o inconsistentes |
| **Ventana Inspección** | Vigilar celdas clave mientras se trabaja en otra hoja |

Inicio > Buscar y seleccionar > **Ir a Especial** selecciona todas las constantes, fórmulas, errores o celdas en blanco de una hoja: la forma más rápida de encontrar un número escrito a mano en medio de una columna de fórmulas.

### Los errores más comunes
1. **Valores fijos dentro de fórmulas** (`=B2*0,19`): si el IVA cambia, nadie los encuentra.
2. **Rangos que no incluyen las filas nuevas** (`=SUMA(B2:B100)` cuando hay 105 filas). Las tablas lo evitan.
3. **Referencias relativas** donde debían ser absolutas (Módulo 1).
4. **Fórmulas sobrescritas** por un valor en una fila.
5. **Unidades mezcladas**: miles y pesos, porcentajes como 19 o como 0,19.
6. **Referencias circulares** no intencionales.

### Celdas de control
Un buen modelo se verifica a sí mismo:
- `=SUMA(detalle) - total_reportado` debe dar 0.
- El saldo final de una tabla de amortización debe ser 0.
- El número de filas antes y después de un cruce debe coincidir.
Junte esos controles en una hoja **Controles** con formato condicional rojo si alguno falla.

### Inquire y la comparación de libros
En Microsoft 365 para empresas, el complemento **Inquire** (Consultar) analiza un libro completo (fórmulas inconsistentes, vínculos externos, celdas ocultas) y compara dos versiones de un libro. Si no está disponible, la revisión con Ir a Especial y Mostrar fórmulas cubre lo esencial.
"""),
    L(13, 5, "13.5 Práctica: limpiar contactos con REGEX y LAMBDA", "practica", SETUP + r"""
### Enunciado
La hoja `Contactos` trae 12 registros de clientes escritos a mano en un formulario: nombres con espacios y mayúsculas irregulares, teléfonos en formatos distintos y algunos correos mal escritos.
1. Limpia los nombres con `=MAP(A2:A13;LAMBDA(x;NOMPROPIO(REGEXREPLACE(ESPACIOS(x);"\s+";" "))))`.
2. Extrae el celular de la columna `contacto` con `=REGEXEXTRACT(B2;"3\d{2}[\s-]?\d{3}[\s-]?\d{2}\s?\d{2}")` y déjalo solo con dígitos con `REGEXREPLACE(...;"\D";"")`. Envuélvelo en `SI.ERROR` para los registros sin celular.
3. Valida los correos con `REGEXTEST`. ¿Cuántos son válidos?
4. Define en el Administrador de nombres `CONIVA = LAMBDA(precio;tasa;precio*(1+tasa))` y aplícala a la columna `compra` con 19%.
5. Con `SCAN`, calcula el acumulado de las compras. ¿En qué registro se superan los 2 millones?

```python
import re
import pandas as pd
contactos = pd.DataFrame({
    "nombre": ["  maría  JOSÉ pérez", "CARLOS andrés ruiz ", "luisa   fernanda díaz", "jorge mario  OSPINA", " ana sofía castro",
               "PEDRO   luis gómez", "valentina  rojas", "andrés FELIPE  mora ", "camila  andrea  torres", "juan david  vargas",
               "DIANA  marcela  silva", " sebastián  herrera"],
    "contacto": ["Cel: 300 123 4567", "tel 3159876543 (oficina)", "315-222-3344", "Llamar al 3204445566 después de las 5", "Fijo 6053456789, cel 3017778899",
                 "301 555 66 77", "sin teléfono", "+57 312 345 6789", "3123456", "WhatsApp 350-111-2233", "cel. 310 9998877", "3184443322"],
    "correo": ["maria.perez@gmail.com", "carlos.ruiz@empresa.com.co", "luisa diaz@hotmail.com", "jorge.ospina@@yahoo.com", "ana.castro@outlook.com",
               "pedro.gomez@gmail", "vrojas@uninorte.edu.co", "andres.mora@gmail.com", "camila.torres@empresa.co", "juan.vargas.gmail.com",
               "diana_silva@correo.com", "sebastian.h@gmail.com"],
    "compra": [125_000, 340_000, 89_000, 512_000, 230_000, 75_000, 198_000, 410_000, 156_000, 87_000, 265_000, 143_000]})

contactos["nombre_limpio"] = contactos["nombre"].map(lambda x: re.sub(r"\s+", " ", x.strip()).title())
patron_cel = r"3\d{2}[\s-]?\d{3}[\s-]?\d{2}\s?\d{2}"
contactos["celular"] = contactos["contacto"].map(lambda x: re.sub(r"\D", "", m.group()) if (m := re.search(patron_cel, x)) else "#N/A")
contactos["correo_ok"] = contactos["correo"].map(lambda x: bool(re.fullmatch(r"[\w.+-]+@[\w-]+\.[\w.]+", x)))
coniva = lambda precio, tasa: precio * (1 + tasa)
contactos["con_iva"] = coniva(contactos["compra"], 0.19).round(0)
contactos["acumulado"] = contactos["con_iva"].cumsum()
print(contactos[["nombre_limpio", "celular", "correo_ok", "con_iva", "acumulado"]].to_string())
print(f"\nCelulares extraídos: {(contactos['celular'] != '#N/A').sum()} de 12 | correos válidos: {contactos['correo_ok'].sum()} de 12")
print("Correos rechazados:", contactos.loc[~contactos["correo_ok"], "correo"].tolist())
print(f"Total con IVA: {contactos['con_iva'].sum():,.0f} | se superan los 2 millones en el registro {(contactos['acumulado'] > 2_000_000).idxmax() + 1}")
```

*El patrón de celular acepta los grupos 3-3-4 y 3-3-2-2 separados por espacio o guion; un número de 7 dígitos como "3123456" no es un celular y queda sin extraer.*

**Interpretación:** MAP con REGEXREPLACE y NOMPROPIO deja los 12 nombres con un espacio entre palabras y mayúscula inicial. El patrón extrae 10 celulares, incluidos los escritos con guiones, con espacios en grupos de 3-3-2-2, con prefijo +57 o en medio de una frase; ignora el fijo que empieza por 605. Quedan sin celular "sin teléfono" y "3123456", que tiene 7 dígitos y no es un celular válido. REGEXTEST acepta 8 de 12 correos y rechaza los cuatro con errores evidentes: un espacio, una doble arroba, un dominio sin punto y un correo sin arroba. Las compras con IVA suman 3.129.700 pesos, y el acumulado con SCAN supera los 2 millones en el registro 8. Lo que se hizo con fórmulas aquí exigía antes columnas auxiliares con EXTRAE, HALLAR y SUSTITUIR, o una macro.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("Para usar una LAMBDA como función propia en todo el libro hay que:", ["Escribirla en cada celda", "Guardarla con un nombre en el Administrador de nombres", "Grabar una macro", "Usar Power Query"], 1, ""),
        Q("Para obtener el máximo de cada fila de un rango sin columnas auxiliares se usa:", ["MAX", "BYROW", "BYCOL", "REDUCE"], 1, ""),
        Q("El patrón ^3\\d{9}$ valida:", ["Un correo", "Un texto de 10 dígitos que empieza por 3", "Una fecha", "Un NIT"], 1, ""),
        Q("Ir a Especial > Constantes sirve para:", ["Encontrar valores escritos a mano entre fórmulas", "Crear constantes", "Proteger celdas", "Borrar fórmulas"], 0, ""),
        Q("Una celda de control en un modelo:", ["Decora la hoja", "Verifica que un cálculo cuadre (por ejemplo, que dé 0)", "Bloquea la hoja", "Es una macro"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14 (Avanzado): Automatización: Macros, VBA, Office Scripts y Power Automate", [
    L(14, 1, "14.1 Grabar macros: automatizar sin saber programar", "lectura", r"""
### Qué es una macro
Una **macro** es una secuencia de acciones guardada que se repite con un clic o un atajo. En Excel de escritorio se guarda como código **VBA** (Visual Basic for Applications).

### Activar la pestaña Programador
Archivo > Opciones > Personalizar cinta de opciones > marcar **Programador**. Allí están Grabar macro, Macros, Visual Basic y los controles.

### Grabar
1. Programador > **Grabar macro**: nombre (sin espacios), atajo opcional y dónde guardarla.
2. Hacer las acciones: dar formato a un informe, ordenar, filtrar, insertar una fila de totales.
3. **Detener grabación**.
4. Ejecutarla con Programador > Macros, con el atajo o con un botón (Insertar > Formas > Asignar macro).

### Referencias relativas
Por defecto, la grabadora anota celdas **absolutas** ("selecciona A1"). Con **Usar referencias relativas** activado, anota movimientos ("baja una fila"), que sirve para repetir la acción desde cualquier celda.

### Dónde se guardan
| Lugar | Disponible en |
|---|---|
| Este libro | Solo este archivo (debe guardarse como **.xlsm**) |
| Libro de macros personal (PERSONAL.XLSB) | Todos los libros de ese computador |

Un libro con macros guardado como .xlsx **pierde** las macros sin aviso claro: guarde como .xlsm.

### Seguridad
Desde 2022, Microsoft **bloquea por defecto** las macros de archivos descargados de internet (con la "marca de la Web"). Las macros han sido durante décadas un medio de distribución de malware. Reglas:
- No habilite macros de archivos que no esperaba o de remitentes desconocidos.
- Para archivos propios de confianza, use **Ubicaciones de confianza** (Centro de confianza) en lugar de bajar la seguridad general.
- Las organizaciones pueden firmar digitalmente sus macros.
"""),
    L(14, 2, "14.2 VBA: leer y editar el código", "lectura", r"""
### El editor
Alt + F11 abre el editor de Visual Basic. La macro grabada aparece en un **Módulo**:
```vba
Sub FormatoInforme()
    Range("A1:H1").Select
    Selection.Font.Bold = True
    Selection.Interior.Color = RGB(30, 58, 138)
    Selection.Font.Color = RGB(255, 255, 255)
    Columns("A:H").AutoFit
End Sub
```

### Limpiar el código grabado
La grabadora selecciona todo antes de actuar; el código equivalente sin `Select` es más corto, rápido y robusto:
```vba
Sub FormatoInforme()
    With Range("A1:H1")
        .Font.Bold = True
        .Interior.Color = RGB(30, 58, 138)
        .Font.Color = RGB(255, 255, 255)
    End With
    Columns("A:H").AutoFit
End Sub
```

### Lo esencial del lenguaje
| Elemento | Ejemplo |
|---|---|
| Variable | `Dim total As Double` |
| Condición | `If total > 1000000 Then ... Else ... End If` |
| Ciclo | `For i = 2 To ultimaFila ... Next i` |
| Recorrer objetos | `For Each hoja In ThisWorkbook.Worksheets ... Next` |
| Última fila con datos | `ultimaFila = Cells(Rows.Count, 1).End(xlUp).Row` |
| Mensaje | `MsgBox "Proceso terminado"` |

### Funciones propias en VBA
```vba
Function CONIVA(precio As Double, Optional tasa As Double = 0.19) As Double
    CONIVA = precio * (1 + tasa)
End Function
```
Se usa en la hoja como `=CONIVA(B2)`. En Microsoft 365, LAMBDA (Módulo 13) cubre muchos de estos casos sin macros y sin los problemas de seguridad.

### Depurar
F8 ejecuta línea por línea; F9 pone un punto de interrupción; la ventana Inmediato (Ctrl + G) muestra valores con `Debug.Print`. Un `On Error GoTo` maneja errores esperados, pero no debe usarse para esconderlos.

### Limitación importante
VBA funciona en Excel de escritorio (Windows y, con limitaciones, Mac), **no** en Excel para la web ni en el móvil.
"""),
    L(14, 3, "14.3 Office Scripts: automatización en la nube", "lectura", r"""
### Qué son
**Office Scripts** (pestaña **Automatizar** en Excel para la web y en Microsoft 365 para empresas en escritorio) es la alternativa moderna a VBA:
- Se escriben en **TypeScript** (JavaScript con tipos).
- Se guardan en OneDrive, no dentro del libro: un mismo script sirve para muchos libros.
- Funcionan en Excel para la web, por lo que se pueden ejecutar sin abrir Excel de escritorio.
- Se pueden programar y conectar con otros servicios mediante Power Automate.

### Grabar acciones
Automatizar > **Grabar acciones** funciona como la grabadora de macros y produce código como:
```typescript
function main(workbook: ExcelScript.Workbook) {
  const hoja = workbook.getActiveWorksheet();
  const encabezado = hoja.getRange("A1:H1");
  encabezado.getFormat().getFont().setBold(true);
  encabezado.getFormat().getFill().setColor("#1E3A8A");
  encabezado.getFormat().getFont().setColor("#FFFFFF");
  hoja.getRange("A:H").getFormat().autofitColumns();
}
```

### VBA frente a Office Scripts
| Aspecto | VBA | Office Scripts |
|---|---|---|
| Dónde funciona | Escritorio | Web y escritorio (Microsoft 365 para empresas) |
| Lenguaje | Visual Basic | TypeScript |
| Dónde vive | Dentro del libro (.xlsm) | OneDrive / SharePoint |
| Acceso al sistema | Archivos, otras aplicaciones de Office | Solo el libro (más seguro) |
| Integración con la nube | Limitada | Power Automate |
| Disponibilidad | Todas las versiones de escritorio | Cuentas empresariales o educativas de Microsoft 365 |

VBA no va a desaparecer pronto: hay millones de libros que dependen de él. Pero los proyectos nuevos en organizaciones que trabajan en la nube conviene hacerlos con Office Scripts.

### Cuidado con el texto de las fórmulas
Office Scripts y VBA escriben fórmulas en **inglés** y con coma como separador (`setFormula("=SUM(B2:B10)")`), sin importar el idioma de Excel del usuario. Es una fuente frecuente de confusión.
"""),
    L(14, 4, "14.4 Power Automate y la automatización de procesos", "lectura", r"""
### Más allá de Excel
**Power Automate** (incluido en muchas licencias de Microsoft 365) crea **flujos** que conectan servicios: cuando ocurre algo en un lugar, se hace algo en otro.

### Ejemplos con Excel
| Desencadenador | Acción |
|---|---|
| Llega un correo con un adjunto de ventas | Guardar el archivo en SharePoint y ejecutar un Office Script que lo consolide |
| Todos los lunes a las 7:00 | Actualizar el informe y enviarlo por correo o Teams |
| Se responde un formulario de Microsoft Forms | Agregar una fila a una tabla de Excel |
| Una fila de la tabla de solicitudes cambia a "Aprobado" | Notificar al solicitante |

Los conectores de Excel en Power Automate trabajan con **tablas** (Módulo 5), no con rangos sueltos: otra razón para usar tablas.

### Power Automate para escritorio
Para procesos con aplicaciones que no tienen conectores (un sistema contable antiguo, un portal web), Power Automate para escritorio graba clics y teclas (RPA, automatización robótica de procesos). Es potente pero frágil: si la pantalla cambia, el flujo falla.

### ¿Qué conviene automatizar?
Una regla práctica: automatizar lo que es **frecuente, repetitivo, estable y basado en reglas claras**. Si un proceso cambia cada mes o requiere juicio, la automatización cuesta más de lo que ahorra.

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿Se hace al menos cada semana? | Buen candidato |
| ¿Los pasos son siempre los mismos? | Buen candidato |
| ¿Los datos llegan con la misma estructura? | Buen candidato (si no, primero Power Query) |
| ¿Un error tendría un costo alto? | Agregar controles y revisión humana |

### El orden correcto
1. **Simplificar** el proceso (quitar pasos innecesarios).
2. **Estandarizar** los datos (tablas, Power Query).
3. **Automatizar** (fórmulas → Power Query → scripts → flujos).

Automatizar un proceso desordenado solo produce desorden más rápido.
"""),
    L(14, 5, "14.5 Práctica: una macro que separa el informe por ciudad", "practica", SETUP + r"""
### Enunciado
Cada mes, el área comercial pide un archivo con una hoja por ciudad: las ventas de esa ciudad, con encabezado en azul y una fila de total. Hecho a mano toma media hora. La macro siguiente lo hace en segundos:
```vba
Sub SepararPorCiudad()
    Dim datos As Worksheet, nueva As Worksheet
    Dim ciudades As Object, c As Variant, i As Long, ultima As Long, fila As Long
    Set datos = ThisWorkbook.Worksheets("Ventas")
    Set ciudades = CreateObject("Scripting.Dictionary")
    ultima = datos.Cells(datos.Rows.Count, 1).End(xlUp).Row
    For i = 2 To ultima
        ciudades(datos.Cells(i, 9).Value) = 1        ' columna I = ciudad
    Next i
    Application.ScreenUpdating = False
    For Each c In ciudades.Keys
        Set nueva = ThisWorkbook.Worksheets.Add(After:=ThisWorkbook.Worksheets(ThisWorkbook.Worksheets.Count))
        nueva.Name = c
        datos.Rows(1).Copy nueva.Rows(1)
        fila = 2
        For i = 2 To ultima
            If datos.Cells(i, 9).Value = c Then
                datos.Rows(i).Copy nueva.Rows(fila)
                fila = fila + 1
            End If
        Next i
        nueva.Cells(fila, 1).Value = "TOTAL"
        nueva.Cells(fila, 10).Formula = "=SUM(J2:J" & fila - 1 & ")"   ' columna J = valor
        With nueva.Range("A1:J1")
            .Font.Bold = True: .Interior.Color = RGB(30, 58, 138): .Font.Color = RGB(255, 255, 255)
        End With
        nueva.Columns("A:J").AutoFit
    Next c
    Application.ScreenUpdating = True
    MsgBox ciudades.Count & " hojas creadas"
End Sub
```
1. Guarda el libro como .xlsm, pega la macro en un módulo (Alt + F11 > Insertar > Módulo) y ejecútala.
2. Verifica que la suma de los totales de las hojas sea igual al total de la hoja Ventas.
3. Modifícala para que las hojas queden ordenadas de mayor a menor venta.
4. ¿Qué pasa si la ejecutas dos veces? Agrega al inicio un bloque que borre las hojas de ciudades existentes (con `Application.DisplayAlerts = False`).

El código Python reproduce lo que debe quedar en cada hoja, para comparar.

```python
""" + TIENDA + r"""
v = (ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id"))
v["valor"] = v["cantidad"] * v["precio"]
hojas = {c: g for c, g in v.groupby("ciudad")}
print("Hojas que crea la macro:", len(hojas))
resumen = pd.DataFrame({"filas": {c: len(g) for c, g in hojas.items()}, "total": {c: g["valor"].sum() for c, g in hojas.items()}}).sort_values("total", ascending=False)
print(resumen.to_string())
print(f"\nSuma de los totales de las hojas: {resumen['total'].sum():,.0f} | total de la hoja Ventas: {v['valor'].sum():,.0f} | cuadra: {resumen['total'].sum() == v['valor'].sum()}")
print(f"Filas copiadas: {resumen['filas'].sum()} de {len(v)}")
print("Orden de las hojas de mayor a menor venta:", list(resumen.index))
```

**Interpretación:** la macro crea 6 hojas, una por ciudad, desde Bogotá (1.704 filas, 48,6 millones) hasta Cali (364 filas, 10,8 millones). La verificación es lo más importante: las 6.000 filas quedan copiadas y la suma de los totales de las hojas (170.209.500) es igual al total de la hoja Ventas, así que no se perdió ni se duplicó nada. Si la macro se ejecuta dos veces sin el bloque de limpieza, falla al intentar crear una hoja con un nombre que ya existe; borrar primero las hojas anteriores la hace repetible. Para ordenar las hojas de mayor a menor venta hay que calcular primero los totales por ciudad y crear las hojas en ese orden: Bogotá, Barranquilla, Medellín, Cartagena, Santa Marta y Cali.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("Un libro con macros debe guardarse como:", [".xlsx", ".xlsm", ".csv", ".pdf"], 1, ""),
        Q("Al grabar una macro con 'Usar referencias relativas' se registran:", ["Celdas fijas", "Movimientos relativos a la celda activa", "Solo formatos", "Fórmulas en inglés"], 1, ""),
        Q("Una ventaja de Office Scripts frente a VBA es que:", ["Funciona en Excel para la web y se integra con Power Automate", "Accede a cualquier archivo del computador", "Funciona en Excel 2010", "No necesita código"], 0, ""),
        Q("Ante un libro descargado de internet que pide habilitar macros, lo correcto es:", ["Habilitarlas siempre", "Habilitarlas solo si se conoce y confía en el origen", "Bajar la seguridad de Excel", "Reenviarlo"], 1, ""),
        Q("Antes de automatizar un proceso conviene:", ["Hacerlo más complejo", "Simplificarlo y estandarizar los datos", "Comprar licencias", "Agregar más pasos"], 1, ""),
    ]),
])

MODULES = [M12, M13, M14]
