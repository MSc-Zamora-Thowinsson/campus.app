"""Macroeconomía I: Módulos 9 a 12."""
from ._helpers import lesson as L, quiz, Q, module

# ---------------------------------------------------------------------------
# MÓDULO 9. MEDICIÓN DE LA ACTIVIDAD ECONÓMICA
# ---------------------------------------------------------------------------
M9 = module(9, "Módulo 9: Introducción a la Macroeconomía y Medición (PIB, IPC, Desempleo)", [
    L(9, 1, "9.1 ¿Qué estudia la macroeconomía?", "lectura", r"""
La macroeconomía estudia el comportamiento **agregado** de la economía. Sus grandes preguntas:

1. ¿Por qué unos países son ricos y otros pobres? → **crecimiento de largo plazo**.
2. ¿Por qué hay recesiones y auges? → **ciclos económicos**.
3. ¿Qué causa la inflación? → **dinero y precios**.
4. ¿Por qué hay desempleo? → **mercado laboral**.
5. ¿Qué pueden hacer el banco central y el gobierno? → **política monetaria y fiscal**.
6. ¿Cómo afecta el resto del mundo? → **economía abierta**.

### Horizontes temporales
| Horizonte | Precios | Lo que determina el producto |
|---|---|---|
| Largo plazo | Flexibles | Oferta: factores, tecnología, instituciones |
| Corto plazo | Rígidos | Demanda agregada |

### Escuelas de pensamiento (panorama)
| Escuela | Idea central |
|---|---|
| Clásica | Los mercados se ajustan solos; el dinero es neutral |
| Keynesiana (Keynes, 1936) | La demanda insuficiente puede causar desempleo prolongado; papel activo del Estado |
| Monetarista (Friedman) | La inflación es un fenómeno monetario; reglas estables |
| Nueva Clásica (Lucas, Sargent) | Expectativas racionales; inefectividad de la política anticipada |
| Ciclos Reales (Kydland y Prescott, 1982) | Los ciclos se originan en choques de productividad |
| Nueva Keynesiana | Expectativas racionales + rigideces de precios; base de los modelos de los bancos centrales actuales |

### Variables clave y sus fuentes en Colombia
| Variable | Fuente |
|---|---|
| PIB, IPC, desempleo, pobreza | DANE |
| Tasa de interés de política, agregados monetarios, tipo de cambio, balanza de pagos | Banco de la República |
| Finanzas públicas, deuda, Marco Fiscal de Mediano Plazo | Ministerio de Hacienda |
"""),
    L(9, 2, "9.2 El Producto Interno Bruto (PIB)", "lectura", r"""
### Definición
Valor de mercado de todos los **bienes y servicios finales** producidos **dentro de un país** en un periodo.

- **Finales:** se excluyen bienes intermedios para no contar dos veces.
- **Dentro del país:** criterio territorial (vs. PNB/INB, criterio de nacionalidad).
- **Producidos en el periodo:** no incluye bienes usados ni transacciones financieras.

### Tres enfoques (deben dar el mismo resultado)
**1. Gasto:**
$$Y = C + I + G + (X - M)$$
| Componente | Incluye |
|---|---|
| $C$ consumo | Bienes durables, no durables y servicios de los hogares |
| $I$ inversión | Formación bruta de capital fijo (maquinaria, construcción) y variación de existencias |
| $G$ gasto público | Compras de bienes y servicios del gobierno (no incluye transferencias) |
| $X - M$ | Exportaciones netas |

**2. Producción (valor agregado):** suma del valor agregado por cada sector (ventas menos consumo intermedio) más impuestos netos sobre productos.

**3. Ingreso:** remuneración de asalariados + excedente bruto de explotación + ingreso mixto + impuestos netos a la producción.

### PIB vs. INB
$$INB = PIB + \text{ingresos netos de factores del exterior}$$
En Colombia el INB suele ser menor que el PIB porque salen utilidades de la inversión extranjera.

### Limitaciones del PIB como medida de bienestar
No incluye: producción del hogar no remunerada, economía informal no captada, ocio, calidad ambiental, distribución. Alternativas: Índice de Desarrollo Humano (PNUD), Informe Stiglitz-Sen-Fitoussi (2009).

En Colombia, el DANE publica las **Cuentas Nacionales** trimestrales y el **Indicador de Seguimiento a la Economía (ISE)** mensual.
"""),
    L(9, 3, "9.3 PIB nominal, PIB real y deflactor", "lectura", r"""
### PIB nominal
Valora la producción a **precios corrientes**:
$$PIB^{N}_t = \sum_i P_{i,t}\, Q_{i,t}$$

### PIB real
Valora la producción a **precios constantes** de un año base:
$$PIB^{R}_t = \sum_i P_{i,base}\, Q_{i,t}$$
Solo cambia si cambian las **cantidades**. Por eso es la medida para calcular el **crecimiento económico**:
$$g_t = \frac{PIB^R_t - PIB^R_{t-1}}{PIB^R_{t-1}}$$

Los institutos estadísticos usan hoy **índices encadenados** (volúmenes encadenados) para evitar sesgos cuando los precios relativos cambian mucho respecto al año base. El DANE publica el PIB en volumen encadenado y a precios corrientes.

### Deflactor del PIB
$$\text{Deflactor}_t = \frac{PIB^N_t}{PIB^R_t}\times 100$$
Mide el nivel de precios de **todo lo producido** en el país.

### Aproximación útil
$$\%\Delta PIB^N \approx \%\Delta PIB^R + \%\Delta \text{Deflactor}$$

### PIB per cápita y PPA
Para comparar países se usa el PIB per cápita en **paridad de poder adquisitivo (PPA)**, que corrige por diferencias en el nivel de precios entre países (Banco Mundial, FMI, Penn World Table).
"""),
    L(9, 4, "9.4 Índice de Precios al Consumidor e inflación", "lectura", r"""
### IPC
Mide el costo de una **canasta fija** de bienes y servicios que compra un hogar representativo, frente a un periodo base.
$$IPC_t = \frac{\sum P_{i,t}\, Q_{i,base}}{\sum P_{i,base}\, Q_{i,base}}\times 100$$
(índice tipo **Laspeyres**).

En Colombia lo calcula el **DANE** mensualmente (base diciembre de 2018 = 100), con ponderaciones tomadas de la Encuesta Nacional de Presupuestos de los Hogares.

### Inflación
$$\pi_t = \frac{IPC_t - IPC_{t-1}}{IPC_{t-1}}\times 100$$
En Colombia se reporta como variación **mensual**, **año corrido** y **anual** (12 meses).

### Medidas de inflación básica
Excluyen componentes volátiles (alimentos, regulados) para ver la tendencia. El Banco de la República sigue, entre otras, la inflación **sin alimentos ni regulados**.

### Sesgos del IPC (Informe Boskin, 1996)
1. **Sustitución:** los hogares cambian a bienes relativamente más baratos; la canasta fija no lo refleja.
2. **Nuevos bienes.**
3. **Cambios de calidad** no medidos.
Estos sesgos tienden a **sobrestimar** la inflación.

### IPC vs. deflactor
| | IPC | Deflactor |
|---|---|---|
| Bienes | Canasta del consumidor | Todo lo producido en el país |
| Importados | Incluye | Excluye |
| Ponderaciones | Fijas | Cambian con la producción |

### Valores nominales y reales
$$\text{Valor real} = \frac{\text{Valor nominal}}{IPC/100}$$
Muchos contratos en Colombia se indexan al IPC (arriendos, salario mínimo como referencia, UVR para créditos hipotecarios).
"""),
    L(9, 5, "9.5 Mercado laboral y desempleo", "lectura", r"""
### Clasificación de la población (GEIH – DANE)
- **PET (Población en Edad de Trabajar):** en la GEIH rediseñada, personas de 15 años y más.
- **Fuerza de trabajo (antes PEA):** ocupados + desocupados.
- **Población fuera de la fuerza de trabajo:** estudiantes, oficios del hogar, pensionados, desalentados.

### Indicadores
$$TGP = \frac{\text{Fuerza de trabajo}}{PET} \qquad TO = \frac{\text{Ocupados}}{PET} \qquad TD = \frac{\text{Desocupados}}{\text{Fuerza de trabajo}}$$

### Tipos de desempleo
| Tipo | Causa |
|---|---|
| Friccional | Tiempo de búsqueda entre empleos |
| Estructural | Desajuste entre habilidades y vacantes; rigideces salariales |
| Cíclico | Caída de la demanda agregada en recesiones |
| Estacional | Patrones de temporada (cosechas, diciembre) |

### Tasa natural de desempleo
Desempleo friccional + estructural. Es la tasa a la que la economía converge en el largo plazo y no acelera la inflación (**NAIRU**). Para Colombia, las estimaciones de la literatura son relativamente altas frente a otros países de la región, en parte por la informalidad y los costos laborales.

### Ley de Okun (Okun, 1962)
$$\%\Delta Y \approx \bar g - \beta\, \Delta u$$
Un aumento del desempleo se asocia con un crecimiento del producto por debajo de su tendencia. El coeficiente $\beta$ varía entre países; para EE. UU. Okun estimó un valor cercano a 2–3 en su versión original.

### Desocupados ocultos e informalidad
La tasa de desempleo no captura el **subempleo** ni la calidad del empleo. Por eso se complementa con la tasa de informalidad.
"""),
    L(9, 6, "9.6 Práctica: cuentas nacionales, precios y empleo", "practica", r"""
### Enunciado
Una economía produce café y pan.

| Año | P café | Q café | P pan | Q pan |
|---|---|---|---|---|
| 2020 (base) | 2 | 100 | 4 | 50 |
| 2021 | 3 | 110 | 5 | 55 |

1. PIB nominal, PIB real, crecimiento y deflactor de 2021.
2. IPC de 2021 con canasta de 2020 e inflación.
3. Mercado laboral: PET = 40 millones, fuerza de trabajo = 25 millones, ocupados = 22,5 millones. Calcula TGP, TO y TD.

```python
import pandas as pd

d = pd.DataFrame({
    "P_cafe": [2, 3], "Q_cafe": [100, 110],
    "P_pan": [4, 5],  "Q_pan": [50, 55],
}, index=[2020, 2021])

d["PIB_nom"] = d.P_cafe*d.Q_cafe + d.P_pan*d.Q_pan
d["PIB_real"] = d.loc[2020, "P_cafe"]*d.Q_cafe + d.loc[2020, "P_pan"]*d.Q_pan
d["deflactor"] = d.PIB_nom / d.PIB_real * 100

canasta = d.loc[2020, ["Q_cafe", "Q_pan"]].values
d["IPC"] = (d[["P_cafe", "P_pan"]].values @ canasta) / (d.loc[2020, ["P_cafe", "P_pan"]].values @ canasta) * 100

print(d[["PIB_nom", "PIB_real", "deflactor", "IPC"]])
print("Crecimiento real:", d.PIB_real.pct_change().iloc[-1])   # 10%
print("Inflación IPC:", d.IPC.pct_change().iloc[-1])           # 37,5%

PET, FT, ocup = 40, 25, 22.5
print(f"TGP={FT/PET:.1%}  TO={ocup/PET:.1%}  TD={(FT-ocup)/FT:.1%}")   # 62.5%, 56.2%, 10%
```

**Reto:** descarga del DANE la serie del PIB trimestral (volumen encadenado) y calcula la variación anual de cada trimestre.
"""),
    quiz(9, 7, "Quiz Módulo 9", [
        Q("¿Cuál se incluye en el PIB de Colombia?",
          ["La compra de un carro usado", "Una transferencia de Renta Ciudadana",
           "Un corte de pelo pagado en Barranquilla", "La compra de acciones de Ecopetrol"], 2, ""),
        Q("El PIB real cambia solo si cambian:",
          ["Los precios", "Las cantidades", "Los impuestos", "Las importaciones"], 1, ""),
        Q("Si el PIB nominal crece 9% y el deflactor 6%, el PIB real crece aproximadamente:",
          ["15%", "3%", "1,5%", "-3%"], 1, ""),
        Q("El IPC tiende a sobrestimar la inflación por:",
          ["El sesgo de sustitución", "Incluir importados", "Usar precios constantes", "Excluir alimentos"], 0, ""),
        Q("Si la fuerza de trabajo es 26 millones y hay 2,6 millones de desocupados, la TD es:",
          ["2,6%", "10%", "26%", "9%"], 1, ""),
        Q("El desempleo causado por una recesión es:",
          ["Friccional", "Estructural", "Cíclico", "Estacional"], 2, ""),
        Q("Las transferencias del gobierno no se incluyen en G porque:",
          ["No son producción de bienes y servicios", "Son muy pequeñas",
           "Se registran en I", "Son ilegales"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 10. CRECIMIENTO ECONÓMICO
# ---------------------------------------------------------------------------
M10 = module(10, "Módulo 10: Crecimiento Económico de Largo Plazo", [
    L(10, 1, "10.1 Hechos del crecimiento y el poder del interés compuesto", "lectura", r"""
### Por qué importa
Pequeñas diferencias en las tasas de crecimiento se convierten en enormes diferencias de nivel de vida. Lucas (1988) escribió que, una vez se piensa en estas preguntas, "es difícil pensar en otra cosa".

### Regla del 70
El número de años que tarda una variable en duplicarse:
$$t \approx \frac{70}{g\,(\%)}$$
- Con $g = 1\%$: 70 años.
- Con $g = 3{,}5\%$: 20 años.
- Con $g = 7\%$: 10 años.

### Hechos estilizados (Kaldor, 1961)
1. La producción por trabajador crece de forma sostenida.
2. El capital por trabajador crece.
3. La tasa de retorno del capital es aproximadamente constante.
4. La razón capital/producto es aproximadamente constante.
5. Las participaciones del trabajo y del capital en el ingreso son relativamente estables.

### Evidencia entre países
- Hubo **convergencia** en algunos grupos (OCDE, Asia del Este) y **divergencia** en otros.
- Los "milagros" de Corea del Sur, Taiwán, Singapur y China contrastan con el estancamiento de muchos países de ingreso medio, la llamada **trampa del ingreso medio**, relevante para América Latina.
"""),
    L(10, 2, "10.2 Función de producción agregada y contabilidad del crecimiento", "lectura", r"""
### Función de producción agregada
$$Y = A\,K^{\alpha}L^{1-\alpha}$$
- $A$: productividad total de los factores (PTF): tecnología, eficiencia, instituciones.
- $\alpha$: participación del capital en el ingreso (empíricamente, cerca de 1/3).
- Rendimientos constantes a escala.

En términos per cápita ($y = Y/L$, $k = K/L$):
$$y = A\,k^{\alpha}$$

### Determinantes de la productividad
Capital físico, capital humano, recursos naturales y conocimiento tecnológico.

### Contabilidad del crecimiento (Solow, 1957)
Tomando logaritmos y derivando respecto al tiempo:
$$g_Y = g_A + \alpha\, g_K + (1-\alpha)\, g_L$$
La PTF se obtiene como **residuo** (el "residuo de Solow"): la parte del crecimiento no explicada por la acumulación de factores. Solow encontró que la mayor parte del crecimiento de la productividad del trabajo en EE. UU. (1909–1949) provenía de la PTF.

Diversos estudios sobre Colombia y América Latina encuentran que el crecimiento ha dependido más de la **acumulación de factores** que de la PTF, cuyo aporte ha sido bajo o incluso negativo en varios periodos. Ese es uno de los principales retos de la región.
"""),
    L(10, 3, "10.3 Modelo de crecimiento de Solow", "lectura", r"""
### Supuestos (Solow, 1956; Swan, 1956)
- Economía cerrada; $Y = C + I$.
- Ahorro como fracción fija del ingreso: $I = sY$.
- Población crece a tasa $n$; el capital se deprecia a tasa $\delta$.

### Ecuación fundamental
$$\dot k = s\,f(k) - (n + \delta)\,k$$
- $s f(k)$: **inversión** por trabajador.
- $(n+\delta)k$: **inversión de reposición** (la necesaria para mantener $k$ constante).

### Estado estacionario
$\dot k = 0 \Rightarrow s f(k^*) = (n+\delta) k^*$. Con Cobb-Douglas $f(k) = k^\alpha$:
$$k^* = \left(\frac{s}{n+\delta}\right)^{\frac{1}{1-\alpha}} \qquad y^* = \left(\frac{s}{n+\delta}\right)^{\frac{\alpha}{1-\alpha}}$$

### Predicciones
| Cambio | Efecto en el nivel de $y^*$ | Efecto en el crecimiento de largo plazo |
|---|---|---|
| ↑ Tasa de ahorro $s$ | Sube | Ninguno (solo transitorio) |
| ↑ Crecimiento poblacional $n$ | Baja | Ninguno |
| Progreso tecnológico a tasa $g$ | — | $y$ crece a tasa $g$ |

**Conclusión central:** en el largo plazo, el crecimiento sostenido del ingreso per cápita solo proviene del **progreso tecnológico**.

### Regla de oro (Phelps, 1961)
El $k$ que maximiza el consumo en estado estacionario cumple $f'(k_{oro}) = n + \delta$. Con Cobb-Douglas, $s_{oro} = \alpha$.

### Convergencia
- **Absoluta:** los países pobres crecen más rápido. Poca evidencia global.
- **Condicional:** cada país converge a **su propio** estado estacionario. Hay evidencia (Barro, 1991; Mankiw, Romer y Weil, 1992, que añaden capital humano al modelo).
"""),
    L(10, 4, "10.4 Crecimiento endógeno, instituciones y política", "lectura", r"""
### Crecimiento endógeno
El modelo de Solow deja la tecnología sin explicar. Las teorías de crecimiento endógeno la explican dentro del modelo:
- **Romer (1990):** las ideas son **no rivales**; la inversión en investigación y desarrollo genera crecimiento sostenido. Nobel 2018.
- **Lucas (1988):** el capital humano y sus externalidades.
- **Modelo AK:** $Y = AK$, sin rendimientos decrecientes del capital "amplio"; la tasa de ahorro sí afecta el crecimiento de largo plazo.
- **Destrucción creativa** (Aghion y Howitt, 1992, inspirados en Schumpeter): la innovación reemplaza tecnologías antiguas. Nobel 2025 para Aghion y Howitt, junto con Mokyr.

### Instituciones
Las causas profundas del crecimiento están en las **instituciones** (North, 1990): derechos de propiedad, Estado de derecho, control de la corrupción.

Acemoglu, Johnson y Robinson (2001, *American Economic Review*) usaron la mortalidad de los colonos como instrumento para estimar el efecto de las instituciones sobre el ingreso. Distinguen instituciones **inclusivas** y **extractivas** (*Por qué fracasan los países*, 2012). Recibieron el Nobel en 2024.

### Otros determinantes
Geografía (Sachs), cultura, apertura comercial, estabilidad macroeconómica, infraestructura, calidad educativa (Hanushek y Woessmann).

### Política para el crecimiento
Inversión en capital humano, infraestructura, I+D, derechos de propiedad, competencia, apertura, estabilidad macro, reducción de la informalidad y de las barreras a la formalización.
"""),
    L(10, 5, "10.5 Práctica: simulación del modelo de Solow", "practica", r"""
### Enunciado
$\alpha = 1/3$, $s = 0{,}25$, $n = 0{,}01$, $\delta = 0{,}05$.
1. Calcula $k^*$ y $y^*$.
2. Simula 150 periodos desde $k_0 = 1$.
3. En el periodo 50 la tasa de ahorro sube a 0,30. Observa la transición.
4. Calcula la tasa de ahorro de la regla de oro.

```python
import numpy as np
import matplotlib.pyplot as plt

alpha, n, delta = 1/3, 0.01, 0.05

def k_ss(s):
    return (s / (n + delta)) ** (1 / (1 - alpha))

print("k* =", round(k_ss(0.25), 3), "| y* =", round(k_ss(0.25) ** alpha, 3))   # 8.505 | 2.041

T = 150
k = np.empty(T); k[0] = 1.0
s = np.where(np.arange(T) < 50, 0.25, 0.30)
for t in range(T - 1):
    k[t + 1] = k[t] + s[t] * k[t] ** alpha - (n + delta) * k[t]

y = k ** alpha
g_y = np.diff(np.log(y))

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(y); ax[0].axhline(k_ss(0.30) ** alpha, ls="--", c="gray")
ax[0].set_title("Ingreso por trabajador")
ax[1].plot(g_y); ax[1].set_title("Crecimiento de y")
plt.show()

print("s regla de oro =", alpha)
print("Años para duplicar con g = 3.5%:", 70 / 3.5)
```

**Interpretación:** el aumento del ahorro eleva el **nivel** de ingreso, pero el crecimiento solo sube de forma **transitoria** y luego vuelve a cero. Sin progreso tecnológico, no hay crecimiento sostenido del ingreso per cápita.
"""),
    quiz(10, 6, "Quiz Módulo 10", [
        Q("Con una tasa de crecimiento del 2% anual, el PIB per cápita se duplica en aproximadamente:",
          ["14 años", "35 años", "50 años", "70 años"], 1, "70/2 = 35."),
        Q("En el modelo de Solow, un aumento permanente de la tasa de ahorro:",
          ["Aumenta el crecimiento de largo plazo", "Aumenta el nivel de ingreso de estado estacionario",
           "Reduce el capital", "No tiene efecto"], 1, ""),
        Q("La PTF en la contabilidad del crecimiento se obtiene como:",
          ["La suma del capital y el trabajo", "Un residuo", "La tasa de ahorro", "El salario real"], 1, ""),
        Q("En el modelo de Solow, un mayor crecimiento poblacional:",
          ["Eleva y*", "Reduce y*", "No afecta y*", "Eleva el crecimiento de largo plazo per cápita"], 1, ""),
        Q("La regla de oro con Cobb-Douglas implica una tasa de ahorro igual a:",
          ["n + δ", "α", "1 − α", "0,5"], 1, ""),
        Q("Acemoglu, Johnson y Robinson destacan como causa fundamental del desarrollo:",
          ["La geografía", "Las instituciones", "El ahorro", "La población"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 11. AHORRO, INVERSIÓN Y SISTEMA FINANCIERO
# ---------------------------------------------------------------------------
M11 = module(11, "Módulo 11: Ahorro, Inversión y Sistema Financiero", [
    L(11, 1, "11.1 El sistema financiero", "lectura", r"""
### Función
Canalizar el **ahorro** de quienes tienen excedentes hacia la **inversión** de quienes tienen proyectos productivos.

### Mercados financieros (financiación directa)
- **Mercado de bonos:** deuda. El emisor promete pagar intereses y el principal. Riesgo de crédito, plazo y tratamiento tributario determinan la tasa. Los TES son los bonos del Gobierno de Colombia.
- **Mercado de acciones:** propiedad. El accionista recibe dividendos y ganancias de capital. En Colombia opera la Bolsa de Valores de Colombia (hoy integrada en la holding regional nuam).

### Intermediarios financieros (financiación indirecta)
Bancos, fondos de inversión, fondos de pensiones, aseguradoras, cooperativas. Reducen los **costos de transacción**, **diversifican el riesgo** y resuelven problemas de **información asimétrica** (evaluación de deudores).

### Supervisión en Colombia
- **Superintendencia Financiera:** supervisa bancos, bolsas, fondos y aseguradoras.
- **Banco de la República:** prestamista de última instancia y regulador cambiario y monetario.
- **Fogafín:** seguro de depósitos.

### Profundidad financiera
Crédito al sector privado como % del PIB. Levine (1997, *Journal of Economic Literature*) revisa evidencia de que sistemas financieros más desarrollados se asocian con mayor crecimiento.
"""),
    L(11, 2, "11.2 Identidades de ahorro e inversión", "lectura", r"""
### Economía cerrada
De $Y = C + I + G$:
$$Y - C - G = I \quad \Rightarrow \quad S_{nacional} = I$$

El ahorro nacional se divide en:
$$S = \underbrace{(Y - T - C)}_{\text{ahorro privado}} + \underbrace{(T - G)}_{\text{ahorro público}}$$
- Si $T - G > 0$: **superávit** fiscal.
- Si $T - G < 0$: **déficit** fiscal (desahorro público).

### Economía abierta
$$S - I = X - M = NX$$
- Si el país ahorra menos de lo que invierte, financia la diferencia con ahorro externo y tiene **déficit en cuenta corriente** (Módulo 15).

### Ahorro vs. inversión en el lenguaje cotidiano
En macroeconomía, "inversión" significa **compra de capital nuevo** (maquinaria, construcción), no compra de acciones o bonos, que es una forma de **ahorro**.

Colombia ha tenido históricamente una tasa de ahorro nacional relativamente baja frente a su inversión, lo que se refleja en déficits persistentes de cuenta corriente.
"""),
    L(11, 3, "11.3 El mercado de fondos prestables y el efecto desplazamiento", "lectura", r"""
### Modelo
- **Oferta de fondos prestables:** proviene del ahorro; aumenta con la tasa de interés real.
- **Demanda de fondos prestables:** proviene de la inversión; disminuye con la tasa de interés real.
- La tasa de interés **real** de equilibrio iguala ahorro e inversión.

### Políticas y choques
| Evento | Curva afectada | r | Ahorro e inversión |
|---|---|---|---|
| Incentivo tributario al ahorro | Oferta → derecha | ↓ | ↑ |
| Incentivo a la inversión (deducciones) | Demanda → derecha | ↑ | ↑ |
| ↑ Déficit fiscal | Oferta → izquierda (menor ahorro público) | ↑ | ↓ |

### Efecto desplazamiento (*crowding out*)
Un mayor déficit reduce el ahorro nacional, eleva la tasa de interés y **desplaza la inversión privada**. A largo plazo esto reduce el stock de capital y el crecimiento potencial.

El tamaño del desplazamiento depende de las elasticidades de ahorro e inversión, de si la economía está en pleno empleo y de su apertura a capitales externos.
"""),
    L(11, 4, "11.4 Tasa de interés, valor presente y riesgo", "lectura", r"""
### Ecuación de Fisher (Fisher, 1930)
$$(1 + i) = (1 + r)(1 + \pi^e) \quad \Rightarrow \quad i \approx r + \pi^e$$
- $i$: tasa nominal; $r$: tasa real; $\pi^e$: inflación esperada.
- Tasa real **ex post**: $r = i - \pi$ (con la inflación observada).

### Valor presente
$$VP = \frac{VF}{(1+i)^n}$$
Precio de un bono con cupón $C$, principal $F$ y $n$ periodos:
$$P_B = \sum_{t=1}^{n}\frac{C}{(1+i)^t} + \frac{F}{(1+i)^n}$$
El precio de un bono y la tasa de interés de mercado se mueven en **sentido contrario**.

### Riesgo y diversificación
- **Aversión al riesgo:** se requiere un premio por asumir riesgo.
- **Diversificación:** reduce el riesgo **idiosincrático** (específico de una empresa), pero no el **sistemático** (de mercado) (Markowitz, 1952).
- Disyuntiva riesgo–rendimiento.

### Hipótesis de los mercados eficientes (Fama, 1970)
Los precios de los activos reflejan toda la información disponible; es difícil "ganarle al mercado" de forma sistemática. La economía del comportamiento documenta anomalías y burbujas (Shiller). Fama y Shiller compartieron el Nobel de 2013.
"""),
    L(11, 5, "11.5 Práctica: Fisher, bonos y fondos prestables", "practica", r"""
### Enunciado
1. Un CDT paga 11% nominal anual y la inflación esperada es 5%. Calcula la tasa real exacta y la aproximada.
2. Precio de un bono a 5 años con valor nominal 1.000.000, cupón anual de 9% y tasa de mercado de 11%.
3. Fondos prestables: $S = 100 + 20r$, $I = 300 - 30r$. Equilibrio. Si el déficit sube y el ahorro cae 50 en todos los niveles de $r$, ¿cuánta inversión se desplaza?

```python
import numpy as np

# 1) Fisher
i, pie = 0.11, 0.05
r_exacta = (1 + i) / (1 + pie) - 1
print(f"r exacta = {r_exacta:.4%} | aproximada = {i - pie:.2%}")    # 5.71% | 6%

# 2) Bono
F, c, im, n = 1_000_000, 0.09, 0.11, 5
t = np.arange(1, n + 1)
precio = np.sum(c * F / (1 + im) ** t) + F / (1 + im) ** n
print(f"Precio del bono: {precio:,.0f}")     # ≈ 926.082 (bajo la par porque im > cupón)

# 3) Fondos prestables
r0 = (300 - 100) / (20 + 30)        # 4
I0 = 300 - 30 * r0                  # 180
r1 = (300 - 50) / (20 + 30)         # 5  (S = 50 + 20r)
I1 = 300 - 30 * r1                  # 150
print(f"r: {r0} -> {r1}; inversión: {I0} -> {I1}; desplazamiento = {I0 - I1}")
```

**Interpretación:** el déficit sube la tasa real de 4 a 5 y desplaza 30 unidades de inversión privada; el ahorro privado amortigua parte del choque (sube 20).
"""),
    quiz(11, 6, "Quiz Módulo 11", [
        Q("En una economía cerrada, el ahorro nacional es igual a:",
          ["El consumo", "La inversión", "El gasto público", "Las exportaciones"], 1, ""),
        Q("Un mayor déficit fiscal, en el modelo de fondos prestables:",
          ["Baja la tasa de interés", "Sube la tasa de interés y reduce la inversión",
           "Aumenta el ahorro nacional", "No tiene efecto"], 1, ""),
        Q("Si la tasa nominal es 9% y la inflación esperada 4%, la tasa real aproximada es:",
          ["13%", "5%", "4%", "2,25%"], 1, ""),
        Q("Si sube la tasa de interés de mercado, el precio de un bono existente:",
          ["Sube", "Baja", "No cambia", "Se duplica"], 1, ""),
        Q("La diversificación elimina principalmente el riesgo:",
          ["Sistemático", "Idiosincrático", "De inflación", "Cambiario"], 1, ""),
        Q("Comprar acciones de una empresa en bolsa es, en macroeconomía:",
          ["Inversión", "Ahorro", "Consumo", "Gasto público"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 12. DINERO, BANCA E INFLACIÓN
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12: Dinero, Bancos e Inflación", [
    L(12, 1, "12.1 ¿Qué es el dinero?", "lectura", r"""
### Funciones del dinero
1. **Medio de cambio:** evita la "doble coincidencia de necesidades" del trueque.
2. **Unidad de cuenta:** se expresan precios y deudas.
3. **Depósito de valor:** traslada poder de compra al futuro (afectado por la inflación).

### Tipos de dinero
- **Mercancía:** tiene valor intrínseco (oro).
- **Fiduciario (fiat):** vale por decreto y confianza. El peso colombiano lo emite en exclusiva el Banco de la República.
- **Dinero bancario:** depósitos.
- Debate actual: criptoactivos y monedas digitales de banco central (CBDC). Los criptoactivos fallan como unidad de cuenta y depósito de valor estable por su volatilidad.

### Agregados monetarios (Banco de la República)
| Agregado | Componentes |
|---|---|
| Base monetaria | Efectivo en poder del público + reservas bancarias |
| M1 | Efectivo + depósitos en cuenta corriente |
| M2 | M1 + cuasidineros (depósitos de ahorro y CDT) |
| M3 | M2 + otros pasivos sujetos a encaje |

### Demanda de dinero
Se demanda dinero por motivos **transacción**, **precaución** y **especulación** (Keynes, 1936):
$$\frac{M^d}{P} = L(Y, i), \qquad L_Y > 0,\; L_i < 0$$
La tasa de interés nominal es el **costo de oportunidad** de tener dinero.
"""),
    L(12, 2, "12.2 Los bancos y la creación de dinero", "lectura", r"""
### Banca de reserva fraccionaria
Los bancos mantienen una fracción de los depósitos como **reservas** (encaje) y prestan el resto. Al prestar, **crean depósitos** y, por tanto, dinero.

### Multiplicador monetario simple
Con coeficiente de reservas $rr$:
$$m = \frac{1}{rr} \qquad \Delta M = m \cdot \Delta \text{Reservas}$$

### Multiplicador con preferencia por efectivo
Con $c$ = efectivo/depósitos y $rr$ = reservas/depósitos:
$$m = \frac{1 + c}{c + rr} \qquad M = m \cdot B$$

En la práctica, los bancos centrales modernos fijan una **tasa de interés** y suministran la liquidez que demanda el sistema, de modo que el multiplicador es más una relación contable que una palanca de control (McLeay, Radia y Thomas, 2014, *Bank of England Quarterly Bulletin*).

### El banco central
El **Banco de la República** es independiente del gobierno (Constitución de 1991, art. 371–373; Ley 31 de 1992). Su Junta Directiva tiene como mandato **preservar la capacidad adquisitiva de la moneda**, en coordinación con la política económica general. Funciones:
- Política monetaria, cambiaria y crediticia.
- Emisión de la moneda.
- Administración de las reservas internacionales.
- Prestamista de última instancia.
- Banquero de los bancos.

### Instrumentos
Tasa de interés de política, operaciones de mercado abierto (repos y compraventa de TES), encaje bancario, intervención cambiaria.
"""),
    L(12, 3, "12.3 Teoría cuantitativa del dinero e hiperinflación", "lectura", r"""
### Ecuación cuantitativa
$$M\,V = P\,Y$$
En tasas de crecimiento:
$$\pi \approx g_M + g_V - g_Y$$
Si $V$ es estable y $Y$ depende de factores reales, **el crecimiento del dinero determina la inflación** en el largo plazo: "La inflación es siempre y en todas partes un fenómeno monetario" (Friedman, 1963).

### Dicotomía clásica y neutralidad del dinero
En el largo plazo, las variables **reales** (producto, empleo, salario real) no dependen de la cantidad de dinero; solo las **nominales** se ajustan. En el corto plazo esto no se cumple (Módulo 13).

### Efecto Fisher
Un aumento de 1 punto en la inflación esperada eleva la tasa nominal en 1 punto a largo plazo.

### Señoreaje e impuesto inflacionario
Ingreso que obtiene el Estado al emitir dinero. Cuando el gobierno financia déficits grandes con emisión, la inflación actúa como un **impuesto** sobre quienes tienen dinero.

### Hiperinflación
Inflación mayor al 50% mensual (Cagan, 1956). Casos: Alemania (1923), Hungría (1946), Zimbabue (2008), Venezuela (desde 2017).
Causa común: financiamiento monetario de grandes déficits fiscales. Fin: reformas fiscales creíbles, independencia del banco central, a veces una nueva moneda o dolarización (Sargent, 1982, *The Ends of Four Big Inflations*).
"""),
    L(12, 4, "12.4 Costos de la inflación y la deflación", "lectura", r"""
### Costos de la inflación anticipada
| Costo | Descripción |
|---|---|
| Suela de zapatos | Recursos gastados en reducir saldos de efectivo |
| Costos de menú | Cambiar precios con frecuencia |
| Distorsión de precios relativos | Los precios no se ajustan a la vez; se asignan mal los recursos |
| Distorsiones tributarias | Se gravan ganancias de capital nominales |
| Confusión | Dificulta comparar valores en el tiempo |

### Costos de la inflación no anticipada
- **Redistribución arbitraria** de la riqueza: de acreedores a deudores, de quienes tienen ingresos fijos a otros.
- **Incertidumbre**, que reduce la inversión y acorta los plazos de los contratos.
- La inflación es **regresiva**: los hogares pobres tienen más efectivo y menos acceso a instrumentos indexados.

### ¿Por qué no inflación cero?
- Sesgos de medición (Boskin).
- Espacio para bajar la tasa real en recesiones (límite inferior de cero).
- Facilita ajustes de salarios reales cuando los nominales son rígidos a la baja.
Por eso la mayoría de bancos centrales fijan metas bajas y positivas (2%–3%).

### Deflación
Una caída sostenida de precios puede ser dañina: eleva la carga real de las deudas (**deflación de deudas**, Fisher, 1933), incentiva a posponer el consumo y limita la política monetaria. Japón desde los años noventa es el caso de referencia.
"""),
    L(12, 5, "12.5 Práctica: multiplicador monetario y teoría cuantitativa", "practica", r"""
### Enunciado
1. El coeficiente de encaje es 8% y la razón efectivo/depósitos es 25%. Calcula el multiplicador y la oferta monetaria si la base es 150 billones.
2. El dinero crece 12%, la velocidad es constante y el PIB real crece 3%. ¿Qué inflación predice la teoría cuantitativa?
3. Con tasa real de 3% y esa inflación esperada, ¿qué tasa nominal predice el efecto Fisher?

```python
rr, c, B = 0.08, 0.25, 150
m = (1 + c) / (c + rr)
print(f"m = {m:.3f} | M = {m * B:.1f} billones")    # 3.788 | 568.2

gM, gV, gY = 0.12, 0.0, 0.03
pi = gM + gV - gY
print(f"Inflación predicha ≈ {pi:.0%}")                # 9%

r = 0.03
print(f"Tasa nominal ≈ {r + pi:.0%}")                 # 12%
```

**Reto:** descarga del Banco de la República las series anuales de M3 y del IPC desde 1990 y grafica el crecimiento de M3 frente a la inflación. ¿Se cumple la relación en el largo plazo? ¿Y en periodos cortos?
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("La función del dinero más afectada por una inflación alta es:",
          ["Medio de cambio", "Depósito de valor", "Unidad de cuenta", "Ninguna"], 1, ""),
        Q("Con un coeficiente de reservas del 10% y sin efectivo, el multiplicador simple es:",
          ["1", "5", "10", "100"], 2, ""),
        Q("Según MV = PY, si M crece 10%, V es constante e Y crece 4%, la inflación es:",
          ["14%", "6%", "4%", "10%"], 1, ""),
        Q("La independencia del Banco de la República está establecida en:",
          ["La Constitución de 1991", "La Ley 100 de 1993", "El Código de Comercio", "Un decreto del Ministerio"], 0, ""),
        Q("La inflación no anticipada redistribuye riqueza:",
          ["De deudores a acreedores", "De acreedores a deudores", "No redistribuye", "Solo afecta al Estado"], 1, ""),
        Q("La principal causa de las hiperinflaciones ha sido:",
          ["Choques de oferta", "Financiamiento monetario de grandes déficits fiscales",
           "Exceso de ahorro", "Aumento de la productividad"], 1, ""),
    ]),
])

MODULES = [M9, M10, M11, M12]
