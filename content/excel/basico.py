"""Nivel básico: Módulos 1 a 5 (entorno y referencias, funciones básicas, lógica, búsquedas, tablas y validación)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, NOMINA, TIENDA

# ---------------------------------------------------------------------------
# MÓDULO 1
# ---------------------------------------------------------------------------
M1 = module(1, "Módulo 1 (Básico): El Entorno de Excel, los Datos y las Referencias", [
    L(1, 1, "1.1 Libros, hojas, celdas y la cinta de opciones", "lectura", r"""
### La estructura
- Un **libro** es el archivo (.xlsx). Contiene **hojas**.
- Una **hoja** es una cuadrícula de 1.048.576 filas por 16.384 columnas (de la A a la XFD).
- Una **celda** es la intersección de una columna y una fila: **B3** es la columna B, fila 3.
- Un **rango** es un bloque de celdas: **A1:D10**.

### Las partes de la ventana
| Elemento | Para qué sirve |
|---|---|
| Cinta de opciones | Pestañas (Inicio, Insertar, Fórmulas, Datos…) con todos los comandos |
| Cuadro de nombres | Muestra la celda activa; permite ir a una celda o a un rango con nombre |
| Barra de fórmulas | Muestra el contenido **real** de la celda (la fórmula, no el resultado) |
| Barra de estado | Suma, promedio y conteo instantáneos de lo seleccionado |
| Pestañas de hojas | Cambiar, insertar, renombrar y colorear hojas |

### Lo que se ve frente a lo que hay
Una celda puede **mostrar** 13% y **contener** 0,1278; mostrar "5-mar" y contener el número 45721. La barra de fórmulas dice siempre la verdad. Muchos errores de los informes nacen de confiar en lo que se ve.

### Atajos que ahorran horas
| Atajo | Acción |
|---|---|
| Ctrl + flecha | Ir al final de un bloque de datos |
| Ctrl + Mayús + flecha | Seleccionar hasta el final del bloque |
| Ctrl + T | Convertir un rango en tabla |
| F4 | Alternar referencias relativas y absolutas mientras se escribe una fórmula |
| Ctrl + ; | Fecha de hoy (valor fijo) |
| Alt + = | Autosuma |
| F2 | Editar la celda |
| Ctrl + Z / Ctrl + Y | Deshacer / rehacer |

### Excel, versiones y nube
Microsoft 365 (suscripción) recibe funciones nuevas cada mes; Excel 2021 y 2024 (licencia perpetua) quedan con las funciones del año en que salieron. Este curso indica cuándo una función solo existe en Microsoft 365. Excel para la web es gratuito con una cuenta Microsoft y tiene casi todas las funciones, pero no las macros VBA.
"""),
    L(1, 2, "1.2 Tipos de datos: números, texto, fechas y lógicos", "lectura", r"""
### Cuatro tipos básicos
| Tipo | Ejemplo | Alineación por defecto |
|---|---|---|
| Número | 1250000 | Derecha |
| Texto | Barranquilla, 08001 (si se escribe como texto) | Izquierda |
| Fecha y hora | 15/03/2026 9:30 | Derecha (son números) |
| Lógico | VERDADERO, FALSO | Centro |

La alineación es una pista rápida: un número alineado a la izquierda probablemente es **texto con apariencia de número**, y no sumará.

### Las fechas son números
Excel guarda cada fecha como el número de días transcurridos desde el 1 de enero de 1900: el 1 de enero de 2026 es **46023**. Las horas son fracciones de día: las 18:00 son 0,75. Por eso:
- Restar dos fechas da los días entre ellas.
- Sumar 30 a una fecha da la fecha 30 días después.
- Si una "fecha" no se puede restar, es texto.

### Formato de número frente a valor
El formato cambia la **apariencia**, no el valor:
| Valor | Formato | Se ve |
|---|---|---|
| 0,19 | Porcentaje | 19% |
| 1750905 | Moneda sin decimales | $ 1.750.905 |
| 46023 | Fecha larga | jueves, 1 de enero de 2026 |
| 1234,5678 | Número con 2 decimales | 1.234,57 (pero sigue valiendo 1234,5678) |

Si se necesita que el valor **cambie** (por ejemplo, redondear a pesos enteros antes de sumar), hay que usar una función como REDONDEAR, no el formato.

### Configuración regional
En Colombia, con la configuración habitual, el separador decimal es la **coma**, el de miles el **punto** y el separador de argumentos en las fórmulas el **punto y coma**: `=REDONDEAR(A1;2)`. En configuraciones de Estados Unidos o México se escribe `=ROUND(A1,2)` o `=REDONDEAR(A1,2)`. Las fórmulas copiadas de internet a menudo fallan solo por eso.

### Texto que parece número
Códigos como el NIT, la cédula o el código DANE (`08001`) deben guardarse como **texto**: no se suman y los ceros iniciales importan. Se logra con formato de texto antes de escribir o anteponiendo un apóstrofo: `'08001`.
"""),
    L(1, 3, "1.3 Fórmulas y referencias relativas, absolutas y mixtas", "lectura", r"""
### Una fórmula
Empieza con `=` y combina valores, referencias, operadores y funciones: `=B2*C2`, `=SUMA(D2:D20)`.

### Operadores y su orden
| Operador | Significado | Orden |
|---|---|---|
| `( )` | Agrupar | 1 |
| `-` (negativo) | Negación | 2 |
| `%` | Porcentaje | 3 |
| `^` | Potencia | 4 |
| `*` `/` | Multiplicar, dividir | 5 |
| `+` `-` | Sumar, restar | 6 |
| `&` | Unir texto | 7 |
| `=` `<>` `<` `>` `<=` `>=` | Comparar | 8 |

`=10+20*2` da 50, no 60. Ante la duda, paréntesis.

### Referencias relativas
Al copiar `=B2*C2` una fila hacia abajo, se convierte en `=B3*C3`: la referencia se **mueve** con la fórmula. Es lo que se quiere casi siempre.

### Referencias absolutas
Si el IVA está en una sola celda (F1), la fórmula `=D2*F1` copiada hacia abajo se vuelve `=D3*F2`, `=D4*F3`… y apunta a celdas vacías. Hay que **fijar** la referencia: `=D2*$F$1`. El `$` antes de la columna fija la columna; antes de la fila, la fila.

### Referencias mixtas
| Referencia | Al copiar a la derecha | Al copiar hacia abajo |
|---|---|---|
| `A1` | Cambia la columna | Cambia la fila |
| `$A$1` | No cambia | No cambia |
| `$A1` | No cambia la columna | Cambia la fila |
| `A$1` | Cambia la columna | No cambia la fila |

El ejemplo clásico es una tabla de multiplicar o una tabla de precios con descuentos: `=$A2*B$1` copiada a todo el bloque multiplica siempre la columna A por la fila 1.

La tecla **F4** recorre los cuatro tipos mientras se escribe la referencia.

### Referencias a otras hojas y libros
`=Datos!B2` toma la celda B2 de la hoja "Datos"; `='Ventas 2026'!B2` si el nombre tiene espacios. Las referencias a **otros libros** (`=[Precios.xlsx]Hoja1!B2`) se rompen cuando el archivo cambia de nombre o de carpeta: evítelas en procesos que otros deben mantener.
"""),
    L(1, 4, "1.4 Buenas prácticas para construir hojas que no fallen", "lectura", r"""
### Los errores en hojas de cálculo son comunes
Las auditorías de hojas de cálculo reales encuentran errores en una proporción muy alta de los modelos revisados (Panko, 2008, resume décadas de estudios). Algunos casos famosos:
- **Reinhart y Rogoff (2010):** un rango mal seleccionado en un promedio dejó por fuera a cinco países en un estudio que influyó en políticas de austeridad (Herndon, Ash y Pollin, 2013).
- **JPMorgan, "la ballena de Londres" (2012):** un modelo de riesgo copiaba datos a mano entre hojas y dividía por una suma en lugar de un promedio; el informe interno del banco lo señala entre las causas de pérdidas de miles de millones de dólares.
- **Genes renombrados (2020):** Excel convertía nombres de genes como SEPT2 o MARCH1 en fechas; el problema era tan frecuente que la comunidad científica cambió los nombres de esos genes.

