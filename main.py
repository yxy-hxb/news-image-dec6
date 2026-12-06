"""Draw an original news front page with raw pixels and the Python stdlib."""

import math
import os
from pathlib import Path
import struct
import sys
import zlib


PAPER = (247, 244, 235)
INK = (25, 39, 43)
TEAL = (12, 104, 106)
RUST = (171, 63, 39)
RULE = (176, 183, 174)
PALE = (227, 234, 224)

# Each character is drawn here, including real lowercase and descenders.
# Rows are bits, not an installed font or an imported image asset.
LETTERFORMS = {
    "A": "01110/10001/10001/11111/10001/10001/10001",
    "B": "11110/10001/10001/11110/10001/10001/11110",
    "C": "01111/10000/10000/10000/10000/10000/01111",
    "D": "11110/10001/10001/10001/10001/10001/11110",
    "E": "11111/10000/10000/11110/10000/10000/11111",
    "F": "11111/10000/10000/11110/10000/10000/10000",
    "G": "01111/10000/10000/10111/10001/10001/01111",
    "H": "10001/10001/10001/11111/10001/10001/10001",
    "I": "111/010/010/010/010/010/111",
    "J": "00111/00010/00010/00010/00010/10010/01100",
    "K": "10001/10010/10100/11000/10100/10010/10001",
    "L": "10000/10000/10000/10000/10000/10000/11111",
    "M": "10001/11011/10101/10101/10001/10001/10001",
    "N": "10001/11001/11001/10101/10011/10011/10001",
    "O": "01110/10001/10001/10001/10001/10001/01110",
    "P": "11110/10001/10001/11110/10000/10000/10000",
    "Q": "01110/10001/10001/10001/10101/10010/01101",
    "R": "11110/10001/10001/11110/10100/10010/10001",
    "S": "01111/10000/10000/01110/00001/00001/11110",
    "T": "11111/00100/00100/00100/00100/00100/00100",
    "U": "10001/10001/10001/10001/10001/10001/01110",
    "V": "10001/10001/10001/10001/10001/01010/00100",
    "W": "10001/10001/10001/10101/10101/10101/01010",
    "X": "10001/10001/01010/00100/01010/10001/10001",
    "Y": "10001/10001/01010/00100/00100/00100/00100",
    "Z": "11111/00001/00010/00100/01000/10000/11111",
    "a": "00000/01110/00001/01111/10001/10001/01111",
    "b": "10000/10000/10110/11001/10001/10001/11110",
    "c": "00000/01111/10000/10000/10000/10000/01111",
    "d": "00001/00001/01101/10011/10001/10001/01111",
    "e": "00000/01110/10001/11111/10000/10000/01111",
    "f": "00110/01001/01000/11100/01000/01000/01000",
    "g": "00000/01111/10001/10001/10001/01111/00001/10001/01110",
    "h": "10000/10000/10110/11001/10001/10001/10001",
    "i": "1/0/1/1/1/1/1",
    "j": "001/000/001/001/001/001/001/101/010",
    "k": "10000/10000/10010/10100/11000/10100/10010",
    "l": "10/10/10/10/10/10/01",
    "m": "00000/11010/10101/10101/10101/10101/10101",
    "n": "00000/10110/11001/10001/10001/10001/10001",
    "o": "00000/01110/10001/10001/10001/10001/01110",
    "p": "00000/11110/10001/10001/10001/11110/10000/10000/10000",
    "q": "00000/01111/10001/10001/10001/01111/00001/00001/00001",
    "r": "0000/1011/1100/1000/1000/1000/1000",
    "s": "00000/01111/10000/01110/00001/00001/11110",
    "t": "0100/0100/1111/0100/0100/0100/0011",
    "u": "00000/10001/10001/10001/10001/10011/01101",
    "v": "00000/10001/10001/10001/10001/01010/00100",
    "w": "00000/10001/10001/10101/10101/10101/01010",
    "x": "00000/10001/01010/00100/01010/10001/10001",
    "y": "00000/10001/10001/10001/10001/01111/00001/10001/01110",
    "z": "00000/11111/00001/00010/00100/01000/11111",
    "0": "01110/10001/10011/10101/11001/10001/01110",
    "1": "010/110/010/010/010/010/111",
    "2": "01110/10001/00001/00010/00100/01000/11111",
    "3": "11110/00001/00001/01110/00001/00001/11110",
    "4": "00010/00110/01010/10010/11111/00010/00010",
    "5": "11111/10000/10000/11110/00001/00001/11110",
    "6": "01110/10000/10000/11110/10001/10001/01110",
    "7": "11111/00001/00010/00100/01000/01000/01000",
    "8": "01110/10001/10001/01110/10001/10001/01110",
    "9": "01110/10001/10001/01111/00001/00001/01110",
    ".": "0/0/0/0/0/1/1",
    ",": "00/00/00/00/00/01/01/10",
    "'": "11/01/10/00/00/00/00",
    "-": "000/000/000/111/000/000/000",
    ":": "0/1/1/0/1/1/0",
    ";": "00/01/01/00/01/01/10",
    "!": "1/1/1/1/1/0/1",
    "?": "01110/10001/00001/00010/00100/00000/00100",
    "/": "00001/00001/00010/00100/01000/10000/10000",
    "(": "001/010/100/100/100/010/001",
    ")": "100/010/001/001/001/010/100",
    "+": "00000/00100/00100/11111/00100/00100/00000",
    "%": "11001/11010/00010/00100/01000/01011/10011",
    " ": "000/000/000/000/000/000/000",
}
FONT = {char: tuple(pattern.split("/")) for char, pattern in LETTERFORMS.items()}


