"""Nivel avanzado (I): Módulos 12 a 14 (análisis de clientes, experimentos A/B, datos de texto)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 12
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12 (Avanzado): Análisis de Clientes y Negocio", [
    L(12, 1, "12.1 Indicadores comerciales y el principio de Pareto", "lectura", r"""
### Indicadores básicos de un negocio de ventas
| Indicador | Cálculo | Qué dice |
|---|---|---|
| Ventas | Suma del valor | Tamaño |
| Pedidos | Número de transacciones | Actividad |
| Ticket medio | Ventas / pedidos | Valor de cada compra |
| Clientes activos | Clientes con al menos una compra en el periodo | Base de clientes |
| Frecuencia | Pedidos / clientes activos | Fidelidad |
| Ventas por cliente | Ventas / clientes activos | Valor del cliente en el periodo |

La identidad **ventas = clientes × frecuencia × ticket medio** permite descomponer cualquier cambio: si las ventas cayeron 10%, ¿fue porque se perdieron clientes, porque compran menos seguido o porque compran menos cada vez? Cada respuesta lleva a una acción distinta.

### Pareto y la concentración
Vilfredo Pareto observó a finales del siglo XIX que una minoría concentraba la mayor parte de la tierra en Italia. El "principio 80/20" dice que una minoría de causas explica la mayoría de los efectos: pocos clientes generan buena parte de las ventas, pocos productos concentran la mayoría de los ingresos. **El 80/20 no es una ley**: en cada negocio hay que medir la proporción real.

### La curva de Pareto
1. Ordenar los clientes (o productos) de mayor a menor venta.
2. Calcular el porcentaje acumulado de ventas.
3. Graficarlo contra el porcentaje acumulado de clientes.

### Clasificación ABC
Una aplicación clásica en inventarios y en gestión comercial:
- **A:** los que suman el primer 80% de las ventas (pocos, críticos: atención personalizada, nunca sin inventario).
- **B:** el siguiente 15%.
- **C:** el último 5% (muchos y de poco valor: procesos automáticos, revisar si vale la pena mantenerlos).

### Cuidado con la concentración
Si un solo cliente aporta 8% de las ventas, perderlo es un riesgo grande. Los índices de concentración (como el de Herfindahl-Hirschman, la suma de las participaciones al cuadrado) permiten seguir ese riesgo en el tiempo.
"""),
    L(12, 2, "12.2 Segmentación RFM", "lectura", r"""
### La idea
**RFM** segmenta a los clientes con tres variables de su historial de compras:
- **Recencia (R):** días desde la última compra. Menos es mejor.
- **Frecuencia (F):** número de compras en el periodo.
- **Monto (M):** valor total comprado.

Es una técnica de los años noventa en el marketing directo, sigue siendo muy usada porque es simple, se explica en una frase y funciona sorprendentemente bien para priorizar acciones.

### Cálculo
1. Para cada cliente, calcular R, F y M a una fecha de corte.
2. Convertir cada variable en un puntaje de 1 a 5 por quintiles (`pd.qcut`). En la recencia, el 5 es para los más recientes.
3. Combinar los puntajes en segmentos con nombre.

Con muchos clientes de una sola compra, los quintiles de F tienen empates: se usa `rank(method="first")` antes de `qcut`, o puntajes con límites definidos por el negocio.

### Segmentos típicos
| Segmento | Regla aproximada | Acción |
|---|---|---|
| Campeones | R alto, F alto, M alto | Cuidarlos, programas de fidelidad, pedirles referidos |
| Leales | F alto | Ventas cruzadas |
| Nuevos prometedores | R alto, F bajo | Incentivar la segunda compra |
| En riesgo | R bajo, F o M altos | Reactivar antes de perderlos |
| Perdidos | R bajo, F bajo | Campañas de bajo costo o dejarlos ir |

### Límites
RFM describe el pasado y no dice **por qué** compra cada cliente. Técnicas como el agrupamiento con k-medias (curso de Inteligencia Artificial, Módulo 5) o los modelos de valor del cliente en el tiempo (*customer lifetime value*) permiten ir más allá. Pero un RFM bien hecho, presentado en una tabla, suele ser lo primero que pide un área comercial.
"""),
    L(12, 3, "12.3 Cohortes y retención", "lectura", r"""
### Qué es una cohorte
Un grupo de clientes que comparten un evento inicial en el mismo periodo: los que hicieron su **primera compra** en enero forman la cohorte de enero. El análisis de cohortes sigue a cada grupo en el tiempo.

### Por qué no basta con el total
Las ventas totales pueden crecer mientras la retención empeora, si cada mes llegan muchos clientes nuevos que no vuelven. La tabla de cohortes separa la **adquisición** (cuántos llegan) de la **retención** (cuántos se quedan).

### La matriz de cohortes
| Cohorte | Mes 0 | Mes 1 | Mes 2 | Mes 3 |
|---|---|---|---|---|
| Enero | 100% | 42% | 35% | 31% |
| Febrero | 100% | 38% | 30% | … |
| Marzo | 100% | 45% | … | … |

Cada celda: porcentaje de la cohorte que compró en el mes $k$ después de su primera compra. Se lee:
- **Por filas:** cómo decae cada cohorte.
- **Por columnas:** si la retención al mes 1 mejora o empeora en las cohortes recientes.
- **Por diagonales:** efectos de calendario (una campaña de junio sube una diagonal).

