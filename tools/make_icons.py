# Renders the weather symbols from the Weather Icons font (Erik Flowers and
# Lukas Bischoff, SIL OFL 1.1) as one antialiased sprite strip per screen size.
# Adapted from Your Style Light by Axel Kark (MIT).
#
# The watch recolours the strip through its palette, so it only contains black
# in four opacity levels, which the SDK turns into a 2-bit palette.
#
# Usage: python tools/make_icons.py <weathericons-regular-webfont.ttf>
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

# Order = condition code; must match COND_* in src/c/main.c and src/pkjs/weather.js
GLYPHS = [
    0xf00d,  # 0  clear, day
    0xf02e,  # 1  clear, night
    0xf002,  # 2  partly cloudy, day
    0xf086,  # 3  partly cloudy, night
    0xf013,  # 4  cloudy
    0xf014,  # 5  fog
    0xf01c,  # 6  drizzle
    0xf019,  # 7  rain
    0xf01a,  # 8  showers
    0xf01b,  # 9  snow
    0xf0b5,  # 10 sleet / freezing rain
    0xf01e,  # 11 thunderstorm
]

# Resource tag -> edge length of one icon. The untagged file is used by the
# 144x168 watches (basalt, diorite, flint).
SIZES = {'': 30, '~chalk': 32, '~emery': 40, '~gabbro': 46}

BOLDEN = 0.6     # stroke emphasis in target pixels; the font is rather thin
MAX_GROW = 1.3   # small symbols such as the moon may be enlarged this much


def render(font_path, cell, out):
    big = ImageFont.truetype(font_path, 400)
    crops = []
    for cp in GLYPHS:
        img = Image.new('L', (700, 700), 0)
        ImageDraw.Draw(img).text((100, 100), chr(cp), font=big, fill=255)
        crops.append(img.crop(img.getbbox()))
    # one common scale keeps the stroke width the same across symbols
    scale = (cell - 2) / max(max(c.size) for c in crops)
    grow = int(BOLDEN / scale) | 1
    sheet = Image.new('L', (cell * len(GLYPHS), cell), 0)
    for i, crop in enumerate(crops):
        padded = Image.new('L', (crop.width + 2 * grow, crop.height + 2 * grow), 0)
        padded.paste(crop, (grow, grow))
        img = padded.filter(ImageFilter.MaxFilter(grow))
        f = min(scale * MAX_GROW, cell / max(img.size))
        img = img.resize((max(1, round(img.width * f)), max(1, round(img.height * f))), Image.LANCZOS)
        sheet.paste(img, (i * cell + (cell - img.width) // 2, (cell - img.height) // 2))
    rgba = Image.new('RGBA', sheet.size, (0, 0, 0, 0))
    rgba.putalpha(sheet.point(lambda v: min(3, (v + 42) // 85) * 85))
    rgba.save(out)


if __name__ == '__main__':
    for tag, cell in SIZES.items():
        render(sys.argv[1], cell, 'resources/images/weather%s.png' % tag)
