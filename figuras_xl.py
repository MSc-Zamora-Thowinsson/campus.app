"""Figuras didácticas del curso de Excel.

Hojas de cálculo dibujadas en SVG (cuadrícula con letras de columna y números de fila), diagramas de flujo
y gráficas paso a paso con el motor de figuras del campus. Los datos salen de las mismas cadenas de las prácticas.
"""
import functools
import math
from datetime import date
from html import escape

import numpy as np

from figuras import Fig, F, FIGURAS, AZUL, ROJO, VERDE, NARANJA, MORADO, GRIS, NEGRO
from figuras_est import FigCat
from figuras_bio import FigF
from figuras_ia import _svg, _box, _arr, _t, _svgfig

GRIS_CAB = "#f3f4f6"
AMARILLO = "#fef9c3"
AZUL_CL = "#dbeafe"
VERDE_CL = "#dcfce7"
ROJO_CL = "#fee2e2"
NARANJA_CL = "#ffedd5"
VERDE_XL = "#107c41"


def _co(v, d=0):
    return f"{v:,.{d}f}".replace(",", "|").replace(".", ",").replace("|", ".")


def _tx(x, y, s, size=12, color="#111827", bold=False, anchor="middle", mono=False):
    fam = ' font-family="Consolas,Menlo,monospace"' if mono else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" '
            f'fill="{color}"{fam}>{escape(str(s))}</text>')


