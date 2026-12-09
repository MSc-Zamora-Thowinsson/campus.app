"""Nivel intermedio (II): Módulos 9 a 11 (entrenar bien, redes convolucionales, secuencias y embeddings)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

CORPUS = '''corpus = """el médico atiende al paciente en el hospital
la médica revisa al paciente en la clínica
el enfermero cuida al paciente en el hospital
la enfermera cuida a la paciente en la clínica
el paciente toma el medicamento que receta el médico
la paciente toma la medicina que receta la médica
el contador revisa la factura de la empresa
la contadora revisa el balance de la empresa
el auditor revisa la factura y el balance
la auditora revisa el balance y la factura de la empresa
la empresa paga la factura al proveedor
el proveedor envía la factura a la empresa
el gerente dirige la empresa con el contador
la gerente dirige la empresa con la contadora
el perro come carne en la casa
el gato come pescado en la casa
el perro juega con el gato en el patio
el gato duerme en la casa
la vaca come pasto en la finca
el caballo come pasto en la finca
el perro y el gato son animales de la casa
la vaca y el caballo son animales de la finca
el médico y la enfermera trabajan en el hospital
el contador y el auditor trabajan en la empresa
el paciente visita el hospital y la clínica
el gerente paga al proveedor de la empresa"""'''

# ---------------------------------------------------------------------------
# MÓDULO 9. ENTRENAR BIEN UNA RED
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9 (Intermedio): Entrenar Bien una Red: Optimizadores y Regularización", [
    L(9, 1, "9.1 Descenso del gradiente estocástico y minilotes", "lectura", r"""
### Tres formas de calcular el gradiente
| Variante | Datos por paso | Ventajas | Desventajas |
|---|---|---|---|
| Por lotes completos | Todos | Gradiente exacto | Lento y costoso en memoria con muchos datos |
| Estocástico (SGD puro) | 1 | Muy barato por paso | Muy ruidoso |
| **Por minilotes** | 32 a 1.024 | Equilibrio; aprovecha la GPU | Hay que elegir el tamaño |

Con minilotes, el gradiente de cada paso es una **estimación** del gradiente verdadero: tiene ruido. Ese ruido no es solo un costo: ayuda a escapar de puntos de silla y de mínimos muy estrechos, que suelen generalizar peor (Keskar et al., 2017).

### Pasos, épocas y lotes
Con 60.000 imágenes y minilotes de 100, una época tiene **600 pasos** de actualización.

### Por qué no basta con SGD
- En valles alargados el gradiente apunta hacia las paredes y no hacia el fondo: el descenso zigzaguea.
- Una sola tasa de aprendizaje para todos los pesos es mala idea si unos reciben gradientes grandes y otros diminutos.

Los optimizadores modernos (9.2) corrigen ambos problemas.

### Datos y orden
En cada época los ejemplos se **barajan**. Si se entrenara con todas las fotos de perros primero y todas las de gatos después, la red olvidaría lo primero (**olvido catastrófico**).
"""),
    L(9, 2, "9.2 Optimizadores: momento, RMSProp y Adam", "lectura", r"""
### Momento
Se acumula una "velocidad", un promedio de los gradientes recientes:
$$v_t = \beta v_{t-1} + \nabla L(\theta_t) \qquad \theta_{t+1} = \theta_t - \eta\,v_t$$
con $\beta \approx 0{,}9$. Como una bola que rueda: en las direcciones donde el gradiente cambia de signo (el zigzag) las contribuciones se cancelan; en la dirección consistente se acumulan y se avanza más rápido.

### RMSProp
Cada peso tiene su propia tasa de aprendizaje efectiva: se divide su gradiente por la raíz de un promedio de sus gradientes al cuadrado. Los pesos con gradientes grandes dan pasos más cortos y los de gradientes pequeños, más largos.

### Adam (Kingma y Ba, 2015)
Combina momento y RMSProp:
$$m_t = \beta_1 m_{t-1} + (1 - \beta_1)g_t \qquad s_t = \beta_2 s_{t-1} + (1 - \beta_2)g_t^2$$
$$\theta_{t+1} = \theta_t - \eta\,\frac{\hat{m}_t}{\sqrt{\hat{s}_t} + \epsilon}$$
donde $\hat{m}_t$ y $\hat{s}_t$ corrigen el sesgo de arranque. Valores típicos: $\beta_1 = 0{,}9$, $\beta_2 = 0{,}999$, $\eta = 0{,}001$.

### Cuál usar
| Optimizador | Cuándo |
|---|---|
| **Adam / AdamW** | Opción por defecto; casi todos los Transformers se entrenan con AdamW |
| SGD con momento | Visión por computador; a veces generaliza algo mejor con un buen ajuste |
| RMSProp | Redes recurrentes, aprendizaje por refuerzo |

