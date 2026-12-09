"""Nivel avanzado (I): Módulos 12 a 14 (Transformer, modelos de lenguaje grandes, IA generativa)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 12. EL TRANSFORMER
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12 (Avanzado): El Transformer y el Mecanismo de Atención", [
    L(12, 1, "12.1 La idea de la atención", "lectura", r"""
### Leer prestando atención
En la frase *"La contadora revisó el balance porque **ella** encontró un error"*, para entender "ella" hay que mirar hacia atrás y reconocer que se refiere a "la contadora". Una persona no le da el mismo peso a todas las palabras: **atiende** a las relevantes.

### La atención como búsqueda en un diccionario
Cada palabra produce tres vectores:
| Vector | Pregunta que responde | Analogía |
|---|---|---|
| **Consulta** (*query*, $\mathbf{q}$) | ¿Qué estoy buscando? | Lo que escribes en un buscador |
| **Clave** (*key*, $\mathbf{k}$) | ¿Qué ofrezco para ser encontrada? | El título de cada documento |
| **Valor** (*value*, $\mathbf{v}$) | ¿Qué información entrego si me eligen? | El contenido del documento |

Para cada palabra:
1. Se compara su consulta con las claves de **todas** las palabras (producto punto): eso da un **puntaje de relevancia**.
2. Los puntajes se convierten en pesos que suman 1 con **softmax**.
3. La nueva representación de la palabra es el **promedio ponderado de los valores**.

Así, la representación de "ella" se enriquece sobre todo con la información de "contadora".

### Por qué fue revolucionario
- Cualquier palabra puede consultar directamente a cualquier otra, sin importar la distancia: se acaba el problema de la memoria de las RNN.
- Todas las palabras se procesan **en paralelo**: el entrenamiento aprovecha por completo las GPU.

La atención apareció en traducción automática con RNN (Bahdanau, Cho y Bengio, 2015). El Transformer (Vaswani et al., 2017) mostró que bastaba con la atención y eliminó la recurrencia: de ahí el título *Attention Is All You Need*.
"""),
    L(12, 2, "12.2 La autoatención en fórmulas", "lectura", r"""
### De los embeddings a Q, K y V
Si $X$ es la matriz de embeddings de una secuencia ($n$ tokens × $d$ dimensiones), se calculan tres proyecciones con matrices de pesos **aprendidas**:
$$Q = XW_Q \qquad K = XW_K \qquad V = XW_V$$

### La atención por producto punto escalado
$$\text{Atención}(Q, K, V) = \text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$$
1. $QK^\top$: matriz $n \times n$ con el puntaje de cada palabra frente a cada otra.
2. Se divide por $\sqrt{d_k}$: con vectores de muchas dimensiones los productos punto crecen, y el softmax se saturaría en una sola palabra con gradientes casi nulos.
3. Softmax por filas: cada fila es una distribución de atención que suma 1.
4. Se multiplica por $V$: cada palabra recibe un promedio ponderado de los valores.

### Ejemplo con números pequeños
Tres tokens con consultas y claves de 2 dimensiones. Para el primer token, $\mathbf{q}_1 = (1, 0)$ y las claves son $\mathbf{k}_1 = (1, 0)$, $\mathbf{k}_2 = (0, 1)$, $\mathbf{k}_3 = (1, 1)$:
- Puntajes: $(1;\ 0;\ 1)$; divididos por $\sqrt{2}$: $(0{,}707;\ 0;\ 0{,}707)$.
- Softmax: $(0{,}401;\ 0{,}198;\ 0{,}401)$.
- El primer token atiende por igual a sí mismo y al tercero, y menos al segundo.

### Atención causal (enmascarada)
En un modelo que **genera** texto, una palabra no puede mirar las palabras futuras (todavía no existen). Se pone $-\infty$ en los puntajes por encima de la diagonal antes del softmax; esas posiciones reciben peso cero. Así funcionan GPT, Claude, Llama y todos los modelos generativos de texto.

### El costo
La matriz de atención tiene $n \times n$ entradas: duplicar la longitud del texto **cuadruplica** el cómputo y la memoria de la atención. Es la razón de los límites de la **ventana de contexto** y de la investigación en atención eficiente.
"""),
    L(12, 3, "12.3 Atención multicabeza y codificación posicional", "lectura", r"""
### Varias cabezas de atención
Una sola atención captura un tipo de relación. El Transformer usa $h$ **cabezas** en paralelo, cada una con sus propias $W_Q, W_K, W_V$ de menor dimensión ($d_k = d/h$):
$$\text{MultiCabeza}(X) = \text{Concat}(\text{cabeza}_1, \dots, \text{cabeza}_h)\,W_O$$
Se ha observado que distintas cabezas se especializan: unas siguen relaciones sintácticas (sujeto–verbo), otras la correferencia (pronombre–nombre), otras simplemente miran la palabra anterior (Clark et al., 2019; Voita et al., 2019).

