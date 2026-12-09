"""Nivel intermedio (I): Módulos 6 a 8 (probabilidad y distribuciones)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 6. PROBABILIDAD
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6 (Intermedio): Fundamentos de Probabilidad", [
    L(6, 1, "6.1 Experimentos, eventos y enfoques de la probabilidad", "lectura", r"""
### Conceptos básicos
- **Experimento aleatorio:** su resultado no se conoce de antemano (lanzar un dado, seleccionar un hogar, medir el tiempo de atención).
- **Espacio muestral** $\Omega$: el conjunto de todos los resultados posibles. Dado: $\Omega = \{1, 2, 3, 4, 5, 6\}$.
- **Evento:** un subconjunto de $\Omega$. "Sale par": $A = \{2, 4, 6\}$.

### Operaciones con eventos
| Operación | Notación | Significado |
|---|---|---|
| Unión | $A \cup B$ | Ocurre $A$, o $B$, o ambos |
| Intersección | $A \cap B$ | Ocurren ambos |
| Complemento | $A^c$ | No ocurre $A$ |
| Excluyentes | $A \cap B = \varnothing$ | No pueden ocurrir juntos |

### Tres enfoques
1. **Clásico (Laplace):** si los resultados son igualmente probables, $P(A) = \dfrac{\text{casos favorables}}{\text{casos posibles}}$. $P(\text{par}) = 3/6$.
2. **Frecuentista:** $P(A)$ es el límite de la frecuencia relativa cuando el experimento se repite muchas veces. Así se estima la probabilidad de que un vuelo se retrase.
3. **Subjetivo (bayesiano):** grado de creencia coherente de una persona, que se actualiza con evidencia (Módulo 16).

### Axiomas de Kolmogorov (1933)
1. $P(A) \ge 0$.
2. $P(\Omega) = 1$.
3. Si $A_1, A_2, \dots$ son mutuamente excluyentes, $P(\bigcup A_i) = \sum P(A_i)$.

Todos los enfoques cumplen estos axiomas; de ellos se deduce el resto de la teoría. Por ejemplo, $P(A^c) = 1 - P(A)$ y $P(\varnothing) = 0$.

### La ley de los grandes números
La frecuencia relativa de un evento **converge** a su probabilidad cuando el número de repeticiones crece. No dice que los resultados "se compensen": después de 5 caras seguidas, la probabilidad de cara sigue siendo 1/2 (la **falacia del jugador**).
"""),
    L(6, 2, "6.2 Técnicas de conteo", "lectura", r"""
### Principio multiplicativo
Si una tarea tiene $k$ etapas con $n_1, n_2, \dots, n_k$ opciones, hay $n_1 \times n_2 \times \cdots \times n_k$ formas de hacerla. Una placa colombiana con 3 letras (26 opciones) y 3 dígitos admite $26^3 \times 10^3 = 17{,}6$ millones de combinaciones.

### Permutaciones: importa el orden
- Ordenar $n$ objetos distintos: $n!$
- Elegir y ordenar $r$ de $n$:
$$P(n, r) = \frac{n!}{(n-r)!}$$
*Ejemplo:* presidente, vicepresidente y tesorero entre 10 personas: $10 \times 9 \times 8 = 720$.

### Combinaciones: no importa el orden
$$\binom{n}{r} = C(n, r) = \frac{n!}{r!\,(n-r)!}$$
*Ejemplo:* un comité de 3 entre 10 personas: $720/3! = 120$. Cada comité corresponde a $3! = 6$ ordenaciones.

### Aplicación: probabilidad de ganar el Baloto
En la modalidad clásica se eligen 5 números de 43 (sin orden) y una superbalota de 16:
$$\binom{43}{5} \times 16 = 962.598 \times 16 = 15.401.568$$
La probabilidad de acertar todo con un tiquete es $1/15.401.568 \approx 6{,}5 \times 10^{-8}$.

### Permutaciones con repetición
El número de arreglos distintos de las letras de ESTADISTICA (11 letras: S tres veces, T dos, A dos, I dos) es
$$\frac{11!}{3!\,2!\,2!\,2!} = 831.600$$

### Cuándo usar cada una
| ¿Importa el orden? | ¿Se repite? | Fórmula |
|---|---|---|
| Sí | Sí | $n^r$ |
| Sí | No | $n!/(n-r)!$ |
| No | No | $\binom{n}{r}$ |
"""),
    L(6, 3, "6.3 Reglas de la suma, probabilidad condicional e independencia", "lectura", r"""
