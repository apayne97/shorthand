# shorthand

My own phonetic shorthand: the symbols, the writing rules and the font.
The flashcard app is in [shorthand-app](https://github.com/apayne97/shorthand-app).

![All symbols](preview.png)

| File | What it is |
|---|---|
| `symbols.json` | every symbol's pen path, sound and permanent code point |
| `rules.md` | writing rules |
| `Shorthand.ttf` | the font built from `symbols.json` |
| `preview.py` | draws `preview.svg`, a sheet of all symbols |
| `import_svg.py` | copies hand edits from `preview_alex_edit.svg` back into `symbols.json` |
| `build_font.py` | builds the font |
| `theory-review.md` | comparison with established shorthand systems |

## Changing a letter

1. Copy `preview.svg` to `preview_alex_edit.svg` and edit the shapes (for example in Inkscape).
2. `python3 import_svg.py`
3. `.venv/bin/python build_font.py && python3 preview.py`
4. Redraw `preview.png` from `preview.svg`, then commit.

Set up the environment once with
`python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.