### El problema del orden
La atención trata la secuencia como un **conjunto**: si se barajan las palabras, cada una recibe el mismo resultado (reordenado). Hay que inyectar la **posición**.

### Codificación posicional sinusoidal (Vaswani et al., 2017)
A cada embedding se le suma un vector que depende de la posición $pos$:
$$PE_{(pos,\ 2i)} = \sin\left(\frac{pos}{10000^{2i/d}}\right) \qquad PE_{(pos,\ 2i+1)} = \cos\left(\frac{pos}{10000^{2i/d}}\right)$$
Cada dimensión oscila con una frecuencia distinta, como las agujas de un reloj que giran a velocidades diferentes: la combinación identifica cada posición de forma única.

### Alternativas modernas
- **Posiciones aprendidas:** un embedding por posición (GPT-2, BERT).
- **RoPE** (Su et al., 2021): rota las consultas y las claves según su posición, de modo que el producto punto depende de la **distancia relativa** entre palabras. Lo usan Llama y muchos modelos actuales, y facilita extender la ventana de contexto.
"""),
    L(12, 4, "12.4 El bloque Transformer completo", "lectura", r"""
### Un bloque
Cada bloque tiene dos subcapas, cada una con una **conexión residual** y **normalización por capa**:
1. **Atención multicabeza:** los tokens intercambian información.
2. **Red de alimentación hacia adelante (FFN):** una red densa de dos capas aplicada a cada token por separado, normalmente de $d \to 4d \to d$ con activación GELU.

$$\mathbf{x} \leftarrow \mathbf{x} + \text{Atención}(\text{Norm}(\mathbf{x})) \qquad \mathbf{x} \leftarrow \mathbf{x} + \text{FFN}(\text{Norm}(\mathbf{x}))$$

Una forma de verlo: la atención **mueve información entre posiciones**; la FFN **procesa** la información en cada posición. Se ha propuesto que las FFN funcionan como memorias de clave–valor que almacenan buena parte del conocimiento factual del modelo (Geva et al., 2021).

### El modelo completo (tipo GPT, solo decodificador)
$$\text{tokens} \to \text{embeddings} + \text{posiciones} \to [\text{bloque}] \times L \to \text{Norm} \to \text{capa lineal} \to \text{softmax sobre el vocabulario}$$
La salida en cada posición es una distribución de probabilidad sobre **el siguiente token**.

### Tres familias
| Familia | Atención | Ejemplos | Uso típico |
|---|---|---|---|
| Solo codificador | Bidireccional | BERT, RoBERTa | Clasificar textos, embeddings, búsqueda |
| Solo decodificador | Causal | GPT, Claude, Llama, Gemini | Generar texto, asistentes |
| Codificador–decodificador | Ambas | T5, el Transformer original | Traducción, resumen |

### Contar parámetros
Por bloque, la atención tiene unos $4d^2$ parámetros ($W_Q, W_K, W_V, W_O$) y la FFN unos $8d^2$ ($d \times 4d$ dos veces): en total cerca de $12d^2$. Un modelo con $L$ bloques y vocabulario $V$ tiene aproximadamente
$$N \approx 12\,L\,d^2 + V d$$
GPT-2 pequeño ($L = 12$, $d = 768$, $V = 50.257$) da unos 124 millones de parámetros.
"""),
    L(12, 5, "12.5 Práctica: autoatención paso a paso", "practica", SETUP + r"""
### Enunciado
1. Verifica el ejemplo de 12.2: con $\mathbf{q}_1 = (1, 0)$ y claves $(1, 0)$, $(0, 1)$, $(1, 1)$, calcula los pesos de atención.
2. Para la frase *"la contadora revisó el balance"* (5 tokens), genera embeddings aleatorios de 8 dimensiones, calcula $Q$, $K$, $V$, la matriz de atención y la salida.
3. Aplica la **máscara causal** y comprueba que cada token solo atiende al pasado.
4. Calcula la codificación posicional sinusoidal de las 5 posiciones.
5. Cuenta los parámetros aproximados de GPT-2 pequeño.

