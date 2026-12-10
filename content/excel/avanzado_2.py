"""Nivel avanzado (II): Módulos 15 y 16 (tableros y colaboración; Python, IA, auditoría y proyecto integrador)."""
from ._helpers import lesson as L, quiz, Q, module
from ._datos import SETUP, TIENDA, AUDITORIA

# ---------------------------------------------------------------------------
# MÓDULO 15
# ---------------------------------------------------------------------------
M15 = module(15, "Módulo 15 (Avanzado): Tableros de Control, Protección y Colaboración", [
    L(15, 1, "15.1 Diseñar un tablero: de la pregunta al boceto", "lectura", r"""
### Un tablero no es una hoja llena de gráficos
Un **tablero de control** (dashboard) responde, en una pantalla, las preguntas que una persona concreta se hace con frecuencia. Si no se sabe quién lo usa y para qué, el resultado es una colección de gráficos que nadie mira.

### Antes de abrir Excel
1. **¿Quién lo usa?** La gerencia quiere ver el mes y la tendencia; el jefe de ventas, el detalle por vendedor.
2. **¿Qué decisión apoya?** Reforzar un canal, revisar un producto, perseguir una meta.
3. **¿Cada cuánto?** Diario, semanal, mensual: define el nivel de detalle y la automatización.
4. **¿Qué indicadores (KPI)?** Pocos, con meta y comparación: 4 a 6 en la parte superior.

### Un buen KPI tiene
| Elemento | Ejemplo |
|---|---|
| Valor actual | Ventas de diciembre: 21,5 millones |
| Comparación | +57,9% frente a noviembre |
| Referencia | Meta: 20 millones (cumplida) |
| Definición escrita | "Ventas = cantidad × precio, sin IVA, sin devoluciones" |

Un número sin comparación no dice si es bueno o malo.

### La estructura de lectura
Las personas leen una pantalla en forma de **Z** o **F**: arriba a la izquierda va lo más importante.
1. **Fila superior:** tarjetas con los KPI.
2. **Centro:** la tendencia (líneas) y la comparación principal (barras).
3. **Abajo o a la derecha:** el detalle (tabla, top 10).
4. **Un lado:** los filtros (segmentaciones), siempre en el mismo lugar.

### Boceto primero
Un boceto en papel o en una diapositiva antes de construir evita rehacer. Se muestra al usuario, se ajusta y solo entonces se construye.

### La arquitectura del libro
| Hoja | Contenido |
|---|---|
| Datos | Tablas cargadas con Power Query (no se editan a mano) |
| Cálculos | Tablas dinámicas, AGRUPARPOR, medidas |
| Tablero | Solo tarjetas, gráficos y segmentaciones |
| Notas | Definiciones, fuente, fecha de actualización, responsable |
"""),
    L(15, 2, "15.2 Construir el tablero en Excel", "lectura", r"""
### Las tarjetas de KPI
Una tarjeta es un cuadro de texto o una celda grande vinculada a un cálculo:
1. Insertar > Cuadro de texto, y en la barra de fórmulas escribir `=Calculos!B2`: el cuadro muestra el valor de esa celda y se actualiza.
2. En la celda de cálculo, `=TEXTO(B2/1000000;"0,0")&" M"` da el formato de millones.
3. La variación con flecha: `=SI(C2>=0;"▲ ";"▼ ")&TEXTO(ABS(C2);"0,0%")` y formato condicional verde o rojo.

### El selector de periodo
Una celda con validación de datos (lista de meses) o una segmentación de escala de tiempo. Con la celda `Mes_sel`, los cálculos se vuelven fórmulas:
```
Ventas mes   =SUMAR.SI.CONJUNTO(Ventas[valor];Ventas[mes];Mes_sel)
Mes anterior =SUMAR.SI.CONJUNTO(Ventas[valor];Ventas[mes];Mes_sel-1)
Variación    =Ventas_mes/Mes_anterior-1
Top 3        =TOMAR(AGRUPARPOR(Ventas[producto_id];Ventas[valor];SUMA;0;0;-2;Ventas[mes]=Mes_sel);3)
```

### Con tablas dinámicas
La alternativa sin fórmulas: varias tablas dinámicas en la hoja Cálculos, sus gráficos dinámicos en la hoja Tablero, y una segmentación de mes conectada a todas (Módulo 7). Es más fácil de construir; las fórmulas dan más control sobre el diseño.

### Detalles que hacen la diferencia
- **Quitar las líneas de cuadrícula** (Vista > desmarcar Líneas de cuadrícula) y los encabezados de fila y columna.
- Una cuadrícula invisible: todas las tarjetas del mismo ancho, alineadas.
- Un máximo de 3 o 4 colores; el color de resalte solo para lo que exige atención.
- Fecha de actualización visible: `="Datos al "&TEXTO(MAX(Ventas[fecha]);"dd/mm/aaaa")`.
- Inmovilizar paneles o ajustar el zoom para que todo quepa en una pantalla sin desplazarse.

### Rendimiento
Muchas fórmulas volátiles (HOY, AHORA, DESREF, INDIRECTO, ALEATORIO) recalculan todo con cada cambio y vuelven lento el tablero. Prefiera tablas y referencias estructuradas a DESREF e INDIRECTO.

### Cuándo pasar a Power BI
Si el tablero necesita varios usuarios con permisos distintos, actualización automática en la nube, millones de filas o acceso desde el celular, Power BI es la herramienta: el modelo de datos y el DAX de Excel (Módulo 10) se reutilizan.
"""),
    L(15, 3, "15.3 Proteger libros, hojas y celdas", "lectura", r"""
### Tres niveles de protección
| Nivel | Qué impide | Dónde |
|---|---|---|
| **Celdas y hoja** | Modificar fórmulas o celdas bloqueadas | Revisar > Proteger hoja |
| **Estructura del libro** | Insertar, eliminar, ocultar o renombrar hojas | Revisar > Proteger libro |
| **Archivo** | Abrir o modificar el archivo sin contraseña | Archivo > Información > Proteger libro > Cifrar con contraseña |

### Proteger una hoja paso a paso
1. Todas las celdas vienen **bloqueadas** por defecto, pero el bloqueo solo actúa al proteger la hoja.
2. Seleccione las celdas de **entrada** (las que el usuario debe llenar), Formato de celdas > Proteger > desmarcar **Bloqueada**.
3. Opcional: marcar **Oculta** en las celdas con fórmulas para que no se vean en la barra.
4. Revisar > Proteger hoja: elegir qué se permite (seleccionar celdas desbloqueadas, usar filtros, usar tablas dinámicas) y, si se quiere, una contraseña.

Con formato condicional o un color de relleno, marque visualmente las celdas de entrada: el usuario sabe dónde escribir.

### Permitir rangos
Revisar > **Permitir editar rangos** asigna contraseñas distintas a distintas zonas de la hoja: cada jefe de área edita solo su presupuesto.

### Lo que la protección no es
La protección de hoja y de estructura **no es seguridad**: evita errores accidentales, pero existen métodos conocidos para quitarla. Para información confidencial:
- **Cifrar** el archivo con contraseña (Archivo > Información), que sí usa cifrado fuerte.
- Mejor aún, controlar el acceso desde OneDrive o SharePoint (con quién se comparte y con qué permisos) o con etiquetas de confidencialidad de la organización.
- No enviar datos personales que no se necesitan: la mejor protección de un dato es no compartirlo (Ley 1581 de 2012 de protección de datos personales en Colombia).

### Ocultar no es proteger
Una hoja oculta se muestra con dos clics. Una hoja "muy oculta" (desde VBA) no aparece en el menú, pero tampoco es seguridad.
"""),
    L(15, 4, "15.4 Colaborar: coautoría, comentarios y control de versiones", "lectura", r"""
### Coautoría
Un libro guardado en **OneDrive o SharePoint** puede editarse por varias personas al mismo tiempo, en Excel de escritorio, en la web o en el móvil. Se ve quién está en cada celda y los cambios aparecen en segundos. Requisitos: formato .xlsx o .xlsm, guardado automático activado y ninguna función incompatible (por ejemplo, el antiguo "libro compartido").

### Comentarios y notas
| Herramienta | Uso |
|---|---|
| **Comentarios** (Revisar > Nuevo comentario) | Conversaciones con hilos y menciones (@nombre envía un aviso) |
| **Notas** | Anotaciones fijas, como las antiguas notas amarillas |

Los comentarios se resuelven cuando la conversación termina, y quedan en el historial.

### Vistas de hoja
Cuando varias personas filtran u ordenan la misma tabla al mismo tiempo, los filtros de uno afectan a los otros. Las **vistas de hoja** (Vista > Vista de hoja > Nueva) permiten que cada uno tenga sus filtros sin cambiar lo que ven los demás.

### Historial de versiones
Archivo > Información > **Historial de versiones** (en OneDrive y SharePoint) guarda versiones automáticas: se puede ver quién cambió qué y restaurar una versión anterior. Es la red de seguridad frente a un error o un borrado.

### Mostrar cambios
Revisar > **Mostrar cambios** lista las modificaciones recientes de celdas con autor, fecha y valor anterior (en libros en la nube).

### Reglas de un libro compartido
1. Un **responsable** del libro y de su estructura.
2. Las hojas de datos solo se modifican por Power Query o por quien corresponde.
3. Las hojas de cálculo y del tablero, protegidas.
4. Una hoja **Notas** con definiciones, fuentes, fecha de actualización y registro de cambios importantes.
5. Nada de "Informe_final_v3_ahora_si.xlsx": un solo archivo en la nube con historial de versiones.
"""),
    L(15, 5, "15.5 Práctica: el tablero de ventas del mes", "practica", SETUP + r"""
### Enunciado
El libro trae la hoja `Ventas` (con mes, producto, ciudad, canal y valor), una hoja `Calculos` vacía y una hoja `Tablero` con el boceto de las zonas. Construye el tablero de diciembre:
1. En `Calculos`, una celda `Mes_sel` con lista desplegable de 1 a 12 y las fórmulas de 15.2 para: ventas del mes, pedidos, clientes distintos, ticket medio y variación frente al mes anterior.
2. En `Tablero`, cinco tarjetas de KPI vinculadas a esos cálculos.
3. Un gráfico de líneas con las ventas de los 12 meses y el mes seleccionado resaltado; un gráfico de barras con las ventas por canal del mes; y el top 3 de productos.
4. Desbloquea solo la celda `Mes_sel`, protege la hoja `Tablero` y comprueba que al cambiar el mes todo se actualiza.

```python
import matplotlib.pyplot as plt
""" + TIENDA + r"""
v = (ventas.merge(productos, on="producto_id").merge(clientes[["cliente_id", "ciudad"]], on="cliente_id"))
v["valor"] = v["cantidad"] * v["precio"]
v["mes"] = v["fecha"].dt.month
mes_sel = 12
m, ant = v[v.mes == mes_sel], v[v.mes == mes_sel - 1]
kpi = {"Ventas": m["valor"].sum(), "Pedidos": len(m), "Clientes": m["cliente_id"].nunique(), "Ticket medio": m["valor"].sum() / len(m)}
var = kpi["Ventas"] / ant["valor"].sum() - 1
for k, x in kpi.items():
    print(f"{k}: {x:,.0f}")
print(f"Variación frente al mes anterior: {var:+.2%}")
top3 = m.groupby("producto_id")["valor"].sum().sort_values(ascending=False).head(3)
print("Top 3 productos:", {p: f"{x:,.0f}" for p, x in top3.items()})
canal = m.groupby("canal")["valor"].sum().sort_values()
print("Ventas por canal en el mes:", {c: f"{x:,.0f}" for c, x in canal.items()})
print(f"Participación de la tienda física en el mes: {canal['Tienda'] / canal.sum():.1%}")

fig = plt.figure(figsize=(13, 7))
tarjetas = [("Ventas", f"{kpi['Ventas'] / 1e6:,.1f} M"), ("Variación", f"{var:+.1%}"), ("Pedidos", f"{kpi['Pedidos']:,}"),
            ("Clientes", f"{kpi['Clientes']:,}"), ("Ticket medio", f"{kpi['Ticket medio']:,.0f}")]
for i, (t, x) in enumerate(tarjetas):
    a = fig.add_axes([0.03 + i * 0.194, 0.80, 0.175, 0.15]); a.axis("off")
    a.add_patch(plt.Rectangle((0, 0), 1, 1, color="#eff6ff", transform=a.transAxes))
    a.text(0.5, 0.68, t, ha="center", fontsize=11, color="#475569", transform=a.transAxes)
    a.text(0.5, 0.25, x, ha="center", fontsize=19, weight="bold", color="#16a34a" if t == "Variación" else "#1e3a8a", transform=a.transAxes)
mensual = v.groupby("mes")["valor"].sum() / 1e6
a1 = fig.add_axes([0.05, 0.08, 0.55, 0.62])
a1.plot(mensual.index, mensual.values, "o-", color="#9ca3af"); a1.plot(mes_sel, mensual[mes_sel], "o", ms=12, color="#2563eb")
a1.set_title("Diciembre es el mes más alto del año", loc="left"); a1.set_xticks(range(1, 13)); a1.set_ylabel("Millones")
a2 = fig.add_axes([0.68, 0.08, 0.29, 0.62])
a2.barh(canal.index, canal.values / 1e6, color=["#9ca3af", "#9ca3af", "#2563eb"]); a2.set_title("Ventas por canal (millones)", loc="left")
plt.show()
```

**Interpretación:** con `Mes_sel = 12`, las cinco tarjetas muestran 21,5 millones de ventas, una variación de +57,9% frente a noviembre, 759 pedidos, 240 clientes distintos y un ticket medio de 28.347 pesos. El top 3 lo forman dos cafés (P003 y P001) y un producto de aseo (P029). La tienda física vende 12,1 millones en diciembre, 56,2% del mes, casi igual que su participación anual (55,6%): el pico de diciembre no cambió la mezcla de canales. El gráfico de líneas, con el mes elegido resaltado y el resto en gris, deja claro dónde está el mes frente al año. Al cambiar `Mes_sel` todo se recalcula, y con la hoja protegida el usuario solo puede tocar esa celda.
"""),
    quiz(15, 6, "Quiz Módulo 15", [
        Q("Lo primero al diseñar un tablero es:", ["Elegir los colores", "Definir quién lo usa y qué decisiones apoya", "Insertar todos los gráficos posibles", "Proteger la hoja"], 1, ""),
        Q("Un KPI útil incluye, además del valor:", ["Una animación", "Una comparación o una meta", "Un gráfico 3D", "Todos los decimales"], 1, ""),
        Q("Para que el usuario solo pueda escribir en ciertas celdas de una hoja protegida hay que:", ["Ocultar las demás", "Desbloquear esas celdas antes de proteger la hoja", "Cifrar el archivo", "Usar una macro"], 1, ""),
        Q("La protección de hoja con contraseña:", ["Es seguridad fuerte para datos confidenciales", "Evita errores accidentales, pero no es seguridad fuerte", "Cifra el archivo", "Impide abrir el libro"], 1, ""),
        Q("Para que varias personas filtren la misma tabla sin afectarse entre sí se usan:", ["Vistas de hoja", "Macros", "Hojas ocultas", "Copias del archivo"], 0, ""),
    ]),
])

