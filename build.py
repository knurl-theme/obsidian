#!/usr/bin/env python3
"""Fill src/*.css from palette.json, add the fonts, and write theme.css."""
import base64
import colorsys
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
DEFAULT_ACCENT = "poster"

# Knurl Sans is IBM Plex Sans, cut to Latin and to weights 400-525. Its license reserves the name "Plex", so the copy is renamed.
# The heaviest weight is declared as 600 because browsers fake a bold for any font that claims to stop below that.
# Knurl Mono is Geist Mono 1.900 (Regular, SemiBold and Italic), unhinted and cut to the same ranges, keeping
# stylistic sets ss02, ss03 and ss08 for base.css to turn on:
#   pyftsubset GeistMono-Regular.ttf --unicodes=<LATIN> --layout-features+=ss02,ss03,ss08 --no-hinting --flavor=woff2
LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"
FACES = [
    ("Knurl Sans", "normal", "100 600", "knurl-sans-latin", LATIN),
    ("Knurl Sans", "normal", "100 600", "knurl-sans-latin-ext", LATIN_EXT),
    ("Knurl Sans", "italic", "100 600", "knurl-sans-italic-latin", LATIN),
    ("Knurl Sans", "italic", "100 600", "knurl-sans-italic-latin-ext", LATIN_EXT),
    ("Knurl Mono", "normal", "400", "knurl-mono-latin", LATIN),
    ("Knurl Mono", "normal", "400", "knurl-mono-latin-ext", LATIN_EXT),
    ("Knurl Mono", "normal", "600", "knurl-mono-semibold-latin", LATIN),
    ("Knurl Mono", "italic", "400", "knurl-mono-italic-latin", LATIN),
]


def font_face(family, style, weight, file, unicode_range):
    data = base64.b64encode((ROOT / "fonts" / f"{file}.woff2").read_bytes()).decode()
    return (
        f'@font-face {{\n\tfont-family: "{family}";\n\tfont-style: {style};\n\tfont-weight: {weight};\n'
        f"\tunicode-range: {unicode_range};\n\tsrc: url(\"data:font/woff2;base64,{data}\") format(\"woff2\");\n}}\n"
    )


def fill(name, values):
    """Read src/name.css and swap every {word} for its value."""
    return re.sub(r"\{([a-z0-9-]+)\}", lambda match: values[match[1]], (ROOT / "src" / f"{name}.css").read_text())


def rgb(hex_color):
    return [int(hex_color[i : i + 2], 16) for i in (1, 3, 5)]


def hexes(colors):
    return {name: color["hex"] for name, color in colors.items()}


palette = json.loads((ROOT / "palette.json").read_text())
options = "\n".join(
    f"            -\n                label: {accent.title()}\n                value: knurl-{accent}" for accent in palette["accent"]
)
parts = [fill("base", {"options": options})]

signals = {}
for mode in ("light", "dark"):
    hexes_ = {name: color[mode]["hex"] for name, color in palette["signal"].items()}
    lines = [f"\t--color-{name}: {color};" for name, color in hexes_.items()]
    lines += [f"\t--color-{name}-rgb: {', '.join(map(str, rgb(color)))};" for name, color in hexes_.items()]
    signals[mode] = {"highlight": palette["highlight"][mode]["hex"], "signals": "\n".join(lines)}

for accent, modes in palette["accent"].items():
    for mode, shades in modes.items():
        colors = hexes(shades)
        # Obsidian mixes some colors itself, from the accent as hue, saturation and lightness.
        hue, lightness, saturation = colorsys.rgb_to_hls(*(c / 255 for c in rgb(colors["fill"])))
        colors |= {"accent-h": f"{hue * 360:.0f}", "accent-s": f"{saturation:.0%}", "accent-l": f"{lightness:.0%}"}
        colors["selection"] = colors["selected" if mode == "light" else "mark"]
        # The default accent also applies when the Style Settings plugin isn't there to pick one.
        colors["selector"] = f".theme-{mode}" + ("" if accent == DEFAULT_ACCENT else f".knurl-{accent}")
        # Each accent brings its own grounds, so the mode's grays go under its selector too.
        grounds = fill(mode, colors | signals[mode]).replace(f".theme-{mode} {{", f"{colors['selector']} {{", 1)
        parts += [grounds, fill("accent", colors)]

parts += [font_face(*face) for face in FACES]
css = "\n".join(parts)
(ROOT / "theme.css").write_text(css)
print(f"{len(palette['accent'])} accents, {len(css.encode()) / 1024:.0f} KiB")