def text_width(text, scale, tracking=1):
    return max(0, sum(len(FONT[c][0]) + tracking for c in text) - tracking) * scale


def wrap(text, width, scale):
    # Balance the few lines of a brief instead of leaving a one-word last line.
    words = text.split()
    count = len(words)
    lengths = {}
    for start in range(count):
        for end in range(start + 1, count + 1):
            length = text_width(" ".join(words[start:end]), scale)
            if length > width:
                break
            lengths[start, end] = length
    for line_count in range(1, 4):
        states = {(0, 0): (0, [])}
        for line in range(line_count):
            for start in range(count):
                if (line, start) not in states:
                    continue
                score, breaks = states[line, start]
                for end in range(start + 1, count + 1):
                    if (start, end) not in lengths:
                        break
                    cost = score + (width - lengths[start, end]) ** 2
                    key = (line + 1, end)
                    if key not in states or cost < states[key][0]:
                        states[key] = (cost, breaks + [" ".join(words[start:end])])
        if (line_count, count) in states:
            return states[line_count, count][1]
    raise ValueError(f"Summary exceeds three lines: {text}")


class Canvas:
    """RGB scanline drawing, with 2x sampling for calm, smooth contours."""

    def __init__(self, width=1024, height=1024, sampling=2):
        self.width, self.height, self.sampling = width, height, sampling
        self.w, self.h = width * sampling, height * sampling
        self.pixels = bytearray(bytes(PAPER) * (self.w * self.h))

    def rect(self, x, y, width, height, color=INK):
        s = self.sampling
        left, top = max(0, round(x * s)), max(0, round(y * s))
        right = min(self.w, round((x + width) * s))
        bottom = min(self.h, round((y + height) * s))
        if right <= left or bottom <= top:
            return
        row = bytes(color) * (right - left)
        for py in range(top, bottom):
            start = (py * self.w + left) * 3
            self.pixels[start:start + len(row)] = row

    def polygon(self, points, color=INK):
        s = self.sampling
        points = [(x * s, y * s) for x, y in points]
        low = max(0, math.floor(min(y for _, y in points)))
        high = min(self.h, math.ceil(max(y for _, y in points)))
        edges = list(zip(points, points[1:] + points[:1]))
        for py in range(low, high):
            level = py + 0.5
            crossings = []
            for (x1, y1), (x2, y2) in edges:
                if min(y1, y2) <= level < max(y1, y2):
                    crossings.append(x1 + (level - y1) * (x2 - x1) / (y2 - y1))
            crossings.sort()
            for left, right in zip(crossings[::2], crossings[1::2]):
                self.rect(left / s, py / s, (right - left) / s, 1 / s, color)

    def line(self, x1, y1, x2, y2, color=INK, width=2):
        length = math.hypot(x2 - x1, y2 - y1)
        if not length:
            return
        dx, dy = (y2 - y1) * width / (2 * length), (x1 - x2) * width / (2 * length)
        self.polygon([(x1 + dx, y1 + dy), (x2 + dx, y2 + dy),
                      (x2 - dx, y2 - dy), (x1 - dx, y1 - dy)], color)

    def circle(self, cx, cy, radius, color=INK):
        s = self.sampling
        for py in range(max(0, math.floor((cy - radius) * s)),
                        min(self.h, math.ceil((cy + radius) * s))):
            distance = (py + 0.5) / s - cy
            half = math.sqrt(max(0, radius * radius - distance * distance))
            self.rect(cx - half, py / s, half * 2, 1 / s, color)

    def text(self, x, y, text, scale, color=INK, weight=0, tracking=1):
        if x < 0 or y < 0 or x + text_width(text, scale, tracking) + weight > self.width:
            raise ValueError(f"Text exceeds the canvas: {text}")
        cursor = x
        for char in text:
            glyph = FONT[char]
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit == "1":
                        self.rect(cursor + gx * scale, y + gy * scale,
                                  scale + weight, scale, color)
            cursor += (len(glyph[0]) + tracking) * scale

    def rgb(self):
        if self.sampling == 1:
            return bytes(self.pixels)
        # A fixed integer box filter. No platform font rasterizer is involved.
        if self.sampling != 2:
            raise ValueError("Canvas sampling must be 1 or 2")
        source = self.pixels
        target = bytearray(self.width * self.height * 3)
        for y in range(self.height):
            top = y * 2 * self.w * 3
            bottom = top + self.w * 3
            dest = y * self.width * 3
            for x in range(self.width):
                a, b = top + x * 6, bottom + x * 6
                target[dest] = (source[a] + source[a + 3] + source[b] + source[b + 3] + 2) // 4
                target[dest + 1] = (source[a + 1] + source[a + 4]
                                    + source[b + 1] + source[b + 4] + 2) // 4
                target[dest + 2] = (source[a + 2] + source[a + 5]
                                    + source[b + 2] + source[b + 5] + 2) // 4
                dest += 3
        return bytes(target)


