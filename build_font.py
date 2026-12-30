"""Build a TrueType font from the pen strokes in symbols.json.

Run with the project's environment: .venv/bin/python build_font.py

Each symbol gets a Private Use Area code point, saved back into symbols.json as
"code" the first time, so it never changes when symbols are added or removed.
"""

import json
import math
from pathlib import Path

import click
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables._g_l_y_f import flagOverlapSimple

from import_svg import parse_path, shift_left

HERE = Path(__file__).parent
FAMILY = "Shorthand"
FIRST_CODE = 0xE000
SCALE = 1.4  # grid units to font units (1000 per em)
BASELINE = 700
MARGIN = 60
ASCENT, DESCENT = 850, -350


def strokes(d):
    """Flatten path data into a list of polylines (one per pen stroke)."""
    out, line = [], []
    for command, points in shift_left(parse_path(d), MARGIN)[0]:
        if command == "M":
            line = [points[0]]
            out.append(line)
        elif command == "L":
            line.append(points[0])
        elif command == "C":
            p0, (p1, p2, p3) = line[-1], points
            for step in range(1, 17):
                t = step / 16
                u = 1 - t
                line.append(tuple(
                    u**3 * p0[i] + 3 * u * u * t * p1[i] + 3 * u * t * t * p2[i] + t**3 * p3[i]
                    for i in (0, 1)
                ))
        elif command == "Z":
            line.append(line[0])
        else:
            raise click.ClickException(f"unsupported path command {command}")
    return out


def polygon(pen, points):
    """Add one contour, always wound clockwise so overlapping pieces merge."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1]))
    if area > 0:
        points = points[::-1]
    pen.moveTo((round(points[0][0]), round(points[0][1])))
    for x, y in points[1:]:
        pen.lineTo((round(x), round(y)))
    pen.closePath()


def thin(points, step=16):
    """Drop points closer together than STEP: their tiny segments leave hairlines."""
    kept = points[:1]
    for point in points[1:-1]:
        if math.dist(point, kept[-1]) >= step and math.dist(point, points[-1]) >= step:
            kept.append(point)
    return kept + points[1:][-1:]


def draw_glyph(d, weight):
    """Outline a path as round-ended pen strokes of the given weight."""
    pen = TTGlyphPen(None)
    radius = weight / 2
    for line in strokes(d):
        pts = thin([(round(x * SCALE), round((BASELINE - y) * SCALE)) for x, y in line])
        for x, y in pts:
            polygon(pen, [
                (x + radius * math.cos(k * math.pi / 8), y + radius * math.sin(k * math.pi / 8))
                for k in range(16)
            ])
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            length = math.hypot(x1 - x0, y1 - y0)
            if length < 0.5:
                continue
            nx, ny = -(y1 - y0) / length * radius, (x1 - x0) / length * radius
            polygon(pen, [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])
    glyph = pen.glyph()
    glyph.flags[0] |= flagOverlapSimple
    return glyph


def assign_codes(items):
    """Give every symbol without one the next free code point."""
    used = [int(s["code"], 16) for s in items if "code" in s]
    code = max(used, default=FIRST_CODE - 1) + 1
    for item in items:
        if "code" not in item:
            item["code"] = f"{code:04X}"
            code += 1


@click.command()
@click.argument("symbols", default=str(HERE / "symbols.json"), type=click.Path(exists=True))
@click.option("--output", "-o", default=str(HERE / "Shorthand.ttf"), type=click.Path())
@click.option("--weight", default=55, show_default=True, help="Pen thickness in font units.")
def main(symbols, output, weight):
    """Build a font from SYMBOLS."""
    data = json.loads(Path(symbols).read_text())
    items = data["symbols"]
    assign_codes(items)
    Path(symbols).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")

    empty = TTGlyphPen(None).glyph()
    glyphs = {".notdef": empty, "space": empty}
    advances = {".notdef": 500, "space": 350}
    cmap = {0x20: "space"}
    for item in items:
        name = f"uni{item['code']}"
        glyphs[name] = draw_glyph(item["path"], weight)
        ink = shift_left(parse_path(item["path"]), 0)[1]
        advances[name] = round((ink + 2 * MARGIN) * SCALE)
        cmap[int(item["code"], 16)] = name

    builder = FontBuilder(1000, isTTF=True)
    builder.setupGlyphOrder(list(glyphs))
    builder.setupCharacterMap(cmap)
    builder.setupGlyf(glyphs)
    table = builder.font["glyf"]
    metrics = {}
    for name in glyphs:
        table[name].recalcBounds(table)
        metrics[name] = (advances[name], getattr(table[name], "xMin", 0))
    builder.setupHorizontalMetrics(metrics)
    builder.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT)
    builder.setupNameTable({"familyName": FAMILY, "styleName": "Regular"})
    builder.setupOS2(
        sTypoAscender=ASCENT, sTypoDescender=DESCENT, usWinAscent=ASCENT, usWinDescent=-DESCENT
    )
    builder.setupPost()
    builder.save(output)
    click.echo(f"{len(items)} symbols -> {output}")


if __name__ == "__main__":
    main()
