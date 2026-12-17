# -*- coding: utf-8 -*-
"""Genera las ilustraciones SVG y PNG de las actividades EA.

Cada actividad recibe una escena propia con la paleta de su área, un motivo
vinculado a su competencia, un ícono temático según el título y una tarjeta
con el título de la actividad. Se escribe en aprendizaje/ea/imagenes/.
"""
import argparse
import json
import math
import random
import re
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CATALOGO = HERE / "catalogo.json"
SALIDA = ROOT / "aprendizaje" / "ea" / "imagenes"

W, H = 1200, 675
S = 2

PALETAS = {
    "mat": ("#0F697F", "#F2B134", "#1F8A9E", "#EAF4F7", "#CDE4EB"),
    "com": ("#7A3E9D", "#F28C6B", "#9B59B6", "#F5EEF8", "#E7D7F0"),
    "cyt": ("#1B7F5C", "#64B6AC", "#8BC34A", "#E9F7F1", "#CFEAE0"),
    "social": ("#A65E2E", "#E0A96D", "#6D9F71", "#FBF1E6", "#F0DEC5"),
    "ingles": ("#B03A2E", "#2E86C1", "#F1C40F", "#FDF0EE", "#F6DAD6"),
    "fisica": ("#C9590B", "#2C3E50", "#27AE60", "#FFF4E8", "#FADFBF"),
    "ept": ("#1F618D", "#F4D03F", "#16A085", "#EAF2F8", "#D4E6F1"),
    "arte": ("#C2185B", "#F7B267", "#7B2CBF", "#FDF0F5", "#F7D6E3"),
    "dpcc": ("#2E7D32", "#FFB300", "#1E88E5", "#EDF7ED", "#D5EBD6"),
    "religion": ("#5B4B8A", "#E6B566", "#C97B63", "#F2EFF8", "#E3DDF1"),
}

INICIALES = {
    "mat": "MAT", "com": "COM", "cyt": "CYT", "social": "SOC", "ingles": "ENG",
    "fisica": "EF", "ept": "EPT", "arte": "ART", "dpcc": "DPCC", "religion": "ER",
}

FONT_PATHS = {
    "normal": "C:/Windows/Fonts/arial.ttf",
    "bold": "C:/Windows/Fonts/arialbd.ttf",
    "italic": "C:/Windows/Fonts/ariali.ttf",
}
FONT_CACHE = {}


def _font(size, weight):
    key = (size, weight)
    if key not in FONT_CACHE:
        path = FONT_PATHS.get(weight, FONT_PATHS["normal"])
        try:
            FONT_CACHE[key] = ImageFont.truetype(path, int(round(size * S)))
        except OSError:
            FONT_CACHE[key] = ImageFont.load_default()
    return FONT_CACHE[key]


class Scene:
    """Lienzo mixto que dibuja en SVG y en PNG con las mismas coordenadas."""

    def __init__(self, bg):
        self.svg = []
        self.img = Image.new("RGB", (W * S, H * S), bg)
        self.draw = ImageDraw.Draw(self.img)

    @staticmethod
    def _c(color):
        return color if color else None

    def rect(self, x, y, w, h, fill, rx=0, stroke=None, sw=0):
        extra = f' rx="{rx}"' if rx else ""
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.svg.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{extra}{st}/>')
        box = [x * S, y * S, (x + w) * S, (y + h) * S]
        if rx:
            self.draw.rounded_rectangle(box, radius=rx * S, fill=fill, outline=stroke, width=int(sw * S) if stroke else 0)
        else:
            self.draw.rectangle(box, fill=fill, outline=stroke, width=int(sw * S) if stroke else 0)

    def ellipse(self, cx, cy, rx, ry, fill, stroke=None, sw=0):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.svg.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"{st}/>')
        box = [(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S]
        self.draw.ellipse(box, fill=fill, outline=stroke, width=int(sw * S) if stroke else 0)

    def circle(self, cx, cy, r, fill, stroke=None, sw=0):
        self.ellipse(cx, cy, r, r, fill, stroke, sw)

    def line(self, pts, color, width=4, dash=None):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        dash_attr = ""
        if dash:
            dash_attr = f' stroke-dasharray="{dash[0]} {dash[1]}"'
        self.svg.append(
            f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{dash_attr}/>'
        )
        if dash:
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                dist = math.hypot(x2 - x1, y2 - y1)
                if dist == 0:
                    continue
                ux, uy = (x2 - x1) / dist, (y2 - y1) / dist
                pos = 0.0
                while pos < dist:
                    end = min(pos + dash[0], dist)
                    a = ((x1 + ux * pos) * S, (y1 + uy * pos) * S)
                    b = ((x1 + ux * end) * S, (y1 + uy * end) * S)
                    self.draw.line([a, b], fill=color, width=int(width * S))
                    pos += dash[0] + dash[1]
        else:
            self.draw.line([(x * S, y * S) for x, y in pts], fill=color, width=int(width * S), joint="curve")
            for x, y in pts:
                self.draw.ellipse(
                    [(x - width / 2) * S, (y - width / 2) * S, (x + width / 2) * S, (y + width / 2) * S],
                    fill=color,
                )

    def polygon(self, pts, fill, stroke=None, sw=0):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.svg.append(f'<polygon points="{p}" fill="{fill}"{st}/>')
        self.draw.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=stroke, width=int(sw * S) if stroke else 0)

    def text(self, x, y, value, size, fill, weight="normal", anchor="start"):
        weight_attr = ' font-weight="bold"' if weight == "bold" else ""
        anchor_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
        self.svg.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial, sans-serif" font-size="{size}" '
            f'fill="{fill}"{weight_attr}{anchor_attr}>{escape(value)}</text>'
        )
        pil_anchor = {"start": "ls", "middle": "ms", "end": "rs"}[anchor]
        self.draw.text((x * S, y * S), value, font=_font(size, weight), fill=fill, anchor=pil_anchor)

    def measure(self, value, size, weight="normal"):
        font = _font(size, weight)
        return self.draw.textlength(value, font=font) / S

    def wrap(self, value, max_width, size, weight="normal"):
        words = value.split()
        lines, current = [], ""
        for word in words:
            candidate = f"{current} {word}".strip()
            if self.measure(candidate, size, weight) <= max_width or not current:
                current = candidate
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)
        return lines

    def save(self, svg_path, png_path):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" role="img">' + "".join(self.svg) + "</svg>"
        )
        svg_path.write_text(svg, encoding="utf-8")
        img = self.img.resize((W, H), Image.LANCZOS)
        img.save(png_path, format="PNG", optimize=True)