### Construcción en pandas
```
v["mes"] = v["fecha"].dt.to_period("M")
v["cohorte"] = v.groupby("cliente_id")["mes"].transform("min")
v["edad"] = (v["mes"] - v["cohorte"]).apply(lambda x: x.n)
tabla = v.groupby(["cohorte", "edad"])["cliente_id"].nunique().unstack()
retencion = tabla.div(tabla[0], axis=0)
```

### Cuidados
- Las cohortes recientes tienen menos meses de historia: la tabla es un triángulo.
- La primera compra observada no siempre es la primera real: si los datos empiezan en enero de 2025, la "cohorte de enero" mezcla clientes nuevos con clientes antiguos que compraron en enero. Hay que usar la fecha de registro o una historia más larga.
- Defina con precisión "retenido": ¿compró en ese mes exacto o en cualquier momento hasta ese mes?
"""),
    L(12, 4, "12.4 Embudos de conversión", "lectura", r"""
### El embudo
Un **embudo** describe las etapas que recorre un usuario hasta una acción final. En una tienda en línea:

Visita → ve un producto → agrega al carrito → inicia el pago → compra

En cada etapa se pierde gente. La **tasa de conversión de cada paso** dice dónde está la fuga:
| Etapa | Usuarios | Conversión desde la anterior | Desde el inicio |
|---|---|---|---|
| Visitas | 10.000 | — | 100% |
| Ven producto | 6.200 | 62% | 62% |
| Agregan al carrito | 1.300 | 21% | 13% |
| Inician pago | 650 | 50% | 6,5% |
| Compran | 390 | 60% | 3,9% |

### Dónde intervenir
La etapa con mayor pérdida relativa no siempre es la de mayor oportunidad: hay que estimar el efecto en las compras finales. Subir 5 puntos la conversión del carrito (de 21% a 26%) produce más compras adicionales que subir 5 puntos el paso final, porque afecta a más usuarios aguas abajo.

### Cálculo a partir de eventos
Los datos de un sitio web o una aplicación llegan como **eventos** (usuario, evento, fecha y hora). Para el embudo:
1. Para cada usuario, marcar si alcanzó cada etapa (y en orden).
2. Contar usuarios por etapa.
3. Segmentar el embudo por canal, dispositivo o campaña.

### Precauciones
- Definir la ventana de tiempo (¿compra en la misma sesión, el mismo día, en 7 días?).
- Contar **usuarios**, no eventos: un usuario que agrega diez veces al carrito cuenta una vez.
- Una mejora en un paso puede empeorar otro (más gente llega al pago, pero de menor calidad). Por eso los cambios se evalúan con experimentos (Módulo 13).
"""),
    L(12, 5, "12.5 Práctica: Pareto, RFM y cohortes en Tienda Caribe", "practica", SETUP + r"""
### Enunciado
1. Calcula la concentración de ventas por cliente (curva de Pareto) y clasifica los productos en A, B y C.
2. Construye la segmentación RFM al 31 de diciembre de 2025 y resume los segmentos.
3. Arma la matriz de retención por cohortes mensuales de primera compra.
4. Descompón el crecimiento de diciembre frente a noviembre en clientes, frecuencia y ticket.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
v = ventas.merge(productos, on="producto_id")
v["valor"] = v["cantidad"] * v["precio"]

gasto = v.groupby("cliente_id")["valor"].sum().sort_values(ascending=False)
acum = gasto.cumsum() / gasto.sum()
print(f"Clientes con compras: {len(gasto)} | el 20% principal aporta {acum.iloc[int(0.2 * len(gasto)) - 1]:.1%} de las ventas")
print(f"Clientes que suman el 80% de las ventas: {(acum <= 0.8).sum() + 1} ({((acum <= 0.8).sum() + 1) / len(gasto):.1%})")
print(f"Participación del cliente más grande: {gasto.iloc[0] / gasto.sum():.1%}")
prod = v.groupby("producto_id")["valor"].sum().sort_values(ascending=False)
pa = prod.cumsum() / prod.sum()
abc = pd.cut(pa.shift(fill_value=0), [-0.01, 0.8, 0.95, 1.0], labels=["A", "B", "C"])
print("Productos por clase ABC:", abc.value_counts().sort_index().to_dict())