### Principios de diseño
1. **Separar entradas, cálculos y salidas.** Las entradas (supuestos, parámetros) en una zona o una hoja, con color distinto; los cálculos en otra; los resultados en otra.
2. **Nunca escribir números "a mano" dentro de las fórmulas.** `=B2*0,19` esconde el IVA; `=B2*IVA` (con una celda llamada IVA) lo hace visible y fácil de cambiar.
3. **Una fórmula por columna.** Toda la columna debe tener la misma fórmula; una celda distinta en medio es una bomba.
4. **Fórmulas cortas y legibles.** Mejor tres columnas auxiliares claras que una fórmula de tres líneas que nadie entiende.
5. **Rangos completos y dinámicos.** Las tablas (Módulo 5) crecen solas; los rangos fijos (`A2:A500`) dejan por fuera los datos nuevos.
6. **Controles cruzados.** Una celda que verifique que la suma por filas es igual a la suma por columnas, o que el total cuadra con la fuente.
7. **Documentar.** Una hoja "Léame" con el propósito, la fuente de los datos, la fecha y el responsable.

### Colores convencionales
En modelación financiera es común usar **azul** para entradas escritas a mano, **negro** para fórmulas y **verde** para referencias a otras hojas. Lo importante no es el color elegido, sino que el lector distinga de un vistazo qué puede cambiar y qué no debe tocar.
"""),
    L(1, 5, "1.5 Práctica: una cotización con referencias absolutas", "practica", SETUP + r"""
### Enunciado
El libro trae una cotización de seis productos para un cliente empresarial, con el descuento comercial en **B2** (8%) y el IVA en **B3** (19%).
1. En la columna E calcula el subtotal de cada línea: `=C7*D7` (cantidad por precio unitario) y cópialo hacia abajo.
2. En F calcula el descuento: `=E7*$B$2`. ¿Qué pasa si olvidas los `$` y copias la fórmula?
3. En G la base gravable `=E7-F7`, en H el IVA `=G7*$B$3` y en I el total `=G7+H7`.
4. Suma cada columna en la fila 13 con `=SUMA(E7:E12)` (SUM).
5. **Análisis rápido:** cambia el descuento a 12%. ¿Cuánto cambia el total a pagar?

```python
import pandas as pd

cot = pd.DataFrame({
    "producto": ["Café molido 500 g", "Galletas surtidas", "Agua 600 ml x 24", "Detergente 3 kg", "Leche UHT x 6", "Snacks surtidos x 12"],
    "cantidad": [40, 60, 25, 18, 50, 30],
    "precio": [18600, 7200, 21500, 31900, 22800, 15400],
})
def cotizar(descuento, iva=0.19):
    c = cot.assign(subtotal=cot["cantidad"] * cot["precio"])
    c["descuento"] = c["subtotal"] * descuento
    c["base"] = c["subtotal"] - c["descuento"]
    c["iva"] = c["base"] * iva
    c["total"] = c["base"] + c["iva"]
    return c

c8 = cotizar(0.08)
print(c8.to_string(index=False))
print("\nTotales:", c8[["subtotal", "descuento", "base", "iva", "total"]].sum().round(0).to_dict())
c12 = cotizar(0.12)
print(f"\nTotal con 8%: {c8['total'].sum():,.0f} | con 12%: {c12['total'].sum():,.0f} | diferencia: {c12['total'].sum() - c8['total'].sum():,.0f}")
print(f"Descuento de la segunda línea si se olvidan los $ (toma el 19% de B3): {c8.loc[1, 'subtotal'] * 0.19:,.0f} en lugar de {c8.loc[1, 'descuento']:,.0f}")
```

**Interpretación:** la cotización suma 3.889.700 pesos antes de descuento; con el 8% el descuento es 311.176, la base queda en 3.578.524 y, con 679.920 de IVA, el cliente paga 4.258.444 pesos. Subir el descuento a 12% reduce el total en 185.150 pesos: como todas las fórmulas apuntan a la misma celda B2, basta cambiar un número para recalcular toda la cotización. Sin los `$`, al copiar la fórmula la segunda línea multiplica por B3 y toma el 19% del IVA como si fuera descuento (82.080 pesos en lugar de 34.560); las siguientes apuntan a celdas vacías o a los encabezados. Excel no avisa nada en la segunda línea: el error solo se descubre revisando.
"""),
    quiz(1, 6, "Quiz Módulo 1", [
        Q("La celda que está en la columna D, fila 7, es:", ["7D", "D7", "D:7", "R7C4 siempre"], 1, ""),
        Q("Una fecha que no se puede restar de otra probablemente está guardada como:", ["Número", "Texto", "Fecha", "Fórmula"], 1, ""),
        Q("Al copiar =A2*$B$1 una fila hacia abajo se obtiene:", ["=A3*$B$2", "=A3*$B$1", "=A2*$B$1", "=B3*$C$1"], 1, ""),
        Q("La referencia mixta que fija la fila pero deja libre la columna es:", ["$A1", "A$1", "$A$1", "A1"], 1, ""),
        Q("Una buena práctica es:", ["Escribir el IVA dentro de cada fórmula", "Separar entradas, cálculos y resultados", "Usar fórmulas distintas en cada fila", "Combinar celdas en las tablas de datos"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 2
# ---------------------------------------------------------------------------
M2 = module(2, "Módulo 2 (Básico): Funciones Esenciales: Matemáticas, Texto y Fechas", [
    L(2, 1, "2.1 Funciones matemáticas y estadísticas básicas", "lectura", r"""
### La sintaxis de una función
`=NOMBRE(argumento1;argumento2;…)`. Los argumentos pueden ser valores, referencias, rangos u otras funciones.

### Las más usadas
| Función (español) | Inglés | Qué hace |
|---|---|---|
| SUMA | SUM | Suma |
| PROMEDIO | AVERAGE | Media aritmética |
| MEDIANA | MEDIAN | Valor central |
| CONTAR | COUNT | Cuenta celdas con **números** |
| CONTARA | COUNTA | Cuenta celdas **no vacías** |
| CONTAR.BLANCO | COUNTBLANK | Cuenta celdas vacías |
| MAX, MIN | MAX, MIN | Máximo y mínimo |
| K.ESIMO.MAYOR | LARGE | El k-ésimo valor más grande |
| REDONDEAR | ROUND | Redondea a n decimales |
| REDONDEAR.MAS / .MENOS | ROUNDUP / ROUNDDOWN | Redondea hacia arriba o abajo |
| ENTERO | INT | Parte entera |
| RESIDUO | MOD | Resto de una división |
| PRODUCTO, POTENCIA, RAIZ | PRODUCT, POWER, SQRT | Producto, potencia, raíz |

### CONTAR frente a CONTARA
Si una columna de salarios tiene 40 celdas con número y 2 con "pendiente", `=CONTAR(G2:G43)` da 40 y `=CONTARA(G2:G43)` da 42. La diferencia avisa que hay texto donde debería haber números.

### Redondear de verdad
El formato muestra $ 1.234 aunque la celda valga 1234,49. Si se suman muchas celdas así, el total puede no coincidir con la suma de lo que se ve. En nóminas y facturas se redondea **en la fórmula**: `=REDONDEAR(B2*C2;0)`. Para redondear a miles: `=REDONDEAR(A1;-3)`.

### La barra de estado
Seleccionar un rango muestra en la barra de estado la suma, el promedio y el conteo, sin escribir fórmulas: ideal para verificar un total rápidamente.

### Autosuma y suma de varias hojas
- **Alt + =** inserta la suma del bloque de arriba o de la izquierda.
- `=SUMA(Ene:Dic!B5)` suma la celda B5 de todas las hojas entre "Ene" y "Dic" (referencia 3D). Útil, pero frágil si alguien mueve una hoja fuera del rango.
"""),
    L(2, 2, "2.2 Funciones de texto", "lectura", r"""
### Extraer y medir
| Función | Inglés | Ejemplo | Resultado |
|---|---|---|---|
| IZQUIERDA | LEFT | `=IZQUIERDA("Barranquilla";3)` | Bar |
| DERECHA | RIGHT | `=DERECHA("08001";3)` | 001 |
| EXTRAE | MID | `=EXTRAE("CO-2026-0451";4;4)` | 2026 |
| LARGO | LEN | `=LARGO("Cali")` | 4 |
| HALLAR / ENCONTRAR | SEARCH / FIND | `=HALLAR("@";A2)` | posición del @ |