# ---------------------------------------------------------------------------
# Piezas reutilizables
# ---------------------------------------------------------------------------

def coin(s, cx, cy, r, prim, sec, label="S/"):
    s.circle(cx, cy, r + 5, sec)
    s.circle(cx, cy, r, "#FFF8E1", prim, 4)
    s.text(cx, cy + r * 0.28, label, r * 0.75, prim, "bold", "middle")


def bubble(s, x, y, w, h, fill, stroke, tail="left", text=None, tcolor="#1f2d33"):
    s.rect(x, y, w, h, fill, rx=h / 2, stroke=stroke, sw=4)
    if tail == "left":
        s.polygon([(x + 28, y + h - 5), (x + 8, y + h + 26), (x + 66, y + h - 5)], fill, stroke)
    else:
        s.polygon([(x + w - 66, y + h - 5), (x + w - 8, y + h + 26), (x + w - 28, y + h - 5)], fill, stroke)
    if text:
        s.text(x + w / 2, y + h * 0.64, text, min(26, h * 0.45), tcolor, "bold", "middle")
    else:
        for i in range(3):
            s.circle(x + w * (0.28 + i * 0.22), y + h / 2, 6, stroke)


def book(s, cx, cy, scale, prim, soft):
    w, h = 150 * scale, 92 * scale
    s.polygon([(cx - w, cy - h * 0.8), (cx - 10, cy - h * 0.55), (cx - 10, cy + h),
               (cx - w, cy + h * 0.82)], "#FFFFFF", prim, 5)
    s.polygon([(cx + w, cy - h * 0.8), (cx + 10, cy - h * 0.55), (cx + 10, cy + h),
               (cx + w, cy + h * 0.82)], "#FFFFFF", prim, 5)
    s.line([(cx, cy - h * 0.55), (cx, cy + h)], prim, 5)
    for side in (-1, 1):
        for i in range(3):
            y = cy - h * 0.25 + i * h * 0.32
            x1 = cx + side * 34
            x2 = cx + side * (w - 28)
            s.line([(x1, y), (x2, y - side * 8)], soft, 5)


def magnifier(s, cx, cy, r, prim, sec):
    s.circle(cx, cy, r, "#FFFFFF", prim, 8)
    s.circle(cx, cy, r * 0.68, sec)
    s.line([(cx + r * 0.68, cy + r * 0.68), (cx + r * 1.45, cy + r * 1.45)], prim, 14)
    s.line([(cx - r * 0.35, cy - r * 0.35), (cx - r * 0.02, cy - r * 0.5)], "#FFFFFF", 6)


def leaf(s, cx, cy, size, green, dark):
    pts = [(cx, cy - size), (cx + size * 0.62, cy - size * 0.25),
           (cx + size * 0.48, cy + size * 0.45), (cx, cy + size),
           (cx - size * 0.48, cy + size * 0.45), (cx - size * 0.62, cy - size * 0.25)]
    s.polygon(pts, green, dark, 4)
    s.line([(cx, cy - size * 0.7), (cx, cy + size * 0.85)], dark, 4)
    for t in (-0.35, 0.15):
        s.line([(cx, cy + t * size), (cx + size * 0.38, cy + t * size - size * 0.28)], dark, 3)
        s.line([(cx, cy + t * size), (cx - size * 0.38, cy + t * size - size * 0.28)], dark, 3)


