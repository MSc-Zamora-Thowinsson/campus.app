"""Libros de práctica (.xlsx) del curso de Excel.

Cada libro se construye ejecutando las mismas cadenas de datos que usan las soluciones en Python
(content/excel/_datos.py y content/analisis/_datos.py), de modo que los datos del libro y los de la
solución son idénticos. Las fórmulas se escriben con openpyxl en la sintaxis interna de Excel (inglés y
coma); Excel las muestra en el idioma y con el separador de cada usuario.
"""
import contextlib
import io
import re
from datetime import datetime
from functools import lru_cache

import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.table import Table, TableStyleInfo

AZUL = PatternFill("solid", fgColor="1E3A8A")
ENTRADA = PatternFill("solid", fgColor="FEF9C3")
BLANCO = Font(color="FFFFFF", bold=True)
NEGRITA = Font(bold=True)
MILES = '#,##0'
FECHA = 'dd/mm/yyyy'

LIBROS = {f"m{i:02d}": n for i, n in enumerate([
    "", "Cotizacion", "Nomina_textos_fechas", "Nomina_liquidacion", "Ventas_busquedas", "Ventas_exportadas",
    "Matrices_dinamicas", "Tablas_dinamicas", "Graficos", "Informes_mensuales", "Modelo_de_datos",
    "Finanzas", "Viviendas_y_pronostico", "Contactos", "Macro_por_ciudad", "Tablero", "Auditoria"], start=0) if i}


# --------------------------------------------------------------------------- utilidades
def _exec(codigo):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(codigo, ns)
    return ns


def _datos(nombre):
    from content.excel import _datos as D
    return _exec(getattr(D, nombre))


def _practica(sufijo):
    """Ejecuta el código de la práctica (para datos definidos dentro de ella)."""
    import matplotlib
    matplotlib.use("Agg")
    from content.excel import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
    for mod in (basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2):
        for m in mod.MODULES:
            for l in m["lessons"]:
                if l["id"].endswith(sufijo):
                    return _exec(re.search(r"```python\n(.*?)```", l["content"], re.S).group(1))
    raise KeyError(sufijo)


def _enunciado(sufijo):
    from content.excel import basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2
    for mod in (basico, intermedio_1, intermedio_2, avanzado_1, avanzado_2):
        for m in mod.MODULES:
            for l in m["lessons"]:
                if l["id"].endswith(sufijo):
                    c = l["content"]
                    i, j = c.find("### Enunciado"), c.find("```python")
                    return l["title"], c[i + len("### Enunciado"):j].strip()
    return sufijo, ""


def _instrucciones(wb, sufijo, hojas):
    ws = wb.active
    ws.title = "Instrucciones"
    titulo, texto = _enunciado(sufijo)
    ws["A1"] = titulo
    ws["A1"].font = Font(bold=True, size=14, color="1E3A8A")
    ws["A2"] = "Curso de Excel (Básico, Intermedio y Avanzado) · J. Zamora"
    ws["A2"].font = Font(italic=True, color="64748B")
    fila = 4
    texto = re.sub(r"```vba.*?```", "[El código VBA está en el enunciado de la lección en el campus.]", texto, flags=re.S)
    for linea in texto.splitlines():
        linea = re.sub(r"\*\*|`", "", linea).strip()
        if not linea:
            continue
        ws.cell(fila, 1, linea).alignment = Alignment(wrap_text=True, vertical="top")
        fila += 1
    fila += 1
    ws.cell(fila, 1, "Hojas de este libro: " + ", ".join(hojas)).font = NEGRITA
    ws.cell(fila + 1, 1, "Las celdas en amarillo son entradas o parámetros. Compara tus resultados con los retos del campus.")
    ws.column_dimensions["A"].width = 120


def _encabezado(ws, fila, nombres, col=1):
    for j, n in enumerate(nombres):
        c = ws.cell(fila, col + j, n)
        c.fill, c.font = AZUL, BLANCO
        c.alignment = Alignment(horizontal="center")


