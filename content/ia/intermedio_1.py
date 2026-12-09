"""Nivel intermedio (I): Módulos 6 a 8 (la neurona, las capas y cómo aprende una red)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 6. LA NEURONA ARTIFICIAL
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6 (Intermedio): La Neurona Artificial", [
    L(6, 1, "6.1 De la neurona biológica a la neurona artificial", "lectura", r"""
### La inspiración biológica
Una neurona del cerebro recibe señales de otras neuronas a través de las **dendritas**; las conexiones (**sinapsis**) tienen distinta fuerza. Si la estimulación total supera un umbral, la neurona "dispara" un impulso por el **axón** hacia otras neuronas. El cerebro humano tiene unos 86.000 millones de neuronas (Azevedo et al., 2009) y del orden de $10^{14}$ sinapsis.

### La neurona artificial
| Biológica | Artificial |
|---|---|
| Señales de entrada | Entradas $x_1, \dots, x_n$ |
| Fuerza de cada sinapsis | Pesos $w_1, \dots, w_n$ |
| Umbral de disparo | Sesgo $b$ |
| Suma de estímulos | $z = w_1x_1 + \cdots + w_nx_n + b$ |
| Disparo o no disparo | Función de activación $a = f(z)$ |

$$a = f\left(\sum_{i=1}^{n} w_i x_i + b\right) = f(\mathbf{w}^\top\mathbf{x} + b)$$

### Lo que la analogía no dice
La neurona artificial es una **abstracción matemática muy simplificada**. Las neuronas reales tienen dinámica temporal, química, plasticidad y una complejidad que ninguna red actual reproduce. Las redes neuronales profundas tomaron la inspiración inicial, pero hoy se desarrollan como **matemática y estadística aplicadas**, no como modelos del cerebro.

### Un ejemplo numérico
Una neurona que evalúa si aprobar un crédito, con dos entradas estandarizadas: ingresos $x_1 = 1{,}2$ y endeudamiento $x_2 = 0{,}8$. Pesos $w_1 = 1{,}5$, $w_2 = -2{,}0$ y sesgo $b = 0{,}3$:
$$z = 1{,}5 \times 1{,}2 - 2{,}0 \times 0{,}8 + 0{,}3 = 0{,}5$$
Con activación sigmoide, $a = \sigma(0{,}5) = 0{,}622$. Los pesos dicen lo que la neurona "aprendió": los ingresos empujan hacia aprobar y el endeudamiento hacia rechazar.
"""),
    L(6, 2, "6.2 El perceptrón de Rosenblatt y cómo aprende", "lectura", r"""
### El perceptrón (1958)
Usa la **función escalón** como activación:
$$\hat{y} = \begin{cases} 1 & \text{si } \mathbf{w}^\top\mathbf{x} + b > 0 \\ 0 & \text{si no} \end{cases}$$

### La regla de aprendizaje
Para cada ejemplo $(\mathbf{x}, y)$:
$$w_i \leftarrow w_i + \eta\,(y - \hat{y})\,x_i \qquad b \leftarrow b + \eta\,(y - \hat{y})$$
- Si acierta, $(y - \hat{y}) = 0$ y nada cambia.
- Si debía decir 1 y dijo 0, los pesos se mueven **hacia** $\mathbf{x}$.
- Si debía decir 0 y dijo 1, se alejan.

### Ejemplo: aprender la compuerta lógica Y (AND)
| $x_1$ | $x_2$ | $y$ |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

Una solución es $w_1 = w_2 = 1$, $b = -1{,}5$: solo cuando ambas entradas valen 1 la suma ($0{,}5$) supera cero. El perceptrón encuentra pesos así por sí solo, en unas pocas pasadas por los datos (**épocas**).

### El teorema de convergencia
Si las clases se pueden separar con una recta (son **linealmente separables**), el perceptrón encuentra una frontera que las separa en un número finito de pasos (Novikoff, 1962). Si no lo son, nunca deja de cambiar los pesos.

### Geometría
Los pesos definen una recta $w_1x_1 + w_2x_2 + b = 0$: de un lado la neurona dice 1, del otro dice 0. El vector $\mathbf{w}$ es perpendicular a esa recta y apunta hacia la región del 1; el sesgo la desplaza.
"""),
    L(6, 3, "6.3 Funciones de activación", "lectura", r"""
### ¿Para qué sirven?
Sin una activación no lineal, apilar capas no sirve de nada: una combinación lineal de combinaciones lineales sigue siendo lineal. **La activación es lo que permite a una red aprender curvas, interacciones y fronteras complejas.**