**AdamW** (Loshchilov y Hutter, 2019) aplica la penalización de pesos (*weight decay*) por separado del gradiente adaptativo; es el estándar actual para modelos de lenguaje.
"""),
    L(9, 3, "9.3 Regularización: penalizaciones, dropout y parada temprana", "lectura", r"""
### Penalización de pesos (L2, *weight decay*)
Se suma a la pérdida un término que castiga los pesos grandes:
$$L_{\text{total}} = L + \lambda\sum w^2$$
Es la misma idea de la regresión Ridge (Módulo 3). Los pesos pequeños producen funciones más suaves, menos capaces de memorizar el ruido. En scikit-learn el parámetro se llama `alpha`.

### Dropout (Srivastava et al., 2014)
Durante el entrenamiento, en cada paso se **apaga al azar** una fracción $p$ de las neuronas (por ejemplo, 50%). Efectos:
- Ninguna neurona puede depender de que otra específica esté presente: se aprenden rasgos más robustos y redundantes.
- Equivale aproximadamente a entrenar un **conjunto** enorme de redes distintas que comparten pesos.

Al predecir, se usan todas las neuronas con las salidas reescaladas.

### Parada temprana
Se vigila la pérdida en el conjunto de **validación** durante el entrenamiento. Cuando deja de mejorar durante varias épocas (la **paciencia**), se detiene y se recuperan los pesos del mejor momento. Es la regularización más simple y una de las más efectivas.

### Aumento de datos
Se generan ejemplos nuevos con transformaciones que no cambian la etiqueta: rotar, recortar o cambiar el brillo de una imagen; sustituir sinónimos en un texto. Es especialmente útil cuando los datos son escasos.

### Normalización
- **Por lotes (Batch Norm, Ioffe y Szegedy, 2015):** estandariza las activaciones de cada capa con la media y la varianza del minilote.
- **Por capa (Layer Norm, Ba et al., 2016):** estandariza dentro de cada ejemplo. Es la que usan los Transformers.

Ambas estabilizan el entrenamiento y permiten tasas de aprendizaje mayores.
"""),
    L(9, 4, "9.4 Diagnosticar un entrenamiento", "lectura", r"""
### Las curvas de aprendizaje
Durante el entrenamiento se grafican, por época, la pérdida de **entrenamiento** y la de **validación**.

| Lo que se ve | Diagnóstico | Qué hacer |
|---|---|---|
| Ambas altas y planas | Subajuste: la red no tiene capacidad o no aprende | Más capas o neuronas, más épocas, revisar la tasa de aprendizaje |
| Entrenamiento baja, validación sube | Sobreajuste | Regularizar, más datos, parada temprana |
| Ambas bajan juntas | Va bien | Seguir |
| La pérdida es `NaN` | Explosión numérica | Bajar la tasa de aprendizaje, recortar gradientes, normalizar los datos |
| La pérdida no baja desde el inicio | Error de programación o de datos | Probar a sobreajustar un lote pequeño |

### La prueba de cordura más útil
Antes de entrenar con todos los datos, intenta **sobreajustar un lote de 10 ejemplos**. Una red sana debe llevar esa pérdida casi a cero. Si no puede, el problema no es la regularización: es un error en el código, en las etiquetas o en la arquitectura (Karpathy, 2019).

### Errores frecuentes
- No normalizar las entradas.
- Etiquetas desalineadas con las entradas al barajar.
- Usar softmax dos veces o aplicar sigmoide antes de una pérdida que ya la incluye.
- Evaluar con *dropout* activado.
- Fugas de información entre entrenamiento y prueba (Módulo 2).

### Reproducibilidad
Las redes dependen de la semilla aleatoria: dos entrenamientos idénticos pueden dar resultados algo distintos. Un resultado serio reporta el promedio y la variación de varias semillas, no la mejor corrida.
"""),
    L(9, 5, "9.5 Práctica: entrenar una red para reconocer dígitos escritos a mano", "practica", SETUP + r"""
### Enunciado
La base *digits* tiene 1.797 imágenes de dígitos escritos a mano de $8 \times 8$ píxeles.
1. Entrena una red con dos capas ocultas (64 y 32 neuronas) durante solo 30 épocas con **SGD** y con **Adam** (tasa de aprendizaje 0,001), y compara la exactitud de prueba.
2. Entrena la misma red con Adam y distintas penalizaciones L2 (`alpha` = 0,0001; 1; 30).
3. Activa la parada temprana y anota en cuántas épocas se detiene.
4. Grafica las curvas de pérdida de SGD y Adam.