def _hoja_df(wb, nombre, df, tabla=None, formatos=None):
    ws = wb.create_sheet(nombre)
    _encabezado(ws, 1, list(df.columns))
    for fila in df.itertuples(index=False):
        ws.append([(x.to_pydatetime() if isinstance(x, pd.Timestamp) else (x.item() if isinstance(x, np.generic) else x)) for x in fila])
    formatos = formatos or {}
    for j, col in enumerate(df.columns, start=1):
        letra = get_column_letter(j)
        fmt = formatos.get(col)
        if fmt is None and pd.api.types.is_datetime64_any_dtype(df[col]):
            fmt = FECHA
        elif fmt is None and pd.api.types.is_float_dtype(df[col]):
            fmt = MILES
        if fmt:
            for c in ws[letra][1:]:
                c.number_format = fmt
        ws.column_dimensions[letra].width = max(11, min(28, len(str(col)) + 4))
    if tabla:
        t = Table(displayName=tabla, ref=f"A1:{get_column_letter(df.shape[1])}{len(df) + 1}")
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
    ws.freeze_panes = "A2"
    return ws


def _nombre(wb, nombre, ref):
    wb.defined_names[nombre] = DefinedName(nombre, attr_text=ref)


def _parametros(wb, filas, titulo="Parametros"):
    ws = wb.create_sheet(titulo)
    _encabezado(ws, 1, ["Parámetro", "Valor", "Nombre definido", "Nota"])
    for i, (desc, valor, nombre, nota) in enumerate(filas, start=2):
        ws.cell(i, 1, desc)
        c = ws.cell(i, 2, valor)
        c.fill = ENTRADA
        if isinstance(valor, (int, float)) and abs(valor) >= 1000:
            c.number_format = MILES
        ws.cell(i, 3, nombre)
        ws.cell(i, 4, nota)
        if nombre:
            _nombre(wb, nombre, f"{titulo}!$B${i}")
    for col, w in zip("ABCD", (36, 16, 18, 60)):
        ws.column_dimensions[col].width = w
    return ws


def _tienda():
    from content.analisis._datos import TIENDA
    ns = _exec(TIENDA)
    return ns["ventas"], ns["productos"], ns["clientes"]


def _ventas_completas(segmento=False, mes=False):
    ventas, productos, clientes = _tienda()
    cols = ["cliente_id", "ciudad"] + (["segmento"] if segmento else [])
    v = ventas.merge(productos, on="producto_id").merge(clientes[cols], on="cliente_id")
    v["valor"] = v["cantidad"] * v["precio"]
    if mes:
        v["mes"] = v["fecha"].dt.month
    return v


# --------------------------------------------------------------------------- libros
def _m01(wb):
    ns = _practica("m01_l05")
    cot = ns["cot"]
    ws = wb.create_sheet("Cotizacion")
    ws["A1"] = "Cotización · Distribuidora del Caribe"
    ws["A1"].font = Font(bold=True, size=13)
    ws["A2"], ws["B2"] = "Descuento comercial", 0.08
    ws["A3"], ws["B3"] = "IVA", 0.19
    for c in ("B2", "B3"):
        ws[c].number_format, ws[c].fill = "0%", ENTRADA
    _encabezado(ws, 6, ["N.º", "Producto", "Cantidad", "Precio unitario", "Subtotal", "Descuento", "Base gravable", "IVA", "Total"])
    for i, r in enumerate(cot.itertuples(index=False), start=7):
        ws.cell(i, 1, i - 6)
        ws.cell(i, 2, r.producto)
        ws.cell(i, 3, int(r.cantidad))
        ws.cell(i, 4, int(r.precio)).number_format = MILES
        for col in range(5, 10):
            ws.cell(i, col).number_format = MILES
    ws.cell(13, 2, "TOTAL").font = NEGRITA
    for col, w in zip("ABCDEFGHI", (6, 24, 10, 15, 14, 14, 15, 13, 14)):
        ws.column_dimensions[col].width = w
    return ["Cotizacion"]


