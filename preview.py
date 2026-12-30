"""Draw every symbol in symbols.json on one sheet, to compare with the notebook."""

import json
import math
from pathlib import Path

import click

HERE = Path(__file__).parent
COLUMNS = 6
CELL_W, CELL_H = 260, 250


def label(item):
    """The heading of a symbol's cell on the sheet."""
    if "example" in item:
        return f'{item["sound"]}  {item["example"]}'
    return item["name"]


@click.command()
@click.argument("symbols", default=str(HERE / "symbols.json"), type=click.Path(exists=True))
@click.option("--output", "-o", default=str(HERE / "preview.svg"), type=click.Path())
def main(symbols, output):
    """Render SYMBOLS to an SVG preview sheet."""
    items = json.loads(Path(symbols).read_text())["symbols"]
    rows = math.ceil(len(items) / COLUMNS)
    width = COLUMNS * CELL_W
    height = rows * CELL_H
    side = max(width, height)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{side}" height="{side}" '
        f'viewBox="0 0 {side} {side}" font-family="Helvetica">',
        f'<rect width="{side}" height="{side}" fill="white"/>',
    ]
    for i, item in enumerate(items):
        x = (i % COLUMNS) * CELL_W
        y = (i // COLUMNS) * CELL_H
        scale = 0.22
        left = x + (CELL_W - item["width"] * scale) / 2
        out += [
            f'<rect x="{x}" y="{y}" width="{CELL_W}" height="{CELL_H}" fill="none" stroke="#ddd"/>',
            f'<text x="{x + 14}" y="{y + 32}" font-size="24" fill="#555">{label(item)}</text>',
            f'<line x1="{x + 20}" x2="{x + CELL_W - 20}" y1="{y + 40 + 700 * scale}" '
            f'y2="{y + 40 + 700 * scale}" stroke="#9bd"/>',
            f'<path d="{item["path"]}" transform="translate({left} {y + 40}) scale({scale})" '
            'fill="none" stroke="black" stroke-width="30" stroke-linecap="round" '
            'stroke-linejoin="round"/>',
        ]
    out.append("</svg>")
    Path(output).write_text("\n".join(out))
    click.echo(f"{len(items)} symbols -> {output}")


if __name__ == "__main__":
    main()