```python
import numpy as np
import warnings
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
import matplotlib.pyplot as plt
warnings.filterwarnings("ignore")

d = load_digits()
X_tr, X_te, y_tr, y_te = train_test_split(d.data, d.target, test_size=0.3, random_state=0, stratify=d.target)
esc = StandardScaler().fit(X_tr); X_tr, X_te = esc.transform(X_tr), esc.transform(X_te)
print("Imágenes de entrenamiento:", len(X_tr), "| de prueba:", len(X_te), "| píxeles por imagen:", X_tr.shape[1])

redes = {}
for opt in ["sgd", "adam"]:
    redes[opt] = MLPClassifier((64, 32), solver=opt, learning_rate_init=0.001, max_iter=30, random_state=0).fit(X_tr, y_tr)
    print(f"{opt.upper():4s}: exactitud de prueba = {redes[opt].score(X_te, y_te):.4f} | pérdida final = {redes[opt].loss_:.4f}")

for alpha in [0.0001, 1.0, 30.0]:
    r = MLPClassifier((64, 32), alpha=alpha, max_iter=300, random_state=0).fit(X_tr, y_tr)
    print(f"alpha = {alpha:<7}: entrenamiento = {r.score(X_tr, y_tr):.4f} | prueba = {r.score(X_te, y_te):.4f}")

r = MLPClassifier((64, 32), early_stopping=True, validation_fraction=0.15, n_iter_no_change=10, max_iter=500, random_state=0).fit(X_tr, y_tr)
print("Parada temprana: se detuvo en la época", r.n_iter_, "| exactitud de prueba =", round(r.score(X_te, y_te), 4))

for opt, red in redes.items():
    plt.plot(red.loss_curve_, label=opt.upper())
plt.yscale("log"); plt.xlabel("Época"); plt.ylabel("Pérdida de entrenamiento"); plt.legend(); plt.title("SGD frente a Adam")
plt.show()
```

**Interpretación:** con la misma tasa de aprendizaje y las mismas 30 épocas, Adam ya reconoce el 96% de los dígitos mientras SGD se queda en 76%: Adam ajusta el paso de cada peso por separado y avanza mucho más rápido. Con penalización casi nula la red memoriza el entrenamiento (100%); una penalización moderada (`alpha` = 1) mejora un poco la prueba, y una exagerada (`alpha` = 30) le quita tanta capacidad que la red ya no aprende bien ni siquiera el entrenamiento. La parada temprana detiene el entrenamiento en pocas decenas de épocas sin tener que adivinar cuántas hacían falta, a cambio de reservar una parte de los datos para validar.
"""),
    quiz(9, 6, "Quiz Módulo 9", [
        Q("Con 50.000 ejemplos y minilotes de 250, una época tiene:", ["250 pasos", "200 pasos", "50.000 pasos", "1 paso"], 1, ""),
        Q("El optimizador más usado para entrenar Transformers es:", ["SGD sin momento", "AdamW", "El perceptrón", "Mínimos cuadrados"], 1, ""),
        Q("Dropout consiste en:", ["Eliminar datos atípicos", "Apagar neuronas al azar durante el entrenamiento", "Reducir la tasa de aprendizaje", "Quitar capas"], 1, ""),
        Q("Si la pérdida de entrenamiento baja y la de validación sube, hay:", ["Subajuste", "Sobreajuste", "Un buen ajuste", "Explosión del gradiente"], 1, ""),
        Q("Antes de entrenar con todos los datos, una buena prueba de cordura es:", ["Entrenar sin etiquetas", "Intentar sobreajustar un lote pequeño", "Usar la tasa de aprendizaje más alta posible", "Quitar la normalización"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10. REDES CONVOLUCIONALES
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10 (Intermedio): Redes Convolucionales para Imágenes", [
    L(10, 1, "10.1 Una imagen es una matriz de números", "lectura", r"""
### Píxeles
- Una imagen en escala de grises de $28 \times 28$ es una matriz de 784 números entre 0 (negro) y 255 (blanco).
- Una imagen a color tiene tres matrices: rojo, verde y azul (**canales**). Una foto de $224 \times 224$ a color tiene $224 \times 224 \times 3 = 150.528$ números.

### Por qué una red densa no es buena idea
1. **Demasiados parámetros:** conectar 150.528 entradas a una capa de 1.000 neuronas son **150 millones** de pesos en una sola capa.
2. **Ignora la estructura espacial:** para una red densa, el píxel (10, 10) y el (10, 11) son entradas sin relación; no sabe que son vecinos.
3. **No es invariante a la posición:** un gato en la esquina izquierda y el mismo gato en la derecha activan pesos completamente distintos. Habría que aprender a reconocer al gato en cada posición por separado.

### Las tres ideas de las redes convolucionales
Las redes convolucionales (LeCun et al., 1989; 1998) aprovechan cómo son las imágenes:
- **Conectividad local:** cada neurona mira solo un parche pequeño (por ejemplo, $3 \times 3$ píxeles), porque los rasgos visuales son locales.
- **Pesos compartidos:** el mismo detector (el mismo filtro) se aplica en todas las posiciones de la imagen.
- **Jerarquía:** las capas sucesivas combinan rasgos locales en rasgos cada vez más grandes y abstractos.