### Las más usadas
| Función | Fórmula | Rango | Uso |
|---|---|---|---|
| Escalón | $1$ si $z > 0$, si no $0$ | $\{0, 1\}$ | Perceptrón histórico; no sirve con gradientes |
| Sigmoide | $\frac{1}{1 + e^{-z}}$ | $(0, 1)$ | Salida de clasificación binaria |
| Tangente hiperbólica | $\tanh z$ | $(-1, 1)$ | Redes recurrentes clásicas |
| ReLU | $\max(0, z)$ | $[0, \infty)$ | Capas ocultas: la opción por defecto |
| Leaky ReLU | $\max(0{,}01z, z)$ | $(-\infty, \infty)$ | Evita neuronas "muertas" |
| GELU / SiLU | $z\,\Phi(z)$ / $z\,\sigma(z)$ | $\approx(-0{,}2, \infty)$ | Transformers modernos |
| Softmax | $\frac{e^{z_k}}{\sum_j e^{z_j}}$ | Probabilidades | Salida con varias clases |

### El problema del gradiente que se desvanece
La derivada de la sigmoide es $\sigma(z)(1 - \sigma(z))$, que vale como máximo **0,25**. En una red de 10 capas, el gradiente se multiplica por números menores que 0,25 muchas veces y llega casi en cero a las primeras capas: esas capas no aprenden. Este problema frenó las redes profundas durante años.

### Por qué ReLU cambió las cosas
La derivada de ReLU es **1** cuando $z > 0$: el gradiente pasa sin encogerse. Además es barata de calcular. Glorot, Bordes y Bengio (2011) y Krizhevsky et al. (2012, AlexNet) mostraron que con ReLU las redes profundas se entrenaban mucho más rápido.

Su defecto: si $z < 0$ para todos los datos, la neurona queda "muerta" (gradiente cero para siempre). Leaky ReLU y GELU suavizan ese problema.
"""),
    L(6, 4, "6.4 El límite de una sola neurona: el problema XOR", "lectura", r"""
### La compuerta O exclusivo (XOR)
| $x_1$ | $x_2$ | XOR |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Vale 1 cuando las entradas son **distintas**. Si se dibujan los cuatro puntos, los unos están en una diagonal y los ceros en la otra: **ninguna recta los separa**.

### La crítica de Minsky y Papert (1969)
En su libro *Perceptrons* demostraron con rigor que un perceptrón de una sola capa no puede representar funciones como XOR. La conclusión se leyó como si las redes neuronales no tuvieran futuro, y la financiación cayó durante más de una década.

### La salida: agregar una capa oculta
XOR se puede escribir como una combinación de funciones que sí son lineales:
$$\text{XOR}(x_1, x_2) = \text{Y}\big(\text{O}(x_1, x_2),\ \text{NO-Y}(x_1, x_2)\big)$$
1. Una neurona oculta calcula **O** (alguna entrada es 1).
2. Otra neurona oculta calcula **NO-Y** (no son ambas 1).
3. La neurona de salida calcula **Y** de las dos anteriores.

La capa oculta **transforma el espacio**: en las coordenadas nuevas $(h_1, h_2)$ los puntos sí quedan separados por una recta.

### La lección general
Cada capa crea una **nueva representación** de los datos en la que el problema se vuelve más fácil. En una red que reconoce rostros, las primeras capas detectan bordes, las siguientes formas, después partes de la cara y al final identidades (Zeiler y Fergus, 2014). Esa idea, aprender representaciones por capas, es la esencia del **aprendizaje profundo**.

Lo que faltaba en 1969 era una forma de **entrenar** las capas ocultas. Esa forma, la retropropagación, se popularizó en 1986 (Módulo 8).
"""),
    L(6, 5, "6.5 Práctica: programar un perceptrón desde cero", "practica", SETUP + r"""
### Enunciado
1. Programa el perceptrón con la regla de 6.2 ($\eta = 0{,}1$, pesos iniciales en cero) y entrénalo para las compuertas Y (AND), O (OR) y XOR durante un máximo de 50 épocas.
2. ¿En cuántas épocas aprende AND y OR? ¿Qué porcentaje logra acertar en XOR?
3. Calcula la salida de la neurona del crédito de 6.1 ($w = (1{,}5;\ -2{,}0)$, $b = 0{,}3$, $x = (1{,}2;\ 0{,}8)$) con activación sigmoide, tanh y ReLU.
4. Resuelve XOR con una red de dos capas con pesos escritos a mano.

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
compuertas = {"AND": np.array([0, 0, 0, 1]), "OR": np.array([0, 1, 1, 1]), "XOR": np.array([0, 1, 1, 0])}

