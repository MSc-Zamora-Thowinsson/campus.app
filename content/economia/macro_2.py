"""Macroeconomía II: Módulos 13 a 16."""
from ._helpers import lesson as L, quiz, Q, module

# ---------------------------------------------------------------------------
# MÓDULO 13. FLUCTUACIONES DE CORTO PLAZO
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13: Fluctuaciones Económicas (Keynes, IS-LM y Demanda-Oferta Agregada)", [
    L(13, 1, "13.1 El ciclo económico", "lectura", r"""
### Fases
Expansión → pico → contracción (recesión) → valle → recuperación.

Una regla práctica define **recesión técnica** como dos trimestres consecutivos de caída del PIB real; los comités de fechado de ciclos (como el NBER en EE. UU.) usan criterios más amplios.

### Hechos estilizados
1. Las fluctuaciones son **irregulares** e impredecibles.
2. Las variables macro se mueven juntas (**comovimiento**): producción, empleo, inversión.
3. La **inversión** y el consumo de durables son mucho más volátiles que el consumo total.
4. El desempleo sube cuando el producto cae (ley de Okun).

### Brecha del producto
$$\text{Brecha} = \frac{Y - Y^p}{Y^p}$$
- $Y^p$: **producto potencial**, el que se alcanza con los factores en uso normal sin presiones inflacionarias.
- Brecha positiva → presiones inflacionarias; negativa → capacidad ociosa.

El potencial no se observa: se estima con filtros estadísticos (Hodrick-Prescott, 1997) o funciones de producción. El Banco de la República publica sus estimaciones en el Informe de Política Monetaria.

### ¿Por qué el dinero importa en el corto plazo?
Por **rigideces** de precios y salarios (contratos, costos de menú, información imperfecta). Con precios rígidos, los cambios en la demanda afectan la producción y el empleo, no solo los precios.
"""),
    L(13, 2, "13.2 La cruz keynesiana y el multiplicador", "lectura", r"""
### Gasto planeado
$$E = C(Y - T) + \bar I + \bar G, \qquad C = C_0 + c\,(Y - T)$$
$c$ = **propensión marginal a consumir** ($0 < c < 1$).

### Equilibrio
$Y = E$:
$$Y^* = \frac{1}{1-c}\left(C_0 - cT + \bar I + \bar G\right)$$

### Multiplicadores
| Multiplicador | Fórmula | Con $c = 0{,}8$ |
|---|---|---|
| Del gasto | $\dfrac{1}{1-c}$ | 5 |
| De los impuestos | $\dfrac{-c}{1-c}$ | −4 |
| Presupuesto equilibrado ($\Delta G = \Delta T$) | 1 | 1 |

### Intuición
Un aumento del gasto genera ingreso, que genera más consumo, que genera más ingreso:
$$\Delta Y = \Delta G\,(1 + c + c^2 + c^3 + \cdots) = \frac{\Delta G}{1-c}$$

### Limitaciones
- En una economía abierta, parte del gasto se va en importaciones: el multiplicador es menor.
- Los impuestos proporcionales al ingreso también lo reducen.
- Supone precios fijos y tasa de interés constante. Si la tasa sube, aparece el **desplazamiento** (IS-LM).
- La evidencia empírica muestra multiplicadores en general menores a 2 y dependientes del ciclo y de la política monetaria (Ramey, 2019, *Journal of Economic Perspectives*).

### La paradoja del ahorro
Si todos intentan ahorrar más a la vez, la demanda cae, el ingreso cae y el ahorro total puede no aumentar.
"""),
    L(13, 3, "13.3 El modelo IS-LM", "lectura", r"""
### Curva IS (mercado de bienes)
Combinaciones de $(Y, r)$ donde el mercado de bienes está en equilibrio:
$$Y = C(Y - T) + I(r) + G$$
Pendiente **negativa**: una tasa de interés más alta reduce la inversión y el producto.
Se desplaza con $G$, $T$ y la confianza empresarial.

### Curva LM (mercado de dinero)
Combinaciones de $(Y, r)$ donde la oferta real de dinero iguala la demanda:
$$\frac{M}{P} = L(r, Y)$$
Pendiente **positiva**: un mayor ingreso eleva la demanda de dinero y la tasa de interés.
Se desplaza con $M$ y $P$.

### Equilibrio
La intersección determina $Y$ y $r$ en el corto plazo (Hicks, 1937, *Mr. Keynes and the "Classics"*).

### Efectos de la política
| Política | Curva | Y | r |
|---|---|---|---|
| Fiscal expansiva (↑G o ↓T) | IS → derecha | ↑ | ↑ |
| Monetaria expansiva (↑M) | LM → derecha | ↑ | ↓ |

La política fiscal expansiva **desplaza** parte de la inversión privada por la subida de $r$. Si el banco central fija la tasa (práctica moderna), la LM es horizontal y el multiplicador fiscal se acerca al de la cruz keynesiana.

### Casos extremos
- **Trampa de liquidez:** LM horizontal en tasas cercanas a cero; la política monetaria convencional pierde fuerza.
- **Inversión muy sensible a r:** IS plana; la política fiscal pierde fuerza.
"""),
    L(13, 4, "13.4 Demanda agregada y oferta agregada", "lectura", r"""
### Demanda agregada (DA)
Relación entre el nivel de precios y la cantidad de producto demandada. Pendiente negativa por:
1. **Efecto riqueza** (Pigou): precios más bajos aumentan el valor real de los saldos monetarios.
2. **Efecto tasa de interés** (Keynes): precios más bajos reducen la demanda de dinero y la tasa de interés.
3. **Efecto tipo de cambio:** tasas más bajas deprecian la moneda y elevan las exportaciones netas.

Se desplaza con: política fiscal y monetaria, expectativas, demanda externa, riqueza.

### Oferta agregada
- **Largo plazo (OALP):** **vertical** en $Y^p$. Depende de factores y tecnología.
- **Corto plazo (OACP):** pendiente positiva por precios o salarios rígidos o percepciones erróneas.

### Choques
| Choque | Efecto de corto plazo | Ajuste de largo plazo sin política |
|---|---|---|
| ↓ DA (caída de la confianza) | ↓Y, ↓P | Salarios y precios bajan; OACP → derecha; Y vuelve a $Y^p$ |
| ↑ DA | ↑Y, ↑P | OACP → izquierda; solo quedan precios más altos |
| ↓ OACP (alza del petróleo, El Niño) | ↓Y, ↑P: **estanflación** | Dilema de política |

### El dilema ante un choque de oferta
- Acomodar (expandir la DA): protege el producto pero aumenta la inflación.
- No acomodar: controla la inflación pero profundiza la recesión.
Las crisis del petróleo de los años setenta son el caso clásico; la inflación global de 2021–2023, tras la pandemia y la guerra en Ucrania, combinó choques de oferta y de demanda.
"""),
    L(13, 5, "13.5 Práctica: multiplicador e IS-LM", "practica", r"""
### Enunciado
1. Con $c = 0{,}8$: ¿cuánto cambia $Y$ si $G$ sube 10? ¿Y si $T$ sube 10? ¿Y si ambos suben 10?
2. IS-LM: $C = 200 + 0{,}75(Y - T)$, $I = 200 - 25r$, $G = T = 100$, $M/P = 1000$, $L = Y - 100r$. Encuentra el equilibrio y el efecto de $\Delta G = 100$.

```python
import sympy as sp

c = 0.8
print("ΔY por ΔG=10:", 10 / (1 - c))        # 50
print("ΔY por ΔT=10:", -c * 10 / (1 - c))    # -40
print("Presupuesto equilibrado:", 10)        # 10

Y, r = sp.symbols("Y r")
def is_lm(G, T=100, MP=1000):
    IS = sp.Eq(Y, 200 + 0.75 * (Y - T) + 200 - 25 * r + G)
    LM = sp.Eq(MP, Y - 100 * r)
    return sp.solve([IS, LM], [Y, r])

e0 = is_lm(100)
e1 = is_lm(200)
print("Equilibrio inicial:", e0)   # Y = 1350, r = 3.5
print("Con G = 200:", e1)          # Y = 1550, r = 5.5

mult_cruz = 1 / (1 - 0.75) * 100
print("ΔY cruz keynesiana:", mult_cruz, "| ΔY IS-LM:", e1[Y] - e0[Y])
```

**Interpretación:** en la cruz keynesiana el aumento de G en 100 elevaría Y en 400; en IS-LM solo sube 200 porque la tasa de interés pasa de 3,5 a 5,5 y desplaza 50 unidades de inversión ($25 \times 2$), que con el multiplicador de 4 equivalen a las 200 unidades de producto que se pierden.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("Con una propensión marginal a consumir de 0,75, el multiplicador del gasto es:",
          ["0,75", "1,33", "4", "3"], 2, ""),
        Q("Una política monetaria expansiva en IS-LM:",
          ["Desplaza IS a la derecha", "Desplaza LM a la derecha: ↑Y, ↓r",
           "Sube r", "No afecta Y"], 1, ""),
        Q("El efecto desplazamiento en IS-LM ocurre porque:",
          ["Sube la tasa de interés y cae la inversión", "Caen los impuestos",
           "Sube el ahorro", "Cae la oferta monetaria"], 0, ""),
        Q("La oferta agregada de largo plazo es:",
          ["Horizontal", "Vertical en el producto potencial", "Con pendiente negativa", "Igual a la DA"], 1, ""),
        Q("Un choque negativo de oferta produce:",
          ["Mayor producto y menor inflación", "Estanflación",
           "Deflación con crecimiento", "Ningún efecto"], 1, ""),
        Q("Una brecha del producto positiva indica:",
          ["Capacidad ociosa", "Presiones inflacionarias", "Recesión", "Desempleo alto"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14. POLÍTICA MONETARIA Y FISCAL
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14: Política Monetaria, Política Fiscal y Curva de Phillips", [
    L(14, 1, "14.1 Política monetaria y el esquema de inflación objetivo", "lectura", r"""
### Inflación objetivo
El Banco de la República adoptó gradualmente el esquema de **inflación objetivo** desde finales de los años noventa, junto con la libre flotación del tipo de cambio (1999). Su **meta de largo plazo es 3%**, con un rango de ±1 punto porcentual.

Elementos del esquema:
1. Meta numérica explícita.
2. Instrumento principal: **tasa de interés de política** (tasa de intervención).
3. Decisiones basadas en **pronósticos** de inflación y brecha del producto.
4. Transparencia: comunicados, minutas e Informe de Política Monetaria trimestral.
5. Independencia del banco central.

### Mecanismos de transmisión
Un aumento de la tasa de política afecta la economía por varios canales:
| Canal | Efecto |
|---|---|
| Tasas de interés de mercado | Encarece el crédito → ↓consumo e inversión |
| Tipo de cambio | Atrae capitales → aprecia el peso → ↓inflación de importados |
| Precio de los activos | ↓Riqueza → ↓consumo |
| Crédito | Bancos más restrictivos |
| Expectativas | Ancla la inflación esperada |

La transmisión tarda: el efecto máximo sobre la inflación suele presentarse entre **4 y 8 trimestres** después.

### Regla de Taylor (Taylor, 1993)
$$i = r^* + \pi + 0{,}5\,(\pi - \pi^*) + 0{,}5\,\text{brecha}$$
**Principio de Taylor:** ante 1 punto más de inflación, la tasa nominal debe subir **más de 1 punto**, para que la tasa real suba.

### Política monetaria no convencional
En el límite inferior de cero: compra de activos a gran escala (*quantitative easing*), orientación sobre la trayectoria futura de tasas (*forward guidance*), tasas negativas.
"""),
    L(14, 2, "14.2 Curva de Phillips, expectativas y credibilidad", "lectura", r"""
### La curva de Phillips original
Phillips (1958) halló una relación **negativa** entre desempleo e inflación salarial en el Reino Unido (1861–1957). Samuelson y Solow (1960) la presentaron como un **menú de política**: menos desempleo a cambio de más inflación.

### La crítica de Friedman y Phelps
Friedman (1968) y Phelps (1967) argumentaron que la disyuntiva es solo **temporal**. Curva de Phillips aumentada con expectativas:
$$\pi = \pi^e - \beta\,(u - u_n) + \varepsilon$$
- En el largo plazo $\pi = \pi^e$ y $u = u_n$: la curva de Phillips de largo plazo es **vertical**.
- Mantener el desempleo por debajo de la tasa natural requiere inflación **creciente** (de ahí "NAIRU").

La **estanflación** de los años setenta confirmó la predicción.

### Expectativas racionales (Lucas, 1972; Sargent y Wallace, 1975)
Los agentes usan toda la información disponible. Solo la política **no anticipada** afecta variables reales. **Crítica de Lucas (1976):** los parámetros estimados cambian cuando cambia la política.

### Inconsistencia temporal (Kydland y Prescott, 1977)
Un banco central con discreción tiene la tentación de generar inflación sorpresa para bajar el desempleo. Los agentes lo anticipan y el resultado es **más inflación sin menos desempleo** (Barro y Gordon, 1983).

Soluciones: **reglas**, **independencia** del banco central, **banquero central conservador** (Rogoff, 1985), metas de inflación y transparencia. Kydland y Prescott recibieron el Nobel en 2004.

### Tasa de sacrificio
Puntos de producto (o desempleo) que se pierden por cada punto de reducción de la inflación. Es menor cuanto más **creíble** es el banco central.
"""),
    L(14, 3, "14.3 Política fiscal, deuda y regla fiscal", "lectura", r"""
### Instrumentos
Gasto público (consumo e inversión), transferencias e impuestos.

### Política fiscal discrecional vs. estabilizadores automáticos
- **Discrecional:** decisiones explícitas (un paquete de estímulo).
- **Estabilizadores automáticos:** impuestos progresivos y subsidios de desempleo que se ajustan solos con el ciclo, sin rezagos de decisión.

### Rezagos
De reconocimiento, de decisión (trámite legislativo) y de implementación. Son mayores en la política fiscal que en la monetaria.

### Equivalencia ricardiana (Barro, 1974)
Si los hogares son racionales y prevén que una reducción de impuestos financiada con deuda implicará más impuestos futuros, ahorran el recorte y el consumo **no cambia**. Falla si hay restricciones de liquidez, horizontes finitos o miopía.

### Dinámica de la deuda pública
Con deuda/PIB $b$, tasa real $r$, crecimiento $g$ y balance primario $sp$ (% del PIB):
$$\Delta b_t \approx \frac{r - g}{1 + g}\, b_{t-1} - sp_t$$
- Si $r > g$, se necesita superávit primario para estabilizar la deuda.
- Superávit primario que estabiliza la deuda: $sp^* = \frac{r - g}{1+g}\, b$.

### La regla fiscal en Colombia
Creada por la **Ley 1473 de 2011** y modificada por la **Ley 2155 de 2021**, que estableció un **ancla de deuda** neta y un límite de deuda, con metas de balance primario neto estructural. La vigila el **Comité Autónomo de la Regla Fiscal (CARF)**. Sus metas se presentan anualmente en el **Marco Fiscal de Mediano Plazo** del Ministerio de Hacienda, y la ley contempla una cláusula de escape en situaciones extraordinarias.

Consulta en los informes del CARF el estado más reciente de su cumplimiento.
"""),
    L(14, 4, "14.4 Debates de política: crisis, límites y coordinación", "lectura", r"""
### La Gran Recesión (2008–2009)
Origen en el mercado hipotecario de EE. UU., titularización, alto apalancamiento y quiebra de Lehman Brothers. Respuesta: tasas en cero, QE, rescates bancarios y estímulos fiscales. Lecciones: importancia de la **regulación macroprudencial** (Basilea III), del riesgo sistémico y de la estabilidad financiera.

### La pandemia de COVID-19 (2020)
Choque simultáneo de oferta y demanda. Respuesta coordinada: bajas de tasas, provisión de liquidez y programas fiscales de apoyo a hogares y empresas (en Colombia, Ingreso Solidario y el Programa de Apoyo al Empleo Formal). En 2021–2023 siguió un repunte global de la inflación y ciclos de alzas de tasas.

### Debates abiertos
| Debate | Posiciones |
|---|---|
| Reglas vs. discreción | Credibilidad vs. flexibilidad ante choques |
| Tamaño del multiplicador fiscal | Mayor en recesión y con tasas en cero (Auerbach y Gorodnichenko, 2012) |
| Dominancia fiscal | Si la deuda es muy alta, la política monetaria puede quedar subordinada a la fiscal (Sargent y Wallace, 1981) |
| Mandato dual vs. único | Fed (empleo e inflación) vs. mandatos centrados en la inflación |
| Política macroprudencial | Herramientas para prevenir burbujas de crédito |

### Mezcla de políticas
Una política fiscal expansiva con una monetaria restrictiva produce tasas altas y, en economías abiertas, apreciación cambiaria. La coordinación importa, aunque sin comprometer la independencia del banco central.
"""),
    L(14, 5, "14.5 Práctica: regla de Taylor y sostenibilidad de la deuda", "practica", r"""
### Enunciado
1. Con $r^* = 2\%$, meta $\pi^* = 3\%$, inflación observada $\pi = 6\%$ y brecha $= -1\%$, calcula la tasa de Taylor.
2. Deuda/PIB inicial de 55%, $r = 4\%$, $g = 3\%$. Calcula el superávit primario que estabiliza la deuda y simula 20 años con balance primario de 0% y de 1% del PIB.

```python
import numpy as np
import matplotlib.pyplot as plt

def taylor(pi, brecha, r_star=2, pi_star=3):
    return r_star + pi + 0.5 * (pi - pi_star) + 0.5 * brecha

print("Tasa de Taylor:", taylor(6, -1))     # 9.0

b0, r, g = 0.55, 0.04, 0.03
sp_star = (r - g) / (1 + g) * b0
print(f"Superávit primario estabilizador: {sp_star:.2%} del PIB")   # ≈ 0.53%

def simular(sp, T=20):
    b = [b0]
    for _ in range(T):
        b.append((1 + r) / (1 + g) * b[-1] - sp)
    return np.array(b)

for sp in [0.0, 0.01]:
    plt.plot(simular(sp) * 100, label=f"Balance primario {sp:.0%}")
plt.ylabel("Deuda / PIB (%)"); plt.xlabel("Años"); plt.legend(); plt.show()
```

**Interpretación:** con $r > g$, un balance primario nulo hace crecer la deuda de forma indefinida; con un superávit de 1% del PIB, mayor al estabilizador (≈0,53%), la deuda cae. Por eso las reglas fiscales fijan metas de balance primario.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("La meta de inflación de largo plazo del Banco de la República es:",
          ["0%", "2%", "3% con rango de ±1 pp", "5%"], 2, ""),
        Q("Según el principio de Taylor, ante 1 pp más de inflación la tasa nominal debe subir:",
          ["Menos de 1 pp", "Exactamente 1 pp", "Más de 1 pp", "Nada"], 2, ""),
        Q("La curva de Phillips de largo plazo, según Friedman y Phelps, es:",
          ["Horizontal", "Vertical en la tasa natural", "Con pendiente negativa", "No existe"], 1, ""),
        Q("La inconsistencia temporal se reduce con:",
          ["Más discreción", "Reglas e independencia del banco central",
           "Más deuda", "Tipo de cambio fijo"], 1, ""),
        Q("Si r > g y el balance primario es cero, la deuda/PIB:",
          ["Cae", "Se mantiene", "Crece", "Se vuelve cero"], 2, ""),
        Q("La regla fiscal colombiana fue modificada en 2021 por la:",
          ["Ley 1473 de 2011", "Ley 2155 de 2021", "Ley 100 de 1993", "Ley 31 de 1992"], 1, ""),
        Q("Un estabilizador automático es:",
          ["Un paquete de estímulo aprobado por el Congreso",
           "El impuesto de renta progresivo", "La tasa de política", "La regla de Taylor"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 15. MACROECONOMÍA ABIERTA Y COMERCIO INTERNACIONAL
# ---------------------------------------------------------------------------
M15 = module(15, "Módulo 15: Macroeconomía Abierta y Comercio Internacional", [
    L(15, 1, "15.1 Balanza de pagos", "lectura", r"""
### Estructura (MBP6 del FMI)
| Cuenta | Componentes |
|---|---|
| **Cuenta corriente** | Balanza de bienes, servicios, ingreso primario (renta de factores: utilidades, intereses) e ingreso secundario (transferencias, **remesas**) |
| **Cuenta de capital** | Transferencias de capital (menor) |
| **Cuenta financiera** | Inversión extranjera directa, de portafolio, otra inversión y **activos de reserva** |
| Errores y omisiones | Ajuste estadístico |

Identidad contable (con el signo de la MBP6, donde la cuenta financiera registra el préstamo neto al exterior):
$$CC + CK \approx CF$$
Un déficit en cuenta corriente debe financiarse con entradas netas de capital o uso de reservas.

### Cuenta corriente, ahorro e inversión
$$CC = S - I$$
Un déficit de cuenta corriente significa que el país **invierte más de lo que ahorra**. No es malo por sí mismo si financia inversión productiva; es riesgoso si financia consumo o si depende de capitales volátiles (paradas súbitas, Calvo, 1998).

### El caso colombiano
Colombia ha registrado déficits de cuenta corriente durante la mayor parte de las últimas dos décadas, financiados en buena parte con **inversión extranjera directa**, especialmente en minería e hidrocarburos. El ingreso primario es deficitario por las utilidades que giran las empresas extranjeras, y las **remesas** de trabajadores en el exterior son una fuente creciente de ingreso secundario. El Banco de la República publica la balanza de pagos trimestralmente.
"""),
    L(15, 2, "15.2 Tipo de cambio nominal, real y paridades", "lectura", r"""
### Tipo de cambio nominal ($e$)
Precio de la moneda extranjera en moneda local (pesos por dólar). En Colombia, la referencia oficial es la **TRM** (tasa representativa del mercado), certificada diariamente por la Superintendencia Financiera.
- $e$ sube → **depreciación** del peso.
- $e$ baja → **apreciación**.

Colombia tiene un régimen de **libre flotación** desde septiembre de 1999, con intervenciones ocasionales del Banco de la República.

### Tipo de cambio real ($\varepsilon$)
$$\varepsilon = \frac{e\,P^*}{P}$$
Mide el poder de compra de los bienes extranjeros frente a los locales. Un aumento es una **depreciación real**: el país gana competitividad.
En tasas: $\%\Delta\varepsilon \approx \%\Delta e + \pi^* - \pi$.

El Banco de la República publica el **ITCR** (índice de tasa de cambio real) frente a socios comerciales.

### Paridad del poder adquisitivo (PPA; Cassel, 1918)
- **Absoluta:** $e = P/P^*$ (ley de un solo precio aplicada a canastas). Ejemplo divulgativo: el índice Big Mac de *The Economist*.
- **Relativa:** $\%\Delta e \approx \pi - \pi^*$.
La PPA funciona mal en el corto plazo pero razonablemente en el largo plazo (Rogoff, 1996, *The Purchasing Power Parity Puzzle*).

### Paridad de intereses
- **Cubierta:** $\frac{F}{e} = \frac{1+i}{1+i^*}$.
- **Descubierta:** $i \approx i^* + \%\Delta e^{esperada} + \text{prima de riesgo}$.
El diferencial de tasas entre Colombia y EE. UU. es clave en los flujos de capital (*carry trade*).

### Determinantes del peso colombiano
Precio del petróleo (principal exportación), diferencial de tasas, prima de riesgo país (CDS, EMBI), apetito global por riesgo, fortaleza del dólar.
"""),
    L(15, 3, "15.3 Modelo Mundell-Fleming y el trilema", "lectura", r"""
### Modelo Mundell-Fleming (Mundell, 1963; Fleming, 1962)
IS-LM para una **economía pequeña y abierta** con **perfecta movilidad de capitales**: $r = r^*$.

### Tipo de cambio flexible
| Política | Efecto |
|---|---|
| Fiscal expansiva | ↑r presiona → entran capitales → **aprecia** → ↓NX. **Y no cambia**: la política fiscal es ineficaz |
| Monetaria expansiva | ↓r presiona → salen capitales → **deprecia** → ↑NX. **Y sube**: la política monetaria es eficaz |

### Tipo de cambio fijo
| Política | Efecto |
|---|---|
| Fiscal expansiva | El banco central debe emitir para evitar la apreciación → **Y sube**: es eficaz |
| Monetaria expansiva | Salen capitales; el banco central vende reservas y revierte la expansión → **ineficaz** |

### El trilema (la "trinidad imposible")
Un país no puede tener simultáneamente:
1. Tipo de cambio fijo,
2. Libre movilidad de capitales,
3. Política monetaria independiente.
Debe elegir dos (Obstfeld, Shambaugh y Taylor, 2005). Colombia eligió **movilidad de capitales + política monetaria independiente** con tipo de cambio flexible.

### Regímenes cambiarios
Libre flotación, flotación administrada, bandas, tipo fijo, caja de conversión, dolarización (Ecuador desde 2000, El Salvador).
"""),
    L(15, 4, "15.4 Comercio internacional y política comercial", "lectura", r"""
### Teorías del comercio
| Teoría | Fuente del comercio |
|---|---|
| Ricardo (1817) | Diferencias de productividad (ventaja comparativa) |
| Heckscher-Ohlin | Diferencias en dotaciones de factores: se exporta el bien intensivo en el factor abundante |
| Stolper-Samuelson (1941) | El comercio beneficia al factor abundante y perjudica al escaso |
| Nueva teoría del comercio (Krugman, 1979) | Economías de escala y diferenciación: comercio intraindustrial |
| Empresas heterogéneas (Melitz, 2003) | Solo las empresas más productivas exportan |

### Instrumentos de política comercial
- **Arancel:** sube el precio interno, aumenta la producción local, reduce el consumo y las importaciones; genera recaudo y **pérdidas de eficiencia** (de producción y de consumo).
- **Cuota:** efecto similar, pero la renta va a quien tiene las licencias.
- Barreras no arancelarias: normas técnicas, sanitarias.
- **Subsidios a las exportaciones.**

### Argumentos a favor de la protección (y sus críticas)
Industria naciente, seguridad nacional, empleo, términos de intercambio, competencia desleal (*dumping*). Muchos se prestan a captura por grupos de interés.

### Colombia en el comercio mundial
- Exportaciones concentradas en **materias primas**: petróleo, carbón, café, oro, flores, banano.
- Acuerdos: TLC con EE. UU. (vigente desde 2012), Unión Europea (2013), Alianza del Pacífico, Comunidad Andina, entre otros.

### Enfermedad holandesa (Corden y Neary, 1982)
Un auge de recursos naturales aprecia la moneda real y perjudica a los demás sectores transables (industria, agricultura). Es un riesgo relevante para economías dependientes del petróleo y la minería, como la colombiana.
"""),
    L(15, 5, "15.5 Práctica: tipo de cambio real y bienestar de un arancel", "practica", r"""
### Enunciado
1. En un año, la TRM pasa de 4.000 a 4.400, la inflación de Colombia es 5% y la de EE. UU. 2%. ¿Cuánto cambió el tipo de cambio real?
2. Mercado de un bien en Colombia: demanda $Q^d = 100 - P$, oferta $Q^s = P$. Precio mundial = 20. Se impone un arancel de 10 por unidad. Calcula importaciones, recaudo, cambio en EC y EP y pérdida de eficiencia.

```python
# 1) Tipo de cambio real
e0, e1 = 4000, 4400
pi, pi_star = 0.05, 0.02
d_e = e1 / e0 - 1
d_real = (1 + d_e) * (1 + pi_star) / (1 + pi) - 1
print(f"Depreciación nominal {d_e:.1%}, real {d_real:.2%}")   # 10%, ≈6.86%

# 2) Arancel
Pw, t = 20, 10
def mercado(P):
    return 100 - P, P          # Qd, Qs

qd0, qs0 = mercado(Pw)
qd1, qs1 = mercado(Pw + t)
imp0, imp1 = qd0 - qs0, qd1 - qs1
recaudo = t * imp1
dEC = -t * (qd0 + qd1) / 2
dEP = t * (qs0 + qs1) / 2
PIE = -(dEC + dEP + recaudo)
print(f"Importaciones: {imp0} -> {imp1}")       # 60 -> 40
print(f"ΔEC={dEC}, ΔEP={dEP}, recaudo={recaudo}, pérdida={PIE}")   # -750, 250, 400, 100
```

**Interpretación:** el peso se depreció 10% en términos nominales y cerca de 6,9% en términos reales, porque la inflación interna fue mayor que la externa. El arancel transfiere 250 a los productores y 400 al Estado, pero los consumidores pierden 750: la pérdida neta es 100 (50 por sobreproducción y 50 por subconsumo).
"""),
    quiz(15, 6, "Quiz Módulo 15", [
        Q("Si la TRM pasa de 4.000 a 3.800 pesos por dólar, el peso:",
          ["Se depreció", "Se apreció", "No cambió", "Se devaluó por decreto"], 1, ""),
        Q("Un déficit en cuenta corriente implica que:",
          ["S > I", "S < I", "El país no comercia", "Las reservas son cero"], 1, ""),
        Q("En Mundell-Fleming con tipo de cambio flexible, la política fiscal es:",
          ["Muy eficaz", "Ineficaz", "Igual de eficaz que la monetaria", "Inflacionaria"], 1, ""),
        Q("El trilema dice que no se puede tener a la vez:",
          ["Inflación baja, crecimiento y empleo",
           "Tipo de cambio fijo, libre movilidad de capitales y política monetaria independiente",
           "Superávit fiscal, comercial y de capital", "Exportaciones, importaciones y aranceles"], 1, ""),
        Q("Según la PPA relativa, si la inflación en Colombia es 6% y en EE. UU. 2%, el peso tiende a:",
          ["Apreciarse 4%", "Depreciarse 4%", "Mantenerse", "Depreciarse 8%"], 1, ""),
        Q("La enfermedad holandesa se refiere a:",
          ["Una epidemia que afecta el comercio",
           "La apreciación real tras un auge de recursos naturales que afecta otros transables",
           "La inflación por emisión", "Un déficit fiscal"], 1, ""),
        Q("Un arancel genera pérdida de eficiencia porque:",
          ["Reduce el recaudo", "Induce sobreproducción local y subconsumo",
           "Aumenta las importaciones", "Baja el precio interno"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 16. PROYECTO INTEGRADOR: ECONOMÍA COLOMBIANA
# ---------------------------------------------------------------------------
M16 = module(16, "Módulo 16: Proyecto Integrador — Análisis de Coyuntura de la Economía Colombiana", [
    L(16, 1, "16.1 Estructura de la economía colombiana", "lectura", r"""
### Rasgos estructurales
- **Economía de ingreso medio-alto** (clasificación del Banco Mundial) con alta desigualdad.
- **Estructura productiva:** peso importante de comercio, administración pública, actividades inmobiliarias, industria manufacturera, agropecuario y minería. La minería y los hidrocarburos pesan relativamente poco en el PIB pero mucho en las **exportaciones** y en los **ingresos fiscales**.
- **Alta informalidad laboral**, desempleo estructural relativamente alto frente a la región y baja productividad.
- **Dependencia de materias primas**, lo que expone la economía al ciclo de precios internacionales del petróleo y el carbón.
- **Institucionalidad macro sólida:** banco central independiente con inflación objetivo, tipo de cambio flexible y regla fiscal.

### Dónde buscar la información
| Tema | Fuente | Publicación |
|---|---|---|
| PIB, ISE | DANE | Cuentas nacionales trimestrales, ISE mensual |
| Inflación | DANE | Boletín IPC mensual |
| Empleo e informalidad | DANE | Boletín de mercado laboral (GEIH) |
| Pobreza | DANE | Pobreza monetaria y multidimensional (anual) |
| Política monetaria | Banco de la República | Informe de Política Monetaria, comunicados de la Junta |
| Sector externo | Banco de la República | Balanza de pagos trimestral, TRM |
| Finanzas públicas | MinHacienda, CARF | Marco Fiscal de Mediano Plazo, pronunciamientos del CARF |
| Expectativas y análisis | Fedesarrollo, Banco de la República | Encuesta de Opinión Financiera, Encuesta de Expectativas |

### Antes de escribir un análisis
1. Usar siempre la **fecha y la fuente** de cada cifra.
2. Diferenciar variaciones **mensuales, año corrido y anuales**.
3. Diferenciar datos **originales** y **desestacionalizados**.
4. Revisar si los datos son **provisionales** (el PIB se revisa varias veces).
"""),
    L(16, 2, "16.2 Cómo leer un Informe de Política Monetaria y un boletín del DANE", "lectura", r"""
### Informe de Política Monetaria (Banco de la República)
Estructura típica y qué extraer:
1. **Resumen y decisión:** tasa de política vigente y su justificación.
2. **Contexto externo:** crecimiento mundial, tasas de la Fed, precios del petróleo, prima de riesgo.
3. **Crecimiento y brecha:** pronóstico del PIB y estimación de la brecha del producto.
4. **Inflación:** total, básica (sin alimentos ni regulados), por grupos (bienes, servicios, alimentos, regulados), expectativas.
5. **Pronósticos y riesgos:** trayectoria esperada de la inflación y balance de riesgos.

Pregunta guía: **¿la tasa real ex ante está por encima o por debajo de la neutral?** Eso dice si la política es contractiva o expansiva.

### Boletín técnico del DANE (IPC, PIB, mercado laboral)
- Identifica la cifra principal y su comparación (mes anterior, mismo mes del año anterior).
- Revisa las **contribuciones** por divisiones o sectores: qué explica el resultado.
- Revisa el anexo estadístico para descargar las series.

### Errores comunes al reportar cifras
- Confundir puntos porcentuales con porcentajes.
- Comparar una variación mensual con una anual.
- Atribuir causalidad a una correlación de dos series.
- No mencionar que el dato es provisional.
"""),
    L(16, 3, "16.3 Práctica: tablero de indicadores con Python", "practica", r"""
### Enunciado
Construye un tablero con PIB, inflación, desempleo, tasa de política y TRM para Colombia. Exporta las series desde el DANE y el Banco de la República en formato CSV o Excel y procésalas con `pandas`.

```python
import pandas as pd
import matplotlib.pyplot as plt

# 1) Carga (ajusta nombres de archivo y columnas a las descargas)
ipc  = pd.read_csv("ipc_mensual.csv", parse_dates=["fecha"]).set_index("fecha")
pib  = pd.read_csv("pib_trimestral.csv", parse_dates=["fecha"]).set_index("fecha")
td   = pd.read_csv("desempleo_mensual.csv", parse_dates=["fecha"]).set_index("fecha")
tasa = pd.read_csv("tasa_politica.csv", parse_dates=["fecha"]).set_index("fecha")
trm  = pd.read_csv("trm_diaria.csv", parse_dates=["fecha"]).set_index("fecha")

# 2) Transformaciones
ipc["inflacion_anual"] = ipc["indice"].pct_change(12) * 100
pib["crec_anual"] = pib["pib_real"].pct_change(4) * 100
trm_m = trm["trm"].resample("MS").mean()          # frecuencia mensual (inicio de mes), igual que el IPC
tasa_m = tasa["tasa"].resample("MS").last()
tasa_real = (tasa_m - ipc["inflacion_anual"]).dropna()   # tasa real ex post aproximada

# 3) Tablero
fig, ax = plt.subplots(3, 2, figsize=(12, 10))
pib["crec_anual"].plot(ax=ax[0, 0], title="Crecimiento anual del PIB (%)")
ipc["inflacion_anual"].plot(ax=ax[0, 1], title="Inflación anual (%)")
ax[0, 1].axhspan(2, 4, alpha=0.2)                       # rango meta 3% ± 1
td["td"].plot(ax=ax[1, 0], title="Tasa de desempleo (%)")
tasa_m.plot(ax=ax[1, 1], title="Tasa de política (%)")
trm_m.plot(ax=ax[2, 0], title="TRM promedio mensual")
tasa_real.plot(ax=ax[2, 1], title="Tasa real ex post (%)")
plt.tight_layout(); plt.show()

# 4) Tabla resumen con el último dato disponible
resumen = pd.Series({
    "Crecimiento PIB (%)": pib["crec_anual"].dropna().iloc[-1],
    "Inflación anual (%)": ipc["inflacion_anual"].dropna().iloc[-1],
    "Desempleo (%)": td["td"].dropna().iloc[-1],
    "Tasa de política (%)": tasa_m.dropna().iloc[-1],
    "TRM": trm_m.dropna().iloc[-1],
}).round(2)
print(resumen)
```

**Extensión:** replica el tablero en Power BI o publícalo como una app de Streamlit.
"""),
    L(16, 4, "16.4 Guía del informe de coyuntura (proyecto final)", "lectura", r"""
### Producto
Un informe de **8 a 12 páginas** sobre la situación actual de la economía colombiana, con el tablero de la práctica 16.3 como anexo.

### Estructura
1. **Resumen ejecutivo** (media página): tres mensajes principales.
2. **Contexto internacional:** crecimiento global, tasas de la Fed, precios de materias primas.
3. **Actividad económica:** crecimiento del PIB por el lado de la oferta y de la demanda; brecha del producto (Módulos 9 y 13).
4. **Mercado laboral:** desempleo, informalidad, participación (Módulos 7 y 9).
5. **Inflación y política monetaria:** evolución, expectativas, tasa real y regla de Taylor (Módulos 12 y 14).
6. **Finanzas públicas:** déficit, deuda, cumplimiento de la regla fiscal (Módulo 14).
7. **Sector externo:** cuenta corriente, IED, TRM, términos de intercambio (Módulo 15).
8. **Un tema micro a elección:** un mercado específico (vivienda, energía, alimentos, transporte) analizado con oferta y demanda, elasticidades, estructura de mercado o fallas de mercado (Módulos 2 a 8).
9. **Conclusiones y recomendaciones** de política, separando afirmaciones **positivas** de **normativas** (Módulo 1).
10. **Referencias** con fecha de consulta.

### Rúbrica
| Criterio | Peso |
|---|---|
| Uso correcto de datos y fuentes oficiales | 25% |
| Aplicación de los modelos del curso | 30% |
| Calidad del análisis y coherencia | 25% |
| Visualizaciones y tablero | 10% |
| Redacción y presentación | 10% |
"""),
    quiz(16, 5, "Evaluación final integradora (Micro + Macro)", [
        Q("El costo de oportunidad de ir a la universidad incluye:",
          ["Solo la matrícula", "La matrícula y el ingreso que se deja de ganar",
           "Solo los libros", "El costo hundido de años anteriores"], 1, ""),
        Q("Si la demanda de un bien es inelástica, un impuesto:",
          ["Reduce mucho la cantidad y recauda poco", "Reduce poco la cantidad y recauda bastante",
           "No recauda nada", "Elimina el mercado"], 1, ""),
        Q("Un monopolista maximiza beneficios donde:",
          ["P = CMg", "IMg = CMg", "P = CTMe", "IT es máximo"], 1, ""),
        Q("La contaminación de un río por una fábrica es un ejemplo de:",
          ["Bien público", "Externalidad negativa", "Selección adversa", "Monopolio natural"], 1, ""),
        Q("Si el PIB nominal crece 12% y la inflación (deflactor) es 8%, el crecimiento real es aproximadamente:",
          ["20%", "4%", "8%", "1,5%"], 1, ""),
        Q("En el largo plazo, según el modelo de Solow, el crecimiento per cápita sostenido proviene de:",
          ["El ahorro", "El progreso tecnológico", "El crecimiento poblacional", "El gasto público"], 1, ""),
        Q("Si el Banco de la República sube su tasa de política, lo esperado es:",
          ["Más crédito y más inflación", "Menos demanda y menor inflación con rezago",
           "Depreciación inmediata del peso", "Mayor déficit fiscal"], 1, ""),
        Q("Un choque de oferta negativo (alza del petróleo para un importador) genera:",
          ["Deflación y auge", "Estanflación", "Solo menor inflación", "Solo mayor empleo"], 1, ""),
        Q("Con tipo de cambio flexible y movilidad de capitales, la política más eficaz para estabilizar el producto es:",
          ["La fiscal", "La monetaria", "Ninguna", "Los aranceles"], 1, ""),
        Q("Un déficit de cuenta corriente financiado con IED significa que:",
          ["El país ahorra más de lo que invierte", "El país invierte más de lo que ahorra",
           "Las exportaciones superan a las importaciones", "No hay entrada de capitales"], 1, ""),
    ]),
])

MODULES = [M13, M14, M15, M16]
