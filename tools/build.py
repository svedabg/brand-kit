"""Genera todo el kit de marca de Sveda: SVG, PNG, paleta y vista previa.

Uso (desde la raíz del repo):  python3 tools/build.py
Necesita: fontTools (pip install fonttools), hb-shape (harfbuzz) y rsvg-convert (librsvg).
"""
import json
import math
import os
import subprocess

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "tipografia", "MPLUSRounded1c-Bold.ttf")

# ---------- paleta A+B ----------
PALETA = [
    ("tinta", "Tinta", "#1F2B36", "Texto y fondos oscuros"),
    ("papel", "Papel", "#F4F1EA", "Fondo de web y documentos"),
    ("coral", "Coral", "#FF5A36", "Solo detalles: el guiño, focos y marcas pequeñas; icono del bot de avisos y favicon de las webs"),
    ("blanco", "Blanco", "#FFFFFF", "Logo sobre coral y sobre tinta"),
    ("melocoton", "Melocotón", "#FFC9B5", "Fondos suaves e ilustración"),
]
C = {k: h for k, _, h, _ in PALETA}

# Versiones de color: cuerpo, ojo, guiño, texto
VERSIONES = {
    "positivo": (C["tinta"], C["tinta"], C["coral"], C["tinta"]),   # sobre fondo claro
    "negativo": (C["papel"], C["papel"], C["coral"], C["papel"]),   # sobre tinta
    "blanco": (C["blanco"],) * 4,                                    # sobre coral o fotos
    "tinta": (C["tinta"],) * 4,                                      # una sola tinta
}


# ---------- símbolo: la С-bocadillo (viewBox 64x64) ----------
def _pt(cx, cy, r, a):
    t = math.radians(a)
    return cx + r * math.cos(t), cy - r * math.sin(t)


def simbolo(body, eye, wink):
    cx, cy, r, w, gap = 32, 30, 22, 9, 40
    x1, y1 = _pt(cx, cy, r, gap)
    x3, y3 = _pt(cx, cy, r, -gap)
    ro = r + w / 2 - 0.5
    a1 = _pt(cx, cy, ro - 2, 212)
    a2 = _pt(cx, cy, ro - 2, 248)
    tip = _pt(cx, cy, r + w / 2 + 9, 228)
    return (
        f'<path d="M{x1:.2f} {y1:.2f}A{r} {r} 0 1 0 {x3:.2f} {y3:.2f}" fill="none" stroke="{body}" '
        f'stroke-width="{w}" stroke-linecap="round"/>'
        f'<path d="M{a1[0]:.2f} {a1[1]:.2f}L{tip[0]:.2f} {tip[1]:.2f}L{a2[0]:.2f} {a2[1]:.2f}Z" '
        f'fill="{body}" stroke="{body}" stroke-width="2.5" stroke-linejoin="round"/>'
        f'<circle cx="28" cy="27" r="3.8" fill="{eye}"/>'
        f'<path d="M35 28q4.5-4.5 9 0" fill="none" stroke="{wink}" stroke-width="4" stroke-linecap="round"/>'
    )


# Caja real del símbolo dentro de 0..64 (con trazo y cola)
SYM_BOX = (4.5, 3.5, 58.5, 63.0)  # x0, y0, x1, y1


# ---------- nombre en vectores (M PLUS Rounded 1c Bold) ----------
_font = TTFont(FONT)
_gs = _font.getGlyphSet()
UPM = _font["head"].unitsPerEm
CAP = getattr(_font["OS/2"], "sCapHeight", 0) or _font["glyf"]["H"].yMax  # versiones antiguas de OS/2 no la traen


def nombre(texto, cap_px):
    """Devuelve (path_d, ancho) del texto con la altura de mayúscula cap_px; línea base en y=0."""
    out = subprocess.run(
        ["hb-shape", FONT, texto, "--output-format=json", "--no-glyph-names"],
        capture_output=True, text=True, check=True,
    ).stdout
    glyphs = json.loads(out)
    order = _font.getGlyphOrder()
    s = cap_px / CAP
    pen = SVGPathPen(_gs)
    x = 0
    for g in glyphs:
        name = order[g["g"]]
        tp = TransformPen(pen, (s, 0, 0, -s, (x + g["dx"]) * s, -g["dy"] * s))
        _gs[name].draw(tp)
        x += g["ax"]
    return pen.getCommands(), x * s


# ---------- composición ----------
def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}">{rect}{body}</svg>\n'


