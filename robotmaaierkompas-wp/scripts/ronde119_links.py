#!/usr/bin/env python3
"""Ronde 119, KLAARGEZET (niet gedraaid): links naar /robotmaaier-in-de-regen/ (#590). Afgeleid van ronde115_links.py.
Pas draaien als Mandy meldt dat de pagina gepubliceerd is. Weigert zolang #590 geen status publish heeft.
"Meer lezen", als laatste regel, op kleine tuin #16, grote tuin #15, GPS #559, Husqvarna #20, Gardena #21, Stihl #22,
Worx #24, Mova/Dreame #351, Eufy #366, Navimow #264 en /robotmaaier-diefstal-verzekering/ #489:
"Wil je weten wat je maaier in de regen doet? Zie Robotmaaier in de regen."
Alle pagina's zijn gepubliceerd en deels met de hand gewijzigd: alleen gerichte toevoegingen, nooit opnieuw bouwen.
Elk blok "Meer lezen" moet precies één keer voorkomen en er mag nog geen link naar de regenpagina staan; anders schrijft
het script niets. Pagina's houden hun status. Met --schrijf: kopie in backups/, opslaan, controle, LiteSpeed legen via
de dataroute (modelgegevens ongewijzigd).
Gebruik:  python3 scripts/ronde119_links.py [--schrijf]
          python3 scripts/ronde119_links.py --proef-concept   (alleen de ankers controleren terwijl #590 concept is)
"""
import json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api

SCHRIJF = '--schrijf' in sys.argv
PROEF_CONCEPT = '--proef-concept' in sys.argv and not SCHRIJF
NIEUW_ID, NIEUW_SLUG = 590, 'robotmaaier-in-de-regen'
RL = f'/{NIEUW_SLUG}/'
R_ZIN = f'Wil je weten wat je maaier in de regen doet? Zie <a href="{RL}">Robotmaaier in de regen</a>.'
ML = re.compile(r'(Meer lezen</h2>\s*<ul>)(.*?)(</ul>)', re.S)
PAGINAS = [(16, 'kleine tuin'), (15, 'grote tuin'), (559, 'GPS-pagina'), (20, 'Husqvarna-pagina'), (21, 'Gardena-pagina'),
           (22, 'Stihl-pagina'), (24, 'Worx-pagina'), (351, 'Mova/Dreame-pagina'), (366, 'Eufy-pagina'),
           (264, 'Navimow-pagina'), (489, 'diefstal-verzekering')]

doel = api(f'wp/v2/pages?slug={NIEUW_SLUG}&status=publish,draft,pending,private,future&context=edit&_fields=id,status')
if len(doel) != 1 or doel[0]['id'] != NIEUW_ID:
    sys.exit(f'{NIEUW_SLUG}: verwacht precies pagina #{NIEUW_ID}, gevonden {doel}. Niets gewijzigd.')
if doel[0]['status'] != 'publish' and not PROEF_CONCEPT:
    sys.exit(f'{NIEUW_SLUG} (#{NIEUW_ID}) heeft status {doel[0]["status"]}, is (nog) niet gepubliceerd. Niets gewijzigd.')
ids = [p for p, _ in PAGINAS]
pag = {pid: api(f'wp/v2/pages/{pid}?context=edit') for pid in ids}
raw = {pid: p['content']['raw'] for pid, p in pag.items()}
meld = []
for pid in ids:
    if pag[pid]['status'] != 'publish':
        meld.append(f'#{pid} {pag[pid]["slug"]}: status {pag[pid]["status"]}, verwacht publish.')
    if f'href="{RL}' in raw[pid] or 'robotmaaierkompas.nl' + RL in raw[pid]:
        meld.append(f'#{pid} {pag[pid]["slug"]}: link naar de regenpagina staat er al.')

for pid, wat in PAGINAS:
    blokken = ML.findall(raw[pid])
    if len(blokken) != 1:
        meld.append(f'#{pid} {wat}: {len(blokken)} blokken "Meer lezen" (verwacht 1).')
        continue
    raw[pid] = ML.sub(lambda m: m.group(1) + m.group(2) + f'<li>{R_ZIN}</li>' + m.group(3), raw[pid], count=1)
    print(f'  #{pid} {wat}, Meer lezen (laatste regel): regel toegevoegd')
print('\nMeldingen:' if meld else '\nGeen meldingen.')
for m in meld:
    print('  - ' + m)
if not SCHRIJF:
    sys.exit(1 if meld else 0)
if meld:
    sys.exit('Niets geschreven vanwege de meldingen.')
os.makedirs('backups', exist_ok=True)
pad = f'backups/ronde119-links-voor-{time.strftime("%Y%m%d-%H%M%S")}.json'
json.dump({str(pid): {'status': p['status'], 'modified': p['modified'], 'content': p['content']['raw']} for pid, p in pag.items()},
          open(pad, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Kopie:', pad)
ok = True
for pid in ids:
    api(f'wp/v2/pages/{pid}', {'content': raw[pid]})
    q = api(f'wp/v2/pages/{pid}?context=edit')
    goed = q['content']['raw'] == raw[pid] and q['status'] == pag[pid]['status'] and q['content']['raw'].count(f'href="{RL}"') == 1
    ok &= goed
    print(f'#{pid} opgeslagen; status {q["status"]} (was {pag[pid]["status"]}); inhoud zoals bedoeld en 1 link: {goed}')
print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))
print('Leeg daarna ook de CDN-cache (hPanel > Prestaties > CDN).')
sys.exit(0 if ok else 1)