ENCONTRAR distingue mayúsculas y minúsculas; HALLAR no, y admite comodines.

### Limpiar y transformar
| Función | Inglés | Para qué |
|---|---|---|
| ESPACIOS | TRIM | Quita espacios sobrantes (deja uno entre palabras) |
| LIMPIAR | CLEAN | Quita caracteres no imprimibles |
| MAYUSC, MINUSC, NOMPROPIO | UPPER, LOWER, PROPER | Cambiar mayúsculas |
| SUSTITUIR | SUBSTITUTE | Reemplazar un texto por otro |
| TEXTO | TEXT | Convertir un número en texto con formato: `=TEXTO(A1;"$ #.##0")` |
| VALOR | VALUE | Convertir texto con aspecto de número en número |

### Unir
- `&`: `=A2&" "&B2`.
- `CONCAT` une rangos; `UNIRCADENAS` (TEXTJOIN) une con un separador y puede ignorar vacíos: `=UNIRCADENAS(", ";VERDADERO;A2:A10)`.

### Las funciones nuevas de Microsoft 365
| Función | Inglés | Ejemplo |
|---|---|---|
| TEXTOANTES | TEXTBEFORE | `=TEXTOANTES("ana.perez@empresa.co";"@")` → ana.perez |
| TEXTODESPUES | TEXTAFTER | `=TEXTODESPUES(A2;"@")` → empresa.co |
| DIVIDIRTEXTO | TEXTSPLIT | Parte un texto en varias celdas por un delimitador |

Reemplazan combinaciones antiguas como `=IZQUIERDA(A2;HALLAR("@";A2)-1)`.

### Un caso típico: construir correos
Para "Ana Pérez Gómez" → `ana.perez@empresa.co`: tomar el primer nombre y el primer apellido, pasarlos a minúsculas y quitar tildes. Las tildes se quitan con SUSTITUIR anidados (á→a, é→e…), una tarea en la que las funciones LAMBDA (Módulo 13) o Power Query (Módulo 9) ahorran mucho trabajo.
"""),
    L(2, 3, "2.3 Funciones de fecha y hora", "lectura", r"""
### Construir y descomponer fechas
| Función | Inglés | Ejemplo |
|---|---|---|
| HOY, AHORA | TODAY, NOW | Fecha (y hora) actual; se actualizan cada vez que el libro recalcula |
| FECHA | DATE | `=FECHA(2026;12;31)` |
| AÑO, MES, DIA | YEAR, MONTH, DAY | Partes de una fecha |
| DIASEM | WEEKDAY | Día de la semana como número: `=DIASEM(A2;2)` da 1 para lunes |
| FIN.MES | EOMONTH | Último día del mes: `=FIN.MES(A2;0)` |
| FECHA.MES | EDATE | Misma fecha n meses después: `=FECHA.MES(A2;3)` |
| NUM.DE.SEMANA / ISO.NUM.DE.SEMANA | WEEKNUM / ISOWEEKNUM | Número de semana |

### Diferencias de fechas
- Días: simplemente `=B2-A2`.
- Años completos (antigüedad, edad): `=SIFECHA(A2;HOY();"y")` (DATEDIF). Es una función "oculta": no aparece en el autocompletado, pero funciona. Unidades: "y" años, "m" meses, "d" días.
- Fracción de año: `=FRAC.AÑO(A2;B2)` (YEARFRAC).

### Días hábiles
- `=DIAS.LAB(A2;B2;Festivos)` (NETWORKDAYS) cuenta los días hábiles entre dos fechas, excluyendo sábados, domingos y los festivos de un rango.
- `=DIA.LAB(A2;10;Festivos)` (WORKDAY) da la fecha 10 días hábiles después.
- Las versiones `.INTL` permiten definir qué días son fin de semana (por ejemplo, solo domingo).

Colombia tiene unos 18 festivos al año, muchos trasladados al lunes (Ley Emiliani): para calcular plazos legales o fechas de entrega hay que mantener una tabla de festivos actualizada.

### Horas
Las horas son fracciones de día: para pasar una diferencia de horas a número decimal se multiplica por 24: `=(Salida-Entrada)*24`. Si el turno cruza la medianoche, `=RESIDUO(Salida-Entrada;1)*24`.

### Cuidado con HOY()
HOY() cambia cada día: un informe que calcula la antigüedad con HOY() dará otro resultado mañana. Para informes con fecha de corte, use una celda con la fecha de corte escrita (y referenciada con `$`).
"""),
    L(2, 4, "2.4 Errores frecuentes en las fórmulas y cómo leerlos", "lectura", r"""