### Regla de la suma
$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$
Se resta la intersección porque se contó dos veces. Si $A$ y $B$ son excluyentes, $P(A \cap B) = 0$.

### Probabilidad condicional
La probabilidad de $A$ **sabiendo** que ocurrió $B$:
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}, \quad P(B) > 0$$
Condicionar es **reducir el espacio muestral** a $B$. En la tabla del Módulo 5, $P(\text{fuma} \mid \text{hombre}) = 180/500 = 0{,}36$.

### Regla de la multiplicación
$$P(A \cap B) = P(B)\,P(A \mid B) = P(A)\,P(B \mid A)$$
*Ejemplo:* en un lote de 20 piezas hay 3 defectuosas. Se sacan 2 sin reposición. $P(\text{ambas defectuosas}) = \frac{3}{20} \times \frac{2}{19} = 0{,}0158$.

### Independencia
$A$ y $B$ son **independientes** si
$$P(A \cap B) = P(A)\,P(B) \iff P(A \mid B) = P(A)$$
Saber que ocurrió $B$ no cambia la probabilidad de $A$.

**Independientes no es lo mismo que excluyentes.** Si $A$ y $B$ son excluyentes y tienen probabilidad positiva, saber que ocurrió $B$ garantiza que no ocurrió $A$: son **dependientes**.

### Confiabilidad de sistemas
- En **serie** (falla si falla cualquier componente), con componentes independientes de confiabilidad $p_i$: $R = \prod p_i$.
- En **paralelo** (falla solo si fallan todos): $R = 1 - \prod (1 - p_i)$.

Dos servidores en paralelo con 95% de disponibilidad cada uno dan $1 - 0{,}05^2 = 99{,}75\%$.
"""),
    L(6, 4, "6.4 Probabilidad total y teorema de Bayes", "lectura", r"""
### Ley de la probabilidad total
Si $B_1, \dots, B_k$ forman una **partición** de $\Omega$ (excluyentes y cubren todo):
$$P(A) = \sum_{j=1}^{k} P(A \mid B_j)\,P(B_j)$$

### Teorema de Bayes
$$P(B_j \mid A) = \frac{P(A \mid B_j)\,P(B_j)}{\sum_i P(A \mid B_i)\,P(B_i)}$$
Invierte la condicional: de "probabilidad del síntoma dado la enfermedad" a "probabilidad de la enfermedad dado el síntoma".

### Ejemplo clásico: pruebas diagnósticas
Una enfermedad tiene **prevalencia** de 1%. La prueba tiene **sensibilidad** de 95% ($P(+ \mid E) = 0{,}95$) y **especificidad** de 90% ($P(- \mid E^c) = 0{,}90$). Si alguien sale positivo, ¿cuál es la probabilidad de que esté enfermo?
$$P(E \mid +) = \frac{0{,}95 \times 0{,}01}{0{,}95 \times 0{,}01 + 0{,}10 \times 0{,}99} = \frac{0{,}0095}{0{,}1085} = 0{,}0876$$
**Solo 8,8%.** De cada 10.000 personas, 95 enfermas dan positivo, pero también 990 sanas: los falsos positivos son mayoría porque la enfermedad es rara.

### Árbol de frecuencias naturales
Pensar en 10.000 personas en lugar de probabilidades hace el cálculo intuitivo (Gigerenzer y Hoffrage, 1995):
| | Positivo | Negativo | Total |
|---|---|---|---|
| Enfermos | 95 | 5 | 100 |
| Sanos | 990 | 8.910 | 9.900 |
| Total | 1.085 | 8.915 | 10.000 |

### La falacia del fiscal
Confundir $P(\text{evidencia} \mid \text{inocente})$ con $P(\text{inocente} \mid \text{evidencia})$. Que una coincidencia de ADN tenga probabilidad de 1 en 1 millón en un inocente **no** significa que la probabilidad de inocencia sea 1 en 1 millón: depende de cuántos posibles sospechosos haya (la probabilidad *a priori*).
"""),
    L(6, 5, "6.5 Práctica: probabilidad por simulación y por fórmula", "practica", SETUP + r"""
