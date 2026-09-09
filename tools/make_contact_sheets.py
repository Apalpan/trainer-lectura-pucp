#!/usr/bin/env python3
"""Create compact contact sheets for source-review QA."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--per-sheet", type=int, default=9)
    args = parser.parse_args()

    paths = sorted(args.input_dir.glob("page-*.jpg"))
    if not paths:
        raise SystemExit("No page-*.jpg files found")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    columns = 3
    rows = math.ceil(args.per_sheet / columns)
    thumb_width = 360
    label_height = 30
    gutter = 18
    font = ImageFont.load_default(size=18)

    for sheet_number, start in enumerate(range(0, len(paths), args.per_sheet), start=1):
        batch = paths[start : start + args.per_sheet]
        rendered: list[tuple[Path, Image.Image]] = []
        max_height = 0
        for path in batch:
            with Image.open(path) as source:
                ratio = thumb_width / source.width
                thumb = source.convert("RGB").resize(
                    (thumb_width, round(source.height * ratio)), Image.Resampling.LANCZOS
                )
            max_height = max(max_height, thumb.height)
            rendered.append((path, thumb))

        cell_height = max_height + label_height
        canvas = Image.new(
            "RGB",
            (
                columns * thumb_width + (columns + 1) * gutter,
                rows * cell_height + (rows + 1) * gutter,
            ),
            "#dfe7f2",
        )
        draw = ImageDraw.Draw(canvas)
        for index, (path, thumb) in enumerate(rendered):
            column = index % columns
            row = index // columns
            x = gutter + column * (thumb_width + gutter)
            y = gutter + row * (cell_height + gutter)
            canvas.paste(thumb, (x, y + label_height))
            draw.text((x + 4, y + 4), path.stem, fill="#172033", font=font)
        output = args.output_dir / f"contact-{sheet_number:02d}.jpg"
        canvas.save(output, quality=88, optimize=True)
        print(output)


if __name__ == "__main__":
    main()
