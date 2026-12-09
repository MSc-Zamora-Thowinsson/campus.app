"""Nivel avanzado (I): Módulos 12 a 14."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 12. DATOS DE PANEL
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12 (Avanzado): Datos de Panel", [
    L(12, 1, "12.1 Heterogeneidad no observada", "lectura", r"""
### El modelo de efectos no observados
$$y_{it} = \beta_0 + \beta_1 x_{it} + a_i + u_{it}, \qquad i = 1, \dots, N;\; t = 1, \dots, T$$
- $a_i$: **efecto individual** (heterogeneidad no observada) constante en el tiempo: habilidad, cultura de una empresa, geografía de un municipio.
- $u_{it}$: error idiosincrático que cambia con el tiempo.

### El problema de MCO agrupado
Si se ignora $a_i$, el error compuesto es $v_{it} = a_i + u_{it}$. Si $a_i$ está correlacionado con $x_{it}$ (las personas más hábiles tienen más educación o se sindicalizan menos), MCO agrupado está **sesgado**: es el sesgo por variable omitida del Módulo 4, ahora con la ventaja de que el panel permite eliminar $a_i$.

### Ejemplo: prima salarial sindical (wagepan)
545 hombres jóvenes observados de 1980 a 1987 (Vella y Verbeek, 1998). MCO agrupado: estar sindicalizado se asocia con un salario 18,0% mayor. ¿Es causal, o los trabajadores sindicalizados difieren en características no observadas?

### Errores agrupados (clustered)
Las observaciones de un mismo individuo están correlacionadas en el tiempo (a través de $a_i$). Los errores estándar deben ser **robustos a la correlación dentro de cada individuo** (cluster), o la inferencia será demasiado optimista (Bertrand, Duflo y Mullainathan, 2004).
"""),
    L(12, 2, "12.2 Primeras diferencias y efectos fijos", "lectura", r"""
### Primeras diferencias (PD)
Restando el periodo anterior:
$$\Delta y_{it} = \beta_1 \Delta x_{it} + \Delta u_{it}$$
El efecto $a_i$ **desaparece** porque no cambia en el tiempo.

### Efectos fijos (transformación within)
Restando la media temporal de cada individuo:
$$y_{it} - \bar y_i = \beta_1 (x_{it} - \bar x_i) + (u_{it} - \bar u_i)$$
Equivale a incluir una dummy por individuo (MCVF, mínimos cuadrados con variables ficticias). Usa solo la variación **dentro** de cada individuo en el tiempo.

### Consecuencias
- $a_i$ puede estar correlacionado arbitrariamente con $x_{it}$: es la gran ventaja.
- No se pueden estimar efectos de variables **constantes** en el tiempo (sexo, raza, educación terminada antes del panel).
- Se pierde precisión si $x$ varía poco dentro de cada individuo.
- El error de medición puede agravarse al diferenciar.

### PD vs. EF
Con $T = 2$ son idénticos. Con $T > 2$, EF es más eficiente si $u_{it}$ no está autocorrelacionado; PD si $u_{it}$ sigue una caminata aleatoria.

### wagepan
Con efectos fijos individuales y de año, la prima sindical cae a **8,0%** y la de estar casado a 4,7%. Buena parte de la asociación agrupada se debía a diferencias no observadas entre trabajadores.
"""),
    L(12, 3, "12.3 Efectos aleatorios y la prueba de Hausman", "lectura", r"""
### Efectos aleatorios (EA)
Supone que $a_i$ **no está correlacionado** con ningún regresor. Entonces MCO agrupado es consistente pero ineficiente (errores correlacionados en el tiempo). EA aplica MCG con la transformación de cuasi-medias:
$$y_{it} - \theta\bar y_i = \beta_0(1 - \theta) + \beta_1(x_{it} - \theta\bar x_i) + (v_{it} - \theta\bar v_i)$$
$$\theta = 1 - \sqrt{\frac{\sigma_u^2}{\sigma_u^2 + T\sigma_a^2}}$$
- $\theta = 0$: MCO agrupado. $\theta \to 1$: efectos fijos.
- Permite estimar efectos de variables constantes en el tiempo.

