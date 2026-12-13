"""Genera la imagen para compartir en redes (Open Graph / Twitter): 1200×630, sin texto
que dependa del idioma, para que sirva igual en inglés y en español.

Uso, desde la raíz del repositorio:  python3 tools/connecter/og_card.py
Necesita connecter/img/wall.webp (wallpaper.py) y connecter/icon.png. Fuente: Inter (o la que se indique en FONT_DIR).
"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = Path(__file__).resolve().parent.parent.parent
FONT_DIR = Path(os.environ.get('FONT_DIR', '/usr/share/fonts/opentype/inter'))
W, H = 1200, 630

wall = Image.open(REPO / 'connecter/img/wall.webp').convert('RGB')
scale = max(W / wall.width, H / wall.height)
wall = wall.resize((round(wall.width * scale), round(wall.height * scale)), Image.LANCZOS)
left, top = (wall.width - W) // 2, (wall.height - H) // 2
img = wall.crop((left, top, left + W, top + H))
img = Image.blend(img, Image.new('RGB', (W, H), (4, 12, 40)), 0.25).convert('RGBA')

icon = Image.open(REPO / 'connecter/icon.png').convert('RGBA').resize((360, 360), Image.LANCZOS)
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
shadow.paste((0, 0, 0, 110), (96, 150), icon.split()[3])
img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(24)))
img.alpha_composite(icon, (90, 135))

d = ImageDraw.Draw(img)
bold = ImageFont.truetype(str(FONT_DIR / 'Inter-Bold.otf'), 116)
mid = ImageFont.truetype(str(FONT_DIR / 'Inter-SemiBold.otf'), 46)
pill = ImageFont.truetype(str(FONT_DIR / 'Inter-SemiBold.otf'), 28)
x = 510
d.text((x, 165), 'Connecter', font=bold, fill='white')
d.text((x, 320), 'SMB  ·  NAS  ·  macOS', font=mid, fill=(170, 215, 255))
label = 'Mac App Store'
d.rounded_rectangle((x, 410, x + 48 + round(d.textlength(label, font=pill)), 466), 14, fill=(0, 0, 0, 120))
d.text((x + 24, 422), label, font=pill, fill='white')

out = REPO / 'connecter/og-card.png'
img.convert('RGB').save(out)
print(out.relative_to(REPO), img.size)
