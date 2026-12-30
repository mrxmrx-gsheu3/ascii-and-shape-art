#!/usr/bin/env python3
"""Python Turtle geometric & spiral art: sunflower phyllotaxis and hex spiral."""
import argparse
import math
import turtle


def draw_sunflower(seeds=500, mono=False):
    screen = turtle.Screen()
    screen.bgcolor("#090b10")
    screen.title("ASCII & Shape Art — Sunflower Phyllotaxis")
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    for i in range(seeds):
        angle = i * 137.5
        radius = 8 * math.sqrt(i)
        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))
        t.goto(x, y)
        color = "#e5e7eb" if mono else ("#ef4444" if i % 5 == 0 else "#f5c451")
        t.dot(6, color)
    screen.exitonclick()


def draw_hex_spiral(steps=220, mono=False):
    screen = turtle.Screen()
    screen.bgcolor("#090b10")
    screen.title("ASCII & Shape Art — Rainbow Hex Spiral")
    colors = ["#ef4444", "#f5c451", "#38bdf8", "#a855f7", "#22c55e", "#f97316"]
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.width(2)
    for i in range(steps):
        t.pencolor("#e5e7eb" if mono else colors[i % len(colors)])
        t.forward(i * 1.6)
        t.right(59)
    screen.exitonclick()


def main():
    parser = argparse.ArgumentParser(description="Geometric Python Turtle art.")
    parser.add_argument("--shape", choices=["sunflower", "hex-spiral"], default="sunflower")
    parser.add_argument("--mono", action="store_true")
    args = parser.parse_args()
    if args.shape == "sunflower":
        draw_sunflower(mono=args.mono)
    else:
        draw_hex_spiral(mono=args.mono)


if __name__ == "__main__":
    main()
