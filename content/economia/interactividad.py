"""Capa pedagógica de cada lección.

- hook:   situación o pregunta detonante que abre la lección.
- check:  pregunta de comprobación inmediata al terminar la lectura.
- widget: laboratorio interactivo (ver simuladores.py).
- retos:  respuestas numéricas verificables en las prácticas.
"""
from ._helpers import Q


def R(label, answer, tol=0.01, hint=""):
    return {"label": label, "answer": answer, "tol": tol, "hint": hint}


META = {
    # ------------------------------------------------------------------ M1
    "m01_l01": {
        "hook": "Tienes 24 horas al día y un sueldo fijo. ¿Cómo decides entre dormir, estudiar, trabajar horas extra o salir con amigos? Acabas de resolver un problema económico.",
        "check": Q("¿Cuál de estas preguntas es de macroeconomía?",
                   ["¿Cuánto cobra una peluquería en Barranquilla?", "¿Por qué subió la inflación en Colombia?",
                    "¿Cuántos trabajadores contrata una panadería?", "¿Cuánto café compra un hogar?"], 1,
                   "La inflación es una variable agregada de toda la economía."),
    },
    "m01_l02": {
        "hook": "Pagaste la boleta de una película y a los 20 minutos es aburridísima. ¿Te quedas porque ya pagaste?",
        "check": Q("Ya pagaste 30.000 por un curso que no te sirve. ¿Cómo debe influir ese pago en tu decisión de seguir asistiendo?",
                   ["Debe pesar mucho: ya lo pagaste", "No debe influir: es un costo hundido",
                    "Debes asistir el doble", "Debes pedir otro curso igual"], 1,
                   "Lo que ya no se puede recuperar no cambia los beneficios ni costos futuros."),
    },
    "m01_l03": {
        "hook": "Si Colombia pusiera a todos sus trabajadores a producir café, ¿cuántas flores dejaría de producir? ¿Siempre se sacrificaría la misma cantidad?",
        "check": Q("Si la FPP se desplaza hacia afuera, lo más probable es que:",
                   ["Aumentó el desempleo", "Mejoró la tecnología o aumentaron los recursos",
                    "Se produce en un punto ineficiente", "Subió el costo de oportunidad"], 1, ""),
        "widget": "fpp",
    },
    "m01_l04": {
        "hook": "Un abogado escribe en el computador más rápido que su asistente. ¿Debería hacer él mismo todos los documentos?",
        "check": Q("María hace 6 tortas o 3 camisas por hora; Juan, 2 tortas o 2 camisas. ¿Quién tiene ventaja comparativa en camisas?",
                   ["María", "Juan", "Ninguno", "Ambos"], 1,
                   "C.O. de una camisa: María 2 tortas, Juan 1 torta. Juan sacrifica menos."),
        "widget": "ventaja",
    },
    "m01_l05": {
        "hook": "Cuando pagas un tinto en la esquina, ¿a dónde va ese dinero y cómo vuelve a tu bolsillo?",
        "check": Q("En el flujo circular, los salarios son un pago que va:",
                   ["De los hogares a las empresas por bienes", "De las empresas a los hogares por el trabajo",
                    "Del Estado al resto del mundo", "De los bancos al Estado"], 1, ""),
    },
    # ------------------------------------------------------------------ M2
    "m02_l01": {
        "hook": "En diciembre sube el precio de los pasajes aéreos y aun así se venden más. ¿Se rompe la ley de la demanda?",
        "check": Q("Si sube el precio del café, la demanda de azúcar (complemento):",
                   ["Se desplaza a la derecha", "Se desplaza a la izquierda", "No cambia", "Se mueve a lo largo de la curva"], 1,
                   "Es otro bien el que cambió de precio: se desplaza la curva del azúcar."),
    },
    "m02_l02": {
        "hook": "Llega el fenómeno de El Niño y los cultivos se secan. ¿Qué le pasa al precio del plátano y por qué?",
        "check": Q("Una nueva tecnología que abarata producir paneles solares:",
                   ["Reduce la oferta", "Aumenta la oferta", "Aumenta la demanda", "Mueve a lo largo de la oferta"], 1, ""),
    },
    "m02_l03": {
        "hook": "Cada diciembre los precios de la ropa suben y, sin embargo, las tiendas venden más. ¿Qué curva se movió?",
        "check": Q("Aumenta el ingreso de los hogares (bien normal) y al mismo tiempo mejora la tecnología de producción. ¿Qué pasa con la cantidad de equilibrio?",
                   ["Sube", "Baja", "Es ambigua", "No cambia"], 0,
                   "Ambos desplazamientos aumentan la cantidad; el precio es lo que queda ambiguo."),
        "widget": "oferta_demanda",
    },
    "m02_l04": {
        "hook": "Estabas dispuesto a pagar 80.000 por unos tenis y los conseguiste en 50.000. ¿Cómo se llama esa ganancia de 30.000?",
        "check": Q("Si el precio de mercado sube y la cantidad no cambia, el excedente del consumidor:",
                   ["Aumenta", "Disminuye", "No cambia", "Se convierte en recaudo"], 1, ""),
    },
    "m02_l05": {
        "hook": "Un alcalde fija un tope al arriendo para ayudar a los inquilinos. Cinco años después hay menos apartamentos en arriendo. ¿Qué pasó?",
        "check": Q("Un precio mínimo fijado por debajo del equilibrio:",
                   ["Genera excedente", "Genera escasez", "No tiene efecto", "Aumenta el recaudo"], 2,
                   "Solo es efectivo si está por encima del equilibrio."),
        "widget": "intervencion",
    },
    # ------------------------------------------------------------------ M3
    "m03_l01": {
        "hook": "Si la gasolina sube 10%, ¿dejas de usar el carro? ¿Y si sube 10% tu marca favorita de gaseosa?",
        "check": Q("¿Cuál bien tiene probablemente la demanda más inelástica?",
                   ["Una marca específica de jugo", "La insulina", "Un viaje a San Andrés", "Un televisor de 65 pulgadas"], 1,
                   "Es una necesidad sin sustitutos cercanos."),
    },
    "m03_l02": {
        "hook": "¿Por qué las aerolíneas hacen promociones de tiquetes y en cambio las empresas de servicios públicos casi nunca bajan las tarifas?",
        "check": Q("Una empresa baja su precio y su ingreso total sube. Su demanda es:",
                   ["Inelástica", "Elástica", "Unitaria", "Perfectamente inelástica"], 1, ""),
        "widget": "elasticidad",
    },
    "m03_l03": {
        "hook": "Cuando a una familia le va mejor, ¿compra más arroz o más restaurante?",
        "check": Q("Si sube el precio de la cerveza y aumentan las ventas de aguardiente, la elasticidad cruzada es:",
                   ["Negativa: complementos", "Positiva: sustitutos", "Cero", "Igual a 1"], 1, ""),
    },
    "m03_l04": {
        "hook": "Se propone un impuesto a las gaseosas para reducir la obesidad. ¿Qué elasticidad necesitarías conocer para saber si funcionará?",
        "check": Q("Si el objetivo de un impuesto es RECAUDAR con poca distorsión, conviene gravar bienes con demanda:",
                   ["Elástica", "Inelástica", "Unitaria", "Perfectamente elástica"], 1, ""),
    },
    # ------------------------------------------------------------------ M4
    "m04_l01": {
        "hook": "¿Prefieres 2 empanadas y 2 jugos o 4 empanadas sin jugo? Tu respuesta revela tus preferencias.",
        "check": Q("Si U(A) = 10 y U(B) = 20, con utilidad ordinal podemos afirmar que:",
                   ["B da el doble de satisfacción que A", "B se prefiere a A", "A se prefiere a B", "Son indiferentes"], 1,
                   "La utilidad ordinal solo indica orden, no intensidad."),
    },
    "m04_l02": {
        "hook": "Tienes 200.000 al mes para transporte y comida. Si sube el pasaje, ¿qué le pasa a lo que puedes comprar?",
        "check": Q("Si se duplican el ingreso y todos los precios al mismo tiempo, la restricción presupuestaria:",
                   ["Se desplaza hacia afuera", "Rota", "No cambia", "Se desplaza hacia adentro"], 2, ""),
    },
    "m04_l03": {
        "hook": "Si tienes 10 camisetas y ningún pantalón, ¿cuántas camisetas darías por un pantalón? ¿Y si ya tuvieras 5 pantalones?",
        "check": Q("Una TMS decreciente significa que:",
                   ["Las curvas de indiferencia son cóncavas",
                    "Mientras más x tengo, menos y estoy dispuesto a sacrificar por otra unidad de x",
                    "Los bienes son complementos perfectos", "La utilidad es cardinal"], 1, ""),
    },
    "m04_l04": {
        "hook": "Con un presupuesto fijo, ¿cómo sabes que estás sacándole el máximo a cada peso?",
        "check": Q("Con U = x^0,4 y^0,6 y un ingreso de 500, ¿qué proporción del ingreso se gasta en x?",
                   ["40%", "60%", "50%", "Depende de los precios"], 0, "En Cobb-Douglas la proporción del gasto es el exponente."),
        "widget": "consumidor",
    },
    "m04_l05": {
        "hook": "Cuando sube el precio del arroz, una familia muy pobre podría comprar MÁS arroz. ¿Cómo es posible?",
        "check": Q("Un bien inferior que NO es Giffen, ante una baja de su precio:",
                   ["Reduce su cantidad demandada", "Aumenta su cantidad demandada",
                    "No cambia", "Tiene efecto sustitución positivo"], 1, "El efecto sustitución domina al efecto ingreso."),
        "widget": "slutsky",
    },
    "m04_l06": {
        "hook": "¿Por qué el gimnasio cobra anualidad sabiendo que la mayoría deja de ir en febrero?",
        "check": Q("Afiliar automáticamente a los empleados a un plan de ahorro, con opción de salirse, es un ejemplo de:",
                   ["Impuesto pigouviano", "Nudge (empujón)", "Selección adversa", "Bien Giffen"], 1, ""),
    },
    # ------------------------------------------------------------------ M5
    "m05_l01": {
        "hook": "Una panadería con un solo horno contrata un tercer panadero. ¿Producirá tanto como el segundo?",
        "check": Q("Si el producto marginal es menor que el producto medio, el producto medio:",
                   ["Sube", "Baja", "Es máximo", "Es cero"], 1, ""),
    },
    "m05_l02": {
        "hook": "¿Por qué el costo por unidad de una fábrica baja al producir más… hasta que empieza a subir?",
        "check": Q("¿Qué curva siempre decrece a medida que aumenta la producción?",
                   ["Costo marginal", "Costo variable medio", "Costo fijo medio", "Costo total"], 2, ""),
        "widget": "costos",
    },
    "m05_l03": {
        "hook": "¿Por qué hay miles de peluquerías pero solo una empresa de acueducto en cada ciudad?",
        "check": Q("Si al duplicar todos los factores la producción se triplica, hay:",
                   ["Rendimientos decrecientes a escala", "Rendimientos constantes",
                    "Rendimientos crecientes a escala", "Rendimientos marginales decrecientes"], 2, ""),
    },
    "m05_l04": {
        "hook": "Tu negocio da ganancias contables de 3 millones al mes, pero renunciaste a un empleo de 4 millones. ¿Te va bien?",
        "check": Q("Un beneficio contable positivo y un beneficio económico negativo significan que:",
                   ["Debes expandirte", "Los recursos rendirían más en su mejor uso alternativo",
                    "Hay un error contable", "El negocio no paga impuestos"], 1, ""),
    },
    # ------------------------------------------------------------------ M6
    "m06_l01": {
        "hook": "Un cultivador de papa no puede subir su precio porque nadie le compraría. ¿Cuánto debe producir entonces?",
        "check": Q("Una empresa competitiva tiene P = 10, CTMe = 12 y CVMe = 8. En el corto plazo debe:",
                   ["Cerrar", "Producir, porque cubre los costos variables", "Subir el precio", "Duplicar la producción"], 1, ""),
    },
    "m06_l02": {
        "hook": "Si vender jugos de naranja en la playa da muchas ganancias este año, ¿qué pasará el próximo?",
        "check": Q("En el equilibrio de largo plazo de competencia perfecta, el beneficio económico es:",
                   ["Positivo", "Negativo", "Cero", "Igual al costo fijo"], 2, ""),
    },
    "m06_l03": {
        "hook": "Si fueras la única empresa que vende agua en una isla, ¿cobrarías el precio más alto posible?",
        "check": Q("Un monopolista con demanda P = 50 − Q y CMg = 10 produce:",
                   ["40", "20", "25", "10"], 1, "IMg = 50 − 2Q = 10 → Q = 20."),
        "widget": "monopolio",
    },
    "m06_l04": {
        "hook": "¿Por qué el cine cobra menos a estudiantes y adultos mayores?",
        "check": Q("En discriminación de tercer grado, paga más el grupo con demanda:",
                   ["Más elástica", "Más inelástica", "Unitaria", "Perfectamente elástica"], 1, ""),
    },
    "m06_l05": {
        "hook": "Hay decenas de cafés en tu barrio y, aun así, cada uno cobra distinto. ¿Por qué no se igualan los precios?",
        "check": Q("En competencia monopolística de largo plazo hay:",
                   ["Beneficios extraordinarios", "Exceso de capacidad", "Una sola empresa", "P = CMg"], 1, ""),
    },
    "m06_l06": {
        "hook": "Dos estaciones de gasolina, una frente a la otra. Si una baja el precio, ¿qué hace la otra?",
        "check": Q("¿Por qué el programa de delación debilita a los cárteles?",
                   ["Sube los precios", "Aumenta el incentivo a traicionar el acuerdo",
                    "Elimina la competencia", "Reduce las multas a todos"], 1, ""),
        "widget": "dilema",
    },
    # ------------------------------------------------------------------ M7
    "m07_l01": {
        "hook": "¿Por qué una empresa contrataría a un trabajador más si cada nuevo empleado aporta menos que el anterior?",
        "check": Q("Si sube el precio del producto que fabrica la empresa, su demanda de trabajo:",
                   ["Se desplaza a la derecha", "Se desplaza a la izquierda", "No cambia", "Se vuelve vertical"], 0, ""),
    },
    "m07_l02": {
        "hook": "¿Por qué un soldador en una plataforma petrolera gana más que uno en un taller de la ciudad?",
        "check": Q("Según la ecuación de Mincer, β₁ mide:",
                   ["El retorno a un año adicional de educación", "La experiencia", "El salario mínimo", "La informalidad"], 0, ""),
    },
    "m07_l03": {
        "hook": "Si sube el salario mínimo, ¿quién gana y quién podría perder en un país con alta informalidad?",
        "check": Q("En un mercado laboral con monopsonio, un salario mínimo moderado puede:",
                   ["Reducir siempre el empleo", "Aumentar a la vez el empleo y el salario",
                    "Eliminar la informalidad", "Bajar el salario"], 1, ""),
    },
    "m07_l04": {
        "hook": "Si el 10% más rico de un país gana la mitad de todo el ingreso, ¿cómo se ve eso en un gráfico?",
        "check": Q("Si la curva de Lorenz se aleja de la diagonal, el Gini:",
                   ["Baja", "Sube", "No cambia", "Se vuelve negativo"], 1, ""),
        "widget": "lorenz",
    },
    # ------------------------------------------------------------------ M8
    "m08_l01": {
        "hook": "Si se reparten 10 mangos y una persona se queda con todos, ¿es eso eficiente? ¿Es justo?",
        "check": Q("Una asignación es Pareto eficiente si:",
                   ["Todos tienen lo mismo", "No se puede mejorar a alguien sin empeorar a otro",
                    "Se maximiza el PIB", "El Estado no interviene"], 1, ""),
    },
    "m08_l02": {
        "hook": "Una fábrica vierte residuos al río Magdalena y los pescadores pierden su sustento. ¿Quién paga ese costo?",
        "check": Q("Un impuesto pigouviano óptimo es igual a:",
                   ["El precio de mercado", "El costo marginal externo en el óptimo", "El costo fijo", "Cero"], 1, ""),
        "widget": "externalidad",
    },
    "m08_l03": {
        "hook": "¿Por qué nadie vende alumbrado público puerta a puerta?",
        "check": Q("La sobrepesca en una ciénaga sin reglas es un ejemplo de:",
                   ["Bien público", "Tragedia de los comunes", "Monopolio natural", "Selección adversa"], 1, ""),
    },
    "m08_l04": {
        "hook": "¿Por qué un carro usado de tres meses se vende mucho más barato que uno nuevo, si está casi igual?",
        "check": Q("Un título universitario usado para mostrar habilidad al empleador es un ejemplo de:",
                   ["Riesgo moral", "Señalización", "Externalidad", "Impuesto"], 1, ""),
    },
    "m08_l05": {
        "hook": "Si el mercado falla, ¿el Estado siempre lo hace mejor?",
        "check": Q("Cuando una entidad reguladora termina sirviendo a los intereses de las empresas que regula, hablamos de:",
                   ["Captura regulatoria", "Equivalencia ricardiana", "Costo hundido", "Bien club"], 0, ""),
    },
    # ------------------------------------------------------------------ M9
    "m09_l01": {
        "hook": "¿Por qué Corea del Sur era más pobre que Colombia en los años sesenta y hoy es mucho más rica?",
        "check": Q("En el largo plazo, el producto depende principalmente de:",
                   ["La demanda agregada", "Los factores de producción y la tecnología", "La tasa de interés", "El tipo de cambio"], 1, ""),
    },
    "m09_l02": {
        "hook": "Si compras un carro usado o unas acciones, ¿aumenta el PIB?",
        "check": Q("Las remesas que una familia en Barranquilla recibe de un hijo en España se registran:",
                   ["En el PIB colombiano", "No en el PIB; son transferencias del exterior",
                    "En el consumo del gobierno", "En la inversión"], 1, ""),
    },
    "m09_l03": {
        "hook": "El PIB nominal de un país creció 12%. ¿Produjo 12% más? No necesariamente.",
        "check": Q("Si todos los precios se duplican y las cantidades no cambian:",
                   ["El PIB real se duplica", "El PIB nominal se duplica y el real no cambia",
                    "Ambos se duplican", "Ninguno cambia"], 1, ""),
        "widget": "pib",
    },
    "m09_l04": {
        "hook": "Tu abuelo ganaba un sueldo que hoy parece ridículo. ¿Era más pobre que tú?",
        "check": Q("Un salario sube 8% y la inflación es 5%. El salario real aumentó aproximadamente:",
                   ["13%", "8%", "3%", "5%"], 2, ""),
    },
    "m09_l05": {
        "hook": "Una persona dejó de buscar empleo porque se cansó. ¿Cuenta como desempleada?",
        "check": Q("Una persona desalentada que dejó de buscar trabajo:",
                   ["Es desocupada", "Está fuera de la fuerza de trabajo", "Es ocupada", "Es informal"], 1,
                   "Por eso la tasa de desempleo puede bajar sin que mejore el empleo."),
    },
    # ------------------------------------------------------------------ M10
    "m10_l01": {
        "hook": "Si un país crece 2% al año y otro 7%, ¿cuánto tarda cada uno en duplicar su ingreso?",
        "check": Q("Con un crecimiento de 5% anual, el ingreso se duplica en aproximadamente:",
                   ["5 años", "14 años", "35 años", "50 años"], 1, "70 / 5 = 14."),
        "widget": "regla70",
    },
    "m10_l02": {
        "hook": "Dos países con la misma cantidad de trabajadores y máquinas producen cosas muy distintas. ¿Qué los diferencia?",
        "check": Q("Si el PIB crece 4%, el capital 3%, el trabajo 2% y α = 1/3, la PTF creció aproximadamente:",
                   ["1,67%", "4%", "0%", "2,33%"], 0, "4 − (1/3)·3 − (2/3)·2 = 4 − 1 − 1,33 = 1,67."),
    },
    "m10_l03": {
        "hook": "Si un país ahorra más, ¿crecerá más rápido para siempre?",
        "check": Q("En el estado estacionario de Solow sin progreso técnico, el ingreso per cápita:",
                   ["Crece a la tasa de ahorro", "Es constante", "Crece a tasa n", "Cae"], 1, ""),
        "widget": "solow",
    },
    "m10_l04": {
        "hook": "Nogales (Arizona) y Nogales (Sonora) comparten geografía y cultura, pero no el ingreso. ¿Qué cambia al cruzar la frontera?",
        "check": Q("Que las ideas sean no rivales es clave en el modelo de:",
                   ["Solow (1956)", "Romer (1990)", "Keynes (1936)", "Phillips (1958)"], 1, ""),
    },
    # ------------------------------------------------------------------ M11
    "m11_l01": {
        "hook": "Tu ahorro en el banco termina financiando la casa de un desconocido. ¿Cómo ocurre eso?",
        "check": Q("Un fondo de pensiones es un ejemplo de:",
                   ["Financiación directa", "Intermediario financiero", "Banco central", "Mercado de bienes"], 1, ""),
    },
    "m11_l02": {
        "hook": "Si el gobierno gasta más de lo que recauda, ¿de dónde sale el dinero?",
        "check": Q("Si el ahorro privado es 20, T = 15 y G = 20, el ahorro nacional es:",
                   ["15", "20", "25", "35"], 0, "Ahorro público = −5; nacional = 20 − 5 = 15."),
    },
    "m11_l03": {
        "hook": "Si el gobierno pide prestado mucho dinero, ¿le queda menos a las empresas?",
        "check": Q("Un incentivo tributario a la inversión, en el mercado de fondos prestables:",
                   ["Baja r y la inversión", "Sube r y la inversión", "Baja el ahorro", "No tiene efecto"], 1, ""),
    },
    "m11_l04": {
        "hook": "¿Prefieres 1 millón hoy o 1,1 millones dentro de un año? Depende de la tasa de interés.",
        "check": Q("Si las tasas de interés de mercado bajan, el precio de los bonos ya emitidos:",
                   ["Sube", "Baja", "No cambia", "Se vuelve cero"], 0, ""),
        "widget": "bono",
    },
    # ------------------------------------------------------------------ M12
    "m12_l01": {
        "hook": "¿Por qué un papel de 50.000 pesos vale algo si fabricarlo cuesta casi nada?",
        "check": Q("¿Qué agregado incluye los CDT?",
                   ["Base monetaria", "M1", "M2", "Ninguno"], 2, ""),
    },
    "m12_l02": {
        "hook": "Depositas 1 millón en el banco y, sin imprimir un billete, la economía termina con más dinero. ¿Cómo?",
        "check": Q("Si aumenta la preferencia del público por el efectivo (c), el multiplicador monetario:",
                   ["Sube", "Baja", "No cambia", "Se vuelve infinito"], 1, ""),
        "widget": "multiplicador_monetario",
    },
    "m12_l03": {
        "hook": "En Zimbabue hubo billetes de 100 billones de dólares. ¿Por qué no simplemente imprimir dinero para que todos sean ricos?",
        "check": Q("Si M crece 15%, V es constante y Y crece 5%, la inflación aproximada es:",
                   ["20%", "10%", "15%", "5%"], 1, ""),
    },
    "m12_l04": {
        "hook": "Si los precios bajaran todos los meses, ¿comprarías hoy tu televisor o esperarías?",
        "check": Q("Un deudor con tasa fija se beneficia cuando la inflación resulta:",
                   ["Menor de lo esperado", "Mayor de lo esperado", "Igual a lo esperado", "Negativa"], 1, ""),
    },
    # ------------------------------------------------------------------ M13
    "m13_l01": {
        "hook": "En 2020 el PIB de Colombia cayó con fuerza y en 2021 rebotó. ¿Fue la economía la que cambió o solo la demanda?",
        "check": Q("¿Qué componente del gasto es el más volátil durante el ciclo?",
                   ["El consumo de servicios", "La inversión", "El gasto público", "Las transferencias"], 1, ""),
    },
    "m13_l02": {
        "hook": "El gobierno construye una vía de 100 mil millones. ¿Por qué el PIB podría subir más de 100 mil millones?",
        "check": Q("Si la propensión marginal a consumir es 0,9, el multiplicador del gasto es:",
                   ["0,9", "1,9", "9", "10"], 3, "1 / (1 − 0,9) = 10."),
        "widget": "multiplicador",
    },
    "m13_l03": {
        "hook": "Si el gobierno gasta más y el banco central sube las tasas al mismo tiempo, ¿qué gana la economía?",
        "check": Q("Un aumento de la oferta monetaria desplaza:",
                   ["La IS a la derecha", "La LM a la derecha", "La IS a la izquierda", "Ambas"], 1, ""),
        "widget": "islm",
    },
    "m13_l04": {
        "hook": "En 2022 subieron a la vez el precio del petróleo y los alimentos. ¿Por qué fue tan difícil bajar la inflación sin frenar la economía?",
        "check": Q("Ante una caída de la demanda agregada, si no hay política, en el largo plazo:",
                   ["El producto queda permanentemente bajo", "Bajan precios y salarios y el producto vuelve al potencial",
                    "Hay hiperinflación", "La OALP se desplaza"], 1, ""),
        "widget": "daoa",
    },
    # ------------------------------------------------------------------ M14
    "m14_l01": {
        "hook": "Cuando el Banco de la República sube su tasa, ¿por qué te cobran más por la tarjeta de crédito?",
        "check": Q("Con r* = 2, π* = 3, π = 5 y brecha = 0, la regla de Taylor recomienda una tasa de:",
                   ["7%", "8%", "5%", "10%"], 1, "2 + 5 + 0,5·2 + 0 = 8."),
        "widget": "taylor",
    },
    "m14_l02": {
        "hook": "Si el banco central promete baja inflación pero nadie le cree, ¿qué pasa con las expectativas?",
        "check": Q("Según Friedman y Phelps, mantener el desempleo por debajo de la tasa natural genera:",
                   ["Inflación estable", "Inflación creciente", "Deflación", "Más crecimiento permanente"], 1, ""),
        "widget": "phillips",
    },
    "m14_l03": {
        "hook": "Un país debe 55% de su PIB. ¿Es mucho o poco? Depende de r, g y del superávit primario.",
        "check": Q("Si g > r, con balance primario cero, la razón deuda/PIB tiende a:",
                   ["Crecer", "Caer", "Mantenerse", "Duplicarse"], 1, ""),
        "widget": "deuda",
    },
    "m14_l04": {
        "hook": "En 2020 los bancos centrales bajaron tasas a casi cero. ¿Qué pueden hacer cuando ya no pueden bajarlas más?",
        "check": Q("Comprar bonos a gran escala para bajar las tasas de largo plazo se conoce como:",
                   ["Encaje", "Expansión cuantitativa (QE)", "Regla fiscal", "Señoreaje"], 1, ""),
    },
    # ------------------------------------------------------------------ M15
    "m15_l01": {
        "hook": "Colombia compra más al mundo de lo que le vende. ¿Cómo paga la diferencia?",
        "check": Q("Las remesas de colombianos en el exterior se registran en:",
                   ["La cuenta financiera", "El ingreso secundario de la cuenta corriente",
                    "La cuenta de capital", "Las reservas"], 1, ""),
    },
    "m15_l02": {
        "hook": "El dólar pasó de 4.000 a 4.400 pesos. ¿Ganan o pierden los exportadores de flores?",
        "check": Q("Si el peso se deprecia 10%, la inflación local es 6% y la externa 2%, el tipo de cambio real se deprecia aproximadamente:",
                   ["10%", "6%", "18%", "2%"], 1, "10 + 2 − 6 = 6."),
        "widget": "tcr",
    },
    "m15_l03": {
        "hook": "¿Por qué Ecuador no puede bajar su tasa de interés para reactivar la economía?",
        "check": Q("Con tipo de cambio fijo y movilidad de capitales, la política monetaria es:",
                   ["Muy eficaz", "Ineficaz", "Inflacionaria siempre", "Igual que con tipo flexible"], 1, ""),
    },
    "m15_l04": {
        "hook": "Si Colombia pone un arancel a la ropa importada, ¿quién gana y quién pierde?",
        "check": Q("Un auge petrolero que aprecia el peso y perjudica a la industria es un caso de:",
                   ["Dumping", "Enfermedad holandesa", "Trilema", "PPA"], 1, ""),
        "widget": "arancel",
    },
    # ------------------------------------------------------------------ M16
    "m16_l01": {
        "hook": "Si tuvieras que explicarle a un inversionista extranjero la economía colombiana en 5 minutos, ¿qué datos le mostrarías?",
        "check": Q("¿Dónde se consulta la tasa de desempleo oficial de Colombia?",
                   ["Banco de la República", "DANE (GEIH)", "Superfinanciera", "CARF"], 1, ""),
    },
    "m16_l02": {
        "hook": "Un titular dice: 'la inflación bajó 1%'. ¿Bajaron los precios? Lee con cuidado.",
        "check": Q("Si la inflación anual pasa de 9% a 7%, la forma correcta de decirlo es:",
                   ["Bajó 2%", "Bajó 2 puntos porcentuales", "Los precios bajaron 2%", "Bajó 22%"], 1, ""),
    },
    "m16_l04": {
        "hook": "Un buen informe de coyuntura no es un listado de cifras: cuenta una historia con datos.",
        "check": Q("¿Qué afirmación es normativa y debe separarse en las recomendaciones?",
                   ["La inflación anual fue 5,2%", "El desempleo bajó 1 punto",
                    "El Banco de la República debería bajar su tasa", "La TRM promedió 4.100"], 2, ""),
    },

    # ------------------------------------------------------------------ PRÁCTICAS: retos
    "m01_l06": {"retos": [
        R("Costo de oportunidad de 1 kg de café en Colombia (m de tela)", 0.5),
        R("Costo de oportunidad de 1 m de tela en Ecuador (kg de café)", 1.0),
        R("Café que consume Colombia con comercio (kg)", 550, 0.5, "Produce 800 y entrega 250."),
    ]},
    "m02_l06": {"retos": [
        R("Precio de equilibrio", 20), R("Cantidad de equilibrio", 60),
        R("Precio que pagan los compradores con el impuesto", 24, 0.01, "Iguala 100 − 2P con −20 + 4(P − 6)."),
        R("Pérdida irrecuperable de eficiencia", 24, 0.01, "½ · t · ΔQ"),
    ]},
    "m03_l05": {"retos": [
        R("Elasticidad arco (con signo, 2 decimales)", -1.22, 0.01),
        R("Elasticidad puntual en P = 20 (2 decimales)", -0.67, 0.01),
        R("Precio de elasticidad unitaria", 25),
    ]},
    "m04_l07": {"retos": [
        R("x óptimo inicial", 25), R("x tras la subida del precio", 12.5),
        R("Efecto sustitución", -6.25, 0.01, "Calcula x con el ingreso compensado M' = 150."),
    ]},
    "m05_l05": {"retos": [
        R("Cantidad que minimiza el CTMe", 10), R("CTMe mínimo", 30), R("CMg en q = 5", 20),
    ]},
    "m06_l07": {"retos": [
        R("Cantidad del monopolista", 40), R("Precio del monopolista", 60),
        R("Pérdida irrecuperable del monopolio", 800),
        R("Precio en Cournot con 2 empresas (2 decimales)", 46.67, 0.01, "q_i = (a − c)/3"),
    ]},
    "m07_l05": {"retos": [
        R("Coeficiente de Gini (3 decimales)", 0.506, 0.002),
        R("Razón Q5/Q1 (2 decimales)", 13.33, 0.01),
    ]},
    "m08_l06": {"retos": [
        R("Cantidad de mercado", 45), R("Cantidad socialmente óptima", 35),
        R("Pérdida de eficiencia", 100), R("Impuesto pigouviano por unidad", 20),
    ]},
    "m09_l06": {"retos": [
        R("PIB nominal 2021", 605), R("PIB real 2021 (precios 2020)", 440),
        R("Deflactor 2021", 137.5), R("Tasa de desempleo (%)", 10),
    ]},
    "m10_l05": {"retos": [
        R("k* (3 decimales)", 8.505, 0.002), R("y* (3 decimales)", 2.041, 0.002),
        R("Años para duplicar con g = 3,5%", 20),
    ]},
    "m11_l05": {"retos": [
        R("Tasa real exacta (%), 2 decimales", 5.71, 0.01),
        R("Precio del bono (pesos, sin decimales)", 926082, 2),
        R("Inversión desplazada", 30),
    ]},
    "m12_l05": {"retos": [
        R("Multiplicador monetario (3 decimales)", 3.788, 0.002),
        R("Inflación predicha (%)", 9), R("Tasa nominal predicha (%)", 12),
    ]},
    "m13_l05": {"retos": [
        R("ΔY cuando G sube 10 (c = 0,8)", 50), R("Y de equilibrio IS-LM inicial", 1350),
        R("r de equilibrio IS-LM inicial", 3.5), R("Y con G = 200", 1550),
    ]},
    "m14_l05": {"retos": [
        R("Tasa de Taylor (%)", 9),
        R("Superávit primario estabilizador (% del PIB, 2 decimales)", 0.53, 0.01),
    ]},
    "m15_l05": {"retos": [
        R("Depreciación real (%), 2 decimales", 6.86, 0.01),
        R("Importaciones con arancel", 40), R("Recaudo del arancel", 400), R("Pérdida neta de bienestar", 100),
    ]},
    "m16_l03": {"retos": []},
}