corte = pd.Timestamp("2025-12-31")
rfm = v.groupby("cliente_id").agg(recencia=("fecha", lambda f: (corte - f.max()).days), frecuencia=("venta_id", "count"), monto=("valor", "sum"))
rfm["R"] = pd.qcut(rfm["recencia"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1]).astype(int)
rfm["F"] = pd.qcut(rfm["frecuencia"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["M"] = pd.qcut(rfm["monto"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["segmento"] = np.select(
    [(rfm.R >= 4) & (rfm.F >= 4), (rfm.F >= 4), (rfm.R >= 4) & (rfm.F <= 2), (rfm.R <= 2) & (rfm.F >= 3), (rfm.R <= 2)],
    ["Campeones", "Leales", "Nuevos o esporádicos", "En riesgo", "Perdidos"], "Intermedios")
res = rfm.groupby("segmento").agg(clientes=("monto", "size"), recencia_mediana=("recencia", "median"), compras_medianas=("frecuencia", "median"), ventas=("monto", "sum"))
res["% ventas"] = (100 * res["ventas"] / res["ventas"].sum()).round(1)
print("\nSegmentos RFM:\n", res.sort_values("ventas", ascending=False).drop(columns="ventas"))

v["mes"] = v["fecha"].dt.month
v["cohorte"] = v.groupby("cliente_id")["mes"].transform("min")
v["edad"] = v["mes"] - v["cohorte"]
tabla = v.groupby(["cohorte", "edad"])["cliente_id"].nunique().unstack()
ret = tabla.div(tabla[0], axis=0)
print("\nTamaño de las cohortes (primera compra en 2025):", tabla[0].to_dict())
print("Retención al mes 1, 2 y 3 (cohortes de enero a marzo):\n", (100 * ret.loc[1:3, 1:3]).round(0))

def descomp(mes):
    x = v[v["mes"] == mes]
    return x["cliente_id"].nunique(), len(x) / x["cliente_id"].nunique(), x["valor"].mean()
(c11, f11, t11), (c12, f12, t12) = descomp(11), descomp(12)
print(f"\nNoviembre: {c11} clientes × {f11:.2f} compras × {t11:,.0f} = {c11 * f11 * t11:,.0f}")
print(f"Diciembre: {c12} clientes × {f12:.2f} compras × {t12:,.0f} = {c12 * f12 * t12:,.0f}")
print(f"Variaciones: clientes {c12 / c11 - 1:+.1%} | frecuencia {f12 / f11 - 1:+.1%} | ticket {t12 / t11 - 1:+.1%}")

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
ax[0].plot(np.arange(1, len(acum) + 1) / len(acum), acum.values); ax[0].plot([0, 1], [0, 1], "--", color="gray")
ax[0].set_xlabel("% acumulado de clientes"); ax[0].set_ylabel("% acumulado de ventas"); ax[0].set_title("Curva de Pareto")
im = ax[1].imshow(ret.values, cmap="Blues", vmin=0, vmax=1); ax[1].set_title("Retención por cohorte (filas) y meses desde la primera compra")
ax[1].set_xlabel("Meses desde la primera compra"); ax[1].set_ylabel("Mes de la primera compra")
ax[1].set_yticks(range(len(ret)), ret.index); plt.colorbar(im, ax=ax[1]); plt.tight_layout(); plt.show()
```

**Interpretación:** las ventas están concentradas, aunque no tanto como dice la regla del 80/20: el 20% de los clientes con más compras aporta 63% de las ventas, y se necesita 38% de los clientes para llegar al 80%. El cliente más grande pesa 7,5% de las ventas: perderlo se notaría en el resultado del año. En los productos no hay concentración (24 de 40 productos son clase A), porque en estos datos simulados las ventas se reparten casi por igual entre productos; en un negocio real, la curva suele ser mucho más empinada. El RFM muestra que 102 "campeones" (27% de los clientes) generan 66% de las ventas, y que 33 clientes "en riesgo" (compraban seguido y llevan más de un mes y medio sin volver) son la lista prioritaria para una campaña de reactivación. La tabla de cohortes ilustra la advertencia de 12.3: la "cohorte de enero" (182 clientes) no está formada por clientes nuevos, sino por clientes antiguos cuya primera compra **observada** fue en enero, porque los datos empiezan en 2025; por eso su retención incluso sube al mes 2. Para un análisis real de cohortes se necesita la historia completa o la fecha de registro. La descomposición de diciembre es clara: las ventas subieron 58% porque hubo 18% más clientes y, sobre todo, porque cada uno compró 34% más veces; el ticket no cambió.
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("Si las ventas caen y el número de clientes y el ticket se mantienen, cayó:", ["La recencia", "La frecuencia de compra", "La retención al mes 0", "El margen"], 1, "Ventas = clientes × frecuencia × ticket."),
        Q("En RFM, la R mide:", ["Ingresos", "Días desde la última compra", "Rentabilidad", "Referidos"], 1, ""),
        Q("Una cohorte es:", ["Un segmento de precio", "Un grupo de clientes con el mismo evento inicial en el mismo periodo", "Un producto", "Un canal"], 1, ""),
        Q("En la clasificación ABC, los productos A son:", ["Los más numerosos", "Los pocos que suman la mayor parte de las ventas", "Los nuevos", "Los más baratos"], 1, ""),
        Q("En un embudo conviene contar:", ["Eventos", "Usuarios únicos que alcanzan cada etapa", "Clics totales", "Sesiones repetidas"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 13
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13 (Avanzado): Experimentos A/B y Decisiones con Datos", [
    L(13, 1, "13.1 Por qué experimentar", "lectura", r"""
### El problema de los datos observacionales
Los clientes que usan el cupón compran más. ¿El cupón funciona o lo usan los clientes que ya iban a comprar? Con datos históricos, la diferencia entre grupos mezcla el efecto de la acción con las diferencias previas entre las personas (**sesgo de selección**).

### La solución: asignar al azar
En un **experimento A/B** (o prueba controlada aleatorizada), cada usuario se asigna **al azar** a la versión A (control) o B (tratamiento). El azar hace que los dos grupos sean comparables en todo, medido o no; cualquier diferencia sistemática en el resultado se debe a la intervención. Es el mismo principio de los ensayos clínicos.

### Qué se puede probar
- El diseño de una página, el texto de un botón, el asunto de un correo.
- Un precio, un descuento, el costo de envío.
- Un algoritmo de recomendación, el orden de los resultados de búsqueda.
- Un guion de ventas por teléfono.

Las grandes plataformas digitales ejecutan miles de experimentos al año; Kohavi, Tang y Xu (2020) documentan que la mayoría de las ideas probadas **no** mejoran la métrica principal, incluso las que los expertos daban por seguras. Esa es la razón para experimentar.

### Ingredientes
1. **Hipótesis:** "cambiar el texto del botón a 'Compra en 1 clic' aumenta la conversión".
2. **Unidad de aleatorización:** usuario, sesión, tienda (la unidad debe evitar que un mismo usuario vea las dos versiones).
3. **Métrica principal** definida de antemano, y métricas de contrapeso (devoluciones, quejas, tiempo de carga).
4. **Tamaño de muestra y duración** calculados antes de empezar.
5. **Regla de decisión** escrita antes de ver los resultados.
"""),
    L(13, 2, "13.2 Diseño: métricas, tamaño de muestra y duración", "lectura", r"""
### La métrica principal
Debe ser sensible al cambio, relevante para el negocio y difícil de manipular. La conversión (proporción de usuarios que compran) es la más común; el ingreso por usuario es más relevante pero mucho más variable, y exige muestras mayores.

### Efecto mínimo detectable
¿Cuál es la mejora más pequeña que justificaría implementar el cambio? Si la conversión base es 4%, ¿interesa detectar 4,4% (10% relativo) o basta con 5%? Ese **efecto mínimo detectable** (MDE) determina el tamaño de muestra.

### Tamaño de muestra para dos proporciones
$$n \text{ por grupo} \approx \frac{(z_{1-\alpha/2} + z_{1-\beta})^2\,[p_A(1-p_A) + p_B(1-p_B)]}{(p_B - p_A)^2}$$
Con α = 0,05, potencia 80%, $p_A = 0{,}04$ y $p_B = 0{,}044$:
$$n \approx \frac{7{,}85 \times (0{,}0384 + 0{,}0421)}{0{,}000016} \approx 39.500 \text{ por grupo}$$
Mejoras pequeñas sobre tasas bajas exigen muestras enormes. Un sitio con 2.000 visitas diarias tardaría 40 días en reunir esa muestra.

### Duración
- Al menos **una o dos semanas completas**, para cubrir el ciclo semanal (los usuarios del sábado se comportan distinto).
- Cuidado con el **efecto novedad**: un cambio llamativo atrae clics al principio que luego desaparecen.
- Evite periodos atípicos (temporada de diciembre, días sin IVA) si el objetivo es una conclusión general.

### Prueba A/A y verificación de la asignación
Antes de confiar en la plataforma, conviene una **prueba A/A** (las dos versiones iguales): no debería encontrar diferencias más allá del 5% de las veces. Y en cada experimento se verifica que la proporción de usuarios en cada grupo sea la esperada: un desbalance (*sample ratio mismatch*), por ejemplo 52/48 en lugar de 50/50 con muchos usuarios, indica un problema técnico que invalida el resultado.
"""),
    L(13, 3, "13.3 Analizar el resultado", "lectura", r"""
### Diferencia de proporciones
Con $n_A$ y $n_B$ usuarios, y $x_A$ y $x_B$ conversiones:
$$\hat{p}_A = \frac{x_A}{n_A}, \quad \hat{p}_B = \frac{x_B}{n_B}, \quad \mathrm{SE} = \sqrt{\frac{\hat{p}_A(1-\hat{p}_A)}{n_A} + \frac{\hat{p}_B(1-\hat{p}_B)}{n_B}}$$
El IC del 95% de la diferencia es $(\hat{p}_B - \hat{p}_A) \pm 1{,}96\,\mathrm{SE}$, y la prueba z de dos proporciones da el valor p.

### Reportar el efecto, no solo el valor p
"La conversión pasó de 4,0% a 4,5% (+0,5 puntos; IC 95%: +0,2 a +0,8; aumento relativo de 12%)" permite decidir. "p = 0,003" no dice si vale la pena.

### Métricas continuas y bootstrap
Para el ingreso por usuario (muy asimétrico, con muchos ceros) se usa la prueba t de Welch o, más robusto, el **bootstrap**: remuestrear con reemplazo miles de veces cada grupo, calcular la diferencia de medias en cada remuestreo y tomar los percentiles 2,5 y 97,5 como intervalo. No supone ninguna distribución.

### Significancia práctica
Con millones de usuarios, diferencias minúsculas resultan "significativas". La pregunta de negocio es si el efecto supera el costo de implementar y mantener el cambio.

### Segmentos
Es tentador buscar el segmento donde B "funcionó" (móviles en Barranquilla los martes). Con muchos segmentos, alguno saldrá significativo por azar. Los análisis por segmento se declaran de antemano o se presentan como hipótesis para un nuevo experimento.
"""),
    L(13, 4, "13.4 Errores clásicos en experimentos", "lectura", r"""
### Mirar antes de tiempo (peeking)
Revisar el valor p todos los días y detener el experimento la primera vez que baja de 0,05 **infla el error tipo I**: con suficientes miradas, casi cualquier experimento sin efecto termina "ganando" en algún momento. La simulación de la práctica 13.5 lo muestra. Soluciones:
- Fijar el tamaño de muestra y analizar **una sola vez** al final.
- Usar métodos secuenciales diseñados para mirar varias veces (pruebas secuenciales, enfoques bayesianos con reglas de decisión explícitas).

### Comparaciones múltiples
Probar 20 métricas o 20 variantes con α = 0,05 produce, en promedio, un "ganador" falso aunque nada funcione. Hay que definir una métrica principal o ajustar (Bonferroni: α/20; o métodos que controlan la tasa de falsos descubrimientos, como Benjamini-Hochberg).

### Interferencia entre grupos
Si los usuarios del grupo B influyen en los del A (redes sociales, mercados de dos lados como plataformas de domicilios), la comparación se contamina. Se aleatorizan grupos más grandes (ciudades, semanas) en lugar de usuarios.

### Cambiar el experimento a mitad de camino
Modificar la versión B, la métrica o el público durante la prueba invalida el análisis.

### Unidad de análisis distinta de la de aleatorización
Si se aleatorizan usuarios pero se analizan sesiones (y un usuario tiene muchas sesiones), las observaciones no son independientes y los intervalos quedan demasiado estrechos.

### Cuando no se puede experimentar
Hay decisiones que no se pueden aleatorizar (abrir una tienda en una ciudad, un cambio de ley). Para esos casos existen métodos cuasiexperimentales: diferencias en diferencias, regresión discontinua, control sintético, series de tiempo interrumpidas. Son tema del curso de Econometría.
"""),
    L(13, 5, "13.5 Práctica: analizar un experimento y simular el peeking", "practica", SETUP + r"""
### Enunciado
Tienda Caribe prueba un nuevo botón de compra en su sitio web.
1. Calcula el tamaño de muestra para detectar una mejora de 4,0% a 4,6%.
2. Analiza los resultados: conversión por grupo, diferencia con IC, prueba z y verificación de la proporción de usuarios por grupo.
3. Compara el ingreso por usuario con bootstrap.
4. **Peeking:** simula 1.000 experimentos A/A (sin efecto real) y mide cuántos se declararían ganadores mirando el valor p cada día frente a mirar solo al final.

```python
import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest, proportion_effectsize
from statsmodels.stats.power import NormalIndPower

n = NormalIndPower().solve_power(proportion_effectsize(0.046, 0.040), alpha=0.05, power=0.8)
print(f"Usuarios necesarios por grupo: {np.ceil(n):,.0f}")

rng = np.random.default_rng(13)
N = 36000
grupo = rng.choice(["A", "B"], N)
conv = rng.random(N) < np.where(grupo == "A", 0.040, 0.047)
ingreso = np.where(conv, rng.lognormal(np.log(55000), 0.6, N), 0)
nA, nB = (grupo == "A").sum(), (grupo == "B").sum()
xA, xB = conv[grupo == "A"].sum(), conv[grupo == "B"].sum()
pA, pB = xA / nA, xB / nB
se = np.sqrt(pA * (1 - pA) / nA + pB * (1 - pB) / nB)
z, p = proportions_ztest([xB, xA], [nB, nA])
print(f"\nUsuarios: A = {nA:,} | B = {nB:,} | prueba de proporción 50/50: p = {stats.binomtest(nA, N, 0.5).pvalue:.3f}")
print(f"Conversión: A = {pA:.2%} | B = {pB:.2%} | diferencia = {100 * (pB - pA):+.2f} puntos | IC 95% ({100 * (pB - pA - 1.96 * se):+.2f}; {100 * (pB - pA + 1.96 * se):+.2f})")
print(f"Aumento relativo: {pB / pA - 1:+.1%} | z = {z:.2f} | p = {p:.4f}")

iA, iB = ingreso[grupo == "A"], ingreso[grupo == "B"]
boot = [rng.choice(iB, len(iB)).mean() - rng.choice(iA, len(iA)).mean() for _ in range(2000)]
print(f"\nIngreso por usuario: A = {iA.mean():,.0f} | B = {iB.mean():,.0f} | IC bootstrap 95% de la diferencia ({np.percentile(boot, 2.5):,.0f}; {np.percentile(boot, 97.5):,.0f})")

dias, por_dia, sims = 30, 1200, 1000
gana_final = gana_peek = 0
for _ in range(sims):
    a = rng.random((dias, por_dia)) < 0.04
    b = rng.random((dias, por_dia)) < 0.04
    ca, cb = a.sum(axis=1).cumsum(), b.sum(axis=1).cumsum()
    nn = por_dia * np.arange(1, dias + 1)
    pp = (ca + cb) / (2 * nn)
    zz = (cb - ca) / nn / np.sqrt(pp * (1 - pp) * 2 / nn)
    pv = 2 * stats.norm.sf(np.abs(zz))
    gana_peek += (pv[6:] < 0.05).any()
    gana_final += pv[-1] < 0.05
print(f"\nExperimentos A/A sin efecto: 'ganadores' mirando solo el día 30 = {gana_final / sims:.1%} | mirando cada día desde el día 7 = {gana_peek / sims:.1%}")
```

**Interpretación:** para detectar una mejora de 4,0% a 4,6% se necesitan unos 17.900 usuarios por grupo; el experimento tuvo cerca de 18.000 en cada uno. El reparto entre grupos es compatible con 50/50 (p = 0,65), así que no hay señales de un problema de asignación. La conversión pasó de 4,06% a 4,80%: 0,74 puntos más (IC 95%: +0,32 a +1,17), un aumento relativo de 18% con p < 0,001. El ingreso por usuario también sube, y el intervalo bootstrap de la diferencia (130 a 802 pesos) excluye el cero. La simulación del peeking es la lección central: en experimentos **sin ningún efecto**, mirar solo al final da un 4,2% de falsos ganadores (cerca del 5% esperado), pero mirar el valor p cada día desde el día 7 y detener el experimento en cuanto baja de 0,05 produce 19% de falsos ganadores, casi cuatro veces más.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("La razón principal para asignar al azar en un experimento es:", ["Ahorrar dinero", "Hacer comparables los grupos y eliminar el sesgo de selección", "Aumentar la conversión", "Usar menos usuarios"], 1, ""),
        Q("Para detectar una mejora más pequeña, el tamaño de muestra:", ["Disminuye", "Aumenta", "No cambia", "Se vuelve cero"], 1, ""),
        Q("Revisar el valor p cada día y detener el experimento cuando baja de 0,05:", ["Es la práctica recomendada", "Infla la probabilidad de falsos positivos", "Reduce el error", "No tiene efecto"], 1, ""),
        Q("Un desbalance 52/48 cuando se esperaba 50/50 con 100.000 usuarios indica:", ["Un efecto del tratamiento", "Un posible problema técnico de asignación", "Que B es mejor", "Nada"], 1, ""),
        Q("El bootstrap sirve para:", ["Asignar usuarios", "Estimar intervalos sin suponer una distribución", "Aumentar la muestra", "Eliminar atípicos"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14 (Avanzado): Datos de Texto y Variables Categóricas", [
    L(14, 1, "14.1 El texto como dato", "lectura", r"""
### Dónde aparece
Comentarios de clientes, respuestas abiertas de encuestas, tickets de soporte, descripciones de productos, mensajes de WhatsApp, publicaciones en redes sociales. Una parte enorme de la información de una organización está en texto y no en columnas numéricas.

### Del texto a números
Para analizar texto con las herramientas de este curso, hay que convertirlo en una tabla. El camino clásico:
1. **Normalizar:** minúsculas, quitar tildes (opcional), signos de puntuación y espacios extra.
2. **Tokenizar:** partir en palabras (tokens).
3. **Eliminar palabras vacías** (*stopwords*): "el", "de", "que", "y", que aparecen en todo y no aportan.
4. **Contar:** frecuencia de cada palabra por documento.

El resultado es una **matriz documento-término**: una fila por comentario, una columna por palabra. Sobre ella se puede agrupar, comparar y modelar.

### Frecuencias y n-gramas
- Las palabras más frecuentes dan una primera idea de los temas.
- Los **bigramas** (pares de palabras seguidas) capturan expresiones: "servicio al cliente", "no llegó", "muy rápido". "No" y "llegó" por separado pierden el sentido.

### TF-IDF
Contar palabras favorece a las muy comunes. **TF-IDF** (frecuencia del término por la inversa de la frecuencia en los documentos) da más peso a las palabras frecuentes **en un documento** pero raras **en el conjunto**: las que distinguen a ese texto. En scikit-learn: `TfidfVectorizer`.

### Lematización
"compré", "comprar", "compramos" son la misma idea. La lematización reduce cada palabra a su forma base. Bibliotecas como spaCy lo hacen para el español; para un análisis exploratorio, a veces basta con agrupar a mano las variantes más frecuentes.
"""),
    L(14, 2, "14.2 Expresiones regulares para extraer información", "lectura", r"""
### Extraer campos de texto libre
Muchos datos útiles están escondidos en texto: un número de pedido en un correo, un valor en una descripción, un código en una observación. Las **expresiones regulares** (Módulo 5) los extraen:
```
df["pedido"] = df["texto"].str.extract(r"pedido\s*#?(\d{4,})", expand=False)
df["valor"] = df["texto"].str.extract(r"\$\s?([\d\.]+)", expand=False).str.replace(".", "", regex=False).astype(float)
df["correo"] = df["texto"].str.extract(r"([\w\.-]+@[\w\.-]+\.\w+)", expand=False)
```

### Patrones útiles
| Qué | Patrón aproximado |
|---|---|
| Celular colombiano | `3\d{9}` |
| Correo electrónico | `[\w\.-]+@[\w\.-]+\.\w+` |
| Fecha dd/mm/aaaa | `\d{2}/\d{2}/\d{4}` |
| NIT con dígito de verificación | `\d{6,10}-\d` |
| Montos con puntos de miles | `\$\s?[\d\.]+` |

### Clasificar por palabras clave
Una forma simple y transparente de categorizar comentarios:
```
temas = {"entrega": r"entreg|lleg|demor|domicili", "precio": r"precio|caro|barat|costo", "atención": r"atenci|amabl|grosero|asesor"}
for tema, patron in temas.items():
    df[tema] = df["texto"].str.contains(patron, case=False)
```
Usar la raíz de la palabra (`entreg`) captura "entrega", "entregaron", "entregado". Es imperfecto (no entiende la negación ni la ironía), pero se puede auditar y explicar, y muchas veces es suficiente para un primer tablero.

### Datos sensibles
Al procesar texto libre, aparecen datos personales que nadie planeaba recolectar: números de cédula, teléfonos, direcciones, información de salud. Antes de compartir una base de comentarios hay que **enmascararlos** (`str.replace` con los patrones anteriores) por cumplimiento de la Ley 1581 de 2012 (Módulo 16).
"""),
    L(14, 3, "14.3 Análisis de sentimiento", "lectura", r"""
### Qué es
Clasificar un texto como positivo, negativo o neutro (o asignarle un puntaje). Es una de las aplicaciones más pedidas en marketing y servicio al cliente.

### Tres enfoques
| Enfoque | Cómo funciona | Ventajas | Limitaciones |
|---|---|---|---|
| **Léxico** | Un diccionario asigna un puntaje a cada palabra; se suman | Transparente, no necesita datos etiquetados | No entiende contexto, ironía ni negaciones complejas |
| **Aprendizaje supervisado** | Un modelo aprende de comentarios etiquetados (TF-IDF + regresión logística) | Se adapta al vocabulario del negocio | Necesita cientos o miles de ejemplos etiquetados |
| **Modelos de lenguaje** | Modelos preentrenados (tipo BERT) o un LLM con instrucciones | Entienden mejor el contexto | Costo, privacidad, menos transparencia, posibles alucinaciones |

### El enfoque léxico con negaciones
Una regla simple mejora mucho los resultados: si una palabra va precedida de "no", "nunca" o "sin", se invierte su puntaje. "No fue bueno" pasa de positivo a negativo.

### Evaluar antes de confiar
Cualquier clasificador de sentimiento, incluido un LLM, se evalúa contra una muestra etiquetada por personas: exactitud, y sobre todo la matriz de confusión (¿cuántos negativos clasifica como positivos?). Una herramienta que se equivoca en 30% de las quejas puede esconder justamente los problemas que se querían detectar.

### Del puntaje a la acción
El sentimiento promedio sirve como indicador de seguimiento, pero lo valioso suele estar en **leer** los comentarios negativos agrupados por tema: el análisis de texto sirve para priorizar qué leer, no para reemplazar la lectura.
"""),
    L(14, 4, "14.4 Variables categóricas en el análisis", "lectura", r"""
### El tipo category
Una columna con pocas categorías repetidas (ciudad, canal, estado del pedido) ocupa mucho menos como `category`:
```
df["ciudad"] = df["ciudad"].astype("category")
```
Además permite **fijar el orden** de las categorías ordinales:
```
orden = pd.CategoricalDtype(["Bajo", "Medio", "Alto"], ordered=True)
df["nivel"] = df["nivel"].astype(orden)
df.sort_values("nivel")       # ordena Bajo < Medio < Alto, no alfabéticamente
```

### Categorías raras
Con cientos de valores (municipios, productos), muchos aparecen pocas veces. Para tablas y gráficas conviene agruparlos:
```
top = df["municipio"].value_counts().nlargest(10).index
df["municipio_agr"] = df["municipio"].where(df["municipio"].isin(top), "Otros")
```

### Codificar para modelos
Los modelos estadísticos necesitan números:
- **Variables indicadoras** (*one-hot*): una columna 0/1 por categoría. `pd.get_dummies(df["canal"], drop_first=True)`. Con `drop_first` se omite una categoría de referencia (necesario en regresión para evitar colinealidad perfecta).
- **Codificación ordinal:** 1, 2, 3 para categorías con orden real.
- **Codificación por frecuencia o por el promedio del objetivo:** para muchas categorías; la segunda exige cuidado con la fuga de información.

Nunca codifique como 1, 2, 3 una variable **sin orden** (Cali = 1, Bogotá = 2): un modelo interpretaría que Bogotá está "entre" Cali y la ciudad 3.

### Asociación entre categóricas
La tabla de contingencia con porcentajes por fila (Módulo 6) y la prueba χ² responden si dos variables categóricas están asociadas; la **V de Cramér** (entre 0 y 1) mide qué tan fuerte es la asociación, sin depender del tamaño de la muestra como el estadístico χ².
"""),
    L(14, 5, "14.5 Práctica: analizar comentarios de clientes", "practica", SETUP + r"""
### Enunciado
Tienda Caribe recibió comentarios de clientes por WhatsApp y por la web.
1. Normaliza el texto, elimina palabras vacías y calcula las palabras y bigramas más frecuentes.
2. Clasifica cada comentario por temas con expresiones regulares.
3. Calcula un puntaje de sentimiento con un léxico y manejo de negaciones, y evalúalo contra la etiqueta asignada por una persona.
4. Enmascara teléfonos y correos antes de compartir la base.

```python
import re
import unicodedata
from collections import Counter
import pandas as pd

c = pd.DataFrame({"texto": [
    "Excelente café, llegó rápido y bien empacado", "El domicilio se demoró dos horas, muy mal servicio",
    "Precios buenos pero la atención fue grosera", "Me encantó, el asesor fue muy amable. Escríbanme al 3001234567",
    "No llegó el pedido completo, faltó el detergente", "Todo perfecto, volveré a comprar",
    "El café estaba vencido, pésima calidad", "Muy caro para lo que ofrecen",
    "Buena atención y entrega rápida", "No fue buena la experiencia, el pedido llegó tarde",
    "Productos frescos y buen precio", "Nunca respondieron mi reclamo, escribí a ana.perez@correo.com",
    "La entrega fue puntual y el domiciliario muy amable", "Malísimo, me cobraron dos veces",
    "Buen servicio, aunque el empaque llegó roto", "Excelente atención del asesor por WhatsApp",
    "Los snacks llegaron aplastados, mal empaque", "Rápido y económico, recomendado",
    "No me gustó, el producto no era el que pedí", "Muy buena calidad del café, precio justo"],
    "etiqueta": ["pos", "neg", "neg", "pos", "neg", "pos", "neg", "neg", "pos", "neg", "pos", "neg", "pos", "neg", "pos", "pos", "neg", "pos", "neg", "pos"]})

def normalizar(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9@\.\s]", " ", t)
vacias = set("el la los las de del y a en por para que se me mi fue muy lo es un una al con pero aunque era estaba".split())
tokens = c["texto"].map(normalizar).str.split()
palabras = [w for ts in tokens for w in ts if w not in vacias and not w.isdigit() and "@" not in w]
print("Palabras más frecuentes:", Counter(palabras).most_common(8))
bigramas = Counter(b for ts in tokens for b in zip(ts, ts[1:]) if not set(b) & vacias)
print("Bigramas más frecuentes:", [" ".join(b) for b, _ in bigramas.most_common(5)])

temas = {"entrega": r"lleg|entreg|domicil|demor|tarde|rapid|puntual", "atención": r"atenci|asesor|amabl|groser|respond",
         "precio": r"precio|caro|economic|cobr", "producto": r"cafe|calidad|vencid|fresc|snack|producto|empaque|detergente"}
norm = c["texto"].map(normalizar)
for t, patron in temas.items():
    c[t] = norm.str.contains(patron)
print("\nComentarios por tema:", c[list(temas)].sum().to_dict())

lexico = {"excelente": 2, "encanto": 2, "perfecto": 2, "buen": 1, "buena": 1, "buenos": 1, "bien": 1, "amable": 1, "rapido": 1, "rapida": 1,
          "fresco": 1, "frescos": 1, "puntual": 1, "recomendado": 1, "economico": 1, "justo": 1, "volvere": 1, "gusto": 1,
          "mal": -1, "malisimo": -2, "pesima": -2, "grosera": -2, "demoro": -1, "tarde": -1, "vencido": -2, "caro": -1,
          "roto": -1, "aplastados": -1, "falto": -1, "reclamo": -1, "cobraron": -1}
negadores = {"no", "nunca", "sin"}
def puntaje(ts):
    s = 0
    for i, w in enumerate(ts):
        v = lexico.get(w, 0)
        if v and i > 0 and ts[i - 1] in negadores:
            v = -v
        s += v
    if s == 0 and ts and ts[0] in negadores:
        s = -1
    return s
c["puntaje"] = tokens.map(puntaje)
c["predicho"] = c["puntaje"].map(lambda s: "pos" if s > 0 else "neg")
print("\nMatriz de confusión (filas = etiqueta humana):\n", pd.crosstab(c["etiqueta"], c["predicho"]))
print(f"Exactitud: {(c['etiqueta'] == c['predicho']).mean():.0%}")
print("Errores:", c.loc[c["etiqueta"] != c["predicho"], "texto"].tolist())

c["texto_publico"] = (c["texto"].str.replace(r"3\d{9}", "[TELÉFONO]", regex=True)
                      .str.replace(r"[\w\.-]+@[\w\.-]+\.\w+", "[CORREO]", regex=True))
print("\nEnmascarados:", c.loc[c["texto"] != c["texto_publico"], "texto_publico"].tolist())
print("\nSentimiento medio por tema:", {t: round(float(c.loc[c[t], "puntaje"].mean()), 2) for t in temas})
```

**Interpretación:** después de quitar las palabras vacías, las más frecuentes ("llegó", "no", "café", "atención", "buena") ya sugieren los temas, y los bigramas capturan expresiones como "excelente café" o "llegó rápido". La entrega es el tema más mencionado (9 de 20 comentarios), seguida del producto. El léxico con manejo de negaciones acierta en 90% de los casos frente a la etiqueta humana, y sus dos errores son instructivos: "Buen servicio, aunque el empaque llegó roto" suma +1 y −1 y queda en cero (la persona lo leyó como positivo), y en "No me gustó" la negación no se detecta porque entre "no" y "gustó" está la palabra "me". Una ventana de negación de dos o tres palabras corregiría el segundo. El enmascaramiento reemplaza el teléfono y el correo antes de compartir la base. Por tema, la atención tiene el sentimiento más positivo y el producto el más bajo: ahí conviene leer los comentarios uno por uno. Con 20 comentarios esto es solo un ejemplo; las conclusiones requieren cientos.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("Las palabras vacías (stopwords) se eliminan porque:", ["Son errores", "Aparecen en todo y no distinguen temas", "Son nombres propios", "Ocupan memoria"], 1, ""),
        Q("TF-IDF da más peso a las palabras:", ["Más comunes en todos los textos", "Frecuentes en un documento pero raras en el conjunto", "Más largas", "Con tilde"], 1, ""),
        Q("Una limitación del sentimiento por léxico es:", ["Que necesita miles de ejemplos etiquetados", "Que no entiende bien el contexto ni la ironía", "Que no es transparente", "Que es muy costoso"], 1, ""),
        Q("Codificar ciudades como 1, 2, 3 en un modelo es un error porque:", ["Ocupa memoria", "Impone un orden que no existe", "No es reproducible", "Es ilegal"], 1, ""),
        Q("Antes de compartir una base de comentarios conviene:", ["Traducirla", "Enmascarar teléfonos, correos y otros datos personales", "Quitar las tildes", "Ordenarla"], 1, ""),
    ]),
])

MODULES = [M12, M13, M14]
