"""Proposed changes from theory-review.md: comparison sheet, proposed definitions, apply.

    python3 make_proposals.py sheet            # comparison.svg and symbols_proposed.json
    python3 make_proposals.py apply 1a 2a ...  # apply approved ids to ../symbols.json
"""

import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

import click

HERE = Path(__file__).parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from import_svg import format_path, parse_path, shift_left  # noqa: E402

BASE = json.loads((ROOT / "symbols.json").read_text())
ITEMS = {s["name"]: s for s in BASE["symbols"]}

# New strokes, on the same grid as symbols.json.
TILDE = "M60 600 C100 470 180 470 230 560 C280 650 360 650 400 520"
G_BAR = "M280 440 C180 370 60 440 60 560 C60 690 190 730 280 650 L280 560 L180 560"
NT_UNDER = "M80 730 L320 730 L410 610"


def path_of(name):
    return ITEMS[name]["path"]


def normal(d):
    """Shift a path to the standard left margin; return it and the box width."""
    commands, ink = shift_left(parse_path(d), 60)
    return format_path(commands), round(ink + 120)


def join(*paths, gap=70):
    """Set paths side by side, keeping their height."""
    out, left = [], 60
    for d in paths:
        commands, ink = shift_left(parse_path(d), left)
        out.append(format_path(commands))
        left += ink + gap
    return " ".join(out)


def parts(*names, gap=110):
    return join(*(path_of(n) for n in names), gap=gap)


# Edits: ("set", name, path) changes or adds a symbol, ("drop", name, shown) removes it
# from the list; `shown` is what gets written instead.
def change(name, d, note="", group=None, **extra):
    return {"op": "set", "name": name, "path": d, "note": note, "group": group, "extra": extra}


def drop(name, instead, note=""):
    return {"op": "drop", "name": name, "path": instead, "note": note}