La inspiración viene de la neurociencia: Hubel y Wiesel (1962) descubrieron en la corteza visual de los gatos neuronas que responden a bordes con orientaciones específicas en pequeñas regiones del campo visual.
"""),
    L(10, 2, "10.2 La operación de convolución y los filtros", "lectura", r"""
### Deslizar un filtro
Un **filtro** (o *kernel*) es una matriz pequeña de pesos, por ejemplo $3 \times 3$. Se desliza sobre la imagen; en cada posición se multiplican elemento a elemento el filtro y el parche de la imagen, y se suman los productos:
$$S(i, j) = \sum_{m}\sum_{n} I(i + m,\ j + n)\,K(m, n)$$
El resultado es un **mapa de características**: dice en qué lugares de la imagen aparece el patrón que el filtro detecta.

### Ejemplo: un detector de bordes verticales
$$K = \begin{pmatrix} 1 & 0 & -1 \\ 1 & 0 & -1 \\ 1 & 0 & -1 \end{pmatrix}$$
Sobre una zona uniforme da 0. Donde a la izquierda hay claro y a la derecha oscuro, da un valor grande: ahí hay un borde vertical.

| Filtro | Detecta |
|---|---|
| Columnas $(1, 0, -1)$ | Bordes verticales |
| Filas $(1, 0, -1)^\top$ | Bordes horizontales |
| Laplaciano | Bordes en cualquier dirección |
| Todo $1/9$ | Suaviza (desenfoca) |

**La gran diferencia:** en una red convolucional nadie diseña estos filtros. Son **pesos que se aprenden** con retropropagación. Las primeras capas de redes entrenadas terminan aprendiendo, por sí solas, detectores de bordes y de colores muy parecidos a los de la tabla.

### Tamaño de la salida
Con una imagen $n \times n$, un filtro $f \times f$, relleno (*padding*) $p$ y paso (*stride*) $s$:
$$\text{salida} = \left\lfloor\frac{n + 2p - f}{s}\right\rfloor + 1$$
Una imagen de $28 \times 28$ con filtro $3 \times 3$, sin relleno y paso 1, da un mapa de $26 \times 26$.

### Parámetros de una capa convolucional
Con $C_{\text{in}}$ canales de entrada y $C_{\text{out}}$ filtros de $f \times f$:
$$(f \times f \times C_{\text{in}} + 1) \times C_{\text{out}}$$
32 filtros de $3 \times 3$ sobre una imagen a color: $(3 \times 3 \times 3 + 1) \times 32 = 896$ parámetros, **sin importar el tamaño de la imagen**.
"""),
    L(10, 3, "10.3 Pooling y la arquitectura de una red convolucional", "lectura", r"""
### Pooling (submuestreo)
Reduce el tamaño de los mapas de características resumiendo regiones pequeñas:
- **Max pooling $2 \times 2$:** se queda con el valor máximo de cada bloque de $2 \times 2$. Un mapa de $26 \times 26$ pasa a $13 \times 13$.
- **Average pooling:** usa el promedio.

Efectos: menos cómputo y, sobre todo, cierta **tolerancia a pequeños desplazamientos**: si el borde se mueve un píxel dentro del bloque, el máximo no cambia.

### La arquitectura típica
$$\text{Imagen} \to [\text{Conv} \to \text{ReLU} \to \text{Pool}] \times N \to \text{Aplanar} \to \text{Densa} \to \text{Softmax}$$
A medida que se avanza:
- el tamaño espacial **baja** ($224 \to 112 \to 56 \to \cdots$),
- el número de canales (filtros) **sube** ($64 \to 128 \to 256 \to \cdots$),
- y los rasgos pasan de bordes a texturas, partes y objetos.

### Arquitecturas que marcaron la historia
| Red | Año | Aporte |
|---|---|---|
| LeNet-5 | 1998 | Leía cheques bancarios; el modelo de toda la familia |
| AlexNet | 2012 | ReLU, dropout y GPU; bajó el error en ImageNet de 26% a 15% |
| VGG | 2014 | Muchas capas pequeñas de $3 \times 3$ |
| GoogLeNet | 2014 | Módulos *inception* con filtros de varios tamaños |
| **ResNet** | 2015 | **Conexiones residuales**: permitió entrenar redes de más de 100 capas |

### Conexiones residuales
En lugar de que una capa aprenda $H(x)$, aprende la **diferencia** $F(x) = H(x) - x$ y la salida es $F(x) + x$. El "atajo" deja pasar el gradiente directamente hacia atrás y evita que se desvanezca. **Los Transformers usan exactamente esta idea en cada bloque** (Módulo 12).
"""),
    L(10, 4, "10.4 Visión por computador en la práctica", "lectura", r"""
