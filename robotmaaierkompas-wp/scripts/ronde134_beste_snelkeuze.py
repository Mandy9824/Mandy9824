"""Ronde 134, punt 6: snelkeuze bovenaan /beste-robotmaaier/ (#10), opbouw als op /stihl-robotmaaier/: "Het korte
antwoord." + één antwoordzin, dan [rmk_snelkeuze], dan de uitleg (de bestaande alinea, zonder label).
Keuze (automatisch, op de live gegevens): modellen aflopend op score; een model telt alleen met een echte knop: Bol-ronde
van de site "ok" en op de site, of Coolblue-feed op voorraad en op de site. Bij voorkeur twee merken: het tweede model is
het best scorende van een ander merk. Zonder --schrijf: proefdraai.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, pagina, schrijf_pagina, score, fmt

PID = 10
LABEL = '<p><strong>Het korte antwoord.</strong> '
ZIN = 'De twee best scorende modellen die je bij bol.com of Coolblue kunt bestellen, van twee merken:'

mods = api('rmk/v1/modellen')['data']['modellen']
b = api('rmk/v1/bol-status')['modellen']; c = api('rmk/v1/coolblue-status')['modellen']
def knop(m):
    k = []
    if m.get('bol') and b.get(m['id'], {}).get('uitkomst') == 'ok' and b[m['id']].get('op_de_site'):
        k.append('Bol')
    if m.get('coolblue') and c.get(m['id'], {}).get('in_stock') and c[m['id']].get('op_de_site'):
        k.append('Coolblue')
    return k
rij = sorted([m for m in mods if score(m) is not None], key=lambda m: -score(m))
gekozen = []
for m in rij:
    k = knop(m)
    print(f'  {m["id"]} {m["naam"]} {fmt(score(m))}: {", ".join(k) or "geen knop"}')
    if k and (not gekozen or m['merk'] != gekozen[0]['merk']):
        gekozen.append(m)
    if len(gekozen) == 2:
        break
ids = ','.join(m['id'] for m in gekozen)
print('Gekozen:', ids, '|', ' en '.join(f'{m["naam"]} ({fmt(score(m))})' for m in gekozen))
p = pagina(PID)
raw = p['content']['raw']
if 'rmk_snelkeuze' in raw or raw.count(LABEL) != 1:
    sys.exit('Snelkeuze staat er al of "Het korte antwoord" niet precies 1x.')
raw = raw.replace(LABEL, f'{LABEL}{ZIN}</p>\n[rmk_snelkeuze model="{ids}"]\n<p>')
if SCHRIJF:
    schrijf_pagina(PID, p, raw, 'r134-snelkeuze')
else:
    print('Proefdraai: niets geschreven (gebruik --schrijf).')