def proposals():
    nt_have = "M60 730 L270 730 L362 515"
    has_to = path_of("has") + " M110 590 L290 480"
    return [
        ("1. Separate signs that are easy to misread", [
            ("1a", "what = wʌ + t ('was' stays as wʌ)", True, [
                change("what", join(path_of("wu"), path_of("t"), gap=90), "wʌ then t"),
            ]),
            ("1b", "he/she did: write the pronoun's consonant first", True, [
                change("he did", parts("h", "did", gap=60), "h + did"),
                change("she did", parts("sh", "did", gap=60), "sh + did"),
                change("he didn't", parts("h", "didn't", gap=60), "h + didn't"),
                change("she didn't", parts("sh", "didn't", gap=60), "sh + didn't"),
            ]),
            ("1b-alt", "instead: drop all four and write the pronoun, then did", False, [
                drop("he did", parts("h", "iy", "did", gap=60), "h, iː, did"),
                drop("she did", parts("sh", "iy", "did", gap=60), "sh, iː, did"),
                drop("he didn't", parts("h", "iy", "didn't", gap=60), "h, iː, didn't"),
                drop("she didn't", parts("sh", "iy", "didn't", gap=60), "sh, iː, didn't"),
            ]),
            ("1c", "drop ks and kt (write the parts); 'can' stays k + dot", True, [
                drop("ks", parts("k", "s"), "k, s"),
                drop("kt", parts("k", "t"), "k, t"),
            ]),
            ("1d", "æ becomes a wave; hour = h + r (g stays)", True, [
                change("ae", TILDE, "deep wave, not a flat m"),
                change("hour", parts("h", "r", gap=60), "h + r"),
            ]),
            ("1d-alt", "instead: keep æ, give g a bar; hour = h + r", False, [
                change("g", G_BAR, "like a capital G"),
                change("hour", parts("h", "r", gap=60), "h + r"),
            ]),
            ("1e", "drop -ade (write eɪ, d)", True, [
                drop("-ade", parts("ey", "d"), "eɪ, d"),
            ]),
            ("1f", "has to = has + the bar from have to (your redraw may already be enough)", True, [
                change("has to", has_to, "bar as in have to"),
            ]),
            ("1g", "hasn't = has + the tail from haven't", True, [
                change("hasn't", path_of("has") + " " + nt_have, "tail as in haven't"),
            ]),
            ("1h", "-ence = ns; -ness = n then s", True, [
                drop("-ence", path_of("ns"), "ns (same sounds)"),
                drop("-ness", parts("n", "s"), "n, s"),
            ]),
            ("1i", "extra, not in the review: -iat/-iot also looks like ns", True, [
                drop("-iat/-iot", parts("iy", "t"), "iː, t"),
            ]),
        ]),
        ("2. Stop using height to carry meaning", [
            ("2a", "day = d + eɪ", True, [
                change("day", parts("d", "ey"), "spelled out"),
            ]),
            ("2b", "without = th + aʊ", True, [
                change("without", parts("th", "ow", gap=90), "th, aʊ"),
            ]),
        ]),
        ("5. Brief forms (no new shapes: the consonant sign alone is the word)", [
            ("5a", "the = th, to = t, of = v, and = nd", True, [
                change("the", path_of("th"), "th", group="word"),
                change("to", path_of("t"), "t", group="word"),
                change("of", path_of("v"), "v", group="word"),
                change("and", path_of("nd"), "nd", group="word"),
            ]),
            ("5b", "that = th + t", True, [
                change("that", parts("th", "t", gap=90), "th, t", group="word"),
            ]),
            ("5d", "that = th then æ (chosen after the handwriting test)", True, [
                change("that", parts("th", "ae", gap=90), "th, æ", group="word"),
            ]),
            ("5e", "think = th then k", True, [
                change("think", parts("th", "k", gap=90), "th, k", group="word"),
            ]),
            ("5f", "thing = th stroke joined to ng, as written in the handwriting test", True, [
                change("thing", "M60 680 L140 480 L370 480 C303 500 224 540 219 600 "
                       "C213 660 300 680 370 660", "th joined to ng", group="word"),
            ]),
            ("5c", "you = iː then uː", True, [
                change("you", parts("iy", "oo", gap=90), "iː, uː", group="word"),
            ]),
        ]),
        ("6. Drop blends that cost more than their parts", [
            ("6a", "drop sl", True, [drop("sl", parts("s", "l"), "s, l")]),
            ("6b", "drop fr", True, [drop("fr", parts("f", "r"), "f, r")]),
            ("6c", "drop ntr", True, [drop("ntr", parts("n", "t", "r"), "n, t, r")]),
            ("6d", "drop tr (time it first)", True, [drop("tr", parts("t", "r"), "t, r")]),
            ("6e", "drop rt (time it first)", True, [drop("rt", parts("r", "t"), "r, t")]),
            ("6f", "drop nk", True, [drop("nk", parts("n", "k"), "n, k")]),
        ]),
    ]


def edited(ids):
    """Return a copy of the definitions with the chosen proposals applied."""
    by_id = {pid: edits for _, group in proposals() for pid, _, _, edits in group}
    unknown = [i for i in ids if i not in by_id]
    if unknown:
        raise click.ClickException(f"unknown ids: {', '.join(unknown)}")
    data = json.loads(json.dumps(BASE))
    items = data["symbols"]
    for pid in ids:
        for edit in by_id[pid]:
            index = next((i for i, s in enumerate(items) if s["name"] == edit["name"]), None)
            if edit["op"] == "drop":
                if index is not None:
                    items.pop(index)
                continue
            d, width = normal(edit["path"])
            if index is None:
                # Appended at the end, so existing sheet positions do not move.
                items.append({"name": edit["name"], "group": edit["group"], "width": width,
                              "path": d, **edit["extra"]})
            else:
                items[index].update(path=d, width=width)
    return data


