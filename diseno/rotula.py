# Rotula una lámina: python3 rotula.py entrada salida '[["texto", lx, ly, px, py], ...]' [leyenda]
import sys, json
from PIL import Image, ImageDraw, ImageFont
import os
F = ImageFont.truetype('/home/claude/fonts/package/files/fredoka-latin-600-normal.woff', int(os.environ.get('FS', 50)))
src, out, labs = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
ley = json.loads(sys.argv[4]) if len(sys.argv) > 4 else None
im = Image.open(src).convert('RGB').resize((1536, 1024)); d = ImageDraw.Draw(im)
INK = (40, 52, 80)
for t, lx, ly, px, py in labs:
    bb = d.multiline_textbbox((lx, ly), t, font=F, anchor='mm', align='center', spacing=2)
    # ancla de la línea: punto del borde de la caja más cercano al objetivo
    ax = min(max(px, bb[0] - 8), bb[2] + 8); ay = min(max(py, bb[1] - 6), bb[3] + 6)
    d.line([(ax, ay), (px, py)], fill='white', width=9); d.line([(ax, ay), (px, py)], fill=INK, width=4)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=INK, outline='white', width=3)
    d.rounded_rectangle([bb[0] - 14, bb[1] - 10, bb[2] + 14, bb[3] + 10], 16, fill='white', outline=INK, width=4)
    d.multiline_text((lx, ly), t, font=F, fill=INK, anchor='mm', align='center', spacing=2)
if ley:
    G = ImageFont.truetype('/home/claude/fonts/package/files/fredoka-latin-600-normal.woff', 42)
    x, y = ley['x'], ley['y']
    for col, t in ley['items']:
        d.line([(x, y), (x + 80, y)], fill=tuple(col), width=12)
        d.polygon([(x + 95, y), (x + 70, y - 18), (x + 70, y + 18)], fill=tuple(col))
        d.text((x + 115, y), t, font=G, fill=INK, anchor='lm'); y += 70
im.resize((1200, 800), Image.LANCZOS).save(out, quality=88)
im.save('/home/claude/gen/rot_prev.png')