# ---------------------------------------------------------------------------
# MÓDULO 16
# ---------------------------------------------------------------------------
M16 = module(16, "Módulo 16 (Avanzado): Python en Excel, IA, Auditoría de Modelos y Proyecto Integrador", [
    L(16, 1, "16.1 Python en Excel", "lectura", r"""
### Qué es
**Python en Excel** permite escribir código Python dentro de una celda con la función `=PY(` (o Ctrl + Alt + Mayús + P). Está disponible de forma general en Microsoft 365 para empresas en Windows, y se ha ido extendiendo a otras ediciones y plataformas; su disponibilidad depende de la licencia.

### Cómo funciona
- El código se ejecuta en la **nube de Microsoft** (Azure), en un entorno aislado con la distribución Anaconda: pandas, NumPy, matplotlib, seaborn, statsmodels y scikit-learn ya vienen instalados.
- Los datos de Excel entran con `xl()`: `df = xl("Ventas[#Todo]", headers=True)` convierte la tabla en un DataFrame de pandas.
- El resultado vuelve a la celda como **objeto de Python** (una tarjeta que se puede inspeccionar) o como **valores de Excel** que se desbordan.
- Las celdas de Python se calculan en orden: de izquierda a derecha y de arriba abajo, hoja por hoja.

### Ejemplo
```python
df = xl("Ventas[#Todo]", headers=True)
df["valor"] = df["cantidad"] * df["precio"]
df.groupby("ciudad")["valor"].sum().sort_values(ascending=False)
```
Con el resultado como valores de Excel, aparece la tabla de ventas por ciudad.

### Lo que aporta
- Análisis que en Excel son difíciles: regresiones con diagnóstico, agrupamiento (k-medias), limpieza con expresiones complejas, gráficos estadísticos (seaborn).
- Reproducibilidad: el análisis queda escrito como código dentro del libro.
- Simulaciones con semilla (`np.random.default_rng(2026)`): resultados que no cambian con cada recálculo, a diferencia de ALEATORIO().

### Límites
| Límite | Consecuencia |
|---|---|
| No tiene acceso a internet ni a los archivos del computador | Solo trabaja con los datos del libro (es una medida de seguridad) |
| No se pueden instalar paquetes adicionales | Solo la lista de Anaconda incluida |
| Requiere conexión | Sin internet, las celdas no se recalculan |
| Tiempo de cómputo | Las licencias tienen un nivel de cálculo estándar y uno prioritario |

### Python en Excel o Python aparte
Python en Excel es ideal cuando el resultado debe vivir en el libro y lo usarán personas que trabajan en Excel. Para proyectos grandes, automatización o modelos que se reutilizan, un entorno de Python completo (Jupyter, VS Code) sigue siendo mejor, como en el curso de Análisis de Datos.
"""),
    L(16, 2, "16.2 Copilot y la inteligencia artificial en Excel", "lectura", r"""
### Qué hace Copilot en Excel
**Copilot** (con licencia de Microsoft 365 Copilot o algunos planes personales) permite pedir en lenguaje natural:
- Fórmulas: "una columna con la antigüedad en años de cada empleado".
- Resúmenes y gráficos: "muestra las ventas por ciudad en un gráfico de barras".
- Formato condicional: "resalta los salarios por encima del promedio".
- Análisis con Python: "pronostica las ventas de los próximos tres meses" (genera el código de Python en Excel).

También existe una **función COPILOT** (en vista previa para los programas de prueba de Microsoft durante 2025) que usa un modelo de lenguaje dentro de una celda: `=COPILOT("Clasifica este comentario como positivo, negativo o neutro";A2)`.

### La advertencia que Microsoft mismo hace
Microsoft recomienda **no** usar la función COPILOT para cálculos numéricos ni para tareas en las que la exactitud sea crítica o que requieran reproducibilidad: sus resultados pueden variar entre recálculos y pueden ser incorrectos. Para sumar, contar, buscar o calcular, las funciones de Excel son exactas; un modelo de lenguaje no lo es.

### Dónde ayuda y dónde no
| Ayuda | Cuidado |
|---|---|
| Escribir una fórmula compleja que luego se revisa | Aceptar una fórmula sin entenderla |
| Clasificar textos (comentarios, motivos de reclamo) | Cálculos financieros o contables |
| Proponer gráficos y resúmenes iniciales | Conclusiones que se presentan sin verificar |
| Explicar qué hace una fórmula heredada | Datos personales o confidenciales enviados sin autorización |

### La regla
La IA es un **asistente**, no un auditor. Todo lo que produce se verifica con los métodos de este curso: celdas de control, una suma que cuadre, un caso calculado a mano. Si no se puede verificar, no se usa en un informe.

### Datos y privacidad
Antes de usar herramientas de IA con datos de la organización, hay que conocer las políticas internas: Copilot para empresas procesa los datos dentro del entorno de Microsoft 365 de la organización, pero pegar una nómina en un asistente de IA público es otra cosa. La Ley 1581 de 2012 aplica igual a una hoja de cálculo que a una base de datos.
"""),
    L(16, 3, "16.3 Auditar un modelo ajeno: método en seis pasos", "lectura", r"""
### El escenario
Un día llega un libro hecho por otra persona: "revísalo antes de que se presente a la junta". No hay documentación, hay cinco hojas y cientos de fórmulas. ¿Por dónde empezar?

### 1. Entender antes de revisar
¿Qué pregunta responde el modelo? ¿Cuáles son las entradas (parámetros, datos) y cuáles las salidas (el total, el indicador que se presentará)? Dibuje el flujo: de qué hojas salen los datos y a dónde llegan.

### 2. Revisar los parámetros
Los supuestos son la fuente de los errores más caros: un salario mínimo del año anterior, una tasa nominal tratada como efectiva, una jornada desactualizada. Compárelos con su fuente oficial.

### 3. Buscar valores escritos a mano
Inicio > Buscar y seleccionar > **Ir a Especial > Constantes** (solo números) sobre las columnas que deberían ser fórmulas. Un número en medio de una columna calculada es una fórmula sobrescrita. **Mostrar fórmulas** (Ctrl + ´) también revela números escritos dentro de fórmulas (`=SI(E9<=2*SMMLV;200000;0)`).

### 4. Revisar la consistencia de las fórmulas
En una columna, todas las fórmulas deberían tener la misma estructura. Excel marca con un triángulo verde las **fórmulas incoherentes** con sus vecinas. Rastrear precedentes en una celda sospechosa muestra si apunta a la fila correcta.

### 5. Verificar los totales
¿El rango de la suma incluye todas las filas? Compare el total con `=SUBTOTALES(9;columna)` o con la barra de estado (seleccionar la columna completa muestra la suma).

### 6. Recalcular de forma independiente
La prueba definitiva: recalcular las salidas principales con otro método (una tabla dinámica, Power Query o Python) y comparar. Si coinciden, el modelo es confiable; si no, la diferencia lleva a los errores.

### El informe de auditoría
Por cada hallazgo: celda, descripción, impacto en pesos sobre el resultado y corrección propuesta. Ordene por impacto: la junta necesita saber primero qué cambia la decisión.
"""),
    L(16, 4, "16.4 Proyecto integrador", "lectura", r"""
### El reto
El proyecto final integra el curso en un solo libro profesional. Elija **uno** de dos casos:

**Caso A. Tienda Caribe: informe comercial anual.** Con los archivos de ventas, productos y clientes.

**Caso B. Nómina: tablero de gestión humana.** Con la nómina de 40 empleados y los parámetros de 2026.

### Requisitos
| Componente | Módulos | Evidencia |
|---|---|---|
| Datos cargados y limpiados con Power Query, sin edición manual | 5, 9 | Consultas con pasos con nombre |
| Modelo con relaciones o tablas bien estructuradas | 5, 10 | Diagrama o tablas con nombre |
| Al menos 5 medidas o cálculos clave (con LET o DAX) | 3, 6, 10 | Hoja Cálculos documentada |
| Un análisis de hipótesis o pronóstico | 11, 12 | Escenarios, tabla de datos o PRONOSTICO.ETS con su error |
| Tablero de una pantalla con KPI, 3 gráficos y segmentaciones | 7, 8, 15 | Hoja Tablero protegida |
| Hoja de controles que verifique los totales | 13, 16 | Controles en verde |
| Una automatización o función propia | 13, 14 | LAMBDA con nombre, macro u Office Script |
| Hoja Notas con definiciones, fuentes y supuestos | 1, 15 | Documento dentro del libro |

### Criterios de evaluación
| Criterio | Peso |
|---|---|
| Exactitud de los cálculos (los controles cuadran) | 30% |
| Estructura y reproducibilidad (Power Query, tablas, sin valores fijos) | 25% |
| Comunicación (el tablero responde preguntas claras) | 25% |
| Documentación | 10% |
| Automatización o análisis avanzado | 10% |

### La presentación
Cinco minutos: la pregunta, el tablero, tres hallazgos y una recomendación. Seguida de una demostración: se cambian los datos de origen (un mes nuevo), se actualiza y todo debe recalcularse sin tocar una fórmula.

### Un consejo final
Excel es la herramienta de análisis más usada del mundo porque está en todas partes. Lo que diferencia a un usuario avanzado no es conocer más funciones: es construir libros que **otra persona pueda entender, actualizar y confiar en ellos**.
"""),
    L(16, 5, "16.5 Práctica: auditoría de una liquidación con errores", "practica", SETUP + r"""
### Enunciado
El libro trae la hoja `Liquidacion`, hecha por otra persona, con el salario, el auxilio de transporte, las horas extra y el devengado de los 40 empleados, y una hoja `Parametros`. El total reportado a la gerencia está en la última fila. El libro tiene **cinco errores** plantados. Aplica el método de 16.3:
1. Revisa los parámetros contra la normativa vigente (salario mínimo y auxilio de 2026, jornada de 42 horas semanales desde julio de 2026).
2. Usa **Ir a Especial > Constantes** en la columna del devengado y **Mostrar fórmulas** en las columnas del auxilio y de las horas extra.
3. Busca las fórmulas incoherentes (triángulos verdes) y rastrea sus precedentes.
4. Revisa el rango de la suma total.
5. Recalcula el total correcto y llena una tabla de hallazgos: celda, error, impacto en pesos y corrección.

```python
""" + AUDITORIA + r"""
print(f"Total reportado en el libro: {total_libro:,.0f}")
print(f"Total correcto:              {liq['devengado'].sum():,.0f}")
print(f"Diferencia:                  {liq['devengado'].sum() - total_libro:,.0f}")

fila = lambda i: i + 2          # fila de Excel (encabezado en la fila 1)
hallazgos = []
imp1 = (liq["valor_extras"] - redondear(liq["salario"] / HORAS_LIBRO * 1.25 * liq["horas_extra"])).sum()
hallazgos.append(("Parametros!B4", "HORAS_MES = 240 (jornada de 48 horas); con 42 horas semanales es 210", imp1))
hallazgos.append((f"F{fila(e_aux)}", f"Auxilio escrito a mano (200.000) en lugar de AUXILIO, para {liq.loc[e_aux, 'id']}", liq.loc[e_aux, "auxilio"] - 200_000))
correcta_240 = float(redondear(liq.loc[e_ref, "salario"] / HORAS_LIBRO * 1.25 * liq.loc[e_ref, "horas_extra"]))
hallazgos.append((f"G{fila(e_ref)}", f"Horas extra de {liq.loc[e_ref, 'id']} calculadas con la fila de arriba", correcta_240 - lib.loc[e_ref, "valor_extras"]))
devengado_240 = liq.loc[e_val, "salario"] + liq.loc[e_val, "auxilio"] + float(redondear(liq.loc[e_val, "salario"] / HORAS_LIBRO * 1.25 * liq.loc[e_val, "horas_extra"]))
hallazgos.append((f"H{fila(e_val)}", f"Devengado de {liq.loc[e_val, 'id']} sobrescrito con el número {valor_tecleado:,.0f}", devengado_240 - valor_tecleado))
hallazgos.append((f"H{fila(40)}", f"=SUMA(H2:H{filas_total + 1}) deja por fuera las 3 últimas filas", lib["devengado"].iloc[filas_total:].sum()))
tabla = pd.DataFrame(hallazgos, columns=["celda", "error", "impacto"]).sort_values("impacto", key=abs, ascending=False)
print("\n", tabla.to_string(index=False))
print(f"\nSuma de los impactos: {tabla['impacto'].sum():,.0f}  (debe ser igual a la diferencia)")
```

*Los impactos de los errores 2 a 5 se miden con el divisor del libro (240) y el del error 1 sobre todas las filas con el divisor correcto, para que la suma de los impactos sea exactamente la diferencia entre los dos totales.*

**Interpretación:** el total reportado (201.943.690) se queda corto en 15.143.068 pesos frente al correcto (217.086.758), un 7% de la nómina. Ordenados por impacto, los hallazgos son: (1) la suma total deja por fuera las 3 últimas filas y explica 13,9 millones, el error más caro y el más fácil de detectar comparando con la barra de estado; (2) el divisor de 240 horas, que corresponde a la jornada de 48 horas, subvalora las horas extra de todos en 852.902 pesos; (3) el devengado de E025 escrito a mano (6.233.000) en lugar de la fórmula resta 317.417; (4) el auxilio de E012 escrito como 200.000 dentro de la fórmula resta 49.095; y (5) las horas extra de E018 calculadas con los datos de la fila de arriba restan 49.094. La suma de los cinco impactos es exactamente la diferencia, que es la prueba de que no queda ningún error sin encontrar. Dos de los cinco errores (el divisor y el auxilio fijo) no se ven mirando los resultados: solo aparecen al revisar parámetros y fórmulas.
"""),
    quiz(16, 6, "Quiz Módulo 16", [
        Q("En Python en Excel, los datos de una tabla se leen con:", ["read_csv", "xl()", "open()", "import excel"], 1, ""),
        Q("El código de Python en Excel se ejecuta:", ["En el computador del usuario con acceso a sus archivos", "En la nube de Microsoft, en un entorno aislado", "En el navegador", "En VBA"], 1, ""),
        Q("Según la propia Microsoft, la función COPILOT no debe usarse para:", ["Clasificar comentarios", "Cálculos numéricos donde la exactitud es crítica", "Resumir textos", "Generar ideas"], 1, ""),
        Q("Para encontrar números escritos a mano en una columna de fórmulas se usa:", ["Ir a Especial > Constantes", "Formato condicional", "Ordenar", "Segmentaciones"], 0, ""),
        Q("La prueba definitiva al auditar un modelo es:", ["Revisar los colores", "Recalcular las salidas con un método independiente y comparar", "Preguntar al autor", "Contar las hojas"], 1, ""),
    ]),
])

MODULES = [M15, M16]