### Enunciado
1. Simula 100.000 lanzamientos de dos dados y estima la probabilidad de que la suma sea 7. Compárala con el valor exacto.
2. **Problema del cumpleaños:** ¿cuál es la probabilidad de que en un grupo de 23 personas al menos dos cumplan años el mismo día (365 días equiprobables)? Calcúlala exacta y por simulación.
3. Con el ejemplo de la prueba diagnóstica (prevalencia 1%, sensibilidad 95%, especificidad 90%), calcula $P(E \mid +)$. ¿Cuál sería con prevalencia de 10%?
4. ¿Cuántas formas hay de elegir 5 números de 43?

```python
import numpy as np
from math import comb, prod

rng = np.random.default_rng(2027)
d = rng.integers(1, 7, size=(100_000, 2))
print("P(suma = 7) simulada:", (d.sum(axis=1) == 7).mean(), "| exacta:", round(6 / 36, 4))

n = 23
p_exacta = 1 - prod((365 - i) / 365 for i in range(n))
cumple = rng.integers(0, 365, size=(50_000, n))
p_sim = np.mean([len(np.unique(f)) < n for f in cumple])
print("Cumpleaños exacta:", round(p_exacta, 4), "| simulada:", round(p_sim, 4))

def bayes(prev, sens=0.95, esp=0.90):
    return sens * prev / (sens * prev + (1 - esp) * (1 - prev))

print("P(E|+) con prevalencia 1%:", round(bayes(0.01), 4))
print("P(E|+) con prevalencia 10%:", round(bayes(0.10), 4))
print("C(43, 5) =", comb(43, 5))
```

**Interpretación:** la simulación se acerca al valor exacto porque, por la ley de los grandes números, la frecuencia relativa converge a la probabilidad. El problema del cumpleaños sorprende: con solo 23 personas la probabilidad de una coincidencia supera el 50%, porque hay $\binom{23}{2} = 253$ pares posibles. En la prueba diagnóstica, el valor predictivo positivo depende mucho de la prevalencia: la misma prueba es mucho más útil en una población de alto riesgo que en un tamizaje masivo.
"""),
    quiz(6, 6, "Quiz Módulo 6", [
        Q("Si P(A) = 0,4, P(B) = 0,5 y P(A ∩ B) = 0,2, entonces P(A ∪ B) es:", ["0,9", "0,7", "0,2", "0,1"], 1, ""),
        Q("Con los datos anteriores, A y B son:", ["Excluyentes", "Independientes", "Dependientes", "Complementarios"], 1, "0,4 × 0,5 = 0,2 = P(A ∩ B)."),
        Q("¿De cuántas formas se elige un comité de 4 personas entre 9?", ["36", "126", "3.024", "6.561"], 1, "C(9, 4) = 126."),
        Q("Una prueba con alta sensibilidad aplicada a una enfermedad muy rara produce:", ["Pocos falsos positivos", "Un valor predictivo positivo bajo", "Una prevalencia alta", "Un valor predictivo positivo de 100%"], 1, ""),
        Q("Dos eventos excluyentes con probabilidad positiva son:", ["Independientes", "Dependientes", "Iguales", "Complementarios siempre"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7. VARIABLES ALEATORIAS DISCRETAS
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7 (Intermedio): Variables Aleatorias Discretas", [
    L(7, 1, "7.1 Variables aleatorias, esperanza y varianza", "lectura", r"""
### Variable aleatoria
Una **variable aleatoria** asigna un número a cada resultado de un experimento. Es **discreta** si toma un número finito o contable de valores (número de clientes, de defectos) y **continua** si toma valores en un intervalo (Módulo 8).

### Función de probabilidad
$p(x) = P(X = x)$, con $p(x) \ge 0$ y $\sum_x p(x) = 1$. La **función de distribución acumulada** es $F(x) = P(X \le x)$.

### Esperanza (valor esperado)
$$E(X) = \mu = \sum_x x\,p(x)$$
Es el promedio de largo plazo si el experimento se repitiera muchas veces. No tiene que ser un valor posible: el número esperado de hijos puede ser 1,7.

### Varianza
$$\mathrm{Var}(X) = \sigma^2 = E[(X - \mu)^2] = E(X^2) - \mu^2$$

### Propiedades (muy usadas)
- $E(a + bX) = a + b\,E(X)$ y $\mathrm{Var}(a + bX) = b^2\,\mathrm{Var}(X)$.
- $E(X + Y) = E(X) + E(Y)$ **siempre**.
- $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y)$; si son independientes, la covarianza es cero.

### Ejemplo: una póliza de seguro
Una aseguradora cobra $500.000 por una póliza. Con probabilidad 0,002 paga $100 millones y con 0,01 paga $10 millones.
| Pago $x$ (millones) | 0 | 10 | 100 |
|---|---|---|---|
| $p(x)$ | 0,988 | 0,010 | 0,002 |