def draw(d, x, y, colour="black"):
    d, width = normal(d)
    return (
        f'<path d="{d}" transform="translate({x} {y}) scale(0.22)" fill="none" '
        f'stroke="{colour}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    ), width * 0.22


def text(x, y, content, size=22, colour="#333", weight="normal"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{colour}" '
            f'font-weight="{weight}">{escape(content)}</text>')


def rule(x1, x2, y, colour="#9bd"):
    return f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{colour}"/>'


def sheet_svg(groups, drill):
    width, out, y = 1100, [], 40
    for title, group in groups:
        out.append(text(30, y, title, 30, "black", "bold"))
        out += [text(250, y + 40, "now", 20, "#888"), text(560, y + 40, "proposed", 20, "#888")]
        y += 60
        for pid, summary, _, edits in group:
            out.append(text(30, y + 14, f"{pid}   {summary}", 22, "#05a", "bold"))
            y += 24
            for edit in edits:
                base = y + 154
                out += [rule(240, 1080, base), text(30, y + 100, edit["name"], 24)]
                if edit["name"] in ITEMS:
                    out.append(draw(path_of(edit["name"]), 250, y)[0])
                else:
                    out.append(text(250, y + 100, "(none)", 20, "#aaa"))
                out.append(draw(edit["path"], 560, y, "#b00" if edit["op"] == "set" else "#060")[0])
                label = "dropped, write " if edit["op"] == "drop" else ""
                out.append(text(860, y + 100, label + edit["note"], 18, "#666"))
                y += 190
        y += 30
    if drill:
        out.append(text(30, y, "3. Test before changing: write each ten times fast, read a day later",
                        30, "black", "bold"))
        y += 40
        for a, b in drill:
            out += [rule(240, 700, y + 154), text(30, y + 100, f"{a}  vs  {b}", 24),
                    draw(path_of(a), 250, y)[0], draw(path_of(b), 500, y)[0]]
            y += 190
    height = y + 30
    side = max(width, height)
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{side}" height="{side}" '
        f'viewBox="0 0 {side} {side}" font-family="Helvetica">',
        f'<rect width="{side}" height="{side}" fill="white"/>', *out, "</svg>",
    ])


@click.group()
def cli():
    """Shorthand proposals."""


@cli.command()
def sheet():
    """Write the comparison sheets and symbols_proposed.json."""
    groups = proposals()
    drill = [("mn", "nm"), ("-ed", "t"), ("n't", "nt"), ("n", "m"), ("f", "v")]
    pages = {
        "compare_1": sheet_svg(groups[:1], None),
        "compare_2_3": sheet_svg(groups[1:2], drill),
        "compare_5": sheet_svg(groups[2:3], None),
        "compare_6": sheet_svg(groups[3:], None),
    }
    for name, svg in pages.items():
        (HERE / f"{name}.svg").write_text(svg)
        render(HERE / f"{name}.svg")
    recommended = [pid for _, group in groups for pid, _, rec, _ in group if rec]
    (HERE / "symbols_proposed.json").write_text(
        json.dumps(edited(recommended), ensure_ascii=False, indent=1) + "\n")
    click.echo(f"{len(pages)} sheets, recommended: {' '.join(recommended)}")


def render(svg_path):
    """Make a PNG of a sheet with macOS Quick Look, then crop the blank side."""
    side = int(re.search(r'width="(\d+)"', svg_path.read_text()).group(1))
    subprocess.run(["qlmanage", "-t", "-s", str(side), "-o", str(HERE), str(svg_path)],
                   check=True, capture_output=True)
    png = svg_path.with_suffix(".png")
    Path(f"{svg_path}.png").replace(png)
    subprocess.run(["sips", "-c", str(side), "1100", "--cropOffset", "1", "1", str(png)],
                   check=True, capture_output=True)


@cli.command()
@click.argument("ids", nargs=-1, required=True)
def apply(ids):
    """Apply approved proposal IDS to ../symbols.json, backing it up first."""
    backup = HERE / f"symbols.backup-{datetime.now():%Y%m%d-%H%M%S}.json"
    data = edited(ids)
    shutil.copy(ROOT / "symbols.json", backup)
    (ROOT / "symbols.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    click.echo(f"applied {' '.join(ids)}; backup {backup.name}")


if __name__ == "__main__":
    cli()
