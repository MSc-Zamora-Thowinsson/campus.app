"""Genera las portadas de los cursos (images/cursos/<course_id>.png).

Cada portada es una ilustración original con un motivo del tema del curso, dibujada con matplotlib.
Uso: python tools/portadas.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Wedge

OUT = Path(__file__).resolve().parent.parent / "images" / "cursos"
W, H = 9, 6          # pulgadas → 900 × 600 px a 100 dpi
plt.rcParams["font.family"] = "DejaVu Sans"


def lienzo(c1, c2, etiqueta):
    fig = plt.figure(figsize=(W, H), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 6)
    ax.axis("off")
    cmap = LinearSegmentedColormap.from_list("g", [c1, c2])
    grad = np.linspace(0, 1, 256).reshape(1, -1)
    grad = (grad + np.linspace(0, 0.6, 256).reshape(-1, 1)) / 1.6
    ax.imshow(grad, extent=[0, 9, 0, 6], cmap=cmap, aspect="auto", zorder=0, origin="lower")
    # textura: puntos tenues
    rng = np.random.default_rng(len(etiqueta))
    ax.scatter(rng.uniform(0, 9, 70), rng.uniform(0, 6, 70), s=rng.uniform(2, 18, 70), color="white", alpha=0.08, zorder=1)
    ax.add_patch(FancyBboxPatch((0.35, 5.2), 0.22 * len(etiqueta) * 0.55 + 0.5, 0.5, boxstyle="round,pad=0.02,rounding_size=0.25",
                                fc=(1, 1, 1, 0.18), ec=(1, 1, 1, 0.5), lw=1.2, zorder=5))
    ax.text(0.6, 5.45, etiqueta.upper(), color="white", fontsize=13, fontweight="bold", va="center", zorder=6)
    return fig, ax


def guardar(fig, nombre):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{nombre}.png", dpi=100)
    plt.close(fig)


B = dict(color="white", zorder=4)


def estadistica():
    fig, ax = lienzo("#0f766e", "#14b8a6", "Estadística")
    x = np.linspace(1, 8, 300)
    y = 0.9 + 3.6 * np.exp(-0.5 * ((x - 4.5) / 1.0) ** 2)
    rng = np.random.default_rng(1)
    datos = rng.normal(4.5, 1.0, 600)
    h, e = np.histogram(datos, bins=np.arange(1.25, 7.9, 0.5))
    h = 0.9 + 3.6 * h / h.max() * 0.97
    for k in range(len(h)):
        ax.add_patch(Rectangle((e[k] + 0.04, 0.9), 0.42, h[k] - 0.9, fc=(1, 1, 1, 0.25), ec="none", zorder=2))
    ax.plot(x, y, lw=5, **B)
    m = (x < 2.55) | (x > 6.45)
    ax.fill_between(x, 0.9, y, where=x < 2.55, color="#fde68a", alpha=0.9, zorder=3)
    ax.fill_between(x, 0.9, y, where=x > 6.45, color="#fde68a", alpha=0.9, zorder=3)
    ax.plot([1, 8], [0.9, 0.9], lw=3, **B)
    ax.plot([4.5, 4.5], [0.9, 4.5], lw=2, ls="--", **B)
    ax.text(4.5, 0.45, "μ", fontsize=26, ha="center", **B)
    ax.text(7.2, 1.6, "α/2", fontsize=18, color="#fde68a", zorder=4)
    guardar(fig, "stat_001")


def economia():
    fig, ax = lienzo("#15803d", "#4ade80", "Economía")
    ax.plot([1.5, 1.5], [0.8, 4.9], lw=4, **B)
    ax.plot([1.5, 7.8], [0.8, 0.8], lw=4, **B)
    q = np.linspace(2, 7.5, 50)
    ax.plot(q, 4.6 - 0.6 * (q - 2), lw=6, color="#fef08a", zorder=4)
    ax.plot(q, 1.3 + 0.55 * (q - 2), lw=6, **B)
    qe = 2 + (4.6 - 1.3) / 1.15
    pe = 1.3 + 0.55 * (qe - 2)
    ax.plot([1.5, qe], [pe, pe], lw=2, ls="--", **B)
    ax.plot([qe, qe], [0.8, pe], lw=2, ls="--", **B)
    ax.add_patch(Circle((qe, pe), 0.16, fc="#166534", ec="white", lw=3, zorder=5))
    ax.text(7.65, 4.6 - 0.6 * 5.5 + 0.15, "D", fontsize=24, color="#fef08a", fontweight="bold")
    ax.text(7.6, 1.3 + 0.55 * 5.5 + 0.1, "S", fontsize=24, color="white", fontweight="bold")
    ax.text(1.1, pe, "P*", fontsize=18, ha="center", va="center", **B)
    ax.text(qe, 0.35, "Q*", fontsize=18, ha="center", **B)
    guardar(fig, "econ_001")


def econometria():
    fig, ax = lienzo("#1d4ed8", "#38bdf8", "Econometría")
    rng = np.random.default_rng(7)
    x = rng.uniform(1.4, 7.8, 45)
    y = 0.9 + 0.48 * x + rng.normal(0, 0.45, 45)
    b, a = np.polyfit(x, y, 1)
    for xi, yi in zip(x[:14], y[:14]):
        ax.plot([xi, xi], [yi, a + b * xi], color="#fde68a", lw=1.6, alpha=0.9, zorder=3)
    ax.scatter(x, y, s=80, color="white", edgecolor="#1e3a8a", lw=1.2, zorder=4)
    xx = np.array([1.1, 8.1])
    ax.plot(xx, a + b * xx, lw=5, color="#fde68a", zorder=5)
    ax.text(5.2, 1.0, "ŷ = β₀ + β₁x", fontsize=26, **B)
    guardar(fig, "ecom_001")


def bioestadistica():
    fig, ax = lienzo("#0f766e", "#5eead4", "Bioestadística")
    t = [0.8, 1.6, 2.3, 3.1, 3.7, 4.6, 5.4, 6.3, 7.2, 8.2]
    s = [4.6, 4.2, 3.9, 3.4, 3.1, 2.7, 2.4, 2.2, 1.9, 1.9]
    xs, ys = [0.8], [4.6]
    for k in range(1, len(t)):
        xs += [t[k], t[k]]
        ys += [s[k - 1], s[k]]
    ax.plot(xs, ys, lw=5, **B)
    s2 = [4.6, 4.0, 3.5, 2.8, 2.3, 1.9, 1.6, 1.4, 1.2, 1.2]
    xs2, ys2 = [0.8], [4.6]
    for k in range(1, len(t)):
        xs2 += [t[k], t[k]]
        ys2 += [s2[k - 1], s2[k]]
    ax.plot(xs2, ys2, lw=5, color="#fde68a", zorder=4)
    # electrocardiograma
    x = np.linspace(0.6, 8.4, 600)
    pulso = np.zeros_like(x)
    for c in np.arange(1.2, 8.4, 1.6):
        pulso += 0.9 * np.exp(-((x - c) / 0.05) ** 2) - 0.35 * np.exp(-((x - c - 0.12) / 0.06) ** 2) + 0.15 * np.exp(-((x - c + 0.35) / 0.12) ** 2)
    ax.plot(x, 0.75 + pulso, lw=2.5, color="white", alpha=0.8, zorder=3)
    ax.add_patch(Rectangle((7.55, 3.95), 0.18, 0.7, fc="white", zorder=5))
    ax.add_patch(Rectangle((7.29, 4.21), 0.7, 0.18, fc="white", zorder=5))
    guardar(fig, "bio_001")


def analisis():
    fig, ax = lienzo("#1e293b", "#475569", "Análisis de Datos")
    # tabla
    for i in range(6):
        for j in range(4):
            fc = (1, 1, 1, 0.3) if i == 0 else (1, 1, 1, 0.1 if (i + j) % 2 else 0.16)
            ax.add_patch(Rectangle((0.7 + j * 0.85, 0.9 + (5 - i) * 0.62), 0.82, 0.58, fc=fc, ec=(1, 1, 1, 0.35), zorder=2))
    # barras
    vals = [1.4, 2.3, 1.9, 3.3, 2.7]
    for k, v in enumerate(vals):
        ax.add_patch(Rectangle((4.9 + k * 0.62, 0.9), 0.48, v, fc="#38bdf8" if k == 3 else (1, 1, 1, 0.85), zorder=3))
    ax.plot([4.7, 8.2], [0.9, 0.9], lw=3, **B)
    # lupa
    ax.add_patch(Circle((3.0, 3.1), 0.95, fc=(0.22, 0.74, 0.97, 0.25), ec="white", lw=6, zorder=6))
    ax.plot([3.68, 4.4], [2.42, 1.7], lw=10, color="white", solid_capstyle="round", zorder=6)
    ax.plot([2.4, 2.75, 3.1, 3.5], [2.8, 3.2, 3.0, 3.55], lw=3, color="#fde68a", zorder=7)
    guardar(fig, "ds_001")


def ia():
    fig, ax = lienzo("#b91c1c", "#f97316", "Inteligencia Artificial")
    capas = [3, 5, 5, 2]
    xs = [1.5, 3.4, 5.3, 7.2]
    pos = []
    for x, n in zip(xs, capas):
        ys = np.linspace(3.0 - 0.8 * (n - 1) / 2 * 1.2, 3.0 + 0.8 * (n - 1) / 2 * 1.2, n) - 0.3
        pos.append([(x, y) for y in ys])
    rng = np.random.default_rng(3)
    for a, b in zip(pos[:-1], pos[1:]):
        for p in a:
            for q in b:
                ax.plot([p[0], q[0]], [p[1], q[1]], color="white", lw=rng.uniform(0.6, 2.8), alpha=rng.uniform(0.25, 0.7), zorder=2)
    for k, capa in enumerate(pos):
        for p in capa:
            ax.add_patch(Circle(p, 0.28, fc="#fde68a" if k in (0, 3) else "white", ec="#7f1d1d", lw=2, zorder=4))
    guardar(fig, "ai_001")


def marketing():
    fig, ax = lienzo("#c2410c", "#fbbf24", "Marketing Digital")
    niveles = [("Alcance", 4.6), ("Interés", 3.6), ("Consideración", 2.7), ("Conversión", 1.8)]
    for k, (t, w) in enumerate(niveles):
        y = 4.3 - k * 0.95
        w2 = niveles[k + 1][1] if k < 3 else 1.2
        ax.add_patch(Polygon([(3.2 - w / 2, y + 0.4), (3.2 + w / 2, y + 0.4), (3.2 + w2 / 2, y - 0.45), (3.2 - w2 / 2, y - 0.45)],
                             closed=True, fc=(1, 1, 1, 0.9 - 0.15 * k), ec="#9a3412", lw=2, zorder=3))
        ax.text(3.2, y - 0.02, t, fontsize=15, ha="center", va="center", color="#7c2d12", fontweight="bold", zorder=4)
    # ícono de clic / dispositivo
    ax.add_patch(FancyBboxPatch((6.1, 1.0), 2.0, 3.6, boxstyle="round,pad=0.02,rounding_size=0.25", fc=(1, 1, 1, 0.2), ec="white", lw=4, zorder=3))
    for k, h in enumerate([0.8, 1.4, 1.1, 2.0]):
        ax.add_patch(Rectangle((6.4 + k * 0.4, 1.5), 0.28, h, fc="white", zorder=4))
    ax.add_patch(Circle((7.1, 4.1), 0.22, fc="#fde68a", ec="white", lw=2, zorder=4))
    ax.plot([6.45, 7.75], [3.7, 3.7], lw=3, color="white", zorder=4)
    guardar(fig, "mkt_001")


def investigacion():
    fig, ax = lienzo("#a16207", "#facc15", "Investigación de Mercados")
    # encuesta tipo Likert
    ax.add_patch(FancyBboxPatch((0.7, 0.8), 3.6, 4.0, boxstyle="round,pad=0.02,rounding_size=0.2", fc="white", ec="none", alpha=0.92, zorder=2))
    for k in range(4):
        y = 4.1 - k * 0.9
        ax.plot([1.0, 3.9], [y + 0.25, y + 0.25], lw=3, color="#a16207", alpha=0.5, zorder=3)
        for j in range(5):
            sel = j == [3, 4, 2, 3][k]
            ax.add_patch(Circle((1.2 + j * 0.62, y - 0.15), 0.16, fc="#ca8a04" if sel else "white", ec="#a16207", lw=2, zorder=3))
    # personas / segmentos
    colores = ["white", "#fef9c3", "white", "#fde68a", "white"]
    for k, (x, y, r) in enumerate([(5.6, 3.6, 0.32), (6.6, 4.0, 0.32), (7.6, 3.5, 0.32), (6.1, 2.2, 0.32), (7.2, 2.1, 0.32)]):
        ax.add_patch(Circle((x, y + 0.25), r * 0.6, fc=colores[k], zorder=4))
        ax.add_patch(Wedge((x, y - 0.35), r * 1.15, 0, 180, fc=colores[k], zorder=4))
    ax.add_patch(Circle((6.6, 3.0), 1.75, fc="none", ec="white", lw=3, ls="--", zorder=3))
    guardar(fig, "im_001")


def excel():
    fig, ax = lienzo("#14532d", "#22c55e", "Excel")
    ax.add_patch(Rectangle((0.7, 4.35), 7.6, 0.5, fc="white", ec="none", zorder=3))
    ax.text(0.9, 4.6, "fx", fontsize=16, color="#166534", fontstyle="italic", va="center", zorder=4)
    ax.text(1.4, 4.6, "=BUSCARX(D2;Productos!A:A;Productos!C:C)", fontsize=15, color="#14532d", family="DejaVu Sans Mono", va="center", zorder=4)
    letras = "ABCDE"
    for j in range(5):
        ax.add_patch(Rectangle((1.2 + j * 1.42, 3.75), 1.42, 0.45, fc=(1, 1, 1, 0.35), ec="white", lw=1, zorder=3))
        ax.text(1.2 + j * 1.42 + 0.71, 3.97, letras[j], ha="center", va="center", fontsize=13, color="white", fontweight="bold", zorder=4)
    rng = np.random.default_rng(9)
    for i in range(6):
        ax.add_patch(Rectangle((0.7, 3.3 - i * 0.45), 0.5, 0.45, fc=(1, 1, 1, 0.35), ec="white", lw=1, zorder=3))
        ax.text(0.95, 3.52 - i * 0.45, str(i + 1), ha="center", va="center", fontsize=12, color="white", fontweight="bold", zorder=4)
        for j in range(5):
            sel = (i, j) == (2, 4)
            ax.add_patch(Rectangle((1.2 + j * 1.42, 3.3 - i * 0.45), 1.42, 0.45, fc="#fde68a" if sel else (1, 1, 1, 0.12),
                                   ec="#14532d" if sel else (1, 1, 1, 0.5), lw=3 if sel else 1, zorder=3 + sel))
            if j == 0:
                ax.text(1.3, 3.52 - i * 0.45, ["Café", "Té", "Aseo", "Snacks", "Lácteos", "Bebidas"][i], va="center", fontsize=11, color="white", zorder=5)
            if j in (2, 3, 4):
                ax.text(1.2 + j * 1.42 + 1.32, 3.52 - i * 0.45, f"{rng.integers(10, 99)}.{rng.integers(100, 999)}", ha="right", va="center",
                        fontsize=11, color="#14532d" if sel else "white", zorder=5)
    guardar(fig, "excel_001")


def visualizacion():
    fig, ax = lienzo("#9f1239", "#f43f5e", "Visualización de Datos")
    # tarjeta 1: líneas
    for (x0, y0) in [(0.6, 2.75), (4.75, 2.75), (0.6, 0.45), (4.75, 0.45)]:
        ax.add_patch(FancyBboxPatch((x0, y0), 3.65, 2.1, boxstyle="round,pad=0.02,rounding_size=0.18", fc=(1, 1, 1, 0.16), ec=(1, 1, 1, 0.6), lw=1.5, zorder=2))
    x = np.linspace(0.9, 4.0, 12)
    ax.plot(x, 3.2 + 0.6 * np.sin(x * 1.3) + 0.18 * (x - 0.9), lw=4, **B)
    ax.plot(x, 3.1 + 0.3 * np.cos(x * 1.1) + 0.25 * (x - 0.9), lw=4, color="#fde68a", zorder=4)
    # dona
    for a, b, c in [(0, 160, "white"), (160, 260, "#fde68a"), (260, 360, (1, 1, 1, 0.45))]:
        ax.add_patch(Wedge((6.55, 3.8), 0.85, a, b, width=0.35, fc=c, zorder=4))
    # mapa de calor
    rng = np.random.default_rng(4)
    for i in range(4):
        for j in range(7):
            ax.add_patch(Rectangle((0.9 + j * 0.44, 0.7 + i * 0.4), 0.4, 0.36, fc=(1, 1, 1, rng.uniform(0.15, 0.95)), zorder=4))
    # dispersión
    px = rng.uniform(5.1, 8.0, 26)
    ax.scatter(px, 0.8 + 0.42 * (px - 5.1) + rng.normal(0, 0.18, 26), s=rng.uniform(30, 160, 26), color="white", alpha=0.85, zorder=4)
    guardar(fig, "viz_001")


def generica():
    """Portada para los cursos creados desde el panel que no traen imagen propia."""
    fig, ax = lienzo("#1e3a8a", "#6366f1", "Nuevo curso")
    # libro abierto
    ax.add_patch(Polygon([(2.2, 1.2), (4.5, 1.6), (4.5, 4.6), (2.2, 4.2)], closed=True, fc="white", ec="none", zorder=3))
    ax.add_patch(Polygon([(6.8, 1.2), (4.5, 1.6), (4.5, 4.6), (6.8, 4.2)], closed=True, fc="#e0e7ff", ec="none", zorder=3))
    for k in range(5):
        y = 3.7 - k * 0.45
        ax.plot([2.55, 4.2], [y, y + 0.17], color="#6366f1", lw=3, alpha=0.6, zorder=4)
        ax.plot([4.8, 6.45], [y + 0.17, y], color="#6366f1", lw=3, alpha=0.6, zorder=4)
    ax.add_patch(Circle((7.4, 4.6), 0.45, fc="#fde68a", ec="white", lw=3, zorder=5))
    ax.text(7.4, 4.58, "+", fontsize=30, ha="center", va="center", color="#1e3a8a", fontweight="bold", zorder=6)
    guardar(fig, "_nuevo")


if __name__ == "__main__":
    for f in (generica, estadistica, economia, econometria, bioestadistica, analisis, ia, marketing, investigacion, excel, visualizacion):
        f()
    print("Portadas en", OUT)