def drop(s, cx, cy, size, blue, dark):
    s.polygon([(cx, cy - size * 1.2), (cx + size * 0.75, cy + size * 0.15),
               (cx, cy + size), (cx - size * 0.75, cy + size * 0.15)], blue, dark, 4)
    s.circle(cx, cy + size * 0.3, size * 0.62, blue, dark, 4)
    s.line([(cx - size * 0.25, cy + size * 0.3), (cx - size * 0.05, cy + size * 0.55)], "#FFFFFF", 5)


def sun(s, cx, cy, r, color):
    s.circle(cx, cy, r, color)
    for i in range(8):
        a = i * math.pi / 4
        s.line([(cx + math.cos(a) * (r + 12), cy + math.sin(a) * (r + 12)),
                (cx + math.cos(a) * (r + 26), cy + math.sin(a) * (r + 26))], color, 6)


def heart(s, cx, cy, size, color, outline=None):
    r = size * 0.52
    s.circle(cx - size * 0.42, cy - size * 0.12, r, color, outline, 4 if outline else 0)
    s.circle(cx + size * 0.42, cy - size * 0.12, r, color, outline, 4 if outline else 0)
    s.polygon([(cx - size * 0.92, cy - size * 0.02), (cx, cy + size * 1.02),
               (cx + size * 0.92, cy - size * 0.02)], color, outline, 4 if outline else 0)


def person(s, cx, cy, scale, color, head_color=None):
    s.circle(cx, cy - 44 * scale, 20 * scale, head_color or color)
    s.rect(cx - 16 * scale, cy - 22 * scale, 32 * scale, 58 * scale, color, rx=14 * scale)
    s.line([(cx - 18 * scale, cy - 8 * scale), (cx - 52 * scale, cy + 22 * scale)], color, 10 * scale)
    s.line([(cx + 18 * scale, cy - 8 * scale), (cx + 52 * scale, cy + 22 * scale)], color, 10 * scale)
    s.line([(cx - 10 * scale, cy + 34 * scale), (cx - 24 * scale, cy + 86 * scale)], color, 11 * scale)
    s.line([(cx + 10 * scale, cy + 34 * scale), (cx + 24 * scale, cy + 86 * scale)], color, 11 * scale)


def gear(s, cx, cy, r, color, bg):
    for i in range(8):
        a = i * math.pi / 4
        s.circle(cx + math.cos(a) * r, cy + math.sin(a) * r, r * 0.24, color)
    s.circle(cx, cy, r, color)
    s.circle(cx, cy, r * 0.55, bg)
    s.circle(cx, cy, r * 0.24, color)


def pencil(s, x, y, length, color, tip="#2c3e50"):
    dx, dy = length * 0.82, -length * 0.55
    nx, ny = -dy * 0.06, dx * 0.06
    s.polygon([(x, y), (x + dx, y + dy), (x + dx + nx * 2, y + dy + ny * 2),
               (x + nx * 2, y + ny * 2)], color)
    s.polygon([(x - nx * 2, y - ny * 2), (x, y), (x + nx * 2, y + ny * 2),
               (x + nx * 2 - 4, y + ny * 2 + 10), (x - nx * 2 - 4, y - ny * 2 + 10)], tip)


def flask(s, cx, cy, scale, prim, sec, accent):
    s.rect(cx - 20 * scale, cy - 120 * scale, 40 * scale, 58 * scale, "#FFFFFF", rx=6, stroke=prim, sw=5)
    s.polygon([(cx - 56 * scale, cy - 62 * scale), (cx + 56 * scale, cy - 62 * scale),
               (cx + 102 * scale, cy + 86 * scale), (cx - 102 * scale, cy + 86 * scale)], "#FFFFFF", prim, 5)
    s.polygon([(cx - 56 * scale, cy - 12 * scale), (cx + 56 * scale, cy - 12 * scale),
               (cx + 90 * scale, cy + 72 * scale), (cx - 90 * scale, cy + 72 * scale)], sec)
    for i, (bx, by, br) in enumerate([(-38, 40, 9), (8, 58, 7), (44, 26, 8), (-6, 18, 6)]):
        s.circle(cx + bx * scale, cy + by * scale, br * scale, accent if i % 2 else "#FFFFFF")
    s.line([(cx - 30 * scale, cy - 112 * scale), (cx + 30 * scale, cy - 112 * scale)], prim, 7)


def axes(s, x, y, w, h, color, sw=4):
    s.line([(x, y + h), (x + w, y + h)], color, sw)
    s.line([(x, y + h), (x, y)], color, sw)
    for i in range(1, 5):
        s.line([(x + i * w / 5, y + h), (x + i * w / 5, y + h + 8)], color, 3)
        s.line([(x - 8, y + h - i * h / 4), (x, y + h - i * h / 4)], color, 3)