### Prueba de Hausman (1978)
$H_0$: $a_i$ no correlacionado con los regresores (EA consistente y eficiente). Bajo $H_1$, solo EF es consistente. Se comparan los coeficientes de las variables que cambian en el tiempo:
$$H = (\hat\beta_{EF} - \hat\beta_{EA})'[\widehat{Var}(\hat\beta_{EF}) - \widehat{Var}(\hat\beta_{EA})]^{-1}(\hat\beta_{EF} - \hat\beta_{EA}) \sim \chi^2_k$$
En wagepan, $H = 37{,}0$ (p < 0,001): se rechaza EA y se prefieren los efectos fijos.

### Efectos aleatorios correlacionados (Mundlak, 1978)
Agregar las medias individuales $\bar x_i$ como regresores en EA reproduce los coeficientes de EF y permite probar la hipótesis de Hausman de forma robusta con una prueba de Wald.
"""),
    L(12, 4, "12.4 Temas avanzados de panel", "lectura", r"""
### Efectos fijos de dos vías
$$y_{it} = \beta x_{it} + a_i + \lambda_t + u_{it}$$
$\lambda_t$ (dummies de periodo) controla choques comunes a todos (ciclo económico, cambios de política nacional).

### Paneles dinámicos
Si se incluye $y_{i,t-1}$, la transformación within genera correlación con el error: el **sesgo de Nickell (1981)**, de orden $1/T$, importante en paneles cortos. Soluciones: estimadores GMM de Arellano y Bond (1991) y Blundell y Bond (1998), que usan rezagos más lejanos como instrumentos.

### Paneles no balanceados
Si faltan periodos para algunos individuos, EF sigue siendo válido siempre que la salida del panel (atrición) no esté relacionada con $u_{it}$.

### Agrupamiento (clustering) más allá del panel
Siempre que las observaciones compartan un choque común (estudiantes de un mismo colegio, hogares de un mismo municipio), los errores deben agruparse en ese nivel. Con pocos grupos (menos de 30–50) conviene usar el *wild cluster bootstrap* (Cameron, Gelbach y Miller, 2008).

### Datos de panel en Colombia
La ELCA (Universidad de los Andes), el panel de municipios del CEDE y los registros administrativos de empresas permiten aplicar estas técnicas a preguntas de política local.
"""),
    L(12, 5, "12.5 Práctica: la prima salarial sindical con datos de panel", "practica", SETUP + r"""
### Enunciado
Con `wagepan` (545 hombres, 1980–1987):
1. Estima la prima sindical con MCO agrupado (con errores agrupados por individuo).
2. Estima efectos aleatorios.
3. Estima efectos fijos de individuo y año.
4. Compara las estimaciones y discute qué implica la diferencia.

```python
import wooldridge as woo
from linearmodels.panel import PooledOLS, RandomEffects, PanelOLS

wp = woo.data("wagepan").set_index(["nr", "year"])
f = "lwage ~ 1 + educ + black + hisp + exper + expersq + married + union"

pool = PooledOLS.from_formula(f, wp).fit(cov_type="clustered", cluster_entity=True)
re = RandomEffects.from_formula(f, wp).fit()
fe = PanelOLS.from_formula("lwage ~ expersq + married + union + EntityEffects + TimeEffects",
                           wp, drop_absorbed=True).fit(cov_type="clustered", cluster_entity=True)

print("Agrupado:", round(pool.params["union"], 4))   # 0.1801
print("EA:", round(re.params["union"], 4))           # 0.1074
print("EF:", round(fe.params["union"], 4))           # 0.0800
print("EF casado:", round(fe.params["married"], 4))  # 0.0467
```