def perceptron(X, y, eta=0.1, max_epocas=50):
    w, b = np.zeros(X.shape[1]), 0.0
    for epoca in range(1, max_epocas + 1):
        errores = 0
        for xi, yi in zip(X, y):
            y_hat = int(w @ xi + b > 0)
            w += eta * (yi - y_hat) * xi
            b += eta * (yi - y_hat)
            errores += int(yi != y_hat)
        if errores == 0:
            return w, b, epoca
    return w, b, None

for nombre, y in compuertas.items():
    w, b, ep = perceptron(X, y)
    acierto = np.mean((X @ w + b > 0).astype(int) == y)
    print(f"{nombre:3s}: pesos = {np.round(w, 2)}, sesgo = {b:.2f}, épocas = {ep}, aciertos = {100 * acierto:.0f}%")

w, b, x = np.array([1.5, -2.0]), 0.3, np.array([1.2, 0.8])
z = w @ x + b
print(f"\nNeurona del crédito: z = {z:.3f} | sigmoide = {1 / (1 + np.exp(-z)):.4f} | tanh = {np.tanh(z):.4f} | ReLU = {max(0, z):.3f}")

escalon = lambda v: (v > 0).astype(int)
W1 = np.array([[1, -1], [1, -1]]); b1 = np.array([-0.5, 1.5])   # columnas: O y NO-Y
w2 = np.array([1, 1]); b2 = -1.5                                  # Y
H = escalon(X @ W1 + b1)
print("\nCapa oculta (O, NO-Y):\n", H)
print("Salida de la red de dos capas:", escalon(H @ w2 + b2), "| XOR real:", compuertas["XOR"])
```

**Interpretación:** el perceptrón aprende AND y OR en pocas épocas porque son linealmente separables. Con XOR nunca converge: sus pesos oscilan y el mejor estado al que llega no acierta los cuatro casos. Sin embargo, con dos capas y pesos bien elegidos, XOR se resuelve exactamente: la capa oculta convierte los cuatro puntos en una representación donde una sola neurona sí puede separarlos. En el Módulo 8 la red encontrará esos pesos por sí sola.
"""),
    quiz(6, 6, "Quiz Módulo 6", [
        Q("En una neurona artificial, la salida se calcula como:", ["f(w · x + b)", "w + x + b", "x / w", "max(x)"], 0, ""),
        Q("Sin funciones de activación no lineales, una red de muchas capas equivale a:", ["Un árbol de decisión", "Un modelo lineal", "Una red recurrente", "Un modelo de lenguaje"], 1, ""),
        Q("La derivada máxima de la función sigmoide es:", ["1", "0,5", "0,25", "0"], 2, ""),
        Q("El problema XOR no lo puede resolver un perceptrón de una capa porque:", ["Tiene demasiados datos", "Las clases no son linealmente separables", "Usa la función escalón", "Tiene pesos negativos"], 1, ""),
        Q("La activación más usada en capas ocultas de redes modernas es:", ["Escalón", "ReLU o variantes como GELU", "Softmax", "Identidad"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7. REDES MULTICAPA
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7 (Intermedio): Redes Neuronales Multicapa", [
    L(7, 1, "7.1 Arquitectura: capas de entrada, ocultas y de salida", "lectura", r"""
### Una red de alimentación hacia adelante (perceptrón multicapa, MLP)
- **Capa de entrada:** recibe las características. No calcula nada; tiene tantas "neuronas" como variables.
- **Capas ocultas:** cada neurona recibe **todas** las salidas de la capa anterior (capa *densa* o totalmente conectada) y aplica su activación.
- **Capa de salida:** entrega la predicción. Su activación depende del problema.

| Problema | Neuronas de salida | Activación de salida | Pérdida |
|---|---|---|---|
| Regresión | 1 | Identidad | Error cuadrático |
| Clasificación binaria | 1 | Sigmoide | Entropía cruzada binaria |
| $K$ clases | $K$ | Softmax | Entropía cruzada |

### Ancho y profundidad
- **Ancho:** número de neuronas por capa.
- **Profundidad:** número de capas ocultas. "Profundo" se refiere a esto.

### Contar parámetros
Una capa densa que pasa de $n_{\text{entrada}}$ a $n_{\text{salida}}$ neuronas tiene
$$n_{\text{entrada}} \times n_{\text{salida}} + n_{\text{salida}}$$
parámetros: un peso por conexión y un sesgo por neurona.

*Ejemplo:* una red para dígitos de $28 \times 28 = 784$ píxeles, con capas ocultas de 128 y 64 neuronas y 10 salidas:
| Capa | Cálculo | Parámetros |
|---|---|---|
| 784 → 128 | $784 \times 128 + 128$ | 100.480 |
| 128 → 64 | $128 \times 64 + 64$ | 8.256 |
| 64 → 10 | $64 \times 10 + 10$ | 650 |
| **Total** | | **109.386** |

Más de cien mil números que la red tiene que aprender con los datos. Un modelo de lenguaje grande tiene **cientos de miles de veces** más.
"""),
    L(7, 2, "7.2 La propagación hacia adelante en notación matricial", "lectura", r"""
### Una capa es una multiplicación de matrices
Para un lote de $m$ ejemplos, con entradas $X$ de tamaño $m \times n$:
$$Z^{[1]} = X\,W^{[1]} + \mathbf{b}^{[1]} \qquad A^{[1]} = f(Z^{[1]})$$
$$Z^{[2]} = A^{[1]}\,W^{[2]} + \mathbf{b}^{[2]} \qquad \hat{Y} = g(Z^{[2]})$$
- $W^{[1]}$ tiene tamaño $n \times h$ (entradas × neuronas ocultas).
- Cada fila de $A^{[1]}$ es la **representación oculta** de un ejemplo.

Es la regresión matricial del Módulo 3 ($X\boldsymbol{\beta}$), con muchas salidas a la vez y una función no lineal después. **Una red neuronal es una cadena de regresiones con funciones no lineales entre ellas.**

### Ejemplo numérico pequeño
Una entrada $\mathbf{x} = (1, 2)$, una capa oculta de 2 neuronas con ReLU y una salida lineal:
$$W^{[1]} = \begin{pmatrix} 0{,}5 & -1 \\ 0{,}25 & 1 \end{pmatrix},\ \mathbf{b}^{[1]} = (0, -0{,}5) \qquad \mathbf{w}^{[2]} = (2, 1),\ b^{[2]} = 0{,}1$$
1. $\mathbf{z}^{[1]} = (1 \times 0{,}5 + 2 \times 0{,}25,\ 1 \times (-1) + 2 \times 1) + (0, -0{,}5) = (1{,}0;\ 0{,}5)$
2. $\mathbf{a}^{[1]} = \text{ReLU}(1{,}0;\ 0{,}5) = (1{,}0;\ 0{,}5)$
3. $\hat{y} = 2 \times 1{,}0 + 1 \times 0{,}5 + 0{,}1 = 2{,}6$

### Por qué las GPU
Una red procesa lotes de cientos de ejemplos multiplicando matrices grandes. Las GPU tienen miles de núcleos que hacen esas multiplicaciones en paralelo. Entrenar en una GPU puede ser decenas o cientos de veces más rápido que en un procesador convencional, y por eso el hardware se volvió parte central de la carrera de la IA.
"""),
    L(7, 3, "7.3 Qué aprenden las capas ocultas", "lectura", r"""
### Cada neurona ReLU dibuja un pliegue
Una neurona oculta con ReLU vale cero a un lado de una recta y crece linealmente al otro. Al combinar muchas de esas "rampas", la red construye funciones **por tramos** capaces de aproximar curvas y fronteras complejas.
- Con 2 neuronas ocultas se pueden combinar 2 rectas.
- Con 50, la frontera puede rodear regiones de casi cualquier forma.

### El teorema de aproximación universal
Una red con **una sola capa oculta** y suficientes neuronas puede aproximar tanto como se quiera cualquier función continua en una región acotada (Cybenko, 1989; Hornik, 1991).

Lo que el teorema **no** dice:
- cuántas neuronas hacen falta (pueden ser absurdamente muchas),
- que el entrenamiento vaya a encontrar esos pesos,
- que la red vaya a generalizar bien con datos nuevos.

### ¿Por qué entonces redes profundas?
Para muchas funciones, una red **profunda** necesita exponencialmente menos neuronas que una red ancha y poco profunda (Telgarsky, 2016). La profundidad permite **componer** conceptos: bordes → formas → partes → objetos. Cada capa reutiliza lo que calculó la anterior.

### Representaciones
La salida de una capa oculta es un vector que **representa** al ejemplo de una manera útil para la tarea. Dos imágenes de gatos muy distintas en píxeles pueden quedar muy cerca en la representación de la penúltima capa. Esa idea, aprender buenas representaciones, conecta con los embeddings (Módulo 11) y con todo lo que hacen los modelos de lenguaje.
"""),
    L(7, 4, "7.4 Hiperparámetros de la arquitectura", "lectura", r"""
### Parámetros e hiperparámetros
- **Parámetros:** los pesos y sesgos; los aprende el entrenamiento.
- **Hiperparámetros:** decisiones que toma quien diseña la red antes de entrenar.

| Hiperparámetro | Efecto |
|---|---|
| Número de capas ocultas | Capacidad de componer conceptos |
| Neuronas por capa | Capacidad de cada representación |
| Activación | ReLU por defecto en capas ocultas |
| Tasa de aprendizaje | El más importante para el entrenamiento (Módulo 9) |
| Tamaño del lote | Ruido del gradiente y uso de memoria |
| Épocas | Cuántas veces se recorren los datos |
| Regularización | Control del sobreajuste |

### Cómo elegirlos
- Empezar con una arquitectura estándar para el tipo de dato: redes densas para tablas, convolucionales para imágenes (Módulo 10), Transformers para texto (Módulo 12).
- Probar combinaciones con un conjunto de **validación**: búsqueda en malla, búsqueda aleatoria (Bergstra y Bengio, 2012, mostraron que suele ser más eficiente) u optimización bayesiana.
- Una regla práctica: comenzar con una red **capaz de sobreajustar** el entrenamiento y luego regularizarla.

### Datos tabulares: una advertencia
Para tablas típicas de una empresa (clientes, facturas, pacientes), las redes densas rara vez superan a un bosque aleatorio o a un *gradient boosting* bien ajustado, y son más difíciles de entrenar y de explicar (Grinsztajn, Oyallon y Varoquaux, 2022). Las redes neuronales brillan en datos **no estructurados**: imágenes, audio y texto.
"""),
    L(7, 5, "7.5 Práctica: propagación hacia adelante y fronteras de decisión", "practica", SETUP + r"""
### Enunciado
1. Programa la propagación hacia adelante del ejemplo de 7.2 y comprueba que la salida es 2,6.
2. Cuenta los parámetros de una red 784 → 128 → 64 → 10.
3. Con los datos `make_moons` (dos medias lunas entrelazadas), entrena redes con una capa oculta de 1, 3, 10 y 50 neuronas y compara la exactitud en datos de prueba con la de una regresión logística.

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import LogisticRegression

relu = lambda z: np.maximum(0, z)
x = np.array([1.0, 2.0])
W1 = np.array([[0.5, -1.0], [0.25, 1.0]]); b1 = np.array([0.0, -0.5])
w2 = np.array([2.0, 1.0]); b2 = 0.1
z1 = x @ W1 + b1; a1 = relu(z1)
print("z1 =", z1, "| a1 =", a1, "| salida =", round(a1 @ w2 + b2, 4))

capas = [784, 128, 64, 10]
params = [n_in * n_out + n_out for n_in, n_out in zip(capas[:-1], capas[1:])]
print("Parámetros por capa:", params, "| total:", sum(params))

X, y = make_moons(n_samples=600, noise=0.2, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)
print("\nRegresión logística: exactitud de prueba =", round(LogisticRegression().fit(X_tr, y_tr).score(X_te, y_te), 4))

xx, yy = np.meshgrid(np.linspace(-1.7, 2.7, 200), np.linspace(-1.3, 1.8, 200))
fig, axes = plt.subplots(1, 4, figsize=(15, 3.4))
for ax, h in zip(axes, [1, 3, 10, 50]):
    red = MLPClassifier(hidden_layer_sizes=(h,), activation="relu", learning_rate_init=0.01, max_iter=3000, random_state=3).fit(X_tr, y_tr)
    print(f"Red con {h:2d} neuronas ocultas: exactitud de prueba = {red.score(X_te, y_te):.4f}")
    Z = red.predict_proba(np.c_[xx.ravel(), yy.ravel()])[:, 1].reshape(xx.shape)
    ax.contourf(xx, yy, Z, levels=20, cmap="RdBu", alpha=0.6)
    ax.scatter(X_te[:, 0], X_te[:, 1], c=y_te, cmap="RdBu", edgecolor="k", s=12)
    ax.set_title(f"{h} neuronas ocultas")
plt.show()
```