```python
import numpy as np
import matplotlib.pyplot as plt

def softmax(z, eje=-1):
    z = z - z.max(axis=eje, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=eje, keepdims=True)

q = np.array([1.0, 0.0]); K = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
print("Pesos de atención del ejemplo:", np.round(softmax(K @ q / np.sqrt(2)), 3))

tokens = ["la", "contadora", "revisó", "el", "balance"]
rng = np.random.default_rng(7)
n, d, dk = len(tokens), 8, 4
X = rng.normal(0, 1, (n, d))
WQ, WK, WV = (rng.normal(0, d ** -0.5, (d, dk)) for _ in range(3))
Q, Km, V = X @ WQ, X @ WK, X @ WV
puntajes = Q @ Km.T / np.sqrt(dk)
A = softmax(puntajes)
print("\nMatriz de atención (filas = quien atiende):\n", np.round(A, 3))
print("Cada fila suma:", np.round(A.sum(1), 3))
print("Salida:", (A @ V).shape, "(un vector nuevo de", dk, "dimensiones por token)")

mascara = np.triu(np.ones((n, n)), k=1).astype(bool)
A_causal = softmax(np.where(mascara, -np.inf, puntajes))
print("\nAtención causal:\n", np.round(A_causal, 3))

pos = np.arange(n)[:, None]; i = np.arange(d // 2)[None, :]
ang = pos / 10000 ** (2 * i / d)
PE = np.zeros((n, d)); PE[:, 0::2] = np.sin(ang); PE[:, 1::2] = np.cos(ang)
print("\nCodificación posicional (posiciones 0 a 4, primeras 4 dimensiones):\n", np.round(PE[:, :4], 3))

L_, d_, V_ = 12, 768, 50257
print(f"\nGPT-2 pequeño: 12·L·d² + V·d = {12 * L_ * d_**2 + V_ * d_:,} parámetros".replace(",", "."))

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for a, M, t in [(ax[0], A, "Autoatención"), (ax[1], A_causal, "Atención causal")]:
    a.imshow(M, cmap="Blues", vmin=0, vmax=1); a.set_title(t)
    a.set_xticks(range(n)); a.set_xticklabels(tokens, rotation=45); a.set_yticks(range(n)); a.set_yticklabels(tokens)
plt.tight_layout(); plt.show()
```