def _rect(x, y, w, h, fill="#fff", stroke="#d1d5db", sw=1, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def _hoja(x0, y0, filas, anchos, h=24, col0=0, fila0=1, hl=None, negrita=(), size=11, alinear=None, mono=False):
    """Dibuja una hoja de Excel: letras de columna, números de fila y celdas.
    filas: lista de listas de textos. hl: {(i, j): color de relleno}. alinear: {j: 'start'|'end'|'middle'}.
    Devuelve (svg, pos) donde pos(i, j) da (x, y, w) de la celda i, j."""
    hl, alinear = hl or {}, alinear or {}
    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    out = _rect(x0, y0, 30, h, GRIS_CAB)
    xs = [x0 + 30]
    for w in anchos:
        xs.append(xs[-1] + w)
    for j, w in enumerate(anchos):
        out += _rect(xs[j], y0, w, h, GRIS_CAB) + _tx(xs[j] + w / 2, y0 + h * 0.68, letras[col0 + j], size, "#4b5563")
    for i, fila in enumerate(filas):
        y = y0 + (i + 1) * h
        out += _rect(x0, y, 30, h, GRIS_CAB) + _tx(x0 + 15, y + h * 0.68, fila0 + i, size, "#4b5563")
        for j, w in enumerate(anchos):
            val = fila[j] if j < len(fila) else ""
            out += _rect(xs[j], y, w, h, hl.get((i, j), "#fff"))
            if val != "" and val is not None:
                a = alinear.get(j, "end" if _es_num(val) else "start")
                xt = xs[j] + (w - 6 if a == "end" else 6 if a == "start" else w / 2)
                out += _tx(xt, y + h * 0.68, val, size, "#111827", i in negrita, a, mono)

    def pos(i, j):
        return xs[j], y0 + (i + 1) * h, anchos[j]
    return out, pos


def _es_num(v):
    s = str(v).replace(".", "").replace(",", "").replace("%", "").replace("$", "").replace("-", "").replace(" ", "")
    return s.isdigit()


def _barra(x, y, w, ref, formula):
    """Cuadro de nombres y barra de fórmulas."""
    return (_rect(x, y, 70, 26, "#fff", "#9ca3af") + _tx(x + 35, y + 18, ref, 12, NEGRO, True)
            + _tx(x + 85, y + 18, "fx", 13, "#6b7280", False, "middle")
            + _rect(x + 100, y, w - 100, 26, "#fff", "#9ca3af") + _tx(x + 108, y + 18, formula, 12, NEGRO, False, "start", True))


def _borde(x, y, w, h, color=AZUL, sw=2.5, dash=False):
    d = ' stroke-dasharray="6 4"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{color}" stroke-width="{sw}"{d}/>'


def _flecha_curva(x1, y1, x2, y2, color="#2563eb", curva=-40):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + curva
    return (f'<path d="M{x1},{y1} Q{mx},{my} {x2},{y2}" fill="none" stroke="{color}" stroke-width="2" '
            f'marker-end="url(#{"ahr" if color == ROJO else "ah"})"/>')


@functools.lru_cache(maxsize=1)
def _tienda():
    from content.analisis._datos import TIENDA
    ns = {}
    exec(TIENDA, ns)
    v = ns["ventas"].merge(ns["productos"], on="producto_id").merge(ns["clientes"][["cliente_id", "ciudad"]], on="cliente_id")
    v["valor"] = v["cantidad"] * v["precio"]
    v["mes"] = v["fecha"].dt.month
    return v


@functools.lru_cache(maxsize=1)
def _nomina():
    from content.excel._datos import NOMINA
    ns = {}
    exec(NOMINA, ns)
    return ns["nomina"], ns["SMMLV"], ns["AUXILIO"]


# =============================================================================
# MÓDULO 1
# =============================================================================
def xl_ventana():
    b = _rect(20, 10, 660, 330, "#fff", "#9ca3af", 1.5, 6)
    b += _rect(20, 10, 660, 26, VERDE_XL, VERDE_XL, 1, 6) + _tx(350, 28, "Libro1 — Excel", 12, "#fff", True)
    pest = ["Archivo", "Inicio", "Insertar", "Fórmulas", "Datos", "Revisar", "Vista"]
    for k, p in enumerate(pest):
        b += _tx(55 + k * 70, 52, p, 11, VERDE_XL if p == "Inicio" else "#374151", p == "Inicio")
    b += _rect(30, 58, 640, 40, "#f9fafb", "#e5e7eb")
    for k in range(8):
        b += _rect(40 + k * 78, 64, 68, 28, "#fff", "#e5e7eb", 1, 4)
    b += _barra(30, 106, 640, "C3", "=A3*B3")
    g, pos = _hoja(30, 140, [["Producto", "Cantidad", "Total"], ["Café", "4", "86.400"], ["Té", "2", "21.000"], ["", "", ""], ["", "", ""]],
                   [130, 90, 100], h=24)
    b += g + _borde(*pos(2, 2)[:2], pos(2, 2)[2], 24, VERDE_XL)
    b += _rect(30, 290, 640, 22, "#f3f4f6", "#e5e7eb") + _rect(36, 292, 70, 18, "#fff", "#9ca3af") + _tx(71, 305, "Hoja1", 11, VERDE_XL, True)
    b += _tx(150, 305, "Hoja2   ⊕", 11, "#6b7280") + _rect(30, 314, 640, 20, "#f9fafb", "#e5e7eb") + _tx(660, 328, "Suma: 21.000", 11, "#374151", False, "end")
    ann = [(560, 78, "Cinta de opciones"), (110, 102, "Cuadro de nombres"), (430, 102, "Barra de fórmulas"),
           (520, 210, "Celda activa: C3"), (215, 285, "Pestañas de hojas"), (560, 300, "Barra de estado")]
    for x, y, t in ann:
        b += f'<rect x="{x - 62}" y="{y - 13}" width="124" height="18" rx="9" fill="#fef3c7" stroke="#d97706"/>' + _tx(x, y, t, 10.5, "#92400e", True)
    return _svgfig("Las partes de la ventana de Excel", _svg(700, 350, b),
                   "La barra de fórmulas muestra lo que la celda contiene (=A3*B3); la celda muestra el resultado (21.000).")


def xl_fechas_numeros():
    base = date(1899, 12, 30)
    puntos = [(date(1900, 1, 1), "1"), (date(2000, 1, 1), _co((date(2000, 1, 1) - base).days)),
              (date(2026, 1, 1), _co((date(2026, 1, 1) - base).days)), (date(2026, 12, 31), _co((date(2026, 12, 31) - base).days))]
    b = '<line x1="40" y1="110" x2="660" y2="110" stroke="#374151" stroke-width="2"/>'
    xs = [60, 300, 520, 640]
    for (d, n), x in zip(puntos, xs):
        b += f'<circle cx="{x}" cy="110" r="6" fill="{AZUL}"/>' + _tx(x, 90, d.strftime("%d/%m/%Y"), 12, NEGRO, True) + _tx(x, 135, f"número {n}", 12, AZUL, True)
    g, pos = _hoja(60, 175, [["31/12/2026", "dd/mm/aaaa"], ["46.387", "General"], ["jueves, 31 de diciembre de 2026", "Fecha larga"], ["2026", "=AÑO(A1)"]],
                   [260, 140], h=26)
    b += g + _tx(520, 215, "Un mismo valor (46.387)", 12, NEGRO, True, "start") + _tx(520, 233, "con tres formatos distintos", 12, NEGRO, False, "start")
    return _svgfig("Las fechas son números de serie", _svg(700, 310, b),
                   "Excel guarda cada fecha como el número de días desde el 1/1/1900; por eso se pueden restar y sumar. El formato solo cambia cómo se ve.")


def xl_referencias():
    b = _tx(175, 18, "Sin $: la referencia se corre", 13, ROJO, True) + _tx(525, 18, "Con $: el descuento queda fijo", 13, VERDE, True)
    filas_mal = [["Descuento", "8%", ""], ["", "", ""], ["Subtotal", "Fórmula", "Resultado"], ["744.000", "=A4*B1", "59.520"],
                 ["432.000", "=A5*B2", "0"], ["537.500", "=A6*B3", "#¡VALOR!"]]
    filas_ok = [["Descuento", "8%", ""], ["", "", ""], ["Subtotal", "Fórmula", "Resultado"], ["744.000", "=A4*$B$1", "59.520"],
                ["432.000", "=A5*$B$1", "34.560"], ["537.500", "=A6*$B$1", "43.000"]]
    g1, p1 = _hoja(20, 30, filas_mal, [90, 100, 100], hl={(0, 1): AMARILLO, (4, 2): ROJO_CL, (5, 2): ROJO_CL}, negrita=(2,), mono=False)
    g2, p2 = _hoja(370, 30, filas_ok, [90, 100, 100], hl={(0, 1): AMARILLO, (3, 2): VERDE_CL, (4, 2): VERDE_CL, (5, 2): VERDE_CL}, negrita=(2,))
    b += g1 + g2
    b += _tx(175, 215, "Copiada: lee B2 (vacía → 0) y B3 (texto → #¡VALOR!)", 11, ROJO, False)
    b += _tx(525, 215, "$B$1 no cambia al copiar", 11, VERDE, False)
    return _svgfig("Referencias relativas frente a absolutas", _svg(700, 230, b),
                   "F4 alterna entre B1, $B$1, B$1 y $B1. El signo $ fija la columna, la fila o ambas al copiar la fórmula.")


def xl_mixtas():
    filas = [["", "1", "2", "3", "4"]] + [[str(i)] + [str(i * j) for j in range(1, 5)] for i in range(1, 5)]
    hl = {(0, j): AZUL_CL for j in range(1, 5)}
    hl.update({(i, 0): NARANJA_CL for i in range(1, 5)})
    hl[(3, 3)] = AMARILLO
    g, pos = _hoja(40, 50, filas, [60, 60, 60, 60, 60], h=28, alinear={j: "middle" for j in range(5)})
    b = _barra(40, 10, 420, "D4", "=$A4*D$1") + g
    x, y, w = pos(3, 3)
    b += _borde(x, y, w, 28, VERDE_XL)
    b += _tx(520, 90, "$A4: la columna A queda fija", 12, "#c2410c", True, "start") + _tx(520, 108, "(siempre lee la columna naranja)", 11, "#6b7280", False, "start")
    b += _tx(520, 150, "D$1: la fila 1 queda fija", 12, AZUL, True, "start") + _tx(520, 168, "(siempre lee la fila azul)", 11, "#6b7280", False, "start")
    b += _tx(520, 215, "Una sola fórmula, copiada", 12, NEGRO, True, "start") + _tx(520, 233, "a todo el bloque B2:E5", 12, NEGRO, False, "start")
    return _svgfig("Referencias mixtas: una fórmula para toda la tabla", _svg(720, 260, b),
                   "Con =$A2*B$1 en B2 y copiada a la derecha y hacia abajo, cada celda multiplica su fila por su columna.")


def xl_diseno():
    b = _box(20, 60, 190, 110, ["Entradas", "parámetros y datos", "(celdas amarillas)"], AMARILLO, "#ca8a04", "#854d0e", 13)
    b += _box(255, 60, 190, 110, ["Cálculos", "fórmulas que solo", "leen entradas"], "#f3f4f6", "#6b7280", "#111827", 13)
    b += _box(490, 60, 190, 110, ["Salidas", "resultados, tablas", "y gráficos"], AZUL_CL, AZUL, "#1e3a8a", 13)
    b += _arr(212, 115, 252, 115) + _arr(447, 115, 487, 115)
    b += _box(150, 200, 400, 52, ["Controles: ¿los totales cuadran? ¿hay errores?"], VERDE_CL, VERDE, "#166534", 13)
    b += _arr(585, 172, 470, 198, GRIS, dash=True)
    return _svgfig("Separar entradas, cálculos y salidas", _svg(700, 270, b),
                   "Cada número que puede cambiar vive en una sola celda de entrada; las fórmulas lo leen de allí. Así un cambio se hace una vez y no se esconde dentro de una fórmula.")


# =============================================================================
# MÓDULO 2
# =============================================================================
def xl_sintaxis_funcion():
    b = _rect(60, 40, 580, 50, "#fff", "#9ca3af", 1.5, 6)
    partes = [("=", 78, NEGRO), ("SUMAR.SI", 145, VERDE_XL), ("(", 212, NEGRO), ("C2:C40", 270, AZUL), (";", 330, NEGRO),
              ('"Ventas"', 395, "#c2410c"), (";", 460, NEGRO), ("G2:G40", 520, MORADO), (")", 580, NEGRO)]
    for s, x, c in partes:
        b += _tx(x, 73, s, 22, c, True, "middle", True)
    notas = [(145, "función"), (270, "rango del criterio"), (395, "criterio"), (520, "rango que se suma")]
    for x, t in notas:
        b += _arr(x, 125, x, 95, GRIS) + _tx(x, 145, t, 12, NEGRO, True)
    b += _tx(350, 190, "Los argumentos van entre paréntesis y se separan con punto y coma (;) en la configuración de Colombia.", 12, "#4b5563")
    b += _tx(350, 210, "En Excel en inglés: =SUMIF(C2:C40,\"Ventas\",G2:G40)", 12, "#4b5563", False, "middle", True)
    return _svgfig("La anatomía de una función", _svg(700, 225, b), "")


def xl_redondeo():
    g1, _ = _hoja(30, 40, [["Se ve", "Valor real"], ["10", "10,4"], ["10", "10,4"], ["10", "10,4"], ["31", "31,2"]], [90, 110],
                  hl={(4, 0): ROJO_CL, (4, 1): ROJO_CL}, negrita=(0, 4))
    g2, _ = _hoja(380, 40, [["Fórmula", "Valor"], ["=REDONDEAR(10,4;0)", "10"], ["=REDONDEAR(10,4;0)", "10"], ["=REDONDEAR(10,4;0)", "10"], ["=SUMA(B2:B4)", "30"]],
                  [170, 80], hl={(4, 1): VERDE_CL}, negrita=(0, 4))
    b = _tx(160, 25, "Formato sin decimales: 10 + 10 + 10 = 31", 13, ROJO, True) + _tx(530, 25, "REDONDEAR: el valor cambia de verdad", 13, VERDE, True)
    b += g1 + g2
    return _svgfig("Ocultar decimales no es redondear", _svg(700, 200, b),
                   "El formato solo cambia la apariencia: la suma usa los valores completos. Si el informe debe cuadrar a la vista, hay que redondear con la función.")


def xl_texto():
    palabra = "Barranquilla"
    b = ""
    for k, ch in enumerate(palabra):
        x = 80 + k * 44
        fill = AZUL_CL if k < 3 else (NARANJA_CL if 3 <= k < 7 else (VERDE_CL if k >= 9 else "#fff"))
        b += _rect(x, 60, 44, 44, fill, "#9ca3af") + _tx(x + 22, 89, ch, 20, NEGRO, True) + _tx(x + 22, 122, k + 1, 11, "#6b7280")
    b += _tx(80 + 1.5 * 44, 45, '=IZQUIERDA(A2;3) → "Bar"', 12, AZUL, True)
    b += _tx(80 + 5 * 44, 160, '=EXTRAE(A2;4;4) → "rang"', 12, "#c2410c", True)
    b += _tx(80 + 10.5 * 44, 45, '=DERECHA(A2;3) → "lla"', 12, VERDE, True)
    b += _tx(350, 195, "=LARGO(A2) → 12      =HALLAR(\"q\";A2) → 7", 13, NEGRO, True, "middle", True)
    return _svgfig("Extraer partes de un texto", _svg(700, 215, b), "Cada carácter tiene una posición. EXTRAE pide desde qué posición y cuántos caracteres.")


def xl_fechas_dif():
    b = '<line x1="60" y1="100" x2="640" y2="100" stroke="#374151" stroke-width="2"/>'
    b += f'<circle cx="80" cy="100" r="7" fill="{AZUL}"/>' + _tx(80, 80, "Ingreso", 12, NEGRO, True) + _tx(80, 128, "15/03/2019", 12, AZUL, True)
    b += f'<circle cx="620" cy="100" r="7" fill="{ROJO}"/>' + _tx(620, 80, "Corte", 12, NEGRO, True) + _tx(620, 128, "31/12/2026", 12, ROJO, True)
    for k, a in enumerate(range(2020, 2027)):
        x = 80 + (k + 1) * 540 / 7.8
        b += f'<line x1="{x}" y1="94" x2="{x}" y2="106" stroke="#9ca3af"/>' + _tx(x, 145, a, 10, "#9ca3af")
    filas = [["Fórmula", "Resultado", "Lectura"], ["=B1-A1", "2.848", "días"], ['=SIFECHA(A1;B1;"y")', "7", "años completos"],
             ['=SIFECHA(A1;B1;"ym")', "9", "meses después del último aniversario"], ["=FRAC.AÑO(A1;B1)", "7,79", "años con decimales"]]
    g, _ = _hoja(60, 165, filas, [190, 90, 290], negrita=(0,))
    return _svgfig("Calcular la antigüedad", _svg(700, 325, b + g),
                   "Restar fechas da días. SIFECHA cuenta años o meses completos, que es lo que se necesita para una antigüedad laboral.")


def xl_texto_numero():
    filas = [["Importado", "Corregido"], ["125000", "125.000"], ["98000", "98.000"], ["210000", "210.000"], ["=SUMA → 0", "=SUMA → 433.000"]]
    g, pos = _hoja(60, 40, filas, [170, 170], hl={(1, 0): NARANJA_CL, (2, 0): NARANJA_CL, (3, 0): NARANJA_CL, (4, 0): ROJO_CL, (4, 1): VERDE_CL},
                   alinear={0: "start", 1: "end"}, negrita=(0, 4))
    b = g
    for i in (1, 2, 3):
        x, y, w = pos(i, 0)
        b += f'<path d="M{x},{y} l7,0 l-7,7 z" fill="{VERDE}"/>'
    b += _tx(450, 80, "Texto que parece número:", 12, NEGRO, True, "start") + _tx(450, 98, "• alineado a la izquierda", 12, NEGRO, False, "start")
    b += _tx(450, 116, "• triángulo verde en la esquina", 12, NEGRO, False, "start") + _tx(450, 134, "• SUMA lo ignora sin avisar", 12, ROJO, True, "start")
    b += _tx(450, 165, "Arreglo: =VALOR(A2), Texto en columnas", 12, NEGRO, False, "start") + _tx(450, 183, "o multiplicar por 1", 12, NEGRO, False, "start")
    return _svgfig("El error que no muestra mensaje", _svg(700, 200, b), "")


# =============================================================================
# MÓDULO 3
# =============================================================================
def xl_si_flujo():
    b = _box(260, 10, 180, 44, ["¿desempeño = 5?"], AZUL_CL, AZUL, "#1e3a8a", 13)
    b += _box(520, 10, 150, 44, ["15%"], VERDE_CL, VERDE, "#166534", 15)
    b += _box(260, 90, 180, 44, ["¿desempeño = 4?"], AZUL_CL, AZUL, "#1e3a8a", 13)
    b += _box(520, 90, 150, 44, ["10%"], VERDE_CL, VERDE, "#166534", 15)
    b += _box(260, 170, 180, 44, ["¿desempeño = 3?"], AZUL_CL, AZUL, "#1e3a8a", 13)
    b += _box(520, 170, 150, 44, ["5%"], VERDE_CL, VERDE, "#166534", 15)
    b += _box(260, 250, 180, 44, ["0%"], "#f3f4f6", "#6b7280", "#111827", 15)
    for y in (32, 112, 192):
        b += _arr(442, y, 517, y) + _tx(480, y - 6, "sí", 11, VERDE, True)
        b += _arr(350, y + 23, 350, y + 56) + _tx(362, y + 45, "no", 11, ROJO, True, "start")
    b += _tx(20, 330, "=SI(H2=5;15%;SI(H2=4;10%;SI(H2=3;5%;0)))", 13, NEGRO, True, "start", True)
    b += _tx(20, 352, "=SI.CONJUNTO(H2=5;15%;H2=4;10%;H2=3;5%;VERDADERO;0)", 13, VERDE_XL, True, "start", True)
    return _svgfig("Las condiciones se evalúan en orden", _svg(700, 365, b),
                   "La primera condición verdadera decide el resultado. SI.CONJUNTO escribe la misma lógica sin anidar paréntesis.")


def xl_auxilio():
    nom, smmlv, _ = _nomina()
    s = np.sort(nom["salario"].values) / 1e6
    tope = 2 * smmlv / 1e6
    fg = FigCat("Empleados ordenados por salario", "Salario (millones)", (0, len(s) + 1), (0, 12.5), w=620, h=300)
    for k, v in enumerate(s, start=1):
        fg.rect(k - 0.4, k + 0.4, 0, v, color=VERDE if v <= tope else GRIS, op=0.85)
    fg.seg(0, tope, len(s) + 1, tope, color=ROJO, dash=True, w=2)
    fg.txt(1, tope, f"2 SMMLV = {_co(2 * smmlv)}", color=ROJO, bold=True, align="left", dy=-10)
    n = int((s <= tope).sum())
    return F("¿Quién recibe auxilio de transporte?", [("", fg,
             f"Con =SI(G2<=2*SMMLV;AUXILIO;0), los {n} empleados en verde (hasta dos salarios mínimos de 2026) reciben el auxilio; los demás, cero.")])


def xl_sumar_si():
    filas = [["área", "ciudad", "salario"], ["Ventas", "Barranquilla", "3.410.000"], ["Tecnología", "Bogotá", "5.870.000"],
             ["Ventas", "Medellín", "2.050.000"], ["Ventas", "Barranquilla", "6.120.000"], ["Operaciones", "Barranquilla", "1.980.000"]]
    hl = {}
    for i in (1, 4):
        for j in range(3):
            hl[(i, j)] = VERDE_CL
    g, _ = _hoja(30, 60, filas, [110, 120, 110], hl=hl, negrita=(0,))
    b = _tx(30, 25, '=SUMAR.SI.CONJUNTO(C2:C6; A2:A6;"Ventas"; B2:B6;"Barranquilla")', 13, NEGRO, True, "start", True)
    b += g + _box(440, 110, 230, 70, ["3.410.000 + 6.120.000", "= 9.530.000"], VERDE_CL, VERDE, "#166534", 14)
    b += _tx(555, 205, "Solo suman las filas que cumplen", 11, "#4b5563") + _tx(555, 221, "las dos condiciones a la vez (Y)", 11, "#4b5563")
    return _svgfig("SUMAR.SI.CONJUNTO: sumar con condiciones", _svg(700, 240, b),
                   "Primero el rango que se suma; después, parejas de rango y criterio. Todas las condiciones deben cumplirse.")


def xl_sumaproducto():
    filas = [["cantidad", "precio", "producto"], ["40", "18.600", "744.000"], ["60", "7.200", "432.000"], ["25", "21.500", "537.500"]]
    g, _ = _hoja(40, 60, filas, [100, 100, 120], hl={(i, 2): AZUL_CL for i in (1, 2, 3)}, negrita=(0,))
    b = _tx(40, 30, "=SUMAPRODUCTO(A2:A4;B2:B4)", 14, NEGRO, True, "start", True) + g
    for i, y in enumerate((96, 120, 144)):
        b += _tx(460, y, "×", 14, GRIS, True)
    b += _box(470, 80, 200, 64, ["744.000 + 432.000", "+ 537.500 = 1.713.500"], VERDE_CL, VERDE, "#166534", 13)
    b += _tx(355, 195, "Multiplica fila por fila y suma los productos, sin columna auxiliar", 12, "#4b5563")
    return _svgfig("SUMAPRODUCTO", _svg(700, 210, b), "La columna azul es la que SUMAPRODUCTO calcula internamente; no hace falta escribirla.")


# =============================================================================
# MÓDULO 4
# =============================================================================
def xl_buscarv():
    filas = [["producto_id", "categoria", "precio"], ["P001", "Café", "27.100"], ["P002", "Café", "19.400"], ["P003", "Café", "28.200"], ["P004", "Café", "16.300"]]
    g, pos = _hoja(300, 40, filas, [110, 100, 90], hl={(2, 0): AMARILLO, (2, 2): VERDE_CL}, negrita=(0,))
    b = _tx(20, 25, "=BUSCARV(\"P002\";A1:C5;3;FALSO)", 14, NEGRO, True, "start", True) + g
    b += _box(20, 90, 200, 60, ["Busca P002 en la", "PRIMERA columna"], AMARILLO, "#ca8a04", "#854d0e", 13)
    b += _arr(222, 120, 328, 112)
    for j, n in enumerate(["1", "2", "3"]):
        x, y, w = pos(0, j)
        b += f'<circle cx="{x + w / 2}" cy="{y - 36}" r="11" fill="{AZUL}"/>' + _tx(x + w / 2, y - 32, n, 12, "#fff", True)
    x, y, w = pos(2, 2)
    b += _arr(pos(2, 0)[0] + 100, y + 12, x + 8, y + 12, VERDE)
    b += _tx(500, 195, "Devuelve la columna 3 de esa fila: 19.400", 12, VERDE, True)
    b += _tx(500, 215, "FALSO = coincidencia exacta (siempre en datos de códigos)", 12, "#4b5563")
    return _svgfig("Cómo busca BUSCARV", _svg(700, 230, b), "")


def xl_buscarv_aprox():
    filas = [["producto_id", "precio"], ["P017", "8.900"], ["P003", "28.200"], ["P031", "12.500"], ["P002", "19.400"], ["P024", "6.700"]]
    g, _ = _hoja(30, 50, filas, [110, 90], hl={(2, 1): ROJO_CL, (3, 0): "#f3f4f6", (1, 0): "#f3f4f6", (2, 0): "#f3f4f6"}, negrita=(0,))
    b = _tx(150, 30, "Catálogo desordenado", 13, ROJO, True) + g
    b += _tx(330, 75, '=BUSCARV("P024";A2:B6;2)', 13, NEGRO, True, "start", True)
    b += _tx(330, 97, "sin FALSO → búsqueda aproximada (binaria):", 12, "#4b5563", False, "start")
    b += _tx(330, 115, "mira P031 > P024, luego P017 y P003 ≤ P024", 12, "#4b5563", False, "start")
    b += _tx(330, 143, "Resultado: 28.200 (el precio de P003)", 13, ROJO, True, "start")
    b += _tx(330, 163, "sin ningún mensaje de error", 12, ROJO, False, "start")
    b += _tx(330, 198, '=BUSCARV("P024";A2:B6;2;FALSO) → 6.700', 13, VERDE, True, "start", True)
    return _svgfig("El cuarto argumento de BUSCARV", _svg(700, 215, b),
                   "La búsqueda aproximada parte la lista por la mitad una y otra vez, suponiendo que está ordenada. Con códigos desordenados devuelve un valor equivocado que parece correcto.")


def xl_buscarx():
    filas = [["precio", "categoria", "producto_id"], ["27.100", "Café", "P001"], ["19.400", "Café", "P002"], ["28.200", "Café", "P003"]]
    g, pos = _hoja(260, 50, filas, [90, 100, 110], hl={(2, 2): AMARILLO, (2, 0): VERDE_CL}, negrita=(0,))
    b = _tx(20, 28, '=BUSCARX("P002";C2:C4;A2:A4;"No existe")', 14, NEGRO, True, "start", True) + g
    x, y, w = pos(2, 2)
    b += _flecha_curva(x + 30, y + 48, pos(2, 0)[0] + 60, y + 48, VERDE, curva=50)
    b += _tx(20, 80, "matriz_buscar: C2:C4", 12, "#854d0e", True, "start") + _tx(20, 100, "matriz_devolver: A2:A4", 12, VERDE, True, "start")
    b += _tx(20, 120, "si_no_se_encuentra: \"No existe\"", 12, NEGRO, True, "start")
    b += _tx(430, 230, "Puede devolver una columna a la izquierda y es exacta por defecto", 12, "#4b5563")
    return _svgfig("BUSCARX: dónde buscar y qué devolver, por separado", _svg(700, 245, b), "")


def xl_indice_coincidir():
    filas = [["", "Tienda", "Web", "WhatsApp"], ["Barranquilla", "24,5", "13,5", "7,1"], ["Bogotá", "27,1", "13,3", "8,3"], ["Cali", "6,2", "3,1", "1,6"]]
    hl = {(2, 0): NARANJA_CL, (0, 2): AZUL_CL, (2, 2): VERDE_CL}
    g, _ = _hoja(30, 50, filas, [110, 80, 80, 90], hl=hl, negrita=(0,))
    b = g + _tx(450, 70, '=INDICE(B2:D4;', 13, NEGRO, True, "start", True)
    b += _tx(470, 92, 'COINCIDIR("Bogotá";A2:A4;0);', 13, "#c2410c", True, "start", True)
    b += _tx(470, 114, 'COINCIDIR("Web";B1:D1;0))', 13, AZUL, True, "start", True)
    b += _tx(450, 150, "fila 2, columna 2 → 13,3 millones", 13, VERDE, True, "start")
    return _svgfig("INDICE + COINCIDIR: buscar en dos dimensiones", _svg(720, 175, b), "COINCIDIR da la posición; INDICE devuelve el valor en esa fila y columna.")


def xl_tramos():
    desde, tasa = [0, 20000, 50000, 80000], [0, 2, 3, 5]
    fg = Fig("Valor de la venta (miles de pesos)", "Comisión (%)", (0, 120), (0, 6.2), w=600, h=300)
    lims = desde + [120000]
    for k in range(4):
        fg.seg(lims[k] / 1000, tasa[k], lims[k + 1] / 1000, tasa[k], color=AZUL, dash=False, w=3)
        fg.pt(lims[k] / 1000, tasa[k], color=AZUL, size=60)
        fg.txt((lims[k] + lims[k + 1]) / 2000, tasa[k], f"{tasa[k]}%", color=AZUL, bold=True, dy=-12)
    fg.guide(65, 3, "65", None, color=ROJO)
    fg.pt(65, 3, "venta de 65.000 → tramo desde 50.000", color=ROJO, dx=8, dy=-26)
    return F("Una tabla de tramos es una función escalonada", [("", fg,
             "BUSCARX con modo -1 (o BUSCARV con VERDADERO sobre una tabla ordenada) devuelve el tramo cuyo 'desde' es el mayor que no supera el valor.")])


# =============================================================================
# MÓDULO 5
# =============================================================================
def xl_tabla_vs_rango():
    g1, _ = _hoja(20, 40, [["cantidad", "precio", "valor"], ["4", "21.600", "=A2*B2"], ["2", "10.500", "=A3*B3"], ["3", "8.900", ""]], [80, 80, 90], negrita=(0,))
    filas = [["cantidad", "precio", "valor"], ["4", "21.600", "=[@cantidad]*[@precio]"], ["2", "10.500", "=[@cantidad]*[@precio]"], ["3", "8.900", "=[@cantidad]*[@precio]"], ["Total", "", "=SUBTOTALES(109;[valor])"]]
    hl = {(0, j): "#c7d2fe" for j in range(3)}
    hl.update({(2, j): "#eff6ff" for j in range(3)})
    hl.update({(4, j): "#e0e7ff" for j in range(3)})
    g2, _ = _hoja(330, 40, filas, [80, 80, 200], hl=hl, negrita=(4,), size=10.5)
    b = _tx(150, 25, "Rango: la fila nueva queda sin fórmula", 12, ROJO, True) + _tx(510, 25, "Tabla: la fórmula se extiende sola", 12, VERDE, True) + g1 + g2
    b += _tx(150, 175, "=SUMA(C2:C3) deja por fuera la fila 4", 11, ROJO) + _tx(520, 215, "Nombre de la tabla: Ventas · Ventas[valor] crece con los datos", 11, VERDE)
    return _svgfig("Rango normal frente a tabla de Excel", _svg(730, 230, b), "")


def xl_subtotales():
    filas = [["canal", "valor"], ["Web", "45.000"], ["Tienda", "80.000"], ["Web", "30.000"], ["WhatsApp", "25.000"], ["Web", "60.000"]]
    hl = {(i, j): "#f3f4f6" for i in (2, 4) for j in (0, 1)}
    g, _ = _hoja(30, 40, filas, [110, 100], hl=hl, negrita=(0,))
    b = g + _tx(140, 25, "Filtro: canal = Web", 12, AZUL, True)
    b += _tx(330, 80, "=SUMA(B2:B6) → 240.000", 14, ROJO, True, "start", True) + _tx(330, 100, "incluye las filas ocultas por el filtro", 11, ROJO, False, "start")
    b += _tx(330, 140, "=SUBTOTALES(109;B2:B6) → 135.000", 14, VERDE, True, "start", True) + _tx(330, 160, "solo las filas visibles: 45.000 + 30.000 + 60.000", 11, VERDE, False, "start")
    return _svgfig("SUMA frente a SUBTOTALES con un filtro", _svg(700, 220, b), "Las filas en gris son las que el filtro oculta.")


def xl_listas_dep():
    b = _box(30, 40, 180, 50, ["Categoría: Café ▾"], AMARILLO, "#ca8a04", "#854d0e", 13)
    b += _box(260, 40, 200, 50, ["Producto: P003 ▾"], AMARILLO, "#ca8a04", "#854d0e", 13)
    b += _arr(212, 65, 257, 65)
    g, _ = _hoja(30, 120, [["Café", "Snacks", "Aseo"], ["P001", "P013", "P025"], ["P002", "P014", "P026"], ["P003", "P015", "P027"]], [90, 90, 90],
                 hl={(i, 0): AZUL_CL for i in range(4)}, negrita=(0,))
    b += g + _tx(380, 160, "Cada columna es un rango con nombre (Café, Snacks…).", 12, NEGRO, False, "start")
    b += _tx(380, 180, "La segunda lista usa como origen:", 12, NEGRO, False, "start") + _tx(380, 205, "=INDIRECTO(A2)", 14, VERDE_XL, True, "start", True)
    b += _tx(380, 230, "En Microsoft 365, también FILTRAR sobre la tabla.", 12, "#4b5563", False, "start")
    return _svgfig("Listas desplegables dependientes", _svg(700, 250, b), "")


def xl_formato_cond():
    vals = [12.1, 11.5, 13.0, 12.3, 13.5, 19.1, 13.5, 13.2, 13.4, 13.4, 13.6, 21.5]
    meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    b = _tx(130, 25, "Barras de datos", 12, NEGRO, True) + _tx(350, 25, "Escala de color", 12, NEGRO, True) + _tx(560, 25, "Regla: ≥ 15 M", 12, NEGRO, True)
    mx, mn = max(vals), min(vals)
    for k, (m, v) in enumerate(zip(meses, vals)):
        y = 35 + k * 22
        b += _rect(40, y, 50, 22, GRIS_CAB) + _tx(65, y + 15, m, 11, "#4b5563")
        b += _rect(90, y, 130, 22) + f'<rect x="91" y="{y + 3}" width="{126 * v / mx:.1f}" height="16" fill="#93c5fd"/>' + _tx(215, y + 15, _co(v, 1), 11, NEGRO, False, "end")
        t = (v - mn) / (mx - mn)
        r, g_, bb = int(255 - 120 * t), int(255 - 40 * t), int(255 - 120 * t)
        b += _rect(290, y, 120, 22, f"rgb({r},{g_},{bb})") + _tx(404, y + 15, _co(v, 1), 11, NEGRO, False, "end")
        b += _rect(500, y, 120, 22, ROJO_CL if v >= 15 else "#fff") + _tx(614, y + 15, _co(v, 1), 11, ROJO if v >= 15 else NEGRO, v >= 15, "end")
    return _svgfig("Tres tipos de formato condicional", _svg(700, 310, b),
                   "Ventas mensuales de Tienda Caribe (millones). La regla con fórmula resalta solo lo que exige atención: junio y diciembre.")


# =============================================================================
# MÓDULO 6
# =============================================================================
def xl_desborde():
    ciudades = ["Barranquilla", "Bogotá", "Cali", "Cartagena", "Medellín", "Santa Marta"]
    filas = [["ciudades", "", "n"]] + [[c, "", ""] for c in ciudades]
    filas[1][2] = "6"
    g, pos = _hoja(40, 50, filas, [130, 30, 60], col0=7, fila0=1, negrita=(0,))
    b = _barra(40, 10, 520, "H2", "=ORDENAR(UNICOS(Ventas[ciudad]))") + g
    x, y, w = pos(1, 0)
    b += _borde(x, y, w, 24 * 6, AZUL)
    for i in range(2, 7):
        xx, yy, ww = pos(i, 0)
        b = b.replace(f'>{ciudades[i - 1]}</text>', f' fill-opacity="0.75">{ciudades[i - 1]}</text>', 1)
    b += _tx(380, 90, "J2: =CONTARA(H2#)", 13, NEGRO, True, "start", True)
    b += _tx(380, 120, "Una fórmula en H2; el resultado", 12, NEGRO, False, "start") + _tx(380, 138, "se desborda (borde azul) hacia abajo.", 12, NEGRO, False, "start")
    b += _tx(380, 168, "H2# se refiere a todo el resultado", 12, AZUL, True, "start") + _tx(380, 186, "y crece o se encoge con él.", 12, AZUL, False, "start")
    return _svgfig("Una fórmula, muchos resultados", _svg(700, 270, b), "")


def xl_spill_error():
    filas = [["#¡DESBORDAMIENTO!"], [""], [""], ["nota"], [""], [""]]
    g, pos = _hoja(40, 50, filas, [170], col0=7, hl={(0, 0): ROJO_CL, (3, 0): AMARILLO})
    b = _barra(40, 10, 520, "H2", "=ORDENAR(UNICOS(Ventas[ciudad]))") + g
    x, y, w = pos(1, 0)
    b += _borde(x, y - 24, w, 24 * 6, ROJO, 2, True)
    b += _tx(300, 110, "El resultado necesita H2:H7, pero H5 tiene un texto.", 12, NEGRO, False, "start")
    b += _tx(300, 135, "Excel marca con borde punteado el área que necesita.", 12, NEGRO, False, "start")
    b += _tx(300, 165, "Solución: liberar H5 (no mover la fórmula).", 13, VERDE, True, "start")
    return _svgfig("El error #¡DESBORDAMIENTO!", _svg(700, 220, b), "")


def xl_filtrar():
    origen = [["fecha", "ciudad", "canal", "valor"], ["03/12", "Cali", "Web", "45.000"], ["03/12", "Bogotá", "Tienda", "80.000"],
              ["05/12", "Cali", "Tienda", "21.000"], ["06/12", "Cali", "Web", "62.000"], ["07/12", "Medellín", "Web", "33.000"]]
    hl = {(i, j): VERDE_CL for i in (1, 4) for j in range(4)}
    g1, _ = _hoja(20, 50, origen, [60, 80, 70, 70], hl=hl, negrita=(0,), size=10.5)
    res = [["03/12", "Cali", "Web", "45.000"], ["06/12", "Cali", "Web", "62.000"]]
    g2, pos = _hoja(420, 74, res, [60, 70, 60, 70], col0=7, fila0=2, size=10.5)
    b = _tx(20, 28, '=FILTRAR(Ventas;(Ventas[ciudad]="Cali")*(Ventas[canal]="Web");"Sin ventas")', 12.5, NEGRO, True, "start", True) + g1 + g2
    x, y, w = pos(0, 0)
    b += _borde(x, y, 260, 48, AZUL) + _arr(345, 120, 412, 110)
    b += _tx(560, 160, "La multiplicación (*) es Y; la suma (+) sería O.", 11, "#4b5563") + _tx(560, 178, "Si cambian los datos, el resultado cambia solo.", 11, "#4b5563")
    return _svgfig("FILTRAR devuelve las filas que cumplen", _svg(720, 230, b), "")


def xl_apilar():
    b = ""
    for k, (mes, color) in enumerate([("Ene", AZUL_CL), ("Feb", NARANJA_CL), ("Mar", VERDE_CL)]):
        y = 40 + k * 75
        b += _rect(30, y, 160, 22, "#1e3a8a") + _tx(110, y + 15, "fecha · ciudad · valor", 10.5, "#fff", True)
        b += _rect(30, y + 22, 160, 40, color) + _tx(110, y + 46, f"datos de {mes}", 12, NEGRO, True)
    b += _arr(200, 140, 290, 140)
    b += _rect(300, 40, 180, 22, "#1e3a8a") + _tx(390, 55, "fecha · ciudad · valor", 10.5, "#fff", True)
    for k, (mes, color) in enumerate([("Ene", AZUL_CL), ("Feb", NARANJA_CL), ("Mar", VERDE_CL)]):
        b += _rect(300, 62 + k * 40, 180, 40, color) + _tx(390, 86 + k * 40, f"datos de {mes}", 12, NEGRO, True)
    b += _tx(500, 70, "=APILARV(", 13, NEGRO, True, "start", True) + _tx(515, 92, "Ene!A1:C200;", 13, AZUL, True, "start", True)
    b += _tx(515, 114, "EXCLUIR(Feb!A1:C200;1);", 13, "#c2410c", True, "start", True) + _tx(515, 136, "EXCLUIR(Mar!A1:C200;1))", 13, VERDE, True, "start", True)
    b += _tx(500, 175, "EXCLUIR(…;1) quita el encabezado", 11, "#4b5563", False, "start") + _tx(500, 193, "repetido de febrero y marzo.", 11, "#4b5563", False, "start")
    return _svgfig("APILARV une tablas una debajo de otra", _svg(720, 270, b), "")


def xl_let():
    b = _tx(20, 30, "Antes: el mismo cálculo dos veces", 13, ROJO, True, "start")
    b += _rect(20, 40, 680, 50, "#fff", "#fca5a5", 1.5, 6)
    b += _tx(30, 60, "=SI(SUMA(FILTRAR(Ventas[valor];Ventas[ciudad]=J2))>5000000;", 12, NEGRO, False, "start", True)
    b += _tx(30, 80, "    SUMA(FILTRAR(Ventas[valor];Ventas[ciudad]=J2))*0,02;0)", 12, NEGRO, False, "start", True)
    b += _tx(20, 125, "Con LET: cada parte con nombre, calculada una vez", 13, VERDE, True, "start")
    b += _rect(20, 135, 680, 110, "#fff", "#86efac", 1.5, 6)
    lineas = [("=LET(", NEGRO), ("    ventas_ciudad; SUMA(FILTRAR(Ventas[valor];Ventas[ciudad]=J2));", AZUL),
              ("    meta; 5000000;", "#c2410c"), ("    SI(ventas_ciudad>meta; ventas_ciudad*0,02; 0)", VERDE), (")", NEGRO)]
    for k, (s, c) in enumerate(lineas):
        b += _tx(30, 155 + k * 20, s, 12, c, k in (1, 2), "start", True)
    return _svgfig("LET: nombrar los pasos de una fórmula", _svg(720, 260, b), "Alt + Entrar dentro de la barra de fórmulas permite escribir la fórmula en varias líneas.")


# =============================================================================
# MÓDULO 7
# =============================================================================
def xl_td_areas():
    b = _rect(20, 20, 200, 260, "#f9fafb", "#d1d5db", 1, 6) + _tx(120, 42, "Campos de la tabla dinámica", 11, NEGRO, True)
    for k, c in enumerate(["fecha", "ciudad", "categoria", "canal", "valor"]):
        b += _rect(35, 55 + k * 26, 170, 22, "#fff", "#d1d5db") + _tx(45, 70 + k * 26, ("☑ " if c in ("ciudad", "categoria", "valor") else "☐ ") + c, 11, NEGRO, False, "start")
    areas = [(35, 195, "Filtros", "canal"), (125, 195, "Columnas", "categoria"), (35, 240, "Filas", "ciudad"), (125, 240, "Valores", "Suma de valor")]
    for x, y, t, c in areas:
        b += _tx(x, y - 4, t, 10, "#6b7280", True, "start") + _rect(x, y, 82, 24, AZUL_CL, AZUL) + _tx(x + 41, y + 16, c, 9.5, "#1e3a8a", True)
    filas = [["canal", "(Todas) ▾", "", ""], ["", "", "", ""], ["Suma de valor", "Aseo", "Café", "Snacks"], ["Barranquilla", "12,4", "14,6", "8,4"], ["Bogotá", "12,6", "15,3", "9,7"], ["Cali", "2,6", "3,6", "2,4"]]
    g, _ = _hoja(270, 30, filas, [110, 70, 70, 70], hl={(2, j): AZUL_CL for j in range(4)}, negrita=(2,))
    b += g + _arr(222, 252, 292, 140, GRIS, dash=True)
    b += _tx(470, 225, "Ventas de Tienda Caribe en millones", 11, "#4b5563")
    return _svgfig("Las cuatro áreas de una tabla dinámica", _svg(720, 290, b), "Arrastrar un campo a otra área reorganiza el resumen al instante, sin escribir fórmulas.")


def xl_mostrar_como():
    v = _tienda()
    c = v.groupby("ciudad")["valor"].sum().sort_values()
    p = c / c.sum()
    fg = FigF("Participación en las ventas", "", (0, 0.5), (0.3, len(c) + 0.7), w=600, h=280, hy=True)
    for k, (ciu, val) in enumerate(p.items(), start=1):
        fg.rect(0, val, k - 0.35, k + 0.35, color=AZUL if ciu in ("Bogotá", "Barranquilla") else GRIS, op=0.85)
        fg.txt(val, k, f"{ciu}: {_co(100 * val, 1)}% ({_co(c[ciu] / 1e6, 1)} M)", align="left", dx=6, bold=True)
    return F("Mostrar valores como % del total general", [("", fg,
             "El mismo campo 'valor' puesto dos veces en Valores: una como suma y otra como porcentaje. Bogotá y Barranquilla suman 55% de las ventas.")])


def xl_segmentacion():
    b = _rect(20, 30, 150, 180, "#fff", "#9ca3af", 1, 6) + _tx(95, 50, "canal", 12, NEGRO, True)
    for k, (c, on) in enumerate([("Tienda", False), ("Web", True), ("WhatsApp", False)]):
        b += _rect(35, 62 + k * 40, 120, 30, AZUL if on else "#f3f4f6", AZUL if on else "#d1d5db", 1, 4) + _tx(95, 82 + k * 40, c, 12, "#fff" if on else "#6b7280", True)
    b += _box(280, 30, 200, 70, ["Tabla dinámica 1", "ventas por ciudad"], "#f9fafb", "#6b7280", NEGRO, 12)
    b += _box(280, 140, 200, 70, ["Tabla dinámica 2", "ventas por mes"], "#f9fafb", "#6b7280", NEGRO, 12)
    b += _box(520, 85, 170, 70, ["Gráfico dinámico"], "#f9fafb", "#6b7280", NEGRO, 12)
    b += _arr(172, 100, 277, 68, AZUL) + _arr(172, 120, 277, 175, AZUL) + _arr(482, 175, 535, 158, GRIS, dash=True)
    b += _tx(355, 240, "Una segmentación conectada (Conexiones de informe) filtra todo a la vez", 12, "#4b5563")
    return _svgfig("Una segmentación, varios informes", _svg(720, 255, b), "")


def xl_agruparpor():
    b = _tx(20, 28, "=AGRUPARPOR(Ventas[ciudad];Ventas[valor];SUMA;;;-2)", 14, NEGRO, True, "start", True)
    v = _tienda()
    c = v.groupby("ciudad")["valor"].sum().sort_values(ascending=False)
    filas = [[k, _co(x)] for k, x in c.items()] + [["Total", _co(c.sum())]]
    g, pos = _hoja(40, 50, filas, [130, 120], col0=7, fila0=2, negrita=(len(filas) - 1,))
    b += g + _borde(pos(0, 0)[0], pos(0, 0)[1], 250, 24 * len(filas), AZUL)
    notas = [("filas: por qué agrupar", "Ventas[ciudad]"), ("valores: qué resumir", "Ventas[valor]"), ("función (sin paréntesis)", "SUMA"), ("orden: columna 2, descendente", "-2")]
    for k, (t, s) in enumerate(notas):
        b += _tx(380, 80 + k * 38, s, 13, AZUL, True, "start", True) + _tx(380, 97 + k * 38, t, 11, "#4b5563", False, "start")
    return _svgfig("AGRUPARPOR: un resumen que se actualiza solo", _svg(720, 245, b), "Disponible en Microsoft 365 desde finales de 2024. Los argumentos vacíos (;;) dejan los valores por defecto de encabezados y totales.")


# =============================================================================
# MÓDULO 8
# =============================================================================
def xl_elegir_grafico():
    casos = [("¿Cómo cambia en el tiempo?", "Líneas"), ("¿Cómo se comparan?", "Barras ordenadas"), ("¿Cómo se distribuye?", "Histograma"),
             ("¿Se relacionan dos variables?", "Dispersión"), ("¿Cómo se llega de A a B?", "Cascada"), ("¿Qué pocas causas pesan más?", "Pareto")]
    b = ""
    rng = np.random.default_rng(3)
    for k, (q, t) in enumerate(casos):
        x, y = 20 + (k % 3) * 230, 15 + (k // 3) * 150
        b += _rect(x, y, 215, 135, "#fff", "#d1d5db", 1, 8) + _tx(x + 107, y + 20, q, 11, NEGRO, True) + _tx(x + 107, y + 125, t, 12, AZUL, True)
        if t == "Líneas":
            pts = " ".join(f"{x + 25 + i * 17},{y + 95 - v}" for i, v in enumerate([20, 25, 22, 30, 28, 45, 30, 33, 35, 38, 40, 62]))
            b += f'<polyline points="{pts}" fill="none" stroke="{AZUL}" stroke-width="2.5"/>'
        elif t == "Barras ordenadas":
            for i, w in enumerate([150, 120, 85, 60, 40]):
                b += _rect(x + 30, y + 32 + i * 15, w, 11, AZUL if i == 0 else "#9ca3af", "none")
        elif t == "Histograma":
            for i, hh in enumerate([8, 20, 38, 55, 48, 30, 15, 6]):
                b += _rect(x + 30 + i * 19, y + 100 - hh, 18, hh, "#93c5fd", "#fff")
        elif t == "Dispersión":
            for _ in range(28):
                a = rng.uniform(0, 1)
                b += f'<circle cx="{x + 30 + a * 155:.0f}" cy="{y + 100 - a * 55 - rng.normal(0, 8):.0f}" r="3" fill="{AZUL}" opacity="0.7"/>'
        elif t == "Cascada":
            base, xs = 40, x + 30
            b += _rect(xs, y + 100 - base, 22, base, "#6b7280", "none")
            pos_ = base
            for i, d in enumerate([12, -6, 10, -4]):
                top = pos_ + max(d, 0)
                b += _rect(xs + 30 * (i + 1), y + 100 - top, 22, abs(d), VERDE if d > 0 else ROJO, "none")
                pos_ += d
            b += _rect(xs + 150, y + 100 - pos_, 22, pos_, "#1e3a8a", "none")
        else:
            acum = 0
            for i, hh in enumerate([55, 35, 20, 12, 8, 5]):
                b += _rect(x + 30 + i * 25, y + 100 - hh, 22, hh, AZUL, "none")
            pts = " ".join(f"{x + 41 + i * 25},{y + 100 - 60 * c}" for i, c in enumerate([0.41, 0.67, 0.81, 0.90, 0.96, 1.0]))
            b += f'<polyline points="{pts}" fill="none" stroke="{ROJO}" stroke-width="2"/>'
    return _svgfig("La pregunta decide el gráfico", _svg(710, 315, b), "")


def xl_antes_despues():
    v = _tienda()
    cat = v.groupby("categoria")["valor"].sum().sort_values()
    a = FigCat("", "Ventas (pesos)", (0.3, 5.7), (0, 60e6), title="Por defecto: orden alfabético, sin mensaje", w=300, h=260)
    for k, (c, x) in enumerate(sorted(cat.items()), start=1):
        a.rect(k - 0.35, k + 0.35, 0, x, color=[AZUL, NARANJA, VERDE, MORADO, ROJO][k - 1], op=0.9).txt(k, 0, c[:6], dy=12)
    b = FigF("", "", (0, 80), (0.4, 5.6), title="El café es la categoría que más vende", w=300, h=260, hx=True, hy=True)
    for k, (c, x) in enumerate(cat.items(), start=1):
        b.rect(0, x / 1e6, k - 0.35, k + 0.35, color=AZUL if c == "Café" else GRIS, op=0.9).txt(x / 1e6, k, f"{c} {_co(x / 1e6, 1)} M", align="left", dx=4, bold=c == "Café")
    return F("Menos es más", [("", [a, b],
             "Mismos datos. A la derecha: barras ordenadas, un solo color de resalte, etiquetas directas y un título que dice la conclusión.")])


def xl_cascada():
    v = _tienda()
    cas = (v[v.mes == 12].groupby("categoria")["valor"].sum() - v[v.mes == 11].groupby("categoria")["valor"].sum()).sort_values(ascending=False) / 1e6
    base = v[v.mes == 11]["valor"].sum() / 1e6
    fg = FigCat("", "Millones de pesos", (0, len(cas) + 2), (0, 24), w=620, h=300)
    fg.rect(0.15, 0.85, 0, base, color="#6b7280", op=0.9).txt(0.5, base, _co(base, 1), dy=-10, bold=True).txt(0.5, 0, "Nov", dy=12, bold=True)
    pos = base
    for i, (c, d) in enumerate(cas.items(), start=1):
        fg.rect(i + 0.15, i + 0.85, pos, pos + d, color=VERDE, op=0.85).txt(i + 0.5, pos + d, f"+{_co(d, 2)}", dy=-10).txt(i + 0.5, 0, c, dy=12)
        pos += d
    n = len(cas) + 1
    fg.rect(n + 0.15, n + 0.85, 0, pos, color="#1e3a8a", op=0.9).txt(n + 0.5, pos, _co(pos, 1), dy=-10, bold=True).txt(n + 0.5, 0, "Dic", dy=12, bold=True)
    return F("Gráfico de cascada: de noviembre a diciembre", [("", fg,
             "Cada barra flotante es el aporte de una categoría al salto de 13,6 a 21,5 millones. Todas suben; el aseo y el café son las que más aportan.")])


def xl_pareto():
    v = _tienda()
    prod = v.groupby("producto_id")["valor"].sum().sort_values(ascending=False)
    acum = prod.cumsum() / prod.sum()
    n50 = int((acum < 0.5).sum()) + 1
    fg = FigCat("40 productos ordenados de mayor a menor venta", "% acumulado de las ventas", (0, 41), (0, 1.05), w=620, h=300)
    mx = prod.max()
    for k, (p, x) in enumerate(prod.items(), start=1):
        fg.rect(k - 0.4, k + 0.4, 0, 0.9 * x / mx, color=AZUL if k <= n50 else GRIS, op=0.6)
    fg.line(np.arange(1, 41), acum.values, color=ROJO)
    fg.guide(n50, acum.iloc[n50 - 1], None, "50%", color=ROJO)
    fg.pt(n50, acum.iloc[n50 - 1], f"{n50} productos suman la mitad", color=ROJO, dx=10, dy=12)
    return F("Diagrama de Pareto de los productos", [("", fg, "Las barras (escala relativa) son las ventas de cada producto; la línea roja, el acumulado. La concentración es moderada: no es un 80/20.")])


def xl_minigraficos():
    v = _tienda()
    t = v.pivot_table(index="ciudad", columns="mes", values="valor", aggfunc="sum")
    b = _rect(30, 20, 160, 26, "#1e3a8a") + _tx(110, 38, "ciudad", 12, "#fff", True) + _rect(190, 20, 120, 26, "#1e3a8a") + _tx(250, 38, "ventas 2025", 12, "#fff", True)
    b += _rect(310, 20, 220, 26, "#1e3a8a") + _tx(420, 38, "tendencia (mismo eje)", 12, "#fff", True)
    mx = t.values.max()
    for k, (ciu, fila) in enumerate(t.iterrows()):
        y = 46 + k * 34
        b += _rect(30, y, 160, 34) + _tx(40, y + 22, ciu, 12, NEGRO, False, "start") + _rect(190, y, 120, 34) + _tx(302, y + 22, _co(fila.sum() / 1e6, 1) + " M", 12, NEGRO, False, "end")
        b += _rect(310, y, 220, 34)
        pts = " ".join(f"{320 + i * 18:.0f},{y + 30 - 26 * val / mx:.1f}" for i, val in enumerate(fila.values))
        b += f'<polyline points="{pts}" fill="none" stroke="{AZUL}" stroke-width="1.8"/>'
        i_max = int(np.argmax(fila.values))
        b += f'<circle cx="{320 + i_max * 18}" cy="{y + 30 - 26 * fila.values[i_max] / mx:.1f}" r="3" fill="{ROJO}"/>'
    return _svgfig("Minigráficos: una tendencia por fila", _svg(560, 260, b),
                   "Con el mismo eje vertical para todos se comparan niveles: Bogotá y Barranquilla arriba, Cali abajo. El punto rojo marca el mes de mayor venta de cada ciudad (junio o diciembre).")


# =============================================================================
# MÓDULO 9
# =============================================================================
def xl_pq_flujo():
    b = _box(20, 60, 150, 70, ["1. Obtener", "Excel, CSV, carpeta,", "base de datos, web"], AZUL_CL, AZUL, "#1e3a8a", 12)
    b += _box(230, 60, 200, 70, ["2. Transformar", "editor de Power Query"], NARANJA_CL, NARANJA, "#9a3412", 12)
    b += _box(490, 60, 190, 70, ["3. Cargar", "tabla, conexión o", "modelo de datos"], VERDE_CL, VERDE, "#166534", 12)
    b += _arr(172, 95, 227, 95) + _arr(432, 95, 487, 95)
    b += _rect(230, 150, 200, 150, "#fff", "#9ca3af", 1, 6) + _tx(330, 170, "Pasos aplicados", 12, NEGRO, True)
    for k, p in enumerate(["Origen", "QuitarFilasSuperiores", "EncabezadosPromovidos", "SinFilaTotal", "AnularDinamizacion", "TiposCambiados"]):
        b += _tx(250, 192 + k * 18, f"⚙ {p}", 11, "#374151", False, "start")
    b += _flecha_curva(600, 135, 440, 230, GRIS, curva=40) + _tx(600, 260, "Mes siguiente: Actualizar", 12, VERDE, True) + _tx(600, 278, "y todos los pasos se repiten", 11, "#4b5563")
    return _svgfig("Power Query graba los pasos", _svg(700, 310, b), "")


def xl_unpivot():
    ancha = [["Sucursal", "Café", "Snacks", "Aseo"], ["Cali", "1.259", "859", "1.158"], ["Bogotá", "6.616", "3.234", "4.709"]]
    g1, _ = _hoja(20, 50, ancha, [80, 60, 60, 60], hl={(i, 0): NARANJA_CL for i in (1, 2)}, negrita=(0,), size=10.5)
    larga = [["Sucursal", "Categoria", "Ventas"], ["Cali", "Café", "1.259"], ["Cali", "Snacks", "859"], ["Cali", "Aseo", "1.158"],
             ["Bogotá", "Café", "6.616"], ["Bogotá", "Snacks", "3.234"], ["Bogotá", "Aseo", "4.709"]]
    g2, _ = _hoja(420, 30, larga, [80, 80, 70], hl={(i, 0): NARANJA_CL for i in range(1, 7)}, negrita=(0,), size=10.5)
    b = _tx(150, 35, "Ancha (para leer)", 12, NEGRO, True) + g1 + g2 + _tx(545, 22, "Larga (para analizar)", 12, NEGRO, True)
    b += _arr(320, 110, 412, 110) + _tx(365, 140, "Anular dinamización", 11, VERDE_XL, True) + _tx(365, 156, "de otras columnas", 11, VERDE_XL, True)
    b += _tx(170, 160, "Miles de pesos de febrero", 10, "#6b7280")
    return _svgfig("Anular dinamización", _svg(720, 240, b),
                   "Se seleccionan las columnas que se conservan (Sucursal) y se deshacen las demás. Si el mes siguiente llega una categoría nueva, también se incluye.")


def xl_anexar():
    b = ""
    for k, (mes, c) in enumerate([("Enero", AZUL_CL), ("Febrero", NARANJA_CL), ("Marzo", VERDE_CL)]):
        b += _box(20, 20 + k * 65, 150, 52, [mes, "30 filas"], c, "#6b7280", NEGRO, 12)
        b += _arr(172, 46 + k * 65, 258, 110)
    b += _box(262, 70, 170, 80, ["Anexar", "90 filas"], "#f3f4f6", "#374151", NEGRO, 14)
    b += _tx(560, 60, "Las columnas se emparejan", 12, NEGRO, True) + _tx(560, 78, "por NOMBRE, no por posición:", 12, NEGRO, True)
    g, _ = _hoja(460, 95, [["Lácteos", "Lacteos"], ["1.681", ""], ["", "1.846"]], [90, 90], hl={(1, 1): ROJO_CL, (2, 0): ROJO_CL}, negrita=(0,))
    b += g + _tx(560, 200, "Normalizar los nombres antes", 11, ROJO, True) + _tx(560, 216, "o después de anular dinamización", 11, ROJO, True)
    return _svgfig("Anexar consultas", _svg(700, 230, b), "")


def xl_combinar():
    tipos = [("Externa izquierda", True, True, False), ("Interna", False, True, False), ("Externa completa", True, True, True), ("Anti izquierda", True, False, False)]
    b = ""
    for k, (t, izq, inter, der) in enumerate(tipos):
        cx = 95 + k * 170
        sombra = lambda on: AZUL if on else "#fff"
        b += f'<circle cx="{cx - 22}" cy="80" r="45" fill="{sombra(izq)}" fill-opacity="0.55" stroke="#1e3a8a"/>'
        b += f'<circle cx="{cx + 22}" cy="80" r="45" fill="{sombra(der)}" fill-opacity="0.55" stroke="#1e3a8a"/>'
        if inter:
            b += f'<path d="M{cx},{80 - 39} A45,45 0 0,1 {cx},{80 + 39} A45,45 0 0,1 {cx},{80 - 39} z" fill="{AZUL}" fill-opacity="0.9"/>'
        elif izq:
            b += f'<path d="M{cx},{80 - 39} A45,45 0 0,1 {cx},{80 + 39} A45,45 0 0,1 {cx},{80 - 39} z" fill="#fff"/>'
        b += _tx(cx, 150, t, 12, NEGRO, True)
    b += _tx(85 + 80, 175, "Ventas ← Clientes", 11, "#6b7280") + _tx(350, 205, "Como BUSCARX o merge de pandas: verificar que la clave no se repita en la tabla de búsqueda", 11, "#4b5563")
    return _svgfig("Tipos de combinación de consultas", _svg(700, 220, b), "Círculo izquierdo: primera tabla (ventas); derecho: segunda (clientes). En azul, las filas que se conservan.")


# =============================================================================
# MÓDULO 10
# =============================================================================
def xl_estrella():
    b = _box(270, 120, 160, 80, ["Ventas", "hechos · 6.000 filas", "cantidad, canal"], NARANJA_CL, NARANJA, "#9a3412", 12)
    dims = [(40, 20, "Clientes", "cliente_id · ciudad · segmento"), (480, 20, "Productos", "producto_id · categoría · precio"),
            (40, 230, "Calendario", "fecha · mes · trimestre"), (480, 230, "Canales", "(opcional)")]
    for x, y, t, s in dims:
        b += _box(x, y, 180, 70, [t, s], AZUL_CL, AZUL, "#1e3a8a", 11)
    b += _arr(220, 70, 280, 125, AZUL) + _arr(480, 70, 420, 125, AZUL) + _arr(220, 260, 280, 195, AZUL) + _arr(480, 260, 420, 195, AZUL, dash=True)
    b += _tx(350, 320, "Cada relación es de uno (dimensión) a varios (hechos); el filtro fluye de las dimensiones a los hechos", 11, "#4b5563")
    return _svgfig("El esquema en estrella", _svg(700, 335, b), "")


def xl_contexto_filtro():
    filas = [["Suma de valor", "Tienda", "Web", "WhatsApp"], ["Barranquilla", "24,50", "13,50", "7,08"], ["Bogotá", "27,10", "13,26", "8,25"], ["Cali", "6,15", "3,06", "1,63"]]
    g, pos = _hoja(20, 40, filas, [110, 70, 70, 80], hl={(3, 2): AMARILLO}, negrita=(0,))
    b = g + _tx(20, 25, "La medida [Ventas Totales] en cada celda", 12, NEGRO, True, "start")
    x, y, w = pos(3, 2)
    b += _arr(x + w, y + 12, 400, 100, NARANJA)
    b += _box(405, 50, 280, 110, ["Contexto de filtro de esta celda", "Clientes[ciudad] = \"Cali\"", "Ventas[canal] = \"Web\"", "→ SUMX solo sobre esas filas"], NARANJA_CL, NARANJA, "#9a3412", 12)
    b += _tx(350, 200, "La fórmula es la misma en todas las celdas; lo que cambia son los filtros que le llegan", 11, "#4b5563")
    return _svgfig("El contexto de filtro", _svg(700, 215, b), "Valores en millones de pesos.")


def xl_calculate():
    b = _box(20, 40, 200, 70, ["Celda: Cali", "[Ventas Totales]", "= 10,84 M"], AZUL_CL, AZUL, "#1e3a8a", 12)
    b += _box(260, 40, 200, 70, ["CALCULATE(…;", "ALL(Clientes[ciudad]))", "= 170,21 M"], NARANJA_CL, NARANJA, "#9a3412", 12)
    b += _box(500, 40, 180, 70, ["% del Total", "DIVIDE(10,84; 170,21)", "= 6,37%"], VERDE_CL, VERDE, "#166534", 12)
    b += _arr(222, 75, 257, 75) + _arr(462, 75, 497, 75)
    b += _tx(360, 140, "ALL quita el filtro de ciudad que venía de la tabla dinámica:", 12, NEGRO)
    b += _tx(360, 160, "el denominador es siempre el total de todas las ciudades", 12, NEGRO)
    return _svgfig("CALCULATE cambia los filtros", _svg(700, 180, b), "")


# =============================================================================
# MÓDULO 11
# =============================================================================
def xl_buscar_objetivo():
    fg = Fig("Cantidad vendida", "Utilidad (millones)", (0, 2200), (-13, 11), w=600, h=300)
    q = np.linspace(0, 2200, 50)
    fg.line(q, ((25000 - 15000) * q - 12e6) / 1e6, color=AZUL, label="Utilidad = 10.000 × Q − 12.000.000", at=-1, dx=-260, dy=-14)
    fg.seg(0, 0, 2200, 0, color=GRIS, dash=False, w=1)
    fg.guide(1200, 0, "1.200", None, color=ROJO)
    fg.pt(1200, 0, "Buscar objetivo: utilidad = 0", color=ROJO, dx=10, dy=-14)
    return F("Buscar objetivo: el punto de equilibrio", [("", fg,
             "Excel cambia la cantidad hasta que la utilidad llega a 0: 1.200 unidades, lo mismo que 12.000.000 / (25.000 − 15.000).")])


def xl_amortizacion():
    P, ea, n = 30_000_000, 0.24, 36
    im = (1 + ea) ** (1 / 12) - 1
    cuota = P * im / (1 - (1 + im) ** -n)
    saldo, ints, abs_ = P, [], []
    for _ in range(n):
        i = saldo * im
        ints.append(i)
        abs_.append(cuota - i)
        saldo -= cuota - i
    fg = Fig("Mes", "Pesos (miles)", (0, 37), (0, 1250), w=620, h=300)
    for k in range(n):
        fg.rect(k + 0.6, k + 1.4, 0, abs_[k] / 1000, color=AZUL, op=0.8)
        fg.rect(k + 0.6, k + 1.4, abs_[k] / 1000, cuota / 1000, color=NARANJA, op=0.8)
    fg.txt(3, 1180, "interés", color=NARANJA, bold=True).txt(33, 1180, "abono a capital", color=AZUL, bold=True)
    return F("Composición de la cuota fija", [("", fg,
             f"Crédito de 30 millones a 24% EA y 36 meses: cuota de {_co(cuota)}. Al principio casi la mitad es interés; al final casi todo es abono a capital.")])


def xl_vpn_tasa():
    fl = np.array([-80e6, 18e6, 22e6, 25e6, 27e6, 30e6])
    r = np.linspace(0, 0.3, 61)
    vpn = [sum(f / (1 + x) ** t for t, f in enumerate(fl)) / 1e6 for x in r]
    fg = Fig("Tasa de descuento", "VPN (millones)", (0, 0.3), (-25, 45), w=600, h=300)
    fg.line(r, vpn, color=AZUL).seg(0, 0, 0.3, 0, color=GRIS, dash=False, w=1)
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if sum(f / (1 + mid) ** t for t, f in enumerate(fl)) > 0 else (lo, mid)
    fg.pt(mid, 0, f"TIR = {_co(100 * mid, 2)}%", color=VERDE, dx=-10, dy=-14, align="right")
    v15 = sum(f / (1 + 0.15) ** t for t, f in enumerate(fl)) / 1e6
    fg.pt(0.15, v15, f"al 15%: VPN = {_co(v15, 2)} M", color=ROJO, dx=14, dy=-16)
    return F("VPN y TIR del proyecto", [("", fg,
             "El VPN cae a medida que sube la tasa exigida. La TIR es donde cruza el cero; como queda por debajo de 15%, el VPN a esa tasa es negativo.")])


# =============================================================================
# MÓDULO 12
# =============================================================================
@functools.lru_cache(maxsize=1)
def _casas():
    import wooldridge
    return wooldridge.data("hprice1")[["price", "sqrft", "bdrms"]]


def xl_regresion():
    c = _casas()
    b1, b0 = np.polyfit(c["sqrft"], c["price"], 1)
    r2 = np.corrcoef(c["sqrft"], c["price"])[0, 1] ** 2
    fg = Fig("Área (pies cuadrados)", "Precio (miles de dólares)", (1000, 4000), (100, 750), w=600, h=300)
    fg.scatter(c["sqrft"], c["price"])
    fg.f(lambda x: b0 + b1 * x, 1000, 4000, label=f"y = {_co(b1, 4)}x + {_co(b0, 2)}   R² = {_co(r2, 4)}", color=ROJO, dx=-330, dy=-20)
    return F("Línea de tendencia en un gráfico de dispersión", [("", fg,
             "88 casas de hprice1 (Wooldridge). La línea de tendencia muestra la ecuación y el R² con una sola variable; para varias, ESTIMACION.LINEAL.")])


def xl_estimacion_lineal():
    import statsmodels.api as sm
    c = _casas()
    m = sm.OLS(c["price"], sm.add_constant(c[["sqrft", "bdrms"]])).fit()
    filas = [["habitaciones", "área", "intercepto", "← qué es"],
             [_co(m.params["bdrms"], 4), _co(m.params["sqrft"], 4), _co(m.params["const"], 4), "coeficientes"],
             [_co(m.bse["bdrms"], 4), _co(m.bse["sqrft"], 4), _co(m.bse["const"], 4), "errores estándar"],
             [_co(m.rsquared, 4), _co(np.sqrt(m.scale), 2), "#N/D", "R² · error de estimación"],
             [_co(m.fvalue, 2), str(int(m.df_resid)), "#N/D", "F · grados de libertad"],
             [_co(m.ess, 0), _co(m.ssr, 0), "#N/D", "SC regresión · SC residuos"]]
    g, _ = _hoja(20, 50, filas, [110, 100, 110, 190], hl={(0, 0): NARANJA_CL, (0, 1): NARANJA_CL, (1, 0): AMARILLO, (1, 1): AMARILLO, (1, 2): AMARILLO},
                 negrita=(0,), alinear={3: "start"})
    b = _tx(20, 30, "=ESTIMACION.LINEAL(precio; area:habitaciones; VERDADERO; VERDADERO)", 13, NEGRO, True, "start", True) + g
    b += _tx(330, 240, "Los coeficientes salen en orden INVERSO a las columnas de X", 12, ROJO, True)
    return _svgfig("La salida de ESTIMACION.LINEAL", _svg(700, 255, b), "Los encabezados de la fila 1 no los escribe Excel: se agregan para leer la matriz.")


def xl_pronostico_lineal():
    from content.excel.avanzado_1 import SERIE
    ns = {}
    exec(SERIE, ns)
    s = ns["ventas_mes"] / 1e6
    t = np.arange(36)
    b1, b0 = np.polyfit(t[:24], s.values[:24], 1)
    fg = Fig("Mes (enero de 2023 = 1)", "Millones", (0, 37), (5, 28), w=620, h=300)
    fg.line(t + 1, s.values, color="#374151").scatter(t + 1, s.values, color="#374151", size=20, op=0.9)
    fg.line(t[24:] + 1, b0 + b1 * t[24:], color=ROJO, dash=True, label="PRONOSTICO.LINEAL 2025", at=-1, dx=-180, dy=-40)
    fg.rect(24.5, 36.5, 5, 28, color=AZUL, op=0.08)
    return F("Una recta no ve la estacionalidad", [("", fg,
             "La tendencia lineal estimada con 2023–2024 pasa por el medio de los picos de junio y diciembre: subestima los picos y sobreestima los meses normales. PRONOSTICO.ETS modela el ciclo de 12 meses.")])


def xl_montecarlo():
    rng = np.random.default_rng(2026)
    q = rng.normal(1500, 200, 10_000)
    u = ((25000 - 15000) * q - 12e6) / 1e6
    fg = Fig("Utilidad (millones)", "Simulaciones", (-6, 12), (0, 1500), w=600, h=300)
    c, e = np.histogram(u, bins=np.arange(-6, 12.5, 0.5))
    for k in range(len(c)):
        fg.rect(e[k], e[k + 1], 0, c[k], color=ROJO if e[k + 1] <= 0 else AZUL, op=0.75)
    p = (u < 0).mean()
    fg.txt(-3.5, 300, f"pérdida: {_co(100 * p, 1)}%", color=ROJO, bold=True)
    fg.txt(8, 1200, f"media: {_co(u.mean(), 2)} M", color=AZUL, bold=True)
    return F("10.000 escenarios de utilidad", [("", fg,
             "Cantidad vendida normal con media 1.500 y desviación 200, precio 25.000, costo variable 15.000 y fijos 12 millones. El modelo fijo diría 3 millones; la simulación agrega que hay cerca de 7% de probabilidad de perder.")])


# =============================================================================
# MÓDULO 13
# =============================================================================
def xl_lambda():
    b = _box(20, 50, 200, 80, ["1. Probar en una celda", "=LAMBDA(precio;tasa;", "precio*(1+tasa))(100000;19%)"], "#f3f4f6", "#6b7280", NEGRO, 11)
    b += _box(250, 50, 200, 80, ["2. Administrador de nombres", "Nombre: CONIVA", "=LAMBDA(precio;tasa;…)"], AZUL_CL, AZUL, "#1e3a8a", 11)
    b += _box(480, 50, 200, 80, ["3. Usar en todo el libro", "=CONIVA(B2;19%)", "→ 119.000"], VERDE_CL, VERDE, "#166534", 11)
    b += _arr(222, 90, 247, 90) + _arr(452, 90, 477, 90)
    b += _tx(350, 170, "Escriba en el campo Comentario qué hace la función y qué argumentos espera", 11, "#4b5563")
    return _svgfig("De una fórmula a una función propia", _svg(700, 185, b), "")


def xl_byrow():
    b = ""
    paneles = [("MAP", "cada celda → una celda"), ("BYROW", "cada fila → un valor"), ("BYCOL", "cada columna → un valor"), ("SCAN", "acumula paso a paso")]
    for k, (t, s) in enumerate(paneles):
        x0 = 20 + k * 172
        b += _tx(x0 + 80, 22, t, 14, VERDE_XL, True) + _tx(x0 + 80, 40, s, 10.5, "#4b5563")
        for i in range(3):
            for j in range(3):
                fill = AZUL_CL
                if t == "BYROW" and i == 1:
                    fill = NARANJA_CL
                if t == "BYCOL" and j == 1:
                    fill = NARANJA_CL
                if t == "MAP" and (i, j) == (1, 1):
                    fill = NARANJA_CL
                b += _rect(x0 + j * 30, 55 + i * 30, 30, 30, fill, "#9ca3af")
        if t == "MAP":
            b += _arr(x0 + 95, 115, x0 + 115, 115) + _rect(x0 + 120, 100, 30, 30, VERDE_CL, VERDE)
        elif t == "BYROW":
            b += _arr(x0 + 95, 100, x0 + 115, 100) + "".join(_rect(x0 + 120, 55 + i * 30, 30, 30, VERDE_CL if i == 1 else "#fff", VERDE) for i in range(3))
        elif t == "BYCOL":
            b += _arr(x0 + 45, 150, x0 + 45, 162) + "".join(_rect(x0 + j * 30, 165, 30, 30, VERDE_CL if j == 1 else "#fff", VERDE) for j in range(3))
        else:
            vals, acc = [5, 3, 8], 0
            for i, vv in enumerate(vals):
                acc += vv
                b += _tx(x0 + 15, 75 + i * 30, vv, 12, NEGRO, True) + _tx(x0 + 135, 75 + i * 30, acc, 12, VERDE, True)
            b += _arr(x0 + 95, 100, x0 + 115, 100)
    b += _tx(350, 225, "=BYROW(B2:M40;LAMBDA(fila;MAX(fila)))  →  el máximo de cada fila, sin columnas auxiliares", 12, NEGRO, True, "middle", True)
    return _svgfig("Funciones que aplican una LAMBDA", _svg(710, 240, b), "")


def xl_regex():
    b = _tx(350, 30, "Patrón: 3\\d{2}[\\s-]?\\d{3}[\\s-]?\\d{4}", 16, NEGRO, True, "middle", True)
    partes = [("3", "empieza por 3", AZUL), ("\\d{2}", "2 dígitos", AZUL), ("[\\s-]?", "espacio o guion, opcional", NARANJA),
              ("\\d{3}", "3 dígitos", VERDE), ("[\\s-]?", "opcional", NARANJA), ("\\d{4}", "4 dígitos", MORADO)]
    x = 40
    for s, d, c in partes:
        w = 18 + 12 * len(s)
        b += _rect(x, 55, w, 34, "#fff", c, 2, 6) + _tx(x + w / 2, 77, s, 14, c, True, "middle", True) + _tx(x + w / 2, 108, d, 9.5, c, True)
        x += w + 12
    ejemplos = [('"Cel: 300 123 4567"', "3001234567", True), ('"tel 3159876543 (oficina)"', "3159876543", True), ('"315-222-3344"', "3152223344", True), ('"3123456"', "#N/A (solo 7 dígitos)", False)]
    for k, (txt, r, ok) in enumerate(ejemplos):
        y = 150 + k * 26
        b += _tx(60, y, txt, 12, NEGRO, False, "start", True) + _tx(360, y, "→", 13, GRIS, True) + _tx(390, y, r, 12, VERDE if ok else ROJO, True, "start", True)
    return _svgfig("Leer una expresión regular", _svg(700, 250, b), "REGEXEXTRACT devuelve la parte del texto que cumple el patrón; REGEXREPLACE(…;\"\\D\";\"\") deja solo los dígitos.")


def xl_auditoria_flechas():
    filas = [["Parámetro", "IVA", "19%"], ["", "", ""], ["producto", "subtotal", "total"], ["Café", "744.000", "885.360"], ["Té", "432.000", "514.080"]]
    g, pos = _hoja(40, 40, filas, [100, 100, 100], hl={(0, 2): AMARILLO, (3, 2): VERDE_CL}, negrita=(2,))
    b = _barra(40, 5, 520, "C4", "=B4*(1+$C$1)") + g
    x1, y1, w1 = pos(0, 2)
    x2, y2, w2 = pos(3, 1)
    x3, y3, w3 = pos(3, 2)
    b += f'<circle cx="{x1 + 20}" cy="{y1 + 12}" r="4" fill="{AZUL}"/><circle cx="{x2 + 12}" cy="{y2 + 18}" r="4" fill="{AZUL}"/>'
    b += _arr(x1 + 20, y1 + 12, x3 + 20, y3 + 4, AZUL) + _flecha_curva(x2 + 12, y2 + 18, x3 + 8, y3 + 18, AZUL, curva=18)
    b += _tx(420, 90, "Rastrear precedentes en C4:", 12, NEGRO, True, "start") + _tx(420, 108, "flechas azules desde C1 y B4", 12, AZUL, False, "start")
    b += _tx(420, 140, "Mostrar fórmulas (Ctrl + ´)", 12, NEGRO, True, "start") + _tx(420, 158, "e Ir a Especial > Constantes", 12, NEGRO, True, "start")
    b += _tx(420, 176, "encuentran números escritos a mano", 12, "#4b5563", False, "start")
    return _svgfig("Auditar de dónde viene un valor", _svg(700, 200, b), "")


# =============================================================================
# MÓDULO 14
# =============================================================================
def xl_macro_flujo():
    b = _box(20, 50, 170, 80, ["⏺ Grabar macro", "nombre, atajo,", "dónde guardarla"], ROJO_CL, ROJO, "#991b1b", 12)
    b += _box(230, 50, 170, 80, ["Hacer las acciones", "formato, ordenar,", "filtrar, totales"], "#f3f4f6", "#6b7280", NEGRO, 12)
    b += _box(440, 50, 240, 80, ["Excel escribe el código", "Sub FormatoInforme()", "… End Sub (VBA)"], AZUL_CL, AZUL, "#1e3a8a", 12)
    b += _arr(192, 90, 227, 90) + _arr(402, 90, 437, 90)
    b += _box(180, 170, 360, 56, ["▶ Ejecutar: botón, atajo o Programador > Macros"], VERDE_CL, VERDE, "#166534", 12)
    b += _arr(560, 132, 500, 168, GRIS, dash=True)
    b += _tx(350, 255, "Guardar como .xlsm: un .xlsx pierde las macros", 12, ROJO, True)
    return _svgfig("Grabar y ejecutar una macro", _svg(700, 270, b), "")


def xl_power_automate():
    b = _box(20, 60, 170, 80, ["⚡ Desencadenador", "llega un correo", "con un adjunto"], NARANJA_CL, NARANJA, "#9a3412", 12)
    b += _box(220, 60, 140, 80, ["Guardar el archivo", "en SharePoint"], AZUL_CL, AZUL, "#1e3a8a", 12)
    b += _box(390, 60, 140, 80, ["Ejecutar un", "Office Script", "que consolida"], AZUL_CL, AZUL, "#1e3a8a", 12)
    b += _box(560, 60, 130, 80, ["Avisar en Teams", "con el total"], VERDE_CL, VERDE, "#166534", 12)
    b += _arr(192, 100, 217, 100) + _arr(362, 100, 387, 100) + _arr(532, 100, 557, 100)
    b += _tx(355, 175, "Los conectores de Excel en Power Automate trabajan con TABLAS, no con rangos sueltos", 11, "#4b5563")
    return _svgfig("Un flujo de Power Automate con Excel", _svg(710, 190, b), "")


def xl_automatizar_orden():
    b = ""
    for k, (t, s, c, st) in enumerate([("1. Simplificar", "quitar pasos innecesarios", "#f3f4f6", "#6b7280"),
                                        ("2. Estandarizar", "tablas, Power Query", AZUL_CL, AZUL),
                                        ("3. Automatizar", "fórmulas → scripts → flujos", VERDE_CL, VERDE)]):
        x, y = 40 + k * 215, 170 - k * 60
        b += _box(x, y, 200, 70, [t, s], c, st, NEGRO, 13)
    b += _tx(350, 270, "Automatizar un proceso desordenado solo produce desorden más rápido", 12, ROJO, True)
    return _svgfig("El orden correcto para automatizar", _svg(700, 285, b), "")


# =============================================================================
# MÓDULO 15
# =============================================================================
def xl_tablero_layout():
    b = _rect(20, 10, 660, 330, "#fff", "#9ca3af", 1.5, 8)
    b += _rect(30, 20, 120, 310, "#f3f4f6", "#d1d5db", 1, 6) + _tx(90, 45, "Filtros", 12, NEGRO, True)
    for k in range(4):
        b += _rect(42, 60 + k * 36, 96, 26, "#fff", "#d1d5db", 1, 4)
    for k in range(4):
        b += _rect(165 + k * 128, 20, 118, 70, AZUL_CL, AZUL, 1.5, 6) + _tx(224 + k * 128, 48, "KPI", 12, "#1e3a8a", True) + _tx(224 + k * 128, 72, "valor y Δ%", 11, "#1e3a8a")
    b += _rect(165, 102, 320, 140, "#fff", "#d1d5db", 1, 6) + _tx(325, 125, "Tendencia (líneas)", 12, NEGRO, True)
    b += _rect(495, 102, 175, 140, "#fff", "#d1d5db", 1, 6) + _tx(582, 125, "Comparación (barras)", 12, NEGRO, True)
    b += _rect(165, 252, 505, 78, "#fff", "#d1d5db", 1, 6) + _tx(417, 275, "Detalle: tabla o top 10", 12, NEGRO, True)
    b += f'<path d="M180,40 L640,40 L190,180 L640,290" fill="none" stroke="{ROJO}" stroke-width="3" stroke-opacity="0.45" stroke-dasharray="8 6" marker-end="url(#ahr)"/>'
    return _svgfig("La estructura de lectura de un tablero", _svg(700, 350, b),
                   "La mirada recorre la pantalla en Z: los KPI arriba, la tendencia y la comparación en el centro, el detalle abajo y los filtros siempre en el mismo lado.")


def xl_kpi_tarjeta():
    b = _rect(200, 30, 300, 160, "#eff6ff", AZUL, 2, 12)
    b += _tx(350, 62, "Ventas de diciembre", 14, "#475569", True) + _tx(350, 108, "21,5 M", 38, "#1e3a8a", True)
    b += _tx(350, 140, "▲ 57,9% frente a noviembre", 13, VERDE, True) + _tx(350, 168, "Meta: 20,0 M · cumplida", 12, "#475569")
    for y, t in [(58, "qué se mide y cuándo"), (100, "valor actual")]:
        b += _tx(165, y + 4, t, 11, NEGRO, True, "end") + _arr(170, y, 196, y, GRIS)
    for y, t in [(136, "comparación"), (164, "referencia")]:
        b += _arr(530, y, 504, y, GRIS) + _tx(535, y + 4, t, 11, NEGRO, True, "start")
    return _svgfig("Anatomía de una tarjeta de KPI", _svg(700, 210, b), "Un número sin comparación no dice si es bueno o malo.")


def xl_proteccion():
    b = _rect(30, 20, 640, 220, "#fee2e2", ROJO, 2, 12) + _tx(350, 42, "Archivo cifrado con contraseña: impide abrirlo (seguridad real)", 12, "#991b1b", True)
    b += _rect(70, 55, 560, 170, NARANJA_CL, NARANJA, 2, 12) + _tx(350, 77, "Estructura del libro: impide agregar, borrar u ocultar hojas", 12, "#9a3412", True)
    b += _rect(110, 90, 480, 125, AMARILLO, "#ca8a04", 2, 12) + _tx(350, 112, "Hoja protegida: impide cambiar celdas bloqueadas", 12, "#854d0e", True)
    g, _ = _hoja(200, 125, [["Mes_sel", "12"], ["Ventas", "=SUMAR.SI…"]], [100, 150], hl={(0, 1): VERDE_CL})
    b += g + _tx(490, 160, "desbloqueada", 11, VERDE, True, "start") + _tx(490, 186, "bloqueada", 11, "#6b7280", True, "start")
    b += _tx(350, 265, "La protección de hoja y de estructura evita errores; no protege información confidencial", 12, "#4b5563")
    return _svgfig("Tres niveles de protección", _svg(700, 280, b), "")


# =============================================================================
# MÓDULO 16
# =============================================================================
def xl_python_excel():
    b = _rect(20, 40, 230, 160, "#fff", VERDE_XL, 2, 8) + _tx(135, 62, "Libro de Excel", 13, VERDE_XL, True)
    b += _rect(35, 75, 200, 26, "#fff", "#9ca3af") + _tx(45, 93, '=PY( df = xl("Ventas[#Todo]"…', 11, NEGRO, False, "start", True)
    b += _rect(35, 140, 200, 46, VERDE_CL, VERDE) + _tx(135, 160, "resultado: valores o", 11, "#166534", True) + _tx(135, 176, "[PY] DataFrame", 11, "#166534", True)
    b += _rect(330, 30, 340, 180, "#eff6ff", AZUL, 2, 12) + _tx(500, 55, "Nube de Microsoft (contenedor aislado)", 13, "#1e3a8a", True)
    for k, p in enumerate(["pandas", "NumPy", "matplotlib", "seaborn", "statsmodels", "scikit-learn"]):
        b += _rect(350 + (k % 3) * 105, 75 + (k // 3) * 40, 95, 30, "#fff", "#93c5fd", 1, 6) + _tx(397 + (k % 3) * 105, 95 + (k // 3) * 40, p, 11, "#1e3a8a", True)
    b += _tx(500, 175, "sin internet · sin acceso a sus archivos", 11, ROJO, True) + _tx(500, 193, "sin instalar paquetes nuevos", 11, ROJO, True)
    b += _arr(252, 88, 327, 88, AZUL) + _arr(327, 160, 252, 160, VERDE)
    return _svgfig("Cómo funciona Python en Excel", _svg(700, 225, b), "")


def xl_ia_verificar():
    b = _box(30, 70, 170, 70, ["IA propone", "fórmula, gráfico,", "clasificación"], "#ede9fe", MORADO, "#5b21b6", 12)
    b += _box(265, 70, 170, 70, ["Usted verifica", "caso a mano, control,", "suma que cuadre"], AMARILLO, "#ca8a04", "#854d0e", 12)
    b += _box(500, 30, 170, 60, ["✔ Coincide", "se usa"], VERDE_CL, VERDE, "#166534", 12)
    b += _box(500, 120, 170, 60, ["✘ No coincide", "se corrige o se descarta"], ROJO_CL, ROJO, "#991b1b", 12)
    b += _arr(202, 105, 262, 105) + _arr(437, 95, 497, 65, VERDE) + _arr(437, 115, 497, 148, ROJO)
    b += _tx(350, 215, "La IA es un asistente, no un auditor: lo que no se puede verificar no va a un informe", 12, NEGRO, True)
    return _svgfig("La regla para usar IA en Excel", _svg(700, 230, b), "")


def xl_auditoria_pasos():
    pasos = ["Entender", "Parámetros", "Valores a mano", "Consistencia", "Totales", "Recalcular"]
    b = ""
    for k, p in enumerate(pasos):
        x = 15 + k * 115
        b += _circ_num(x + 50, 50, k + 1) + _box(x, 80, 100, 50, [p], AZUL_CL if k < 5 else VERDE_CL, AZUL if k < 5 else VERDE, NEGRO, 11)
        if k < 5:
            b += _arr(x + 102, 105, x + 113, 105)
    b += _tx(350, 165, "Del modelo general al detalle, y al final una prueba independiente", 12, "#4b5563")
    return _svgfig("Seis pasos para auditar un modelo ajeno", _svg(700, 180, b), "")


def _circ_num(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="{AZUL}"/>' + _tx(x, y + 5, n, 13, "#fff", True)


def xl_impactos():
    from content.excel._datos import AUDITORIA
    ns = {}
    exec(AUDITORIA, ns)
    liq, lib = ns["liq"], ns["lib"]
    red, H = ns["redondear"], ns["HORAS_LIBRO"]
    e_ref, e_val, e_aux = ns["e_ref"], ns["e_val"], ns["e_aux"]
    imp = {"Suma sin las 3 últimas filas": lib["devengado"].iloc[ns["filas_total"]:].sum(),
           "Divisor de 240 horas": (liq["valor_extras"] - red(liq["salario"] / H * 1.25 * liq["horas_extra"])).sum(),
           "Devengado escrito a mano": liq.loc[e_val, "salario"] + liq.loc[e_val, "auxilio"] + float(red(liq.loc[e_val, "salario"] / H * 1.25 * liq.loc[e_val, "horas_extra"])) - ns["valor_tecleado"],
           "Auxilio fijo de 200.000": liq.loc[e_aux, "auxilio"] - 200_000,
           "Referencia corrida": float(red(liq.loc[e_ref, "salario"] / H * 1.25 * liq.loc[e_ref, "horas_extra"])) - lib.loc[e_ref, "valor_extras"]}
    fg = FigF("Impacto en el total (escala logarítmica)", "", (0, 5.6), (0.4, 5.6), w=620, h=280, hx=True, hy=True)
    for k, (t, v) in enumerate(sorted(imp.items(), key=lambda x: x[1]), start=1):
        L = math.log10(v / 1000)
        fg.rect(0, L, k - 0.35, k + 0.35, color=ROJO if k == 5 else NARANJA, op=0.85).txt(L, k, f"{t}: {_co(v)}", align="left", dx=6, bold=k == 5)
    return F("El informe de auditoría, ordenado por impacto", [("", fg,
             "Los cinco errores de la práctica 16.5 explican exactamente la diferencia de 15,1 millones. El más caro (el rango de la suma) es también el más fácil de ver; los más sutiles no se notan mirando resultados.")])


def xl_proyecto():
    b = _box(20, 80, 120, 70, ["Fuentes", "CSV, Excel,", "carpeta"], "#f3f4f6", "#6b7280", NEGRO, 11)
    b += _box(170, 80, 120, 70, ["Power Query", "limpieza", "repetible"], NARANJA_CL, NARANJA, "#9a3412", 11)
    b += _box(320, 80, 120, 70, ["Modelo", "tablas y", "relaciones"], AZUL_CL, AZUL, "#1e3a8a", 11)
    b += _box(470, 30, 110, 60, ["Cálculos", "LET · DAX"], AZUL_CL, AZUL, "#1e3a8a", 11)
    b += _box(470, 140, 110, 60, ["Controles", "en verde"], VERDE_CL, VERDE, "#166534", 11)
    b += _box(600, 80, 90, 70, ["Tablero", "protegido"], "#ede9fe", MORADO, "#5b21b6", 11)
    b += _arr(142, 115, 167, 115) + _arr(292, 115, 317, 115) + _arr(442, 105, 467, 65) + _arr(442, 125, 467, 165) + _arr(582, 60, 610, 85) + _arr(582, 170, 610, 145)
    b += _box(170, 230, 360, 40, ["Hoja Notas: definiciones, fuentes, supuestos, responsable"], AMARILLO, "#ca8a04", "#854d0e", 11)
    return _svgfig("La arquitectura del proyecto integrador", _svg(710, 285, b), "")


FIGURAS_XL = {k: v for k, v in dict(globals()).items()
              if k.startswith("xl_") and callable(v) and getattr(v, "__module__", "") == __name__}
FIGURAS.update(FIGURAS_XL)