def person_running(s, cx, cy, color, accent):
    s.circle(cx, cy - 70, 20, color)
    s.line([(cx, cy - 46), (cx - 8, cy + 18)], color, 12)
    s.line([(cx - 2, cy - 26), (cx - 58, cy - 2)], color, 10)
    s.line([(cx - 2, cy - 26), (cx + 52, cy - 44)], color, 10)
    s.line([(cx - 8, cy + 16), (cx - 56, cy + 78)], color, 11)
    s.line([(cx - 8, cy + 16), (cx + 42, cy + 42), (cx + 34, cy + 88)], color, 11)
    for i, r in enumerate((58, 78, 98)):
        x = cx - 82 - i * 22
        y = cy + 10 + i * 8
        s.line([(x, y - r * 0.5), (x - 14, y), (x, y + r * 0.5)], accent, 5)


def map_panel(s, cx, cy, prim, sec, accent):
    panels = [(-210, -110), (-70, -128), (70, -110), (210, -128)]
    for i, (dx, dy) in enumerate(panels):
        x, y = cx + dx, cy + dy
        s.polygon([(x, y), (x + 140, y - 18), (x + 140, y + 196), (x, y + 214)],
                  ["#FFFFFF", sec, "#FFFFFF", sec][i], prim, 4)
    s.line([(cx - 20, cy - 40), (cx - 6, cy + 40), (cx + 40, cy + 96)], accent, 6, dash=(10, 8))
    pin_x, pin_y = cx + 46, cy + 8
    s.polygon([(pin_x, pin_y), (pin_x - 26, pin_y - 44), (pin_x - 16, pin_y - 74),
               (pin_x, pin_y - 84), (pin_x + 16, pin_y - 74), (pin_x + 26, pin_y - 44)], "#D64545", prim, 3)
    s.circle(pin_x, pin_y - 48, 14, "#FFFFFF", prim, 3)


def stick_team(s, cx, cy, prim, sec, accent):
    positions = [(-120, 0), (120, 0), (0, -70), (0, 70)]
    for dx, dy in positions:
        x, y = cx + dx, cy + dy
        s.circle(x, y - 44, 18, prim)
        s.line([(x, y - 22), (x, y + 34)], prim, 10)
        s.line([(x, y), (x - 40, y + 18)], prim, 8)
        s.line([(x, y), (x + 40, y + 18)], prim, 8)
        s.line([(x, y + 34), (x - 24, y + 76)], prim, 8)
        s.line([(x, y + 34), (x + 24, y + 76)], prim, 8)
    s.circle(cx, cy, 26, accent, sec, 4)
    s.line([(cx - 14, cy), (cx + 14, cy)], "#FFFFFF", 4)


# ---------------------------------------------------------------------------
# Escenas por área y competencia
# ---------------------------------------------------------------------------

def escena_mat(s, comp, p):
    prim, sec, acc, bg, soft = p
    for i in range(1, 10):
        s.line([(200 + i * 80, 110), (200 + i * 80, 440)], "#EEF5F7", 1)
    for j in range(1, 5):
        s.line([(180, 110 + j * 70), (1020, 110 + j * 70)], "#EEF5F7", 1)
    if comp == "cantidad":
        s.line([(280, 350), (920, 350)], prim, 5)
        for i, x in enumerate([300, 420, 540, 660, 780, 900]):
            s.line([(x, 338), (x, 362)], prim, 4)
            s.text(x, 395, str(i * 5), 18, prim, "normal", "middle")
        coin(s, 360, 240, 48, prim, sec, "S/")
        coin(s, 490, 230, 48, prim, acc, "½")
        coin(s, 620, 240, 48, prim, sec, "¼")
        s.text(785, 265, "+", 48, prim, "bold", "middle")
        s.text(855, 265, "=", 48, prim, "bold", "middle")
        s.circle(930, 240, 48, "#FFFFFF", prim, 5)
        s.polygon([(930, 194), (975, 248), (930, 288), (885, 248)], sec)
    elif comp == "regularidad":
        axes(s, 390, 150, 500, 230, prim)
        s.line([(400, 355), (890, 165)], acc, 6)
        pts = [(420, 340), (530, 300), (640, 258), (750, 218), (860, 180)]
        for x, y in pts:
            s.circle(x, y, 8, sec)
        curve = [(430 + i * 45, 355 - i * i * 6.5) for i in range(11)]
        s.line(curve, sec, 6)
        s.circle(655, 190, 10, prim)
        s.text(950, 170, "y", 24, prim, "bold")
        s.text(368, 155, "x", 24, prim, "bold")
    elif comp == "forma":
        s.rect(300, 170, 190, 190, "#FFFFFF", rx=8, stroke=prim, sw=6)
        s.polygon([(550, 360), (650, 170), (750, 360)], sec, prim, 6)
        s.circle(830, 265, 96, soft, prim, 6)
        s.line([(830, 169), (830, 361)], prim, 3, dash=(8, 8))
        s.rect(280, 390, 660, 26, sec, rx=8, stroke=prim, sw=3)
        for i in range(12):
            x = 300 + i * 56
            s.line([(x, 390), (x, i % 2 and 408 or 402)], prim, 3)
    else:
        axes(s, 300, 150, 360, 240, prim)
        heights = [80, 140, 110, 190, 160]
        for i, h in enumerate(heights):
            s.rect(325 + i * 64, 390 - h, 42, h, sec if i % 2 else acc, rx=6)
        cx, cy, r = 810, 265, 92
        s.circle(cx, cy, r, "#FFFFFF", prim, 6)
        s.polygon([(cx, cy), (cx, cy - r), (cx + r * 0.75, cy - r * 0.65)], sec)
        s.polygon([(cx, cy), (cx + r * 0.75, cy - r * 0.65), (cx + r * 0.95, cy + r * 0.1)], acc)
        s.circle(cx, cy, 8, prim)


