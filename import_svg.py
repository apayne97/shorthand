"""Copy shapes edited in an SVG copy of the preview sheet back into symbols.json.

Each path is assigned to the sheet cell it sits in, so shapes can be redrawn,
added or deleted. Horizontal placement is ignored (symbols are re-centred);
height relative to the baseline is kept. A cell with no paths is left alone.
"""

import json
import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

import click

from preview import CELL_H, CELL_W, COLUMNS, label

HERE = Path(__file__).parent
SCALE = 0.22
MARGIN = 60
ARGS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "Z": 0}


def parse_path(d):
    """Return path data as a list of (absolute command, [(x, y), ...])."""
    tokens = re.findall(r"[A-Za-z]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?", d)
    out, i, command = [], 0, None
    x = y = start_x = start_y = 0.0
    while i < len(tokens):
        if tokens[i].isalpha():
            command = tokens[i]
            i += 1
        upper = command.upper()
        if upper not in ARGS:
            raise click.ClickException(f"unsupported path command {command!r} (arc?)")
        if upper == "Z":
            out.append(("Z", []))
            x, y = start_x, start_y
            continue
        values = [float(v) for v in tokens[i : i + ARGS[upper]]]
        i += ARGS[upper]
        dx, dy = (x, y) if command.islower() else (0.0, 0.0)
        if upper == "H":
            upper, points = "L", [(values[0] + dx, y)]
        elif upper == "V":
            upper, points = "L", [(x, values[0] + dy)]
        else:
            points = [(a + dx, b + dy) for a, b in zip(values[::2], values[1::2])]
        out.append((upper, points))
        x, y = points[-1]
        if upper == "M":
            start_x, start_y = x, y
            command = "l" if command.islower() else "L"
    return out


def parse_transform(text):
    """Return (scale_x, scale_y, translate_x, translate_y)."""
    sx, sy, tx, ty = 1.0, 1.0, 0.0, 0.0
    for name, body in re.findall(r"(\w+)\(([^)]*)\)", text or ""):
        v = [float(n) for n in re.split(r"[ ,]+", body.strip())]
        if name == "translate":
            a, d, e, f = 1.0, 1.0, v[0], v[1] if len(v) > 1 else 0.0
        elif name == "scale":
            a, d, e, f = v[0], v[-1], 0.0, 0.0
        elif name == "matrix" and v[1] == 0 and v[2] == 0:
            a, d, e, f = v[0], v[3], v[4], v[5]
        else:
            raise click.ClickException(f"unsupported transform {name}({body})")
        tx, ty = tx + sx * e, ty + sy * f
        sx, sy = sx * a, sy * d
    return sx, sy, tx, ty


def shift_left(commands, left):
    """Move commands so their leftmost point is at x = left; return them and the width."""
    xs = [p[0] for _, points in commands for p in points]
    offset = left - min(xs)
    moved = [(c, [(x + offset, y) for x, y in points]) for c, points in commands]
    return moved, max(xs) - min(xs)


def same_shape(a, b, tolerance=2.0):
    a, b = shift_left(a, 0)[0], shift_left(b, 0)[0]
    if [(c, len(p)) for c, p in a] != [(c, len(p)) for c, p in b]:
        return False
    return all(
        abs(p[0] - q[0]) <= tolerance and abs(p[1] - q[1]) <= tolerance
        for (_, ps), (_, qs) in zip(a, b)
        for p, q in zip(ps, qs)
    )


def format_path(commands):
    return " ".join(
        (c + " ".join(f"{round(x)} {round(y)}" for x, y in points)) for c, points in commands
    )


def check_labels(root, items):
    """Stop unless the sheet's cell headings match the symbols, cell for cell.

    Shapes are matched to symbols by position, so a sheet drawn before symbols
    were added, removed or reordered would write shapes onto the wrong ones.
    """
    found = {}
    for element in root.iter("{http://www.w3.org/2000/svg}text"):
        sx, sy, tx, ty = parse_transform(element.get("transform"))
        x = float(element.get("x", 0)) * sx + tx
        y = float(element.get("y", 0)) * sy + ty
        index = int(y // CELL_H) * COLUMNS + int(x // CELL_W)
        found[index] = " ".join("".join(element.itertext()).split())
    expected = {i: " ".join(label(item).split()) for i, item in enumerate(items)}
    wrong = sorted(i for i in expected.keys() | found.keys() if expected.get(i) != found.get(i))
    if wrong:
        first = wrong[0]
        raise click.ClickException(
            f"the edited sheet does not match the symbols ({len(wrong)} cells differ; "
            f"cell {first + 1} is {found.get(first)!r} on the sheet, "
            f"{expected.get(first)!r} in the symbols). Nothing was changed. "
            "Run preview.py, copy preview.svg to preview_alex_edit.svg and redo the edits there."
        )


@click.command()
@click.argument("edited", default=str(HERE / "preview_alex_edit.svg"), type=click.Path(exists=True))
@click.option("--symbols", default=str(HERE / "symbols.json"), type=click.Path(exists=True))
def main(edited, symbols):
    """Update symbols.json from the EDITED sheet."""
    data = json.loads(Path(symbols).read_text())
    items = data["symbols"]
    root = ET.parse(edited).getroot()
    check_labels(root, items)
    cells = defaultdict(list)
    for element in root.iter("{http://www.w3.org/2000/svg}path"):
        sx, sy, tx, ty = parse_transform(element.get("transform"))
        commands = [
            (c, [(x * sx + tx, y * sy + ty) for x, y in points])
            for c, points in parse_path(element.get("d"))
        ]
        xs = [p[0] for _, points in commands for p in points]
        ys = [p[1] for _, points in commands for p in points]
        column = int((min(xs) + max(xs)) / 2 // CELL_W)
        row = int((min(ys) + max(ys)) / 2 // CELL_H)
        cells[row * COLUMNS + column] += commands

    changed = []
    for index, commands in sorted(cells.items()):
        item = items[index]
        top = (index // COLUMNS) * CELL_H + 40
        local = [(c, [(x / SCALE, (y - top) / SCALE) for x, y in points]) for c, points in commands]
        if same_shape(local, parse_path(item["path"])):
            continue
        local, ink_width = shift_left(local, MARGIN)
        item["path"] = format_path(local)
        item["width"] = round(ink_width + 2 * MARGIN)
        changed.append(item["name"])

    Path(symbols).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    click.echo(f"changed: {', '.join(changed) or 'nothing'}")


if __name__ == "__main__":
    main()
