#!/usr/bin/env python3
"""Convert an image file to ASCII or ANSI Truecolor art (requires Pillow)."""
import argparse
import sys

CHARS = " .:-=+*#%@"


def convert_image(path, width=80, color=False):
    try:
        from PIL import Image
    except ImportError:
        sys.exit("Pillow is required for image conversion: pip install pillow")

    img = Image.open(path).convert("RGB")
    w, h = img.size
    aspect = h / max(1, w)
    new_h = max(1, int(width * aspect * 0.5))
    img = img.resize((width, new_h))

    lines = []
    for y in range(new_h):
        row = []
        for x in range(width):
            r, g, b = img.getpixel((x, y))
            lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
            ch = CHARS[int(lum * (len(CHARS) - 1))]
            if color:
                row.append(f"\033[38;2;{r};{g};{b}m{ch}\033[0m")
            else:
                row.append(ch)
        lines.append("".join(row))
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Image to ASCII CLI converter.")
    parser.add_argument("image", help="Path to image file")
    parser.add_argument("--width", type=int, default=80)
    parser.add_argument("--color", action="store_true")
    args = parser.parse_args()
    print(convert_image(args.image, width=args.width, color=args.color))


if __name__ == "__main__":
    main()
