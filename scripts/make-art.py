#!/usr/bin/env python3
"""Original pixel-art board illustrations. No vendor photos or logos."""

from pathlib import Path

OUT = Path("/workspace/public/art")
OUT.mkdir(parents=True, exist_ok=True)

PAL = {
    "k": "#0C0C14",
    "g": "#1F7A3A",
    "G": "#16602C",
    "d": "#0E3D1C",
    "c": "#C8C4B4",
    "C": "#8A8678",
    "y": "#F0B428",
    "w": "#F4F0E0",
    "s": "#5C5C78",
    "b": "#2A2A3A",
    "r": "#D84848",
    "n": "#4C9A4C",
    "p": "#9C5CD0",
    "o": "#E07A2F",
    "u": "#7CC4F0",
    "m": "#3A3A4A",
}

VENDORS = {
    "AMD": ("#D84848", "#8C2020"),
    "Lattice": ("#4C9A4C", "#245C24"),
    "Gowin": ("#F0B428", "#9C6C10"),
    "Efinix": ("#9C5CD0", "#5C2C8C"),
}


class Canvas:
    def __init__(self, w=96, h=64):
        self.w = w
        self.h = h
        self.px = [["." for _ in range(w)] for _ in range(h)]

    def set(self, x, y, ch):
        if 0 <= x < self.w and 0 <= y < self.h and ch != ".":
            self.px[y][x] = ch

    def rect(self, x, y, w, h, ch):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, ch)

    def frame(self, x, y, w, h, ch):
        self.rect(x, y, w, 1, ch)
        self.rect(x, y + h - 1, w, 1, ch)
        self.rect(x, y, 1, h, ch)
        self.rect(x + w - 1, y, 1, h, ch)

    def svg(self, chip, chip_dark):
        colors = dict(PAL)
        colors["f"] = chip
        colors["F"] = chip_dark
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" shape-rendering="crispEdges" role="img">'
        ]
        for y, row in enumerate(self.px):
            x = 0
            while x < self.w:
                ch = row[x]
                if ch == ".":
                    x += 1
                    continue
                x2 = x + 1
                while x2 < self.w and row[x2] == ch:
                    x2 += 1
                parts.append(
                    f'<rect x="{x}" y="{y}" width="{x2 - x}" height="1" fill="{colors[ch]}"/>'
                )
                x = x2
        parts.append("</svg>")
        return "".join(parts)


def holes(c, x, y, w, h):
    for hx, hy in ((x + 2, y + 2), (x + w - 3, y + 2), (x + 2, y + h - 3), (x + w - 3, y + h - 3)):
        c.rect(hx, hy, 2, 2, "k")
        c.set(hx, hy, "c")


def chip(c, x, y, s=14):
    c.rect(x, y, s, s, "F")
    c.rect(x + 1, y + 1, s - 2, s - 2, "f")
    c.rect(x + 3, y + 3, s - 6, s - 6, "F")
    for i in range(2, s - 2, 2):
        c.set(x + i, y - 1, "c")
        c.set(x + i, y + s, "c")
        c.set(x - 1, y + i, "c")
        c.set(x + s, y + i, "c")


def leds(c, x, y, n, color="r"):
    for i in range(n):
        c.rect(x + i * 3, y, 2, 2, color)


def buttons(c, x, y, n):
    for i in range(n):
        c.rect(x + i * 4, y, 3, 3, "w")
        c.rect(x + i * 4 + 1, y + 1, 1, 1, "k")


def header(c, x, y, n, vertical=False):
    if vertical:
        c.rect(x, y, 2, n * 2, "y")
        for i in range(n):
            c.set(x, y + i * 2, "k")
    else:
        c.rect(x, y, n * 2, 2, "y")
        for i in range(n):
            c.set(x + i * 2, y, "k")


def usb(c, x, y):
    c.rect(x, y, 6, 4, "C")
    c.rect(x + 1, y + 1, 4, 2, "k")


def hdmi(c, x, y):
    c.rect(x, y, 8, 4, "C")
    c.rect(x + 1, y + 1, 6, 2, "b")