def escena_com(s, comp, p):
    prim, sec, acc, bg, soft = p
    book(s, 600, 258, 1.04, prim, soft)
    if comp == "oral":
        bubble(s, 235, 150, 220, 78, "#FFFFFF", prim, "left", "¡Hola!", prim)
        bubble(s, 745, 155, 235, 78, sec, prim, "right", "Cuenta…", "#FFFFFF")
        s.rect(570, 150, 46, 92, prim, rx=18)
        s.rect(585, 145, 16, 102, "#FFFFFF", rx=8)
        s.line([(593, 242), (593, 278)], prim, 6)
        s.line([(565, 278), (621, 278)], prim, 6)
    elif comp == "lectura":
        magnifier(s, 720, 230, 76, prim, sec)
        s.line([(350, 170), (470, 166)], prim, 5)
        s.line([(350, 195), (430, 192)], soft, 5)
    else:
        s.rect(370, 150, 310, 245, "#FFFFFF", rx=14, stroke=prim, sw=5)
        for i in range(5):
            s.line([(400, 190 + i * 36), (640 if i % 2 == 0 else 585, 190 + i * 36)], soft, 5)
        pencil(s, 655, 365, 250, sec)


def escena_cyt(s, comp, p):
    prim, sec, acc, bg, soft = p
    for x, y in [(290, 150), (900, 150), (320, 385), (880, 380)]:
        s.circle(x, y, 26, soft, prim, 3)
        s.line([(x - 14, y), (x + 14, y)], prim, 3)
    if comp == "indaga":
        flask(s, 520, 285, 1.0, prim, sec, acc)
        magnifier(s, 760, 250, 72, prim, sec)
        leaf(s, 760, 248, 40, acc, prim)
    elif comp == "explica":
        cx, cy = 560, 262
        for angle in (0, 60, 120):
            pts = []
            for i in range(41):
                t = i * 2 * math.pi / 40
                x = math.cos(t) * 132
                y = math.sin(t) * 54
                rad = math.radians(angle)
                pts.append((cx + x * math.cos(rad) - y * math.sin(rad),
                            cy + x * math.sin(rad) + y * math.cos(rad)))
            s.line(pts, prim if angle else acc, 5)
        s.circle(cx, cy, 30, sec, prim, 4)
        for dx, dy in [(-176, 0), (176, 0), (0, -92), (0, 92)]:
            s.circle(cx + dx, cy + dy, 15, acc)
        leaf(s, 810, 270, 66, acc, prim)
        sun(s, 330, 210, 38, sec)
    else:
        s.rect(300, 145, 300, 250, "#FFFFFF", rx=14, stroke=prim, sw=5)
        for i in range(1, 5):
            s.line([(300, 145 + i * 50), (600, 145 + i * 50)], soft, 2)
            s.line([(300 + i * 60, 145), (300 + i * 60, 395)], soft, 2)
        s.rect(370, 230, 160, 110, sec, rx=10, stroke=prim, sw=5)
        s.line([(370, 230), (430, 185), (530, 185), (530, 230)], prim, 5)
        s.line([(450, 230), (450, 340)], prim, 3, dash=(8, 7))
        gear(s, 760, 260, 76, prim, "#FFFFFF")
        s.line([(760, 260), (760, 195)], sec, 10)


def escena_social(s, comp, p):
    prim, sec, acc, bg, soft = p
    sun(s, 880, 175, 40, sec)
    s.polygon([(200, 420), (380, 245), (520, 420)], soft, prim, 4)
    s.polygon([(420, 420), (650, 205), (880, 420)], soft, prim, 4)
    s.polygon([(720, 420), (890, 280), (1010, 420)], soft, prim, 4)
    if comp == "historia":
        s.line([(280, 330), (940, 330)], prim, 7)
        for i, x in enumerate([320, 480, 640, 800, 930]):
            s.circle(x, 330, 15, sec if i % 2 else acc, prim, 4)
            s.line([(x, 315), (x, 280)], prim, 4)
            s.text(x, 268, str(1800 + i * 50), 17, prim, "normal", "middle")
        s.circle(260, 200, 44, "#FFFFFF", prim, 5)
        s.line([(260, 200), (260, 172)], prim, 5)
        s.line([(260, 200), (283, 212)], prim, 5)
    elif comp == "ambiente":
        map_panel(s, 600, 255, prim, sec, acc)
    else:
        s.rect(330, 220, 260, 150, "#FFFFFF", rx=12, stroke=prim, sw=5)
        s.polygon([(310, 220), (610, 220), (570, 170), (350, 170)], sec, prim, 5)
        for i in range(3):
            s.rect(365 + i * 80, 275, 50, 90, soft, rx=5, stroke=prim, sw=3)
        coin(s, 770, 270, 52, prim, sec)
        s.line([(700, 350), (820, 270)], acc, 8)
        s.polygon([(820, 270), (785, 278), (812, 305)], acc)


