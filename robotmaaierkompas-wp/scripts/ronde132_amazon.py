#!/usr/bin/env python3
"""Ronde 132 (maandcontrole december, deel 1): Amazon-knop weg bij M004, M005, M007, M059, M048 en M050.
Opdracht Mandy 3-12-2026. Alleen modellen[X].amazon.knop true -> false via de dataroute; ASIN, Bol, Coolblue en al
het andere blijven gelijk, anders schrijft het script niets. M050 stond al op false (ronde 74).
De Amazon-knop op kaarten en in de snelkeuze komt uit dit veld, dus dit werkt op alle pagina's tegelijk.
Gebruik: python3 scripts/ronde132_amazon.py [--schrijf]
"""
import copy, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
SCHRIJF = '--schrijf' in sys.argv
IDS = ('M004', 'M005', 'M007', 'M059', 'M048', 'M050')
live = api('rmk/v1/modellen')['data']
nieuw = copy.deepcopy(live)
gewijzigd = []
for m in nieuw['modellen']:
    if m['id'] in IDS:
        print(m['id'], m['naam'], 'nu:', m.get('amazon'))
        if m.get('amazon', {}).get('knop'):
            m['amazon']['knop'] = False
            gewijzigd.append(m['id'])
verschil = sorted((a['id'], k) for a, b in zip(live['modellen'], nieuw['modellen']) for k in set(a) | set(b) if a.get(k) != b.get(k))
gelijk = verschil == sorted((i, 'amazon') for i in gewijzigd) and \
    {k: v for k, v in live.items() if k != 'modellen'} == {k: v for k, v in nieuw.items() if k != 'modellen'}
print('Knop uit bij:', gewijzigd, '| alleen amazon.knop verandert:', gelijk)
if not gelijk:
    sys.exit('Niets geschreven.')
if not SCHRIJF:
    sys.exit(0)
os.makedirs('backups', exist_ok=True)
pad = f'backups/modellen-voor-ronde132-{time.strftime("%Y%m%d-%H%M%S")}.json'
json.dump(live, open(pad, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Kopie:', pad)
print('Opgeslagen (leegt ook LiteSpeed):', api('rmk/v1/modellen', nieuw))
na = api('rmk/v1/modellen')['data']
print('Live gelijk aan bedoeld:', na == nieuw, {m['id']: m.get('amazon') for m in na['modellen'] if m['id'] in IDS})