def lockup_h(texto, version, pad=8):
    body, eye, wink, txt = VERSIONES[version]
    x0, y0, x1, y1 = SYM_BOX
    d, tw = nombre(texto, 30)
    gap = 12
    base = 44  # línea base del nombre, alineada con el bocadillo
    w = (x1 - x0) + gap + tw + 2 * pad
    h = (y1 - y0) + 2 * pad
    g = (
        f'<g transform="translate({pad - x0:.2f} {pad - y0:.2f})">{simbolo(body, eye, wink)}'
        f'<path transform="translate({x1 + gap:.2f} {base})" d="{d}" fill="{txt}"/></g>'
    )
    return svg(w, h, g)


def lockup_v(texto, version, pad=8):
    body, eye, wink, txt = VERSIONES[version]
    x0, y0, x1, y1 = SYM_BOX
    d, tw = nombre(texto, 22)
    sw = x1 - x0
    w = max(sw, tw) + 2 * pad
    h = (y1 - y0) + 10 + 22 + 2 * pad
    g = (
        f'<g transform="translate({pad + (w - 2 * pad - sw) / 2 - x0:.2f} {pad - y0:.2f})">{simbolo(body, eye, wink)}</g>'
        f'<path transform="translate({pad + (w - 2 * pad - tw) / 2:.2f} {pad + (y1 - y0) + 10 + 22})" d="{d}" fill="{txt}"/>'
    )
    return svg(w, h, g)


def solo_simbolo(version, pad=2):
    body, eye, wink, _ = VERSIONES[version]
    x0, y0, x1, y1 = SYM_BOX
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    return svg(w, h, f'<g transform="translate({pad - x0} {pad - y0})">{simbolo(body, eye, wink)}</g>')


def icono_app(fondo="coral", forma="cuadrado"):
    bg = C[fondo]
    ver = "blanco" if fondo == "coral" else ("negativo" if fondo == "tinta" else "positivo")
    body, eye, wink, _ = VERSIONES[ver]
    clip = '<rect width="1024" height="1024" rx="230"/>' if forma == "cuadrado" else '<circle cx="512" cy="512" r="512"/>'
    shape = clip.replace("/>", f' fill="{bg}"/>')
    # símbolo a ~62 % del lado, centrado ópticamente
    s = 1024 * 0.62 / (SYM_BOX[3] - SYM_BOX[1])
    cxs = (SYM_BOX[0] + SYM_BOX[2]) / 2
    cys = (SYM_BOX[1] + SYM_BOX[3]) / 2
    g = f'<g transform="translate({512 - cxs * s:.1f} {512 - cys * s + 10:.1f}) scale({s:.4f})">{simbolo(body, eye, wink)}</g>'
    return svg(1024, 1024, shape + g)


def favicon_cuadrado(fondo):
    """Favicon de pestaña: cuadrado de 64 con poco margen; el símbolo ocupa ~88 % del alto para leerse a 16 px."""
    bg = C[fondo]
    ver = "blanco" if fondo == "coral" else "negativo"
    body, eye, wink, _ = VERSIONES[ver]
    s = 64 * 0.88 / (SYM_BOX[3] - SYM_BOX[1])
    cxs = (SYM_BOX[0] + SYM_BOX[2]) / 2
    cys = (SYM_BOX[1] + SYM_BOX[3]) / 2
    g = f'<g transform="translate({32 - cxs * s:.2f} {32 - cys * s:.2f}) scale({s:.4f})">{simbolo(body, eye, wink)}</g>'
    return svg(64, 64, f'<rect width="64" height="64" rx="12" fill="{bg}"/>' + g)


def escribir(rel, contenido):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(contenido)
    return p