# ----------------------------------------------------------------------------
# Figuras dentro de las lecturas: {lección: {encabezado de la sección: [figuras]}}
# ----------------------------------------------------------------------------
FIGS = {
    "m01_l03": {"Definición": ["fpp_construccion"]},
    "m01_l04": {"Ejemplo": ["ventaja_fpp"]},
    "m01_l05": {"El diagrama de flujo circular": ["flujo_circular"]},
    "m02_l01": {"Ley de la demanda": ["demanda_construccion"],
                "Movimiento a lo largo vs. desplazamiento de la curva": ["demanda_mov_desp"],
                "Demanda de mercado": ["demanda_mercado"]},
    "m02_l02": {"Ley de la oferta": ["oferta_construccion"], "Determinantes de la oferta": ["oferta_desplazamiento"]},
    "m02_l03": {"Ejemplo": ["equilibrio_excesos"], "Estática comparativa": ["estatica_comparativa"]},
    "m02_l04": {"Ejemplo (con las curvas de 2.3)": ["excedentes"]},
    "m02_l05": {"Precio máximo": ["precio_maximo"], "Precio mínimo": ["precio_minimo"],
                "Impuestos": ["impuesto", "incidencia"], "Subsidios": ["subsidio"]},
    "m03_l01": {"Elasticidad puntual": ["elasticidad_lineal"], "Clasificación": ["elasticidad_extremos"]},
    "m03_l02": {"Ingreso total (IT)": ["ingreso_total"], "Aplicación: la paradoja de la buena cosecha": ["cosecha"]},
    "m03_l03": {"Elasticidad precio de la oferta": ["oferta_cp_lp"]},
    "m04_l01": {"Utilidad marginal": ["utilidad"]},
    "m04_l02": {"Cambios en la restricción": ["restriccion"]},
    "m04_l03": {"Tasa marginal de sustitución": ["curvas_indiferencia"]},
    "m04_l04": {"Condición de tangencia": ["optimo"]},
    "m04_l05": {"Descomposición del cambio en la demanda": ["slutsky_grafico"]},
    "m05_l01": {"Relación PMg–PMe": ["producto"]},
    "m05_l02": {"Formas de las curvas": ["costos_cp"]},
    "m05_l03": {"Minimización de costos": ["isocuanta"], "Curva de costo medio de largo plazo": ["cmelp"]},
    "m06_l01": {"Decisión de cierre temporal": ["empresa_competitiva"]},
    "m06_l02": {"Equilibrio de largo plazo": ["competencia_lp"]},
    "m06_l03": {"Regla de maximización": ["monopolio_grafico"]},
    "m06_l04": {"Discriminación de precios": ["discriminacion"], "Opciones de regulación": ["monopolio_natural"]},
    "m06_l05": {"Largo plazo": ["comp_monopolistica"]},
    "m06_l06": {"Modelos clásicos": ["cournot_reaccion"]},
    "m07_l01": {"Regla de contratación": ["demanda_trabajo"]},
    "m07_l02": {"Oferta de trabajo individual": ["oferta_trabajo"]},
    "m07_l03": {"Monopsonio": ["monopsonio"], "Salario mínimo": ["salario_minimo"]},
    "m07_l04": {"Coeficiente de Gini": ["lorenz_fig"]},
    "m08_l01": {"Eficiencia de Pareto": ["edgeworth"]},
    "m08_l02": {"Análisis": ["externalidad_negativa", "externalidad_positiva"]},
    "m08_l03": {"Bienes públicos y el problema del polizón": ["bien_publico"]},
    "m10_l01": {"Regla del 70": ["crecimiento_compuesto"]},
    "m10_l02": {"Función de producción agregada": ["funcion_produccion_agregada"]},
    "m10_l03": {"Estado estacionario": ["solow_diagrama"], "Regla de oro": ["regla_oro"]},
    "m11_l03": {"Efecto desplazamiento": ["fondos_prestables"]},
    "m11_l04": {"Valor presente": ["bono_precio"]},
    "m12_l01": {"Demanda de dinero": ["mercado_dinero"]},
    "m13_l01": {"Brecha del producto": ["ciclo"]},
    "m13_l02": {"Multiplicadores": ["cruz_keynesiana"]},
    "m13_l03": {"Efectos de la política": ["is_lm"]},
    "m13_l04": {"Choques": ["da_oa"]},
    "m14_l01": {"Regla de Taylor": ["taylor_fig"]},
    "m14_l02": {"La crítica de Friedman y Phelps": ["phillips"]},
    "m14_l03": {"Dinámica de la deuda pública": ["deuda_tray"]},
    "m15_l02": {"Tipo de cambio nominal": ["mercado_divisas"]},
    "m15_l03": {"Tipo de cambio flexible": ["mundell_fleming"]},
    "m15_l04": {"Instrumentos de política comercial": ["arancel_fig"]},
}

for _k, _v in FIGS.items():
    META.setdefault(_k, {})["figs"] = _v
