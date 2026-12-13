"""Genera la imagen para compartir en redes (Open Graph / Twitter): 1200×630, sin texto
que dependa del idioma, para que sirva igual en inglés y en español.

Uso, desde la raíz del repositorio:  python3 tools/paella/og_card.py
Necesita paella/img/wall.webp (wallpaper.py) y paella/icon.png. Fuente: Inter (o la que se indique en FONT_DIR).
"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = Path(__file__).resolve().parent.parent.parent
FONT_DIR = Path(os.environ.get('FONT_DIR', '/usr/share/fonts/opentype/inter'))
W, H = 1200, 630

wall = Image.open(REPO / 'paella/img/wall.webp').convert('RGB')
scale = max(W / wall.width, H / wall.height)
wall = wall.resize((round(wall.width * scale), round(wall.height * scale)), Image.LANCZOS)
left, top = (wall.width - W) // 2, (wall.height - H) // 2
img = wall.crop((left, top, left + W, top + H))
img = Image.blend(img, Image.new('RGB', (W, H), (40, 12, 2)), 0.25).convert('RGBA')

icon = Image.open(REPO / 'paella/icon.png').convert('RGBA').resize((360, 360), Image.LANCZOS)
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
shadow.paste((0, 0, 0, 110), (96, 150), icon.split()[3])
img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(24)))
img.alpha_composite(icon, (90, 135))

d = ImageDraw.Draw(img)
bold = ImageFont.truetype(str(FONT_DIR / 'Inter-Bold.otf'), 132)
mid = ImageFont.truetype(str(FONT_DIR / 'Inter-SemiBold.otf'), 46)
mono = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 25)
x = 510
d.text((x, 160), 'Paella', font=bold, fill='white')
d.text((x, 320), 'MacBook Air  ·  82 °C', font=mid, fill=(255, 226, 170))
cmd = 'brew install --cask arcester/tap/paella'
d.rounded_rectangle((x, 410, x + 44 + round(d.textlength(cmd, font=mono)), 466), 14, fill=(0, 0, 0, 120))
d.text((x + 22, 424), cmd, font=mono, fill='white')

out = REPO / 'paella/og-card.png'
img.convert('RGB').save(out)
print(out.relative_to(REPO), img.size)