def escena_ingles(s, comp, p):
    prim, sec, acc, bg, soft = p
    s.circle(600, 262, 108, soft, prim, 5)
    s.line([(600, 154), (600, 370)], prim, 3)
    s.line([(492, 262), (708, 262)], prim, 3)
    s.line([(520, 200), (680, 200)], prim, 3)
    s.line([(520, 324), (680, 324)], prim, 3)
    if comp == "oral":
        bubble(s, 250, 145, 230, 82, "#FFFFFF", prim, "left", "Hello!", prim)
        bubble(s, 730, 160, 250, 82, sec, prim, "right", "How are you?", "#FFFFFF")
        s.rect(570, 350, 60, 70, prim, rx=24)
    elif comp == "lectura":
        bubble(s, 270, 150, 200, 76, "#FFFFFF", prim, "left", "Read", prim)
        bubble(s, 750, 300, 210, 76, sec, prim, "right", "Think", "#FFFFFF")
        magnifier(s, 690, 220, 62, prim, sec)
    else:
        bubble(s, 260, 160, 215, 78, "#FFFFFF", prim, "left", "Write", prim)
        bubble(s, 745, 320, 225, 78, sec, prim, "right", "Share", "#FFFFFF")
        pencil(s, 590, 390, 230, sec)


def escena_fisica(s, comp, p):
    prim, sec, acc, bg, soft = p
    if comp == "motricidad":
        person_running(s, 560, 275, prim, sec)
        for i, x in enumerate([820, 880, 940]):
            s.polygon([(x, 365), (x - 24, 410), (x + 24, 410)], sec, prim, 4)
        s.circle(320, 380, 42, sec, prim, 5)
        s.line([(285, 350), (355, 410)], prim, 3)
        s.line([(355, 350), (285, 410)], prim, 3)
    elif comp == "salud":
        heart(s, 600, 265, 88, "#E74C3C", prim)
        s.line([(440, 290), (500, 290), (525, 250), (555, 330), (585, 290), (760, 290)], prim, 9)
        drop(s, 830, 330, 42, sec, prim)
        s.circle(335, 340, 40, acc, prim, 4)
        s.line([(335, 300), (335, 312)], prim, 5)
    else:
        stick_team(s, 600, 270, prim, sec, acc)
        bubble(s, 250, 155, 190, 72, "#FFFFFF", prim, "left", "¡Equipo!", prim)


def escena_ept(s, comp, p):
    prim, sec, acc, bg, soft = p
    s.circle(600, 262, 108, soft, prim, 4)
    s.circle(600, 225, 68, "#FFFFFF", prim, 6)
    s.rect(568, 210, 64, 62, prim, rx=18)
    s.rect(582, 285, 36, 24, prim, rx=6)
    for i in range(5):
        a = -math.pi / 2 + (i - 2) * 0.45
        s.line([(600 + math.cos(a) * 98, 225 + math.sin(a) * 98),
                (600 + math.cos(a) * 124, 225 + math.sin(a) * 124)], sec, 7)
    gear(s, 820, 250, 66, sec, "#FFFFFF")
    s.rect(270, 150, 190, 250, "#FFFFFF", rx=12, stroke=prim, sw=5)
    s.rect(330, 132, 70, 30, sec, rx=10, stroke=prim, sw=3)
    for i in range(3):
        y = 215 + i * 55
        s.circle(308, y, 10, acc)
        s.line([(332, y), (428, y)], soft, 5)


def escena_arte(s, comp, p):
    prim, sec, acc, bg, soft = p
    if comp == "aprecia":
        s.polygon([(310, 265), (450, 175), (600, 265), (450, 355)], "#FFFFFF", prim, 7)
        s.circle(450, 265, 62, sec, prim, 5)
        s.circle(450, 265, 26, prim)
        s.circle(475, 240, 10, "#FFFFFF")
        s.line([(730, 320), (875, 195)], sec, 18)
        s.polygon([(875, 195), (900, 172), (888, 210)], prim)
        for i, (x, y, c) in enumerate([(730, 190, prim), (800, 230, acc), (740, 250, sec)]):
            s.circle(x, y, 17, c)
    else:
        s.circle(520, 275, 120, "#FFFFFF", prim, 7)
        for i, (x, y, c) in enumerate([
            (460, 220, prim), (540, 200, sec), (610, 245, acc),
            (585, 320, prim), (500, 345, sec), (435, 290, acc),
        ]):
            s.circle(x, y, 22, c)
        s.circle(560, 285, 38, "#FFFFFF", prim, 5)
        s.line([(590, 300), (820, 165)], prim, 18)
        s.polygon([(820, 165), (852, 138), (840, 182)], sec)
        s.text(840, 290, "♪", 96, prim, "bold", "middle")
        s.text(900, 225, "♫", 64, acc, "bold", "middle")


