"""Microeconomía II: Módulos 5 a 8."""
from ._helpers import lesson as L, quiz, Q, module

# ---------------------------------------------------------------------------
# MÓDULO 5. PRODUCCIÓN Y COSTOS
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5: Teoría de la Producción y los Costos", [
    L(5, 1, "5.1 La empresa y la función de producción", "lectura", r"""
### La empresa
Organización que transforma **insumos** en **productos** con el objetivo (supuesto) de **maximizar beneficios**. Coase (1937, *The Nature of the Firm*) explicó que las empresas existen porque coordinar dentro de una organización puede ser más barato que usar el mercado (costos de transacción).

### Función de producción
$$Q = f(L, K)$$

### Corto plazo vs. largo plazo
- **Corto plazo:** al menos un factor es fijo (normalmente el capital $K$).
- **Largo plazo:** todos los factores son variables.

### Medidas de producto (corto plazo, $K$ fijo)
| Medida | Fórmula |
|---|---|
| Producto total | $PT = f(L, \bar K)$ |
| Producto medio | $PMe_L = Q/L$ |
| Producto marginal | $PMg_L = \partial Q/\partial L$ |

### Ley de los rendimientos marginales decrecientes
Con un factor fijo, al añadir unidades del factor variable, el producto marginal **termina disminuyendo**. Una panadería con un solo horno: el tercer panadero aporta menos que el segundo porque comparten el mismo horno.

### Relación PMg–PMe
- Si $PMg > PMe$, el $PMe$ sube.
- Si $PMg < PMe$, el $PMe$ baja.
- El $PMg$ corta al $PMe$ en su **máximo**.

### Etapas de la producción
I: $PMe$ creciente · II: $PMe$ decreciente y $PMg>0$ (zona racional) · III: $PMg<0$.
"""),
    L(5, 2, "5.2 Costos de corto plazo", "lectura", r"""
### Clasificación
| Costo | Definición |
|---|---|
| Costo fijo (CF) | No varía con $Q$ (arriendo, seguros) |
| Costo variable (CV) | Varía con $Q$ (materias primas, mano de obra por turno) |
| Costo total | $CT = CF + CV$ |
| Costo fijo medio | $CFMe = CF/Q$ (siempre decrece) |
| Costo variable medio | $CVMe = CV/Q$ |
| Costo total medio | $CTMe = CT/Q = CFMe + CVMe$ |
| Costo marginal | $CMg = \partial CT/\partial Q = \partial CV/\partial Q$ |

### Formas de las curvas
- $CVMe$ y $CTMe$ tienen forma de **U**.
- El $CMg$ corta a $CVMe$ y a $CTMe$ en sus **mínimos**.
- La distancia vertical entre $CTMe$ y $CVMe$ es el $CFMe$, que se reduce al aumentar $Q$.

### Dualidad producción–costos
$$CMg = \frac{w}{PMg_L} \qquad CVMe = \frac{w}{PMe_L}$$
Cuando el producto marginal decrece, el costo marginal crece. Los rendimientos decrecientes explican la forma de U.
"""),
    L(5, 3, "5.3 Producción y costos de largo plazo", "lectura", r"""
### Isocuantas
Combinaciones de $L$ y $K$ que producen la misma cantidad. Su pendiente es la **tasa marginal de sustitución técnica**:
$$TMST_{LK} = \frac{PMg_L}{PMg_K}$$

### Isocostos
$$C = wL + rK \qquad \text{pendiente} = -\frac{w}{r}$$

### Minimización de costos
$$\frac{PMg_L}{w} = \frac{PMg_K}{r}$$
El último peso gastado en cada factor debe rendir el mismo producto. Si sube el salario relativo, la empresa sustituye trabajo por capital (automatización).

### Rendimientos a escala
Si todos los factores se multiplican por $\lambda$:
| Resultado | Tipo |
|---|---|
| $f(\lambda L, \lambda K) > \lambda f$ | Crecientes |
| $= \lambda f$ | Constantes |
| $< \lambda f$ | Decrecientes |

En Cobb-Douglas $Q = AL^\alpha K^\beta$: crecientes si $\alpha+\beta>1$, constantes si $=1$ y decrecientes si $<1$.

### Curva de costo medio de largo plazo (CMeLP)
Es la **envolvente** de las curvas de costo medio de corto plazo.
- **Economías de escala:** el CMeLP baja al crecer la producción (especialización, indivisibilidades).
- **Deseconomías de escala:** el CMeLP sube (problemas de coordinación).
- **Escala mínima eficiente:** el nivel de producción donde el CMeLP alcanza su mínimo. Si es grande frente al mercado, tienden a existir pocas empresas (monopolio natural).

**Economías de alcance:** producir varios bienes juntos es más barato que por separado.
"""),
    L(5, 4, "5.4 Costos económicos vs. contables y beneficio", "lectura", r"""
### Costos explícitos e implícitos
- **Explícitos:** pagos monetarios (nómina, insumos, arriendo).
- **Implícitos:** costo de oportunidad de los recursos propios (el salario que el dueño dejó de ganar, el rendimiento de su capital invertido).

### Dos medidas de beneficio
$$\text{Beneficio contable} = IT - \text{costos explícitos}$$
$$\text{Beneficio económico} = IT - \text{costos explícitos} - \text{costos implícitos}$$

*Ejemplo:* una tienda factura 120 millones al año y tiene costos explícitos de 80 millones. El dueño dejó un empleo de 36 millones al año y tiene 50 millones invertidos que podrían rendir 10% (5 millones).
- Beneficio contable = 40 millones.
- Beneficio económico = 40 − 36 − 5 = −1 millón. Económicamente, **no conviene** seguir.

### Beneficio económico cero = beneficio "normal"
Un beneficio económico de cero significa que el negocio paga todos los factores a su costo de oportunidad. Es el resultado de largo plazo en competencia perfecta.

### Costos hundidos
No se recuperan y **no deben** entrar en la decisión de producir o cerrar.
"""),
    L(5, 5, "5.5 Práctica: curvas de costos", "practica", r"""
### Enunciado
$CT(q) = 100 + 10q + q^2$.
1. Identifica CF, CV, CMg, CVMe y CTMe.
2. Encuentra la escala eficiente (mínimo del CTMe) y comprueba que allí $CMg = CTMe$.
3. Grafica las curvas.

```python
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

q = sp.symbols("q", positive=True)
CT = 100 + 10*q + q**2
CF = 100
CV = CT - CF
CMg = sp.diff(CT, q)          # 10 + 2q
CTMe = CT / q                 # 100/q + 10 + q
CVMe = CV / q                 # 10 + q

q_ef = sp.solve(sp.diff(CTMe, q), q)[0]
print("Escala eficiente:", q_ef, "| CTMe:", CTMe.subs(q, q_ef), "| CMg:", CMg.subs(q, q_ef))
# q = 10, CTMe = 30, CMg = 30

f = {n: sp.lambdify(q, e) for n, e in {"CMg": CMg, "CTMe": CTMe, "CVMe": CVMe}.items()}
x = np.linspace(1, 25, 200)
for n, fn in f.items():
    plt.plot(x, fn(x) * np.ones_like(x), label=n)
plt.axvline(10, ls="--", c="gray")
plt.xlabel("q"); plt.ylabel("Costo"); plt.legend(); plt.title("Curvas de costo")
plt.show()
```

**Interpretación:** el CMg corta al CTMe en su mínimo (q = 10; costo 30). Este dato se reutiliza en el Módulo 6: si el mercado es competitivo, en el largo plazo el precio tenderá a 30.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("La ley de rendimientos marginales decrecientes se aplica:",
          ["En el largo plazo", "Cuando al menos un factor es fijo",
           "Solo a la agricultura", "Cuando hay rendimientos crecientes a escala"], 1, ""),
        Q("El costo marginal corta al costo total medio:",
          ["En su máximo", "En su mínimo", "Nunca", "Cuando el CF es cero"], 1, ""),
        Q("La condición de minimización de costos es:",
          ["PMgL = PMgK", "PMgL/w = PMgK/r", "w = r", "L = K"], 1, ""),
        Q("Q = L^0,4 K^0,4 presenta rendimientos a escala:",
          ["Crecientes", "Constantes", "Decrecientes", "Indeterminados"], 2, "0,4 + 0,4 < 1."),
        Q("Un beneficio económico de cero significa que:",
          ["La empresa pierde dinero", "Se cubren todos los costos de oportunidad",
           "El beneficio contable es cero", "La empresa debe cerrar"], 1, ""),
        Q("Con CT = 50 + 5q + 2q², el costo marginal en q = 3 es:",
          ["17", "11", "23", "5"], 0, "CMg = 5 + 4q = 17."),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 6. ESTRUCTURAS DE MERCADO
# ---------------------------------------------------------------------------
M6 = module(6, "Módulo 6: Estructuras de Mercado y Teoría de Juegos", [
    L(6, 1, "6.1 Competencia perfecta en el corto plazo", "lectura", r"""
### Supuestos
Muchos compradores y vendedores, producto homogéneo, información perfecta, libre entrada y salida. Cada empresa es **precio-aceptante**: su demanda es horizontal y $IMg = P$.

### Maximización del beneficio
$$\max_q\; \pi = Pq - CT(q) \Rightarrow P = CMg(q), \text{ con } CMg \text{ creciente}$$

### Beneficio
$$\pi = (P - CTMe)\, q$$

### Decisión de cierre temporal
- Si $P \geq \min CVMe$: producir (se cubren los costos variables y parte de los fijos).
- Si $P < \min CVMe$: **cerrar** temporalmente; la pérdida se limita al CF.

### Curva de oferta de la empresa
Es el tramo de la curva de **CMg por encima del mínimo del CVMe**. La oferta de mercado es la suma horizontal de las ofertas de las empresas.
"""),
    L(6, 2, "6.2 Competencia perfecta en el largo plazo y eficiencia", "lectura", r"""
### Entrada y salida
- Si $P > CTMe$ (beneficio económico positivo) → **entran** empresas → la oferta aumenta → el precio baja.
- Si $P < CTMe$ → **salen** empresas → el precio sube.

### Equilibrio de largo plazo
$$P = CMg = \min CTMe \quad \Rightarrow \quad \pi = 0$$

### Curva de oferta de largo plazo de la industria
| Tipo de industria | Oferta de LP |
|---|---|
| Costos constantes | Horizontal |
| Costos crecientes (los insumos se encarecen al expandirse) | Creciente |
| Costos decrecientes | Decreciente |

### Eficiencia
- **Eficiencia asignativa:** $P = CMg$, se produce hasta donde la valoración marginal iguala el costo marginal.
- **Eficiencia productiva:** se produce al mínimo costo medio.

La competencia perfecta es el **punto de referencia** para evaluar las demás estructuras.
"""),
    L(6, 3, "6.3 Monopolio", "lectura", r"""
### Fuentes del poder de monopolio
Control de un recurso clave, patentes y derechos de autor, licencias estatales, economías de escala (monopolio natural) y efectos de red.

### Ingreso marginal
El monopolista enfrenta la demanda de mercado con pendiente negativa. Para vender una unidad más debe bajar el precio de **todas** las unidades:
$$IMg = P + Q\frac{dP}{dQ} < P$$
Con demanda lineal $P = a - bQ$: $IMg = a - 2bQ$ (doble pendiente).

### Regla de maximización
$$IMg = CMg$$
El precio se lee en la curva de demanda para esa cantidad.

### Poder de mercado: índice de Lerner
$$L = \frac{P - CMg}{P} = \frac{1}{|\varepsilon_d|}$$
Cuanto más inelástica la demanda, mayor el margen. El monopolista siempre opera en el tramo **elástico**.

### Costo social
El monopolio produce **menos** y cobra **más** que la competencia: genera una **pérdida irrecuperable de eficiencia**. A esto se suma la posible **búsqueda de rentas** (gasto para obtener o mantener el monopolio).

### El monopolista no tiene curva de oferta
La cantidad ofrecida depende de la forma de la demanda, no solo del precio.
"""),
    L(6, 4, "6.4 Discriminación de precios y regulación del monopolio", "lectura", r"""
### Discriminación de precios
Cobrar precios distintos por el mismo bien, sin que la diferencia se deba a costos. Requiere poder de mercado, capacidad de segmentar y que no haya reventa.

| Grado | Mecanismo | Ejemplo |
|---|---|---|
| Primer grado (perfecta) | Cada cliente paga su disposición máxima | Subastas, negociación individual |
| Segundo grado | Precio según cantidad o versión | Descuentos por volumen, planes de datos |
| Tercer grado | Precio según grupo | Tarifas de estudiante, precios por país |

En tercer grado: $IMg_1 = IMg_2 = CMg$, y el grupo con demanda **más inelástica** paga más.

### Monopolio natural
Ocurre cuando una sola empresa abastece el mercado a menor costo que varias (CMeLP decreciente en el rango relevante): acueductos, redes eléctricas, gas domiciliario.

### Opciones de regulación
| Regla | Resultado |
|---|---|
| $P = CMg$ (eficiente) | La empresa pierde dinero: requiere subsidio |
| $P = CMe$ | Beneficio cero, algo de ineficiencia |
| Precio techo (*price cap*) | Incentiva reducir costos |
| Propiedad pública | Problemas de incentivos |

En Colombia, las comisiones de regulación (**CREG** para energía y gas, **CRA** para agua) fijan fórmulas tarifarias, y la **Superintendencia de Servicios Públicos** vigila.
"""),
    L(6, 5, "6.5 Competencia monopolística", "lectura", r"""
### Características (Chamberlin, 1933)
- Muchas empresas.
- Productos **diferenciados** (marca, calidad, ubicación, servicio).
- Libre entrada y salida.

Restaurantes, peluquerías, tiendas de ropa y cafés de especialidad son ejemplos típicos.

### Corto plazo
Cada empresa tiene algo de poder de mercado: demanda con pendiente negativa, produce donde $IMg = CMg$ y puede tener beneficios.

### Largo plazo
Los beneficios atraen entrada → la demanda de cada empresa se desplaza a la izquierda hasta que es **tangente** a su CTMe:
$$P = CTMe \;(\pi = 0) \quad \text{pero} \quad P > CMg$$

### Consecuencias
- **Exceso de capacidad:** se produce a la izquierda del mínimo del CTMe.
- **Margen sobre el costo marginal:** hay ineficiencia asignativa.
- **Beneficio social:** variedad de productos.
- **Publicidad y marcas:** pueden informar al consumidor o crear diferenciación percibida.
"""),
    L(6, 6, "6.6 Oligopolio, teoría de juegos y política de competencia", "lectura", r"""
### Oligopolio
Pocas empresas con **interdependencia estratégica**: lo que hace una afecta a las demás. Ejemplos en Colombia: telefonía móvil, cemento, aerolíneas, cerveza.

### Elementos de un juego
Jugadores, estrategias, pagos e información. **Equilibrio de Nash** (Nash, 1950): ningún jugador puede mejorar cambiando solo su estrategia, dadas las de los demás.

### Dilema del prisionero aplicado a un cártel
| | B coopera (precio alto) | B traiciona (precio bajo) |
|---|---|---|
| **A coopera** | 50, 50 | 10, 70 |
| **A traiciona** | 70, 10 | 30, 30 |

La estrategia dominante es traicionar: el equilibrio de Nash (30, 30) es peor para ambos que cooperar. Por eso los cárteles son inestables, aunque en **juegos repetidos** la cooperación puede sostenerse con estrategias como *tit-for-tat* (Axelrod, 1984).

### Modelos clásicos
| Modelo | Variable de decisión | Resultado |
|---|---|---|
| **Cournot** (1838) | Cantidades simultáneas | P entre monopolio y competencia |
| **Bertrand** (1883) | Precios simultáneos, producto homogéneo | $P = CMg$ con solo dos empresas |
| **Stackelberg** (1934) | Cantidades secuenciales | Ventaja del primer jugador |
| Empresa dominante | Una líder fija precio; seguidoras precio-aceptantes | |

Con demanda $P = a - Q$ y costo marginal $c$, en Cournot con $n$ empresas idénticas:
$$q_i = \frac{a - c}{n + 1}$$
Cuando $n \to \infty$, el resultado converge a la competencia perfecta.

### Política de competencia en Colombia
La **Superintendencia de Industria y Comercio (SIC)** es la autoridad de competencia (Ley 1340 de 2009). Sanciona acuerdos anticompetitivos (cárteles), abusos de posición dominante y controla integraciones empresariales. Casos conocidos incluyen sanciones a cárteles de azúcar, pañales y papel higiénico. Además, el programa de **delación** ofrece beneficios a quien confiese y aporte pruebas, lo que rompe la confianza dentro del cártel.
"""),
    L(6, 7, "6.7 Práctica: monopolio vs. competencia vs. Cournot", "practica", r"""
### Enunciado
Demanda de mercado $P = 100 - Q$; costo marginal constante $CMg = 20$ (sin costos fijos).
Compara competencia perfecta, monopolio y duopolio de Cournot: precio, cantidad, beneficios y pérdida de eficiencia.

```python
a, c = 100, 20

# Competencia perfecta: P = CMg
Q_c = a - c; P_c = c

# Monopolio: IMg = a - 2Q = c
Q_m = (a - c) / 2; P_m = a - Q_m
pi_m = (P_m - c) * Q_m
PIE_m = 0.5 * (P_m - c) * (Q_c - Q_m)
lerner = (P_m - c) / P_m

# Cournot con n empresas
def cournot(n):
    qi = (a - c) / (n + 1)
    Q = n * qi
    P = a - Q
    return qi, Q, P, (P - c) * qi

print(f"Competencia: Q={Q_c}, P={P_c}")
print(f"Monopolio:   Q={Q_m}, P={P_m}, π={pi_m}, PIE={PIE_m}, Lerner={lerner:.3f}")
for n in [2, 3, 10, 100]:
    qi, Q, P, pii = cournot(n)
    print(f"Cournot n={n:>3}: Q={Q:.2f}, P={P:.2f}, π por empresa={pii:.1f}")
```

**Resultados**
| Estructura | Q | P | Beneficio |
|---|---|---|---|
| Competencia | 80 | 20 | 0 |
| Monopolio | 40 | 60 | 1.600 (PIE = 800) |
| Cournot n = 2 | 53,3 | 46,7 | 711 cada una |

El índice de Lerner del monopolio es 0,667, igual a $1/|\varepsilon|$ en $P = 60, Q = 40$ ($|\varepsilon| = 1{,}5$). Al aumentar $n$, el precio converge a 20.
"""),
    quiz(6, 8, "Quiz Módulo 6", [
        Q("Una empresa competitiva cierra temporalmente si:",
          ["P < CTMe", "P < mín CVMe", "P = CMg", "Tiene pérdidas"], 1, ""),
        Q("En el largo plazo, en competencia perfecta:",
          ["P > CTMe", "P = CMg = mín CTMe", "P > CMg", "Hay exceso de capacidad"], 1, ""),
        Q("Con demanda P = 120 − 2Q y CMg = 40, el monopolista produce:",
          ["20", "40", "30", "10"], 0, "IMg = 120 − 4Q = 40 → Q = 20, P = 80."),
        Q("Si la elasticidad de la demanda es −4, el índice de Lerner es:",
          ["4", "0,25", "0,75", "1"], 1, ""),
        Q("En competencia monopolística de largo plazo:",
          ["P = CMg", "P = CTMe y P > CMg", "P > CTMe", "Hay una sola empresa"], 1, ""),
        Q("En el dilema del prisionero, el equilibrio de Nash:",
          ["Maximiza el pago conjunto", "Puede ser peor para todos que cooperar",
           "No existe", "Siempre es cooperar"], 1, ""),
        Q("En el modelo de Bertrand con productos homogéneos y costos iguales:",
          ["P = CMg", "P = precio de monopolio", "P entre ambos", "No hay equilibrio"], 0, ""),
        Q("La autoridad de competencia en Colombia es:",
          ["La DIAN", "La SIC", "El Banco de la República", "La CREG"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 7. MERCADOS DE FACTORES Y DISTRIBUCIÓN
# ---------------------------------------------------------------------------
M7 = module(7, "Módulo 7: Mercados de Factores, Trabajo y Distribución del Ingreso", [
    L(7, 1, "7.1 Demanda de trabajo", "lectura", r"""
### Demanda derivada
Las empresas no demandan trabajo por sí mismo, sino por lo que produce: es una **demanda derivada** de la demanda del bien final.

### Regla de contratación (mercados competitivos)
Se contrata hasta que el valor del producto marginal iguala el salario:
$$VPMg_L = P \cdot PMg_L = w$$
Con poder en el mercado de bienes se usa el **ingreso del producto marginal**: $IPMg_L = IMg \cdot PMg_L$.

La curva $VPMg_L$ es la curva de demanda de trabajo; tiene pendiente negativa por los rendimientos marginales decrecientes.

### Desplazamientos
- Precio del producto final.
- Cambio tecnológico (puede **complementar** o **sustituir** trabajo).
- Oferta de otros factores (más capital suele elevar el $PMg_L$).

### Lo mismo vale para el capital y la tierra
$$P \cdot PMg_K = r \qquad P \cdot PMg_T = \text{renta}$$
En competencia, cada factor recibe el valor de su contribución marginal (teoría de la productividad marginal, Clark, 1899).
"""),
    L(7, 2, "7.2 Oferta de trabajo, capital humano y diferencias salariales", "lectura", r"""
### Oferta de trabajo individual
Cada persona reparte su tiempo entre **trabajo** y **ocio**. Un aumento del salario genera:
- **Efecto sustitución:** el ocio se vuelve más caro → trabajar más.
- **Efecto ingreso:** se es más rico → demandar más ocio → trabajar menos.

Si el efecto ingreso domina a salarios altos, la curva de oferta se **dobla hacia atrás**.

### Capital humano (Becker, 1964; Mincer, 1974)
La educación y la experiencia son una inversión que aumenta la productividad. La **ecuación de Mincer**:
$$\ln w = \beta_0 + \beta_1 \,\text{educ} + \beta_2\, \text{exp} + \beta_3\, \text{exp}^2 + u$$
$\beta_1$ aproxima el retorno de un año adicional de educación (este modelo lo estimamos en el curso de Econometría).

### Fuentes de diferencias salariales
1. **Diferenciales compensatorios:** trabajos riesgosos, nocturnos o desagradables pagan más (Adam Smith, 1776).
2. Capital humano y habilidades.
3. **Señalización:** el título señala habilidad (Spence, 1973).
4. Sindicatos y negociación colectiva.
5. **Salarios de eficiencia:** pagar por encima del equilibrio reduce la rotación y aumenta el esfuerzo.
6. **Discriminación:** por sexo, raza u origen; la competencia tiende a reducirla, pero no la elimina.
7. **Superestrellas** (Rosen, 1981): pequeñas diferencias de talento generan enormes diferencias de ingreso.
"""),
    L(7, 3, "7.3 Monopsonio, salario mínimo e informalidad", "lectura", r"""
### Monopsonio
Un único (o dominante) comprador de trabajo. Para contratar más debe subir el salario a todos, así que el **costo marginal del trabajo** supera el salario. El monopsonista contrata **menos** y paga **menos** que en competencia.

### Salario mínimo
- **Mercado competitivo:** un mínimo por encima del equilibrio genera desempleo (más oferta, menos demanda).
- **Monopsonio:** un mínimo moderado puede **aumentar** el empleo y el salario a la vez.

Card y Krueger (1994, *American Economic Review*) compararon restaurantes de comida rápida en Nueva Jersey y Pensilvania tras un aumento del mínimo y no encontraron caída del empleo. El trabajo abrió un amplio debate empírico (Neumark y Wascher, 2000) y contribuyó al Nobel de Card en 2021.

### El caso colombiano: informalidad
En Colombia el salario mínimo es alto **en relación con el salario mediano**, y una proporción muy elevada de los ocupados trabaja en la **informalidad** (sin seguridad social o en empresas pequeñas no registradas). El DANE la mide con la Gran Encuesta Integrada de Hogares (GEIH).

Implicaciones:
- El mínimo actúa como piso solo en el sector formal; la informalidad funciona como válvula de escape.
- Los costos no salariales (aportes parafiscales y seguridad social) influyen en la contratación formal. La reducción de parafiscales en la Ley 1607 de 2012 es un caso de estudio frecuente sobre formalización.

Consulta las cifras más recientes de informalidad en el boletín de mercado laboral del DANE.
"""),
    L(7, 4, "7.4 Desigualdad y pobreza", "lectura", r"""
### Curva de Lorenz
Ordena a la población de menor a mayor ingreso y grafica el **porcentaje acumulado de ingreso** frente al **porcentaje acumulado de población**. La diagonal representa la igualdad perfecta.

### Coeficiente de Gini
$$G = \frac{A}{A + B}$$
donde $A$ es el área entre la diagonal y la curva de Lorenz. Va de 0 (igualdad perfecta) a 1 (desigualdad máxima). Colombia tiene uno de los Gini de ingreso más altos de América Latina según el DANE y el Banco Mundial.

Otras medidas: razón de quintiles (Q5/Q1), índice de Palma (10% más rico / 40% más pobre), índice de Theil.

### Pobreza en Colombia (DANE)
| Medida | Qué mide |
|---|---|
| Pobreza monetaria | Hogares con ingreso per cápita bajo la **línea de pobreza** (costo de una canasta básica) |
| Pobreza monetaria extrema | Ingreso bajo la línea de **indigencia** (canasta de alimentos) |
| Índice de Pobreza Multidimensional (IPM) | Privaciones en educación, niñez, trabajo, salud y vivienda (metodología Alkire-Foster, 2011) |

### ¿Por qué importa?
- Equidad y justicia (Rawls, 1971; utilitarismo; libertarismo de Nozick, 1974).
- Movilidad social e igualdad de oportunidades.
- La relación entre desigualdad y crecimiento es objeto de debate empírico.

### Instrumentos de política
Impuestos progresivos, transferencias monetarias condicionadas o no condicionadas, educación pública de calidad, salud universal. Toda política redistributiva enfrenta una **disyuntiva entre eficiencia y equidad** (Okun, 1975, el "balde que gotea").
"""),
    L(7, 5, "7.5 Práctica: curva de Lorenz y coeficiente de Gini", "practica", r"""
### Enunciado
Con los ingresos mensuales (miles de pesos) de 10 hogares, construye la curva de Lorenz, calcula el Gini y la razón Q5/Q1.

```python
import numpy as np
import matplotlib.pyplot as plt

ingresos = np.array([450, 600, 800, 950, 1200, 1500, 1900, 2600, 4200, 9800])

def gini(x):
    x = np.sort(x)
    n = len(x)
    i = np.arange(1, n + 1)
    return (2 * np.sum(i * x) / (n * np.sum(x))) - (n + 1) / n

x = np.sort(ingresos)
lorenz = np.insert(np.cumsum(x) / x.sum(), 0, 0)
pob = np.linspace(0, 1, len(lorenz))

print("Gini:", round(gini(ingresos), 3))
q = np.array_split(x, 5)
print("Q5/Q1:", round(q[-1].sum() / q[0].sum(), 2))

plt.plot(pob, lorenz, marker="o", label="Lorenz")
plt.plot([0, 1], [0, 1], "--", label="Igualdad perfecta")
plt.fill_between(pob, lorenz, pob, alpha=0.2)
plt.xlabel("% acumulado de hogares"); plt.ylabel("% acumulado del ingreso")
plt.legend(); plt.show()
```

**Reto:** descarga los microdatos de la GEIH del DANE, calcula el ingreso per cápita del hogar y estima el Gini usando los **factores de expansión** como ponderadores.
"""),
    quiz(7, 6, "Quiz Módulo 7", [
        Q("Una empresa competitiva contrata trabajo hasta que:",
          ["w = PMgL", "P·PMgL = w", "PMeL = w", "w = 0"], 1, ""),
        Q("La curva de oferta de trabajo se dobla hacia atrás cuando:",
          ["Domina el efecto sustitución", "Domina el efecto ingreso",
           "El salario baja", "Hay monopsonio"], 1, ""),
        Q("Bajo monopsonio, un salario mínimo moderado puede:",
          ["Reducir siempre el empleo", "Aumentar empleo y salario",
           "No tener efecto", "Eliminar el monopsonio"], 1, ""),
        Q("Un Gini de 0 indica:",
          ["Desigualdad máxima", "Igualdad perfecta", "Pobreza total", "Error de cálculo"], 1, ""),
        Q("El IPM del DANE mide:",
          ["Solo el ingreso", "Privaciones en varias dimensiones", "La inflación", "El desempleo"], 1, ""),
        Q("Un diferencial compensatorio explica que:",
          ["Los médicos ganen más que los cajeros",
           "Un trabajo nocturno o riesgoso pague más que uno similar diurno",
           "Los hombres ganen más que las mujeres", "Existan sindicatos"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 8. FALLAS DE MERCADO, EQUILIBRIO GENERAL Y ESTADO
# ---------------------------------------------------------------------------
M8 = module(8, "Módulo 8: Equilibrio General, Fallas de Mercado y Economía Pública", [
    L(8, 1, "8.1 Equilibrio general y eficiencia de Pareto", "lectura", r"""
### Equilibrio parcial vs. general
El equilibrio parcial analiza un mercado aislado. El **equilibrio general** (Walras, 1874; Arrow y Debreu, 1954) analiza todos los mercados simultáneamente y sus interacciones.

### Eficiencia de Pareto
Una asignación es **Pareto eficiente** si no es posible mejorar a alguien sin empeorar a otro.

Condiciones en una economía de intercambio y producción:
1. **Intercambio:** $TMS^A_{xy} = TMS^B_{xy}$ (curva de contrato en la caja de Edgeworth).
2. **Producción:** $TMST^x_{LK} = TMST^y_{LK}$.
3. **Combinación de productos:** $TMS_{xy} = TMT_{xy}$ (la tasa marginal de transformación, pendiente de la FPP).

### Teoremas fundamentales del bienestar
- **Primer teorema:** todo equilibrio competitivo es Pareto eficiente (si no hay fallas de mercado).
- **Segundo teorema:** cualquier asignación Pareto eficiente puede alcanzarse como equilibrio competitivo con una **redistribución adecuada de las dotaciones iniciales** (transferencias de suma fija).

### Limitaciones
La eficiencia de Pareto no dice nada de equidad: una asignación en la que una persona tiene todo es eficiente. Además, el primer teorema falla cuando hay externalidades, bienes públicos, poder de mercado o información asimétrica, que son los temas de este módulo.
"""),
    L(8, 2, "8.2 Externalidades", "lectura", r"""
### Definición
Efecto de la acción de un agente sobre el bienestar de otro que **no se refleja en los precios**.
- **Negativa:** contaminación, congestión, ruido.
- **Positiva:** vacunación, investigación, educación.

### Análisis
$$CMgS = CMgP + CMgE$$
Con externalidad negativa el mercado produce **demasiado**; con positiva, **muy poco**.

### Soluciones
| Instrumento | Idea | Referencia |
|---|---|---|
| Impuesto pigouviano | Impuesto = costo marginal externo en el óptimo | Pigou (1920) |
| Subsidio pigouviano | Para externalidades positivas | |
| Regulación (normas) | Límites de emisión, prohibiciones | |
| Permisos negociables | Tope total + mercado de permisos | Dales (1968), Montgomery (1972) |
| Negociación privada | Si los derechos de propiedad están definidos y los costos de transacción son bajos, se alcanza el óptimo, sin importar a quién se asignen los derechos | **Teorema de Coase** (1960) |

### Aplicación en Colombia
El **impuesto al carbono** fue creado por la Ley 1819 de 2016 sobre los combustibles fósiles, con un mecanismo de no causación para quienes certifiquen ser carbono neutrales mediante compensaciones. Es un ejemplo de instrumento pigouviano.
"""),
    L(8, 3, "8.3 Bienes públicos y recursos comunes", "lectura", r"""
### Clasificación de bienes
| | **Rival** | **No rival** |
|---|---|---|
| **Excluible** | Bienes privados (comida, ropa) | Bienes club (TV por suscripción, vía con peaje sin congestión) |
| **No excluible** | Recursos comunes (pesca, acuíferos) | **Bienes públicos** (defensa, alumbrado, conocimiento básico) |

### Bienes públicos y el problema del polizón (*free rider*)
Como no se puede excluir a quien no paga, cada persona tiene incentivo a no contribuir: el mercado los **subprovee**. Provisión eficiente (condición de Samuelson, 1954):
$$\sum_i BMg_i = CMg$$
Se suman **verticalmente** las disposiciones marginales a pagar.

### Tragedia de los comunes (Hardin, 1968)
Si un recurso es rival y no excluible, cada usuario ignora el costo que impone a los demás y el recurso se **sobreexplota** (sobrepesca, deforestación).

Soluciones: derechos de propiedad, cuotas, impuestos y **gobernanza comunitaria**. Elinor Ostrom (1990, *Governing the Commons*) mostró que muchas comunidades gestionan con éxito recursos comunes con reglas propias; recibió el Nobel en 2009.
"""),
    L(8, 4, "8.4 Información asimétrica", "lectura", r"""
Una parte sabe más que la otra en la transacción.

### Selección adversa (información oculta antes del contrato)
**El mercado de limones** (Akerlof, 1970): en el mercado de carros usados, el vendedor conoce la calidad y el comprador no. El comprador ofrece un precio promedio, los dueños de carros buenos se retiran y solo quedan "limones"; el mercado puede colapsar.

Aparece en seguros (los más riesgosos son los que más quieren asegurarse) y en crédito.

Soluciones:
- **Señalización** (la parte informada actúa): garantías, títulos educativos (Spence, 1973).
- **Filtrado o *screening*** (la parte no informada diseña menús): planes de seguro con distintos deducibles (Rothschild y Stiglitz, 1976).
- Obligatoriedad del aseguramiento, historiales de crédito (centrales de riesgo).

### Riesgo moral (acción oculta después del contrato)
Una vez asegurado, el agente cambia su comportamiento (menos cuidado). Soluciones: deducibles, copagos, monitoreo.

### Problema principal–agente
El principal (accionista, ciudadano) no observa perfectamente el esfuerzo del agente (gerente, funcionario). Se diseñan **contratos de incentivos**: bonos ligados a resultados, opciones sobre acciones, auditorías.

Akerlof, Spence y Stiglitz recibieron el Nobel en 2001 por estos aportes.
"""),
    L(8, 5, "8.5 Fallas del Estado y elección pública", "lectura", r"""
Que el mercado falle **no garantiza** que el Estado lo haga mejor. La **teoría de la elección pública** (Buchanan y Tullock, 1962) aplica el análisis económico a la política.

### Fuentes de fallas del Estado
| Falla | Descripción |
|---|---|
| Problemas de información | El regulador no conoce costos ni preferencias |
| Búsqueda de rentas | Gasto de recursos para obtener privilegios (Tullock, 1967; Krueger, 1974) |
| Captura regulatoria | El regulado termina influyendo en el regulador (Stigler, 1971) |
| Votante mediano | Las decisiones reflejan al votante mediano, no al óptimo social (Downs, 1957) |
| Paradoja de Condorcet / teorema de Arrow | No existe una regla de votación que agregue preferencias cumpliendo todos los criterios razonables (Arrow, 1951) |
| Miopía electoral | Sesgo a políticas de corto plazo |
| Ineficiencia burocrática | Débiles incentivos a reducir costos |

### ¿Mercado o Estado?
La pregunta relevante no es "mercado vs. Estado", sino **qué arreglo institucional produce mejores resultados** en cada caso, comparando las fallas de ambos. Por eso importan la evaluación de impacto, la transparencia y las instituciones independientes (banco central, autoridad de competencia, comités fiscales).
"""),
    L(8, 6, "8.6 Práctica: externalidad e impuesto pigouviano", "practica", r"""
### Enunciado
Demanda inversa $P = 100 - Q$. Costo marginal privado $CMgP = 10 + Q$. Cada unidad genera un daño externo de 20.
1. Equilibrio de mercado.
2. Óptimo social.
3. Pérdida de eficiencia del mercado y el impuesto pigouviano óptimo.

```python
import sympy as sp

Q = sp.symbols("Q", positive=True)
demanda = 100 - Q
CMgP = 10 + Q
CMgE = 20
CMgS = CMgP + CMgE

Q_m = sp.solve(sp.Eq(demanda, CMgP), Q)[0]
Q_s = sp.solve(sp.Eq(demanda, CMgS), Q)[0]
P_m, P_s = demanda.subs(Q, Q_m), demanda.subs(Q, Q_s)

PIE = sp.Rational(1, 2) * CMgE * (Q_m - Q_s)   # triángulo entre CMgS y demanda
print(f"Mercado: Q={Q_m}, P={P_m}")          # 45, 55
print(f"Óptimo social: Q={Q_s}, P={P_s}")    # 35, 65
print("Pérdida de eficiencia:", PIE)         # 100
print("Impuesto pigouviano:", CMgE)          # 20 por unidad
```

**Interpretación:** el mercado produce 10 unidades de más porque los productores no pagan el daño. Un impuesto de 20 por unidad iguala el costo privado al social y lleva la producción al óptimo de 35 unidades; el recaudo (700) puede usarse para compensar a los afectados o reducir otros impuestos más distorsionantes (hipótesis del "doble dividendo").
"""),
    quiz(8, 7, "Quiz Módulo 8", [
        Q("El primer teorema del bienestar dice que:",
          ["Todo equilibrio competitivo es Pareto eficiente (sin fallas de mercado)",
           "Toda asignación eficiente es equitativa", "El Estado siempre mejora el mercado",
           "Los monopolios son eficientes"], 0, ""),
        Q("Con una externalidad negativa, el mercado produce:",
          ["Menos que el óptimo", "Más que el óptimo", "El óptimo", "Cero"], 1, ""),
        Q("El teorema de Coase requiere:",
          ["Impuestos pigouvianos", "Derechos de propiedad definidos y bajos costos de transacción",
           "Un monopolio", "Bienes públicos"], 1, ""),
        Q("Un bien no rival y no excluible es:",
          ["Privado", "Club", "Recurso común", "Bien público"], 3, ""),
        Q("El mercado de 'limones' de Akerlof ilustra:",
          ["Riesgo moral", "Selección adversa", "Externalidades", "Monopolio"], 1, ""),
        Q("Un conductor que maneja con menos cuidado después de asegurar su carro es un caso de:",
          ["Selección adversa", "Riesgo moral", "Señalización", "Tragedia de los comunes"], 1, ""),
        Q("Elinor Ostrom mostró que los recursos comunes:",
          ["Siempre se sobreexplotan", "Pueden gestionarse con reglas comunitarias",
           "Deben privatizarse", "Son bienes públicos"], 1, ""),
    ]),
])

MODULES = [M5, M6, M7, M8]
