#!/usr/bin/env python3
"""Responsive ANSI Truecolor / Monochrome terminal shape renderer."""
import argparse
import math
import shutil
import sys
import time

CHARS = " .:-=+*#%@"

THEMES = {
    "crimson": [(24, 12, 18), (120, 18, 32), (239, 68, 68), (255, 180, 160)],
    "gold": [(20, 16, 10), (130, 86, 20), (245, 196, 81), (255, 240, 200)],
    "cyan": [(10, 18, 28), (22, 95, 145), (56, 189, 248), (210, 245, 255)],
}


def lerp_color(stops, t):
    t = max(0.0, min(1.0, t))
    idx = t * (len(stops) - 1)
    lo = int(idx)
    hi = min(len(stops) - 1, lo + 1)
    f = idx - lo
    r = int(stops[lo][0] + (stops[hi][0] - stops[lo][0]) * f)
    g = int(stops[lo][1] + (stops[hi][1] - stops[lo][1]) * f)
    b = int(stops[lo][2] + (stops[hi][2] - stops[lo][2]) * f)
    return r, g, b


def colorize(ch, intensity, theme, mono):
    if mono or theme == "mono":
        return ch
    r, g, b = lerp_color(THEMES.get(theme, THEMES["crimson"]), intensity)
    return f"\033[38;2;{r};{g};{b}m{ch}\033[0m"


def get_canvas(max_w=96, max_h=34):
    cols, rows = shutil.get_terminal_size((80, 24))
    w = max(32, min(cols - 2, max_w))
    h = max(16, min(rows - 3, max_h))
    return w, h


def render_planet(w, h, phase, theme, mono):
    lines = []
    cx, cy = w / 2.0, h / 2.0
    rx, ry = w * 0.22, h * 0.36
    for y in range(h):
        row = []
        for x in range(w):
            dx = (x - cx) / rx
            dy = (y - cy) / ry
            d2 = dx * dx + dy * dy
            # Tilted ring equation
            ry_ring = (dy * math.cos(0.35) - dx * math.sin(0.35)) * 2.6
            rx_ring = dx * math.cos(0.35) + dy * math.sin(0.35)
            rd = math.sqrt(rx_ring * rx_ring + ry_ring * ry_ring)
            angle = math.atan2(ry_ring, rx_ring) + phase

            val = 0.0
            if d2 <= 1.0:
                nz = math.sqrt(max(0.0, 1.0 - d2))
                light = 0.5 * (dx * -0.45 + dy * -0.35 + nz * 0.82) + 0.5
                band = 0.12 * math.sin(dy * 9.0 + phase * 1.5)
                val = max(0.08, min(1.0, light + band))
            elif 1.15 <= rd <= 2.15:
                shimmer = 0.5 + 0.5 * math.sin(angle * 3.0 - rd * 4.0)
                val = 0.25 + 0.65 * shimmer * (1.0 - abs(rd - 1.65) / 0.55)
            else:
                star = ((x * 73856093) ^ (y * 19349663)) % 97
                if star == 0:
                    val = 0.45
            ch = CHARS[int(val * (len(CHARS) - 1))] if val > 0.05 else " "
            row.append(colorize(ch, val, theme, mono) if ch != " " else " ")
        lines.append("".join(row))
    return "\n".join(lines)


def render_eye(w, h, phase, theme, mono):
    lines = []
    cx, cy = w / 2.0, h / 2.0
    blink = 0.28 + 0.72 * (0.5 + 0.5 * math.sin(phase))
    for y in range(h):
        row = []
        for x in range(w):
            nx = (x - cx) / (w * 0.42)
            ny = (y - cy) / (h * 0.42)
            lid = max(0.0, (1.0 - nx * nx)) * blink
            val = 0.0
            if abs(ny) <= lid and abs(nx) <= 1.0:
                r = math.sqrt(nx * nx + (ny * 1.35) ** 2)
                if r < 0.18:
                    val = 0.12
                elif r < 0.42:
                    spokes = 0.5 + 0.5 * math.sin(math.atan2(ny, nx) * 9.0 + phase * 2.0)
                    val = 0.45 + 0.55 * spokes
                elif abs(r - 0.42) < 0.04:
                    val = 0.95
                else:
                    val = 0.22
            elif abs(abs(ny) - lid) < 0.06 and abs(nx) <= 1.0:
                val = 0.85
            ch = CHARS[int(max(0.0, min(1.0, val)) * (len(CHARS) - 1))] if val > 0.05 else " "
            row.append(colorize(ch, val, theme, mono) if ch != " " else " ")
        lines.append("".join(row))
    return "\n".join(lines)


def render_spiral(w, h, phase, theme, mono):
    lines = []
    cx, cy = w / 2.0, h / 2.0
    for y in range(h):
        row = []
        for x in range(w):
            dx = (x - cx) / (w * 0.45)
            dy = (y - cy) / (h * 0.45)
            r = math.sqrt(dx * dx + dy * dy)
            theta = math.atan2(dy, dx)
            wave = 0.5 + 0.5 * math.sin(r * 16.0 - theta * 3.0 - phase * 2.0)
            val = wave * max(0.0, 1.0 - r * 0.72)
            ch = CHARS[int(val * (len(CHARS) - 1))] if val > 0.08 else " "
            row.append(colorize(ch, val, theme, mono) if ch != " " else " ")
        lines.append("".join(row))
    return "\n".join(lines)


RENDERERS = {
    "planet": render_planet,
    "eye": render_eye,
    "spiral": render_spiral,
}


def main():
    parser = argparse.ArgumentParser(description="Responsive ASCII & ANSI Truecolor shapes.")
    parser.add_argument("--shape", choices=RENDERERS.keys(), default="planet")
    parser.add_argument("--mode", choices=["static", "animate"], default="static")
    parser.add_argument("--theme", choices=["crimson", "gold", "cyan", "mono"], default="crimson")
    parser.add_argument("--mono", action="store_true", help="Disable ANSI color output")
    parser.add_argument("--frames", type=int, default=60, help="Frames to run in animate mode (0 = infinite)")
    parser.add_argument("--fps", type=float, default=12.0)
    args = parser.parse_args()

    render_fn = RENDERERS[args.shape]
    if args.mode == "static":
        w, h = get_canvas()
        print(render_fn(w, h, 0.8, args.theme, args.mono))
        return

    delay = 1.0 / max(1.0, args.fps)
    i = 0
    try:
        sys.stdout.write("\033[?25l")
        while args.frames == 0 or i < args.frames:
            w, h = get_canvas()
            frame = render_fn(w, h, i * 0.16, args.theme, args.mono)
            sys.stdout.write("\033[H\033[J" + frame + "\n")
            sys.stdout.flush()
            time.sleep(delay)
            i += 1
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?25h\033[0m")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