$E(X) = 10 \times 0{,}01 + 100 \times 0{,}002 = 0{,}3$ millones. La ganancia esperada por póliza es $0{,}5 - 0{,}3 = 0{,}2$ millones. La aseguradora gana porque vende **muchas** pólizas: por la ley de los grandes números, el pago promedio por póliza se acerca a 0,3.
"""),
    L(7, 2, "7.2 Distribuciones Bernoulli y binomial", "lectura", r"""
### Bernoulli
Un ensayo con dos resultados: éxito ($X = 1$) con probabilidad $p$ o fracaso ($X = 0$).
$$E(X) = p \qquad \mathrm{Var}(X) = p(1-p)$$
La varianza es máxima con $p = 0{,}5$: por eso, al calcular tamaños de muestra para proporciones sin información previa, se usa $p = 0{,}5$ (Módulo 10).

### Binomial
$X$ = número de éxitos en $n$ ensayos Bernoulli **independientes** con la **misma** probabilidad $p$:
$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \quad k = 0, 1, \dots, n$$
$$E(X) = np \qquad \mathrm{Var}(X) = np(1-p)$$

### Ejemplo
El 30% de los clientes de un banco usa la aplicación móvil. En una muestra de 10 clientes:
- $P(X = 3) = \binom{10}{3}(0{,}3)^3(0{,}7)^7 = 120 \times 0{,}027 \times 0{,}0824 = 0{,}2668$
- $P(X \le 1) = 0{,}7^{10} + 10(0{,}3)(0{,}7)^9 = 0{,}0282 + 0{,}1211 = 0{,}1493$
- $E(X) = 3$ y $\sigma = \sqrt{10 \times 0{,}3 \times 0{,}7} = 1{,}45$

### Condiciones que hay que verificar
1. Número de ensayos **fijo**.
2. Dos resultados posibles.
3. Probabilidad de éxito **constante**.
4. Ensayos **independientes**.

Si se muestrea **sin reposición** de una población pequeña, la condición 3 falla y la distribución correcta es la hipergeométrica (7.4). Si $n$ es menor que 5% de la población, la binomial es una buena aproximación.

### Forma
Simétrica si $p = 0{,}5$; asimétrica a la derecha si $p < 0{,}5$. Cuando $np \ge 10$ y $n(1-p) \ge 10$, se parece a una normal (Módulo 8).
"""),
    L(7, 3, "7.3 Distribución de Poisson", "lectura", r"""
### Cuándo aparece
Cuenta el número de eventos en un **intervalo** de tiempo o espacio cuando:
1. los eventos ocurren de forma independiente,
2. a una tasa promedio constante $\lambda$,
3. y dos eventos no ocurren exactamente al mismo tiempo.

*Ejemplos:* llamadas a un centro de atención por hora, accidentes en una vía por mes, defectos por metro de tela, mutaciones por segmento de ADN.

### Función de probabilidad
$$P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}, \quad k = 0, 1, 2, \dots$$
$$E(X) = \mathrm{Var}(X) = \lambda$$
Que media y varianza sean iguales es su **firma**. Si en los datos la varianza es mucho mayor que la media (**sobredispersión**), el modelo de Poisson no es adecuado y se usa la binomial negativa.

### Ejemplo
A una sala de urgencias llegan en promedio 4 pacientes por hora.
- $P(X = 0) = e^{-4} = 0{,}0183$
- $P(X = 6) = e^{-4}\,4^6/6! = 0{,}1042$
- $P(X > 6) = 1 - P(X \le 6) = 1 - 0{,}8893 = 0{,}1107$

Si el periodo cambia, la tasa cambia en proporción: en 30 minutos, $\lambda = 2$.

### Poisson como límite de la binomial
Si $n$ es grande y $p$ pequeño, $\text{Bin}(n, p) \approx \text{Poisson}(\lambda = np)$. Regla práctica: $n \ge 20$ y $p \le 0{,}05$. Bortkiewicz (1898) la usó para las muertes por coces de caballo en el ejército prusiano: muchos soldados, probabilidad diminuta.
"""),
    L(7, 4, "7.4 Hipergeométrica, geométrica y binomial negativa", "lectura", r"""