**Interpretación:** la prima sindical cae de 18% (agrupado) a 8% (efectos fijos). Los trabajadores sindicalizados tienen características no observadas asociadas a salarios más altos. La prueba de Hausman (H ≈ 37, p < 0,001) favorece efectos fijos. Nota: con efectos de año, el efecto lineal de la experiencia no se identifica, porque todos ganan un año de experiencia cada año.
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("La transformación de efectos fijos elimina:",
          ["El error idiosincrático", "El efecto individual constante en el tiempo", "Las variables que cambian en el tiempo", "La heterocedasticidad"], 1, ""),
        Q("Con efectos fijos NO se puede estimar el efecto de:",
          ["El estado civil", "El sexo del trabajador", "La afiliación sindical", "La experiencia al cuadrado"], 1, ""),
        Q("Efectos aleatorios es consistente solo si:",
          ["aᵢ está correlacionado con x", "aᵢ no está correlacionado con x", "T = 2", "Hay heterocedasticidad"], 1, ""),
        Q("Si la prueba de Hausman rechaza H₀, se prefiere:",
          ["Efectos aleatorios", "Efectos fijos", "MCO agrupado", "VI"], 1, ""),
        Q("Con T = 2, primeras diferencias y efectos fijos:",
          ["Dan resultados idénticos", "Siempre difieren", "No se pueden calcular", "Equivalen a EA"], 0, ""),
        Q("El sesgo de Nickell aparece en:",
          ["Paneles con rezago de y y T pequeño", "Cortes transversales", "Series de tiempo largas", "Modelos logit"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 13. MÁXIMA VEROSIMILITUD Y RESPUESTA LIMITADA
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13 (Avanzado): Máxima Verosimilitud y Modelos de Respuesta Limitada", [
    L(13, 1, "13.1 Estimación por máxima verosimilitud", "lectura", r"""
### La idea
Elegir los parámetros que hacen **más probable** la muestra observada. Con observaciones independientes y densidad $f(y_i \mid \mathbf{x}_i; \boldsymbol\theta)$:
$$\ell(\boldsymbol\theta) = \sum_{i=1}^n \ln f(y_i \mid \mathbf{x}_i; \boldsymbol\theta) \qquad \hat{\boldsymbol\theta}_{MV} = \arg\max\ \ell(\boldsymbol\theta)$$

### Propiedades (bajo condiciones de regularidad)
Consistente, asintóticamente normal y **asintóticamente eficiente**: alcanza la cota de Cramér-Rao. En el modelo lineal con errores normales, MV coincide con MCO para los coeficientes.

### Las tres pruebas clásicas
| Prueba | Qué estima | Estadístico |
|---|---|---|
| Wald | Solo el modelo no restringido | Distancia de la estimación a la restricción |
| Razón de verosimilitud (LR) | Ambos modelos | $LR = 2(\ell_{nr} - \ell_r) \sim \chi^2_q$ |
| Multiplicador de Lagrange (LM) | Solo el restringido | Pendiente de la verosimilitud en la restricción |

Son asintóticamente equivalentes.

### Cuándo usar MV
Cuando la variable dependiente es binaria, de conteo, censurada o con selección: casos en que el modelo lineal es inadecuado.
"""),
    L(13, 2, "13.2 Logit y probit", "lectura", r"""
### Modelo de índice
$$P(y = 1 \mid \mathbf{x}) = G(\beta_0 + \mathbf{x}\boldsymbol\beta), \qquad 0 < G(z) < 1$$
- **Logit:** $G(z) = \dfrac{e^z}{1 + e^z}$ (función logística).
- **Probit:** $G(z) = \Phi(z)$ (normal estándar acumulada).

### Variable latente
Se puede derivar de $y^* = \beta_0 + \mathbf{x}\boldsymbol\beta + e$, con $y = 1$ si $y^* > 0$. Si $e$ es logística se obtiene logit; si es normal, probit.

### Estimación
Por máxima verosimilitud:
$$\ell(\boldsymbol\beta) = \sum_i \{y_i \ln G(\mathbf{x}_i\boldsymbol\beta) + (1 - y_i)\ln[1 - G(\mathbf{x}_i\boldsymbol\beta)]\}$$

### Los coeficientes no son efectos marginales
Los $\beta$ de logit y probit están en la escala del índice. Sus signos indican la dirección del efecto, pero sus magnitudes no son comparables entre sí: los coeficientes logit son aproximadamente 1,6 veces los de probit.

### Ejemplo (mroz, participación laboral)
Coeficiente de hijos menores de 6 años: logit −1,443; probit −0,868. Ninguno de los dos es directamente "−26 puntos porcentuales" como en el modelo de probabilidad lineal; para eso se calculan efectos marginales.
"""),
    L(13, 3, "13.3 Efectos marginales y bondad de ajuste", "lectura", r"""
### Efecto parcial de una variable continua
$$\frac{\partial P(y = 1 \mid \mathbf{x})}{\partial x_j} = g(\mathbf{x}\boldsymbol\beta)\,\beta_j$$
con $g = G'$. **Depende del punto** en que se evalúe.

### Dos formas de resumir
- **Efecto parcial en el promedio (PEA):** evaluado en $\bar{\mathbf{x}}$. Puede corresponder a una persona que no existe (por ejemplo, 0,3 hijos).
- **Efecto parcial promedio (APE):** se calcula el efecto para cada observación y se promedia. Es el más usado hoy.

### Variables binarias o discretas
Se calcula la diferencia de probabilidades: $G(\beta_0 + \beta_j \cdot 1 + \dots) - G(\beta_0 + \beta_j \cdot 0 + \dots)$, promediada en la muestra.

### mroz: comparación
| Modelo | Efecto de un hijo menor de 6 años |
|---|---|
| Probabilidad lineal | −0,262 |
| Logit (APE) | −0,258 |
| Probit (APE) | −0,261 |

Los efectos promedio son muy parecidos. Las diferencias aparecen en las predicciones cerca de 0 o 1.

### Bondad de ajuste
- **Pseudo R² de McFadden:** $1 - \ell_{nr}/\ell_0$. En el probit de mroz: 0,221.
- **Porcentaje correctamente predicho:** predecir 1 si $\hat p > 0{,}5$. En mroz: 73,4%. Puede ser engañoso si una clase domina.
"""),
    L(13, 4, "13.4 Otros modelos: Tobit, Poisson y selección muestral", "lectura", r"""
### Tobit: soluciones de esquina (Tobin, 1958)
Muchas variables tienen una masa en cero y valores positivos continuos: horas trabajadas, gasto en bienes durables, donaciones.
$$y^* = \mathbf{x}\boldsymbol\beta + u,\quad u \sim N(0, \sigma^2), \qquad y = \max(0, y^*)$$
MCO con toda la muestra o solo con los positivos es inconsistente. El Tobit se estima por MV; sus coeficientes son efectos sobre $y^*$, y hay que calcular efectos sobre $E(y \mid x)$ o $P(y > 0 \mid x)$.

### Poisson: datos de conteo
Número de hijos, de visitas médicas, de patentes:
$$E(y \mid \mathbf{x}) = \exp(\mathbf{x}\boldsymbol\beta)$$
$100\beta_j$ es aproximadamente el cambio porcentual en el conteo esperado. El estimador **cuasi-MV de Poisson** es consistente aunque la distribución no sea Poisson, siempre que la media esté bien especificada, si se usan errores robustos (Wooldridge, 2010). También es la opción preferida para modelos de gravedad del comercio con ceros (Santos Silva y Tenreyro, 2006).

### Selección muestral (Heckman, 1979)
Solo observamos salarios de quienes trabajan. Si la decisión de trabajar depende de factores no observados que también afectan el salario, MCO con trabajadores está sesgado. Procedimiento en dos etapas:
1. Probit de participación con **todas** las observaciones; se calcula la razón inversa de Mills $\hat\lambda$.
2. MCO del salario con los trabajadores, agregando $\hat\lambda$.

Para identificar de forma creíble se necesita una variable que afecte la participación y no el salario (por ejemplo, número de hijos pequeños o ingreso de otros miembros del hogar). Heckman recibió el Nobel en 2000 por estos aportes.

### Otros
Logit multinomial (elección de modo de transporte), probit ordenado (calificaciones de satisfacción), modelos de duración (tiempo en el desempleo).
"""),
    L(13, 5, "13.5 Práctica: logit, probit y efectos marginales", "practica", SETUP + r"""
### Enunciado
Con `mroz` (753 mujeres casadas):
1. Estima logit y probit de la participación laboral (`inlf`) con ingreso de otros miembros, educación, experiencia y su cuadrado, edad e hijos.
2. Calcula los efectos parciales promedio de `kidslt6` y `educ`.
3. Reporta el pseudo R² del probit y el porcentaje de aciertos.

```python
import wooldridge as woo
import statsmodels.formula.api as smf

m = woo.data("mroz")
f = "inlf ~ nwifeinc + educ + exper + I(exper**2) + age + kidslt6 + kidsge6"
lg = smf.logit(f, m).fit(disp=0)
pr = smf.probit(f, m).fit(disp=0)
print("Coef. kidslt6 logit:", round(lg.params["kidslt6"], 4), "| probit:", round(pr.params["kidslt6"], 4))

ape_l = lg.get_margeff(at="overall").summary_frame()
ape_p = pr.get_margeff(at="overall").summary_frame()
print("APE kidslt6 logit:", round(ape_l.loc["kidslt6", "dy/dx"], 4))    # -0.2578
print("APE kidslt6 probit:", round(ape_p.loc["kidslt6", "dy/dx"], 4))   # -0.2612
print("APE educ probit:", round(ape_p.loc["educ", "dy/dx"], 4))         # 0.0394
print("Pseudo R² probit:", round(pr.prsquared, 4))                       # 0.2206
print("% correcto:", round(((pr.predict() > 0.5) == m.inlf).mean(), 4)) # 0.7344
```

**Interpretación:** aunque los coeficientes de logit y probit difieren, los efectos promedio son casi idénticos entre sí y al modelo de probabilidad lineal (−0,26): un hijo menor de 6 años reduce la probabilidad de participar en unos 26 puntos porcentuales.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("El estimador de máxima verosimilitud elige los parámetros que:",
          ["Minimizan el R²", "Hacen más probable la muestra observada", "Igualan medias", "Minimizan la varianza de x"], 1, ""),
        Q("En un probit, el coeficiente βⱼ:",
          ["Es directamente el efecto marginal sobre la probabilidad", "Indica dirección, pero no es el efecto marginal",
           "Es una elasticidad", "Siempre es mayor que en logit"], 1, ""),
        Q("El efecto parcial promedio (APE) se obtiene:",
          ["Evaluando en la media de x", "Calculando el efecto para cada observación y promediando",
           "Con MCO", "Dividiendo β por 1,6"], 1, ""),
        Q("Un modelo Tobit es adecuado para:",
          ["Variables con muchos ceros y valores positivos continuos", "Conteos", "Elecciones múltiples", "Series de tiempo"], 0, ""),
        Q("El método de Heckman corrige:",
          ["Heterocedasticidad", "Sesgo de selección muestral", "Autocorrelación", "Multicolinealidad"], 1, ""),
        Q("La prueba LR compara:",
          ["Dos valores de la log-verosimilitud", "Dos R²", "Dos medias", "Dos varianzas"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14. INFERENCIA CAUSAL Y EVALUACIÓN DE IMPACTO
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14 (Avanzado): Inferencia Causal y Evaluación de Impacto", [
    L(14, 1, "14.1 Resultados potenciales y experimentos", "lectura", r"""
### El marco de resultados potenciales (Neyman, 1923; Rubin, 1974)
Cada persona tiene dos resultados: $Y_i(1)$ si recibe el tratamiento y $Y_i(0)$ si no. El efecto individual es $Y_i(1) - Y_i(0)$, pero **solo observamos uno** de los dos: es el problema fundamental de la inferencia causal (Holland, 1986).

### Parámetros
- **ATE** (efecto promedio): $E[Y(1) - Y(0)]$.
- **ATT** (efecto en los tratados): $E[Y(1) - Y(0) \mid D = 1]$.

### Sesgo de selección
$$\underbrace{E[Y \mid D=1] - E[Y \mid D=0]}_{\text{diferencia observada}} = \underbrace{ATT}_{\text{efecto}} + \underbrace{E[Y(0) \mid D=1] - E[Y(0) \mid D=0]}_{\text{sesgo de selección}}$$
Si quienes se inscriben en un programa de capacitación ya eran más motivados, la comparación simple sobreestima el efecto.

### Experimentos aleatorizados
La asignación aleatoria hace que $D$ sea independiente de $(Y(0), Y(1))$: el sesgo de selección es cero y la diferencia de medias estima el ATE. Banerjee, Duflo y Kremer recibieron el Nobel en 2019 por popularizar los experimentos de campo en economía del desarrollo. En Colombia, programas como Familias en Acción se evaluaron con diseños cuasi-experimentales.

### Diagramas causales
Los DAG ayudan a decidir qué controlar: los **confusores** se controlan; los **mediadores** y los **colisionadores** no.
"""),
    L(14, 2, "14.2 Diferencias en diferencias", "lectura", r"""
### El diseño
Dos grupos (tratado y control) y dos periodos (antes y después):
$$\hat\delta_{DD} = (\bar y_{T,\,desp} - \bar y_{T,\,antes}) - (\bar y_{C,\,desp} - \bar y_{C,\,antes})$$
Elimina diferencias permanentes entre grupos y cambios comunes en el tiempo.

### En regresión
$$y_{it} = \beta_0 + \beta_1\,tratado_i + \beta_2\,despues_t + \delta\,(tratado_i \times despues_t) + u_{it}$$

### Supuesto clave: tendencias paralelas
**Sin** el tratamiento, ambos grupos habrían evolucionado igual. No se puede probar directamente, pero se evalúa con:
- Tendencias **pre-tratamiento** (gráfico de eventos o *event study*).
- Pruebas placebo con fechas o grupos ficticios.

### Ejemplo: el incinerador de North Andover (kielmc)
Precios reales de viviendas cerca y lejos de un incinerador, antes (1978) y después (1981) del anuncio de su construcción (Kiel y McClain, 1995):
- Estimador DD simple: **−11.864** dólares (p = 0,11).
- Con controles de características de la vivienda: **−14.178** dólares (p = 0,005).

### Avances recientes
Con adopción escalonada (distintos grupos tratados en distintas fechas), el estimador de efectos fijos de dos vías puede estar sesgado si los efectos son heterogéneos en el tiempo (Goodman-Bacon, 2021; de Chaisemartin y D'Haultfœuille, 2020). Existen estimadores robustos como el de Callaway y Sant'Anna (2021).
"""),
    L(14, 3, "14.3 Regresión discontinua", "lectura", r"""
### El diseño (Thistlethwaite y Campbell, 1960)
El tratamiento se asigna según si una variable de puntaje (*running variable*) supera un umbral: un puntaje del Sisbén, una nota de corte para una beca, la edad para jubilarse.

### RD nítida (sharp)
$D = 1$ si $x \geq c$. Cerca del umbral, quienes quedan justo arriba y justo abajo son comparables; el salto en $E(y \mid x)$ en $x = c$ estima el efecto **local** del tratamiento:
$$\tau = \lim_{x \downarrow c} E(y \mid x) - \lim_{x \uparrow c} E(y \mid x)$$

### RD difusa (fuzzy)
Superar el umbral aumenta la probabilidad de tratamiento sin determinarla: se estima con VI, usando el umbral como instrumento.

### Estimación en la práctica
- **Regresión lineal local** a cada lado del umbral (no polinomios de grado alto; Gelman e Imbens, 2019).
- **Ancho de banda óptimo** e intervalos robustos (Calonico, Cattaneo y Titiunik, 2014; paquete `rdrobust`).

### Validación
1. **Prueba de manipulación:** no debe haber acumulación de observaciones justo arriba del umbral (McCrary, 2008).
2. **Balance:** las características previas no deben saltar en el umbral.
3. **Placebos:** no debe haber saltos en umbrales falsos.

Lee y Lemieux (2010) ofrecen una guía práctica completa.
"""),
    L(14, 4, "14.4 Emparejamiento, puntaje de propensión y control sintético", "lectura", r"""
### Selección en observables
Si, condicionado en $\mathbf{x}$, el tratamiento es como si fuera aleatorio (independencia condicional) y hay **soporte común** ($0 < P(D=1 \mid \mathbf{x}) < 1$), se puede estimar el efecto comparando unidades parecidas.

### Puntaje de propensión (Rosenbaum y Rubin, 1983)
$p(\mathbf{x}) = P(D = 1 \mid \mathbf{x})$. Basta comparar unidades con puntajes similares:
- **Emparejamiento:** a cada tratado se le asigna el control con puntaje más cercano.
- **Ponderación por probabilidad inversa (IPW):** se pondera por $1/\hat p$ y $1/(1 - \hat p)$.
- **Doblemente robusto:** combina regresión y ponderación; es consistente si alguno de los dos modelos está bien especificado.

**Limitación:** no corrige la selección en **no observables**. Es tan bueno como las variables disponibles.

### Control sintético (Abadie y Gardeazábal, 2003; Abadie, Diamond y Hainmueller, 2010)
Para una sola unidad tratada (un país, una región), se construye un "gemelo sintético" como promedio ponderado de unidades de control que reproduce la trayectoria pre-tratamiento. El efecto es la brecha después del tratamiento. Se ha usado para estudiar el costo del conflicto en el País Vasco y el efecto de leyes antitabaco en California.

### ¿Qué método usar?
| Situación | Método |
|---|---|
| Se puede aleatorizar | Experimento |
| Umbral de asignación | Regresión discontinua |
| Antes/después con grupo de comparación | Diferencias en diferencias |
| Una unidad tratada, muchos controles | Control sintético |
| Instrumento creíble | VI |
| Solo selección en observables | Emparejamiento / puntaje de propensión |
"""),
    L(14, 5, "14.5 Práctica: diferencias en diferencias con el incinerador", "practica", SETUP + r"""
### Enunciado
Con `kielmc` (precios de vivienda en North Andover, Massachusetts, 1978 y 1981):
1. Calcula las cuatro medias (cerca/lejos, antes/después) y el estimador DD a mano.
2. Estima la regresión DD con la interacción.
3. Agrega controles de características de la vivienda.

```python
import wooldridge as woo
import statsmodels.formula.api as smf

k = woo.data("kielmc")
medias = k.groupby(["nearinc", "y81"])["rprice"].mean().unstack()
print(medias.round(1))
dd = (medias.loc[1, 1] - medias.loc[1, 0]) - (medias.loc[0, 1] - medias.loc[0, 0])
print("DD a mano:", round(dd, 1))                                   # -11863.9

m = smf.ols("rprice ~ nearinc * y81", data=k).fit()
print("DD regresión:", round(m.params["nearinc:y81"], 1), "p =", round(m.pvalues["nearinc:y81"], 3))

mc = smf.ols("rprice ~ y81 + nearinc + y81nrinc + age + I(age**2) + intst + land + area + rooms + baths",
             data=k).fit()
print("DD con controles:", round(mc.params["y81nrinc"], 1), "p =", round(mc.pvalues["y81nrinc"], 4))   # -14177.9
```

**Interpretación:** las casas cerca del incinerador ya eran más baratas antes del anuncio; el DD elimina esa diferencia preexistente. El incinerador redujo el precio en unos 12.000–14.000 dólares de 1978. Con controles, la estimación es más precisa.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("El problema fundamental de la inferencia causal es que:",
          ["No hay datos", "Solo se observa uno de los dos resultados potenciales", "El R² es bajo", "Hay heterocedasticidad"], 1, ""),
        Q("La asignación aleatoria elimina:",
          ["El efecto del tratamiento", "El sesgo de selección", "La varianza", "La necesidad de datos"], 1, ""),
        Q("El supuesto clave de diferencias en diferencias es:",
          ["Tendencias paralelas", "Normalidad", "Homocedasticidad", "Instrumento fuerte"], 0, ""),
        Q("La regresión discontinua estima un efecto:",
          ["Para toda la población", "Local, cerca del umbral", "En los no tratados", "Siempre igual al ATE"], 1, ""),
        Q("El puntaje de propensión NO corrige:",
          ["Diferencias en variables observadas", "Selección en variables no observadas", "Falta de balance observable", "Nada"], 1, ""),
        Q("Para evaluar el efecto de una política en un solo departamento, con muchos departamentos de comparación, el método natural es:",
          ["Control sintético", "Logit", "Tobit", "MCO agrupado"], 0, ""),
    ]),
])

MODULES = [M12, M13, M14]