### Los mensajes de error
| Error | Significa | Causa típica |
|---|---|---|
| `#¡DIV/0!` | División por cero | Un denominador vacío o en cero |
| `#N/D` (#N/A) | Valor no disponible | Una búsqueda que no encontró el valor |
| `#¿NOMBRE?` (#NAME?) | Nombre no reconocido | Función mal escrita, texto sin comillas, función que no existe en esa versión |
| `#¡VALOR!` (#VALUE!) | Tipo de dato incorrecto | Sumar texto con números, una fecha que es texto |
| `#¡REF!` (#REF!) | Referencia no válida | Se eliminó una fila o columna que la fórmula usaba |
| `#¡NUM!` (#NUM!) | Número no válido | Raíz de un negativo, una TIR que no converge |
| `#¡DESBORDAMIENTO!` (#SPILL!) | No hay espacio para el resultado | Una fórmula de matriz dinámica con celdas ocupadas debajo (Módulo 6) |
| `####` | No es un error | La columna es muy angosta para mostrar el número |

### Errores que no muestran mensaje
Son los más peligrosos:
- Un rango que no incluye las últimas filas (`=SUMA(B2:B40)` cuando los datos llegan a la fila 45).
- Una referencia relativa que debió ser absoluta.
- Números guardados como texto que SUMA ignora en silencio.
- Un valor escrito a mano encima de una fórmula.

### Herramientas de auditoría (pestaña Fórmulas)
- **Rastrear precedentes / dependientes:** flechas que muestran de qué celdas depende una fórmula y cuáles dependen de ella.
- **Mostrar fórmulas** (Ctrl + `): ver todas las fórmulas en lugar de los resultados; una celda con un número donde la columna tiene fórmulas salta a la vista.
- **Evaluar fórmula:** ejecuta la fórmula paso a paso.
- **Comprobación de errores:** el triángulo verde en la esquina de una celda avisa de números como texto o fórmulas inconsistentes con sus vecinas.

### Manejar los errores esperados
`=SI.ERROR(B2/C2;0)` (IFERROR) reemplaza cualquier error por 0. Úselo con cuidado: también esconde errores que deberían corregirse. Para las búsquedas es mejor el argumento "si no se encuentra" de BUSCARX (Módulo 4).
"""),
    L(2, 5, "2.5 Práctica: texto y fechas en una nómina", "practica", SETUP + r"""
### Enunciado
El libro trae la nómina de 40 empleados (id, nombre, área, cargo, ciudad, fecha de ingreso, salario, desempeño y horas extra). La fecha de corte está en una celda de parámetros: **31/12/2026**.
1. **Iniciales:** `=IZQUIERDA(B2;1)&EXTRAE(B2;HALLAR(" ";B2)+1;1)` (primera letra del nombre y del primer apellido).
2. **Correo:** primer nombre y primer apellido en minúsculas, sin tildes, separados por punto, `@empresa.co`. Pista: `TEXTOANTES`, `TEXTODESPUES`, `MINUSC` y `SUSTITUIR`.
3. **Antigüedad en años completos** a la fecha de corte: `=SIFECHA(F2;$K$2;"y")`.
4. **Año de ingreso:** `=AÑO(F2)`.
5. Calcula la nómina total, el salario promedio y la mediana, cuántos ingresaron en 2023 (`=CONTAR.SI(año;2023)`) y la antigüedad promedio.

```python
import unicodedata
""" + NOMINA + r"""
corte = pd.Timestamp("2026-12-31")
def sin_tildes(t):
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
partes = nomina["nombre"].str.split()
nomina["iniciales"] = partes.str[0].str[0] + partes.str[1].str[0]
nomina["correo"] = (partes.str[0] + "." + partes.str[1]).str.lower().map(sin_tildes) + "@empresa.co"
nomina["antiguedad"] = [(corte.year - f.year) - ((corte.month, corte.day) < (f.month, f.day)) for f in nomina["fecha_ingreso"]]
nomina["anio_ingreso"] = nomina["fecha_ingreso"].dt.year
print(nomina[["id", "nombre", "iniciales", "correo", "fecha_ingreso", "antiguedad"]].head(6).to_string(index=False))

print(f"\nNómina total: {nomina['salario'].sum():,.0f}")
print(f"Salario promedio: {nomina['salario'].mean():,.0f} | mediana: {nomina['salario'].median():,.0f}")
print("Ingresos por año:", nomina["anio_ingreso"].value_counts().sort_index().to_dict())
print(f"Antigüedad promedio: {nomina['antiguedad'].mean():.2f} años")
print("Correos repetidos:", nomina["correo"][nomina["correo"].duplicated(keep=False)].tolist())
```

**Interpretación:** la nómina mensual suma 206.278.000 pesos. El salario promedio (5.156.950) supera a la mediana (4.517.000) porque los ocho directores ganan mucho más que el resto. Cinco personas ingresaron en 2023 y la antigüedad promedio al cierre de 2026 es de 5,85 años. Fíjese en un detalle que solo aparece al construir los correos: dos empleados se llaman Julián Pérez y quedarían con el mismo correo. Una regla de construcción "nombre.apellido" necesita un plan para los repetidos (agregar el segundo apellido o un número), y conviene detectarlos con `=CONTAR.SI(correos;[@correo])>1` antes de crear las cuentas.
"""),
    quiz(2, 6, "Quiz Módulo 2", [
        Q("Para contar las celdas no vacías de un rango se usa:", ["CONTAR", "CONTARA", "SUMA", "CONTAR.BLANCO"], 1, ""),
        Q("=EXTRAE(\"CO-2026-0451\";4;4) devuelve:", ["CO-2", "2026", "0451", "-202"], 1, ""),
        Q("Para calcular la antigüedad en años completos se usa:", ["=B2-A2", "=SIFECHA(A2;B2;\"y\")", "=AÑO(B2)", "=DIAS.LAB(A2;B2)"], 1, ""),
        Q("El error #¡REF! suele aparecer cuando:", ["Se divide por cero", "Se eliminó una fila o columna que la fórmula usaba", "Una búsqueda no encuentra el valor", "La columna es angosta"], 1, ""),
        Q("Para que un valor quede realmente redondeado a pesos enteros se usa:", ["El formato de número", "=REDONDEAR(A1;0)", "El botón de disminuir decimales", "=ENTERO siempre"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 3
# ---------------------------------------------------------------------------
M3 = module(3, "Módulo 3 (Básico): Funciones Lógicas y Cálculos Condicionales", [
    L(3, 1, "3.1 SI, Y, O y NO", "lectura", r"""
### La función SI (IF)
`=SI(prueba_lógica;valor_si_verdadero;valor_si_falso)`
```
=SI(G2>=3500000;"Alto";"Normal")
```

### Comparaciones
`=`, `<>` (distinto), `>`, `<`, `>=`, `<=`. Con texto, las comillas son obligatorias y no se distinguen mayúsculas: `=SI(C2="ventas";…)` encuentra "Ventas".

### Combinar condiciones
| Función | Inglés | Verdadero cuando |
|---|---|---|
| Y | AND | **Todas** las condiciones se cumplen |
| O | OR | **Al menos una** se cumple |
| NO | NOT | Invierte el resultado |
| XO | XOR | Exactamente una (o un número impar) se cumple |

```
=SI(Y(D2="Analista";H2>=4);"Candidato a ascenso";"")
=SI(O(E2="Bogotá";E2="Medellín");"Sede andina";"Sede Caribe")
```

### SI anidados
```
=SI(H2=5;15%;SI(H2=4;10%;SI(H2=3;5%;0)))
```
Funciona, pero con muchos niveles se vuelve ilegible y propenso a errores de paréntesis. Las alternativas son SI.CONJUNTO, CAMBIAR o una tabla de búsqueda (3.2 y Módulo 4).

### Valores lógicos como números
VERDADERO vale 1 y FALSO vale 0 en una operación aritmética. Por eso `=(G2>3000000)*1` da 1 o 0, y `=SUMA((G2:G41>3000000)*1)` cuenta cuántos salarios superan 3 millones. Es la base de muchas fórmulas avanzadas.

### Un caso real: el auxilio de transporte
En Colombia, el auxilio de transporte se paga a quienes devengan hasta dos salarios mínimos:
```
=SI(G2<=2*SMMLV;AUXILIO;0)
```
con SMMLV y AUXILIO como celdas con nombre (1.750.905 y 249.095 pesos en 2026). Escribir los valores en celdas de parámetros, y no dentro de la fórmula, permite actualizar toda la nómina cuando cambia el año.
"""),
    L(3, 2, "3.2 SI.CONJUNTO, CAMBIAR y SI.ERROR", "lectura", r"""
### SI.CONJUNTO (IFS)
Evalúa condiciones en orden y devuelve el valor de la **primera** que se cumple:
```
=SI.CONJUNTO(H2=5;15%;H2=4;10%;H2=3;5%;VERDADERO;0)
```
El último par `VERDADERO;0` actúa como "en cualquier otro caso". Sin él, si ninguna condición se cumple, el resultado es `#N/D`.

**El orden importa** con rangos: para clasificar ventas,
```
=SI.CONJUNTO(D2>=80000;"Alta";D2>=50000;"Media";VERDADERO;"Baja")
```
Si se invierte el orden y se pregunta primero `D2>=50000`, una venta de 90.000 se clasifica como "Media".

### CAMBIAR (SWITCH)
Compara **un** valor contra una lista de coincidencias exactas:
```
=CAMBIAR(D2;"Auxiliar";1;"Analista";2;"Coordinador";3;"Director";4;0)
```
Es más limpia que SI.CONJUNTO cuando se compara siempre la misma celda contra valores fijos.

### SI.ERROR y SI.ND
- `=SI.ERROR(fórmula;valor)` (IFERROR): cualquier error.
- `=SI.ND(fórmula;valor)` (IFNA): solo `#N/D`, el error esperado en las búsquedas. Es más seguro porque no esconde otros errores.

### ¿Fórmula o tabla?
Cuando las reglas cambian con frecuencia (porcentajes de bonificación, tramos de comisión, tarifas), es mejor guardarlas en una **tabla** y buscarlas (Módulo 4) que escribirlas dentro de la fórmula. Así, cambiar una regla es cambiar una celda y no editar cientos de fórmulas.
"""),
    L(3, 3, "3.3 Contar y sumar con condiciones", "lectura", r"""
### Las funciones .SI y .SI.CONJUNTO
| Función | Inglés | Qué hace |
|---|---|---|
| CONTAR.SI | COUNTIF | Cuenta con un criterio |
| CONTAR.SI.CONJUNTO | COUNTIFS | Cuenta con varios criterios (todos se cumplen) |
| SUMAR.SI | SUMIF | Suma con un criterio |
| SUMAR.SI.CONJUNTO | SUMIFS | Suma con varios criterios |
| PROMEDIO.SI.CONJUNTO | AVERAGEIFS | Promedia con varios criterios |
| MAX.SI.CONJUNTO, MIN.SI.CONJUNTO | MAXIFS, MINIFS | Máximo y mínimo con criterios |

### Sintaxis
```
=CONTAR.SI.CONJUNTO(C2:C41;"Ventas";E2:E41;"Barranquilla")
=SUMAR.SI.CONJUNTO(G2:G41;C2:C41;"Ventas";E2:E41;"Barranquilla")
```
En SUMAR.SI.CONJUNTO el rango a sumar va **primero**; en SUMAR.SI va al final. Es una confusión clásica.

### Criterios
| Criterio | Significado |
|---|---|
| `"Ventas"` | Igual a Ventas |
| `">=4"` | Mayor o igual que 4 |
| `"<>"&K2` | Distinto del valor de K2 |
| `">"&FECHA(2023;12;31)` | Fechas posteriores al 31/12/2023 |
| `"Bar*"` | Empieza por "Bar" (comodín) |
| `"?ali"` | Cuatro letras que terminan en "ali" |
| `""` | Celdas vacías |

El operador va **entre comillas** y se une con `&` al valor de una celda: `">="&K2`. Escribir `">=K2"` busca literalmente el texto "K2".

### Tablas resumen con criterios en celdas
La forma profesional de construir un resumen es poner los criterios en los encabezados:
```
=SUMAR.SI.CONJUNTO($G$2:$G$41;$C$2:$C$41;$J5;$E$2:$E$41;K$4)
```
Con referencias mixtas, una sola fórmula llena toda una matriz de áreas (filas) por ciudades (columnas). Es la versión "a mano" de una tabla dinámica (Módulo 7).

### Para condiciones con O
CONTAR.SI.CONJUNTO exige que se cumplan **todas**. Para "Bogotá **o** Medellín" se suman dos conteos: `=CONTAR.SI(E2:E41;"Bogotá")+CONTAR.SI(E2:E41;"Medellín")`, o se usa `=SUMA(CONTAR.SI(E2:E41;{"Bogotá";"Medellín"}))`.
"""),
    L(3, 4, "3.4 SUMAPRODUCTO y condiciones complejas", "lectura", r"""
### SUMAPRODUCTO (SUMPRODUCT)
Multiplica elemento por elemento y suma:
```
=SUMAPRODUCTO(C2:C10;D2:D10)
```
es el valor total de un pedido (cantidad por precio, sumado), sin columna auxiliar.

### Condiciones con SUMAPRODUCTO
Como VERDADERO vale 1 y FALSO 0, SUMAPRODUCTO permite condiciones que las funciones .SI.CONJUNTO no admiten:
```
=SUMAPRODUCTO((C2:C41="Ventas")*(AÑO(F2:F41)=2023)*G2:G41)
```
suma los salarios del área de ventas de quienes ingresaron en 2023: SUMAR.SI.CONJUNTO no puede aplicar AÑO() al rango.

Con condiciones de **O**, se suman las condiciones (y se compara con cero):
```
=SUMAPRODUCTO(((E2:E41="Bogotá")+(E2:E41="Medellín")>0)*G2:G41)
```

### Promedio ponderado
`=SUMAPRODUCTO(notas;pesos)/SUMA(pesos)`: el promedio de un curso con evaluaciones de distinto peso, o el precio promedio ponderado por cantidades.

### Rendimiento
SUMAPRODUCTO sobre columnas completas (`C:C`) evalúa más de un millón de filas por condición y vuelve lento el libro. Use rangos del tamaño de los datos o, mejor, columnas de tablas (Módulo 5).

### En Microsoft 365
Con las matrices dinámicas (Módulo 6), `=SUMA((C2:C41="Ventas")*G2:G41)` funciona igual que SUMAPRODUCTO sin necesidad de Ctrl + Mayús + Entrar, y FILTRAR permite escribir condiciones de forma más legible.
"""),
    L(3, 5, "3.5 Práctica: liquidación de bonificaciones y auxilios", "practica", SETUP + r"""
### Enunciado
Con la nómina del libro y los parámetros (salario mínimo, auxilio de transporte y 210 horas mensuales, que corresponden a la jornada de 42 horas semanales vigente desde julio de 2026 por la Ley 2101 de 2021):
1. **Auxilio de transporte:** `=SI(G2<=2*SMMLV;AUXILIO;0)`.
2. **Bonificación por desempeño** (5: 15%; 4: 10%; 3: 5%; otro: 0%): `=G2*SI.CONJUNTO(H2=5;15%;H2=4;10%;H2=3;5%;VERDADERO;0)`.
3. **Horas extra diurnas** (recargo de 25%): `=REDONDEAR(G2/HORAS_MES*1,25*I2;0)`.
4. **Total devengado:** salario + auxilio + bonificación + horas extra.
5. Con CONTAR.SI.CONJUNTO y SUMAR.SI.CONJUNTO: ¿cuántos reciben auxilio?, ¿cuánto suman los salarios del área de Ventas en Barranquilla?, ¿cuántos analistas tienen desempeño de 4 o más?
6. Con SUMAPRODUCTO: salarios de quienes ingresaron en 2023 o después.

```python
""" + NOMINA + r"""
HORAS_MES = 210
nom = nomina.copy()
nom["auxilio"] = np.where(nom["salario"] <= 2 * SMMLV, AUXILIO, 0)
nom["pct_bono"] = nom["desempeno"].map({5: 0.15, 4: 0.10, 3: 0.05}).fillna(0)
nom["bonificacion"] = nom["salario"] * nom["pct_bono"]
nom["valor_extras"] = (nom["salario"] / HORAS_MES * 1.25 * nom["horas_extra"]).round(0)
nom["devengado"] = nom[["salario", "auxilio", "bonificacion", "valor_extras"]].sum(axis=1)
print(nom[["id", "cargo", "salario", "desempeno", "auxilio", "bonificacion", "valor_extras", "devengado"]].head(6).to_string(index=False))

print(f"\nEmpleados con auxilio de transporte: {(nom['auxilio'] > 0).sum()} | total auxilios: {nom['auxilio'].sum():,.0f}")
print(f"Total bonificaciones: {nom['bonificacion'].sum():,.0f}")
print(f"Total horas extra: {nom['valor_extras'].sum():,.0f}")
print(f"Total devengado: {nom['devengado'].sum():,.0f}")
vb = nom[(nom["area"] == "Ventas") & (nom["ciudad"] == "Barranquilla")]
print(f"Salarios de Ventas en Barranquilla: {vb['salario'].sum():,.0f} ({len(vb)} personas)")
print(f"Analistas con desempeño ≥ 4: {((nom['cargo'] == 'Analista') & (nom['desempeno'] >= 4)).sum()}")
print(f"Salarios de quienes ingresaron en 2023 o después: {nom.loc[nom['fecha_ingreso'].dt.year >= 2023, 'salario'].sum():,.0f}")
print("\nResumen área × ciudad (salarios en millones):\n", (nom.pivot_table(index="area", columns="ciudad", values="salario", aggfunc="sum", fill_value=0) / 1e6).round(2))
```

**Interpretación:** con el salario mínimo de 2026, 16 de los 40 empleados ganan hasta dos mínimos y reciben auxilio de transporte, que suma 3.985.520 pesos. Las bonificaciones por desempeño suman 13.218.650 y las horas extra 6.823.238, para un total devengado de 230.305.408 pesos. Las cuatro personas de Ventas en Barranquilla suman 25.119.000 en salarios, solo 3 analistas tienen desempeño de 4 o más, y quienes ingresaron de 2023 en adelante suman 63.614.000. La tabla de área por ciudad es la que se construye con una sola fórmula de SUMAR.SI.CONJUNTO y referencias mixtas. Recuerde que esta es una liquidación didáctica: una nómina real incluye además aportes a seguridad social, parafiscales y prestaciones.
"""),
    quiz(3, 6, "Quiz Módulo 3", [
        Q("=SI(Y(A1>5;B1<3);\"Sí\";\"No\") con A1=7 y B1=4 devuelve:", ["Sí", "No", "Error", "VERDADERO"], 1, "B1<3 es falso."),
        Q("En SI.CONJUNTO, para un caso 'en cualquier otro caso' se usa como última condición:", ["0", "VERDADERO", "FALSO", "SI.ERROR"], 1, ""),
        Q("En SUMAR.SI.CONJUNTO, el rango que se suma va:", ["Al final", "Primero", "En medio", "No se indica"], 1, ""),
        Q("El criterio para 'mayor o igual que el valor de K2' se escribe:", ["\">=K2\"", "\">=\"&K2", ">=K2", "\"K2>=\""], 1, ""),
        Q("Para sumar con una condición que aplica AÑO() a un rango conviene:", ["SUMAR.SI", "SUMAPRODUCTO", "CONTAR.SI", "PROMEDIO"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 4
# ---------------------------------------------------------------------------
M4 = module(4, "Módulo 4 (Básico): Búsqueda y Referencia: de BUSCARV a BUSCARX", [
    L(4, 1, "4.1 BUSCARV y sus limitaciones", "lectura", r"""
### La función más famosa de Excel
`=BUSCARV(valor_buscado;matriz;número_columna;[coincidencia])` (VLOOKUP) busca un valor en la **primera columna** de una tabla y devuelve el dato de la columna indicada, en la misma fila:
```
=BUSCARV(D2;Productos!$A$2:$C$41;3;FALSO)
```
busca el código del producto de D2 en la columna A de la hoja Productos y devuelve la tercera columna (el precio).

### El último argumento
- `FALSO` (o 0): coincidencia **exacta**. Es lo que se quiere casi siempre con códigos.
- `VERDADERO` (o se omite): coincidencia **aproximada**: devuelve el valor más cercano por debajo, y exige que la primera columna esté **ordenada** de menor a mayor. Olvidar el FALSO con códigos es uno de los errores más frecuentes: la fórmula devuelve un dato de **otro** producto, sin ningún mensaje.

### Limitaciones
1. **Solo busca hacia la derecha:** el valor buscado debe estar en la primera columna.
2. **El número de columna es fijo:** si alguien inserta una columna en la tabla, el 3 sigue siendo 3 y la fórmula devuelve otro dato.
3. **Solo devuelve la primera coincidencia.**
4. Con tablas grandes y coincidencia exacta es más lenta que las alternativas.

### BUSCARH
Igual que BUSCARV pero busca en la primera **fila** y devuelve de una fila más abajo. Se usa poco: los datos bien organizados van por filas.

### Hoy
En Microsoft 365, Excel 2021 y 2024, BUSCARX (4.2) resuelve todas estas limitaciones. BUSCARV sigue siendo importante porque millones de libros la usan y porque funciona en cualquier versión.
"""),
    L(4, 2, "4.2 BUSCARX: la búsqueda moderna", "lectura", r"""
### Sintaxis
`=BUSCARX(valor_buscado;matriz_buscada;matriz_devuelta;[si_no_se_encuentra];[modo_coincidencia];[modo_búsqueda])` (XLOOKUP)
```
=BUSCARX(D2;Productos[producto_id];Productos[precio];"No existe")
```

### Ventajas sobre BUSCARV
| Característica | BUSCARV | BUSCARX |
|---|---|---|
| Buscar hacia la izquierda | No | Sí: las matrices son independientes |
| Insertar columnas en la tabla | Rompe la fórmula | No la afecta |
| Coincidencia por defecto | Aproximada (peligrosa) | **Exacta** |
| Valor si no encuentra | Requiere SI.ND | Argumento propio |
| Buscar desde el final (última coincidencia) | No | `modo_búsqueda = -1` |
| Devolver varias columnas | No | Sí (desborda varias celdas) |

### Modos de coincidencia
| Valor | Significado |
|---|---|
| 0 (por defecto) | Exacta |
| -1 | Exacta o el siguiente **menor** (tramos) |
| 1 | Exacta o el siguiente **mayor** |
| 2 | Comodines (`*`, `?`) |

Con `-1` no es necesario que la tabla esté ordenada, a diferencia de BUSCARV aproximado.

### Devolver varias columnas
```
=BUSCARX(A2;Clientes[cliente_id];Clientes[[ciudad]:[segmento]])
```
devuelve la ciudad y el segmento en dos celdas contiguas.

### Búsqueda con dos criterios
```
=BUSCARX(1;(Tabla[ciudad]=J2)*(Tabla[mes]=K2);Tabla[ventas])
```
multiplica dos condiciones (dan 1 solo donde ambas se cumplen) y busca el 1.

### COINCIDIRX
`=COINCIDIRX(valor;matriz)` (XMATCH) devuelve la **posición**. Combinada con INDICE (4.3) da la máxima flexibilidad.
"""),
    L(4, 3, "4.3 INDICE y COINCIDIR", "lectura", r"""
### La combinación clásica
Antes de BUSCARX, los usuarios avanzados usaban INDICE + COINCIDIR, que funciona en todas las versiones:
- `=COINCIDIR(valor;rango;0)` (MATCH) devuelve la **posición** del valor en el rango (0 = exacta).
- `=INDICE(rango;fila;[columna])` (INDEX) devuelve el valor que está en esa posición.

```
=INDICE(Productos!$C$2:$C$41;COINCIDIR(D2;Productos!$A$2:$A$41;0))
```

### Por qué fue tan popular
- Busca a la izquierda o a la derecha.
- No depende del número de columna.
- Permite búsquedas **bidimensionales**: fila y columna a la vez.
```
=INDICE($B$2:$M$7;COINCIDIR($P2;$A$2:$A$7;0);COINCIDIR(Q$1;$B$1:$M$1;0))
```
devuelve el valor de la ciudad de P2 en el mes de Q1 de una tabla de ciudades por meses.

### BUSCARX anidado para dos dimensiones
En Microsoft 365, lo mismo se escribe:
```
=BUSCARX($P2;$A$2:$A$7;BUSCARX(Q$1;$B$1:$M$1;$B$2:$M$7))
```

### DESREF e INDIRECTO: úselos con cautela
- `DESREF` (OFFSET) devuelve un rango desplazado desde una celda: útil para rangos que cambian de tamaño.
- `INDIRECTO` (INDIRECT) convierte un texto en una referencia: `=INDIRECTO("'"&A1&"'!B2")` lee la celda B2 de la hoja cuyo nombre está en A1.

Ambas son **volátiles**: se recalculan cada vez que cambia **cualquier** celda del libro, lo que vuelve lentos los libros grandes. INDIRECTO además no se actualiza si se renombra una hoja. Las tablas y las matrices dinámicas casi siempre son una mejor solución.
"""),
    L(4, 4, "4.4 Búsquedas aproximadas: tramos, tarifas y comisiones", "lectura", r"""
### El problema
Muchas reglas de negocio dependen de **tramos**: la comisión según el valor de la venta, la tarifa según el peso del envío, la retención según el ingreso, la calificación según el puntaje. Escribirlas con SI anidados es frágil; buscarlas en una tabla es lo correcto.

### La tabla de tramos
| Desde | Comisión |
|---|---|
| 0 | 0% |
| 20.000 | 2% |
| 50.000 | 3% |
| 80.000 | 5% |

Cada fila indica el **límite inferior** del tramo.

### Tres formas de buscar
```
=BUSCARV(E2;Tramos;2;VERDADERO)            ' exige la tabla ordenada de menor a mayor
=BUSCARX(E2;Tramos[desde];Tramos[comision];;-1)   ' exacta o la siguiente menor
=BUSCAR(E2;Tramos[desde];Tramos[comision])      ' LOOKUP, la más antigua
```
Una venta de 65.000 cae en el tramo que empieza en 50.000: comisión de 3%.

### Errores típicos
- Tabla desordenada con BUSCARV aproximado: resultados equivocados sin aviso.
- Olvidar el tramo que empieza en 0: los valores pequeños dan `#N/D`.
- Confundir límites: ¿una venta de exactamente 50.000 está en el tramo de 2% o de 3%? Con "desde", está en el de 3%. Hay que documentar si los límites son inclusivos.

### Tablas escalonadas acumulativas
Algunas reglas no aplican un solo porcentaje sino uno distinto por cada tramo (como la retención en la fuente sobre salarios, que se liquida por tramos en UVT). En ese caso se calcula el impuesto acumulado hasta el inicio del tramo más el porcentaje sobre el excedente: una búsqueda aproximada para encontrar el tramo y una fórmula para el excedente.

### Validar el resultado
Pruebe siempre con valores en los límites (19.999, 20.000, 20.001) y con valores extremos. Es la forma más barata de encontrar errores en reglas por tramos.
"""),
    L(4, 5, "4.5 Práctica: integrar ventas, productos y clientes", "practica", SETUP + r"""
### Enunciado
El libro trae las 6.000 ventas de 2025 de Tienda Caribe en la hoja **Ventas**, el catálogo en **Productos**, los clientes en **Clientes** y una tabla de comisiones por tramos.
1. En Ventas (columnas A a F: venta_id, fecha, cliente_id, producto_id, cantidad, canal), trae en G el precio con `=BUSCARX(D2;Productos!A:A;Productos!C:C)`, en H la categoría (`Productos!B:B`) y en I la ciudad del cliente desde Clientes.
2. En J calcula el valor de cada venta: `=E2*G2` (cantidad × precio).
3. En K calcula la comisión con la tabla de tramos: `=J2*BUSCARX(J2;Comisiones!A:A;Comisiones!B:B;;-1)` (el `-1` busca el tramo exacto o el inmediatamente inferior).
4. Responde con SUMAR.SI.CONJUNTO: ventas totales, ventas de café, ventas de Cartagena y comisión total.
5. **El error de BUSCARV:** escribe `=BUSCARV(D2;Productos!A:C;3)` sin el FALSO en una copia del catálogo **desordenada** y compara.

```python
""" + TIENDA + r"""
comisiones = pd.DataFrame({"desde": [0, 20000, 50000, 80000], "comision": [0.0, 0.02, 0.03, 0.05]})
v = (ventas.merge(productos, on="producto_id", how="left", validate="many_to_one")
           .merge(clientes[["cliente_id", "ciudad"]], on="cliente_id", how="left", validate="many_to_one"))
v["valor"] = v["cantidad"] * v["precio"]
v["pct_comision"] = comisiones["comision"].values[np.searchsorted(comisiones["desde"].values, v["valor"].values, side="right") - 1]
v["comision"] = v["valor"] * v["pct_comision"]
print(v[["venta_id", "producto_id", "precio", "categoria", "ciudad", "valor", "pct_comision", "comision"]].head(6).to_string(index=False))

print(f"\nVentas totales: {v['valor'].sum():,.0f}")
print(f"Ventas de café: {v.loc[v['categoria'] == 'Café', 'valor'].sum():,.0f}")
print(f"Ventas de Cartagena: {v.loc[v['ciudad'] == 'Cartagena', 'valor'].sum():,.0f}")
print(f"Comisión total: {v['comision'].sum():,.0f}")
print("Ventas por tramo de comisión:", v["pct_comision"].value_counts().sort_index().to_dict())

desordenado = productos.sample(frac=1, random_state=3).reset_index(drop=True)
def buscarv_aprox(codigo, tabla):          # imita BUSCARV(...;VERDADERO): búsqueda binaria que supone la columna ordenada
    claves, lo, hi = list(tabla["producto_id"]), 0, len(tabla) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        lo, hi = (mid + 1, hi) if claves[mid] <= codigo else (lo, mid - 1)
    return np.nan if hi < 0 else tabla.loc[hi, "precio"]
precio_errado = v["producto_id"].map(lambda c: buscarv_aprox(c, desordenado))
print(f"\nCon BUSCARV aproximado sobre un catálogo desordenado: {(precio_errado != v['precio']).mean():.0%} de las ventas toman un precio equivocado o #N/D")
print(f"Con el catálogo ordenado: {(v['producto_id'].map(lambda c: buscarv_aprox(c, productos)) != v['precio']).mean():.0%} de errores")
```

**Interpretación:** con las tres tablas integradas, las ventas de 2025 suman 170.209.500 pesos: 53.477.400 de café y 20.506.400 en Cartagena. La comisión por tramos suma 4.038.145 pesos; casi la mitad de las ventas (2.780) son menores de 20.000 pesos y no generan comisión, y solo 277 alcanzan el tramo de 5%. El experimento con BUSCARV aproximado es contundente: la búsqueda aproximada es binaria y supone la columna ordenada, así que sobre un catálogo desordenado 90% de las ventas reciben el precio de otro producto o #N/D, sin ningún aviso; con el mismo catálogo ordenado, el error es 0%. Con códigos, la coincidencia debe ser siempre exacta: BUSCARX lo es por defecto, y BUSCARV necesita el FALSO.
"""),
    quiz(4, 6, "Quiz Módulo 4", [
        Q("Si se omite el último argumento de BUSCARV, la coincidencia es:", ["Exacta", "Aproximada", "Por comodines", "Un error"], 1, ""),
        Q("Una ventaja de BUSCARX es que:", ["Solo busca a la derecha", "Puede buscar a la izquierda y no se rompe al insertar columnas", "Es más antigua", "Exige datos ordenados"], 1, ""),
        Q("=COINCIDIR(\"Cali\";A2:A10;0) devuelve:", ["El valor de Cali", "La posición de Cali en el rango", "VERDADERO", "Una referencia"], 1, ""),
        Q("Para asignar una comisión por tramos con BUSCARX se usa modo de coincidencia:", ["0", "-1 (exacta o siguiente menor)", "2", "1 siempre"], 1, ""),
        Q("INDIRECTO y DESREF tienen el inconveniente de ser:", ["Inexactas", "Volátiles (se recalculan siempre)", "Exclusivas de Mac", "Obsoletas"], 1, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 5
# ---------------------------------------------------------------------------
M5 = module(5, "Módulo 5 (Básico): Tablas, Orden, Filtros, Validación y Formato Condicional", [
    L(5, 1, "5.1 Rangos frente a tablas de Excel", "lectura", r"""
### Organizar los datos como base de datos
Antes de cualquier análisis, los datos deben tener forma de tabla:
- **Una fila por registro** (una venta, un empleado) y **una columna por variable**.
- **Una sola fila de encabezados**, con nombres únicos y sin celdas vacías.
- **Sin celdas combinadas, sin filas en blanco y sin subtotales** en medio de los datos.
- Un tipo de dato por columna.

Las hojas "para imprimir" (títulos combinados, totales intercalados, colores como única información) son difíciles de analizar.

### Convertir en tabla (Ctrl + T)
Una **tabla de Excel** (Insertar > Tabla) agrega:
| Ventaja | Detalle |
|---|---|
| Crece sola | Las filas nuevas quedan incluidas en fórmulas, gráficos y tablas dinámicas |
| Fórmulas automáticas | Una fórmula en una columna se copia a toda la columna |
| Referencias estructuradas | `=[@cantidad]*[@precio]` en lugar de `=E2*F2` |
| Filtros y orden | Botones en los encabezados |
| Fila de totales | Con SUBTOTALES que respetan los filtros |
| Nombre | La tabla se llama, por ejemplo, `Ventas`, y se usa en cualquier fórmula del libro |

### Referencias estructuradas
| Referencia | Significa |
|---|---|
| `Ventas[valor]` | Toda la columna valor |
| `[@valor]` | El valor de la misma fila |
| `Ventas[#Totales]` | La fila de totales |
| `Ventas[[cliente_id]:[canal]]` | Un bloque de columnas |

`=SUMAR.SI.CONJUNTO(Ventas[valor];Ventas[canal];"Web")` se entiende sin mirar la hoja, y sigue funcionando cuando la tabla crece.

### Nombre de la tabla
Cámbielo en Diseño de tabla > Nombre de la tabla. "Tabla1" no dice nada; "Ventas2025" sí.
"""),
    L(5, 2, "5.2 Ordenar, filtrar, quitar duplicados y SUBTOTALES", "lectura", r"""
### Ordenar
Datos > Ordenar permite varios niveles: por ciudad, y dentro de cada ciudad por valor descendente. También se puede ordenar por color o por una lista personalizada (lunes, martes…; bajo, medio, alto).

Seleccione **todos** los datos (o use una tabla) antes de ordenar: ordenar una sola columna desalinea los registros, y es uno de los errores más destructivos y difíciles de detectar.

### Filtros
- **Autofiltro:** valores, texto ("contiene"), números ("mayor que", "10 mejores"), fechas ("mes pasado", "este trimestre").
- **Filtro avanzado:** criterios escritos en un rango aparte, con condiciones Y (misma fila) y O (filas distintas); puede copiar el resultado a otro lugar.
- **Segmentaciones de datos:** botones visuales para filtrar tablas y tablas dinámicas (Módulo 7).

### SUBTOTALES y AGREGAR
`=SUMA()` suma también las filas ocultas por un filtro. `=SUBTOTALES(109;Ventas[valor])` (SUBTOTAL) suma **solo las visibles**:
| Código | Función | Ignora filas ocultas a mano |
|---|---|---|
| 1 / 101 | Promedio | 101 sí |
| 2 / 102 | Contar | 102 sí |
| 9 / 109 | Suma | 109 sí |

`=AGREGAR(9;6;rango)` (AGGREGATE) además ignora errores.

### Quitar duplicados
Datos > Quitar duplicados elimina las filas repetidas según las columnas elegidas. **Antes** de usarlo:
1. Haga una copia o trabaje sobre una tabla de la que tenga respaldo.
2. Cuente cuántos duplicados hay: `=CONTAR.SI.CONJUNTO(...)>1` en una columna auxiliar, o la función UNICOS (Módulo 6).
3. Decida qué columnas definen un registro único.

Excel informa cuántos valores eliminó: anote esa cifra en el registro de limpieza.

### Texto en columnas y Relleno rápido
- **Datos > Texto en columnas** separa "Barranquilla - Atlántico" en dos columnas.
- **Relleno rápido (Ctrl + E):** escriba el resultado deseado en una o dos filas y Excel deduce el patrón para el resto. Muy útil, pero no se actualiza si cambian los datos: para procesos repetibles, use fórmulas o Power Query.
"""),
    L(5, 3, "5.3 Validación de datos", "lectura", r"""
### Prevenir es más barato que limpiar
La validación de datos (Datos > Validación de datos) restringe lo que se puede escribir en una celda.

### Tipos de validación
| Tipo | Ejemplo |
|---|---|
| Número entero | Cantidad entre 1 y 1.000 |
| Decimal | Descuento entre 0 y 0,3 |
| Lista | Canal: Tienda, Web, WhatsApp |
| Fecha | Entre el 01/01/2026 y el 31/12/2026 |
| Longitud del texto | Cédula de 6 a 10 dígitos |
| Personalizada | Una fórmula que debe dar VERDADERO |

### Listas desplegables
La fuente puede escribirse (`Tienda;Web;WhatsApp`) o, mejor, apuntar a una columna de una tabla de parámetros, para que la lista se actualice sola. En Microsoft 365, la lista puede buscar mientras se escribe.

### Listas dependientes
La lista de municipios depende del departamento elegido: con matrices dinámicas, la fuente de la segunda lista es `=FILTRAR(Municipios[municipio];Municipios[departamento]=B2)`. En versiones anteriores se usaba INDIRECTO con rangos con nombre.

### Validaciones personalizadas útiles
| Regla | Fórmula |
|---|---|
| Código único en la columna | `=CONTAR.SI($A:$A;A2)=1` |
| Fecha de entrega no anterior al pedido | `=C2>=B2` |
| Correo con @ y punto | `=Y(ESNUMERO(HALLAR("@";D2));ESNUMERO(HALLAR(".";D2)))` |
| Celular colombiano | `=Y(LARGO(E2)=10;IZQUIERDA(E2;1)="3")` |

### Mensajes
- **Mensaje de entrada:** instrucción que aparece al seleccionar la celda.
- **Mensaje de error:** "Detener" impide el valor; "Advertencia" e "Información" solo avisan.

### Limitaciones
La validación no impide **pegar** valores inválidos encima, ni revisa los datos que ya existían. Datos > Validación de datos > **Rodear con un círculo datos no válidos** marca los existentes que no cumplen.
"""),
    L(5, 4, "5.4 Formato condicional", "lectura", r"""
### Que los datos avisen
El formato condicional cambia la apariencia de una celda según su valor (Inicio > Formato condicional).

### Tipos
| Tipo | Uso |
|---|---|
| Resaltar reglas de celdas | Mayor que, entre, texto que contiene, fechas, duplicados |
| Reglas superiores e inferiores | 10 mejores, por encima del promedio |
| Barras de datos | Una barra proporcional dentro de la celda |
| Escalas de color | Mapa de calor |
| Conjuntos de íconos | Flechas, semáforos |
| **Fórmula** | Cualquier condición, incluso sobre otra columna |

### Formato con fórmulas
La regla se escribe para la **primera fila** del rango y con las referencias como si se fuera a copiar:
```
=$H2>=4            → resalta toda la fila de los empleados con desempeño 4 o 5
=$G2>2*SMMLV       → resalta quienes no reciben auxilio de transporte
=CONTAR.SI($A:$A;$A2)>1   → resalta los códigos repetidos
```
El `$` antes de la columna hace que toda la fila tome el formato según la columna H; sin él, cada celda se evaluaría contra su propia columna.

### Buenas prácticas
- **Pocas reglas y con significado.** Un semáforo con colores sin leyenda confunde más que ayuda.
- **Rojo y verde solos no son accesibles** para las personas con daltonismo: combine color con íconos o texto.
- **Administrar reglas:** revise en qué orden se aplican y a qué rango; copiar y pegar filas multiplica reglas fragmentadas que vuelven lento el libro.
- El formato condicional **no cambia** los valores: para contar las celdas resaltadas se usa la misma condición en CONTAR.SI.CONJUNTO, no el color.
"""),
    L(5, 5, "5.5 Práctica: limpiar y explorar ventas con tablas", "practica", SETUP + r"""
### Enunciado
La hoja **Ventas_exportadas** trae las ventas de Tienda Caribe tal como salieron del sistema: con filas duplicadas.
1. Convierte el rango en tabla (Ctrl + T) y llámala `VentasRaw`.
2. Cuenta los duplicados con una columna auxiliar `=CONTAR.SI.CONJUNTO([venta_id];[@venta_id])>1` y luego elimínalos con **Quitar duplicados** sobre `venta_id`. Anota cuántos eliminó Excel.
3. Agrega la columna `valor` con una referencia estructurada y activa la fila de totales.
4. Filtra el canal **Web** y lee el total con SUBTOTALES. ¿Por qué SUMA da otro número?
5. Formato condicional: resalta las ventas de 100.000 pesos o más. ¿Cuántas son?
6. Validación: en la columna `canal`, crea una lista desplegable con los tres canales válidos.

```python
""" + TIENDA + r"""
v = ventas.merge(productos[["producto_id", "precio"]], on="producto_id")
rng2 = np.random.default_rng(55)
dup = v.sample(37, random_state=7)
raw = pd.concat([v, dup]).sort_values("venta_id").reset_index(drop=True)
print("Filas exportadas:", len(raw), "| venta_id repetidos:", raw["venta_id"].duplicated().sum())

limpia = raw.drop_duplicates("venta_id").copy()
limpia["valor"] = limpia["cantidad"] * limpia["precio"]
print("Filas tras quitar duplicados:", len(limpia))
print(f"Total de la tabla: {limpia['valor'].sum():,.0f}")
web = limpia[limpia["canal"] == "Web"]
print(f"SUBTOTALES(109) con el filtro Web: {web['valor'].sum():,.0f} | ventas web: {len(web)}")
print(f"Ventas de 100.000 pesos o más: {(limpia['valor'] >= 100000).sum()}")
print(f"Efecto de no quitar duplicados en el total: {(raw['cantidad'] * raw['precio']).sum() - limpia['valor'].sum():+,.0f}")
```

**Interpretación:** la exportación trae 6.037 filas, de las cuales 37 son ventas repetidas. Si no se eliminan, el total queda inflado en 1.129.100 pesos. Tras quitarlas quedan las 6.000 ventas y el total cuadra con el de los módulos anteriores (170.209.500). Con el filtro del canal Web, SUBTOTALES muestra 50.178.600 pesos de 1.768 ventas, mientras que SUMA sigue sumando las filas ocultas. El formato condicional resalta 115 ventas de 100.000 pesos o más; para contarlas no se usa el color sino la misma condición en `=CONTAR.SI(VentasRaw[valor];">=100000")`.
"""),
    quiz(5, 6, "Quiz Módulo 5", [
        Q("Una ventaja de convertir un rango en tabla es que:", ["Se bloquea", "Crece sola e incluye filas nuevas en fórmulas y tablas dinámicas", "Elimina duplicados automáticamente", "Ordena los datos"], 1, ""),
        Q("=SUBTOTALES(109;Ventas[valor]) con un filtro aplicado suma:", ["Todas las filas", "Solo las filas visibles", "Solo las ocultas", "Nada"], 1, ""),
        Q("Ordenar una sola columna de una base sin seleccionar las demás:", ["Es la forma correcta", "Desalinea los registros", "No hace nada", "Crea una tabla"], 1, ""),
        Q("Para resaltar toda la fila según la columna H, la regla de formato usa:", ["=H2>=4", "=$H2>=4", "=H$2>=4", "=$H$2>=4"], 1, ""),
        Q("La validación de datos impide:", ["Pegar valores inválidos", "Escribir valores inválidos en la celda", "Los valores ya existentes inválidos", "Todo error"], 1, ""),
    ]),
])

MODULES = [M1, M2, M3, M4, M5]
