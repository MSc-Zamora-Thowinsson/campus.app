"""Nivel básico: Módulos 1 a 5 (estadística descriptiva)."""
from ._helpers import lesson as L, quiz, Q, module

SETUP = """
> **Entorno:** el código de cada práctica se ejecuta aquí mismo con el botón «▶ Ejecutar este código en el campus». Las bases de datos vienen del texto de Wooldridge (paquete `wooldridge`) o se simulan con semilla fija para que todos obtengamos los mismos resultados. Si prefieres tu computador o Google Colab: `pip install wooldridge pandas scipy statsmodels matplotlib`
"""

# ---------------------------------------------------------------------------
# MÓDULO 1. FUNDAMENTOS
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1 (Básico): La Estadística y los Datos", [
    L(1, 1, "1.1 ¿Qué es la estadística y para qué sirve?", "lectura", r"""
### Definición
La **estadística** es la ciencia de recolectar, organizar, analizar e interpretar datos para tomar decisiones en presencia de **incertidumbre**. No es una colección de fórmulas: es una forma de razonar cuando no tenemos toda la información.

### Dos grandes ramas
- **Estadística descriptiva:** resume lo que hay en los datos con tablas, gráficas y medidas (promedio, dispersión, correlación). Describe, no generaliza.
- **Estadística inferencial:** usa una **muestra** para sacar conclusiones sobre una **población**, y cuantifica qué tan seguros podemos estar (intervalos de confianza, pruebas de hipótesis). Su base es la **teoría de la probabilidad**.

| | Descriptiva | Inferencial |
|---|---|---|
| Pregunta | ¿Qué muestran estos datos? | ¿Qué podemos decir de la población? |
| Herramientas | Tablas, gráficas, medidas resumen | Probabilidad, muestreo, estimación, pruebas |
| Ejemplo | La tasa de desempleo en la muestra de la GEIH fue 10,2% | Con 95% de confianza, la tasa nacional está entre 9,9% y 10,5% |

### Dónde se usa
- **Estado:** el DANE estima desempleo, pobreza, inflación y población con encuestas por muestreo.
- **Salud:** los ensayos clínicos deciden si un medicamento funciona.
- **Empresas:** control de calidad, investigación de mercados, pruebas A/B en plataformas digitales.
- **Ciencia:** toda afirmación empírica se respalda con un análisis estadístico.

### El ciclo de una investigación estadística
1. Formular la **pregunta**.
2. Diseñar cómo obtener los **datos** (experimento, encuesta, registros).
3. **Explorar** y describir.
4. **Modelar** e inferir.
5. **Comunicar** resultados con su incertidumbre.

> **Idea clave:** un número sin su margen de error es una opinión con decimales. La estadística existe para decir cuánto podemos confiar en lo que vemos.
"""),
    L(1, 2, "1.2 Población, muestra, parámetro y estadístico", "lectura", r"""
### Población y muestra
- **Población:** el conjunto completo de elementos sobre los que queremos concluir (todos los hogares de Colombia, todas las piezas producidas en un turno).
- **Muestra:** el subconjunto que realmente observamos.
- **Unidad de observación:** cada elemento (una persona, un hogar, una empresa).
- **Marco muestral:** la lista de donde se seleccionan las unidades (el censo de viviendas, la base de clientes).

### Parámetro y estadístico
- **Parámetro:** un número que describe a la población. Es fijo pero casi siempre **desconocido**. Se escribe con letras griegas: $\mu$ (media), $\sigma$ (desviación estándar), $p$ o $\pi$ (proporción).
- **Estadístico:** un número calculado con la muestra. **Cambia de una muestra a otra**. Se escribe con letras latinas o con "gorro": $\bar{x}$, $s$, $\hat{p}$.

| Concepto | Población (parámetro) | Muestra (estadístico) |
|---|---|---|
| Media | $\mu$ | $\bar{x}$ |
| Desviación estándar | $\sigma$ | $s$ |
| Proporción | $p$ | $\hat{p}$ |
| Tamaño | $N$ | $n$ |

### Censo frente a muestra
Un **censo** observa a toda la población. Parece mejor, pero es costoso, lento y no está libre de errores (omisión, mala respuesta). Una **muestra bien diseñada** puede ser más precisa que un censo mal hecho, porque permite invertir en mejores encuestadores y supervisión. Por eso el DANE hace un Censo cada década y encuestas cada mes.

### El problema central de la inferencia
Si tomamos otra muestra, $\bar{x}$ cambia. La pregunta "¿cuánto cambiaría?" es la pregunta por la **variabilidad muestral**, que se responde en los Módulos 9 y 10.
"""),
    L(1, 3, "1.3 Tipos de variables y escalas de medición", "lectura", r"""
### Variables cualitativas y cuantitativas
- **Cualitativas (categóricas):** clasifican en categorías. Sexo, estrato, departamento, satisfacción.
- **Cuantitativas (numéricas):** miden cantidades.
  - **Discretas:** valores contables (número de hijos, de reclamos).
  - **Continuas:** cualquier valor en un intervalo (peso, ingreso, tiempo).

### Las cuatro escalas de medición (Stevens, 1946)
| Escala | Qué permite | Ejemplo | Medidas válidas |
|---|---|---|---|
| **Nominal** | Clasificar | Departamento, color | Moda, frecuencias |
| **Ordinal** | Ordenar | Estrato, nivel educativo, escala Likert | + Mediana, percentiles |
| **Intervalo** | Restar (cero arbitrario) | Temperatura en °C, año | + Media, desviación |
| **Razón** | Dividir (cero absoluto) | Ingreso, peso, edad | + Cocientes, coeficiente de variación |

### Por qué importa
- Promediar códigos nominales no tiene sentido: el "promedio de departamento" 8,3 no significa nada.
- En una escala ordinal la distancia entre categorías no es constante: pasar de estrato 1 a 2 no equivale a pasar de 5 a 6.
- Con temperatura en °C no se puede decir que 30 °C es "el doble de caliente" que 15 °C, porque el cero es arbitrario.

### Variables y datos en la práctica
Una **base de datos** ordenada tiene una fila por unidad y una columna por variable (formato *tidy*, Wickham, 2014). La mitad del trabajo estadístico real es llevar los datos a ese formato y verificar que cada variable tenga el tipo correcto.
"""),
    L(1, 4, "1.4 Fuentes de datos, diseño del estudio y ética", "lectura", r"""
### Fuentes de datos
- **Primarias:** las recoge el investigador (encuesta propia, experimento).
- **Secundarias:** ya existen (DANE, Banco de la República, registros administrativos como el SISBÉN o el RIPS en salud).

### Estudios observacionales y experimentos
- En un **estudio observacional** se mide sin intervenir. Permite describir y encontrar asociaciones, pero las conclusiones causales son frágiles por los **factores de confusión**.
- En un **experimento** el investigador asigna el tratamiento, idealmente **al azar**. La aleatorización equilibra en promedio todas las características, observadas y no observadas, entre los grupos. Es el estándar para afirmar causalidad.

### Principios del diseño de experimentos (Fisher, 1935)
1. **Control:** comparar con un grupo de referencia.
2. **Aleatorización:** asignar al azar.
3. **Replicación:** suficientes unidades para separar el efecto del ruido.
4. **Bloqueo:** agrupar unidades parecidas para reducir la variabilidad.

### Sesgos frecuentes
| Sesgo | Qué ocurre | Ejemplo |
|---|---|---|
| De selección | La muestra no representa la población | Encuesta solo por internet |
| De no respuesta | Quienes no responden son distintos | Los hogares de ingresos altos rechazan la entrevista |
| De respuesta | Las personas no dicen la verdad | Subdeclaración de ingresos o de consumo de alcohol |
| De supervivencia | Solo se observa a los que "sobrevivieron" | Estudiar solo empresas que siguen abiertas |

### Ética y protección de datos
En Colombia, la Ley 1581 de 2012 regula el tratamiento de datos personales: consentimiento informado, finalidad definida y anonimización. Publicar microdatos exige impedir la reidentificación de las personas.
"""),
    L(1, 5, "1.5 Práctica: conocer una base de datos", "practica", SETUP + r"""
### Enunciado
La base `wage1` contiene 526 trabajadores (Current Population Survey de EE. UU., 1976) con salario por hora (`wage`, dólares), años de educación (`educ`), experiencia (`exper`), sexo (`female` = 1 si es mujer) y estado civil (`married`).
1. ¿Cuántas filas (unidades) y columnas (variables) tiene?
2. Clasifica `wage`, `educ`, `female` y `numdep` (número de dependientes) por tipo de variable.
3. ¿Qué proporción de la muestra son mujeres? ¿Y casados?
4. ¿Cuál es el salario promedio de la muestra? ¿Es un parámetro o un estadístico?

```python
import wooldridge as woo

df = woo.data("wage1")
print("Filas y columnas:", df.shape)
print(df[["wage", "educ", "female", "numdep"]].head())
print(df[["wage", "educ", "female", "numdep"]].dtypes)

print("Proporción de mujeres:", round(df["female"].mean(), 4))
print("Proporción de casados:", round(df["married"].mean(), 4))
print("Salario promedio:", round(df["wage"].mean(), 4))
print("Valores distintos de numdep:", sorted(df["numdep"].unique()))
```

**Interpretación:** `wage` es cuantitativa continua (escala de razón), `educ` y `numdep` son cuantitativas discretas y `female` es cualitativa nominal codificada como 0/1. El promedio de una variable 0/1 es la **proporción** de unos: casi la mitad de la muestra son mujeres. El salario promedio es un **estadístico**: describe a estos 526 trabajadores; si sacáramos otra muestra cambiaría.
"""),
    quiz(1, 6, "Quiz Módulo 1", [
        Q("El promedio de ingreso de los 5.000 hogares encuestados es un:", ["Parámetro", "Estadístico", "Censo", "Marco muestral"], 1, ""),
        Q("El estrato socioeconómico se mide en escala:", ["Nominal", "Ordinal", "De intervalo", "De razón"], 1, ""),
        Q("¿Cuál variable es cuantitativa continua?", ["Número de hijos", "Departamento de nacimiento", "Peso al nacer", "Nivel de satisfacción (1 a 5)"], 2, ""),
        Q("La principal ventaja de asignar el tratamiento al azar es que:",
          ["Reduce el tamaño de muestra", "Equilibra los factores de confusión entre grupos", "Elimina el error de medición", "Evita usar estadística"], 1, ""),
        Q("Una encuesta de opinión hecha solo por redes sociales sufre sobre todo de sesgo de:", ["Respuesta", "Selección", "Supervivencia", "Medición"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2. ORGANIZACIÓN Y PRESENTACIÓN DE DATOS
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2 (Básico): Tablas de Frecuencia y Gráficas", [
    L(2, 1, "2.1 Tablas de frecuencia para datos cualitativos", "lectura", r"""
### Frecuencias
Para una variable cualitativa con categorías $c_1, \dots, c_k$:
- **Frecuencia absoluta** $f_i$: cuántas unidades están en la categoría $i$. Se cumple $\sum f_i = n$.
- **Frecuencia relativa** $h_i = f_i/n$: proporción. Se cumple $\sum h_i = 1$.
- **Porcentaje:** $100 \cdot h_i$.
- **Frecuencia acumulada** $F_i$: solo tiene sentido si las categorías tienen **orden** (escala ordinal).

### Ejemplo: nivel educativo de 200 jefes de hogar
| Nivel | $f_i$ | $h_i$ | $F_i$ | $H_i$ |
|---|---|---|---|---|
| Ninguno | 14 | 0,07 | 14 | 0,07 |
| Primaria | 52 | 0,26 | 66 | 0,33 |
| Secundaria | 78 | 0,39 | 144 | 0,72 |
| Técnica/tecnológica | 30 | 0,15 | 174 | 0,87 |
| Universitaria | 26 | 0,13 | 200 | 1,00 |

Lectura: el 72% de los jefes de hogar tiene como máximo secundaria.

### Tablas de doble entrada
Cruzan dos variables cualitativas (por ejemplo, nivel educativo por sexo). Se estudian a fondo en el Módulo 5. Ojo con los porcentajes: **por fila**, **por columna** o **sobre el total** responden preguntas distintas.

### Buenas prácticas
- Ordenar las categorías nominales de mayor a menor frecuencia; las ordinales, en su orden natural.
- Reportar siempre el total $n$ y la fuente.
- Agrupar categorías muy pequeñas en "Otros" solo si no se pierde información relevante.
"""),
    L(2, 2, "2.2 Distribuciones de frecuencia para datos cuantitativos", "lectura", r"""
### Datos discretos con pocos valores
Se tabulan valor por valor, igual que una variable cualitativa ordenada (número de hijos: 0, 1, 2, 3, 4+).

### Datos continuos: agrupar en clases
1. **Rango:** $R = x_{\max} - x_{\min}$.
2. **Número de clases** $k$. La **regla de Sturges** (1926) sugiere
$$k \approx 1 + 3{,}322 \log_{10} n$$
Con $n = 200$, $k \approx 1 + 3{,}322 \times 2{,}301 = 8{,}6 \Rightarrow 9$ clases. Es una guía, no una ley; para muestras grandes o asimétricas se prefiere la regla de **Freedman-Diaconis**: ancho $= 2\,\mathrm{RIC}/n^{1/3}$.
3. **Amplitud:** $a = R/k$, redondeada hacia arriba a un valor cómodo.
4. **Límites** de clase sin traslapes: $[L_i, L_{i+1})$, cerrados a la izquierda.
5. **Marca de clase:** el punto medio $m_i = (L_i + L_{i+1})/2$, que representa a la clase en los cálculos con datos agrupados.

### Ejemplo: ingreso laboral mensual (millones de pesos), $n = 50$
| Clase | $m_i$ | $f_i$ | $h_i$ | $H_i$ |
|---|---|---|---|---|
| [0,5; 1,5) | 1,0 | 16 | 0,32 | 0,32 |
| [1,5; 2,5) | 2,0 | 18 | 0,36 | 0,68 |
| [2,5; 3,5) | 3,0 | 8 | 0,16 | 0,84 |
| [3,5; 4,5) | 4,0 | 5 | 0,10 | 0,94 |
| [4,5; 5,5) | 5,0 | 3 | 0,06 | 1,00 |

### Qué se gana y qué se pierde
Agrupar facilita ver la **forma** de la distribución, pero se pierde el valor exacto de cada dato. Las medidas calculadas con datos agrupados son **aproximaciones**.
"""),
    L(2, 3, "2.3 Gráficas para una variable", "lectura", r"""
### Variables cualitativas
- **Diagrama de barras:** la altura de cada barra es la frecuencia. Las barras van **separadas** porque las categorías no son contiguas. Es la mejor opción casi siempre.
- **Diagrama circular (pastel):** solo cuando hay pocas categorías (2 a 4) y se quiere mostrar partes de un todo. El ojo humano compara mal los ángulos (Cleveland y McGill, 1984).

### Variables cuantitativas
- **Histograma:** barras **contiguas**; el área de cada barra es proporcional a la frecuencia de la clase. La forma depende del número de clases: con muy pocas se oculta la estructura; con demasiadas aparece ruido.
- **Polígono de frecuencias y densidad suavizada (KDE):** una curva que une las marcas de clase o una versión suavizada del histograma.
- **Ojiva:** gráfica de la frecuencia acumulada; permite leer percentiles.
- **Diagrama de tallo y hojas:** muestra la forma y conserva los datos originales (útil con $n$ pequeño).
- **Diagrama de caja (boxplot):** resume mediana, cuartiles y atípicos (Módulo 4).

### Formas de una distribución
| Forma | Descripción | Ejemplo |
|---|---|---|
| Simétrica | Las dos colas son parecidas | Estatura de adultos |
| Asimétrica a la derecha (positiva) | Cola larga hacia valores altos | Ingresos, tiempos de espera |
| Asimétrica a la izquierda (negativa) | Cola larga hacia valores bajos | Edad de muerte en países desarrollados |
| Bimodal | Dos picos | Mezcla de dos grupos (estatura de hombres y mujeres juntos) |

> Una distribución bimodal casi siempre avisa que hay **dos poblaciones mezcladas**. Antes de promediar, sepáralas.
"""),
    L(2, 4, "2.4 Gráficas honestas y engañosas", "lectura", r"""
### Principios de una buena gráfica (Tufte, 1983)
- Mostrar los datos, no la decoración: maximizar la proporción de "tinta de datos".
- Rotular ejes con **variable y unidad**, y citar la **fuente**.
- Una gráfica, un mensaje.

### Cómo se engaña con gráficas
| Truco | Efecto | Cómo detectarlo |
|---|---|---|
| Eje vertical que no empieza en cero (en barras) | Exagera diferencias pequeñas | Mirar el origen del eje |
| Escalas distintas en gráficas que se comparan | Fabrica contrastes | Revisar las escalas |
| Pictogramas en 3D | El área crece con el cuadrado de la altura | Preferir barras planas |
| Recortar el periodo | Inventa o esconde tendencias | Pedir la serie completa |
| Valores absolutos en lugar de tasas | Los lugares más poblados "siempre" tienen más casos | Exigir tasas por 100.000 habitantes |

### El eje en cero
En un **diagrama de barras** la longitud codifica la cantidad, así que el eje **debe** empezar en cero. En una **gráfica de líneas** de una serie de tiempo no es obligatorio: lo que importa es la variación.

### Ejemplo
Si la tasa de desempleo pasa de 10,1% a 10,4% y el eje va de 10,0 a 10,5, la segunda barra parece **cuatro veces** más alta que la primera ($0{,}4/0{,}1$), cuando la diferencia real es de 3% relativo.

> **Regla práctica:** antes de creer una gráfica, pregúntate qué vería si el eje empezara en cero y si el periodo fuera más largo.
"""),
    L(2, 5, "2.5 Práctica: tablas de frecuencia e histogramas", "practica", SETUP + r"""
### Enunciado
Con la base `bwght` (1.388 nacimientos en EE. UU., 1988), la variable `bwght` es el peso al nacer en onzas (1 onza = 28,35 g) y `cigs` el número de cigarrillos diarios de la madre durante el embarazo.
1. Convierte el peso a gramos. ¿Cuántas clases sugiere la regla de Sturges?
2. Construye la tabla de frecuencias con clases de 500 g desde 0 hasta 5.500 g.
3. ¿Qué porcentaje de bebés nació con bajo peso (menos de 2.500 g)?
4. ¿Qué porcentaje de madres fumó durante el embarazo (`cigs` > 0)?

```python
import numpy as np
import pandas as pd
import wooldridge as woo
import matplotlib.pyplot as plt

df = woo.data("bwght")
df["gramos"] = df["bwght"] * 28.35
n = len(df)
k = 1 + 3.322 * np.log10(n)
print("n =", n, "| Sturges sugiere k ≈", round(k, 2))

clases = pd.cut(df["gramos"], bins=np.arange(0, 6000, 500), right=False)
tabla = clases.value_counts(sort=False).to_frame("f")
tabla["h"] = (tabla["f"] / n).round(4)
tabla["F"] = tabla["f"].cumsum()
tabla["H"] = (tabla["F"] / n).round(4)
print(tabla[tabla["f"] > 0])

print("% con bajo peso (< 2.500 g):", round(100 * (df["gramos"] < 2500).mean(), 2))
print("% de madres fumadoras:", round(100 * (df["cigs"] > 0).mean(), 2))

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].hist(df["gramos"], bins=np.arange(0, 6000, 500), edgecolor="white")
ax[0].set_title("Clases de 500 g"); ax[0].set_xlabel("Peso al nacer (g)")
ax[1].hist(df["gramos"], bins=60, edgecolor="white", color="tab:orange")
ax[1].set_title("60 clases: más detalle y más ruido"); ax[1].set_xlabel("Peso al nacer (g)")
plt.show()
```

**Interpretación:** la distribución del peso al nacer es aproximadamente simétrica, con una cola izquierda algo más larga (bebés prematuros). Comparar los dos histogramas muestra que el número de clases cambia la impresión visual: no existe un histograma "verdadero". Los porcentajes de bajo peso y de madres fumadoras se retoman en los Módulos 5 y 12 para estudiar si fumar se asocia con menor peso al nacer.
"""),
    quiz(2, 6, "Quiz Módulo 2", [
        Q("En un histograma las barras van juntas porque:", ["Es más estético", "La variable es continua y las clases son contiguas", "La variable es nominal", "Así lo exige Sturges"], 1, ""),
        Q("Con n = 1.000, la regla de Sturges sugiere aproximadamente:", ["5 clases", "10 clases", "32 clases", "100 clases"], 1, "1 + 3,322·3 ≈ 11, es decir, unas 10 u 11 clases."),
        Q("La distribución del ingreso de los hogares suele ser:", ["Simétrica", "Asimétrica a la derecha", "Asimétrica a la izquierda", "Uniforme"], 1, ""),
        Q("En un diagrama de barras, el eje vertical:", ["Puede empezar en cualquier valor", "Debe empezar en cero", "Debe ser logarítmico", "Debe ir de 0 a 100"], 1, ""),
        Q("La frecuencia acumulada tiene sentido para variables:", ["Solo nominales", "Ordinales o cuantitativas", "Solo binarias", "Ninguna"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3. TENDENCIA CENTRAL Y POSICIÓN
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3 (Básico): Medidas de Tendencia Central y de Posición", [
    L(3, 1, "3.1 Media, mediana y moda", "lectura", r"""
### Media aritmética
$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i \qquad\qquad \mu = \frac{1}{N}\sum_{i=1}^{N} x_i$$
Es el **centro de gravedad** de los datos: las desviaciones respecto a la media suman cero, $\sum (x_i - \bar{x}) = 0$. Usa toda la información, pero es **sensible a valores extremos**.

### Mediana
El valor que deja **50% de los datos a cada lado**. Se ordenan los datos y:
- si $n$ es impar, es el dato en la posición $(n+1)/2$;
- si $n$ es par, es el promedio de los datos en las posiciones $n/2$ y $n/2 + 1$.

Es **robusta**: un dato extremo no la mueve.

### Moda
El valor (o la categoría) más frecuente. Es la única medida de centro válida para variables **nominales**. Puede no existir o haber varias.

### Ejemplo: salarios de 7 empleados (millones)
$1{,}4;\ 1{,}4;\ 1{,}6;\ 1{,}8;\ 2{,}0;\ 2{,}3;\ 15{,}0$
- Media: $25{,}5/7 = 3{,}64$
- Mediana: $1{,}8$ (cuarto dato)
- Moda: $1{,}4$

La media dice que el salario "típico" es 3,64 millones, pero **6 de 7 empleados ganan menos de 2,3**. El gerente (15 millones) arrastra la media.

### Relación con la forma
| Forma | Orden típico |
|---|---|
| Simétrica | media ≈ mediana ≈ moda |
| Asimétrica a la derecha | moda < mediana < media |
| Asimétrica a la izquierda | media < mediana < moda |

> Por eso el DANE y la mayoría de estudios de ingreso reportan la **mediana**: con distribuciones asimétricas describe mejor al hogar típico.
"""),
    L(3, 2, "3.2 Otras medias: ponderada, geométrica, armónica y recortada", "lectura", r"""
### Media ponderada
Cuando los datos tienen distinta importancia $w_i$:
$$\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$$
*Ejemplos:* el promedio de notas ponderado por créditos; el IPC, que pondera la variación de precios de cada bien por su peso en la canasta; los **factores de expansión** de las encuestas (Módulo 15).

### Media con datos agrupados
Con marcas de clase $m_i$ y frecuencias $f_i$: $\bar{x} \approx \sum f_i m_i / n$.

### Media geométrica
Para tasas de crecimiento que se **componen**:
$$G = \left(\prod_{i=1}^{n} (1 + r_i)\right)^{1/n} - 1$$
*Ejemplo:* una inversión rinde +50% un año y −50% el siguiente. La media aritmética es 0%, pero 100 → 150 → 75: se perdió dinero. La media geométrica es $\sqrt{1{,}5 \times 0{,}5} - 1 = -13{,}4\%$ anual, que sí reproduce el resultado.

### Media armónica
Para promediar **razones** cuando lo fijo es el numerador (velocidades sobre una misma distancia):
$$H = \frac{n}{\sum 1/x_i}$$
Ir a 60 km/h y volver a 40 km/h da una velocidad media de $2/(1/60 + 1/40) = 48$ km/h, no 50.

### Media recortada (truncada)
Se elimina un porcentaje de datos en cada extremo (por ejemplo, 10%) y se promedia el resto. Combina la eficiencia de la media con la robustez de la mediana. Los bancos centrales usan medidas parecidas de **inflación básica**.

Para datos positivos se cumple siempre $H \le G \le \bar{x}$.
"""),
    L(3, 3, "3.3 Cuartiles, percentiles y medidas de posición", "lectura", r"""
### Cuantiles
Un **cuantil** de orden $q$ es un valor que deja una fracción $q$ de los datos por debajo.
- **Cuartiles:** $Q_1$ (25%), $Q_2$ = mediana (50%), $Q_3$ (75%).
- **Deciles:** $D_1, \dots, D_9$.
- **Percentiles:** $P_1, \dots, P_{99}$.

### Cómo se calculan
Hay varias convenciones (Hyndman y Fan, 1996, describen nueve). Una sencilla: ordenar los datos y ubicar la posición
$$\text{pos} = (n-1)\,q + 1$$
interpolando entre los datos vecinos si la posición no es entera. Es la que usan por defecto Excel (`PERCENTIL.INC`), NumPy y pandas. Con muestras grandes todas las convenciones coinciden en la práctica.

*Ejemplo:* $n = 11$ datos ordenados. Para $Q_1$: $\text{pos} = 10 \times 0{,}25 + 1 = 3{,}5$, es decir, el promedio del tercer y cuarto dato.

### Rango percentil
Al revés: dado un valor, ¿qué porcentaje de los datos está por debajo? Un estudiante en el percentil 85 de la prueba Saber 11 superó al 85% de los evaluados.

### Puntaje z: posición relativa
$$z_i = \frac{x_i - \bar{x}}{s}$$
Dice a cuántas desviaciones estándar está un dato de la media. Permite comparar datos medidos en escalas distintas: un $z = 2$ en matemáticas es mejor posición relativa que un $z = 1{,}2$ en lectura.

### El resumen de cinco números (Tukey, 1977)
$$\{\min,\ Q_1,\ \text{mediana},\ Q_3,\ \max\}$$
Describe centro, dispersión y forma en cinco valores, y es la base del diagrama de caja del Módulo 4.
"""),
    L(3, 4, "3.4 Elegir la medida adecuada", "lectura", r"""
### Criterios
| Situación | Medida recomendada | Razón |
|---|---|---|
| Variable nominal | Moda | Es la única válida |
| Variable ordinal | Mediana | Respeta el orden sin suponer distancias |
| Cuantitativa simétrica sin atípicos | Media | Usa toda la información y es eficiente |
| Cuantitativa asimétrica o con atípicos | Mediana (o media recortada) | Robusta |
| Tasas de crecimiento compuestas | Media geométrica | Reproduce el crecimiento acumulado |
| Datos con distinto peso | Media ponderada | Respeta la importancia de cada dato |

### Robustez y punto de ruptura
El **punto de ruptura** es la fracción de datos que hay que contaminar para llevar la medida a cualquier valor. Para la media es $1/n$ (basta un dato); para la mediana es 50%.

### La paradoja de Simpson aparece también aquí
El promedio global puede moverse en dirección contraria a los promedios de cada grupo si cambia la composición. *Ejemplo:* el salario medio de un país puede bajar aunque suba en todos los sectores, si muchos trabajadores pasan a sectores de menor salario. Siempre pregunta: **¿cambió la composición?**

### Reportar con honestidad
Reporta la medida junto con:
- el tamaño de la muestra $n$,
- una medida de dispersión (Módulo 4),
- y, si se generaliza a la población, un intervalo de confianza (Módulo 10).

> "El ingreso promedio subió 8%" puede ser cierto y engañoso a la vez si solo subió el de los más ricos. Mira la mediana y los percentiles.
"""),
    L(3, 5, "3.5 Práctica: salarios de directivos", "practica", SETUP + r"""
### Enunciado
La base `ceosal1` tiene el salario anual de 209 directores ejecutivos (`salary`, miles de dólares de 1990) y la rentabilidad sobre el patrimonio de su empresa (`roe`, %).
1. Calcula la media, la mediana y la media recortada al 10% del salario. ¿Por qué difieren tanto?
2. Calcula los cuartiles y los percentiles 10 y 90.
3. ¿Qué puntaje z tiene el director mejor pagado?
4. Calcula la media geométrica del factor $(1 + \text{roe}/100)$ y compárala con la media aritmética.

```python
import numpy as np
import wooldridge as woo
from scipy import stats

df = woo.data("ceosal1")
s = df["salary"]
print("Media:", round(s.mean(), 2))
print("Mediana:", s.median())
print("Media recortada 10%:", round(stats.trim_mean(s, 0.10), 2))
print("Valores que más se repiten:", len(s.mode()), "empatados (no hay una moda útil)")

print("Cuartiles:", s.quantile([0.25, 0.5, 0.75]).tolist())
print("P10 y P90:", s.quantile([0.10, 0.90]).round(1).tolist())

z_max = (s.max() - s.mean()) / s.std()
print("Salario máximo:", s.max(), "| z =", round(z_max, 2))

factor = 1 + df["roe"] / 100
print("Media aritmética del factor:", round(factor.mean(), 4))
print("Media geométrica del factor:", round(stats.gmean(factor), 4))
```

**Interpretación:** la media supera ampliamente a la mediana porque unos pocos directores tienen salarios enormes (el máximo está a casi 10 desviaciones estándar de la media): la distribución es muy **asimétrica a la derecha**. Para describir al director "típico", la mediana o la media recortada son más representativas. La media geométrica del factor de rentabilidad es menor que la aritmética, como siempre ocurre con datos positivos que varían.
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("En una distribución asimétrica a la derecha normalmente:", ["media < mediana", "media = mediana", "media > mediana", "No se puede saber"], 2, ""),
        Q("Una inversión rinde +20% y luego −20%. El rendimiento promedio que reproduce el resultado es:", ["0%", "−2,0% anual", "+2% anual", "−20%"], 1,
          "√(1,2·0,8) − 1 = √0,96 − 1 ≈ −2,0%."),
        Q("La medida de tendencia central adecuada para el departamento de residencia es:", ["Media", "Mediana", "Moda", "Media geométrica"], 2, ""),
        Q("Un estudiante con z = −1,5 en un examen está:", ["1,5 puntos por debajo de la media", "1,5 desviaciones estándar por debajo de la media", "En el percentil 15", "Por encima de la mediana"], 1, ""),
        Q("El punto de ruptura de la mediana es:", ["1/n", "10%", "50%", "100%"], 2, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4. DISPERSIÓN Y FORMA
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4 (Básico): Medidas de Dispersión y de Forma", [
    L(4, 1, "4.1 Rango, varianza y desviación estándar", "lectura", r"""
### Por qué medir la dispersión
Dos cursos con promedio 3,5 pueden ser muy distintos: en uno todos sacan entre 3,3 y 3,7; en el otro la mitad pierde y la otra mitad saca 5,0. El centro no basta.

### Rango
$R = x_{\max} - x_{\min}$. Fácil, pero depende solo de dos datos y crece con $n$.

### Varianza y desviación estándar
$$\sigma^2 = \frac{1}{N}\sum_{i=1}^{N}(x_i - \mu)^2 \qquad\qquad s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})^2$$
La **desviación estándar** $s = \sqrt{s^2}$ está en las mismas unidades que los datos: es, a grandes rasgos, la distancia típica de un dato a la media.

### ¿Por qué $n - 1$?
Las desviaciones $x_i - \bar{x}$ suman cero, así que solo $n-1$ de ellas son libres: hay $n-1$ **grados de libertad**. Además, como $\bar{x}$ es el valor que minimiza $\sum (x_i - c)^2$, las desviaciones respecto a $\bar{x}$ son en promedio más pequeñas que respecto a $\mu$. Dividir por $n-1$ (corrección de Bessel) compensa ese sesgo y hace que $E(s^2) = \sigma^2$.

### Ejemplo
Datos: 4, 6, 7, 9, 14. Media = 8.
| $x_i$ | $x_i - \bar{x}$ | $(x_i - \bar{x})^2$ |
|---|---|---|
| 4 | −4 | 16 |
| 6 | −2 | 4 |
| 7 | −1 | 1 |
| 9 | 1 | 1 |
| 14 | 6 | 36 |
| **Suma** | **0** | **58** |

$s^2 = 58/4 = 14{,}5$ y $s = 3{,}81$.

### Fórmula de cálculo
$$s^2 = \frac{\sum x_i^2 - n\bar{x}^2}{n-1}$$
Es cómoda a mano, pero numéricamente inestable con números grandes; el software usa algoritmos que evitan ese problema.
"""),
    L(4, 2, "4.2 Coeficiente de variación, RIC y desviación absoluta", "lectura", r"""
### Coeficiente de variación
$$CV = \frac{s}{\bar{x}} \times 100\%$$
Mide la dispersión **relativa** y no tiene unidades: permite comparar variables en escalas distintas. Solo tiene sentido en escala de **razón** con media positiva.

*Ejemplo:* el peso de los bebés tiene $s = 570$ g y $\bar{x} = 3.380$ g ($CV = 17\%$); el de los adultos, $s = 12$ kg y $\bar{x} = 70$ kg ($CV = 17\%$). En términos relativos varían igual.

El DANE usa el CV de las **estimaciones** como indicador de calidad: con CV hasta 7% la cifra es precisa; entre 7% y 15%, aceptable; entre 15% y 20%, regular, y por encima de 20% se publica solo como referencia, con advertencia de baja precisión.

### Rango intercuartílico
$$\mathrm{RIC} = Q_3 - Q_1$$
Contiene el 50% central de los datos y es **robusto** a los atípicos. Es la medida de dispersión natural cuando se reporta la mediana.

### Desviación absoluta mediana (MAD)
$$\mathrm{MAD} = \text{mediana}\left(|x_i - \text{mediana}(x)|\right)$$
Muy robusta. Para datos normales, $1{,}4826 \times \mathrm{MAD}$ estima $\sigma$.

### Qué medida usar
| Centro | Dispersión que la acompaña |
|---|---|
| Media | Desviación estándar |
| Mediana | RIC o MAD |
| Comparar variables con distinta escala | Coeficiente de variación |
"""),
    L(4, 3, "4.3 Regla empírica, Chebyshev y datos atípicos", "lectura", r"""
### Regla empírica (para distribuciones con forma de campana)
- Cerca de **68%** de los datos está a menos de 1 desviación estándar de la media.
- Cerca de **95%** está a menos de 2.
- Casi **99,7%** está a menos de 3.

### Desigualdad de Chebyshev (para cualquier distribución)
Para todo $k > 1$, al menos una fracción
$$1 - \frac{1}{k^2}$$
de los datos está a menos de $k$ desviaciones estándar de la media. Con $k = 2$: al menos 75%; con $k = 3$: al menos 88,9%. Es una garantía mínima, válida sin importar la forma.

### Diagrama de caja y bigotes
- La caja va de $Q_1$ a $Q_3$; una línea marca la mediana.
- Las **vallas** se ubican en $Q_1 - 1{,}5\,\mathrm{RIC}$ y $Q_3 + 1{,}5\,\mathrm{RIC}$.
- Los bigotes llegan hasta el dato más extremo dentro de las vallas.
- Los datos fuera de las vallas se marcan como **posibles atípicos**.

Para datos normales, solo cerca del 0,7% de las observaciones cae fuera de las vallas.

### ¿Qué hacer con un atípico?
1. **Verificar** si es un error de digitación o de medición (un peso al nacer de 30.000 g).
2. Si es un error, corregirlo o eliminarlo **documentando** la decisión.
3. Si es real, **conservarlo**: puede ser la observación más importante (el fraude, la falla, el cliente de alto valor). Usar métodos robustos o reportar resultados con y sin él.

> Borrar atípicos porque "dañan el modelo" es una forma de manipular los resultados.
"""),
    L(4, 4, "4.4 Asimetría y curtosis", "lectura", r"""
### Momentos
El momento central de orden $r$ es $m_r = \frac{1}{n}\sum (x_i - \bar{x})^r$. La varianza usa $r = 2$; la forma se describe con $r = 3$ y $r = 4$.

### Coeficiente de asimetría
$$g_1 = \frac{m_3}{m_2^{3/2}}$$
- $g_1 \approx 0$: simétrica.
- $g_1 > 0$: cola larga a la derecha (ingresos, tiempos de espera).
- $g_1 < 0$: cola larga a la izquierda.

Una alternativa sencilla es el coeficiente de Pearson: $3(\bar{x} - \text{mediana})/s$.

### Curtosis
$$g_2 = \frac{m_4}{m_2^{2}} - 3$$
Se le resta 3 para que la normal tenga **curtosis en exceso** igual a cero.
- $g_2 > 0$ (**leptocúrtica**): colas pesadas, más valores extremos que la normal. Típico de rendimientos financieros.
- $g_2 < 0$ (**platicúrtica**): colas livianas, como la distribución uniforme ($g_2 = -1{,}2$).

La curtosis mide sobre todo el **peso de las colas**, no qué tan "puntiaguda" es la distribución (Westfall, 2014).

### Para qué sirven
- Detectar que una variable está lejos de la normalidad antes de aplicar métodos que la suponen.
- Decidir transformaciones: con asimetría positiva fuerte, el **logaritmo** suele producir una distribución más simétrica.
- La prueba de **Jarque-Bera** combina ambas para contrastar normalidad: $JB = \frac{n}{6}\left(g_1^2 + \frac{g_2^2}{4}\right)$, que se compara con una $\chi^2_2$.
"""),
    L(4, 5, "4.5 Práctica: dispersión, atípicos y forma", "practica", SETUP + r"""
### Enunciado
Con `bwght` (peso al nacer en gramos) y `ceosal1` (salario de directivos):
1. Calcula la desviación estándar, el CV y el RIC del peso al nacer.
2. Verifica la regla empírica: ¿qué porcentaje de pesos está a menos de 1 y de 2 desviaciones estándar de la media?
3. ¿Cuántos atípicos marca la regla de 1,5 RIC en el peso al nacer?
4. Calcula la asimetría y la curtosis en exceso del salario de los directivos, antes y después de tomar logaritmos.

```python
import numpy as np
import wooldridge as woo
from scipy import stats
import matplotlib.pyplot as plt

g = woo.data("bwght")["bwght"] * 28.35
m, s = g.mean(), g.std()
q1, q3 = g.quantile([0.25, 0.75])
ric = q3 - q1
print("Media:", round(m, 1), "| DE:", round(s, 1), "| CV %:", round(100 * s / m, 2), "| RIC:", round(ric, 1))

print("% a menos de 1 DE:", round(100 * (abs(g - m) < s).mean(), 2))
print("% a menos de 2 DE:", round(100 * (abs(g - m) < 2 * s).mean(), 2))

lo, hi = q1 - 1.5 * ric, q3 + 1.5 * ric
print("Vallas:", round(lo, 1), round(hi, 1), "| atípicos:", int(((g < lo) | (g > hi)).sum()))

sal = woo.data("ceosal1")["salary"]
print("Salario: asimetría", round(stats.skew(sal), 3), "| curtosis", round(stats.kurtosis(sal), 3))
print("log(salario): asimetría", round(stats.skew(np.log(sal)), 3), "| curtosis", round(stats.kurtosis(np.log(sal)), 3))

fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
ax[0].boxplot(g, vert=False); ax[0].set_title("Peso al nacer (g)")
ax[1].hist(sal, bins=30, edgecolor="white"); ax[1].set_title("Salario: muy asimétrico")
ax[2].hist(np.log(sal), bins=30, edgecolor="white", color="tab:green"); ax[2].set_title("log(salario): casi simétrico")
plt.show()
```

**Interpretación:** el peso al nacer se ajusta razonablemente a la regla empírica, aunque la cola izquierda (bebés prematuros) genera más atípicos por debajo que por encima. El salario de los directivos tiene asimetría y curtosis enormes por unos pocos valores extremos; el logaritmo las reduce de forma drástica. Por eso en economía y en salud las variables de ingreso o de gasto suelen analizarse en logaritmos.
"""),
    quiz(4, 6, "Quiz Módulo 4", [
        Q("Por la desigualdad de Chebyshev, al menos qué porcentaje de cualquier conjunto de datos está a menos de 3 desviaciones estándar de la media:",
          ["68%", "75%", "88,9%", "99,7%"], 2, "1 − 1/9 = 0,889."),
        Q("Para comparar la variabilidad del ingreso en pesos y en dólares se usa:", ["La varianza", "El rango", "El coeficiente de variación", "La curtosis"], 2, ""),
        Q("En un diagrama de caja, un dato es posible atípico si:", ["Supera la media", "Está fuera de Q₁ − 1,5·RIC o de Q₃ + 1,5·RIC", "Supera 2 desviaciones estándar", "Es la moda"], 1, ""),
        Q("Se divide por n − 1 en la varianza muestral para que:", ["Sea más pequeña", "Sea un estimador insesgado de σ²", "Sea robusta", "Tenga las unidades de los datos"], 1, ""),
        Q("Una curtosis en exceso de 6 indica:", ["Colas más pesadas que la normal", "Distribución uniforme", "Asimetría negativa", "Datos sin atípicos"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 5. ANÁLISIS DESCRIPTIVO BIVARIADO
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5 (Básico): Relación entre Dos Variables", [
    L(5, 1, "5.1 Tablas de contingencia", "lectura", r"""
### Dos variables cualitativas
Una **tabla de contingencia** cruza las categorías de dos variables. Ejemplo con 1.000 personas:

| | Fuma | No fuma | Total |
|---|---|---|---|
| Hombre | 180 | 320 | 500 |
| Mujer | 90 | 410 | 500 |
| Total | 270 | 730 | 1.000 |

### Tres tipos de porcentajes
- **Sobre el total:** 18% de la muestra son hombres que fuman.
- **Por fila (condicionales al sexo):** fuma el 36% de los hombres y el 18% de las mujeres.
- **Por columna (condicionales al hábito):** el 66,7% de los fumadores son hombres.

La regla práctica: **se calculan los porcentajes en la dirección de la variable explicativa** y se comparan en la otra dirección. Si la pregunta es "¿fuman más los hombres?", se calculan porcentajes por fila (sexo).

### Distribuciones marginales y condicionales
- **Marginal:** la de una sola variable (los totales): 27% fuma.
- **Condicional:** la de una variable dentro de una categoría de la otra.

Si las distribuciones condicionales son **iguales** en todas las filas, las variables son **independientes** en la muestra. Aquí 36% frente a 18% sugiere asociación; el Módulo 13 enseña a probar si esa diferencia es estadísticamente significativa con la prueba $\chi^2$.

### Medidas de riesgo (salud pública)
- **Riesgo relativo:** $RR = 0{,}36/0{,}18 = 2$. Los hombres tienen el doble de probabilidad de fumar.
- **Razón de odds (OR):** $\frac{180/320}{90/410} = 2{,}56$. Es la medida natural en estudios de casos y controles y en regresión logística.
"""),
    L(5, 2, "5.2 Diagramas de dispersión y covarianza", "lectura", r"""
### Diagrama de dispersión
Para dos variables cuantitativas, cada unidad es un punto $(x_i, y_i)$. Se observa:
- **Dirección:** positiva (ambas suben) o negativa.
- **Forma:** lineal, curva, sin patrón.
- **Fuerza:** qué tan cerca están los puntos de un patrón.
- **Atípicos** y grupos.

La variable explicativa va en el eje horizontal y la respuesta en el vertical.

### Covarianza
$$s_{xy} = \frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y})$$
Divide el plano en cuatro cuadrantes con centro en $(\bar{x}, \bar{y})$:
- Los puntos en los cuadrantes I y III (ambas variables por encima o ambas por debajo de su media) aportan productos **positivos**.
- Los de los cuadrantes II y IV aportan productos **negativos**.

Si dominan los primeros, $s_{xy} > 0$: relación positiva.

### El problema de la covarianza
Depende de las **unidades**. La covarianza entre estatura y peso es 100 veces mayor si la estatura se mide en centímetros que en metros, sin que la relación cambie. Por eso se estandariza: así nace el coeficiente de correlación.
"""),
    L(5, 3, "5.3 Coeficientes de correlación", "lectura", r"""
### Correlación de Pearson
$$r = \frac{s_{xy}}{s_x s_y} = \frac{1}{n-1}\sum z_{x_i} z_{y_i}$$
Propiedades:
- $-1 \le r \le 1$ y no tiene unidades.
- $|r| = 1$ solo si todos los puntos están sobre una recta.
- No cambia si se cambian las unidades de $x$ o de $y$ (transformaciones lineales con pendiente positiva).
- Mide **solo asociación lineal**: $y = x^2$ con $x$ simétrico alrededor de cero da $r = 0$, aunque la relación es perfecta.
- Es **sensible a atípicos**: un solo punto puede crear o destruir una correlación.

### Guía orientativa de magnitud
| $|r|$ | Interpretación habitual |
|---|---|
| < 0,1 | Despreciable |
| 0,1 – 0,3 | Débil |
| 0,3 – 0,5 | Moderada |
| > 0,5 | Fuerte |

Esta escala (Cohen, 1988) depende del área: en física $r = 0{,}9$ puede ser decepcionante; en ciencias sociales $r = 0{,}3$ puede ser importante.

### Correlación de Spearman
Es la correlación de Pearson aplicada a los **rangos** de los datos. Mide asociación **monótona** (no necesariamente lineal), es robusta a atípicos y sirve para variables ordinales. La $\tau$ de Kendall es otra alternativa basada en pares concordantes y discordantes.

### El cuarteto de Anscombe (1973)
Cuatro conjuntos de datos con la misma media, varianza, correlación ($r = 0{,}816$) y recta de regresión, pero con patrones completamente distintos: lineal, curvo, con un atípico y con un punto de palanca. **Moraleja: grafica siempre antes de calcular.**
"""),
    L(5, 4, "5.4 Recta de mínimos cuadrados y correlación frente a causalidad", "lectura", r"""
### La recta que mejor se ajusta
Para describir cómo cambia $y$ con $x$, se busca la recta $\hat{y} = b_0 + b_1 x$ que minimiza la suma de los residuos al cuadrado $\sum (y_i - \hat{y}_i)^2$. La solución es
$$b_1 = r\,\frac{s_y}{s_x} = \frac{s_{xy}}{s_x^2} \qquad\qquad b_0 = \bar{y} - b_1 \bar{x}$$
- $b_1$: cambio promedio en $y$ por unidad adicional de $x$.
- La recta pasa siempre por $(\bar{x}, \bar{y})$.
- $R^2 = r^2$: proporción de la variabilidad de $y$ que la recta reproduce.

### Regresión a la media
Como $|r| < 1$, el valor predicho de $y$ está, en desviaciones estándar, **más cerca de su media** que $x$ de la suya. Galton (1886) lo observó con la estatura: hijos de padres muy altos tienden a ser altos, pero menos que sus padres. Muchos "efectos" de intervenciones aplicadas a los casos extremos son solo regresión a la media.

### Correlación no implica causalidad
Una asociación puede deberse a:
1. Que $x$ cause $y$.
2. **Causalidad inversa:** $y$ causa $x$.
3. Una **variable de confusión** que afecta a ambas (el calor aumenta las ventas de helado y los ahogamientos).
4. **Coincidencia**, sobre todo cuando se buscan muchas correlaciones (Módulo 16).

### Extrapolación
La recta describe la relación **en el rango observado** de $x$. Predecir fuera de ese rango supone que la relación sigue igual, algo que los datos no pueden garantizar.

El Módulo 14 retoma la regresión con inferencia: errores estándar, intervalos y pruebas.
"""),
    L(5, 5, "5.5 Práctica: asociación entre variables", "practica", SETUP + r"""
### Enunciado
1. Con `bwght`, construye la tabla de contingencia entre bajo peso al nacer (< 2.500 g) y madre fumadora. Calcula el riesgo relativo y la razón de odds.
2. Con `wage1`, calcula la covarianza y las correlaciones de Pearson y de Spearman entre salario y educación.
3. Estima la recta de mínimos cuadrados del salario sobre la educación y su $R^2$.

```python
import numpy as np
import pandas as pd
import wooldridge as woo
from scipy import stats
import matplotlib.pyplot as plt

b = woo.data("bwght")
b["bajo_peso"] = np.where(b["bwght"] * 28.35 < 2500, "Sí", "No")
b["fumadora"] = np.where(b["cigs"] > 0, "Sí", "No")
tabla = pd.crosstab(b["fumadora"], b["bajo_peso"], margins=True)
print(tabla)
riesgo = pd.crosstab(b["fumadora"], b["bajo_peso"], normalize="index")["Sí"]
print("Riesgo de bajo peso por grupo:\n", riesgo.round(4))
print("Riesgo relativo:", round(riesgo["Sí"] / riesgo["No"], 3))
t = pd.crosstab(b["fumadora"], b["bajo_peso"])
oddsr = (t.loc["Sí", "Sí"] / t.loc["Sí", "No"]) / (t.loc["No", "Sí"] / t.loc["No", "No"])
print("Razón de odds:", round(oddsr, 3))

w = woo.data("wage1")
print("Covarianza:", round(w["wage"].cov(w["educ"]), 4))
print("Pearson:", round(w["wage"].corr(w["educ"]), 4))
print("Spearman:", round(w["wage"].corr(w["educ"], method="spearman"), 4))

b1 = w["wage"].cov(w["educ"]) / w["educ"].var()
b0 = w["wage"].mean() - b1 * w["educ"].mean()
print(f"Recta: salario = {b0:.4f} + {b1:.4f}·educ | R² = {w['wage'].corr(w['educ'])**2:.4f}")

plt.scatter(w["educ"], w["wage"], alpha=0.4)
xs = np.linspace(0, 18, 50)
plt.plot(xs, b0 + b1 * xs, color="red")
plt.xlabel("Años de educación"); plt.ylabel("Salario por hora (USD)")
plt.show()
```

**Interpretación:** el riesgo de bajo peso es mayor entre las madres fumadoras, aunque con pocos casos de bajo peso la diferencia puede ser imprecisa (en el Módulo 13 se prueba si es significativa). Entre salario y educación la correlación es moderada y positiva; Spearman es algo mayor que Pearson porque el salario es asimétrico y Spearman no se deja arrastrar por los salarios extremos. Cada año de educación se asocia con unos 54 centavos más por hora, pero esto **no** demuestra causalidad: la habilidad o el entorno familiar pueden explicar parte de la asociación.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("Si r = −0,85 entre precio y cantidad vendida:", ["La relación es débil", "Hay una asociación lineal negativa fuerte", "El precio causa la caída de las ventas", "La pendiente es −0,85"], 1, ""),
        Q("Si se cambia la estatura de metros a centímetros, el coeficiente de correlación:", ["Se multiplica por 100", "Se divide por 100", "No cambia", "Se vuelve cero"], 2, ""),
        Q("Para medir la asociación entre dos variables ordinales es preferible:", ["Pearson", "Spearman", "La covarianza", "El coeficiente de variación"], 1, ""),
        Q("Con r = 0,6, el R² de la recta de mínimos cuadrados es:", ["0,60", "0,36", "0,77", "0,06"], 1, ""),
        Q("El cuarteto de Anscombe enseña que:", ["La correlación siempre es suficiente", "Hay que graficar los datos antes de resumirlos", "La regresión no sirve", "La media es robusta"], 1, ""),
    ]),
])

MODULES = [M1, M2, M3, M4, M5]
