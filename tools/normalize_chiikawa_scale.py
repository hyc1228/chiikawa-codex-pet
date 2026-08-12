#!/usr/bin/env python3
"""Scale every visible Chiikawa frame inside its fixed Codex v2 cell.

Run the hatch-pet despill step on the PNG output before packaging it as WebP.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


CELL_WIDTH = 192
CELL_HEIGHT = 208


def normalize(source: Path, output: Path, scale: float) -> None:
    atlas = Image.open(source).convert("RGBA")
    if atlas.size != (CELL_WIDTH * 8, CELL_HEIGHT * 11):
        raise ValueError(f"unexpected atlas size: {atlas.size}")

    result = Image.new("RGBA", atlas.size, (0, 0, 0, 0))
    for row in range(11):
        for column in range(8):
            left = column * CELL_WIDTH
            top = row * CELL_HEIGHT
            cell = atlas.crop((left, top, left + CELL_WIDTH, top + CELL_HEIGHT))
            bounds = cell.getchannel("A").getbbox()
            if bounds is None:
                continue

            sprite = cell.crop(bounds)
            width = max(1, round(sprite.width * scale))
            height = max(1, round(sprite.height * scale))
            sprite = sprite.resize((width, height), Image.Resampling.LANCZOS)

            center_x = (bounds[0] + bounds[2]) / 2
            baseline_y = bounds[3]
            paste_x = round(center_x - width / 2)
            paste_y = round(baseline_y - height)
            result.alpha_composite(sprite, (left + paste_x, top + paste_y))

    pixels = result.load()
    for y in range(result.height):
        for x in range(result.width):
            red, green, blue, alpha = pixels[x, y]
            if alpha == 0 and (red or green or blue):
                pixels[x, y] = (0, 0, 0, 0)

    output.parent.mkdir(parents=True, exist_ok=True)
    if output.suffix.lower() == ".png":
        result.save(output, format="PNG", optimize=True)
    else:
        result.save(output, format="WEBP", lossless=True, method=6)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--scale", type=float, default=0.87)
    args = parser.parse_args()
    if not 0 < args.scale <= 1:
        raise ValueError("scale must be greater than 0 and no larger than 1")
    normalize(args.source, args.output, args.scale)


if __name__ == "__main__":
    main()
