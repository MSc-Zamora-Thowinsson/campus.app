"""Nivel básico: Módulos 1 a 5 (fundamentos y aprendizaje automático clásico)."""
from ._helpers import lesson as L, quiz, Q, module

SETUP = """
> **Entorno:** el código de cada práctica se ejecuta aquí mismo con el botón «▶ Ejecutar este código en el campus». Usamos Python con `numpy` y `scikit-learn`; las redes neuronales las programamos desde cero para ver qué pasa por dentro. Si prefieres tu computador o Google Colab: `pip install numpy pandas scikit-learn matplotlib`
"""

# ---------------------------------------------------------------------------
# MÓDULO 1. ¿QUÉ ES LA INTELIGENCIA ARTIFICIAL?
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1 (Básico): ¿Qué es la Inteligencia Artificial?", [
    L(1, 1, "1.1 Definiciones y tipos de inteligencia artificial", "lectura", r"""
### Una definición de trabajo
La **inteligencia artificial (IA)** es el campo que construye sistemas capaces de realizar tareas que, cuando las hace una persona, asociamos con la inteligencia: reconocer imágenes, entender y producir lenguaje, predecir, recomendar, planear y decidir.

La OCDE (2024) define un **sistema de IA** como un sistema basado en máquinas que, a partir de las entradas que recibe, **infiere** cómo generar salidas (predicciones, contenido, recomendaciones o decisiones) que pueden influir en entornos físicos o virtuales. La palabra clave es *inferir*: el sistema no sigue una lista fija de instrucciones para cada caso, sino que generaliza.

### IA estrecha e IA general
| Tipo | Qué hace | Estado |
|---|---|---|
| **IA estrecha (débil)** | Resuelve tareas específicas: detectar fraude, traducir, leer radiografías | Es toda la IA que existe hoy |
| **IA general (AGI)** | Igualaría a un humano en cualquier tarea intelectual | Objetivo de investigación; no hay consenso sobre cuándo ni si llegará |

Los asistentes conversacionales actuales hacen muchas tareas distintas, pero siguen siendo sistemas que predicen texto a partir de patrones aprendidos (Módulo 13). Que hablen con fluidez no significa que entiendan como una persona.

### Cuatro capacidades que aparecen una y otra vez
1. **Percepción:** convertir señales (imágenes, sonido) en información.
2. **Lenguaje:** entender y generar texto.
3. **Predicción:** estimar un valor o una categoría a partir de datos.
4. **Decisión y acción:** elegir qué hacer para lograr un objetivo (robots, agentes, sistemas de recomendación).

### Por qué entender la arquitectura
La mayoría de las personas usa la IA como una caja negra. Saber qué hay dentro (neuronas, capas, pesos, datos de entrenamiento) permite:
- usarla mejor y reconocer cuándo se equivoca,
- evaluar con criterio lo que promete un proveedor,
- y discutir con argumentos sus riesgos: sesgos, privacidad, errores con apariencia de certeza.
"""),
    L(1, 2, "1.2 Breve historia: de las reglas a los datos", "lectura", r"""
### Los grandes momentos
| Año | Hito |
|---|---|
| 1943 | McCulloch y Pitts proponen la primera neurona artificial: un modelo lógico de una neurona biológica |
| 1950 | Turing publica *Computing Machinery and Intelligence* y plantea el "juego de la imitación" |
| 1956 | Conferencia de Dartmouth: McCarthy acuña el término *inteligencia artificial* |
| 1958 | Rosenblatt construye el **perceptrón**, una neurona que aprende de ejemplos |
| 1969 | Minsky y Papert muestran que un perceptrón no puede resolver el problema XOR; cae el interés en las redes |
| 1970–80 | **Sistemas expertos**: miles de reglas escritas a mano (MYCIN para diagnosticar infecciones) |
| 1986 | Rumelhart, Hinton y Williams popularizan la **retropropagación**: ya se pueden entrenar redes con varias capas |
| 1997 | Deep Blue vence a Kasparov en ajedrez (búsqueda y reglas, no aprendizaje profundo) |
| 2012 | AlexNet gana ImageNet con una red convolucional entrenada en GPU: empieza la era del **aprendizaje profundo** |
| 2016 | AlphaGo vence a Lee Sedol en Go |
| 2017 | Vaswani y colegas publican *Attention Is All You Need*: nace el **Transformer** |
| 2018–hoy | Modelos de lenguaje grandes (BERT, GPT, Claude, Gemini, Llama) y modelos generativos de imágenes, audio y video |

### Los "inviernos" de la IA
Dos veces (mediados de los años 70 y finales de los 80) las promesas superaron a los resultados, se cortó la financiación y el campo se estancó. La lección sigue vigente: desconfiar tanto del pesimismo como del entusiasmo sin evidencia.

### ¿Qué cambió después de 2010?
Tres cosas coincidieron:
1. **Datos:** internet y la digitalización produjeron cantidades enormes de ejemplos.
2. **Cómputo:** las tarjetas gráficas (GPU) multiplican matrices en paralelo, que es exactamente lo que hace una red neuronal.
3. **Algoritmos:** mejores funciones de activación, inicialización, regularización y arquitecturas.

Ninguna de las ideas básicas es nueva; lo nuevo es la **escala**.
"""),
    L(1, 3, "1.3 El mapa: IA, aprendizaje automático, aprendizaje profundo e IA generativa", "lectura", r"""
### Círculos dentro de círculos
- **Inteligencia artificial:** todo sistema que realiza tareas "inteligentes", incluidos los basados en reglas escritas a mano.
- **Aprendizaje automático (machine learning):** la parte de la IA en la que el sistema **aprende las reglas a partir de datos**.
- **Aprendizaje profundo (deep learning):** aprendizaje automático con **redes neuronales de muchas capas**.
- **IA generativa:** modelos, casi siempre profundos, que **producen contenido nuevo**: texto, imágenes, audio, código.

### Programación tradicional frente a aprendizaje automático
| | Programación tradicional | Aprendizaje automático |
|---|---|---|
| Entrada | Datos + reglas | Datos + respuestas conocidas |
| Salida | Respuestas | **Reglas** (un modelo) |
| Ejemplo | "Si la factura supera 10 millones y el proveedor es nuevo, revisar" | El sistema aprende de miles de facturas ya auditadas qué combinación de rasgos anticipa un error |

Escribir reglas funciona cuando el problema es claro y estable. Falla cuando las reglas son demasiadas, cambian o nadie sabe enunciarlas: ¿cuál es la regla para reconocer un gato en una foto?

### IA simbólica y IA conexionista
- **Simbólica:** representa el conocimiento con símbolos y reglas lógicas. Es transparente, pero frágil fuera de lo previsto.
- **Conexionista:** el conocimiento queda distribuido en millones de **pesos** de una red neuronal. Es flexible y potente, pero difícil de explicar.

Los sistemas actuales combinan ambas: un asistente conversacional (conexionista) que consulta una calculadora o una base de datos (procedimientos exactos) para no inventar cifras (Módulo 15).
"""),
    L(1, 4, "1.4 Qué es un modelo: una función con parámetros", "lectura", r"""
### La idea central de todo el curso
Un modelo de aprendizaje automático es una **función** que transforma entradas en salidas:
$$\hat{y} = f(x;\ \theta)$$
- $x$: las **entradas** (características, *features*): edad, ingresos, píxeles de una imagen, palabras de un texto.
- $\hat{y}$: la **salida** o predicción: un precio, una probabilidad, la siguiente palabra.
- $\theta$: los **parámetros** (pesos) que el modelo ajusta al aprender.

### Aprender = ajustar parámetros
1. Se elige una **familia** de funciones (una recta, un árbol, una red neuronal).
2. Se mide qué tan mal predice con una **función de pérdida** (por ejemplo, el error cuadrático).
3. Se cambian los parámetros para que la pérdida baje: eso es **entrenar**.

Una recta $\hat{y} = \beta_0 + \beta_1 x$ tiene 2 parámetros. Una red pequeña para reconocer dígitos puede tener 100.000. Un modelo de lenguaje grande tiene miles de millones. **La idea es la misma; cambia la escala.**

### Entrenamiento e inferencia
- **Entrenamiento:** se ajustan los parámetros con datos. Es costoso y se hace pocas veces.
- **Inferencia:** se usa el modelo ya entrenado para predecir con datos nuevos. Es lo que ocurre cada vez que escribes una pregunta a un asistente.

### Lo que un modelo no tiene
Un modelo no "sabe" nada fuera de lo que sus parámetros codifican a partir de los datos de entrenamiento. Si los datos tienen sesgos, vacíos o errores, el modelo los hereda. Por eso, en IA, **la calidad de los datos importa tanto como el algoritmo**.
"""),
    L(1, 5, "1.5 Práctica: reglas escritas a mano frente a un modelo que aprende", "practica", SETUP + r"""
### Enunciado
La base *Iris* (Fisher, 1936) tiene 150 flores de tres especies con cuatro medidas (largo y ancho del sépalo y del pétalo, en cm).
1. Escribe una **regla a mano**: "si el largo del pétalo es menor que 2,5 cm es *setosa*; si es menor que 4,8 cm es *versicolor*; si no, *virginica*". ¿Qué porcentaje acierta?
2. Entrena un modelo de **k vecinos más cercanos** (k = 5) con el 70% de las flores y evalúalo con el 30% restante.
3. ¿Cuántos parámetros "escribiste" tú en la regla y cuántos ejemplos usó el modelo para aprender?

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

iris = load_iris()
X, y = iris.data, iris.target
print("Flores:", X.shape[0], "| medidas por flor:", X.shape[1], "| especies:", [str(e) for e in iris.target_names])

petalo = X[:, 2]
regla = np.where(petalo < 2.5, 0, np.where(petalo < 4.8, 1, 2))
print("Aciertos de la regla escrita a mano:", round(100 * np.mean(regla == y), 2), "%")

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
modelo = KNeighborsClassifier(n_neighbors=5).fit(X_tr, y_tr)
print("Ejemplos de entrenamiento:", len(X_tr), "| de prueba:", len(X_te))
print("Aciertos del modelo en flores que nunca vio:", round(100 * modelo.score(X_te, y_te), 2), "%")

nueva = [[5.9, 3.0, 5.1, 1.8]]
print("Predicción para una flor nueva:", iris.target_names[modelo.predict(nueva)[0]])
```

**Interpretación:** con una sola medida y dos umbrales, la regla ya acierta en la gran mayoría de los casos, porque este problema es sencillo. El modelo de vecinos no recibió ninguna regla: aprendió comparando cada flor nueva con las más parecidas del entrenamiento, y lo evaluamos con flores que **no usó para aprender**, que es la única forma honesta de medir. En problemas con cientos de variables (una imagen tiene miles de píxeles) ya nadie puede escribir las reglas a mano: ahí está el valor del aprendizaje automático.
"""),
    quiz(1, 6, "Quiz Módulo 1", [
        Q("El aprendizaje profundo es:", ["Lo mismo que la IA", "Aprendizaje automático con redes neuronales de muchas capas", "IA basada en reglas", "Un tipo de base de datos"], 1, ""),
        Q("En el aprendizaje automático, lo que se obtiene a partir de datos y respuestas conocidas es:", ["El hardware", "Un modelo (las reglas)", "Las respuestas", "Los datos"], 1, ""),
        Q("Los parámetros de un modelo son:", ["Los datos de entrada", "Los valores que se ajustan al entrenar", "Las predicciones", "Las preguntas del usuario"], 1, ""),
        Q("¿Qué hito de 2017 dio origen a los modelos de lenguaje actuales?", ["El perceptrón", "Deep Blue", "El Transformer", "AlexNet"], 2, ""),
        Q("Un modelo se evalúa honestamente con:", ["Los mismos datos con los que aprendió", "Datos que no usó para aprender", "La opinión del programador", "El número de parámetros"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2. APRENDER DE LOS DATOS
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2 (Básico): Cómo Aprenden las Máquinas a partir de Datos", [
    L(2, 1, "2.1 Tipos de aprendizaje", "lectura", r"""
### Aprendizaje supervisado
Se tienen ejemplos con la **respuesta correcta** (la etiqueta) y el modelo aprende a predecirla.
- **Regresión:** la respuesta es un número (precio de una vivienda, días de hospitalización, ventas del mes).
- **Clasificación:** la respuesta es una categoría (fraude/no fraude, benigno/maligno, tipo de cliente).

### Aprendizaje no supervisado
No hay respuesta: el modelo busca **estructura** en los datos.
- **Agrupamiento (clustering):** segmentar clientes o pacientes con perfiles parecidos.
- **Reducción de dimensión:** resumir cientos de variables en unas pocas.
- **Detección de anomalías:** transacciones raras.

### Aprendizaje por refuerzo
Un **agente** actúa en un entorno, recibe **recompensas** o castigos y aprende qué acciones convienen a largo plazo. Así aprendió AlphaGo a jugar y así se ajustan los asistentes de conversación con retroalimentación humana (Módulo 13).

### Aprendizaje autosupervisado
Las etiquetas salen de los mismos datos: se oculta una palabra y se pide adivinarla, o se pide predecir la siguiente palabra de un texto. No requiere que nadie etiquete a mano, lo que permite usar cantidades enormes de texto. **Es la base de los modelos de lenguaje grandes.**

| Tipo | ¿Hay respuesta? | Ejemplo |
|---|---|---|
| Supervisado | Sí, la da una persona | Radiografías con diagnóstico |
| No supervisado | No | Segmentación de clientes |
| Por refuerzo | Una recompensa | Un robot que aprende a caminar |
| Autosupervisado | La generan los propios datos | Predecir la siguiente palabra |
"""),
    L(2, 2, "2.2 Datos: características, etiquetas y la división entrenamiento–prueba", "lectura", r"""
### La tabla que ve un modelo
- Cada **fila** es un ejemplo (un paciente, una factura, una imagen).
- Cada **columna** es una característica.
- Las características forman la matriz $X$ (de tamaño $n \times p$) y las respuestas el vector $y$.

Una imagen de $28 \times 28$ píxeles en escala de grises es una fila con 784 números. Un texto se convierte en números mediante **tokens y embeddings** (Módulos 11 y 13).

### Preparar los datos
- **Valores faltantes:** imputarlos o descartar con criterio.
- **Variables categóricas:** convertirlas en indicadoras 0/1 (*one-hot*).
- **Escalar:** muchas técnicas (vecinos, redes neuronales) funcionan mal si una variable va de 0 a 1 y otra de 0 a 10 millones. Se estandariza: $z = (x - \bar{x})/s$.

### Entrenamiento, validación y prueba
| Conjunto | Para qué | Proporción típica |
|---|---|---|
| Entrenamiento | Ajustar los parámetros | 60–80% |
| Validación | Elegir la configuración del modelo (hiperparámetros) | 10–20% |
| Prueba | Medir el desempeño final **una sola vez** | 10–20% |

### La fuga de información
Si algo del conjunto de prueba "se filtra" al entrenamiento, el desempeño reportado es falso. Errores comunes:
- escalar con la media de **todos** los datos antes de dividir,
- tener el mismo paciente en entrenamiento y en prueba,
- usar una variable que solo se conoce **después** del resultado que se quiere predecir (por ejemplo, "fecha de cobro jurídico" para predecir impago).

> Un modelo que acierta 99% en el laboratorio y 70% en la vida real casi siempre tenía una fuga de información.
"""),
    L(2, 3, "2.3 Sobreajuste, subajuste y el equilibrio sesgo–varianza", "lectura", r"""
### Memorizar no es aprender
- **Subajuste:** el modelo es demasiado simple y no capta el patrón. Se equivoca tanto en entrenamiento como en prueba.
- **Sobreajuste:** el modelo es tan flexible que **memoriza el ruido** de los datos de entrenamiento. Acierta casi todo en entrenamiento y falla con datos nuevos.
- **Buen ajuste:** capta el patrón general y generaliza.

### La señal
Si el error de entrenamiento es mucho menor que el de validación, hay sobreajuste.

| Diagnóstico | Error de entrenamiento | Error de validación |
|---|---|---|
| Subajuste | Alto | Alto |
| Buen ajuste | Bajo | Bajo y parecido |
| Sobreajuste | Muy bajo | Alto |

### Sesgo y varianza
El error esperado de un modelo con datos nuevos se descompone en
$$\text{Error} = \text{Sesgo}^2 + \text{Varianza} + \text{Ruido irreducible}$$
- **Sesgo:** error por suposiciones demasiado rígidas (una recta para una curva).
- **Varianza:** cuánto cambia el modelo si se entrena con otra muestra.
- **Ruido irreducible:** lo que ningún modelo puede predecir con esas variables.

Aumentar la complejidad baja el sesgo y sube la varianza. El mejor modelo está en el punto intermedio.

### Cómo combatir el sobreajuste
- Más datos.
- Modelos más simples o **regularización** (penalizar parámetros grandes: Módulos 3 y 9).
- Validación cruzada para elegir la complejidad.
- En redes neuronales: *dropout* y parada temprana.

> Las redes neuronales modernas tienen a veces más parámetros que datos y aun así generalizan, gracias a la regularización implícita del entrenamiento (fenómeno conocido como *double descent*; Belkin et al., 2019). La intuición clásica sigue siendo útil, pero no es toda la historia.
"""),
    L(2, 4, "2.4 Validación cruzada y medidas de error", "lectura", r"""
### Validación cruzada k-fold
Con pocos datos, apartar un 20% para validar desperdicia información y da una estimación inestable. La solución:
1. Dividir los datos en $k$ partes (típicamente 5 o 10).
2. Entrenar $k$ veces, cada vez con $k-1$ partes, y evaluar en la parte que quedó fuera.
3. Promediar los $k$ errores.

Cada dato se usa para validar exactamente una vez. El conjunto de **prueba** final se sigue reservando aparte.

### Medidas de error en regresión
| Medida | Fórmula | Lectura |
|---|---|---|
| MAE | $\frac{1}{n}\sum |y_i - \hat{y}_i|$ | Error absoluto promedio, en las unidades de $y$ |
| MSE | $\frac{1}{n}\sum (y_i - \hat{y}_i)^2$ | Penaliza mucho los errores grandes |
| RMSE | $\sqrt{\text{MSE}}$ | Como el MSE pero en las unidades de $y$ |
| $R^2$ | $1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ | Proporción de la variabilidad que el modelo reproduce |

*Ejemplo:* un modelo que predice el valor de viviendas con RMSE de 40 millones se equivoca típicamente en unos 40 millones por vivienda.

### Comparar contra una línea base
Un modelo solo vale si supera a una predicción trivial:
- en regresión, predecir siempre el promedio;
- en clasificación, predecir siempre la clase más frecuente.

Si en una base el 95% de las transacciones son legítimas, un "modelo" que diga siempre *legítima* acierta 95% y no sirve para nada (Módulo 4).
"""),
    L(2, 5, "2.5 Práctica: ver el sobreajuste con los propios ojos", "practica", SETUP + r"""
### Enunciado
Se simulan 15 datos de una curva suave con ruido: $y = \sin(2\pi x) + \varepsilon$.
1. Ajusta polinomios de grado 1, 3, 9 y 13 con los datos de entrenamiento.
2. Calcula el RMSE en entrenamiento y en 200 datos nuevos de prueba.
3. ¿Qué grado tiene el menor error de prueba? ¿Qué le pasa al error de entrenamiento cuando sube el grado?
4. Elige el grado con validación cruzada de 5 particiones.

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import cross_val_score

rng = np.random.default_rng(1)
x_tr = np.sort(rng.uniform(0, 1, 15)); y_tr = np.sin(2 * np.pi * x_tr) + rng.normal(0, 0.25, 15)
x_te = rng.uniform(0, 1, 200);         y_te = np.sin(2 * np.pi * x_te) + rng.normal(0, 0.25, 200)

def rmse(a, b):
    return np.sqrt(np.mean((a - b) ** 2))

xs = np.linspace(0, 1, 300)
fig, axes = plt.subplots(1, 4, figsize=(15, 3.4), sharey=True)
for ax, g in zip(axes, [1, 3, 9, 13]):
    m = make_pipeline(PolynomialFeatures(g), LinearRegression()).fit(x_tr[:, None], y_tr)
    e_tr, e_te = rmse(m.predict(x_tr[:, None]), y_tr), rmse(m.predict(x_te[:, None]), y_te)
    print(f"Grado {g:2d}: RMSE entrenamiento = {e_tr:.3f} | RMSE prueba = {e_te:.3f}")
    ax.scatter(x_tr, y_tr, s=15); ax.plot(xs, np.clip(m.predict(xs[:, None]), -2, 2), color="red")
    ax.set_title(f"Grado {g}"); ax.set_ylim(-2, 2)
plt.show()

cv = {g: -cross_val_score(make_pipeline(PolynomialFeatures(g), LinearRegression()), x_tr[:, None], y_tr,
                          cv=5, scoring="neg_root_mean_squared_error").mean() for g in range(1, 11)}
mejor = min(cv, key=cv.get)
print("Grado elegido por validación cruzada:", mejor, "| RMSE de validación:", round(cv[mejor], 3))
```

**Interpretación:** el error de entrenamiento siempre baja al aumentar el grado, porque un polinomio más flexible puede pasar más cerca de cada punto. El error de prueba baja hasta un grado intermedio y luego **sube**: el polinomio de grado 13 se retuerce para pasar por el ruido y su error con datos nuevos es diez veces mayor que el del grado 3. La validación cruzada elige un grado intermedio usando solo los datos de entrenamiento, sin mirar la prueba.
"""),
    quiz(2, 6, "Quiz Módulo 2", [
        Q("Predecir si una transacción es fraudulenta, con datos históricos etiquetados, es:", ["Regresión", "Clasificación supervisada", "Agrupamiento", "Aprendizaje por refuerzo"], 1, ""),
        Q("Un modelo con error de entrenamiento 2% y de prueba 30% está:", ["Subajustado", "Sobreajustado", "Bien ajustado", "Sin datos"], 1, ""),
        Q("Los modelos de lenguaje grandes se preentrenan principalmente con aprendizaje:", ["Por refuerzo", "Autosupervisado", "No supervisado de agrupamiento", "Con reglas"], 1, ""),
        Q("Escalar las variables con la media de todos los datos antes de dividir en entrenamiento y prueba es un ejemplo de:", ["Regularización", "Fuga de información", "Validación cruzada", "Subajuste"], 1, ""),
        Q("En validación cruzada de 5 particiones, cada dato se usa para validar:", ["5 veces", "Nunca", "Una vez", "Dos veces"], 2, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3. REGRESIÓN LINEAL
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3 (Básico): Regresión Lineal, el Primer Modelo que Aprende", [
    L(3, 1, "3.1 Las partes del modelo de regresión", "lectura", r"""
### ¿Por qué empezar por aquí?
Una neurona artificial (Módulo 6) es, en esencia, una regresión lineal con una función al final. Entender la regresión es entender el ladrillo con el que se construyen las redes neuronales.

### El modelo poblacional
$$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \cdots + \beta_k X_k + \varepsilon$$
| Parte | Nombre | Qué representa |
|---|---|---|
| $Y$ | Variable dependiente (respuesta) | Lo que queremos explicar o predecir: el precio de una vivienda |
| $X_1, \dots, X_k$ | Variables independientes (características) | Lo que usamos para predecir: área, número de habitaciones |
| $\beta_0$ | Intercepto | Valor esperado de $Y$ cuando todas las $X$ valen cero |
| $\beta_j$ | Coeficiente (pendiente) | Cambio esperado en $Y$ cuando $X_j$ aumenta una unidad y las demás no cambian |
| $\varepsilon$ | Error | Todo lo que afecta a $Y$ y no está en el modelo, más el azar |

### Poblacional frente a estimado
- Los $\beta$ son **parámetros poblacionales**: valores verdaderos que no conocemos.
- Con una muestra obtenemos **estimaciones** $\hat{\beta}_0, \hat{\beta}_1, \dots$ y la ecuación ajustada:
$$\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x_1 + \cdots + \hat{\beta}_k x_k$$
- El **residuo** $e_i = y_i - \hat{y}_i$ es la parte de cada dato que la recta no explica. Es la versión observable del error $\varepsilon$.

Con otra muestra, los $\hat{\beta}$ cambiarían un poco. Por eso en estadística se acompañan de errores estándar e intervalos (curso de Estadística Aplicada, Módulo 14).

### Vocabulario de IA para lo mismo
En aprendizaje automático los $\beta_j$ se llaman **pesos** ($w_j$) y $\beta_0$ se llama **sesgo** (*bias*, $b$):
$$\hat{y} = w_1 x_1 + \cdots + w_k x_k + b = \mathbf{w}^\top \mathbf{x} + b$$
Es exactamente la misma ecuación con otros nombres. **Ojo:** aquí "sesgo" no significa prejuicio; es el término independiente.
"""),
    L(3, 2, "3.2 Mínimos cuadrados: la solución con fórmulas", "lectura", r"""
### El criterio
Se buscan los coeficientes que hacen **mínima la suma de los residuos al cuadrado**:
$$SCE(\beta_0, \beta_1) = \sum_{i=1}^{n} (y_i - \beta_0 - \beta_1 x_i)^2$$
¿Por qué al cuadrado? Para que los errores positivos y negativos no se cancelen, para castigar más los errores grandes y porque el resultado tiene una solución exacta.

### La solución (regresión simple)
Derivando respecto a cada coeficiente e igualando a cero (las **ecuaciones normales**):
$$\hat{\beta}_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{s_{xy}}{s_x^2} \qquad \hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}$$

### Ejemplo a mano
Área (en decenas de m²) y precio (en cientos de millones) de 5 viviendas:
| $x$ | $y$ | $x - \bar{x}$ | $y - \bar{y}$ | producto | $(x - \bar{x})^2$ |
|---|---|---|---|---|---|
| 5 | 2,0 | −3 | −1,2 | 3,6 | 9 |
| 6 | 2,6 | −2 | −0,6 | 1,2 | 4 |
| 8 | 3,1 | 0 | −0,1 | 0 | 0 |
| 10 | 3,9 | 2 | 0,7 | 1,4 | 4 |
| 11 | 4,4 | 3 | 1,2 | 3,6 | 9 |
| | | | **Suma** | **9,8** | **26** |

$\bar{x} = 8$, $\bar{y} = 3{,}2$. Entonces $\hat{\beta}_1 = 9{,}8/26 = 0{,}377$ y $\hat{\beta}_0 = 3{,}2 - 0{,}377 \times 8 = 0{,}185$.

**Lectura:** cada 10 m² adicionales se asocian, en promedio, con 37,7 millones más de precio.

### Calidad del ajuste
$$R^2 = 1 - \frac{\sum e_i^2}{\sum (y_i - \bar{y})^2}$$
Es la proporción de la variabilidad del precio que reproduce la recta.
"""),
    L(3, 3, "3.3 La forma matricial y otras clases de regresión", "lectura", r"""
### Todo en una ecuación
Con $n$ datos y $k$ variables, se apilan las observaciones:
$$\underbrace{\mathbf{y}}_{n \times 1} = \underbrace{X}_{n \times (k+1)}\ \underbrace{\boldsymbol{\beta}}_{(k+1) \times 1} + \boldsymbol{\varepsilon}$$
La primera columna de $X$ es una columna de **unos** para el intercepto. Minimizar $\|\mathbf{y} - X\boldsymbol{\beta}\|^2$ da la solución cerrada:
$$\hat{\boldsymbol{\beta}} = (X^\top X)^{-1} X^\top \mathbf{y}$$

### Por qué importa la notación matricial en IA
- Un computador multiplica matrices muy rápido, sobre todo en una GPU.
- Una **capa de una red neuronal** es exactamente $XW + b$: una regresión con muchas salidas a la vez, seguida de una función no lineal (Módulo 7).

### Cuándo no sirve la fórmula
- Si las variables son colineales, $X^\top X$ no se puede invertir (o es inestable).
- Con millones de datos y variables, invertir la matriz es demasiado costoso.
- En redes neuronales no hay fórmula cerrada.

En esos casos se usa el **descenso del gradiente** (3.4).

### Otras clases de regresión
| Tipo | Para qué | Idea |
|---|---|---|
| Múltiple | Varias variables | La misma fórmula matricial |
| Polinomial | Relaciones curvas | Agregar $x^2, x^3, \dots$ como columnas |
| Ridge (L2) | Muchas variables correlacionadas | Minimiza $SCE + \lambda\sum \beta_j^2$: encoge los coeficientes |
| Lasso (L1) | Seleccionar variables | Minimiza $SCE + \lambda\sum |\beta_j|$: lleva algunos a cero |
| Logística | Respuesta sí/no | Predice una probabilidad con la función sigmoide (Módulo 4) |
| Poisson | Conteos | Modela $\log E(Y)$ como lineal |
| Cuantílica | Medianas o percentiles | Minimiza errores absolutos ponderados |

Ridge tiene también solución cerrada: $\hat{\boldsymbol{\beta}} = (X^\top X + \lambda I)^{-1} X^\top \mathbf{y}$. Esa penalización es la misma idea que se usa en redes neuronales con el nombre de *weight decay*.
"""),
    L(3, 4, "3.4 Descenso del gradiente: aprender paso a paso", "lectura", r"""
### La idea
Imagina que estás en una montaña con niebla y quieres bajar al valle. No ves el camino, pero sientes la inclinación del suelo. Das un paso en la dirección de **mayor bajada** y repites.

La "montaña" es la **función de pérdida** $L(\theta)$ y la inclinación es su **gradiente** $\nabla L$, el vector de derivadas parciales.

### La regla de actualización
$$\theta_{\text{nuevo}} = \theta_{\text{actual}} - \eta\,\nabla L(\theta_{\text{actual}})$$
$\eta$ es la **tasa de aprendizaje**: el tamaño del paso.

### Para la regresión lineal
Con la pérdida $L = \frac{1}{n}\sum (y_i - \hat{y}_i)^2$:
$$\frac{\partial L}{\partial \beta_1} = -\frac{2}{n}\sum x_i (y_i - \hat{y}_i) \qquad \frac{\partial L}{\partial \beta_0} = -\frac{2}{n}\sum (y_i - \hat{y}_i)$$
En forma matricial: $\nabla L = -\frac{2}{n} X^\top(\mathbf{y} - X\boldsymbol{\beta})$.

### La tasa de aprendizaje
| $\eta$ | Qué pasa |
|---|---|
| Muy pequeña | Converge, pero tarda muchísimo |
| Adecuada | Baja rápido y se estabiliza en el mínimo |
| Muy grande | Rebota de un lado a otro y puede **divergir** |

### Variantes
- **Por lotes (batch):** usa todos los datos en cada paso.
- **Estocástico (SGD):** usa un dato al azar por paso; es ruidoso pero barato.
- **Por minilotes:** usa grupos de, por ejemplo, 32 o 256 datos. Es lo que se usa para entrenar redes neuronales.

### El puente hacia las redes neuronales
En la regresión lineal el descenso del gradiente llega a la misma respuesta que la fórmula. En una red neuronal no hay fórmula: **todo el aprendizaje es descenso del gradiente**, y la retropropagación (Módulo 8) es solo la manera eficiente de calcular el gradiente.
"""),
    L(3, 5, "3.5 Práctica: la misma regresión por tres caminos", "practica", SETUP + r"""
### Enunciado
La base `hprice1` (Wooldridge) tiene 88 viviendas con su precio (`price`, miles de dólares), área (`sqrft`, pies²) y número de habitaciones (`bdrms`).
1. Estima la regresión simple precio–área con las **fórmulas** de 3.2.
2. Estima la regresión múltiple precio–área–habitaciones con la **fórmula matricial** $(X^\top X)^{-1}X^\top y$.
3. Estima la regresión múltiple con **descenso del gradiente** (variables estandarizadas) y comprueba que llega a lo mismo.
4. Compara con `scikit-learn`.

```python
import numpy as np
import wooldridge as woo
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

df = woo.data("hprice1")
x, y = df["sqrft"].to_numpy(float), df["price"].to_numpy(float)

b1 = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2)
b0 = y.mean() - b1 * x.mean()
r2 = 1 - np.sum((y - b0 - b1 * x) ** 2) / np.sum((y - y.mean()) ** 2)
print(f"Fórmulas: precio = {b0:.3f} + {b1:.5f}·área | R² = {r2:.4f}")

X = np.column_stack([np.ones(len(df)), df["sqrft"], df["bdrms"]])
beta = np.linalg.inv(X.T @ X) @ X.T @ y
print("Matricial (intercepto, área, habitaciones):", np.round(beta, 4))

Z = (df[["sqrft", "bdrms"]] - df[["sqrft", "bdrms"]].mean()) / df[["sqrft", "bdrms"]].std(ddof=0)
Xz = np.column_stack([np.ones(len(df)), Z])
theta, eta, historia = np.zeros(3), 0.1, []
for paso in range(500):
    grad = -2 / len(y) * Xz.T @ (y - Xz @ theta)
    theta -= eta * grad
    historia.append(np.mean((y - Xz @ theta) ** 2))
sd = df[["sqrft", "bdrms"]].std(ddof=0).to_numpy(); mu = df[["sqrft", "bdrms"]].mean().to_numpy()
w = theta[1:] / sd
print("Gradiente (en escala original):", np.round([theta[0] - np.sum(w * mu), *w], 4))

sk = LinearRegression().fit(df[["sqrft", "bdrms"]], y)
print("scikit-learn:", np.round([sk.intercept_, *sk.coef_], 4))

plt.plot(historia); plt.yscale("log")
plt.xlabel("Paso"); plt.ylabel("Error cuadrático medio"); plt.title("Descenso del gradiente")
plt.show()
```

**Interpretación:** los tres caminos dan los mismos coeficientes: cada pie² adicional se asocia con unos 128 dólares más, manteniendo fijo el número de habitaciones. La fórmula llega en un solo cálculo; el descenso del gradiente necesita cientos de pasos, pero funciona igual con modelos que no tienen fórmula. Estandarizar las variables no es un capricho: con el área en pies² (valores de miles) y las habitaciones (valores de 2 a 7), el gradiente sin estandarizar necesitaría una tasa de aprendizaje diminuta y muchísimos más pasos.
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("En ŷ = 12 + 3,5x, si x aumenta en 2 unidades, ŷ aumenta en:", ["3,5", "7", "12", "15,5"], 1, ""),
        Q("La diferencia entre un dato y el valor que predice la recta se llama:", ["Coeficiente", "Residuo", "Intercepto", "Gradiente"], 1, ""),
        Q("La solución de mínimos cuadrados en forma matricial es:", ["Xᵀy", "(XᵀX)⁻¹Xᵀy", "X⁻¹y", "XXᵀy"], 1, ""),
        Q("Si la tasa de aprendizaje es demasiado grande, el descenso del gradiente:", ["Converge más rápido siempre", "Puede rebotar y divergir", "Da la misma solución en un paso", "No cambia nada"], 1, ""),
        Q("En el vocabulario de redes neuronales, el intercepto β₀ se llama:", ["Peso", "Sesgo (bias)", "Gradiente", "Activación"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4. CLASIFICACIÓN
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4 (Básico): Clasificación y Cómo Evaluarla", [
    L(4, 1, "4.1 Regresión logística: de una recta a una probabilidad", "lectura", r"""
### El problema
Queremos predecir una respuesta sí/no: ¿el tumor es maligno?, ¿el cliente dejará de pagar? Una recta puede dar valores negativos o mayores que 1, que no son probabilidades.

### La función sigmoide
$$\sigma(z) = \frac{1}{1 + e^{-z}}$$
Convierte cualquier número real en un valor entre 0 y 1:
| $z$ | −4 | −2 | 0 | 2 | 4 |
|---|---|---|---|---|---|
| $\sigma(z)$ | 0,018 | 0,119 | 0,5 | 0,881 | 0,982 |

### El modelo
$$P(Y = 1 \mid \mathbf{x}) = \sigma(\mathbf{w}^\top\mathbf{x} + b) = \frac{1}{1 + e^{-(w_1 x_1 + \cdots + w_k x_k + b)}}$$
1. Se calcula una combinación lineal, igual que en la regresión: $z = \mathbf{w}^\top\mathbf{x} + b$.
2. Se pasa por la sigmoide para obtener una probabilidad.
3. Se clasifica como 1 si la probabilidad supera un **umbral** (habitualmente 0,5).

**Esto ya es una neurona artificial**: suma ponderada de entradas más un sesgo, seguida de una función de activación (Módulo 6).

### Interpretar los coeficientes
La combinación lineal es el logaritmo de los *odds*:
$$\log\frac{p}{1-p} = \mathbf{w}^\top\mathbf{x} + b$$
Si $w_j = 0{,}7$, cada unidad adicional de $x_j$ multiplica los *odds* por $e^{0{,}7} \approx 2$.

### La frontera de decisión
El modelo clasifica como 1 cuando $\mathbf{w}^\top\mathbf{x} + b > 0$. Esa frontera es una **recta** (con dos variables) o un **plano** (con más). La regresión logística solo puede separar clases con fronteras lineales; para fronteras curvas hacen falta más capas (Módulo 7).
"""),
    L(4, 2, "4.2 La función de pérdida: entropía cruzada", "lectura", r"""
### ¿Por qué no el error cuadrático?
Con salidas de probabilidad, el error cuadrático produce una superficie de pérdida con mesetas donde el gradiente casi desaparece. Se usa una pérdida que castiga con fuerza las predicciones **seguras y equivocadas**.

### Entropía cruzada binaria (log-loss)
$$L = -\frac{1}{n}\sum_{i=1}^{n}\left[y_i \log \hat{p}_i + (1 - y_i)\log(1 - \hat{p}_i)\right]$$
| Caso real | Probabilidad predicha de "1" | Pérdida |
|---|---|---|
| $y = 1$ | 0,9 | $-\log 0{,}9 = 0{,}105$ |
| $y = 1$ | 0,5 | $-\log 0{,}5 = 0{,}693$ |
| $y = 1$ | 0,01 | $-\log 0{,}01 = 4{,}605$ |

Equivocarse con mucha seguridad cuesta muchísimo.

### Conexión con la estadística
Minimizar la entropía cruzada es lo mismo que **maximizar la verosimilitud** de un modelo Bernoulli. Lo que en estadística se llama máxima verosimilitud, en IA se llama minimizar la pérdida.

### Más de dos clases: softmax
Con $K$ clases, el modelo calcula un puntaje $z_k$ por clase y los convierte en probabilidades que suman 1:
$$\text{softmax}(z)_k = \frac{e^{z_k}}{\sum_{j=1}^{K} e^{z_j}}$$
*Ejemplo:* puntajes $(2{,}0;\ 1{,}0;\ 0{,}1)$ dan probabilidades $(0{,}659;\ 0{,}242;\ 0{,}099)$.

**Softmax aparece en todo el curso:** en la última capa de un clasificador de imágenes, en el mecanismo de atención del Transformer (Módulo 12) y en la elección de la siguiente palabra de un modelo de lenguaje (Módulo 13).
"""),
    L(4, 3, "4.3 Matriz de confusión y métricas de clasificación", "lectura", r"""
### La matriz de confusión
| | Predicho: positivo | Predicho: negativo |
|---|---|---|
| **Real: positivo** | Verdadero positivo (VP) | Falso negativo (FN) |
| **Real: negativo** | Falso positivo (FP) | Verdadero negativo (VN) |

### Métricas
| Métrica | Fórmula | Pregunta que responde |
|---|---|---|
| Exactitud (*accuracy*) | $\frac{VP + VN}{\text{total}}$ | ¿Qué fracción acierta? |
| Precisión | $\frac{VP}{VP + FP}$ | De los que marqué como positivos, ¿cuántos lo eran? |
| Sensibilidad (*recall*) | $\frac{VP}{VP + FN}$ | De los positivos reales, ¿cuántos detecté? |
| Especificidad | $\frac{VN}{VN + FP}$ | De los negativos reales, ¿cuántos descarté bien? |
| F1 | $2\,\frac{\text{precisión} \times \text{sensibilidad}}{\text{precisión} + \text{sensibilidad}}$ | Equilibrio entre ambas |

### Ejemplo: detección de fraude
De 10.000 transacciones, 100 son fraude. Un modelo marca 150 como sospechosas, y de ellas 80 son fraude.
- VP = 80, FP = 70, FN = 20, VN = 9.830.
- Exactitud = 99,1%; precisión = 53,3%; sensibilidad = 80%.

La exactitud parece excelente, pero un modelo que no detecte **ningún** fraude tendría 99,0%. Con clases desbalanceadas, la exactitud engaña.

### ¿Qué error es más grave?
Depende del problema, no de la estadística:
- **Tamizaje de cáncer:** un falso negativo puede costar una vida; se privilegia la sensibilidad.
- **Filtro de correo no deseado:** un falso positivo esconde un correo importante; se privilegia la precisión.
- **Auditoría contable:** cada falso positivo cuesta horas de revisión; el balance depende del costo de cada error.
"""),
    L(4, 4, "4.4 El umbral, la curva ROC y el desbalance de clases", "lectura", r"""
### El umbral es una decisión de negocio
El modelo entrega probabilidades; el umbral convierte esas probabilidades en decisiones.
- Umbral bajo (0,2): se marcan más casos, sube la sensibilidad y baja la precisión.
- Umbral alto (0,8): se marcan menos casos, sube la precisión y baja la sensibilidad.

### Curva ROC
Grafica la **sensibilidad** contra la **tasa de falsos positivos** ($1 -$ especificidad) para todos los umbrales posibles.
- Un clasificador al azar sigue la diagonal.
- Un clasificador perfecto pasa por la esquina superior izquierda.

### AUC
El **área bajo la curva ROC** resume la capacidad de discriminar en un número entre 0,5 (azar) y 1 (perfecto). Tiene una lectura sencilla: es la probabilidad de que el modelo asigne un puntaje mayor a un positivo elegido al azar que a un negativo elegido al azar.

| AUC | Orientación |
|---|---|
| 0,5 | No discrimina |
| 0,7 – 0,8 | Aceptable |
| 0,8 – 0,9 | Bueno |
| > 0,9 | Excelente (desconfía si es casi 1: revisa fugas de información) |

### Cuando una clase es rara
- Mirar **precisión, sensibilidad y la curva precisión–sensibilidad**, no solo la exactitud ni la ROC.
- Ponderar las clases en la pérdida (`class_weight="balanced"`).
- Remuestrear: sobremuestrear la clase rara o submuestrear la frecuente, **solo** dentro del conjunto de entrenamiento.
- Elegir el umbral según el costo real de cada tipo de error.

### Calibración
Un modelo está **calibrado** si, de los casos a los que asigna 70% de probabilidad, aproximadamente el 70% resultan positivos. Muchos modelos discriminan bien pero están mal calibrados; si las probabilidades se van a usar para tomar decisiones (primas de seguros, riesgo clínico), hay que calibrarlas.
"""),
    L(4, 5, "4.5 Práctica: clasificar tumores con regresión logística", "practica", SETUP + r"""
### Enunciado
La base *Breast Cancer Wisconsin* (incluida en scikit-learn) tiene 569 tumores descritos por 30 medidas calculadas sobre imágenes de biopsias, clasificados como malignos o benignos.
1. Divide 75/25 y entrena una regresión logística con las variables estandarizadas.
2. Calcula la matriz de confusión, la exactitud, la precisión y la sensibilidad para detectar **malignos**.
3. Calcula el AUC.
4. Baja el umbral a 0,2. ¿Cuántos malignos dejan de escaparse y cuántas falsas alarmas cuesta?

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, roc_auc_score, RocCurveDisplay
import matplotlib.pyplot as plt

datos = load_breast_cancer()
X, y = datos.data, (datos.target == 0).astype(int)        # 1 = maligno
print("Tumores:", len(y), "| malignos:", y.sum(), "| variables:", X.shape[1])

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X_tr, y_tr)
p = modelo.predict_proba(X_te)[:, 1]

for umbral in [0.5, 0.2]:
    pred = (p >= umbral).astype(int)
    vn, fp, fn, vp = confusion_matrix(y_te, pred).ravel()
    print(f"\nUmbral {umbral}: VP={vp} FN={fn} FP={fp} VN={vn}")
    print(f"  exactitud={accuracy_score(y_te, pred):.4f} precisión={precision_score(y_te, pred):.4f} sensibilidad={recall_score(y_te, pred):.4f}")
print("\nAUC:", round(roc_auc_score(y_te, p), 4))

RocCurveDisplay.from_predictions(y_te, p)
plt.plot([0, 1], [0, 1], "--", color="gray"); plt.title("Curva ROC")
plt.show()
```

**Interpretación:** el modelo discrimina muy bien (AUC cercano a 1), algo esperable porque las 30 medidas de la biopsia están muy relacionadas con el diagnóstico. Con el umbral de 0,5 se escapan unos pocos tumores malignos. Al bajar el umbral a 0,2 se detectan más malignos a cambio de algunas falsas alarmas. Qué umbral usar no lo decide el algoritmo: lo decide el costo clínico de cada error. Recuerda que esto es un ejercicio académico: un modelo para uso clínico real exige validación externa, aprobación regulatoria y supervisión médica.
"""),
    quiz(4, 6, "Quiz Módulo 4", [
        Q("La función sigmoide transforma un número real en:", ["Un entero", "Un valor entre 0 y 1", "Un valor entre −1 y 1", "Un vector"], 1, ""),
        Q("En un tamizaje de una enfermedad grave conviene privilegiar:", ["La precisión", "La sensibilidad", "La exactitud", "La especificidad"], 1, ""),
        Q("Con 1% de fraudes, un modelo que nunca predice fraude tiene una exactitud de:", ["1%", "50%", "99%", "0%"], 2, ""),
        Q("Un AUC de 0,5 indica que el modelo:", ["Es perfecto", "No discrimina mejor que el azar", "Tiene 50% de exactitud siempre", "Está calibrado"], 1, ""),
        Q("Softmax convierte un vector de puntajes en:", ["Ceros y unos", "Probabilidades que suman 1", "Pesos", "Distancias"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 5. ALGORITMOS CLÁSICOS
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5 (Básico): Vecinos, Árboles, Agrupamiento y Reducción de Dimensión", [
    L(5, 1, "5.1 k vecinos más cercanos: aprender por parecido", "lectura", r"""
### La idea
Para clasificar un caso nuevo, se buscan los $k$ casos del entrenamiento **más parecidos** y se vota: la clase más frecuente entre ellos es la predicción. Para regresión se promedian sus valores.

No hay "entrenamiento" propiamente dicho: el modelo guarda los datos y hace todo el trabajo al predecir.

### ¿Parecido según qué? La distancia
La más usada es la **euclidiana**:
$$d(\mathbf{a}, \mathbf{b}) = \sqrt{\sum_{j=1}^{p}(a_j - b_j)^2}$$
Si una variable está en millones de pesos y otra en años, la primera domina la distancia. **Hay que estandarizar.**

### El papel de k
| $k$ | Comportamiento |
|---|---|
| 1 | Frontera muy irregular: memoriza, sobreajusta |
| Intermedio | Frontera suave, buen equilibrio |
| Muy grande | Predice casi siempre la clase mayoritaria: subajusta |

### La maldición de la dimensión
En espacios con muchas variables, todos los puntos quedan lejos de todos y las distancias pierden significado. Con 2 variables, 100 datos llenan bien el espacio; con 100 variables harían falta cantidades astronómicas. Por eso k-NN funciona mal con datos crudos de muchas dimensiones, y por eso las redes neuronales aprenden **representaciones** de menor dimensión (embeddings) donde las distancias sí tienen sentido (Módulo 11).

### La misma idea, en grande
Buscar "el vecino más parecido" es exactamente lo que hace un sistema de **búsqueda semántica** o de **RAG** (Módulo 15): convierte la pregunta en un vector y busca los documentos más cercanos.
"""),
    L(5, 2, "5.2 Árboles de decisión y bosques aleatorios", "lectura", r"""
### Un árbol de decisión
Hace preguntas sucesivas del tipo "¿la variable $x_j$ es menor que $c$?" hasta llegar a una hoja con la predicción. Es la forma más parecida a como razona una persona con reglas:
> ¿Ingresos < 2 millones? → sí → ¿Mora previa? → sí → **Alto riesgo**

### ¿Cómo elige cada pregunta?
En cada nodo prueba todas las variables y todos los cortes, y elige el que deja los grupos más **puros**. La impureza se mide con el **índice de Gini**:
$$G = 1 - \sum_{k} p_k^2$$
Un nodo con 50% y 50% tiene $G = 0{,}5$; uno con 100% de una clase tiene $G = 0$.

### Ventajas y problemas
| Ventajas | Problemas |
|---|---|
| Fácil de explicar y de graficar | Un árbol profundo sobreajusta |
| No necesita escalar variables | Es inestable: otra muestra produce otro árbol |
| Capta interacciones y no linealidades | Su desempeño suele ser modesto |

Se controla con la **profundidad máxima** o el **número mínimo de datos por hoja**.

### Bosques aleatorios (Breiman, 2001)
1. Se entrenan cientos de árboles, cada uno con una **muestra bootstrap** de los datos.
2. En cada corte, cada árbol solo puede elegir entre un **subconjunto aleatorio** de variables.
3. La predicción final es el **voto** (o el promedio) de todos los árboles.

Promediar muchos modelos ruidosos y poco correlacionados reduce la varianza: es la **sabiduría de la multitud** aplicada a modelos.

### Boosting
En lugar de árboles independientes, se entrenan árboles **en secuencia**, cada uno corrigiendo los errores del anterior (XGBoost, LightGBM). Con datos tabulares (tablas de clientes, facturas, pacientes), estos métodos siguen siendo, con frecuencia, más precisos que las redes neuronales (Grinsztajn et al., 2022).
"""),
    L(5, 3, "5.3 Agrupamiento con k-medias", "lectura", r"""
### El objetivo
Dividir los datos en $k$ grupos de casos parecidos **sin** tener etiquetas. Se usa para segmentar clientes, agrupar pacientes con perfiles clínicos similares o resumir patrones de consumo.

### El algoritmo (Lloyd, 1957/1982)
1. Elegir $k$ centros al azar.
2. **Asignar** cada dato al centro más cercano.
3. **Actualizar** cada centro como el promedio de los datos asignados.
4. Repetir 2 y 3 hasta que los grupos no cambien.

Minimiza la **inercia**: la suma de las distancias al cuadrado de cada dato a su centro.

### ¿Cuántos grupos?
- **Método del codo:** graficar la inercia contra $k$ y buscar el punto donde deja de bajar con fuerza.
- **Coeficiente de silueta:** mide qué tan cerca está cada dato de su grupo frente al grupo vecino (de −1 a 1).
- **Criterio del negocio:** cinco segmentos que el equipo comercial puede atender valen más que doce estadísticamente óptimos.

### Limitaciones
- Supone grupos más o menos **redondos** y de tamaño parecido.
- Depende de los centros iniciales (se corre varias veces; `k-means++` elige mejores puntos de partida).
- Hay que **estandarizar**.
- Siempre encuentra $k$ grupos, aunque los datos no tengan grupos reales. Un agrupamiento hay que **interpretarlo y validarlo**, no creerlo porque el algoritmo lo produjo.

Alternativas: DBSCAN (grupos de forma arbitraria y detección de ruido), agrupamiento jerárquico, modelos de mezclas gaussianas.
"""),
    L(5, 4, "5.4 Reducción de dimensión con componentes principales", "lectura", r"""
### El problema
Una base puede tener cientos de variables muy correlacionadas: 30 medidas de un tumor, 784 píxeles de una imagen. ¿Se puede resumir esa información en pocas variables nuevas?

### Análisis de componentes principales (PCA)
Busca nuevas variables, los **componentes principales**, que son combinaciones lineales de las originales:
- El primer componente es la dirección en la que los datos **varían más**.
- El segundo es la dirección de mayor variación **perpendicular** al primero, y así sucesivamente.

Matemáticamente son los **vectores propios** de la matriz de covarianzas, y la varianza que explica cada componente es su **valor propio**.

### Cuántos componentes conservar
Se mira la **proporción de varianza explicada** acumulada. Si con 10 componentes se conserva el 95% de la varianza de 64 variables, se puede trabajar con 10.

### Usos
- **Visualizar** datos de muchas dimensiones en un plano.
- **Comprimir:** una imagen de dígito reconstruida con 20 componentes sigue siendo legible.
- **Quitar ruido** y reducir la colinealidad antes de otro modelo.

### PCA y las redes neuronales
PCA es una **compresión lineal**. Un **autoencoder** (Módulo 14) es una red neuronal que aprende a comprimir y reconstruir, pero de forma **no lineal**. Y la idea de representar cada dato con un vector corto que conserva lo esencial es la misma que está detrás de los **embeddings** de palabras y de documentos.

### Cuidado al interpretar
Los componentes son combinaciones de todas las variables y no siempre tienen un significado claro. PCA es sensible a la escala: se estandariza antes, salvo que todas las variables estén en las mismas unidades.
"""),
    L(5, 5, "5.5 Práctica: comparar algoritmos y descubrir grupos", "practica", SETUP + r"""
### Enunciado
La base *Wine* tiene 178 vinos de tres cultivares italianos con 13 medidas químicas.
1. Compara con validación cruzada de 5 particiones: k-NN (con y sin estandarizar), un árbol de decisión de profundidad 3 y un bosque aleatorio.
2. Aplica PCA: ¿cuánta varianza explican los dos primeros componentes?
3. Aplica k-medias con 3 grupos **sin usar las etiquetas** y compara los grupos con los cultivares reales.
4. ¿Cuáles son las 3 variables más importantes para el bosque aleatorio?

```python
import numpy as np
import pandas as pd
from sklearn.datasets import load_wine
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
import matplotlib.pyplot as plt

vino = load_wine()
X, y = vino.data, vino.target
modelos = {
    "k-NN sin estandarizar": KNeighborsClassifier(5),
    "k-NN estandarizado": make_pipeline(StandardScaler(), KNeighborsClassifier(5)),
    "Árbol (profundidad 3)": DecisionTreeClassifier(max_depth=3, random_state=0),
    "Bosque aleatorio": RandomForestClassifier(300, random_state=0),
}
for nombre, m in modelos.items():
    print(f"{nombre:24s} exactitud CV = {cross_val_score(m, X, y, cv=5).mean():.4f}")

Xz = StandardScaler().fit_transform(X)
pca = PCA().fit(Xz)
print("Varianza explicada por PC1 y PC2:", np.round(pca.explained_variance_ratio_[:2], 4), "| acumulada:", round(pca.explained_variance_ratio_[:2].sum(), 4))

km = KMeans(3, n_init=10, random_state=0).fit(Xz)
print("Grupos vs cultivares (índice de Rand ajustado):", round(adjusted_rand_score(y, km.labels_), 4))
print(pd.crosstab(y, km.labels_, rownames=["cultivar"], colnames=["grupo"]))

bosque = modelos["Bosque aleatorio"].fit(X, y)
imp = pd.Series(bosque.feature_importances_, index=vino.feature_names).sort_values(ascending=False)
print("Variables más importantes:\n", imp.head(3).round(4))

Z = pca.transform(Xz)[:, :2]
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].scatter(Z[:, 0], Z[:, 1], c=y, cmap="viridis", s=20); ax[0].set_title("Cultivares reales")
ax[1].scatter(Z[:, 0], Z[:, 1], c=km.labels_, cmap="plasma", s=20); ax[1].set_title("Grupos de k-medias (sin etiquetas)")
for a in ax: a.set_xlabel("PC1"); a.set_ylabel("PC2")
plt.show()
```

**Interpretación:** k-NN sin estandarizar es mucho peor porque una sola variable (la prolina, con valores en cientos) domina la distancia; al estandarizar mejora de forma drástica. El bosque aleatorio es el más preciso y además informa qué variables pesan más. Con solo dos componentes principales ya se distinguen los tres cultivares, y k-medias, sin ver ninguna etiqueta, encuentra grupos que coinciden casi por completo con ellos: aquí la estructura de los datos es real. No siempre es así; un agrupamiento siempre hay que validarlo.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("Con k = 1, el clasificador de vecinos tiende a:", ["Subajustar", "Sobreajustar", "Predecir siempre la clase mayoritaria", "No necesitar datos"], 1, ""),
        Q("Un bosque aleatorio reduce el sobreajuste de los árboles porque:", ["Usa un solo árbol muy profundo", "Promedia muchos árboles distintos", "No usa datos", "Estandariza las variables"], 1, ""),
        Q("k-medias es un método de aprendizaje:", ["Supervisado", "No supervisado", "Por refuerzo", "Autosupervisado"], 1, ""),
        Q("El primer componente principal es la dirección de:", ["Menor varianza", "Mayor varianza", "Mayor correlación con y", "Mayor media"], 1, ""),
        Q("Antes de aplicar k-NN o k-medias conviene:", ["Elevar al cuadrado las variables", "Estandarizar las variables", "Eliminar la mitad de los datos", "Usar solo variables categóricas"], 1, ""),
    ]),
])

MODULES = [M1, M2, M3, M4, M5]
