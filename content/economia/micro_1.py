"""Microeconomía I: Módulos 1 a 4."""
from ._helpers import lesson as L, quiz, Q, module

# ---------------------------------------------------------------------------
# MÓDULO 1. FUNDAMENTOS DE LA ECONOMÍA
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1: Fundamentos de la Economía", [
    L(1, 1, "1.1 ¿Qué es la economía? Escasez y elección", "lectura", r"""
### Escasez: el problema económico básico

La **economía** estudia cómo las personas, las empresas y la sociedad administran **recursos escasos** para satisfacer **necesidades ilimitadas**. Si los recursos alcanzaran para todo, no habría que elegir y no existiría la economía como disciplina.

Los recursos (factores de producción) se agrupan en cuatro:

| Factor | Ejemplo | Remuneración |
|---|---|---|
| Tierra (recursos naturales) | Suelos del Eje Cafetero, petróleo de los Llanos | Renta |
| Trabajo | Horas de un operario o de un analista de datos | Salario |
| Capital | Maquinaria, edificios, software | Interés |
| Capacidad empresarial | Quien organiza los demás factores y asume el riesgo | Beneficio |

### Las tres preguntas que toda sociedad resuelve
1. **¿Qué** producir y en qué cantidad?
2. **¿Cómo** producirlo (con qué tecnología y combinación de factores)?
3. **¿Para quién** producirlo (cómo se distribuye el resultado)?

### Microeconomía vs. macroeconomía
- **Microeconomía:** decisiones de hogares y empresas y su interacción en mercados específicos (precio del arroz, salario de los ingenieros, estrategia de una aerolínea).
- **Macroeconomía:** la economía como un todo (PIB, inflación, desempleo, tasa de interés, tipo de cambio).

### Economía positiva vs. normativa
- **Positiva** (lo que *es*): "Si sube el salario mínimo, se reduce el empleo formal de baja calificación". Se puede contrastar con datos.
- **Normativa** (lo que *debería ser*): "El salario mínimo debería subir más que la inflación". Depende de juicios de valor.

### Modelos económicos
Un modelo es una simplificación deliberada de la realidad que conserva lo esencial. Se basa en **supuestos** y usa el principio *ceteris paribus* (todo lo demás constante) para aislar el efecto de una variable. Un modelo no se juzga por su realismo sino por su **capacidad de explicar y predecir**.

> **Idea clave:** escasez → elección → costo de oportunidad. Todo lo que sigue en el curso se construye sobre esta cadena.
"""),
    L(1, 2, "1.2 Costo de oportunidad, incentivos y pensamiento marginal", "lectura", r"""
### Costo de oportunidad
Es el valor de la **mejor alternativa a la que se renuncia** al tomar una decisión. No es solo dinero: incluye tiempo y beneficios perdidos.

*Ejemplo:* el costo de estudiar una maestría de tiempo completo no es solo la matrícula; incluye el **salario que se deja de ganar** durante esos dos años.

### Pensamiento marginal
Las personas racionales deciden "en el margen": comparan el **beneficio marginal (BMg)** con el **costo marginal (CMg)** de una unidad adicional.

$$\text{Hacer una unidad más} \iff BMg \geq CMg$$

*Ejemplo:* una aerolínea con un avión a punto de despegar con sillas vacías puede vender el último tiquete muy barato: el costo marginal de un pasajero adicional es casi cero (algo de combustible y un refrigerio).

### Los incentivos importan
Un cambio en costos o beneficios cambia el comportamiento. Un impuesto a las bebidas azucaradas encarece su consumo; un subsidio a la matrícula abarata estudiar. Las políticas mal diseñadas generan **efectos no intencionados** (por ejemplo, un control de precios que provoca escasez).

### Principios básicos de cómo interactúan las personas
1. El intercambio voluntario puede mejorar a todas las partes.
2. Los mercados suelen ser una buena forma de organizar la actividad económica (la "mano invisible" de Adam Smith, 1776).
3. El Estado puede mejorar los resultados del mercado cuando hay **fallas de mercado** (externalidades, poder de mercado, información asimétrica) o para mejorar la equidad.

### Costos hundidos
Un costo que ya se pagó y no se puede recuperar **no debe influir** en decisiones futuras. Seguir viendo una película mala "porque ya pagué la boleta" es un error de razonamiento.
"""),
    L(1, 3, "1.3 Frontera de Posibilidades de Producción (FPP)", "lectura", r"""
### Definición
La **FPP** muestra las combinaciones máximas de dos bienes que una economía puede producir con sus recursos y tecnología dados.

- **Puntos sobre la frontera:** producción **eficiente** (no se desperdician recursos).
- **Puntos dentro:** ineficiencia (desempleo, recursos ociosos).
- **Puntos fuera:** inalcanzables con los recursos actuales.

### Forma cóncava y costo de oportunidad creciente
La pendiente de la FPP es el **costo de oportunidad** de un bien en términos del otro:

$$\text{Costo de oportunidad de } X = \left|\frac{\Delta Y}{\Delta X}\right|$$

La frontera suele ser **cóncava al origen** porque los recursos no son igual de aptos para todo: al especializarse cada vez más en un bien, se usan recursos menos adecuados y el costo de oportunidad **aumenta**.

### Desplazamientos de la FPP (crecimiento económico)
La FPP se desplaza hacia afuera cuando:
- Aumentan los recursos (más población activa, más capital).
- Mejora la tecnología o la productividad.
- Mejora el capital humano (educación, salud).

### Ejemplo numérico

| Punto | Café (miles de t) | Flores (millones de tallos) | Costo de oportunidad de 1.000 t de café |
|---|---|---|---|
| A | 0 | 100 | — |
| B | 10 | 90 | 1 millón de tallos |
| C | 20 | 70 | 2 millones |
| D | 30 | 40 | 3 millones |
| E | 40 | 0 | 4 millones |

El costo de oportunidad crece: la frontera es cóncava.
"""),
    L(1, 4, "1.4 Ventaja absoluta, ventaja comparativa y comercio", "lectura", r"""
### Ventaja absoluta
Un productor tiene **ventaja absoluta** si produce un bien con **menos recursos** (o más producción por hora) que otro.

### Ventaja comparativa (David Ricardo, 1817)
Un productor tiene **ventaja comparativa** si produce un bien con **menor costo de oportunidad**. Es la base de las ganancias del comercio: aunque un país sea más productivo en todo, ambos ganan si cada uno se especializa en lo que tiene menor costo de oportunidad.

### Ejemplo
Producción por trabajador en una hora:

| | Café (kg) | Tela (m) |
|---|---|---|
| Colombia | 10 | 5 |
| Ecuador | 4 | 4 |

Colombia tiene **ventaja absoluta en ambos**. Pero los costos de oportunidad son:

| | C.O. de 1 kg de café | C.O. de 1 m de tela |
|---|---|---|
| Colombia | 0,5 m de tela | 2 kg de café |
| Ecuador | 1 m de tela | 1 kg de café |

- Colombia tiene ventaja comparativa en **café** (0,5 < 1).
- Ecuador tiene ventaja comparativa en **tela** (1 < 2).

Cualquier término de intercambio entre **0,5 y 1 m de tela por kg de café** beneficia a ambos.

### Implicaciones
- El comercio no es un juego de suma cero.
- La especialización amplía las posibilidades de **consumo** más allá de la FPP de cada país.
- El comercio sí genera ganadores y perdedores **dentro** de cada país (trabajadores de sectores que compiten con importaciones), lo que justifica políticas de compensación.
"""),
    L(1, 5, "1.5 Flujo circular y sistemas económicos", "lectura", r"""
### El diagrama de flujo circular
Representa la economía con dos agentes y dos mercados:

- **Hogares:** ofrecen factores de producción y compran bienes y servicios.
- **Empresas:** contratan factores y venden bienes y servicios.
- **Mercado de bienes y servicios:** flujo real (bienes) ↔ flujo monetario (gasto de consumo).
- **Mercado de factores:** flujo real (trabajo, capital) ↔ flujo monetario (salarios, rentas, intereses, beneficios).

En una versión ampliada se agregan el **Estado** (impuestos, transferencias, compras públicas), el **sector financiero** (ahorro e inversión) y el **resto del mundo** (exportaciones e importaciones). Esta versión es la base de la contabilidad nacional que veremos en el Módulo 9.

### Sistemas económicos
| Sistema | ¿Quién decide qué, cómo y para quién? | Riesgo principal |
|---|---|---|
| Economía de mercado | Precios y decisiones descentralizadas | Fallas de mercado, desigualdad |
| Economía planificada | Autoridad central | Falta de información e incentivos, escasez |
| Economía mixta | Mercado + regulación e intervención del Estado | Fallas del Estado |

Casi todas las economías actuales, incluida la colombiana, son **mixtas**. La Constitución de 1991 establece la libre competencia económica como un derecho, con la dirección general de la economía a cargo del Estado.

### Los precios como señales
En un mercado, el precio transmite información sobre escasez relativa: si sube el precio del cobre, las empresas buscan sustitutos y los productores tienen incentivo a producir más, sin que nadie lo ordene (Hayek, 1945, *The Use of Knowledge in Society*).
"""),
    L(1, 6, "1.6 Práctica: ventaja comparativa con Python", "practica", r"""
### Enunciado
Con la tabla de la lección 1.4, calcula los costos de oportunidad y determina en qué debe especializarse cada país. Luego verifica las ganancias del comercio si cada país dedica 100 horas y se intercambia a 0,75 m de tela por kg de café.

```python
import pandas as pd

prod = pd.DataFrame(
    {"cafe": [10, 4], "tela": [5, 4]},
    index=["Colombia", "Ecuador"],
)

prod["co_cafe"] = prod["tela"] / prod["cafe"]   # metros de tela por kg de café
prod["co_tela"] = prod["cafe"] / prod["tela"]   # kg de café por metro de tela
print(prod)

# Especialización según el menor costo de oportunidad
esp_cafe = prod["co_cafe"].idxmin()
esp_tela = prod["co_tela"].idxmin()
print(f"Café -> {esp_cafe} | Tela -> {esp_tela}")

# Sin comercio: cada país reparte 50 h y 50 h
autarquia = prod[["cafe", "tela"]] * 50
print("Autarquía:\n", autarquia)

# Con especialización: Ecuador 100 h en tela; Colombia 80 h café y 20 h tela
col = {"cafe": 10 * 80, "tela": 5 * 20}     # 800 kg, 100 m
ecu = {"cafe": 0, "tela": 4 * 100}          # 0 kg, 400 m
print("Mundo:", col["cafe"] + ecu["cafe"], "kg café,", col["tela"] + ecu["tela"], "m tela")

# Comercio: Colombia entrega 250 kg de café a 0,75 m por kg
precio, kg = 0.75, 250
col_c = {"cafe": col["cafe"] - kg, "tela": col["tela"] + kg * precio}
ecu_c = {"cafe": ecu["cafe"] + kg, "tela": ecu["tela"] - kg * precio}
print("Colombia con comercio:", col_c)
print("Ecuador con comercio:", ecu_c)
```

**Resultado esperado**
- Colombia: C.O. del café = 0,5 m; Ecuador: 1 m → Colombia se especializa en café.
- Ecuador: C.O. de la tela = 1 kg; Colombia: 2 kg → Ecuador se especializa en tela.
- En autarquía el mundo produce 700 kg de café y 450 m de tela. Con especialización produce 800 kg y 500 m: **más de ambos bienes**.
- Tras el intercambio, Colombia consume 550 kg y 287,5 m (antes 500 y 250) y Ecuador 250 kg y 212,5 m (antes 200 y 200). **Ambos ganan en los dos bienes.**

**Reto:** grafica las dos FPP lineales con `matplotlib` y ubica los puntos de consumo con y sin comercio.
"""),
    quiz(1, 7, "Quiz Módulo 1", [
        Q("El costo de oportunidad de una decisión es:",
          ["El dinero que se paga por ella", "El valor de la mejor alternativa sacrificada",
           "La suma de todas las alternativas", "El costo hundido"], 1,
          "Es la mejor alternativa a la que se renuncia, no la suma de todas."),
        Q("¿Cuál enunciado es normativo?",
          ["La inflación de 2023 fue mayor que la de 2021",
           "Un aumento del precio reduce la cantidad demandada",
           "El Estado debería subsidiar el transporte público",
           "El desempleo aumentó durante la pandemia"], 2,
          "Contiene un juicio de valor ('debería')."),
        Q("Un punto dentro de la FPP indica:",
          ["Producción inalcanzable", "Uso ineficiente de recursos",
           "Crecimiento económico", "Ventaja comparativa"], 1, ""),
        Q("La FPP es cóncava porque:",
          ["Los recursos son ilimitados", "El costo de oportunidad es constante",
           "Los recursos no son igual de aptos para producir todos los bienes",
           "Hay rendimientos crecientes"], 2, "Por eso el costo de oportunidad crece."),
        Q("Si un país es más productivo que otro en todos los bienes:",
          ["No le conviene comerciar", "Tiene ventaja comparativa en todos",
           "Aún puede ganar especializándose en su ventaja comparativa",
           "El otro país no gana con el comercio"], 2,
          "La ventaja comparativa depende de costos de oportunidad, no de productividad absoluta."),
        Q("Una decisión racional en el margen se toma cuando:",
          ["El beneficio total es máximo", "BMg ≥ CMg de la unidad adicional",
           "El costo total es mínimo", "El costo hundido es alto"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2. OFERTA, DEMANDA Y EQUILIBRIO
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2: Oferta, Demanda y Equilibrio de Mercado", [
    L(2, 1, "2.1 La demanda", "lectura", r"""
### Ley de la demanda
*Ceteris paribus*, cuando el precio de un bien sube, la **cantidad demandada** baja. Se explica por el **efecto sustitución** (el bien se vuelve relativamente más caro) y el **efecto ingreso** (el poder adquisitivo cae).

Una demanda lineal típica: $Q^d = a - bP$, con $b > 0$.

### Movimiento a lo largo vs. desplazamiento de la curva
- Cambia el **precio del propio bien** → movimiento **a lo largo** de la curva (cambia la *cantidad demandada*).
- Cambia cualquier **otro determinante** → la curva se **desplaza** (cambia la *demanda*).

### Determinantes de la demanda
| Determinante | Efecto |
|---|---|
| Ingreso | Bien **normal**: ↑ingreso → ↑demanda. Bien **inferior**: ↑ingreso → ↓demanda |
| Precio de bienes **sustitutos** | ↑precio del sustituto → ↑demanda (café ↔ té) |
| Precio de bienes **complementarios** | ↑precio del complemento → ↓demanda (carros ↔ gasolina) |
| Gustos y preferencias | Modas, publicidad, información |
| Expectativas | Si se espera que el precio suba, la demanda presente aumenta |
| Número de compradores | Más compradores → más demanda de mercado |

### Demanda de mercado
Es la **suma horizontal** de las demandas individuales: a cada precio se suman las cantidades demandadas por todos los consumidores.
"""),
    L(2, 2, "2.2 La oferta", "lectura", r"""
### Ley de la oferta
*Ceteris paribus*, cuando el precio sube, la **cantidad ofrecida** aumenta: producir más se vuelve más rentable y se cubren costos marginales más altos.

Oferta lineal típica: $Q^s = c + dP$, con $d > 0$.

### Determinantes de la oferta (desplazan la curva)
| Determinante | Efecto sobre la oferta |
|---|---|
| Precio de los insumos | ↑costo de insumos → ↓oferta |
| Tecnología | Mejor tecnología → ↑oferta |
| Expectativas | Si se espera un precio futuro mayor, se puede reducir la oferta hoy |
| Número de vendedores | Más vendedores → ↑oferta |
| Impuestos y subsidios a la producción | Impuesto → ↓oferta; subsidio → ↑oferta |
| Clima y choques naturales | Clave en agricultura (El Niño reduce la oferta de alimentos) |

### Oferta de mercado
Suma horizontal de las ofertas individuales de las empresas.

> Recordar: un cambio en el precio del propio bien **no desplaza** la oferta; mueve a lo largo de ella.
"""),
    L(2, 3, "2.3 Equilibrio de mercado y estática comparativa", "lectura", r"""
### Equilibrio
Ocurre donde $Q^d = Q^s$. El precio de equilibrio $P^*$ "vacía" el mercado.

- Si $P > P^*$: **exceso de oferta** (excedente) → el precio tiende a bajar.
- Si $P < P^*$: **exceso de demanda** (escasez) → el precio tiende a subir.

### Ejemplo
$Q^d = 100 - 2P$ y $Q^s = -20 + 4P$

$$100 - 2P = -20 + 4P \Rightarrow 6P = 120 \Rightarrow P^* = 20,\; Q^* = 60$$

### Estática comparativa: tres pasos
1. ¿El evento afecta la oferta, la demanda o ambas?
2. ¿En qué dirección se desplaza la curva?
3. Comparar el nuevo equilibrio con el anterior.

| Evento | P* | Q* |
|---|---|---|
| ↑ Demanda | ↑ | ↑ |
| ↓ Demanda | ↓ | ↓ |
| ↑ Oferta | ↓ | ↑ |
| ↓ Oferta | ↑ | ↓ |
| ↑D y ↑O | Ambiguo | ↑ |
| ↑D y ↓O | ↑ | Ambiguo |

*Ejemplo:* una helada en Brasil reduce la oferta mundial de café → sube el precio internacional y cae la cantidad transada; los caficultores colombianos se benefician vía precio.
"""),
    L(2, 4, "2.4 Excedente del consumidor, del productor y eficiencia", "lectura", r"""
### Excedente del consumidor (EC)
Diferencia entre lo que el consumidor **está dispuesto a pagar** y lo que **efectivamente paga**. Gráficamente: el área bajo la curva de demanda y sobre el precio.

### Excedente del productor (EP)
Diferencia entre lo que el productor **recibe** y su **costo** (precio mínimo al que vendería). Área sobre la curva de oferta y bajo el precio.

### Excedente total
$$ET = EC + EP$$

En un mercado competitivo sin fallas, el equilibrio **maximiza el excedente total**: es **eficiente** (primer teorema del bienestar, Módulo 8).

### Ejemplo (con las curvas de 2.3)
- Precio máximo de la demanda (cuando $Q^d=0$): $P=50$.
- Precio mínimo de la oferta (cuando $Q^s=0$): $P=5$.

$$EC = \tfrac{1}{2}(50-20)(60) = 900 \qquad EP = \tfrac{1}{2}(20-5)(60) = 450 \qquad ET = 1.350$$

### Eficiencia vs. equidad
La eficiencia se refiere al **tamaño del pastel**; la equidad, a **cómo se reparte**. Un resultado puede ser eficiente y muy desigual.
"""),
    L(2, 5, "2.5 Intervención del Estado: controles de precios, impuestos y subsidios", "lectura", r"""
### Precio máximo (techo)
Solo es efectivo si está **por debajo** del equilibrio. Genera **escasez**, filas, mercados negros y caída de la calidad. Ej.: control de arriendos.

### Precio mínimo (piso)
Efectivo si está **por encima** del equilibrio. Genera **excedentes**. Ej.: precios de sustentación agrícola; el salario mínimo puede actuar como piso en el mercado laboral.

### Impuestos
Un impuesto por unidad $t$ crea una **cuña** entre el precio que paga el comprador ($P_c$) y el que recibe el vendedor ($P_v$):
$$P_c - P_v = t$$

- Da igual sobre quién recae **legalmente** el impuesto: la **incidencia económica** depende de las elasticidades.
- La carga recae más sobre el lado **más inelástico** del mercado:

$$\text{Proporción pagada por compradores} = \frac{\varepsilon_s}{\varepsilon_s + |\varepsilon_d|}$$

### Pérdida irrecuperable de eficiencia (PIE)
El impuesto reduce la cantidad transada; se pierden transacciones que generaban valor. Aproximación:
$$PIE \approx \tfrac{1}{2}\, t\, \Delta Q$$

La PIE crece con el **cuadrado** del impuesto: duplicar la tasa cuadruplica aproximadamente la pérdida (Harberger, 1964).

### Subsidios
Son un impuesto negativo: bajan $P_c$, suben $P_v$, aumentan la cantidad y también generan PIE, porque se producen unidades cuyo costo supera la valoración de los compradores. Ej.: el Fondo de Estabilización de Precios de los Combustibles (FEPC) en Colombia.
"""),
    L(2, 6, "2.6 Práctica: equilibrio, impuesto y control de precios", "practica", r"""
### Enunciado
$Q^d = 100 - 2P$, $Q^s = -20 + 4P$.
1. Calcula el equilibrio, el EC y el EP.
2. Se cobra un impuesto de 6 por unidad a los vendedores. Calcula $P_c$, $P_v$, $Q$, el recaudo, la incidencia y la PIE.
3. Se impone un precio máximo de 15. ¿Qué ocurre?

```python
import sympy as sp

P = sp.symbols("P")
Qd = 100 - 2*P
Qs = -20 + 4*P

# 1) Equilibrio
P_eq = sp.solve(sp.Eq(Qd, Qs), P)[0]
Q_eq = Qd.subs(P, P_eq)
EC = sp.Rational(1, 2) * (50 - P_eq) * Q_eq
EP = sp.Rational(1, 2) * (P_eq - 5) * Q_eq
print(P_eq, Q_eq, EC, EP)            # 20, 60, 900, 450

# 2) Impuesto t = 6 a los vendedores: reciben Pc - t
t = 6
Qs_t = -20 + 4*(P - t)
Pc = sp.solve(sp.Eq(Qd, Qs_t), P)[0]
Pv = Pc - t
Q_t = Qd.subs(P, Pc)
recaudo = t * Q_t
PIE = sp.Rational(1, 2) * t * (Q_eq - Q_t)
print(Pc, Pv, Q_t, recaudo, PIE)     # 24, 18, 52, 312, 24
print("Carga compradores:", (Pc - P_eq) / t)   # 2/3

# 3) Precio máximo = 15
print("Qd:", Qd.subs(P, 15), "Qs:", Qs.subs(P, 15))   # 70 vs 40 -> escasez de 30
```

**Interpretación**
- Los compradores asumen 2/3 del impuesto porque la oferta (pendiente 4) responde más que la demanda (pendiente 2): el lado menos elástico paga más.
- La PIE es 24: excedente que se pierde y que nadie recauda.
- El techo de 15 genera una escasez de 30 unidades.
"""),
    quiz(2, 7, "Quiz Módulo 2", [
        Q("Si sube el ingreso y la demanda de un bien cae, el bien es:",
          ["Normal", "Inferior", "Sustituto", "Complementario"], 1, ""),
        Q("Un aumento del precio de la gasolina, sobre la demanda de carros (complementos):",
          ["La desplaza a la derecha", "La desplaza a la izquierda",
           "Mueve a lo largo de la curva", "No tiene efecto"], 1, ""),
        Q("Si la oferta aumenta y la demanda aumenta al mismo tiempo:",
          ["P sube y Q es ambigua", "P es ambiguo y Q sube", "Ambos suben", "Ambos bajan"], 1, ""),
        Q("Un precio máximo por debajo del equilibrio genera:",
          ["Excedente", "Escasez", "Ningún efecto", "Más cantidad transada"], 1, ""),
        Q("La carga de un impuesto recae más sobre:",
          ["Quien lo paga legalmente", "El lado más elástico",
           "El lado más inelástico", "Siempre se reparte por mitades"], 2, ""),
        Q("Si se duplica un impuesto, la pérdida irrecuperable aproximadamente:",
          ["Se duplica", "Se cuadruplica", "No cambia", "Se reduce a la mitad"], 1,
          "La PIE es proporcional al cuadrado del impuesto."),
        Q("El excedente del consumidor es:",
          ["Lo que paga el consumidor", "Disposición a pagar menos precio pagado",
           "Precio menos costo", "El recaudo del impuesto"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3. ELASTICIDADES
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3: Elasticidades y sus Aplicaciones", [
    L(3, 1, "3.1 Elasticidad precio de la demanda", "lectura", r"""
### Definición
Mide la sensibilidad de la cantidad demandada ante cambios en el precio:
$$\varepsilon_d = \frac{\%\Delta Q^d}{\%\Delta P}$$

### Método del punto medio (arco)
Evita que el resultado dependa de la dirección del cambio:
$$\varepsilon_d = \frac{(Q_2-Q_1)/\bar Q}{(P_2-P_1)/\bar P}, \qquad \bar Q = \tfrac{Q_1+Q_2}{2},\; \bar P = \tfrac{P_1+P_2}{2}$$

### Elasticidad puntual
$$\varepsilon_d = \frac{dQ}{dP}\cdot\frac{P}{Q}$$
En una demanda lineal la pendiente es constante pero la **elasticidad cambia** a lo largo de la curva: es elástica en la parte alta (precios altos) e inelástica en la parte baja.

### Clasificación (en valor absoluto)
| $|\varepsilon_d|$ | Tipo |
|---|---|
| > 1 | Elástica |
| = 1 | Unitaria |
| < 1 | Inelástica |
| 0 | Perfectamente inelástica (vertical) |
| ∞ | Perfectamente elástica (horizontal) |

### Determinantes
1. **Disponibilidad de sustitutos** (más sustitutos → más elástica).
2. **Necesidad vs. lujo** (necesidades → inelásticas).
3. **Definición del mercado** (“alimentos” es inelástico; “arepas de marca X”, elástico).
4. **Horizonte temporal** (más elástica en el largo plazo).
5. **Peso en el presupuesto** (mayor peso → más elástica).
"""),
    L(3, 2, "3.2 Elasticidad e ingreso total", "lectura", r"""
### Ingreso total (IT)
$$IT = P \times Q$$

| Demanda | Si P sube | Si P baja |
|---|---|---|
| Elástica ($|\varepsilon|>1$) | IT cae | IT sube |
| Unitaria | IT constante | IT constante |
| Inelástica ($|\varepsilon|<1$) | IT sube | IT cae |

### Ingreso marginal y elasticidad
$$IMg = P\left(1 - \frac{1}{|\varepsilon_d|}\right)$$
- Si la demanda es elástica, $IMg > 0$.
- Si es inelástica, $IMg < 0$: una empresa con poder de mercado **nunca** produce en el tramo inelástico (Módulo 6).

### Aplicación: la paradoja de la buena cosecha
Una cosecha abundante desplaza la oferta a la derecha. Como la demanda de alimentos es inelástica, el precio cae proporcionalmente más de lo que sube la cantidad, y **el ingreso de los agricultores cae**. Esto explica muchas políticas de sostenimiento de precios agrícolas.
"""),
    L(3, 3, "3.3 Elasticidad ingreso, cruzada y de la oferta", "lectura", r"""
### Elasticidad ingreso
$$\varepsilon_I = \frac{\%\Delta Q^d}{\%\Delta I}$$
- $\varepsilon_I > 1$: bien de lujo.
- $0 < \varepsilon_I < 1$: bien normal necesario.
- $\varepsilon_I < 0$: bien inferior.

La **ley de Engel** (1857): a medida que aumenta el ingreso, la proporción del gasto destinada a alimentos disminuye.

### Elasticidad cruzada
$$\varepsilon_{xy} = \frac{\%\Delta Q_x}{\%\Delta P_y}$$
- $> 0$: sustitutos.
- $< 0$: complementarios.
- $= 0$: independientes.

Las autoridades de competencia (en Colombia, la **Superintendencia de Industria y Comercio**) usan elasticidades cruzadas para definir el **mercado relevante** en fusiones.

### Elasticidad precio de la oferta
$$\varepsilon_s = \frac{\%\Delta Q^s}{\%\Delta P}$$
Depende de la **flexibilidad de producción** y del **horizonte temporal**: en el corto plazo, la oferta de café es muy inelástica (un cafeto tarda años en producir); en el largo plazo es más elástica.
"""),
    L(3, 4, "3.4 Aplicaciones de política", "lectura", r"""
### 1. ¿A quién gravar?
Los impuestos recaudan más y distorsionan menos en mercados **inelásticos** (regla de Ramsey, 1927): la cantidad cae poco y la PIE es pequeña. El costo es la equidad: muchos bienes inelásticos son necesidades que pesan más en los hogares pobres.

### 2. Impuestos saludables
Colombia aplicó desde 2023 (Ley 2277 de 2022) impuestos a bebidas azucaradas y ultraprocesados. Si la demanda es **inelástica**, el impuesto recauda pero cambia poco el consumo; si es **elástica**, cambia más el consumo pero recauda menos. El objetivo de política define qué elasticidad es "buena".

### 3. Política antidrogas
La demanda de drogas adictivas es inelástica. Una política de **reducción de oferta** (interdicción) sube el precio, cae poco la cantidad y **aumenta el ingreso** de los traficantes. Una política de **reducción de demanda** (prevención, tratamiento) baja precio y cantidad. Es un argumento clásico en la literatura (Becker, Murphy y Grossman, 2006).

### 4. Fijación de precios
Una empresa que enfrenta demanda elástica gana ingresos **bajando** el precio (promociones); con demanda inelástica, **subiéndolo**. Transmilenio, aerolíneas y plataformas digitales estiman elasticidades para fijar tarifas.
"""),
    L(3, 5, "3.5 Práctica: cálculo de elasticidades", "practica", r"""
### Enunciado
1. El precio del pasaje sube de 10 a 12 y los viajes diarios caen de 100 a 80 (miles). Calcula la elasticidad arco y el cambio en el ingreso total.
2. Para $Q^d = 100 - 2P$, calcula la elasticidad puntual en $P=20$ y el precio donde la demanda es unitaria.
3. El ingreso sube 10% y la demanda de carne sube 6%; la de transporte informal cae 3%. Clasifica los bienes.

```python
def elasticidad_arco(q1, q2, p1, p2):
    dq = (q2 - q1) / ((q1 + q2) / 2)
    dp = (p2 - p1) / ((p1 + p2) / 2)
    return dq / dp

e = elasticidad_arco(100, 80, 10, 12)
print(round(e, 3))                       # -1.222 -> elástica
print("IT:", 10*100, "->", 12*80)        # 1000 -> 960, cae

# Elasticidad puntual en demanda lineal Q = 100 - 2P
def e_puntual(P, a=100, b=2):
    Q = a - b*P
    return -b * P / Q

print(round(e_puntual(20), 3))           # -0.667 -> inelástica
# Unitaria: b*P/(a-b*P) = 1  ->  P = a/(2b) = 25
print("P unitaria:", 100 / (2*2))

print("Carne:", 6/10, "-> normal necesario")
print("Transporte informal:", -3/10, "-> inferior")
```

**Conclusión:** en $P=20$ la demanda es inelástica, así que a la empresa le convendría subir el precio hasta 25, el punto de elasticidad unitaria donde el IT es máximo.
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("Si el precio baja 10% y la cantidad demandada sube 25%, la demanda es:",
          ["Inelástica", "Unitaria", "Elástica", "Perfectamente inelástica"], 2, "|ε| = 2,5."),
        Q("Con demanda inelástica, una subida de precio hace que el ingreso total:",
          ["Suba", "Baje", "No cambie", "Sea negativo"], 0, ""),
        Q("Una elasticidad cruzada negativa indica bienes:",
          ["Sustitutos", "Complementarios", "Inferiores", "De lujo"], 1, ""),
        Q("En una demanda lineal, la elasticidad:",
          ["Es constante", "Es mayor en la parte alta de la curva",
           "Es mayor en la parte baja", "Siempre es 1"], 1, ""),
        Q("Una elasticidad ingreso de 1,8 indica un bien:",
          ["Inferior", "Necesario", "De lujo", "Giffen"], 2, ""),
        Q("La oferta tiende a ser más elástica:",
          ["En el corto plazo", "En el largo plazo", "Cuando no hay sustitutos", "Nunca cambia"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4. TEORÍA DEL CONSUMIDOR
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4: Teoría del Consumidor", [
    L(4, 1, "4.1 Preferencias y utilidad", "lectura", r"""
### Supuestos sobre las preferencias
1. **Completitud:** el consumidor puede comparar cualquier par de canastas.
2. **Transitividad:** si $A \succeq B$ y $B \succeq C$, entonces $A \succeq C$.
3. **Monotonicidad (no saciedad):** más es preferido a menos.
4. **Convexidad:** se prefieren canastas balanceadas a extremas.

### Función de utilidad
Asigna un número a cada canasta de modo que canastas preferidas tengan mayor número. La utilidad es **ordinal**: importa el orden, no la magnitud. Cualquier transformación monótona creciente representa las mismas preferencias.

### Utilidad marginal
$$UMg_x = \frac{\partial U}{\partial x}$$
Ley de la **utilidad marginal decreciente**: cada unidad adicional aporta menos satisfacción que la anterior.

### Formas funcionales clásicas
| Preferencias | Función | Ejemplo |
|---|---|---|
| Cobb-Douglas | $U = x^a y^{1-a}$ | Bienes "normales" |
| Sustitutos perfectos | $U = ax + by$ | Dos marcas de agua |
| Complementos perfectos | $U = \min(ax, by)$ | Zapato izquierdo y derecho |
| Cuasilineales | $U = v(x) + y$ | Bienes con poco efecto ingreso |
"""),
    L(4, 2, "4.2 La restricción presupuestaria", "lectura", r"""
### Ecuación
$$P_x\, x + P_y\, y \leq M$$

- Intercepto en $x$: $M/P_x$; intercepto en $y$: $M/P_y$.
- **Pendiente:** $-P_x/P_y$ = precio relativo = costo de oportunidad de $x$ en términos de $y$.

### Cambios en la restricción
| Cambio | Efecto |
|---|---|
| ↑ $M$ | Desplazamiento paralelo hacia afuera |
| ↓ $P_x$ | Rotación hacia afuera sobre el eje $x$ |
| Todos los precios y $M$ se multiplican por $k$ | No cambia nada (ausencia de ilusión monetaria) |

### Casos de política
- **Subsidio en especie vs. en dinero:** una transferencia en efectivo deja al hogar al menos igual de bien que un subsidio en especie del mismo valor, porque no restringe la elección. Este argumento es la base de programas como Renta Ciudadana o Familias en Acción.
- **Cupos y racionamiento:** recortan el conjunto factible.
"""),
    L(4, 3, "4.3 Curvas de indiferencia y tasa marginal de sustitución", "lectura", r"""
### Curva de indiferencia
Conjunto de canastas que dan la **misma utilidad**. Propiedades (con los supuestos de 4.1):
- Pendiente negativa.
- Las más alejadas del origen representan mayor utilidad.
- No se cruzan.
- Son convexas.

### Tasa marginal de sustitución (TMS)
Cuántas unidades de $y$ está dispuesto a ceder el consumidor por una unidad más de $x$, manteniendo la utilidad:
$$TMS_{xy} = -\frac{dy}{dx}\bigg|_{U=\bar U} = \frac{UMg_x}{UMg_y}$$

La TMS **decrece** a lo largo de la curva (convexidad): cuanto más $x$ se tiene, menos $y$ se está dispuesto a sacrificar por otra unidad de $x$.

*Cobb-Douglas* $U = x^a y^{1-a}$:
$$TMS = \frac{a}{1-a}\cdot\frac{y}{x}$$
"""),
    L(4, 4, "4.4 La elección óptima del consumidor", "lectura", r"""
### Condición de tangencia
El óptimo interior está donde la curva de indiferencia más alta toca la restricción presupuestaria:
$$TMS_{xy} = \frac{P_x}{P_y} \iff \frac{UMg_x}{P_x} = \frac{UMg_y}{P_y}$$
La última unidad de dinero gastada en cada bien debe aportar la **misma utilidad marginal**.

### Solución por Lagrange
$$\mathcal{L} = U(x,y) + \lambda (M - P_x x - P_y y)$$
$\lambda$ es la **utilidad marginal del ingreso**.

### Demandas Cobb-Douglas
Con $U = x^a y^{1-a}$:
$$x^* = \frac{aM}{P_x}, \qquad y^* = \frac{(1-a)M}{P_y}$$
El consumidor gasta una **proporción fija** $a$ de su ingreso en $x$.

### Soluciones de esquina
Con sustitutos perfectos, el consumidor compra solo el bien con mayor $UMg/P$. Con complementos perfectos compra en proporciones fijas: $ax = by$.

### De la elección óptima a la curva de demanda
Variando $P_x$ y uniendo los óptimos se obtiene la **curva precio-consumo** y, de allí, la **curva de demanda individual**. Variando $M$ se obtiene la **curva ingreso-consumo** y la **curva de Engel**.
"""),
    L(4, 5, "4.5 Efecto sustitución, efecto ingreso y tipos de bienes", "lectura", r"""
### Descomposición del cambio en la demanda
Cuando cambia $P_x$, el efecto total se divide en:
1. **Efecto sustitución (ES):** cambio por el nuevo precio relativo, manteniendo constante el poder adquisitivo. **Siempre** va en dirección opuesta al precio.
2. **Efecto ingreso (EI):** cambio por la variación del poder adquisitivo.

**Slutsky (1915):** se compensa el ingreso para que la canasta original siga siendo alcanzable: $\Delta M = x_0 \Delta P_x$.
**Hicks (1939):** se compensa para mantener la **utilidad** original.

### Ecuación de Slutsky
$$\frac{\partial x}{\partial P_x} = \underbrace{\frac{\partial x^h}{\partial P_x}}_{ES\,<\,0} - \underbrace{x\frac{\partial x}{\partial M}}_{EI}$$

### Tipos de bienes
| Bien | EI ante ↓P | Efecto total |
|---|---|---|
| Normal | Refuerza el ES | Q sube |
| Inferior (no Giffen) | Opuesto, más débil que el ES | Q sube |
| **Giffen** | Opuesto y más fuerte que el ES | Q baja (demanda con pendiente positiva) |

Los bienes Giffen son raros. Jensen y Miller (2008, *American Economic Review*) documentaron evidencia de comportamiento Giffen en el arroz para hogares muy pobres en China.
"""),
    L(4, 6, "4.6 Economía del comportamiento", "lectura", r"""
La teoría estándar supone racionalidad plena. La **economía del comportamiento** incorpora hallazgos de la psicología sobre cómo deciden las personas en realidad.

| Concepto | Idea | Referencia |
|---|---|---|
| Racionalidad limitada | Se decide con información y capacidad de cálculo limitadas; se busca lo "satisfactorio" | Simon (1955) |
| Teoría prospectiva | Se evalúan ganancias y pérdidas respecto a un **punto de referencia**; las pérdidas pesan más (≈2 veces) | Kahneman y Tversky (1979) |
| Efecto dotación | Se valora más lo que ya se posee | Thaler (1980) |
| Sesgo del presente | Descuento hiperbólico: se sobrevalora el presente | Laibson (1997) |
| Contabilidad mental | El dinero no se trata como fungible | Thaler (1985) |
| Anclaje | La primera cifra observada condiciona el juicio | Tversky y Kahneman (1974) |

### Nudges (empujones)
Cambios en la **arquitectura de decisión** que orientan el comportamiento sin prohibir opciones ni cambiar incentivos económicos de forma significativa (Thaler y Sunstein, 2008): afiliación automática al ahorro pensional, recordatorios por SMS de pagos, etiquetado frontal de alimentos.

Kahneman (2002), Thaler (2017) y Simon (1978) recibieron el Premio Nobel de Economía por estos aportes.
"""),
    L(4, 7, "4.7 Práctica: óptimo del consumidor y descomposición de Slutsky", "practica", r"""
### Enunciado
$U = x^{0.5} y^{0.5}$, $M = 100$, $P_x = 2$, $P_y = 5$.
1. Encuentra la canasta óptima.
2. $P_x$ sube a 4. Encuentra la nueva canasta.
3. Descompón el cambio en efecto sustitución y efecto ingreso (Slutsky).

```python
a = 0.5
M, Px, Py = 100, 2, 5

def demanda_x(M, Px, a=0.5):
    return a * M / Px

x0 = demanda_x(M, Px)            # 25
y0 = (1 - a) * M / Py            # 10
print("Óptimo inicial:", x0, y0)

Px1 = 4
x1 = demanda_x(M, Px1)           # 12.5
print("Nuevo óptimo x:", x1)

# Slutsky: ingreso compensado para comprar la canasta original
M_comp = M + (Px1 - Px) * x0     # 150
x_comp = demanda_x(M_comp, Px1)  # 18.75

ES = x_comp - x0                 # -6.25
EI = x1 - x_comp                 # -6.25
print(f"ES = {ES}, EI = {EI}, Total = {ES + EI}")
```

**Interpretación:** el consumo de $x$ cae de 25 a 12,5. La mitad de la caída se explica porque $x$ se volvió relativamente más caro (ES) y la otra mitad porque el consumidor es más pobre en términos reales (EI). Como el EI va en la misma dirección que el ES, $x$ es un bien **normal**.

**Reto:** grafica la restricción presupuestaria y las curvas de indiferencia inicial y final con `matplotlib`.
"""),
    quiz(4, 8, "Quiz Módulo 4", [
        Q("La pendiente de la restricción presupuestaria es:",
          ["M/Px", "-Px/Py", "-Py/Px", "UMgx/UMgy"], 1, ""),
        Q("En el óptimo interior del consumidor se cumple:",
          ["UMgx = UMgy", "TMS = Px/Py", "x = y", "Px = Py"], 1, ""),
        Q("Con U = x^0,3 y^0,7 y M = 200, Px = 3, el consumidor compra de x:",
          ["20 unidades", "60 unidades", "46,7 unidades", "14 unidades"], 0, "x = 0,3·200/3 = 20."),
        Q("El efecto sustitución ante un aumento del precio:",
          ["Siempre reduce la cantidad demandada", "Siempre la aumenta",
           "Depende de si el bien es normal", "Es nulo en Cobb-Douglas"], 0, ""),
        Q("Un bien Giffen es:",
          ["Un bien normal con demanda elástica",
           "Un bien inferior cuyo efecto ingreso supera al efecto sustitución",
           "Un bien de lujo", "Un complemento perfecto"], 1, ""),
        Q("La aversión a la pérdida pertenece a:",
          ["La teoría prospectiva de Kahneman y Tversky", "El modelo de Solow",
           "La ley de Engel", "El teorema de Coase"], 0, ""),
    ]),
])

MODULES = [M1, M2, M3, M4]