### Hipergeométrica: muestreo sin reposición
Una población de $N$ elementos tiene $K$ "éxitos". Se extraen $n$ sin reposición. $X$ = número de éxitos en la muestra:
$$P(X = k) = \frac{\binom{K}{k}\binom{N-K}{n-k}}{\binom{N}{n}}$$
$$E(X) = n\frac{K}{N} \qquad \mathrm{Var}(X) = n\frac{K}{N}\left(1 - \frac{K}{N}\right)\frac{N - n}{N - 1}$$
El factor $\frac{N-n}{N-1}$ es la **corrección por población finita**: muestrear sin reposición da menos variabilidad. Reaparece en el muestreo de encuestas (Módulo 15).

*Aplicación: muestreo de aceptación.* Un lote de 50 unidades tiene 5 defectuosas. Se inspeccionan 10 y se acepta el lote si no hay ninguna defectuosa:
$$P(X = 0) = \frac{\binom{45}{10}}{\binom{50}{10}} = 0{,}3106$$
El plan acepta este lote malo casi una de cada tres veces.

### Geométrica: ¿cuántos intentos hasta el primer éxito?
$$P(X = k) = (1-p)^{k-1}p, \quad k = 1, 2, \dots \qquad E(X) = \frac{1}{p}$$
Si 20% de las llamadas de televentas concretan una venta, se esperan 5 llamadas para la primera. Es **sin memoria**: haber fallado 10 veces no cambia la probabilidad del siguiente intento.

### Binomial negativa
Número de intentos hasta lograr $r$ éxitos: $E(X) = r/p$. También se usa como modelo de conteos con **sobredispersión** (varianza mayor que la media), muy común en datos reales de accidentes o de consultas médicas.

### Resumen
| Distribución | Cuenta | Parámetros | Media |
|---|---|---|---|
| Binomial | Éxitos en $n$ ensayos (con reposición) | $n, p$ | $np$ |
| Hipergeométrica | Éxitos en $n$ extracciones sin reposición | $N, K, n$ | $nK/N$ |
| Poisson | Eventos en un intervalo | $\lambda$ | $\lambda$ |
| Geométrica | Intentos hasta el primer éxito | $p$ | $1/p$ |
| Binomial negativa | Intentos hasta $r$ éxitos | $r, p$ | $r/p$ |
"""),
    L(7, 5, "7.5 Práctica: distribuciones discretas con scipy", "practica", SETUP + r"""
### Enunciado
1. El 30% de los clientes usa la app. En 10 clientes, calcula $P(X = 3)$, $P(X \le 1)$ y $P(X \ge 5)$.
2. A urgencias llegan 4 pacientes por hora (Poisson). Calcula $P(X = 0)$, $P(X > 6)$ y el número de llegadas que solo se supera con probabilidad menor a 5% (percentil 95).
3. Lote de 50 con 5 defectuosas; se inspeccionan 10. Calcula $P(X = 0)$ con la hipergeométrica y compárala con la binomial.
4. Compara $\text{Bin}(200;\ 0{,}02)$ con $\text{Poisson}(4)$ en $P(X = 4)$.

```python
from scipy import stats
import numpy as np
import matplotlib.pyplot as plt

b = stats.binom(n=10, p=0.3)
print("P(X=3):", round(b.pmf(3), 4), "| P(X<=1):", round(b.cdf(1), 4), "| P(X>=5):", round(b.sf(4), 4))

po = stats.poisson(mu=4)
print("P(X=0):", round(po.pmf(0), 4), "| P(X>6):", round(po.sf(6), 4), "| percentil 95:", po.ppf(0.95))

h = stats.hypergeom(M=50, n=5, N=10)          # M = población, n = éxitos, N = muestra
print("Hipergeométrica P(X=0):", round(h.pmf(0), 4), "| binomial:", round(stats.binom(10, 0.1).pmf(0), 4))

print("Bin(200; 0,02) P(X=4):", round(stats.binom(200, 0.02).pmf(4), 4), "| Poisson(4):", round(po.pmf(4), 4))

k = np.arange(0, 13)
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
ax[0].bar(k[:11], b.pmf(k[:11])); ax[0].set_title("Binomial(10; 0,3)")
ax[1].bar(k, po.pmf(k), color="tab:orange"); ax[1].set_title("Poisson(4)")
plt.show()
```

