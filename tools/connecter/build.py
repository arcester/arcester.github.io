"""Genera las páginas de Connecter (inglés en /connecter/, español en /connecter/es/)
a partir de template.html e i18n.json.

Uso, desde la raíz del repositorio:  python3 tools/connecter/build.py
"""
import json
import re
from pathlib import Path

# Dirección pública de la landing. Al pasar a connecter.app basta con cambiar esta línea
# y volver a generar: canonical, hreflang y og:* se actualizan solos.
SITE = 'https://arcester.github.io/connecter/'

# Repositorio en GitHub (botón de estrella) y clave del contador de visitas en Abacus
# (abacus.jasoncameron.dev, espacio arcester.github.io). Cambiar la clave pone el contador a cero.
GH_REPO = 'arcester/connecter'
COUNTER_KEY = 'connecter'

# Ficha de Connecter en el Mac App Store.
APP_STORE = 'https://apps.apple.com/app/id6829888591'

HERE = Path(__file__).parent
REPO = HERE.parent.parent

template = (HERE / 'template.html').read_text(encoding='utf-8')
strings = json.loads((HERE / 'i18n.json').read_text(encoding='utf-8'))

for lang, s in strings.items():
    s = {**s, 'site': SITE, 'url': SITE + s['path'], 'gh_repo': GH_REPO, 'counter_key': COUNTER_KEY, 'appstore': APP_STORE}
    # Datos estructurados (Schema.org) para buscadores; se genera aquí para que el escape JSON sea correcto.
    ld = {
        '@context': 'https://schema.org',
        '@type': 'SoftwareApplication',
        'name': 'Connecter',
        'url': s['url'],
        'description': s['desc'],
        'inLanguage': s['lang'],
        'applicationCategory': 'UtilitiesApplication',
        'operatingSystem': 'macOS 26 Tahoe or later',
        'downloadUrl': APP_STORE,
        'installUrl': APP_STORE,
        'image': SITE + 'icon.png',
        'screenshot': SITE + 'img/window.webp',
        'isAccessibleForFree': True,
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
        'license': 'https://www.apache.org/licenses/LICENSE-2.0',
        'codeRepository': f'https://github.com/{GH_REPO}',
        'sameAs': [APP_STORE, f'https://github.com/{GH_REPO}'],
        'author': {'@type': 'Person', 'name': 'Guzmán Arce', 'url': 'https://arcesaez.com/'},
    }
    s['ld_json'] = json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')

    def sub(m):
        key = m.group(1)
        if key not in s:
            raise KeyError(f'{lang}: falta la clave «{key}»')
        return s[key]
    html = re.sub(r'\{\{(\w+)\}\}', sub, template)
    out = REPO / s['out']
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding='utf-8')
    print(f'{lang}: {out.relative_to(REPO)}')

missing = set(strings['en']) ^ set(strings['es'])
if missing:
    raise SystemExit(f'Claves que solo están en un idioma: {sorted(missing)}')