def escena_dpcc(s, comp, p):
    prim, sec, acc, bg, soft = p
    if comp == "identidad":
        s.circle(600, 265, 118, "#FFFFFF", prim, 5)
        person(s, 600, 260, 1.15, prim, acc)
        heart(s, 830, 280, 46, "#E74C3C", prim)
        s.circle(350, 230, 50, soft, prim, 4)
        s.text(350, 245, "YO", 28, prim, "bold", "middle")
    else:
        s.circle(600, 262, 112, "#FFFFFF", prim, 4)
        for i in range(4):
            a = -math.pi / 2 + i * math.pi / 2
            x, y = 600 + math.cos(a) * 128, 262 + math.sin(a) * 128
            s.circle(x, y, 38, sec if i % 2 else acc, prim, 4)
            s.circle(x, y - 14, 11, "#FFFFFF")
            s.rect(x - 11, y - 2, 22, 30, "#FFFFFF", rx=10)
        bubble(s, 790, 155, 195, 70, "#FFFFFF", prim, "right")
        bubble(s, 235, 300, 180, 70, sec, prim, "left")
        s.line([(330, 380), (430, 340)], prim, 5)


def escena_religion(s, comp, p):
    prim, sec, acc, bg, soft = p
    for i in range(7):
        a = -math.pi * 0.88 + i * math.pi * 0.29
        s.line([(600 + math.cos(a) * 130, 250 + math.sin(a) * 130),
                (600 + math.cos(a) * 175, 250 + math.sin(a) * 175)], sec, 8)
    if comp == "identidad":
        book(s, 600, 255, 0.96, prim, soft)
        heart(s, 600, 235, 40, sec, prim)
    else:
        s.circle(600, 245, 88, "#FFFFFF", prim, 5)
        heart(s, 600, 235, 56, "#E74C3C", prim)
        s.line([(420, 360), (500, 340), (600, 345), (700, 340), (780, 360)], prim, 13)
        s.line([(450, 385), (540, 372), (600, 376), (660, 372), (750, 385)], acc, 11)


ESCENAS = {
    "mat": escena_mat, "com": escena_com, "cyt": escena_cyt, "social": escena_social,
    "ingles": escena_ingles, "fisica": escena_fisica, "ept": escena_ept, "arte": escena_arte,
    "dpcc": escena_dpcc, "religion": escena_religion,
}


# ---------------------------------------------------------------------------
# Ícono temático según palabras del título
# ---------------------------------------------------------------------------

def icono_tema(title):
    t = title.casefold()
    reglas = [
        (r"agua|riego|lluvia|hidrataci|escorrent|quebrada|mar|acu", "drop"),
        (r"huerto|planta|ecosistema|suelo|erosi|bosque|residuo|compost|reutiliz|recicl", "leaf"),
        (r"libro|lectura|cuento|relato|texto|escritur|redacci|lector|biblioteca", "book"),
        (r"mapa|ruta|croquis|plano|trayecto|territorio|ladera|punto|ubicaci|distancia", "pin"),
        (r"feria|precio|costo|venta|presupuesto|ahorro|préstamo|prestamo|dinero|pago|oferta|compra|mercado|tributo|financ", "coin"),
        (r"luz|sombra|reflector|ilumin|solar|rayo", "sun"),
        (r"sonido|ritmo|música|musica|tono|cuerda|acústic|acustic|podcast", "note"),
        (r"juego|deporte|equipo|balón|balon|pelota|circuito|movimiento|lanzamiento|relevo|táctica|tactica", "ball"),
        (r"teatro|danza|gesto|escena|coreograf|máscara|mascara|expresi", "mask"),
        (r"salud|cuerpo|postura|esfuerzo|pausa|calentamiento|bienestar|descanso", "heart"),
    ]
    for pattern, name in reglas:
        if re.search(pattern, t):
            return name
    return None