### Tareas
| Tarea | Pregunta | Ejemplo |
|---|---|---|
| Clasificación | ¿Qué hay en la imagen? | Radiografía normal o con neumonía |
| Detección | ¿Qué hay y dónde? (recuadros) | Vehículos en una cámara de tráfico |
| Segmentación | ¿A qué objeto pertenece cada píxel? | Delimitar un tumor en una resonancia |
| Reconocimiento óptico de caracteres (OCR) | ¿Qué texto dice? | Digitalizar facturas |

### Transferencia de aprendizaje
Entrenar una red grande desde cero exige millones de imágenes etiquetadas. La alternativa:
1. Tomar una red **preentrenada** con un conjunto grande (como ImageNet, con 1,2 millones de imágenes de 1.000 categorías).
2. Reemplazar la última capa por una adecuada al problema propio.
3. **Ajustar** (*fine-tuning*) con pocos datos propios, a veces solo cientos de imágenes.

Funciona porque los rasgos de las primeras capas (bordes, texturas) sirven para casi cualquier tarea visual. La misma lógica, preentrenar en grande y ajustar en pequeño, es la que se usa con los modelos de lenguaje (Módulo 13).

### Transformers de visión
Desde 2020 (Dosovitskiy et al.), los **Vision Transformers** dividen la imagen en parches de $16 \times 16$, los tratan como si fueran palabras y aplican atención (Módulo 12). Con suficientes datos igualan o superan a las redes convolucionales, que siguen siendo muy usadas por su eficiencia.

### Riesgos específicos
- **Sesgo de los datos:** un modelo de lesiones de piel entrenado casi solo con pieles claras funciona peor en pieles oscuras (Adamson y Smith, 2018).
- **Atajos:** un modelo de radiografías puede aprender a reconocer el **hospital** (por marcas en la imagen) en lugar de la enfermedad (Zech et al., 2018).
- **Ejemplos adversarios:** cambios imperceptibles en los píxeles pueden cambiar por completo la predicción (Szegedy et al., 2014).
"""),
    L(10, 5, "10.5 Práctica: la convolución por dentro", "practica", SETUP + r"""
### Enunciado
1. Programa la convolución y el *max pooling* desde cero y aplícalos a un dígito con filtros de bordes verticales y horizontales.
2. Calcula el tamaño de salida y los parámetros de una capa convolucional de 32 filtros $3 \times 3$ sobre imágenes de $28 \times 28$ a color, y compáralos con una capa densa de 32 neuronas.
3. **Invariancia a desplazamientos:** entrena una regresión logística con los píxeles crudos y otra con rasgos de convolución + ReLU + *max pooling*. Evalúa ambas con las imágenes de prueba **desplazadas un píxel** a la derecha.

```python
import numpy as np
import warnings
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
warnings.filterwarnings("ignore")

def conv2d(img, k):
    H, W = img.shape; kh, kw = k.shape
    out = np.zeros((H - kh + 1, W - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = np.sum(img[i:i + kh, j:j + kw] * k)
    return out

def maxpool(a, s=2):
    H, W = a.shape[0] // s, a.shape[1] // s
    return a[:H * s, :W * s].reshape(H, s, W, s).max(axis=(1, 3))

d = load_digits(); imgs, y = d.images / 16, d.target
vert = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]]); horiz = vert.T
img = imgs[0]
print("Imagen:", img.shape, "→ convolución:", conv2d(img, vert).shape, "→ max pooling:", maxpool(conv2d(img, vert)).shape)

n, f, c, k = 28, 3, 3, 32
print("Salida de la capa convolucional:", (n - f) + 1, "×", (n - f) + 1, "×", k)
print("Parámetros convolucionales:", (f * f * c + 1) * k, "| capa densa de 32 neuronas:", (n * n * c) * 32 + 32)

filtros = [vert, horiz, np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]]), np.ones((3, 3)) / 9]
def rasgos(im):
    mapas = [conv2d(im, kk) for kk in filtros] + [-conv2d(im, kk) for kk in filtros[:2]]
    return np.concatenate([maxpool(np.maximum(m, 0)).ravel() for m in mapas])

def desplazar(im, dx=1):
    out = np.zeros_like(im); out[:, dx:] = im[:, :-dx]; return out

itr, ite = train_test_split(np.arange(len(y)), test_size=0.3, random_state=0)
movidas = np.array([desplazar(i) for i in imgs[ite]])
conjuntos = {"Píxeles crudos": (imgs.reshape(len(y), -1), movidas.reshape(len(ite), -1)),
             "Convolución + pooling": (np.array([rasgos(i) for i in imgs]), np.array([rasgos(i) for i in movidas]))}
for nombre, (A, A_mov) in conjuntos.items():
    m = LogisticRegression(max_iter=3000).fit(A[itr], y[itr])
    print(f"{nombre:22s} rasgos = {A.shape[1]:3d} | prueba = {m.score(A[ite], y[ite]):.4f} | prueba desplazada 1 píxel = {m.score(A_mov, y[ite]):.4f}")

fig, ax = plt.subplots(1, 4, figsize=(12, 3))
for a, (t, m) in zip(ax, [("Dígito", img), ("Bordes verticales", conv2d(img, vert)), ("Bordes horizontales", conv2d(img, horiz)), ("Max pooling", maxpool(np.maximum(conv2d(img, vert), 0)))]):
    a.imshow(m, cmap="gray"); a.set_title(t); a.axis("off")
plt.show()
```