def png(width, height, pixels):
    """A complete RGB PNG: header, lossless compressed scanlines, and CRCs."""
    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))

    stride = width * 3
    rows = b"".join(b"\x00" + pixels[y * stride:(y + 1) * stride]
                    for y in range(height))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


STORIES = (
    ("ASIA / PAKISTAN", "Mine hostages killed in Pakistan",
     ("MINE HOSTAGES", "KILLED IN PAKISTAN"),
     "Eight hostages died; all seven attackers were killed at Reko Diq.", "mine"),
    ("AMERICAS / USA", "Fort Hood gunman executed",
     ("FORT HOOD GUNMAN", "EXECUTED"),
     "Nidal Hasan was executed by firing squad in Texas.", "justice"),
    ("EUROPE / UKRAINE WAR", "600,000 Russian troops killed",
     ("600,000 RUSSIAN", "TROOPS KILLED"),
     "MI6 chief gave highest Western estimate of Russia's Ukraine deaths.", "helmet"),
    ("MIDDLE EAST / SAUDI ARABIA", "Missile toward Riyadh intercepted",
     ("MISSILE TOWARD", "RIYADH INTERCEPTED"),
     "Saudi-led coalition downed a Houthi ballistic missile and drone.", "shield"),
    ("TECH / CYBER", "FBI warns AI automates hacking",
     ("FBI WARNS AI", "AUTOMATES HACKING"),
     "Hackers use AI frameworks against government and critical infrastructure.", "robot"),
    ("CLIMATE / GAZA", "Floods swamp Gaza tent camps",
     ("FLOODS SWAMP GAZA", "TENT CAMPS"),
     "Heavy rain flooded shelters housing 1.4 million displaced Palestinians.", "tent"),
    ("SPORT / FORMULA 1", "Hadjar takes maiden F1 pole",
     ("HADJAR TAKES", "MAIDEN F1 POLE"),
     "Red Bull driver topped Abu Dhabi qualifying ahead of Antonelli.", "race"),
    ("CULTURE / LONDON", "150 corgis parade in jumpers",
     ("150 CORGIS PARADE", "IN JUMPERS"),
     "Christmas corgi stroll honoured late Queen Elizabeth II.", "corgi"),
)


