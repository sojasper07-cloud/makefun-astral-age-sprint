#!/usr/bin/env python3
"""Astral Age Sprint entry program (make.fun).

Reads keyframes.jpg from the repo root (8 still frames in a 4x2 grid),
re-assembles them into the 8-frame collage the judge scores, and writes it
to output/entry.png (and to /output/entry.png when that location is writable).

Only Pillow (PIL) is required; everything else is stdlib.
Entry collage: 1024x886, 4 columns x 2 rows of 256x443 cells.
"""
import os
import sys

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.stderr.write("Pillow (PIL) is required\n")
    sys.exit(1)

COLS, ROWS = 4, 2
CELL_W, CELL_H = 256, 443


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "keyframes.jpg")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "keyframes.jpg")
    if not os.path.exists(src):
        sys.stderr.write("keyframes.jpg not found next to main.py\n")
        return 1

    sheet = Image.open(src).convert("RGB")
    sw, sh = sheet.size
    cw, ch = sw // COLS, sh // ROWS

    collage = Image.new("RGB", (COLS * CELL_W, ROWS * CELL_H), (0, 0, 0))
    for idx in range(COLS * ROWS):
        col, row = idx % COLS, idx // COLS
        cell = sheet.crop((col * cw, row * ch, (col + 1) * cw, (row + 1) * ch))
        cell = cell.resize((CELL_W, CELL_H), Image.LANCZOS)
        collage.paste(cell, (col * CELL_W, row * CELL_H))

    targets = [os.path.join(here, "output", "entry.png")]
    try:
        targets.append("/output/entry.png")
    except Exception:
        pass

    written = []
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            collage.save(path, format="PNG", optimize=True)
            written.append(path)
        except Exception as exc:  # absolute /output may not be writable here
            print(f"note: could not write {path}: {exc}")

    if not written:
        sys.stderr.write("failed to write entry.png anywhere\n")
        return 1
    for path in written:
        size = os.path.getsize(path)
        print(f"wrote {path} ({collage.size[0]}x{collage.size[1]}, {size} bytes)")
        assert collage.size[0] <= 1024 and collage.size[1] <= 1024, "too large"
        assert size <= 1024 * 1024, "entry.png over 1 MiB"
    return 0


if __name__ == "__main__":
    sys.exit(main())