**Interpretación:** con una sola neurona oculta la red solo puede trazar una frontera recta y obtiene exactamente lo mismo que la regresión logística. Con 3 neuronas la frontera empieza a doblarse, pero todavía no lo suficiente para mejorar la exactitud. Con 10 neuronas la frontera sigue la forma de las lunas y la exactitud salta a cerca de 94%; con 50 ya no mejora: el ruido de los datos pone un límite, y más capacidad solo aumenta el riesgo de sobreajustar. Observa cómo la frontera está hecha de tramos rectos: son los pliegues de las neuronas ReLU.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("Una capa densa que conecta 100 entradas con 20 neuronas tiene:", ["120 parámetros", "2.000 parámetros", "2.020 parámetros", "2.100 parámetros"], 2, "100 × 20 + 20 = 2.020."),
        Q("Para clasificar en 10 clases, la capa de salida usa normalmente:", ["1 neurona lineal", "10 neuronas con softmax", "10 neuronas ReLU", "2 neuronas sigmoide"], 1, ""),
        Q("El teorema de aproximación universal garantiza que:", ["Toda red generaliza bien", "Una capa oculta suficientemente ancha puede aproximar funciones continuas", "El entrenamiento siempre converge", "Las redes profundas son innecesarias"], 1, ""),
        Q("El número de neuronas por capa es un ejemplo de:", ["Parámetro", "Hiperparámetro", "Dato de entrada", "Gradiente"], 1, ""),
        Q("En datos tabulares de una empresa, frente a las redes densas, los métodos de árboles con boosting:", ["Nunca funcionan", "Suelen ser igual o más precisos", "No se pueden usar", "Requieren GPU"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8. CÓMO APRENDE UNA RED: RETROPROPAGACIÓN
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8 (Intermedio): Cómo Aprende una Red: Pérdida, Gradiente y Retropropagación", [
    L(8, 1, "8.1 El ciclo de entrenamiento", "lectura", r"""
### Cuatro pasos que se repiten millones de veces
1. **Propagación hacia adelante:** con los pesos actuales, calcular la predicción $\hat{y}$.
2. **Pérdida:** medir qué tan lejos está $\hat{y}$ de la respuesta correcta $y$.
3. **Propagación hacia atrás (retropropagación):** calcular cuánto contribuyó cada peso a la pérdida, es decir, el gradiente $\partial L/\partial w$ de cada peso.
4. **Actualización:** mover cada peso un poco en contra de su gradiente:
$$w \leftarrow w - \eta\,\frac{\partial L}{\partial w}$$

Un recorrido completo por todos los datos es una **época**. Una red pequeña puede entrenarse con decenas de épocas; un modelo de lenguaje grande ve su corpus de entrenamiento apenas una o pocas veces, pero con billones de tokens.

### Las piezas que ya conocemos
| Pieza | Dónde la vimos |
|---|---|
| Combinación lineal $XW + b$ | Regresión (Módulo 3) |
| Activación sigmoide y softmax | Clasificación (Módulo 4) |
| Pérdida: error cuadrático o entropía cruzada | Módulos 3 y 4 |
| Descenso del gradiente | Módulo 3 |

Lo único nuevo es **cómo calcular el gradiente** de una función compuesta de muchas capas. Eso es la retropropagación.

### Inicialización
Si todos los pesos empiezan en cero, todas las neuronas de una capa calculan lo mismo y reciben el mismo gradiente: nunca se diferencian (**simetría**). Por eso se inicializan con valores aleatorios pequeños, escalados según el tamaño de la capa: inicialización de Glorot/Xavier para tanh y sigmoide, de He para ReLU.
"""),
    L(8, 2, "8.2 La regla de la cadena", "lectura", r"""
### Derivar funciones compuestas
Si $y = f(g(x))$, la derivada es el producto de las derivadas de cada eslabón:
$$\frac{dy}{dx} = \frac{dy}{dg}\cdot\frac{dg}{dx}$$

*Ejemplo:* $y = (3x + 1)^2$. Con $g = 3x + 1$: $\frac{dy}{dg} = 2g$ y $\frac{dg}{dx} = 3$, así que $\frac{dy}{dx} = 6(3x + 1)$. En $x = 1$: $\frac{dy}{dx} = 24$.

### Una red es una función compuesta
Para una neurona con activación sigmoide y pérdida cuadrática:
$$z = wx + b \ \longrightarrow\ a = \sigma(z) \ \longrightarrow\ L = (a - y)^2$$
$$\frac{\partial L}{\partial w} = \underbrace{\frac{\partial L}{\partial a}}_{2(a - y)}\cdot\underbrace{\frac{\partial a}{\partial z}}_{\sigma(z)(1 - \sigma(z))}\cdot\underbrace{\frac{\partial z}{\partial w}}_{x}$$

### Ejemplo numérico
$x = 2$, $w = 0{,}5$, $b = 0$, $y = 1$:
1. $z = 1$, $a = \sigma(1) = 0{,}731$, $L = (0{,}731 - 1)^2 = 0{,}072$.
2. $\frac{\partial L}{\partial a} = 2(0{,}731 - 1) = -0{,}538$.
3. $\frac{\partial a}{\partial z} = 0{,}731 \times 0{,}269 = 0{,}197$.
4. $\frac{\partial z}{\partial w} = x = 2$.
5. $\frac{\partial L}{\partial w} = -0{,}538 \times 0{,}197 \times 2 = -0{,}212$.

El gradiente es negativo: **aumentar** $w$ reduce la pérdida. Con $\eta = 1$, el nuevo peso es $0{,}5 + 0{,}212 = 0{,}712$, y la predicción sube hacia 1.

### La intuición
El gradiente de un peso es la respuesta a la pregunta: *si muevo un poquito este peso, ¿cuánto y en qué sentido cambia el error?* La regla de la cadena permite responderla para cada uno de los millones de pesos de una red.
"""),
    L(8, 3, "8.3 Retropropagación: el error viaja hacia atrás", "lectura", r"""
### El algoritmo (Rumelhart, Hinton y Williams, 1986)
Calcular el gradiente de cada peso por separado sería carísimo. La retropropagación reutiliza cálculos: empieza por la salida y va hacia atrás, capa por capa.

Para una red con una capa oculta, salida sigmoide y entropía cruzada (con $m$ ejemplos):
1. **Error en la salida:** $\delta^{[2]} = \hat{\mathbf{y}} - \mathbf{y}$ (la combinación sigmoide + entropía cruzada da esta fórmula tan simple).
2. **Gradientes de la capa de salida:**
$$\frac{\partial L}{\partial W^{[2]}} = \frac{1}{m}(A^{[1]})^\top\delta^{[2]} \qquad \frac{\partial L}{\partial \mathbf{b}^{[2]}} = \frac{1}{m}\sum \delta^{[2]}$$
3. **El error se reparte hacia la capa oculta**, según los pesos que conectan cada neurona con la salida y la derivada de su activación:
$$\delta^{[1]} = \left(\delta^{[2]}(W^{[2]})^\top\right) \odot f'(Z^{[1]})$$
4. **Gradientes de la capa oculta:**
$$\frac{\partial L}{\partial W^{[1]}} = \frac{1}{m}X^\top\delta^{[1]} \qquad \frac{\partial L}{\partial \mathbf{b}^{[1]}} = \frac{1}{m}\sum \delta^{[1]}$$

$\odot$ es el producto elemento a elemento. Para ReLU, $f'(z) = 1$ si $z > 0$ y $0$ si no.

### Cuánto cuesta
Una pasada hacia atrás cuesta aproximadamente **el doble** de una hacia adelante, sin importar cuántos pesos haya. Esa eficiencia es lo que hace posible entrenar redes con miles de millones de parámetros.

### Diferenciación automática
Nadie escribe estas fórmulas a mano en la práctica. PyTorch, TensorFlow y JAX registran las operaciones de la propagación hacia adelante y aplican la regla de la cadena automáticamente (**autodiff**). Pero entender qué calculan es lo que permite diagnosticar por qué una red no aprende.

### Verificar el gradiente
Un gradiente programado a mano se comprueba con diferencias finitas:
$$\frac{\partial L}{\partial w} \approx \frac{L(w + \epsilon) - L(w - \epsilon)}{2\epsilon}, \quad \epsilon \approx 10^{-5}$$
Si ambos valores coinciden hasta varios decimales, la retropropagación está bien programada.
"""),
    L(8, 4, "8.4 La superficie de pérdida y la tasa de aprendizaje", "lectura", r"""
### Un paisaje en millones de dimensiones
La pérdida es una función de todos los pesos. En la regresión lineal esa función es un **tazón** con un único mínimo. En una red neuronal el paisaje es irregular: tiene muchos mínimos locales, mesetas y **puntos de silla** (mínimo en unas direcciones, máximo en otras).

### ¿Por qué funciona entonces?
- En espacios de muchísimas dimensiones, la mayoría de los puntos críticos son **puntos de silla**, no mínimos malos, y el ruido del gradiente estocástico ayuda a escapar de ellos (Dauphin et al., 2014).
- Para redes grandes, muchos mínimos locales tienen pérdidas parecidas y generalizan de forma similar (Choromanska et al., 2015).
- No se busca el mínimo global: se busca un punto con **baja pérdida de validación**.

### La tasa de aprendizaje es el hiperparámetro más importante
| Síntoma en la curva de pérdida | Causa probable |
|---|---|
| Baja muy lento | $\eta$ demasiado pequeña |
| Baja rápido y se estabiliza | $\eta$ adecuada |
| Oscila o sube | $\eta$ demasiado grande |
| Aparece `NaN` | $\eta$ enorme o gradientes que explotan |

### Programación de la tasa de aprendizaje
En la práctica se cambia $\eta$ durante el entrenamiento:
- **Calentamiento (*warm-up*):** empezar con $\eta$ pequeña e ir subiendo, para no desestabilizar la red al principio.
- **Decaimiento:** bajar $\eta$ a medida que avanza el entrenamiento (por pasos o en forma de coseno) para afinar cerca del mínimo.

Los modelos de lenguaje grandes se entrenan casi siempre con calentamiento seguido de decaimiento.
"""),
    L(8, 5, "8.5 Práctica: retropropagación programada desde cero", "practica", SETUP + r"""
### Enunciado
1. Programa una red 2 → 4 → 1 (tanh en la capa oculta, sigmoide en la salida, entropía cruzada) y entrénala con descenso del gradiente para resolver XOR.
2. Verifica un gradiente de la retropropagación contra la aproximación por diferencias finitas.
3. Grafica la pérdida a lo largo de las épocas para tres tasas de aprendizaje: 0,05; 0,5 y 5.

```python
import numpy as np
import matplotlib.pyplot as plt

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
y = np.array([[0], [1], [1], [0]], float)
sig = lambda z: 1 / (1 + np.exp(-z))

def iniciar(semilla=3):
    r = np.random.default_rng(semilla)
    return {"W1": r.normal(0, 1, (2, 4)), "b1": np.zeros(4), "W2": r.normal(0, 1, (4, 1)), "b2": np.zeros(1)}

def adelante(p, X):
    A1 = np.tanh(X @ p["W1"] + p["b1"])
    return A1, sig(A1 @ p["W2"] + p["b2"])

def perdida(p):
    _, Y = adelante(p, X)
    return -np.mean(y * np.log(Y) + (1 - y) * np.log(1 - Y))

def atras(p):
    m = len(X)
    A1, Y = adelante(p, X)
    d2 = Y - y                                    # error de la salida
    d1 = (d2 @ p["W2"].T) * (1 - A1 ** 2)         # error repartido a la capa oculta (derivada de tanh)
    return {"W2": A1.T @ d2 / m, "b2": d2.mean(0), "W1": X.T @ d1 / m, "b1": d1.mean(0)}

p = iniciar(); g = atras(p); eps = 1e-5
p["W1"][0, 1] += eps; Lmas = perdida(p); p["W1"][0, 1] -= 2 * eps; Lmenos = perdida(p); p["W1"][0, 1] += eps
print(f"Gradiente de W1[0,1]: retropropagación = {g['W1'][0, 1]:.8f} | diferencias finitas = {(Lmas - Lmenos) / (2 * eps):.8f}")

for eta in [0.05, 0.5, 5.0]:
    p, hist = iniciar(), []
    for epoca in range(3000):
        g = atras(p)
        for k in p:
            p[k] -= eta * g[k]
        hist.append(perdida(p))
    _, Y = adelante(p, X)
    print(f"η = {eta}: pérdida final = {hist[-1]:.5f} | salidas = {np.round(Y.ravel(), 3)}")
    plt.plot(hist, label=f"η = {eta}")
plt.yscale("log"); plt.xlabel("Época"); plt.ylabel("Entropía cruzada"); plt.legend(); plt.title("Aprendiendo XOR")
plt.show()
```

**Interpretación:** la retropropagación y las diferencias finitas coinciden en todos los decimales mostrados: las fórmulas de 8.3 están bien programadas. Con una tasa de aprendizaje adecuada la red aprende XOR sola: las salidas se acercan a 0, 1, 1, 0, sin que nadie le diga qué representación construir en la capa oculta. Con $\eta = 0{,}05$ también aprende, pero mucho más despacio; con $\eta = 5$ baja rapidísimo en este problema tan pequeño, aunque en redes grandes una tasa así suele hacer que el entrenamiento oscile o diverja.
"""),
    quiz(8, 6, "Quiz Módulo 8", [
        Q("La retropropagación sirve para:", ["Inicializar los pesos", "Calcular eficientemente el gradiente de la pérdida respecto a cada peso", "Elegir la arquitectura", "Dividir los datos"], 1, ""),
        Q("Si y = (2x + 3)², dy/dx en x = 1 es:", ["10", "20", "25", "4"], 1, "2(2x + 3) · 2 = 4 × 5 = 20."),
        Q("Si todos los pesos de una capa se inicializan en cero:", ["La red aprende más rápido", "Todas las neuronas aprenden lo mismo", "Se evita el sobreajuste", "No pasa nada"], 1, ""),
        Q("Si la curva de pérdida oscila y sube, lo más probable es que:", ["La tasa de aprendizaje sea demasiado grande", "Falten épocas", "La red sea muy pequeña", "Los datos estén estandarizados"], 0, ""),
        Q("Un recorrido completo por todos los datos de entrenamiento se llama:", ["Lote", "Época", "Paso", "Capa"], 1, ""),
    ]),
])

MODULES = [M6, M7, M8]