def pictogram(canvas, name, x, y):
    """Eight original 80-unit editorial symbols, all made of geometry."""
    def rect(a, b, w, h, color=INK):
        canvas.rect(x + a, y + b, w, h, color)

    def line(a, b, c, d, color=INK, width=3):
        canvas.line(x + a, y + b, x + c, y + d, color, width)

    def poly(points, color=INK):
        canvas.polygon([(x + a, y + b) for a, b in points], color)

    def circle(a, b, radius, color=INK):
        canvas.circle(x + a, y + b, radius, color)

    circle(40, 40, 39, PALE)
    if name == "mine":
        poly([(5, 65), (28, 27), (51, 65)], TEAL)
        poly([(36, 65), (55, 37), (75, 65)], TEAL)
        poly([(23, 35), (28, 27), (33, 35)], PAPER)
        circle(29, 55, 8)
        rect(21, 55, 16, 11)
        line(47, 21, 65, 50, RUST, 5)
        poly([(35, 29), (43, 19), (54, 15), (65, 17), (73, 24),
              (60, 21), (49, 24)], INK)
        line(7, 67, 74, 67, INK, 2)
    elif name == "justice":
        line(40, 19, 40, 65, INK, 4)
        circle(40, 17, 4, RUST)
        line(15, 29, 65, 29, INK, 4)
        for center in (20, 60):
            line(center, 29, center - 11, 48, TEAL, 2)
            line(center, 29, center + 11, 48, TEAL, 2)
            poly([(center - 12, 48), (center + 12, 48),
                  (center + 7, 55), (center - 7, 55)], TEAL)
        poly([(29, 63), (51, 63), (57, 68), (23, 68)])
    elif name == "helmet":
        circle(40, 40, 25, TEAL)
        rect(13, 41, 54, 13, TEAL)
        rect(12, 54, 56, 5)
        poly([(40, 16), (34, 33), (43, 36), (36, 51), (48, 36),
              (40, 31), (46, 16)], PAPER)
        line(24, 58, 24, 65, INK, 3)
        line(24, 65, 43, 65, INK, 3)
        circle(57, 61, 8, RUST)
        circle(62, 56, 7, RUST)
        circle(66, 64, 7, RUST)
        circle(60, 63, 3)
    elif name == "shield":
        poly([(45, 28), (70, 35), (68, 55), (60, 67), (45, 74),
              (30, 66), (24, 54), (23, 35)], TEAL)
        poly([(45, 34), (63, 39), (61, 53), (55, 62), (45, 68)], PAPER)
        poly([(9, 14), (22, 18), (40, 36), (33, 43), (16, 25)])
        poly([(9, 14), (11, 29), (17, 25)], RUST)
        line(27, 38, 21, 44, RUST, 3)
        for a, b, c, d in ((43, 18, 43, 26), (54, 24, 49, 30),
                            (56, 37, 49, 37), (37, 46, 42, 42)):
            line(a, b, c, d, RUST, 3)
    elif name == "robot":
        line(38, 13, 38, 22, TEAL, 3)
        circle(38, 11, 4, RUST)
        rect(16, 23, 45, 35, TEAL)
        rect(10, 32, 6, 15)
        rect(61, 32, 6, 15)
        rect(23, 31, 31, 15, PAPER)
        rect(28, 35, 5, 6)
        rect(44, 35, 5, 6)
        line(27, 51, 46, 51, PAPER, 3)
        circle(56, 59, 10)
        circle(56, 59, 5, PALE)
        rect(44, 58, 24, 18, RUST)
        circle(56, 65, 2, PAPER)
        rect(55, 65, 2, 6, PAPER)
    elif name == "tent":
        for a, b in ((16, 12), (34, 6), (54, 10), (70, 18)):
            line(a, b, a - 4, b + 10, TEAL, 3)
        poly([(8, 61), (38, 28), (68, 61)], TEAL)
        poly([(38, 28), (38, 61), (21, 61)], PAPER)
        line(38, 28, 38, 59, INK, 2)
        line(8, 61, 3, 65, INK, 2)
        line(68, 61, 74, 65, INK, 2)
        for level in (65, 73):
            for start in range(4, 72, 17):
                line(start, level, start + 8, level - 3, TEAL, 2)
                line(start + 8, level - 3, start + 17, level, TEAL, 2)
    elif name == "race":
        line(51, 10, 51, 41, INK, 3)
        rect(52, 10, 24, 20, PAPER)
        for row in range(4):
            for col in range(4):
                if (row + col) % 2 == 0:
                    rect(52 + col * 6, 10 + row * 5, 6, 5)
        rect(15, 39, 12, 11)
        rect(15, 60, 12, 11)
        rect(54, 39, 11, 11)
        rect(54, 60, 11, 11)
        poly([(8, 53), (29, 47), (44, 47), (61, 51), (73, 51),
              (73, 59), (61, 59), (44, 63), (29, 63), (8, 58)], TEAL)
        rect(6, 48, 5, 15, RUST)
        rect(67, 46, 6, 19, RUST)
        circle(39, 55, 6)
        circle(39, 55, 3, PAPER)
    elif name == "corgi":
        # Low body, upright ears, short legs, and a patterned winter jumper.
        poly([(10, 47), (5, 34), (18, 39), (24, 42)], RUST)
        rect(14, 43, 45, 22, RUST)
        rect(18, 61, 8, 12, RUST)
        rect(47, 61, 8, 12, RUST)
        rect(21, 43, 28, 22, TEAL)
        for a in (27, 39):
            line(a, 48, a, 59, PAPER, 2)
            line(a - 4, 53, a + 4, 53, PAPER, 2)
        poly([(48, 48), (43, 18), (56, 28), (69, 17), (69, 44),
              (75, 47), (71, 57), (58, 58)], RUST)
        poly([(52, 38), (59, 46), (69, 40), (70, 52),
              (62, 57), (55, 52)], PAPER)
        circle(54, 36, 2)
        circle(66, 35, 2)
        circle(63, 46, 3)
        line(61, 52, 66, 52, INK, 1.5)
    else:
        raise ValueError(f"Unknown pictogram: {name}")