**Interpretación:** scipy usa la misma interfaz para todas las distribuciones: `pmf` (probabilidad puntual), `cdf` (acumulada), `sf` (cola superior, $1 - F$) y `ppf` (cuantiles). Para planear personal en urgencias, el percentil 95 es más útil que la media: dice cuántos pacientes hay que poder atender en una hora para cubrir el 95% de los casos. La hipergeométrica da una probabilidad de aceptación distinta de la binomial porque el lote es pequeño y se muestrea sin reposición.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("Si X ~ Binomial(20; 0,25), E(X) y Var(X) son:", ["5 y 3,75", "5 y 5", "4 y 3", "20 y 0,25"], 0, ""),
        Q("Una característica de la distribución de Poisson es que:", ["La media es mayor que la varianza", "La media es igual a la varianza", "Es simétrica siempre", "Tiene dos parámetros"], 1, ""),
        Q("Se extraen 5 cartas de una baraja sin reposición y se cuentan los ases. La distribución adecuada es:", ["Binomial", "Poisson", "Hipergeométrica", "Geométrica"], 2, ""),
        Q("Si Var(X) = 4, entonces Var(3 − 2X) es:", ["−8", "8", "16", "−5"], 2, "Var(a + bX) = b²Var(X) = 4 × 4."),
        Q("Si la probabilidad de éxito es 0,25, el número esperado de intentos hasta el primer éxito es:", ["2", "4", "0,25", "25"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8. VARIABLES ALEATORIAS CONTINUAS
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8 (Intermedio): Variables Aleatorias Continuas y la Normal", [
    L(8, 1, "8.1 Funciones de densidad, uniforme y exponencial", "lectura", r"""
### Densidad de probabilidad
Una variable continua se describe con una **función de densidad** $f(x) \ge 0$ con $\int_{-\infty}^{\infty} f(x)\,dx = 1$. Las probabilidades son **áreas**:
$$P(a \le X \le b) = \int_a^b f(x)\,dx = F(b) - F(a)$$
Consecuencia: $P(X = a) = 0$ para cualquier valor puntual, y da igual usar $<$ o $\le$. La densidad **no** es una probabilidad: puede ser mayor que 1.

$$E(X) = \int x\,f(x)\,dx \qquad \mathrm{Var}(X) = \int (x - \mu)^2 f(x)\,dx$$

### Uniforme continua $U(a, b)$
Todos los valores del intervalo son igualmente plausibles:
$$f(x) = \frac{1}{b - a} \quad E(X) = \frac{a + b}{2} \quad \mathrm{Var}(X) = \frac{(b - a)^2}{12}$$
Si un bus pasa cada 15 minutos y llegas al azar, la espera es $U(0, 15)$: en promedio 7,5 minutos, y $P(\text{esperar más de } 10) = 5/15 = 1/3$.

### Exponencial
Tiempo hasta el próximo evento en un proceso de Poisson con tasa $\lambda$:
$$f(x) = \lambda e^{-\lambda x} \quad F(x) = 1 - e^{-\lambda x} \quad E(X) = \frac{1}{\lambda} \quad \mathrm{Var}(X) = \frac{1}{\lambda^2}$$
Si llegan 4 pacientes por hora, el tiempo entre llegadas es exponencial con media 15 minutos. $P(\text{esperar más de 30 min}) = e^{-4 \times 0{,}5} = 0{,}135$.

Igual que la geométrica, la exponencial **no tiene memoria**: $P(X > s + t \mid X > s) = P(X > t)$. Por eso sirve para fallas aleatorias (componentes electrónicos) pero no para desgaste (llantas, personas).

### La conexión Poisson–exponencial
| Proceso de Poisson con tasa $\lambda$ | Distribución |
|---|---|
| Número de eventos en un tiempo $t$ | Poisson($\lambda t$) |
| Tiempo entre eventos | Exponencial($\lambda$) |
"""),
    L(8, 2, "8.2 La distribución normal", "lectura", r"""
### Densidad
$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\left[-\frac{(x - \mu)^2}{2\sigma^2}\right], \quad X \sim N(\mu, \sigma^2)$$
- Campana simétrica alrededor de $\mu$; media = mediana = moda.
- $\mu$ ubica la campana y $\sigma$ define su ancho.
- Los puntos de inflexión están en $\mu \pm \sigma$.
- El área total es 1 y las colas nunca tocan el eje.

### Por qué es tan importante
1. Muchas medidas biológicas y errores de medición se distribuyen aproximadamente normal (Gauss la usó para los errores de observación astronómica).
2. Por el **teorema del límite central** (Módulo 9), las sumas y promedios de muchas variables se distribuyen aproximadamente normal, sin importar la distribución original.
3. Es la base de la mayoría de intervalos de confianza y pruebas.

### Estandarización
Si $X \sim N(\mu, \sigma^2)$, entonces
$$Z = \frac{X - \mu}{\sigma} \sim N(0, 1)$$
Toda pregunta sobre una normal se reduce a la normal **estándar**, cuya función acumulada se escribe $\Phi(z)$.

### Valores que conviene recordar
| $z$ | $\Phi(z)$ | Uso |
|---|---|---|
| 1,282 | 0,900 | Percentil 90 |
| 1,645 | 0,950 | Una cola al 5% |
| 1,960 | 0,975 | Dos colas al 5% |
| 2,326 | 0,990 | Una cola al 1% |
| 2,576 | 0,995 | Dos colas al 1% |

Por simetría, $\Phi(-z) = 1 - \Phi(z)$.

### Combinaciones lineales
Si $X$ y $Y$ son normales independientes, $aX + bY$ también es normal, con media $a\mu_X + b\mu_Y$ y varianza $a^2\sigma_X^2 + b^2\sigma_Y^2$.
"""),
    L(8, 3, "8.3 Cálculos con la normal y aproximación a la binomial", "lectura", r"""
### Tres tipos de preguntas
Sea el puntaje de una prueba $X \sim N(500, 100^2)$.

**1. Probabilidad de un intervalo.** $P(X > 650)$:
$$z = \frac{650 - 500}{100} = 1{,}5 \Rightarrow P(Z > 1{,}5) = 1 - 0{,}9332 = 0{,}0668$$

**2. Probabilidad entre dos valores.** $P(400 < X < 600) = \Phi(1) - \Phi(-1) = 0{,}8413 - 0{,}1587 = 0{,}6827$.

**3. Cuantil (problema inverso).** ¿Qué puntaje deja al 10% superior? Se busca $z$ con $\Phi(z) = 0{,}90$, es decir $z = 1{,}2816$, y se desestandariza:
$$x = \mu + z\sigma = 500 + 1{,}2816 \times 100 = 628{,}2$$

### Aproximación normal a la binomial
Si $X \sim \text{Bin}(n, p)$ con $np \ge 10$ y $n(1-p) \ge 10$:
$$X \approx N\big(np,\ np(1-p)\big)$$
**Corrección por continuidad:** la binomial es discreta, así que $P(X \le k)$ se aproxima con $P(Y \le k + 0{,}5)$.

*Ejemplo:* 40% de los votantes apoya una propuesta. En una muestra de 200, ¿cuál es la probabilidad de que la apoyen 90 o más? $\mu = 80$, $\sigma = \sqrt{48} = 6{,}93$:
$$P(X \ge 90) \approx P\left(Z \ge \frac{89{,}5 - 80}{6{,}93}\right) = P(Z \ge 1{,}37) = 0{,}085$$
El valor exacto con la binomial es 0,0857.

### ¿Son normales mis datos?
- **Gráfico cuantil-cuantil (Q-Q):** si los puntos siguen la recta, los datos son compatibles con la normal; curvas en los extremos indican colas pesadas o asimetría.
- **Pruebas formales:** Shapiro-Wilk (la más potente para $n$ moderado), Kolmogorov-Smirnov, Jarque-Bera. Con muestras muy grandes rechazan por desviaciones mínimas sin importancia práctica: miren también el gráfico.
"""),
    L(8, 4, "8.4 Distribuciones derivadas de la normal: χ², t y F", "lectura", r"""
Estas tres distribuciones aparecen al construir intervalos y pruebas con datos normales. Dependen de los **grados de libertad** (g.l.).

### Chi-cuadrado
Si $Z_1, \dots, Z_k$ son normales estándar independientes:
$$\chi^2_k = Z_1^2 + \cdots + Z_k^2 \qquad E = k \qquad \mathrm{Var} = 2k$$
Solo toma valores positivos y es asimétrica a la derecha; con $k$ grande se acerca a la normal.
**Uso clave:** si los datos son normales, $\dfrac{(n-1)s^2}{\sigma^2} \sim \chi^2_{n-1}$. Sirve para intervalos y pruebas sobre la varianza y para las pruebas de bondad de ajuste e independencia (Módulo 13).

### t de Student
$$t_k = \frac{Z}{\sqrt{\chi^2_k / k}}$$
Simétrica como la normal, pero con **colas más pesadas**. Cuando $k \to \infty$, $t_k \to N(0,1)$; con 30 g.l. la diferencia ya es pequeña.
**Uso clave:** con datos normales y $\sigma$ desconocida,
$$\frac{\bar{X} - \mu}{s/\sqrt{n}} \sim t_{n-1}$$
William Gosset la publicó en 1908 con el seudónimo *Student* porque la cervecería Guinness, donde trabajaba controlando la calidad con muestras pequeñas, no permitía publicar a sus empleados.

### F de Fisher-Snedecor
$$F_{k_1, k_2} = \frac{\chi^2_{k_1}/k_1}{\chi^2_{k_2}/k_2}$$
**Uso clave:** comparar dos varianzas (Módulo 12), el ANOVA (Módulo 13) y la significancia global de una regresión (Módulo 14). Se cumple $t_k^2 = F_{1,k}$.

### Valores críticos frecuentes
| Distribución | Valor que deja 2,5% en la cola superior |
|---|---|
| $Z$ | 1,960 |
| $t_{10}$ | 2,228 |
| $t_{30}$ | 2,042 |
| $\chi^2_{10}$ | 20,483 |
| $F_{3, 20}$ | 3,859 |
"""),
    L(8, 5, "8.5 Práctica: la normal en la práctica", "practica", SETUP + r"""
### Enunciado
1. Si $X \sim N(500, 100^2)$, calcula $P(X > 650)$, $P(400 < X < 600)$ y el puntaje que deja al 10% superior.
2. En `bwght`, el peso al nacer (en gramos), ¿se parece a una normal? Usa la media y la desviación estándar muestrales para estimar con la normal la proporción con menos de 2.500 g y compárala con la proporción observada.
3. Haz la prueba de Shapiro-Wilk sobre una submuestra aleatoria de 500 pesos y un gráfico Q-Q.
4. Calcula $P(X \ge 90)$ si $X \sim \text{Bin}(200;\ 0{,}4)$, exacta y con la aproximación normal con corrección por continuidad.

```python
import numpy as np
import wooldridge as woo
from scipy import stats
import matplotlib.pyplot as plt

X = stats.norm(500, 100)
print("P(X>650):", round(X.sf(650), 4), "| P(400<X<600):", round(X.cdf(600) - X.cdf(400), 4), "| P90:", round(X.ppf(0.90), 1))

g = woo.data("bwght")["bwght"] * 28.35
m, s = g.mean(), g.std()
print("Bajo peso estimado con la normal:", round(stats.norm(m, s).cdf(2500), 4))
print("Bajo peso observado:", round((g < 2500).mean(), 4))

sub = g.sample(500, random_state=1)
W, p = stats.shapiro(sub)
print("Shapiro-Wilk: W =", round(W, 4), "| p =", round(p, 6))

print("Binomial exacta P(X>=90):", round(stats.binom(200, 0.4).sf(89), 4))
print("Aproximación normal:", round(stats.norm(80, np.sqrt(48)).sf(89.5), 4))

stats.probplot(g, dist="norm", plot=plt)
plt.title("Gráfico Q-Q del peso al nacer")
plt.show()
```

**Interpretación:** la normal describe bien el centro del peso al nacer, pero el gráfico Q-Q muestra que la cola izquierda es más pesada (más bebés muy pequeños de lo que predice la normal), y Shapiro-Wilk rechaza la normalidad. Aun así, la proporción de bajo peso que estima la normal está cerca de la observada. La aproximación normal a la binomial con corrección por continuidad queda muy cerca del valor exacto.
"""),
    quiz(8, 6, "Quiz Módulo 8", [
        Q("Si X es continua, P(X = 3) es:", ["f(3)", "F(3)", "0", "1"], 2, ""),
        Q("Si X ~ N(70, 10²), P(X < 50) es aproximadamente:", ["0,0228", "0,05", "0,16", "0,4772"], 0, "z = −2; Φ(−2) = 0,0228."),
        Q("La distribución t frente a la normal estándar tiene:", ["Colas más livianas", "Colas más pesadas", "Media distinta de cero", "Asimetría positiva"], 1, ""),
        Q("El tiempo entre llegadas de un proceso de Poisson sigue una distribución:", ["Uniforme", "Normal", "Exponencial", "Binomial"], 2, ""),
        Q("Con datos normales, (n − 1)s²/σ² sigue una distribución:", ["t con n − 1 g.l.", "χ² con n − 1 g.l.", "F", "Normal estándar"], 1, ""),
    ]),
])

MODULES = [M6, M7, M8]
