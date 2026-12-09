"""Nivel avanzado (I): Módulos 12 a 14 (supervivencia, Cox y ensayos clínicos)."""
from ._helpers import lesson as L, quiz, Q, module
from .basico import SETUP

# ---------------------------------------------------------------------------
# MÓDULO 12
# ---------------------------------------------------------------------------
M12 = module(12, "Módulo 12 (Avanzado): Análisis de Supervivencia: Kaplan-Meier y Log-rank", [
    L(12, 1, "12.1 Datos de tiempo hasta el evento y censura", "lectura", r"""
### Cuándo se necesita
Cuando el desenlace no es solo **si** ocurre el evento, sino **cuándo**: tiempo hasta la muerte, la recaída de un cáncer, el rechazo de un trasplante, la reinfección, el alta hospitalaria. Comparar solo la proporción de muertos al final ignora que morir al mes no es lo mismo que morir a los cinco años.

### La censura
Al terminar un estudio, muchos pacientes **no** han tenido el evento: siguen vivos, se perdieron del seguimiento o se retiraron. Para ellos solo se sabe que el tiempo hasta el evento es **mayor** que el tiempo observado. Eso es la **censura por la derecha**.

| Paciente | Ingresó | Último contacto | Estado | Tiempo | Evento |
|---|---|---|---|---|---|
| A | Mes 0 | Mes 14 | Murió | 14 | 1 |
| B | Mes 3 | Mes 24 (fin del estudio) | Vivo | 21 | 0 (censurado) |
| C | Mes 6 | Mes 10 | Se mudó | 4 | 0 (censurado) |

### Por qué no se pueden ignorar los censurados
- **Excluirlos** desperdicia información y sesga los resultados hacia los peores casos (los que alcanzaron a morir).
- **Tratarlos como sobrevivientes al final** sobrestima la supervivencia.
- Los métodos de supervivencia usan su información **mientras estuvieron en observación**.

### El supuesto de censura no informativa
Se supone que los pacientes censurados tenían el mismo pronóstico que los que siguieron en el estudio. Se viola si, por ejemplo, los pacientes más enfermos abandonan el estudio porque no pueden asistir a los controles. Por eso los ensayos se esfuerzan por minimizar las pérdidas y reportan cuántas hubo y por qué.

### Dos funciones clave
- **Supervivencia** $S(t) = P(T > t)$: probabilidad de seguir libre del evento después del tiempo $t$.
- **Riesgo instantáneo** (*hazard*) $h(t)$: la tasa de ocurrencia del evento en el instante $t$ entre quienes llegaron vivos a ese momento. Es la base del modelo de Cox.
"""),
    L(12, 2, "12.2 El estimador de Kaplan-Meier", "lectura", r"""
### La idea (Kaplan y Meier, 1958)
La probabilidad de sobrevivir hasta $t$ es el producto de las probabilidades de sobrevivir cada momento en que ocurre una muerte, condicionadas a haber llegado vivo:
$$\hat{S}(t) = \prod_{t_i \le t}\left(1 - \frac{d_i}{n_i}\right)$$
donde $d_i$ son las muertes en el tiempo $t_i$ y $n_i$ los pacientes **en riesgo** justo antes (vivos y aún en observación). Los censurados salen del grupo en riesgo sin contar como muertes.

### Un ejemplo a mano
Seis pacientes con tiempos (meses): 3, 5+, 7, 7, 10+, 12 (el "+" indica censura).
| Tiempo | En riesgo | Muertes | $1 - d/n$ | $\hat{S}(t)$ |
|---|---|---|---|---|
| 3 | 6 | 1 | 5/6 | 0,833 |
| 5+ | — | (censura: sale) | — | 0,833 |
| 7 | 4 | 2 | 2/4 | 0,417 |
| 10+ | — | (censura: sale) | — | 0,417 |
| 12 | 1 | 1 | 0 | 0 |

### La curva
Es una función escalonada que baja solo cuando hay muertes. Las marcas verticales señalan los censurados. Debajo de la curva se recomienda mostrar el **número en riesgo** en varios momentos: con pocos pacientes en riesgo al final, la cola de la curva es muy imprecisa.

### Resúmenes
- **Mediana de supervivencia:** el tiempo en que $\hat{S}(t)$ cae a 0,5. Si la curva nunca baja de 0,5, la mediana "no se alcanzó".
- **Supervivencia a un tiempo fijo:** "la supervivencia a 5 años fue 68% (IC 95%: 61% a 74%)".
- **No** se usa la media del tiempo observado: con censura está sesgada.
"""),
    L(12, 3, "12.3 Comparar curvas: la prueba de log-rank", "lectura", r"""
### La pregunta
¿La supervivencia es distinta entre dos o más grupos (tratamiento frente a control, estadios del tumor)?

### La prueba de log-rank (Mantel, 1966; Peto y Peto, 1972)
En cada momento con muertes se construye una tabla 2 × 2 (grupo × murió/no murió entre los que estaban en riesgo) y se compara el número de muertes observadas en cada grupo con las **esperadas** si las curvas fueran iguales. Se suman en todo el seguimiento:
$$\chi^2 = \frac{(O_1 - E_1)^2}{\mathrm{Var}(O_1 - E_1)}$$
con $k - 1$ grados de libertad. Es, en esencia, un **Mantel-Haenszel en el tiempo** (Módulo 8).

### Qué detecta bien y qué no
- Es más potente cuando el efecto es **proporcional** en el tiempo (un grupo tiene consistentemente más riesgo).
- Pierde potencia si las curvas se **cruzan** (por ejemplo, la cirugía tiene más mortalidad temprana pero mejor supervivencia a largo plazo). Ahí conviene mirar la supervivencia a tiempos fijos o la **media restringida de supervivencia** (RMST): el área bajo la curva hasta un tiempo dado.

### Variantes
- **Wilcoxon (Breslow) o Peto-Peto:** dan más peso a las diferencias tempranas.
- **Log-rank estratificado:** compara grupos ajustando por un factor (centro, estadio).
- **Log-rank de tendencia:** para grupos ordenados (estadios I a IV).

### Reportar
El valor p de log-rank no dice **cuánto** difieren las curvas. Se acompaña de la mediana de cada grupo, la supervivencia a tiempos clínicamente relevantes y, sobre todo, del **hazard ratio** con su IC (Módulo 13).
"""),
    L(12, 4, "12.4 Errores frecuentes en análisis de supervivencia", "lectura", r"""
### Sesgo del tiempo inmortal
Ocurre cuando se clasifica a los pacientes por algo que pasa **después** del inicio del seguimiento. Ejemplo clásico: comparar la supervivencia de quienes recibieron un trasplante con la de quienes no, contando el tiempo desde la entrada a la lista de espera. Los trasplantados tuvieron que **sobrevivir** hasta recibir el órgano: ese tiempo "inmortal" les da una ventaja artificial. Lo mismo ocurre con los "respondedores" a la quimioterapia o con los usuarios de un medicamento que se empieza a tomar durante el seguimiento (Suissa, 2008).

La solución es tratar la exposición como **variable dependiente del tiempo** o usar un **análisis de hito** (*landmark*): fijar un momento y clasificar a los pacientes según su estado en ese momento.

### Definir mal el tiempo cero
El inicio del seguimiento debe ser el mismo momento clínico para todos (el diagnóstico, la aleatorización, la cirugía). Mezclar orígenes distintos produce comparaciones inválidas.

### Censurar las muertes por otras causas como si fueran pérdidas
Si interesa la muerte por cáncer y un paciente muere de un infarto, no es un censurado común: ya **no puede** morir por el cáncer. Tratarlo como censura sobrestima la incidencia acumulada del evento de interés. Es el problema de los **riesgos competitivos** (Módulo 13).

### Dicotomizar el tiempo
"Mortalidad a 30 días" como desenlace binario es válido solo si todos fueron seguidos al menos 30 días. Con censura antes de ese tiempo, se necesitan métodos de supervivencia.

### Ignorar el número en riesgo
Una caída brusca al final de la curva de Kaplan-Meier con tres pacientes en riesgo no significa nada. Mostrar la tabla de pacientes en riesgo es parte de las recomendaciones de reporte (Pocock, Clayton y Altman, 2002).
"""),
    L(12, 5, "12.5 Práctica: supervivencia tras el trasplante cardíaco", "practica", SETUP + r"""
### Enunciado
Con los datos `heart` de statsmodels (69 pacientes del programa de trasplante cardíaco de Stanford: tiempo de supervivencia en días, indicador de muerte y edad):
1. Describe el seguimiento: muertes y censurados.
2. Estima la curva de Kaplan-Meier global y la mediana de supervivencia con su IC.
3. Compara la supervivencia de pacientes de 50 años o más con la de los menores de 50 (medianas y log-rank).
4. Grafica las curvas.

```python
import numpy as np
import statsmodels.api as sm
from statsmodels.duration.survfunc import SurvfuncRight, survdiff
import matplotlib.pyplot as plt

d = sm.datasets.heart.load_pandas().data
print(f"Pacientes: {len(d)} | muertes: {int(d.censors.sum())} | censurados: {int((d.censors == 0).sum())}")

sf = SurvfuncRight(d.survival, d.censors)
lo, hi = sf.quantile_ci(0.5)
print(f"Mediana de supervivencia global: {sf.quantile(0.5):.0f} días | IC 95% ({lo:.0f}; {hi:.0f})")
for t in [30, 180, 365]:
    i = np.searchsorted(sf.surv_times, t, side="right") - 1
    print(f"  Supervivencia a {t} días: {sf.surv_prob[i]:.3f}")

d["grupo"] = np.where(d.age >= 50, "50 años o más", "Menos de 50")
fig, ax = plt.subplots(figsize=(8, 4.5))
for g, x in d.groupby("grupo"):
    s = SurvfuncRight(x.survival, x.censors)
    print(f"{g}: n = {len(x)} | muertes = {int(x.censors.sum())} | mediana = {s.quantile(0.5):.0f} días")
    ax.step(np.r_[0, s.surv_times], np.r_[1, s.surv_prob], where="post", label=g)
chi2, p = survdiff(d.survival, d.censors, d.grupo)
print(f"Log-rank: χ² = {chi2:.2f} | p = {p:.4f}")
ax.set_xlabel("Días desde el ingreso"); ax.set_ylabel("Probabilidad de supervivencia")
ax.set_title("Kaplan-Meier por grupo de edad"); ax.legend()
plt.show()
```

**Interpretación:** 45 de los 69 pacientes murieron durante el seguimiento. La mediana global es de 228 días (unos 7,5 meses), con un IC muy amplio (de 65 a 730 días) por el tamaño pequeño de la muestra. Los pacientes de 50 años o más tienen una supervivencia mucho menor: su mediana es de 60 días frente a 551 en los menores, y la prueba de log-rank es significativa. Ojo con dos cosas: este análisis no distingue a los pacientes trasplantados de los que seguían en espera (el famoso ejemplo de sesgo del tiempo inmortal se construyó justamente con datos de este programa), y la edad puede estar asociada con otras condiciones que también afectan el pronóstico.
"""),
    quiz(12, 6, "Quiz Módulo 12", [
        Q("Un paciente que seguía vivo al terminar el estudio es:", ["Un evento", "Un censurado por la derecha", "Un dato faltante que se elimina", "Un caso perdido que se cuenta como muerte"], 1, ""),
        Q("En Kaplan-Meier, la curva baja únicamente cuando:", ["Hay una censura", "Ocurre un evento", "Pasa un mes", "Entra un paciente"], 1, ""),
        Q("Si la curva nunca baja de 0,5, la mediana de supervivencia:", ["Es cero", "No se alcanzó", "Es el máximo seguimiento", "Es 0,5"], 1, ""),
        Q("La prueba de log-rank pierde potencia cuando:", ["Hay censura", "Las curvas se cruzan", "Hay dos grupos", "El seguimiento es largo"], 1, ""),
        Q("Clasificar como 'tratados' a quienes empezaron el tratamiento durante el seguimiento produce:", ["Sesgo del tiempo inmortal", "Sesgo de publicación", "Colinealidad", "Sobredispersión"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 13
# ---------------------------------------------------------------------------
M13 = module(13, "Módulo 13 (Avanzado): Regresión de Cox y Riesgos Competitivos", [
    L(13, 1, "13.1 El modelo de riesgos proporcionales de Cox", "lectura", r"""
### El modelo (Cox, 1972)
$$h(t \mid X) = h_0(t)\,\exp(\beta_1 X_1 + \cdots + \beta_k X_k)$$
- $h_0(t)$ es el riesgo basal, que **no** se especifica: puede tener cualquier forma. Por eso el modelo es **semiparamétrico** y tan flexible.
- $e^{\beta_j}$ es el **hazard ratio (HR)**: cuántas veces se multiplica el riesgo instantáneo del evento por cada unidad de $X_j$, manteniendo constantes las demás variables.

### Interpretación
| HR | Lectura |
|---|---|
| HR = 0,70 para el tratamiento | En cualquier momento, el riesgo de muerte de los tratados es 30% menor que el de los controles |
| HR = 1,056 por año de edad | Cada año adicional aumenta el riesgo instantáneo en 5,6%; 10 años, $1{,}056^{10} = 1{,}72$ veces |
| HR = 2,1 para el estadio III frente al I | El riesgo es más del doble |

### El HR no es un RR
El HR compara **tasas instantáneas**, no proporciones acumuladas. Un HR de 0,5 no significa que la mitad de los tratados muere: significa que, en cada momento, los tratados mueren a la mitad de la velocidad. En términos de la mediana, si el riesgo es aproximadamente constante, la mediana de los tratados será el doble.

### Estimación
Por **verosimilitud parcial**: en cada momento en que alguien muere, el modelo compara el perfil de quien murió con el de todos los que estaban en riesgo. Solo importa el **orden** de los eventos, no los tiempos exactos.

### Ajuste y número de eventos
Igual que en la regresión logística, la información está en los **eventos**: se recomiendan al menos 10 a 20 eventos por cada parámetro. Con 45 muertes, un modelo con 3 o 4 variables es razonable; con 15, no.
"""),
    L(13, 2, "13.2 El supuesto de riesgos proporcionales", "lectura", r"""
### Qué supone el modelo
Que el HR es **constante** en el tiempo: si el tratamiento reduce el riesgo a la mitad, lo hace igual al mes y a los cinco años. Las curvas de $\ln[-\ln S(t)]$ de los grupos deben ser aproximadamente **paralelas**.

### Cuándo suele fallar
- **Cirugía frente a tratamiento médico:** más riesgo al inicio (complicaciones de la cirugía), menos después.
- **Efectos que se agotan:** una vacuna con inmunidad que disminuye.
- **Inmunoterapias en cáncer:** el efecto tarda meses en aparecer, y las curvas se separan tarde.

### Cómo evaluarlo
| Método | Qué buscar |
|---|---|
| Gráfico $\ln[-\ln S(t)]$ frente a $\ln t$ | Líneas paralelas |
| **Residuos de Schoenfeld** frente al tiempo | Sin tendencia (correlación cercana a cero) |
| Prueba de Grambsch y Therneau (1994) | Valor p no significativo |
| Interacción de la variable con el tiempo | Coeficiente no significativo |

### Qué hacer si no se cumple
- **Estratificar** por esa variable (si no es la de interés): cada estrato tiene su propio riesgo basal.
- Incluir una **interacción con el tiempo** y reportar HR distintos por periodos (por ejemplo, el primer año y después).
- Reportar la **media restringida de supervivencia (RMST)**, que no depende del supuesto y es fácil de comunicar: "los tratados vivieron en promedio 4,2 meses más durante los primeros 3 años".

Un HR "promedio" cuando el efecto cambia de dirección en el tiempo puede ser engañoso, incluso cercano a 1.
"""),
    L(13, 3, "13.3 Variables dependientes del tiempo y riesgos competitivos", "lectura", r"""
### Covariables dependientes del tiempo
Algunas variables cambian durante el seguimiento: recibir un trasplante, empezar un medicamento, el valor de la creatinina. Se modelan dividiendo el seguimiento de cada paciente en intervalos con el valor vigente en cada uno. Así se corrige el **sesgo del tiempo inmortal** (Módulo 12): el paciente aporta tiempo como "no trasplantado" hasta el día del trasplante y como "trasplantado" después.

### Riesgos competitivos
Un paciente puede tener un evento que **impide** el de interés: en un estudio de muerte por cáncer de próstata, muchos hombres mayores mueren antes por causas cardiovasculares.

### El problema con Kaplan-Meier
Si se censuran las muertes por otras causas, $1 - \hat{S}(t)$ estima la probabilidad de morir por cáncer **en un mundo hipotético donde nadie muriera de otra cosa**. Esa cifra **sobrestima** el riesgo real, a veces mucho en poblaciones mayores.

### Las herramientas correctas
| Pregunta | Método | Medida |
|---|---|---|
| ¿Qué proporción tendrá el evento en el mundo real? | **Incidencia acumulada** (Aalen-Johansen) | Probabilidad del evento teniendo en cuenta los competidores |
| ¿La exposición afecta la **tasa** del evento? (pregunta etiológica) | Cox de **riesgo específico por causa** | HR específico |
| ¿La exposición afecta la **probabilidad** del evento? (pronóstico) | **Fine y Gray** (1999) | HR de subdistribución |

Las guías recomiendan reportar ambos modelos (Austin, Lee y Fine, 2016), porque responden preguntas distintas.

### Ejemplo
En pacientes en diálisis, un tratamiento reduce la tasa de trasplante (HR específico) pero también reduce la mortalidad. Como los pacientes viven más, pueden acumular más trasplantes al final: el HR de subdistribución puede apuntar en la dirección contraria al específico. Ninguno está mal: responden preguntas diferentes.
"""),
    L(13, 4, "13.4 Modelos paramétricos, fragilidad y predicción de supervivencia", "lectura", r"""
### Modelos paramétricos
Si se especifica la forma del riesgo basal, se gana eficiencia y la posibilidad de **extrapolar** más allá del seguimiento (necesario en evaluaciones económicas de medicamentos):
| Distribución | Forma del riesgo |
|---|---|
| Exponencial | Constante |
| Weibull | Creciente o decreciente de forma monótona |
| Log-logística y lognormal | Sube y luego baja (en forma de joroba) |
| Gompertz | Crece exponencialmente (mortalidad en adultos mayores) |

Los modelos de **tiempo de vida acelerado** expresan el efecto como un factor que **alarga** o **acorta** el tiempo: "el tratamiento multiplica el tiempo hasta la recaída por 1,4", lo cual a veces es más intuitivo que un HR.

### Modelos de fragilidad
Si los pacientes están agrupados (en hospitales) o tienen eventos repetidos (varias hospitalizaciones), se agrega un efecto aleatorio, la **fragilidad**, que capta la heterogeneidad no medida: es el equivalente en supervivencia de los modelos mixtos.

### Predicción individual
El modelo de Cox permite estimar la curva de supervivencia de un paciente concreto según sus características. Para evaluarlo como modelo de predicción:
- **Índice C de Harrell:** la probabilidad de que, de dos pacientes, el que muere primero tenga el mayor riesgo predicho. Es la extensión del AUC a datos censurados.
- **Calibración** a un horizonte fijo (por ejemplo, 5 años).

### Aprendizaje automático
Hay bosques aleatorios de supervivencia y redes neuronales con censura. Las revisiones sistemáticas muestran que, con datos clínicos tabulares, rara vez superan con claridad a un Cox bien especificado (Christodoulou et al., 2019, para el caso de desenlaces binarios), y son más difíciles de interpretar y calibrar.
"""),
    L(13, 5, "13.5 Práctica: modelo de Cox para la supervivencia", "practica", SETUP + r"""
### Enunciado
Con los datos `heart`:
1. Ajusta un modelo de Cox con la edad como predictora. Reporta el HR por año y por 10 años con su IC.
2. Ajusta un Cox con el grupo de edad (50 o más) y compáralo con el log-rank de 12.5.
3. Evalúa el supuesto de riesgos proporcionales con los residuos de Schoenfeld.
4. Calcula el índice C de Harrell.

```python
import numpy as np
import statsmodels.api as sm
from scipy import stats

d = sm.datasets.heart.load_pandas().data
d["mayor50"] = (d.age >= 50).astype(int)

m = sm.PHReg.from_formula("survival ~ age", d, status=d.censors.values).fit()
hr, (lo, hi) = np.exp(m.params[0]), np.exp(m.conf_int()[0])
print(f"HR por año de edad = {hr:.3f} | IC 95% ({lo:.3f}; {hi:.3f}) | p = {m.pvalues[0]:.4f}")
print(f"HR por 10 años     = {hr ** 10:.2f} | IC 95% ({lo ** 10:.2f}; {hi ** 10:.2f})")

g = sm.PHReg.from_formula("survival ~ mayor50", d, status=d.censors.values).fit()
lo, hi = np.exp(g.conf_int()[0])
print(f"HR (50 años o más frente a menos) = {np.exp(g.params[0]):.2f} | IC 95% ({lo:.2f}; {hi:.2f}) | p = {g.pvalues[0]:.4f}")

r = m.schoenfeld_residuals[:, 0]
ok = ~np.isnan(r)
rho = stats.spearmanr(np.log(d.survival[ok]), r[ok])
print(f"Schoenfeld: correlación con ln(tiempo) = {rho.statistic:.3f} | p = {rho.pvalue:.3f}")

riesgo = d.age.values
t, e = d.survival.values, d.censors.values
conc = comp = 0
for i in range(len(t)):
    if e[i] == 1:
        for j in range(len(t)):
            if t[j] > t[i]:
                comp += 1
                conc += 1 if riesgo[i] > riesgo[j] else 0.5 if riesgo[i] == riesgo[j] else 0
print(f"Índice C de Harrell = {conc / comp:.3f} | pares comparables: {comp}")
```

**Interpretación:** cada año de edad aumenta el riesgo instantáneo de muerte en algo más de 5%; 10 años de edad lo multiplican por cerca de 1,7. Los pacientes de 50 años o más tienen un HR cercano a 2,5, coherente con el log-rank de 12.5. Los residuos de Schoenfeld no muestran tendencia con el tiempo, así que el supuesto de riesgos proporcionales es razonable. El índice C ronda 0,6: la edad sola discrimina poco, como era de esperar con una sola variable. Con solo 45 muertes, un modelo con muchas más variables estaría sobreajustado.
"""),
    quiz(13, 6, "Quiz Módulo 13", [
        Q("Un HR de 0,75 para el tratamiento significa:", ["El 75% de los tratados sobrevive", "El riesgo instantáneo de los tratados es 25% menor", "Los tratados viven 75% más", "El tratamiento es inútil"], 1, ""),
        Q("Si el HR por año es 1,05, el HR por 10 años es aproximadamente:", ["1,5", "1,63", "10,5", "0,5"], 1, "1,05^10 = 1,63."),
        Q("Los residuos de Schoenfeld se usan para evaluar:", ["La censura", "El supuesto de riesgos proporcionales", "La colinealidad", "El tamaño de muestra"], 1, ""),
        Q("Con riesgos competitivos, 1 − Kaplan-Meier (censurando los competidores):", ["Es correcto", "Sobrestima la incidencia acumulada real", "La subestima", "Es igual a Fine-Gray"], 1, ""),
        Q("El índice C de Harrell es la extensión a datos censurados de:", ["El R²", "El AUC", "El valor p", "El OR"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 14
# ---------------------------------------------------------------------------
M14 = module(14, "Módulo 14 (Avanzado): Diseño y Análisis de Ensayos Clínicos", [
    L(14, 1, "14.1 Fases del desarrollo y diseños de ensayos", "lectura", r"""
### Fases del desarrollo de un medicamento
| Fase | Participantes | Objetivo principal |
|---|---|---|
| I | 20 a 80, a menudo voluntarios sanos | Seguridad, dosis, farmacocinética |
| II | 100 a 300 pacientes | Eficacia preliminar y dosis óptima |
| III | Cientos a miles | Confirmar eficacia y seguridad frente al estándar o placebo |
| IV | Población general | Farmacovigilancia después de la aprobación |

### Diseños
- **Paralelo:** cada paciente recibe un solo tratamiento. El más común.
- **Cruzado** (*crossover*): cada paciente recibe ambos tratamientos en periodos separados por un periodo de lavado. Muy eficiente para enfermedades crónicas estables (hipertensión, asma), inválido si la enfermedad se cura o si hay efecto residual.
- **Factorial:** evalúa dos intervenciones a la vez (aspirina sí/no y betacaroteno sí/no en el Physicians' Health Study).
- **Por conglomerados:** se aleatorizan hospitales, escuelas o comunidades. Necesario cuando la intervención es grupal o hay contaminación entre pacientes; requiere más participantes (efecto de diseño, Módulo 6).
- **Escalonado** (*stepped wedge*): todos los conglomerados reciben la intervención, en momentos aleatorios.
- **Adaptativos y de plataforma:** permiten modificar el ensayo según los datos acumulados con reglas previas (RECOVERY y SOLIDARITY evaluaron varios tratamientos de COVID-19 en una misma plataforma).

### Ensayos explicativos y pragmáticos
- **Explicativo:** ¿funciona en condiciones ideales? Pacientes muy seleccionados, adherencia estricta.
- **Pragmático:** ¿funciona en la práctica real? Pacientes comunes, atención habitual. La herramienta PRECIS-2 ayuda a ubicar un ensayo en ese espectro.
"""),
    L(14, 2, "14.2 Aleatorización, ocultamiento y enmascaramiento", "lectura", r"""
### Por qué aleatorizar
La aleatorización hace que los grupos sean comparables, en promedio, en **todas** las variables, medidas o no. Es lo único que elimina la confusión por diseño (Módulo 8).

### Métodos
| Método | Ventaja | Riesgo |
|---|---|---|
| Simple (lanzar una moneda) | Totalmente impredecible | Grupos desbalanceados con muestras pequeñas |
| **Por bloques** (por ejemplo, de 4: AABB, ABAB…) | Grupos balanceados en todo momento | Si el tamaño del bloque se conoce, la última asignación se puede adivinar; por eso se usan **bloques de tamaño variable** |
| **Estratificada** | Balancea factores pronósticos clave (centro, estadio) | Muchos estratos fragmentan los bloques |
| **Minimización** | Balancea muchos factores con muestras pequeñas | Menos aleatoria; requiere un componente al azar |

### Ocultamiento de la secuencia
Quien incluye al paciente **no debe saber** qué tratamiento le tocará. Si lo sabe, puede incluir o excluir pacientes según su juicio y romper la aleatorización. Se logra con sistemas centralizados (por teléfono o en línea) o sobres opacos sellados y numerados. Los ensayos con ocultamiento inadecuado exageran los efectos (Schulz et al., 1995).

### Enmascaramiento (cegamiento)
Ocultar el tratamiento asignado a pacientes, tratantes, evaluadores del desenlace y analistas. Es más importante cuanto más subjetivo es el desenlace (dolor, calidad de vida). Cuando no es posible cegar a pacientes y tratantes (cirugía frente a fisioterapia), al menos se puede cegar al **evaluador** del desenlace.

CONSORT recomienda describir exactamente **quién** estuvo enmascarado, en lugar de usar términos ambiguos como "doble ciego".
"""),
    L(14, 3, "14.3 Análisis por intención de tratar y desenlaces", "lectura", r"""
### Intención de tratar (ITT)
Se analiza a cada paciente en el grupo al que fue **asignado**, sin importar si tomó el tratamiento, lo abandonó o recibió el otro. Es el análisis principal de los ensayos de superioridad porque:
- Preserva la comparabilidad creada por la aleatorización.
- Responde la pregunta práctica: ¿qué pasa si se **ofrece** este tratamiento?

### Por protocolo (PP)
Solo incluye a los pacientes que cumplieron el protocolo. Parece "más puro", pero rompe la aleatorización: quienes abandonan suelen ser distintos (más enfermos, con más efectos adversos). En el ensayo del Coronary Drug Project (1980), los pacientes adherentes al **placebo** tuvieron mucha menor mortalidad que los no adherentes: la adherencia es un marcador de mejor pronóstico, no de efecto del fármaco.

En ensayos de **no inferioridad**, el ITT puede sesgar hacia la igualdad, por lo que se presentan ambos análisis y la conclusión debe ser coherente en los dos.

### Desenlaces
- **Primario:** uno solo, definido antes de empezar, en el que se basa el tamaño de muestra.
- **Secundarios:** exploratorios o de apoyo.
- **Compuestos** (muerte, infarto o ictus): aumentan el número de eventos, pero si el efecto se concentra en el componente menos grave, pueden dar una imagen engañosa.
- **Sustitutos** (Módulo 2): requieren validación.

### Análisis intermedios y detención temprana
Revisar los datos repetidamente aumenta el error tipo I. Los ensayos usan reglas de detención previas (O'Brien-Fleming, que exige evidencia muy fuerte al inicio) bajo supervisión de un **comité independiente de monitoreo de datos y seguridad**. Los ensayos detenidos temprano por beneficio tienden a exagerar el efecto (Bassler et al., 2010).

### Registro previo
Los ensayos deben registrarse antes de incluir al primer paciente (ClinicalTrials.gov, registro de la OMS), con el desenlace primario declarado. Así se detecta el **cambio de desenlace** y la publicación selectiva.
"""),
    L(14, 4, "14.4 CONSORT 2025: cómo reportar un ensayo clínico", "lectura", r"""
### Qué es CONSORT
*Consolidated Standards of Reporting Trials*: una guía que indica qué información mínima debe contener el informe de un ensayo aleatorizado. La versión vigente es **CONSORT 2025** (Hopewell et al., publicada simultáneamente en BMJ, JAMA, Lancet, Nature Medicine y PLOS Medicine en abril de 2025), que reemplazó a CONSORT 2010.

### Estructura
- Una **lista de 30 ítems** organizada por secciones: título y resumen, introducción, métodos, resultados y discusión, más una sección de **ciencia abierta**.
- Un **diagrama de flujo** de los participantes: evaluados para elegibilidad, excluidos (y por qué), aleatorizados, asignados a cada grupo, que recibieron la intervención, perdidos en el seguimiento y analizados.

### Novedades principales frente a 2010
- Sección nueva de **ciencia abierta**: registro del ensayo, acceso al protocolo y al plan de análisis estadístico, disponibilidad de los datos, financiación y conflictos de interés.
- Más detalle sobre **daños** (efectos adversos), sobre la **participación de pacientes y del público** en el diseño, y sobre cómo se manejaron los datos faltantes.
- Integración de elementos de extensiones anteriores (daños, resúmenes, resultados).
- La guía hermana **SPIRIT 2025** indica qué debe contener el **protocolo** del ensayo.

### Extensiones
Existen extensiones para ensayos por conglomerados, de no inferioridad, cruzados, pragmáticos, con intervenciones no farmacológicas y con inteligencia artificial (CONSORT-AI), entre otras. Algunas están en proceso de actualización para alinearse con la versión 2025.

### Guías hermanas de la red EQUATOR
| Tipo de estudio | Guía |
|---|---|
| Observacional | STROBE |
| Pruebas diagnósticas | STARD |
| Revisiones sistemáticas | PRISMA 2020 |
| Modelos de predicción | TRIPOD+AI |
| Protocolos de ensayos | SPIRIT 2025 |
"""),
    L(14, 5, "14.5 Práctica: aleatorización por bloques e intención de tratar", "practica", SETUP + r"""
### Enunciado
1. Genera una secuencia de aleatorización por bloques de tamaño variable (4 y 6) para 60 pacientes y verifica el balance.
2. Calcula el tamaño de muestra para un ensayo que espera reducir la mortalidad de 30% a 20% (α = 0,05, potencia 90%, 15% de pérdidas).
3. Simula un ensayo de 2.000 pacientes donde el tratamiento **no tiene efecto**, pero los pacientes más graves abandonan con más frecuencia el tratamiento activo (por efectos adversos). Compara el análisis por intención de tratar con el análisis por protocolo.

```python
import numpy as np
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize, proportions_ztest

rng = np.random.default_rng(2025)
seq = []
while len(seq) < 60:
    b = rng.choice([4, 6])
    bloque = ["A"] * (b // 2) + ["B"] * (b // 2)
    seq += list(rng.permutation(bloque))
seq = seq[:60]
print("Primeras 20 asignaciones:", "".join(seq[:20]))
print(f"A: {seq.count('A')} | B: {seq.count('B')} | máximo desbalance acumulado: {max(abs(seq[:i].count('A') - seq[:i].count('B')) for i in range(1, 61))}")

n = NormalIndPower().solve_power(proportion_effectsize(0.30, 0.20), alpha=0.05, power=0.9)
print(f"\nn por grupo: {np.ceil(n):.0f} | con 15% de pérdidas: {np.ceil(n / 0.85):.0f}")

N = 2000
grave = rng.binomial(1, 0.4, N)
asignado = rng.permutation(np.repeat([1, 0], N // 2))
p_muerte = 0.08 + 0.35 * grave                                    # el tratamiento no cambia nada
muere = rng.binomial(1, p_muerte)
abandona = (asignado == 1) & (rng.random(N) < np.where(grave == 1, 0.60, 0.05))

def compara(mask, etiqueta):
    t, c = muere[mask & (asignado == 1)], muere[mask & (asignado == 0)]
    z, p = proportions_ztest([t.sum(), c.sum()], [len(t), len(c)])
    print(f"{etiqueta:16s}: mortalidad tratados = {t.mean():.3f} (n = {len(t)}) | control = {c.mean():.3f} (n = {len(c)}) | RR = {t.mean() / c.mean():.2f} | p = {p:.4f}")

print()
compara(np.ones(N, bool), "Intención tratar")
compara(~abandona, "Por protocolo")
```

**Interpretación:** los bloques de tamaño variable mantienen los grupos balanceados en todo momento (el desbalance acumulado no pasa de 2 pacientes; el 31 frente a 29 final se debe a que el último bloque quedó cortado en el paciente 60) sin que la secuencia sea predecible. Para pasar de 30% a 20% de mortalidad con 90% de potencia se necesitan 391 pacientes por grupo, y 460 contando 15% de pérdidas. En la simulación, el tratamiento no tiene ningún efecto: el análisis por intención de tratar lo refleja (RR de 0,91, no significativo). El análisis por protocolo, en cambio, excluye a los 274 pacientes que abandonaron el tratamiento activo, la mayoría graves, y "fabrica" un beneficio de 37% con un valor p diminuto: los tratados que quedan son, en promedio, menos graves que los controles. Es la razón por la que el ITT es el análisis principal.
"""),
    quiz(14, 6, "Quiz Módulo 14", [
        Q("El ocultamiento de la secuencia de aleatorización busca:", ["Que el paciente no sepa qué recibe", "Que quien incluye pacientes no pueda prever la asignación", "Balancear los grupos", "Reducir el tamaño de muestra"], 1, ""),
        Q("En el análisis por intención de tratar se analiza a cada paciente:", ["Según el tratamiento que realmente tomó", "Según el grupo al que fue asignado", "Solo si completó el estudio", "Solo si tuvo el evento"], 1, ""),
        Q("La lista de verificación de CONSORT 2025 tiene:", ["25 ítems", "30 ítems", "22 ítems", "27 ítems"], 1, ""),
        Q("Los bloques de tamaño variable se usan para:", ["Aumentar la potencia", "Evitar que la última asignación del bloque sea predecible", "Estratificar", "Cegar al paciente"], 1, ""),
        Q("Un ensayo cruzado no es adecuado cuando:", ["La enfermedad es crónica y estable", "El tratamiento puede curar la enfermedad", "Hay un periodo de lavado", "Los pacientes son pocos"], 1, ""),
    ]),
])

MODULES = [M12, M13, M14]