def seven_seg(c, x, y):
    c.rect(x, y, 16, 8, "b")
    for i in range(4):
        c.frame(x + 1 + i * 4, y + 1, 3, 6, "r")


def board_base(c, x, y, w, h):
    c.rect(x, y, w, h, "k")
    c.rect(x + 1, y + 1, w - 2, h - 2, "g")
    c.rect(x + 2, y + 2, w - 4, 1, "G")
    holes(c, x, y, w, h)


def draw(kind):
    c = Canvas()
    if kind == "trainer":
        board_base(c, 6, 6, 84, 52)
        chip(c, 40, 22, 16)
        header(c, 10, 12, 8)
        header(c, 70, 12, 6, vertical=True)
        leds(c, 12, 40, 8, "r")
        buttons(c, 12, 46, 4)
        seven_seg(c, 52, 42)
        usb(c, 8, 28)
        hdmi(c, 78, 28)
        c.rect(36, 12, 10, 4, "m")
    elif kind == "pynq":
        board_base(c, 8, 8, 80, 48)
        chip(c, 38, 20, 18)
        hdmi(c, 12, 12)
        hdmi(c, 24, 12)
        usb(c, 70, 12)
        c.rect(70, 22, 8, 6, "C")  # ethernet
        c.rect(72, 24, 4, 2, "u")
        header(c, 12, 40, 6)
        header(c, 30, 40, 6)
        leds(c, 56, 42, 4, "y")
        buttons(c, 56, 48, 3)
        c.rect(14, 24, 8, 8, "m")  # audio
    elif kind == "arty":
        board_base(c, 8, 8, 80, 48)
        chip(c, 36, 18, 16)
        header(c, 12, 14, 4, vertical=True)
        header(c, 18, 14, 4, vertical=True)
        header(c, 74, 14, 4, vertical=True)
        header(c, 68, 14, 4, vertical=True)
        c.rect(12, 40, 28, 8, "d")
        c.frame(12, 40, 28, 8, "y")
        leds(c, 48, 42, 4, "n")
        buttons(c, 48, 48, 3)
        usb(c, 60, 12)
        c.rect(70, 40, 8, 6, "C")
    elif kind == "ice":
        board_base(c, 10, 10, 52, 44)
        chip(c, 26, 22, 14)
        usb(c, 12, 14)
        header(c, 14, 42, 5)
        header(c, 40, 42, 5)
        leds(c, 16, 28, 2, "r")
        c.rect(48, 16, 3, 3, "p")
        buttons(c, 16, 34, 1)
        # snap-off
        c.rect(66, 16, 22, 32, "k")
        c.rect(67, 17, 20, 30, "G")
        leds(c, 70, 22, 4, "y")
        buttons(c, 70, 32, 3)
        c.rect(64, 28, 2, 8, "s")
    elif kind == "stick":
        board_base(c, 28, 4, 40, 56)
        chip(c, 38, 22, 16)
        usb(c, 42, 6)
        header(c, 30, 16, 8, vertical=True)
        header(c, 64, 16, 8, vertical=True)
        leds(c, 36, 46, 4, "r")
        c.rect(40, 52, 3, 3, "p")
        buttons(c, 50, 46, 2)
    elif kind == "nano":
        board_base(c, 30, 6, 36, 52)
        chip(c, 40, 20, 14)
        usb(c, 42, 8)
        hdmi(c, 40, 48)
        header(c, 32, 18, 6, vertical=True)
        header(c, 62, 18, 6, vertical=True)
        leds(c, 38, 38, 3, "y")
        buttons(c, 50, 38, 1)
    elif kind == "ulx":
        board_base(c, 4, 12, 88, 40)
        chip(c, 28, 22, 16)
        usb(c, 6, 16)
        hdmi(c, 78, 16)
        header(c, 8, 42, 10)
        header(c, 50, 42, 8)
        leds(c, 50, 18, 6, "r")
        buttons(c, 50, 28, 4)
        c.rect(70, 30, 8, 6, "m")
        c.rect(16, 18, 6, 6, "C")
    elif kind == "feather":
        board_base(c, 18, 16, 60, 32)
        chip(c, 36, 22, 14)
        usb(c, 20, 26)
        header(c, 22, 18, 12)
        header(c, 22, 44, 12)
        c.rect(58, 24, 4, 4, "p")
        buttons(c, 64, 28, 1)
        c.rect(54, 34, 8, 4, "m")
    elif kind == "dock":
        board_base(c, 6, 8, 84, 48)
        # core module
        c.rect(28, 16, 28, 18, "k")
        c.rect(29, 17, 26, 16, "G")
        chip(c, 34, 18, 12)
        header(c, 10, 14, 4, vertical=True)
        header(c, 16, 14, 4, vertical=True)
        header(c, 74, 14, 4, vertical=True)
        hdmi(c, 70, 40)
        c.rect(12, 40, 8, 6, "C")
        leds(c, 40, 40, 4, "y")
        buttons(c, 40, 46, 3)
        usb(c, 58, 12)
    elif kind == "xyloni":
        board_base(c, 22, 10, 52, 44)
        chip(c, 38, 22, 14)
        usb(c, 24, 14)
        header(c, 26, 42, 6)
        header(c, 58, 18, 5, vertical=True)
        leds(c, 28, 28, 3, "p")
        buttons(c, 28, 34, 2)
        c.rect(48, 40, 8, 6, "m")
    elif kind == "kit":
        board_base(c, 6, 8, 84, 48)
        chip(c, 34, 18, 18)
        usb(c, 10, 12)
        header(c, 10, 40, 8)
        header(c, 70, 16, 6, vertical=True)
        header(c, 76, 16, 6, vertical=True)
        leds(c, 58, 40, 5, "r")
        buttons(c, 58, 46, 3)
        c.rect(14, 22, 10, 8, "m")
        c.rect(60, 12, 8, 4, "C")
    elif kind == "vision":
        board_base(c, 8, 10, 80, 44)
        chip(c, 30, 20, 16)
        usb(c, 10, 14)
        header(c, 70, 16, 5, vertical=True)
        header(c, 76, 16, 5, vertical=True)
        # camera module
        c.rect(52, 16, 12, 12, "k")
        c.rect(53, 17, 10, 10, "b")
        c.rect(56, 20, 4, 4, "u")
        # small display
        c.rect(52, 32, 16, 12, "k")
        c.rect(53, 33, 14, 10, "u")
        leds(c, 14, 40, 3, "p")
        buttons(c, 28, 40, 3)
        c.rect(12, 28, 8, 6, "m")
    else:
        board_base(c, 10, 10, 76, 44)
        chip(c, 40, 22, 16)
    return c