def _nomina_df():
    nom = _datos("NOMINA")["nomina"].copy()
    nom["fecha_ingreso"] = pd.to_datetime(nom["fecha_ingreso"])
    return nom


def _m02(wb):
    ws = _hoja_df(wb, "Nomina", _nomina_df(), formatos={"salario": MILES})
    ws["K1"], ws["K2"] = "Fecha de corte", datetime(2026, 12, 31)
    ws["K1"].font = NEGRITA
    ws["K2"].number_format, ws["K2"].fill = FECHA, ENTRADA
    ws.column_dimensions["B"].width = 30
    return ["Nomina"]


def _m03(wb):
    ns = _datos("NOMINA")
    ws = _hoja_df(wb, "Nomina", _nomina_df(), formatos={"salario": MILES})
    ws.column_dimensions["B"].width = 30
    _parametros(wb, [("Salario mínimo mensual 2026", ns["SMMLV"], "SMMLV", "Actualizar cada año"),
                     ("Auxilio de transporte 2026", ns["AUXILIO"], "AUXILIO", "Para quienes devengan hasta 2 SMMLV"),
                     ("Horas mensuales", 210, "HORAS_MES", "42 horas semanales × 5 (Ley 2101 de 2021, desde julio de 2026)")])
    return ["Nomina", "Parametros"]


def _m04(wb):
    ventas, productos, clientes = _tienda()
    _hoja_df(wb, "Ventas", ventas)
    _hoja_df(wb, "Productos", productos, formatos={"precio": MILES})
    _hoja_df(wb, "Clientes", clientes)
    _hoja_df(wb, "Comisiones", pd.DataFrame({"desde": [0, 20000, 50000, 80000], "comision": [0.0, 0.02, 0.03, 0.05]}),
             formatos={"desde": MILES, "comision": "0%"})
    return ["Ventas", "Productos", "Clientes", "Comisiones"]


def _m05(wb):
    ventas, productos, _ = _tienda()
    v = ventas.merge(productos[["producto_id", "precio"]], on="producto_id")
    raw = pd.concat([v, v.sample(37, random_state=7)]).sort_values("venta_id").reset_index(drop=True)
    _hoja_df(wb, "Ventas_exportadas", raw, formatos={"precio": MILES})
    return ["Ventas_exportadas"]


def _m06(wb):
    _hoja_df(wb, "Ventas", _ventas_completas(), tabla="Ventas")
    return ["Ventas (tabla Ventas)"]


def _m07(wb):
    _hoja_df(wb, "Ventas", _ventas_completas(segmento=True), tabla="Ventas")
    return ["Ventas (tabla Ventas)"]


def _m08(wb):
    _hoja_df(wb, "Ventas", _ventas_completas(mes=True), tabla="Ventas")
    return ["Ventas (tabla Ventas)"]


def _m09(wb):
    informes = _datos("INFORMES")["informes"]
    for mes, df in informes.items():
        ws = wb.create_sheet(mes)
        ws["A1"] = f"Informe de ventas por sucursal · {mes} · Área comercial"
        ws["A1"].font = Font(bold=True, size=12)
        _encabezado(ws, 3, list(df.columns))
        for i, fila in enumerate(df.itertuples(index=False), start=4):
            for j, x in enumerate(fila, start=1):
                c = ws.cell(i, j, x.item() if isinstance(x, np.generic) else x)
                if j > 1:
                    c.number_format = MILES
                if fila[0] == "TOTAL":
                    c.font = NEGRITA
        for j in range(1, df.shape[1] + 1):
            ws.column_dimensions[get_column_letter(j)].width = 15
    return list(informes)