def png(svg_path, png_rel, width=None, height=None):
    p = os.path.join(ROOT, png_rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    args = ["rsvg-convert", svg_path, "-o", p]
    if width:
        args += ["-w", str(width)]
    if height:
        args += ["-h", str(height)]
    subprocess.run(args, check=True)


NOMBRES = {"latin": "Sveda", "cirilico": "Сведа", "griego": "Σβέντα"}


def main():
    for ver in VERSIONES:
        p = escribir(f"logo/svg/simbolo-{ver}.svg", solo_simbolo(ver))
        for size in (64, 256, 1024):
            png(p, f"logo/png/simbolo-{ver}-{size}.png", width=size)
        for alf, txt in NOMBRES.items():
            p = escribir(f"logo/svg/sveda-{alf}-horizontal-{ver}.svg", lockup_h(txt, ver))
            png(p, f"logo/png/sveda-{alf}-horizontal-{ver}.png", width=1200)
        p = escribir(f"logo/svg/sveda-latin-vertical-{ver}.svg", lockup_v("Sveda", ver))
        png(p, f"logo/png/sveda-latin-vertical-{ver}.png", height=800)

    for fondo in ("tinta", "blanco", "papel", "coral"):
        p = escribir(f"icono/app-{fondo}.svg", icono_app(fondo, "cuadrado"))
        for size in (1024, 512, 180):
            png(p, f"icono/png/app-{fondo}-{size}.png", width=size)
        p = escribir(f"icono/avatar-{fondo}.svg", icono_app(fondo, "circulo"))
        png(p, f"icono/png/avatar-{fondo}-512.png", width=512)
    fav = escribir("icono/favicon.svg", solo_simbolo("positivo"))
    for size in (16, 32, 48):
        png(fav, f"icono/png/favicon-{size}.png", width=size)
    for fondo in ("tinta", "coral"):
        p = escribir(f"icono/favicon-{fondo}.svg", favicon_cuadrado(fondo))
        for size in (16, 32, 48):
            png(p, f"icono/png/favicon-{fondo}-{size}.png", width=size)

    # paleta
    def rgb(h):
        return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

    def cmyk(h):
        r, g, b = (v / 255 for v in rgb(h))
        k = 1 - max(r, g, b)
        if k == 1:
            return (0, 0, 0, 100)
        return tuple(round(100 * v) for v in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))

    datos = [
        {"id": k, "nombre": n, "hex": h, "rgb": rgb(h), "cmyk_aprox": cmyk(h), "uso": u}
        for k, n, h, u in PALETA
    ]
    escribir("color/paleta.json", json.dumps(datos, ensure_ascii=False, indent=2) + "\n")
    css = ":root {\n" + "".join(f"  --sveda-{d['id']}: {d['hex']};\n" for d in datos) + "}\n"
    escribir("color/paleta.css", css)
    filas = "".join(
        f"| {d['nombre']} | `{d['hex']}` | {', '.join(map(str, d['rgb']))} | {', '.join(map(str, d['cmyk_aprox']))} | {d['uso']} |\n"
        for d in datos
    )
    escribir("color/README.md", "# Paleta de Sveda\n\n| Color | HEX | RGB | CMYK (aprox.) | Uso |\n|---|---|---|---|---|\n" + filas +
             "\nEl CMYK es una conversión directa de pantalla: pide una prueba de color a la imprenta antes de imprimir.\n")

    # vista previa del kit
    W, H = 1600, 900
    parts = [f'<rect width="{W}" height="{H}" fill="{C["papel"]}"/>']
    d, tw = nombre("Sveda", 90)
    s = 3.2
    parts.append(f'<g transform="translate(110 120) scale({s})">{simbolo(C["tinta"], C["tinta"], C["coral"])}</g>')
    parts.append(f'<path transform="translate({110 + 62 * s} {120 + 44 * s})" d="{d}" fill="{C["tinta"]}"/>')
    tiles = [("tinta", "negativo"), ("blanco", "positivo"), ("coral", "blanco")]
    for i, (bg, ver) in enumerate(tiles):
        x = 110 + i * 250
        b, e, w_, _ = VERSIONES[ver]
        parts.append(f'<rect x="{x}" y="440" width="210" height="210" rx="48" fill="{C[bg]}" stroke="#E4DED3"/>')
        parts.append(f'<g transform="translate({x + 22} {440 + 14}) scale(2.7)">{simbolo(b, e, w_)}</g>')
    for i, (k, n, h, _) in enumerate(PALETA):
        x = 900 + (i % 3) * 210
        y = 440 + (i // 3) * 160
        parts.append(f'<rect x="{x}" y="{y}" width="180" height="96" rx="18" fill="{h}" stroke="#E4DED3"/>')
        dn, _ = nombre(n, 20)
        parts.append(f'<path transform="translate({x} {y + 126})" d="{dn}" fill="{C["tinta"]}"/>')
    for j, alf in enumerate(("cirilico", "griego")):
        dd, _ = nombre(NOMBRES[alf], 44)
        parts.append(f'<g transform="translate({900 + j * 300} 170) scale(1.2)">{simbolo(C["tinta"], C["tinta"], C["coral"])}</g>')
        parts.append(f'<path transform="translate({900 + j * 300 + 80} 225)" d="{dd}" fill="{C["tinta"]}"/>')
    p = escribir("vista-previa.svg", svg(W, H, "".join(parts)))
    png(p, "vista-previa.png", width=W)
    print("listo")


if __name__ == "__main__":
    main()