def dibujar_icono_tema(s, name, cx, cy, p):
    prim, sec, acc, bg, soft = p
    s.circle(cx, cy, 40, "#FFFFFF", sec, 5)
    if name == "drop":
        drop(s, cx, cy - 2, 20, acc, prim)
    elif name == "leaf":
        leaf(s, cx, cy, 24, acc, prim)
    elif name == "book":
        s.polygon([(cx - 22, cy - 10), (cx, cy - 4), (cx, cy + 20), (cx - 22, cy + 14)], "#FFFFFF", prim, 3)
        s.polygon([(cx + 22, cy - 10), (cx, cy - 4), (cx, cy + 20), (cx + 22, cy + 14)], "#FFFFFF", prim, 3)
        s.line([(cx, cy - 4), (cx, cy + 20)], prim, 3)
    elif name == "pin":
        s.circle(cx, cy - 8, 16, "#D64545", prim, 3)
        s.polygon([(cx, cy + 24), (cx - 14, cy - 2), (cx + 14, cy - 2)], "#D64545", prim, 3)
        s.circle(cx, cy - 8, 6, "#FFFFFF")
    elif name == "coin":
        s.circle(cx, cy, 22, sec, prim, 4)
        s.text(cx, cy + 8, "S/", 18, prim, "bold", "middle")
    elif name == "sun":
        sun(s, cx, cy, 15, sec)
    elif name == "note":
        s.circle(cx - 8, cy + 12, 9, prim)
        s.line([(cx + 1, cy + 12), (cx + 1, cy - 16)], prim, 5)
        s.line([(cx + 1, cy - 16), (cx + 18, cy - 12), (cx + 18, cy + 4)], prim, 5)
    elif name == "ball":
        s.circle(cx, cy, 20, sec, prim, 4)
        s.line([(cx - 16, cy - 6), (cx + 16, cy + 8)], prim, 3)
        s.line([(cx - 8, cy - 18), (cx + 10, cy + 17)], prim, 3)
    elif name == "mask":
        s.circle(cx, cy, 20, soft, prim, 4)
        s.circle(cx - 7, cy - 3, 4, prim)
        s.circle(cx + 7, cy - 3, 4, prim)
        s.line([(cx - 8, cy + 8), (cx, cy + 12), (cx + 8, cy + 8)], prim, 3)
    elif name == "heart":
        heart(s, cx, cy, 20, "#E74C3C", prim)


# ---------------------------------------------------------------------------
# Composición general
# ---------------------------------------------------------------------------

def construir_svg(aid, area_id, area_nombre, comp_nombre, title, grade):
    prim, sec, acc, bg, soft = PALETAS.get(area_id, PALETAS["mat"])
    rng = random.Random(aid)
    s = Scene(bg)

    s.circle(80, 610, 130, soft)
    s.circle(1140, 80, 150, soft)
    s.circle(1080, 520, 70, soft)
    s.circle(150, 120, 60, soft)

    badge = f"{INICIALES.get(area_id, area_id.upper())} · {grade}.º"
    pill_w = max(150, s.measure(badge, 22, "bold") + 48)
    s.rect(60, 30, pill_w, 44, prim, rx=22)
    s.text(60 + pill_w / 2, 59, badge, 22, "#FFFFFF", "bold", "middle")
    s.text(1140, 59, "EA · Secundaria 2027", 20, prim, "bold", "end")

    s.rect(172, 100, 880, 370, "#DCE8EC", rx=28)
    s.rect(160, 90, 880, 370, "#FFFFFF", rx=28, stroke=soft, sw=3)

    ESCENAS.get(area_id, escena_mat)(s, aid.split("-")[1], (prim, sec, acc, bg, soft))

    tema = icono_tema(title)
    if tema:
        dibujar_icono_tema(s, tema, 970, 145, (prim, sec, acc, bg, soft))

    s.text(190, 445, comp_nombre[:96] + ("…" if len(comp_nombre) > 96 else ""), 17, prim, "normal")

    s.rect(72, 494, 1080, 142, "#DCE8EC", rx=26)
    s.rect(60, 484, 1080, 142, "#FFFFFF", rx=26, stroke=soft, sw=3)
    s.rect(60, 484, 16, 142, prim, rx=8)

    lines = s.wrap(title, 940, 29, "bold")[:2]
    if len(lines) == 1:
        s.text(112, 548, lines[0], 29, "#17323D", "bold")
        meta_y = 596
    else:
        s.text(112, 530, lines[0], 29, "#17323D", "bold")
        s.text(112, 566, lines[1], 29, "#17323D", "bold")
        meta_y = 606
    meta = f"{area_nombre} · {grade}.º de secundaria · {comp_nombre[:80]}"
    s.text(112, meta_y, meta[:118] + ("…" if len(meta) > 118 else ""), 17, prim)
    return s


def cargar_actividades():
    data = json.loads(CATALOGO.read_text(encoding="utf-8"))
    items = []
    for area in data["areas"]:
        for comp in area["competencias"]:
            for grade, gdata in comp["grados"].items():
                for slot, title in gdata["actividades"].items():
                    aid = f"{area['id']}-{comp['id']}-{grade}-{slot}"
                    items.append((aid, area["id"], area["nombre"], comp["nombre"], title, grade))
    return items


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*")
    args = parser.parse_args(argv)
    SALIDA.mkdir(parents=True, exist_ok=True)
    items = cargar_actividades()
    if args.ids:
        wanted = set(args.ids)
        items = [item for item in items if item[0] in wanted or any(item[0].startswith(w[:-1]) for w in args.ids if w.endswith("*"))]
    for aid, area_id, area_nombre, comp_nombre, title, grade in items:
        scene = construir_svg(aid, area_id, area_nombre, comp_nombre, title, grade)
        scene.save(SALIDA / f"{aid}.svg", SALIDA / f"{aid}.png")
    print(f"Ilustraciones generadas: {len(items)}")


if __name__ == "__main__":
    main()