def _m10(wb):
    ventas, productos, clientes = _tienda()
    _hoja_df(wb, "Ventas", ventas, tabla="Ventas")
    _hoja_df(wb, "Productos", productos, tabla="Productos", formatos={"precio": MILES})
    _hoja_df(wb, "Clientes", clientes, tabla="Clientes")
    cal = pd.DataFrame({"Fecha": pd.date_range("2025-01-01", "2025-12-31")})
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    cal["Año"] = cal["Fecha"].dt.year
    cal["Mes"] = cal["Fecha"].dt.month
    cal["Nombre_mes"] = cal["Mes"].map(lambda m: meses[m - 1])
    cal["Trimestre"] = "T" + cal["Fecha"].dt.quarter.astype(str)
    cal["Dia_semana"] = cal["Fecha"].dt.dayofweek.map(lambda d: dias[d])
    cal["Fin_de_semana"] = cal["Fecha"].dt.dayofweek >= 5
    _hoja_df(wb, "Calendario", cal, tabla="Calendario")
    return ["Ventas", "Productos", "Clientes", "Calendario"]


def _m11(wb):
    _parametros(wb, [("Monto del crédito", 30_000_000, "MONTO", ""), ("Tasa efectiva anual (EA)", 0.24, "TASA_EA", "Convertir a mensual: (1+EA)^(1/12)-1"),
                     ("Plazo (meses)", 36, "PLAZO", "")], titulo="Credito")
    ws = wb["Credito"]
    ws["B3"].number_format = "0.00%"
    _encabezado(ws, 7, ["Mes", "Cuota", "Interés", "Abono a capital", "Saldo"])
    ws["A8"], ws["E8"] = 0, "=MONTO"
    for k in range(1, 37):
        ws.cell(8 + k, 1, k)
    ws2 = wb.create_sheet("Proyecto")
    ws2["A1"], ws2["B1"] = "Tasa de descuento", 0.15
    ws2["B1"].number_format, ws2["B1"].fill = "0%", ENTRADA
    _encabezado(ws2, 3, ["Año", "Flujo"])
    for i, (t, f) in enumerate(zip(range(6), [-80e6, 18e6, 22e6, 25e6, 27e6, 30e6]), start=4):
        ws2.cell(i, 1, t)
        ws2.cell(i, 2, int(f)).number_format = MILES
    ws2["D3"], ws2["D4"], ws2["D5"] = "VPN", "TIR", "VPN con el error (año 0 dentro de VNA)"
    ws2.column_dimensions["D"].width = 40
    ws3 = wb.create_sheet("Equilibrio")
    for i, (a, b) in enumerate([("Precio", 25_000), ("Costo variable unitario", 15_000), ("Costos fijos", 12_000_000), ("Cantidad", 1_000)], start=1):
        ws3.cell(i, 1, a)
        c = ws3.cell(i, 2, b)
        c.number_format, c.fill = MILES, ENTRADA
    ws3["A6"], ws3["B6"] = "Utilidad", "=(B1-B2)*B4-B3"
    ws3["B6"].number_format, ws3["A6"].font = MILES, NEGRITA
    ws3.column_dimensions["A"].width = 26
    return ["Credito", "Proyecto", "Equilibrio"]


def _m12(wb):
    import wooldridge
    casas = wooldridge.data("hprice1")[["price", "sqrft", "bdrms"]].rename(columns={"price": "precio", "sqrft": "area", "bdrms": "habitaciones"})
    _hoja_df(wb, "Viviendas", casas, tabla="Viviendas", formatos={"precio": "0.00"})
    from content.excel.avanzado_1 import SERIE
    serie = _exec(SERIE)["ventas_mes"]
    _hoja_df(wb, "Serie", pd.DataFrame({"mes": serie.index, "ventas": serie.values}), tabla="Serie", formatos={"mes": "mmm-yyyy"})
    return ["Viviendas", "Serie"]


def _m13(wb):
    c = _practica("m13_l05")["contactos"][["nombre", "contacto", "correo", "compra"]]
    ws = _hoja_df(wb, "Contactos", c, formatos={"compra": MILES})
    for col, w in zip("ABC", (28, 42, 30)):
        ws.column_dimensions[col].width = w
    return ["Contactos"]


def _m14(wb):
    _hoja_df(wb, "Ventas", _ventas_completas())
    return ["Ventas (columna I = ciudad, columna J = valor)"]