**Interpretación:** la capa convolucional tiene 896 parámetros frente a más de 75.000 de una capa densa con el mismo número de neuronas, porque cada filtro se reutiliza en todas las posiciones. Con imágenes normales, los dos modelos aciertan cerca del 96%. Pero al desplazar las imágenes un solo píxel (en una imagen de $8 \times 8$ es un movimiento grande), el modelo de píxeles crudos se derrumba, porque cada peso está atado a una posición fija; el de convolución y pooling resiste bastante mejor. Esa tolerancia a la posición es la razón de ser de las redes convolucionales.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("Una ventaja central de las capas convolucionales es que:", ["Usan más parámetros", "Comparten los mismos pesos en todas las posiciones", "No necesitan entrenamiento", "Solo funcionan con texto"], 1, ""),
        Q("Una imagen de 32 × 32 con un filtro de 5 × 5, sin relleno y paso 1, produce un mapa de:", ["32 × 32", "28 × 28", "27 × 27", "30 × 30"], 1, "32 − 5 + 1 = 28."),
        Q("El max pooling de 2 × 2 sobre un mapa de 20 × 20 produce:", ["40 × 40", "18 × 18", "10 × 10", "5 × 5"], 2, ""),
        Q("Las conexiones residuales (ResNet) ayudan porque:", ["Reducen los datos", "Dejan pasar el gradiente por un atajo y permiten redes muy profundas", "Eliminan las activaciones", "Hacen la red lineal"], 1, ""),
        Q("Ajustar una red preentrenada en ImageNet con pocas imágenes propias se llama:", ["Pooling", "Transferencia de aprendizaje", "Dropout", "Aumento de datos"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11. SECUENCIAS Y EMBEDDINGS
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11 (Intermedio): Secuencias, Redes Recurrentes y Embeddings", [
    L(11, 1, "11.1 Datos secuenciales y redes recurrentes", "lectura", r"""
### El orden importa
En un texto, una serie de ventas o una señal de electrocardiograma, el **orden** contiene información: "el perro mordió al hombre" no es lo mismo que "el hombre mordió al perro". Además, las secuencias tienen **longitud variable**.

### La red recurrente (RNN)
Procesa la secuencia elemento a elemento y mantiene un **estado oculto** $\mathbf{h}_t$, una memoria que resume lo visto hasta ese momento:
$$\mathbf{h}_t = \tanh(W_x\,\mathbf{x}_t + W_h\,\mathbf{h}_{t-1} + \mathbf{b})$$
$$\hat{\mathbf{y}}_t = W_y\,\mathbf{h}_t + \mathbf{c}$$
- Los **mismos pesos** se usan en cada paso de tiempo (igual que un filtro convolucional se usa en cada posición).
- El estado $\mathbf{h}_t$ depende de toda la historia anterior.

### Para qué se usan
| Arquitectura | Ejemplo |
|---|---|
| Muchos a uno | Clasificar el sentimiento de una reseña |
| Uno a muchos | Generar un pie de foto |
| Muchos a muchos | Traducir una frase; etiquetar cada palabra |
| Pronóstico | Predecir la demanda de la próxima semana |

### Entrenamiento
Se "despliega" la red en el tiempo y se aplica la retropropagación a través de todos los pasos (**retropropagación a través del tiempo**, BPTT). El gradiente que llega al paso 1 desde el paso 100 se ha multiplicado 99 veces por $W_h$ y por las derivadas de tanh.
"""),
    L(11, 2, "11.2 Memoria de largo plazo: LSTM y GRU", "lectura", r"""
### El problema de la memoria corta
Al multiplicar muchas veces por factores menores que 1, el gradiente **se desvanece** y la RNN no aprende dependencias lejanas: en "Las personas que viven en el pueblo donde crecí, al norte de Colombia, **hablan**...", el verbo depende de "personas", que está muchas palabras atrás. Si los factores son mayores que 1, el gradiente **explota** (se controla recortándolo).

### LSTM (Hochreiter y Schmidhuber, 1997)
Agrega una **celda de memoria** $\mathbf{c}_t$ y tres **compuertas** (valores entre 0 y 1 calculados con sigmoides) que deciden qué hacer con la información:
| Compuerta | Pregunta que responde |
|---|---|
| De olvido $f_t$ | ¿Qué parte de la memoria anterior conservo? |
| De entrada $i_t$ | ¿Qué información nueva guardo? |
| De salida $o_t$ | ¿Qué parte de la memoria muestro ahora? |

$$\mathbf{c}_t = f_t \odot \mathbf{c}_{t-1} + i_t \odot \tilde{\mathbf{c}}_t \qquad \mathbf{h}_t = o_t \odot \tanh(\mathbf{c}_t)$$
La memoria se actualiza **sumando**, no multiplicando: el gradiente puede fluir por muchos pasos sin desaparecer (la misma idea de los atajos residuales).

### GRU (Cho et al., 2014)
Una versión simplificada con dos compuertas; suele rendir parecido con menos parámetros.

### Las limitaciones que abrieron paso al Transformer
1. **Secuencial:** el paso $t$ necesita el resultado del paso $t-1$; no se puede paralelizar en una GPU.
2. **Cuello de botella:** toda la información de una frase larga debe caber en un solo vector de estado.
3. Aun con LSTM, las dependencias **muy** largas se pierden.

El mecanismo de **atención** (Bahdanau et al., 2015) resolvió el cuello de botella dejando que la red consulte todos los estados anteriores, y el Transformer (2017) eliminó la recurrencia por completo (Módulo 12).
"""),
    L(11, 3, "11.3 Representar palabras con números: embeddings", "lectura", r"""
### El problema
Una red solo opera con números. ¿Cómo se representa la palabra "médico"?

### Codificación one-hot
Con un vocabulario de 50.000 palabras, cada palabra es un vector de 50.000 posiciones con un solo 1. Problemas:
- vectores enormes y casi vacíos,
- **todas las palabras están a la misma distancia**: "médico" queda tan lejos de "doctor" como de "tornillo".

### Embeddings: vectores densos que capturan significado
Cada palabra se representa con un vector de, por ejemplo, 300 números aprendidos, de modo que **palabras con significados parecidos quedan cerca**.

### La hipótesis distribucional
> "Conocerás una palabra por la compañía que mantiene" (Firth, 1957).

Palabras que aparecen en contextos parecidos tienden a tener significados parecidos: "médico" y "enfermera" aparecen cerca de "paciente", "hospital", "atiende".

### Cómo se aprenden
- **Conteos y factorización:** contar qué palabras aparecen juntas, ponderar las coocurrencias informativas (PPMI) y comprimir la matriz con descomposición en valores singulares, una idea muy cercana al PCA del Módulo 5.
- **word2vec (Mikolov et al., 2013):** una red pequeña aprende a predecir las palabras del contexto a partir de una palabra (o al revés); los pesos de la capa oculta son los embeddings.
- **GloVe (Pennington et al., 2014):** factoriza las estadísticas globales de coocurrencia.

### Similitud del coseno
$$\cos(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a}\cdot\mathbf{b}}{\|\mathbf{a}\|\,\|\mathbf{b}\|}$$
Vale 1 si los vectores apuntan en la misma dirección y 0 si son perpendiculares. Es la medida estándar para comparar embeddings.

### Aritmética de significados
Con embeddings entrenados en grandes corpus aparecen regularidades como
$$\vec{\text{rey}} - \vec{\text{hombre}} + \vec{\text{mujer}} \approx \vec{\text{reina}}$$
Las relaciones (género, país–capital) quedan codificadas como **direcciones** en el espacio.
"""),
    L(11, 4, "11.4 Embeddings en contexto, sesgos y usos actuales", "lectura", r"""
### Un vector por palabra no basta
En word2vec, "banco" tiene un solo vector, aunque signifique una entidad financiera o un asiento. Los modelos modernos producen **embeddings contextuales**: el vector de cada palabra depende de la frase en que aparece. ELMo (2018) lo hizo con LSTM; BERT y los Transformers posteriores, con atención (Módulo 12).

### Embeddings de todo
La idea se extendió a cualquier objeto:
| Objeto | Uso |
|---|---|
| Frases y documentos | Búsqueda semántica, RAG (Módulo 15), agrupar opiniones |
| Productos y clientes | Sistemas de recomendación |
| Imágenes y texto en el mismo espacio | Buscar imágenes con una frase (CLIP, Módulo 14) |
| Códigos médicos o contables | Encontrar diagnósticos o cuentas relacionadas |

### Los embeddings heredan los sesgos del texto
Bolukbasi et al. (2016) encontraron que en embeddings entrenados con noticias, "hombre es a programador como mujer es a ama de casa". Caliskan, Bryson y Narayanan (2017) mostraron que reproducen los mismos sesgos que las pruebas de asociación implícita en humanos. El modelo no "decide" ser sesgado: **aprende las regularidades del texto que lee, incluidas las injustas**. Si un sistema de selección de personal usa esos vectores, puede discriminar sin que nadie lo haya programado (Módulo 16).

### Bases de datos vectoriales
Para buscar entre millones de embeddings se usan índices de **vecinos más cercanos aproximados** (FAISS, HNSW) y bases de datos vectoriales. Es la infraestructura detrás de la búsqueda semántica y de los asistentes que consultan documentos de una empresa.
"""),
    L(11, 5, "11.5 Práctica: una red recurrente y embeddings aprendidos de un texto", "practica", SETUP + r"""
### Enunciado
1. Programa la propagación hacia adelante de una RNN con estado oculto de 3 dimensiones y procesa una secuencia de 5 valores de ventas. Observa cómo cambia el estado oculto.
2. Con un corpus pequeño escrito para esta práctica, construye la matriz de coocurrencias (ventana de 3 palabras), pondérala con PPMI y obtén embeddings de 8 dimensiones con la descomposición en valores singulares.
3. Busca las palabras más cercanas (similitud del coseno) a "médico", "factura", "perro" y "contador".

```python
import re
import numpy as np

rng = np.random.default_rng(0)
Wx, Wh, b = rng.normal(0, 0.5, (3, 1)), rng.normal(0, 0.5, (3, 3)), np.zeros(3)
ventas = [1.0, 1.2, 0.9, 1.5, 2.0]
h = np.zeros(3)
for t, x in enumerate(ventas, 1):
    h = np.tanh(Wx @ [x] + Wh @ h + b)
    print(f"t = {t}, venta = {x}: estado oculto h = {np.round(h, 3)}")
print("Parámetros de la RNN:", Wx.size + Wh.size + b.size)

""" + CORPUS + r"""
frases = [re.findall(r"\w+", f) for f in corpus.lower().split("\n")]
vocab = sorted({w for f in frases for w in f}); idx = {w: i for i, w in enumerate(vocab)}
C = np.zeros((len(vocab), len(vocab)))
for f in frases:
    for i, w in enumerate(f):
        for j in range(max(0, i - 3), min(len(f), i + 4)):
            if i != j:
                C[idx[w], idx[f[j]]] += 1
tot = C.sum(); pw = C.sum(1, keepdims=True) / tot; pc = C.sum(0, keepdims=True) / tot
with np.errstate(divide="ignore"):
    ppmi = np.maximum(np.log((C / tot) / (pw * pc)), 0)
U, S, Vt = np.linalg.svd(ppmi)
E = U[:, :8] * S[:8]
E = E / np.linalg.norm(E, axis=1, keepdims=True)
print("\nVocabulario:", len(vocab), "palabras | matriz de coocurrencias:", C.shape, "| embeddings:", E.shape)

def vecinas(w, k=4):
    sim = E @ E[idx[w]]
    return [(vocab[j], round(float(sim[j]), 3)) for j in np.argsort(-sim) if vocab[j] != w][:k]

for w in ["médico", "factura", "perro", "contador"]:
    print(f"{w:9s} →", vecinas(w))
print("\nSimilitud médico–contador:", round(float(E[idx['médico']] @ E[idx['contador']]), 3))
```

**Interpretación:** en la RNN, el estado oculto cambia con cada venta y acumula información de toda la secuencia con solo 15 parámetros, porque los mismos pesos se reutilizan en cada paso. En los embeddings, nadie le dijo al algoritmo qué palabras se parecen: lo dedujo de qué palabras aparecen juntas. "Médico" queda cerca de "médica" y "medicamento", "contador" cerca de "contadora", "balance" y "auditor", y "médico" queda lejos de "contador". Con 26 frases los vectores son toscos y mezclan palabras de función; los modelos reales aprenden de miles de millones de palabras.
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("En una red recurrente, el estado oculto hₜ depende de:", ["Solo xₜ", "xₜ y el estado anterior hₜ₋₁", "Solo el último dato", "Nada"], 1, ""),
        Q("Las LSTM se crearon para resolver:", ["La falta de datos", "El gradiente que se desvanece en secuencias largas", "La necesidad de GPU", "El pooling"], 1, ""),
        Q("En la codificación one-hot, la distancia entre dos palabras cualesquiera es:", ["Proporcional a su significado", "La misma para todos los pares", "Cero", "Aleatoria"], 1, ""),
        Q("Una similitud del coseno de 0,95 entre dos embeddings indica que:", ["Las palabras son opuestas", "Los vectores apuntan en direcciones muy parecidas", "No hay relación", "Son la misma palabra siempre"], 1, ""),
        Q("Los embeddings entrenados con textos de internet pueden reproducir estereotipos porque:", ["Están mal programados", "Aprenden las regularidades del texto, incluidas las injustas", "Usan pocas dimensiones", "No tienen pesos"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11]