BOARDS = {
    "pynq-z1": ("pynq", "AMD"),
    "pynq-z2": ("pynq", "AMD"),
    "basys-3": ("trainer", "AMD"),
    "arty-a7-100t": ("arty", "AMD"),
    "arty-s7": ("arty", "AMD"),
    "icebreaker": ("ice", "Lattice"),
    "upduino": ("stick", "Lattice"),
    "ulx3s": ("ulx", "Lattice"),
    "orangecrab": ("feather", "Lattice"),
    "tang-nano-9k": ("nano", "Gowin"),
    "tang-nano-20k": ("nano", "Gowin"),
    "tang-primer-20k": ("dock", "Gowin"),
    "xyloni": ("xyloni", "Efinix"),
    "trion-t20": ("kit", "Efinix"),
    "ti60-f225": ("vision", "Efinix"),
}


def main():
    for board_id, (kind, vendor) in BOARDS.items():
        chip_c, chip_d = VENDORS[vendor]
        svg = draw(kind).svg(chip_c, chip_d)
        title = f'<title>Original pixel illustration of the {board_id} board</title>'
        svg = svg.replace('role="img">', f'role="img">{title}', 1)
        (OUT / f"{board_id}.svg").write_text(svg)
    # favicon-like mark
    mark = Canvas(16, 16)
    mark.rect(1, 1, 14, 14, "k")
    mark.rect(2, 2, 12, 12, "g")
    mark.rect(5, 5, 6, 6, "f")
    (OUT / "mark.svg").write_text(mark.svg("#F0B428", "#9C6C10"))
    print(f"wrote {len(BOARDS)} board illustrations")


if __name__ == "__main__":
    main()