def _m15(wb):
    _hoja_df(wb, "Ventas", _ventas_completas(mes=True), tabla="Ventas")
    ws = wb.create_sheet("Calculos")
    ws["A1"], ws["B1"] = "Mes seleccionado", 12
    ws["B1"].fill = ENTRADA
    _nombre(wb, "Mes_sel", "Calculos!$B$1")
    for i, k in enumerate(["Ventas del mes", "Ventas del mes anterior", "Variación", "Pedidos", "Clientes distintos", "Ticket medio"], start=3):
        ws.cell(i, 1, k)
    ws.column_dimensions["A"].width = 26
    tb = wb.create_sheet("Tablero")
    tb.sheet_view.showGridLines = False
    tb["B2"] = "Tablero de ventas · Tienda Caribe"
    tb["B2"].font = Font(bold=True, size=16, color="1E3A8A")
    for j, k in enumerate(["Ventas", "Variación", "Pedidos", "Clientes", "Ticket medio"]):
        c = tb.cell(4, 2 + 3 * j, k)
        c.font, c.fill = NEGRITA, PatternFill("solid", fgColor="EFF6FF")
    tb["B8"] = "Zona de gráficos: tendencia mensual (izquierda) · ventas por canal (derecha) · top 3 productos (abajo)"
    tb["B8"].font = Font(italic=True, color="64748B")
    return ["Ventas (tabla Ventas)", "Calculos", "Tablero"]


def _m16(wb):
    ns = _datos("AUDITORIA")
    liq, e_aux, e_ref, e_val = ns["liq"], ns["e_aux"], ns["e_ref"], ns["e_val"]
    ws = wb.create_sheet("Liquidacion")
    _encabezado(ws, 1, ["id", "nombre", "cargo", "salario", "horas_extra", "auxilio", "valor_extras", "devengado"])
    for i, r in enumerate(liq.itertuples(index=False)):
        f = i + 2
        ws.cell(f, 1, r.id)
        ws.cell(f, 2, r.nombre)
        ws.cell(f, 3, r.cargo)
        ws.cell(f, 4, int(r.salario))
        ws.cell(f, 5, int(r.horas_extra))
        ws.cell(f, 6, f"=IF(D{f}<=2*SMMLV,{200000 if i == e_aux else 'AUXILIO'},0)")
        g = f - 1 if i == e_ref else f
        ws.cell(f, 7, f"=ROUND(D{g}/HORAS_MES*1.25*E{g},0)")
        ws.cell(f, 8, ns["valor_tecleado"] if i == e_val else f"=D{f}+F{f}+G{f}")
        for col in (4, 6, 7, 8):
            ws.cell(f, col).number_format = MILES
    tot = len(liq) + 2
    ws.cell(tot, 1, "TOTAL").font = NEGRITA
    c = ws.cell(tot, 8, f"=SUM(H2:H{ns['filas_total'] + 1})")
    c.number_format, c.font = MILES, NEGRITA
    for col, w in zip("ABCDEFGH", (8, 30, 14, 13, 12, 12, 14, 15)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"
    _parametros(wb, [("Salario mínimo mensual 2026", ns["SMMLV"], "SMMLV", ""),
                     ("Auxilio de transporte 2026", ns["AUXILIO"], "AUXILIO", ""),
                     ("Horas mensuales", ns["HORAS_LIBRO"], "HORAS_MES", "")])
    return ["Liquidacion", "Parametros"]


CONSTRUCTORES = {f"m{i:02d}": f for i, f in enumerate(
    [None, _m01, _m02, _m03, _m04, _m05, _m06, _m07, _m08, _m09, _m10, _m11, _m12, _m13, _m14, _m15, _m16]) if f}


def nombre_archivo(libro_id):
    return f"Excel_{libro_id.upper()}_{LIBROS[libro_id]}.xlsx"


@lru_cache(maxsize=32)
def generar(libro_id):
    wb = Workbook()
    hojas = CONSTRUCTORES[libro_id](wb)
    _instrucciones(wb, f"{libro_id}_l05", hojas)
    wb.active = 0
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()