**Interpretación:** el ejemplo de la lectura da pesos de 0,401, 0,198 y 0,401. En la frase, cada fila de la matriz de atención es una distribución que suma 1: dice cuánto toma cada palabra de las demás. Como los pesos $W_Q, W_K, W_V$ son aleatorios, el patrón no tiene significado lingüístico; en un modelo entrenado, esos pesos se aprenden con retropropagación para que la atención sea útil para predecir. Con la máscara causal la matriz queda triangular: la primera palabra solo se ve a sí misma y la última ve toda la frase. La fórmula aproximada da unos 124 millones de parámetros para GPT-2 pequeño, la cifra publicada.
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("En la atención, el peso que una palabra le da a otra se obtiene de:", ["La distancia entre sus posiciones", "El producto punto entre la consulta y la clave, pasado por softmax", "El orden alfabético", "La frecuencia de la palabra"], 1, ""),
        Q("Se divide por √dₖ en la atención para:", ["Ahorrar memoria", "Evitar que el softmax se sature con productos punto grandes", "Ordenar las palabras", "Contar parámetros"], 1, ""),
        Q("La máscara causal impide que un token:", ["Atienda a sí mismo", "Atienda a tokens futuros", "Use embeddings", "Tenga posición"], 1, ""),
        Q("Si se duplica la longitud del texto, el costo de la matriz de atención:", ["Se duplica", "Se cuadruplica", "No cambia", "Se reduce"], 1, ""),
        Q("Los modelos tipo GPT, Claude o Llama son Transformers de tipo:", ["Solo codificador", "Solo decodificador", "Convolucional", "Recurrente"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 13. MODELOS DE LENGUAJE GRANDES
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13 (Avanzado): Modelos de Lenguaje Grandes (LLM)", [
    L(13, 1, "13.1 Tokens y tokenización", "lectura", r"""
### El modelo no ve letras ni palabras: ve tokens
Un **token** es un fragmento de texto: puede ser una palabra completa, una parte de una palabra, un signo o un espacio. "Contabilidad" puede partirse en "Cont", "abil", "idad".

### ¿Por qué no usar palabras completas?
- El vocabulario sería gigantesco y siempre aparecerían palabras nuevas (nombres, errores de digitación, términos técnicos).
- Con letras sueltas, las secuencias serían larguísimas.

Los **subtokens** equilibran ambos problemas: las palabras frecuentes son un solo token y las raras se arman con piezas.

### Byte Pair Encoding (BPE)
Adaptado al lenguaje por Sennrich, Haddow y Birch (2016):
1. Empezar con los caracteres como vocabulario.
2. Contar qué **par** de símbolos consecutivos aparece más veces en el corpus.
3. **Fusionarlo** en un símbolo nuevo y agregarlo al vocabulario.
4. Repetir hasta llegar al tamaño de vocabulario deseado (decenas o cientos de miles).

### Consecuencias prácticas
- En inglés, un token equivale en promedio a unas **¾ partes de una palabra**. El español y otros idiomas suelen necesitar **más tokens** por palabra porque los tokenizadores se entrenaron con más texto en inglés (Petrov et al., 2023). Eso encarece el uso y consume más ventana de contexto.
- Los modelos tienen dificultades con tareas que dependen de las letras: contar las "r" de una palabra o invertir un texto, porque no "ven" las letras, ven tokens.
- Los números se tokenizan en pedazos irregulares, lo que explica parte de los errores aritméticos.

### Cuánto cuesta
Los servicios de IA cobran **por token** (de entrada y de salida), y la **ventana de contexto** (cuánto texto puede considerar el modelo a la vez) se mide en tokens.
"""),
    L(13, 2, "13.2 Preentrenamiento: predecir el siguiente token", "lectura", r"""
### Una sola tarea
Un modelo de lenguaje grande se preentrena con una tarea en apariencia sencilla: dado un texto, **predecir el siguiente token**.
$$P(\text{token}_t \mid \text{token}_1, \dots, \text{token}_{t-1})$$
La pérdida es la entropía cruzada entre la distribución predicha y el token que realmente sigue. Es aprendizaje **autosupervisado**: el texto trae su propia respuesta.

### ¿Por qué algo tan simple produce capacidades tan amplias?
Para predecir bien la siguiente palabra en millones de documentos, al modelo le conviene aprender gramática, hechos sobre el mundo, estructura de argumentos, cómo se resuelve un ejercicio, qué estilo tiene un contrato y cómo se programa. Predecir el final de *"El activo corriente menos el pasivo corriente es el..."* exige haber capturado algo de contabilidad.

### Generar texto
El modelo produce **un token a la vez**:
1. Calcula la distribución del siguiente token.
2. **Elige** uno.
3. Lo agrega al texto y repite.

### Temperatura y muestreo
Antes del softmax, los puntajes se dividen por una **temperatura** $T$:
$$P_i = \frac{e^{z_i/T}}{\sum_j e^{z_j/T}}$$
| $T$ | Efecto |
|---|---|
| Cercana a 0 | Casi siempre el token más probable: respuestas predecibles y repetitivas |
| 1 | La distribución que aprendió el modelo |
| Mayor que 1 | Más diversidad, más riesgo de incoherencia |

Otras estrategias: **top-k** (elegir solo entre los $k$ más probables) y **top-p** o *nucleus sampling* (Holtzman et al., 2020): elegir entre los tokens que acumulan una probabilidad $p$.

### Las alucinaciones nacen aquí
El modelo genera la continuación **más plausible**, no la verdadera. Cuando no tiene la información, la continuación plausible puede ser un dato inventado con total seguridad: una cita, un artículo de una ley, una cifra. No es un error ocasional, es una consecuencia del objetivo de entrenamiento (Kalai et al., 2025).
"""),
    L(13, 3, "13.3 Leyes de escala, datos y cómputo", "lectura", r"""
### Más grande es mejor... de forma predecible
Kaplan et al. (2020) encontraron que la pérdida de los modelos de lenguaje baja como una **ley de potencia** al aumentar tres cosas: el número de **parámetros**, la cantidad de **datos** (tokens) y el **cómputo**. En una gráfica logarítmica, son líneas rectas: se puede predecir el desempeño de un modelo grande entrenando modelos pequeños.

### La corrección de Chinchilla
Hoffmann et al. (2022) mostraron que los modelos de la época estaban **sobredimensionados y subentrenados**. Para un presupuesto de cómputo fijo, conviene escalar parámetros y datos en proporción, con aproximadamente **20 tokens de entrenamiento por parámetro**. Su modelo Chinchilla (70.000 millones de parámetros, 1,4 billones de tokens) superó a modelos cuatro veces más grandes.

### El costo de entrenar
Una regla útil: entrenar un Transformer cuesta del orden de
$$C \approx 6\,N\,D \text{ operaciones de punto flotante}$$
donde $N$ son los parámetros y $D$ los tokens de entrenamiento. Con $N = 70 \times 10^9$ y $D = 1{,}4 \times 10^{12}$, son unas $5{,}9 \times 10^{23}$ operaciones: meses de trabajo de miles de GPU.

### Capacidades "emergentes"
Algunas capacidades parecían aparecer de golpe al superar cierto tamaño (Wei et al., 2022). Schaeffer, Miranda y Koyejo (2023) mostraron que buena parte de ese efecto depende de la **métrica**: con medidas continuas, la mejora es gradual. La discusión sigue abierta.

### Mezcla de expertos (MoE)
En lugar de que todos los parámetros trabajen para cada token, la FFN de cada bloque se reemplaza por varios "expertos" y un **enrutador** que elige unos pocos para cada token (Shazeer et al., 2017; Fedus et al., 2022). El modelo tiene muchos parámetros en total pero usa solo una fracción en cada paso: más capacidad con menos cómputo por token. Varios modelos abiertos recientes usan esta arquitectura.

### Datos: el nuevo límite
Los modelos se entrenan con billones de tokens de páginas web, libros, código y artículos, filtrados y deduplicados. La calidad y la licencia de esos datos son hoy temas centrales de investigación y de litigio, y se estima que el texto público de buena calidad podría agotarse como fuente de crecimiento (Villalobos et al., 2024).
"""),
    L(13, 4, "13.4 De un modelo de texto a un asistente: ajuste fino y alineación", "lectura", r"""
### El modelo base no es un asistente
Un modelo solo preentrenado **continúa texto**. Si se le escribe *"¿Cuál es la capital de Colombia?"*, puede responder con otra pregunta, porque en internet las preguntas suelen aparecer en listas de preguntas.

### Las etapas que lo convierten en asistente
| Etapa | Qué se hace | Datos |
|---|---|---|
| 1. Preentrenamiento | Predecir el siguiente token | Billones de tokens de texto general |
| 2. Ajuste fino supervisado (SFT) | Aprender a seguir instrucciones | Miles de ejemplos de instrucción–respuesta escritos por personas |
| 3. Aprendizaje por preferencias | Preferir respuestas útiles, honestas y seguras | Comparaciones entre respuestas |

### RLHF
El aprendizaje por refuerzo con retroalimentación humana (Christiano et al., 2017; Ouyang et al., 2022):
1. Personas comparan dos respuestas del modelo y eligen la mejor.
2. Se entrena un **modelo de recompensa** que predice esas preferencias.
3. Se ajusta el modelo de lenguaje con aprendizaje por refuerzo para maximizar esa recompensa, sin alejarse demasiado del modelo original.

Variantes más recientes: **DPO** (Rafailov et al., 2023), que optimiza directamente las preferencias sin un modelo de recompensa aparte, y la **IA constitucional** (Bai et al., 2022), en la que el propio modelo critica y revisa sus respuestas guiado por una lista de principios escritos.

### Modelos de razonamiento
Una línea reciente entrena a los modelos para generar un razonamiento paso a paso antes de responder, y los ajusta con aprendizaje por refuerzo en tareas con respuesta verificable (matemáticas, programación). Gastar más cómputo al **responder** mejora los resultados en problemas de varios pasos.

### Ajuste fino propio
Para adaptar un modelo a un dominio (documentos de una empresa, estilo de un área), se usan técnicas eficientes como **LoRA** (Hu et al., 2022), que entrenan solo matrices pequeñas añadidas a los pesos originales, en lugar de todos los parámetros. Muchas veces, sin embargo, basta con buenas instrucciones o con RAG (Módulo 15), que son más baratos y fáciles de actualizar.
"""),
    L(13, 5, "13.5 Práctica: tokenizador BPE y un modelo de lenguaje en miniatura", "practica", SETUP + r"""
### Enunciado
1. Programa el algoritmo BPE y aplica 30 fusiones sobre un corpus pequeño. ¿Qué subpalabras aparecen?
2. Construye un **modelo de bigramas** de palabras: la probabilidad de cada palabra dada la anterior, estimada con conteos.
3. Calcula la distribución del siguiente token después de "el" con temperaturas 0,3; 1 y 2, y su entropía.
4. Genera texto con temperatura 0,3 y 1,5.
5. Calcula el costo de entrenamiento $6ND$ del modelo Chinchilla.

```python
import re
import numpy as np
from collections import Counter, defaultdict

texto = '''el contador revisa la factura y el contador revisa el balance
la contadora registra la factura en el sistema contable
el sistema contable registra la cuenta por pagar
la cuenta por pagar se paga cuando la factura se aprueba
el auditor revisa el sistema y la cuenta y el balance
la empresa aprueba la factura y paga la cuenta'''

palabras = re.findall(r"\w+", texto)
vocab = Counter(" ".join(w) + " </w>" for w in palabras)
fusiones = []
for _ in range(30):
    pares = Counter()
    for w, f in vocab.items():
        s = w.split()
        for a, b in zip(s, s[1:]):
            pares[a, b] += f
    (a, b), f = pares.most_common(1)[0]
    fusiones.append(a + b)
    patron = re.compile(r"(?<!\S)" + re.escape(a + " " + b) + r"(?!\S)")
    vocab = Counter({patron.sub(a + b, w): c for w, c in vocab.items()})
print("Primeras 12 fusiones:", fusiones[:12])
print("Tokens de 'contadora':", [w for w in vocab if w.replace(" ", "").replace("</w>", "") == "contadora"])

frases = [["<s>"] + re.findall(r"\w+", f) + ["</s>"] for f in texto.split("\n")]
conteos = defaultdict(Counter)
for f in frases:
    for a, b in zip(f, f[1:]):
        conteos[a][b] += 1

def siguiente(palabra, T):
    opciones = list(conteos[palabra]); logits = np.log(np.array([conteos[palabra][o] for o in opciones], float))
    p = np.exp(logits / T); return opciones, p / p.sum()

for T in [0.3, 1.0, 2.0]:
    op, p = siguiente("el", T)
    H = -np.sum(p * np.log2(p))
    print(f"\nT = {T}: después de 'el' →", {o: round(float(x), 3) for o, x in sorted(zip(op, p), key=lambda t: -t[1])}, f"| entropía = {H:.3f} bits")

rng = np.random.default_rng(4)
for T in [0.3, 1.5]:
    w, salida = "<s>", []
    while w != "</s>" and len(salida) < 15:
        op, p = siguiente(w, T); w = op[rng.choice(len(op), p=p)]; salida.append(w)
    print(f"Texto generado con T = {T}:", " ".join(x for x in salida if x != "</s>"))

N, D = 70e9, 1.4e12
print(f"\nCosto de entrenamiento de Chinchilla ≈ 6·N·D = {6 * N * D:.2e} operaciones | tokens por parámetro = {D / N:.0f}")
```

**Interpretación:** BPE descubre solo, contando pares, las piezas frecuentes del corpus: terminaciones, raíces como "cont" y palabras completas que se repiten mucho. Es exactamente lo que hacen los tokenizadores reales con miles de millones de palabras. El modelo de bigramas es un modelo de lenguaje en miniatura: solo mira la palabra anterior y solo conoce estas seis frases. Con temperatura baja la distribución se concentra en la palabra más frecuente y la entropía baja; con temperatura alta se aplana y el texto se vuelve más variado y menos coherente. Un LLM hace lo mismo, pero condiciona en miles de tokens anteriores con una red de miles de millones de parámetros en lugar de una tabla de conteos.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("La tarea de preentrenamiento de un modelo como GPT o Claude es:", ["Clasificar sentimientos", "Predecir el siguiente token", "Traducir", "Responder preguntas de un examen"], 1, ""),
        Q("Al bajar la temperatura hacia 0, las respuestas son:", ["Más variadas", "Más predecibles y repetitivas", "Más largas", "Más precisas siempre"], 1, ""),
        Q("Según Chinchilla, para un presupuesto de cómputo óptimo se usan unos:", ["2 tokens por parámetro", "20 tokens por parámetro", "2.000 tokens por parámetro", "1 token por parámetro"], 1, ""),
        Q("En RLHF, las personas:", ["Escriben todo el corpus", "Comparan respuestas para entrenar un modelo de recompensa", "Programan las reglas", "Eligen la temperatura"], 1, ""),
        Q("Las alucinaciones de un LLM se explican sobre todo porque:", ["Tiene virus", "Genera la continuación más plausible, no necesariamente la verdadera", "Le falta memoria RAM", "Usa pocos tokens"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14. IA GENERATIVA MÁS ALLÁ DEL TEXTO
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14 (Avanzado): IA Generativa: Autoencoders, GAN, Difusión y Multimodalidad", [
    L(14, 1, "14.1 Autoencoders y autoencoders variacionales", "lectura", r"""
### Comprimir y reconstruir
Un **autoencoder** es una red con forma de reloj de arena:
- el **codificador** comprime la entrada en un vector pequeño, el **código latente**;
- el **decodificador** intenta reconstruir la entrada a partir de ese código.

Se entrena para que la salida se parezca lo más posible a la entrada. Como el código es pequeño, la red está obligada a guardar solo **lo esencial**. Es una versión no lineal del PCA del Módulo 5: un autoencoder lineal con pérdida cuadrática aprende el mismo subespacio que PCA.

### Usos
- Compresión y reducción de dimensión.
- Eliminación de ruido (*denoising autoencoders*).
- **Detección de anomalías:** un autoencoder entrenado con transacciones normales reconstruye mal las fraudulentas; un error de reconstrucción alto es una alerta.

### Autoencoder variacional (VAE)
Kingma y Welling (2014) hicieron que el codificador produzca una **distribución** (una media y una varianza) en lugar de un punto, y obligaron a que el espacio latente se parezca a una normal estándar. Resultado: el espacio latente queda **ordenado y continuo**, y se pueden **generar** datos nuevos tomando un punto al azar de la normal y pasándolo por el decodificador.

### El espacio latente
Moverse en línea recta entre los códigos de dos imágenes produce una transición gradual entre ellas. En los modelos generativos de imágenes actuales, la generación ocurre en un espacio latente comprimido por un autoencoder, lo que ahorra muchísimo cómputo (Rombach et al., 2022).
"""),
    L(14, 2, "14.2 Redes generativas adversarias (GAN)", "lectura", r"""
### Un falsificador y un detective
Goodfellow et al. (2014) propusieron entrenar dos redes que compiten:
- El **generador** $G$ toma ruido aleatorio y produce una imagen falsa.
- El **discriminador** $D$ recibe imágenes reales y falsas y trata de distinguirlas.

$$\min_G\max_D\ \mathbb{E}[\log D(x_{\text{real}})] + \mathbb{E}[\log(1 - D(G(z)))]$$
El generador mejora para engañar al discriminador, y el discriminador mejora para no dejarse engañar. Si el juego llega al equilibrio, las imágenes falsas son indistinguibles de las reales.

### Logros
StyleGAN (Karras et al., 2019) generó rostros fotorrealistas de personas que no existen. Las GAN dominaron la generación de imágenes entre 2014 y 2021.

### Problemas
- **Entrenamiento inestable:** el juego entre dos redes puede oscilar sin converger.
- **Colapso de modos:** el generador aprende a producir unas pocas imágenes que engañan bien y deja de generar variedad.
- Difíciles de controlar con texto.

### Deepfakes
La misma tecnología permite suplantar rostros y voces. Los riesgos incluyen fraude (llamadas con la voz falsa de un directivo para autorizar transferencias), desinformación y violencia contra personas cuya imagen se usa sin consentimiento. La regulación europea exige marcar el contenido generado o manipulado por IA y la investigación en **detección** y **marcas de agua** avanza, pero ningún método es infalible.
"""),
    L(14, 3, "14.3 Modelos de difusión", "lectura", r"""
### Aprender a quitar ruido
Los modelos de difusión (Sohl-Dickstein et al., 2015; Ho, Jain y Abbeel, 2020) son la base de la mayoría de generadores actuales de imágenes y de video.

**Proceso hacia adelante (fijo, no se aprende):** a una imagen real se le agrega ruido gaussiano en muchos pasos pequeños hasta que queda convertida en ruido puro:
$$\mathbf{x}_t = \sqrt{\bar{\alpha}_t}\,\mathbf{x}_0 + \sqrt{1 - \bar{\alpha}_t}\,\boldsymbol{\epsilon}, \quad \boldsymbol{\epsilon} \sim N(0, I)$$
$\bar{\alpha}_t$ baja de 1 a casi 0 a medida que avanza $t$.

**Proceso hacia atrás (se aprende):** una red neuronal aprende a **predecir el ruido** que se agregó en cada paso. Se entrena con una pérdida sencilla: el error cuadrático entre el ruido real y el predicho.

**Generar:** se parte de ruido puro y se aplica la red paso a paso, quitando un poco de ruido cada vez, hasta obtener una imagen nueva.

### Guiar con texto
Para generar "una vitrina de zapatos de cuero con luz cálida", la red que quita el ruido recibe también el **embedding del texto**, y se usa la técnica de *classifier-free guidance* (Ho y Salimans, 2022) para que la imagen siga la descripción con más fuerza.

### Por qué desplazaron a las GAN
| | GAN | Difusión |
|---|---|---|
| Entrenamiento | Inestable | Estable (una sola red, una pérdida simple) |
| Diversidad | Colapso de modos | Alta |
| Velocidad al generar | Un paso | Muchos pasos (se ha reducido con técnicas de destilación) |
| Control con texto | Difícil | Natural |
"""),
    L(14, 4, "14.4 Modelos multimodales", "lectura", r"""
### Un mismo espacio para texto e imágenes
**CLIP** (Radford et al., 2021) entrenó dos codificadores, uno de imágenes y otro de texto, con 400 millones de pares imagen–descripción tomados de internet. El objetivo **contrastivo**: el embedding de cada imagen debe quedar cerca del de su descripción y lejos del de las demás.

Resultado: un espacio compartido donde se puede
- buscar imágenes con una frase,
- clasificar imágenes en categorías nuevas **sin reentrenar** (*zero-shot*): se compara la imagen con frases como "una foto de un perro", "una foto de un gato",
- y guiar a los generadores de imágenes con texto.

### Modelos de lenguaje que ven y escuchan
Los asistentes actuales aceptan imágenes, documentos, audio y video. Una arquitectura común: un codificador convierte la imagen (dividida en parches) en una secuencia de vectores que el Transformer de lenguaje procesa **como si fueran tokens** junto con el texto. Así puede leer una factura escaneada, interpretar una gráfica o describir una radiografía.

### Aplicaciones por área profesional
| Área | Aplicación |
|---|---|
| Salud | Apoyo a la lectura de imágenes, transcripción y resumen de consultas, explicación de resultados al paciente |
| Contabilidad | Extracción de datos de facturas y soportes, conciliaciones, revisión de documentos |
| Administración | Resumen de reuniones, redacción de informes, análisis de encuestas abiertas |
| Ingeniería | Inspección visual de defectos, documentación técnica, generación de código |

### Límites que hay que recordar
- Los modelos multimodales también alucinan: pueden "leer" un número que no está en la imagen.
- En salud, un sistema que apoya diagnósticos es un **dispositivo médico** y requiere validación clínica y aprobación regulatoria; un asistente general no es un sustituto del profesional.
- Las imágenes y documentos pueden contener datos personales sensibles (Módulo 16).
"""),
    L(14, 5, "14.5 Práctica: autoencoder y el proceso de difusión", "practica", SETUP + r"""
### Enunciado
1. Entrena un **autoencoder** con cuello de botella de 8 neuronas sobre los dígitos de $8 \times 8$ y compara su error de reconstrucción con el de PCA de 8 componentes.
2. Usa el error de reconstrucción para **detectar anomalías**: compara el error de dígitos normales con el de imágenes de ruido.
3. Aplica el **proceso de difusión hacia adelante** a un dígito con $\bar{\alpha}_t$ = 1; 0,7; 0,4; 0,1 y 0,01, y mide la correlación de cada imagen ruidosa con la original.

```python
import numpy as np
import warnings
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPRegressor
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
warnings.filterwarnings("ignore")

X = load_digits().data / 16
X_tr, X_te = train_test_split(X, test_size=0.3, random_state=0)

ae = MLPRegressor(hidden_layer_sizes=(32, 8, 32), activation="relu", max_iter=600, random_state=0).fit(X_tr, X_tr)
rec_ae = ae.predict(X_te)
pca = PCA(8).fit(X_tr); rec_pca = pca.inverse_transform(pca.transform(X_te))
print("Error cuadrático medio de reconstrucción | autoencoder:", round(np.mean((rec_ae - X_te) ** 2), 5),
      "| PCA:", round(np.mean((rec_pca - X_te) ** 2), 5))

rng = np.random.default_rng(0)
ruido = rng.uniform(0, 1, (50, 64))
err_normal = np.mean((ae.predict(X_te) - X_te) ** 2, axis=1)
err_ruido = np.mean((ae.predict(ruido) - ruido) ** 2, axis=1)
umbral = np.quantile(err_normal, 0.99)
print("Error medio en dígitos:", round(err_normal.mean(), 4), "| en ruido:", round(err_ruido.mean(), 4))
print("Imágenes de ruido detectadas como anómalas:", int((err_ruido > umbral).sum()), "de", len(ruido))

x0 = X_te[0] * 2 - 1
fig, ax = plt.subplots(1, 6, figsize=(13, 2.6))
ax[0].imshow(rec_ae[0].reshape(8, 8), cmap="gray"); ax[0].set_title("Reconstruida"); ax[0].axis("off")
for a, ab in zip(ax[1:], [1, 0.7, 0.4, 0.1, 0.01]):
    xt = np.sqrt(ab) * x0 + np.sqrt(1 - ab) * rng.normal(0, 1, 64)
    print(f"ᾱ = {ab:<5}: correlación con la original = {np.corrcoef(xt, x0)[0, 1]:.3f}")
    a.imshow(xt.reshape(8, 8), cmap="gray"); a.set_title(f"ᾱ = {ab}"); a.axis("off")
plt.show()
```

**Interpretación:** el autoencoder, con solo 8 números por imagen en el centro, reconstruye los dígitos, pero con un error **mayor** que PCA con 8 componentes. Con 1.257 imágenes pequeñas, la red no alcanza a sacarle provecho a su flexibilidad no lineal, y PCA es la mejor compresión lineal posible: más complejo no significa automáticamente mejor, y por eso siempre se compara contra una línea base sencilla. Aun así, el autoencoder cumple su otro papel: como solo aprendió a reconstruir dígitos, reconstruye muy mal el ruido, y las 50 imágenes de ruido quedan por encima del umbral, que es la lógica de la detección de anomalías. En el proceso de difusión, la correlación con la original cae a medida que $\bar{\alpha}_t$ baja, hasta que casi no queda rastro del dígito. Un modelo de difusión aprende a recorrer ese camino al revés.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("Un autoencoder se entrena para que su salida sea:", ["Una etiqueta de clase", "Lo más parecida posible a su entrada", "Ruido aleatorio", "El siguiente token"], 1, ""),
        Q("En una GAN, el discriminador intenta:", ["Generar imágenes", "Distinguir datos reales de falsos", "Quitar ruido", "Comprimir imágenes"], 1, ""),
        Q("En un modelo de difusión, la red neuronal aprende a:", ["Agregar ruido", "Predecir el ruido que se agregó para poder quitarlo", "Clasificar imágenes", "Tokenizar"], 1, ""),
        Q("CLIP permite clasificar imágenes en categorías nuevas sin reentrenar porque:", ["Usa convoluciones", "Pone imágenes y textos en un mismo espacio de embeddings", "Es una GAN", "Tiene más capas"], 1, ""),
        Q("Un error de reconstrucción alto en un autoencoder entrenado con datos normales sugiere:", ["Que el dato es normal", "Que el dato es anómalo", "Que falta temperatura", "Que hay sobreajuste"], 1, ""),
    ]),
])

MODULES = [M12, M13, M14]