def front_page():
    canvas = Canvas()
    masthead = "THE WORLD IN ONE IMAGE"
    masthead_scale = 6.7
    canvas.text((1024 - text_width(masthead, masthead_scale)) / 2,
                34, masthead, masthead_scale, weight=0.5)
    date = "Sunday, December 6, 2026"
    canvas.text((1024 - text_width(date, 4)) / 2, 103, date, 4, TEAL)
    canvas.rect(36, 152, 952, 3, INK)
    canvas.rect(36, 159, 952, 1, RULE)
    canvas.rect(511.5, 177, 1, 770, RULE)

    for index, (tag, headline, heading_lines, summary, icon) in enumerate(STORIES):
        column, row = index % 2, index // 2
        x, y = 36 + column * 508, 169 + row * 195
        width = 444
        if " ".join(heading_lines) != headline.upper():
            raise ValueError(f"Headline changed: {headline}")
        canvas.text(x, y + 10, tag, 2.15, TEAL, weight=0.15)
        for line_index, line in enumerate(heading_lines):
            if text_width(line, 3.4) > 350:
                raise ValueError(f"Headline does not fit beside its icon: {line}")
            canvas.text(x, y + 43 + line_index * 31, line, 3.4, weight=0.55)
        pictogram(canvas, icon, x + width - 80, y + 31)
        summary_lines = wrap(summary, width, 3)
        if len(summary_lines) > 3:
            raise ValueError(f"Summary exceeds three lines: {summary}")
        for line_index, line in enumerate(summary_lines):
            canvas.text(x, y + 107 + line_index * 27, line, 3)
        if row < 3:
            canvas.rect(x, y + 194, width, 1, RULE)

    canvas.rect(36, 964, 952, 2, INK)
    footer = "EIGHT STORIES THAT MADE THE DAY"
    canvas.text((1024 - text_width(footer, 2.15)) / 2, 983, footer, 2.15, TEAL)
    return canvas


def thumbnail(pixels, width, height, size=300):
    """Integer area resampling for the optional, single-file review render."""
    result = bytearray(size * size * 3)
    for y in range(size):
        top, bottom = y * height, (y + 1) * height
        for x in range(size):
            left, right = x * width, (x + 1) * width
            sums = [0, 0, 0]
            for sy in range(top // size, (bottom + size - 1) // size):
                wy = min(bottom, (sy + 1) * size) - max(top, sy * size)
                for sx in range(left // size, (right + size - 1) // size):
                    wx = min(right, (sx + 1) * size) - max(left, sx * size)
                    pos = (sy * width + sx) * 3
                    for channel in range(3):
                        sums[channel] += pixels[pos + channel] * wx * wy
            pos = (y * size + x) * 3
            result[pos:pos + 3] = bytes((value + width * height // 2) // (width * height)
                                      for value in sums)
    return bytes(result)


def main():
    if sys.argv[1:] not in ([], ["--preview"]):
        raise SystemExit("Usage: python3 main.py [--preview]")
    canvas = front_page()
    pixels = canvas.rgb()
    width, height = canvas.width, canvas.height
    if sys.argv[1:]:
        pixels = thumbnail(pixels, width, height)
        width = height = 300
    encoded = png(width, height, pixels)
    if len(encoded) > 1048576:
        raise ValueError("The image exceeds the contest size limit")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.png"
    destination.write_bytes(encoded)
    print(f"Wrote {destination}: {width}x{height}, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
