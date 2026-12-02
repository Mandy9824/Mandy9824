#!/usr/bin/env python3
"""Ronde 128: Amazon-knop van M068 (Husqvarna Automower Aspire R6V) uit, zoals bij M050 (Worx WR165E): de
standaardaanbieding op Amazon.nl is van een partner (avantrado.shop), niet van Amazon zelf. Opdracht Mandy.
Alleen modellen[M068].amazon.knop true -> false via de dataroute; ASIN, Bol (ean, bol) en al het andere blijven gelijk,
anders schrijft het script niets. Gebruik: python3 scripts/ronde128_amazon.py [--schrijf]
"""
import copy, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
SCHRIJF = '--schrijf' in sys.argv
live = api('rmk/v1/modellen')['data']
nieuw = copy.deepcopy(live)
m = next(x for x in nieuw['modellen'] if x['id'] == 'M068')
print('M068 nu:', m['amazon'], '| bol aanwezig:', bool(m.get('bol')), '| ean', m.get('ean'))
if m.get('amazon') != {'asin': 'B0GMGZT5Q4', 'knop': True}:
    sys.exit('Onverwachte stand van amazon bij M068. Niets gewijzigd.')
m['amazon']['knop'] = False
verschil = [(a['id'], k) for a, b in zip(live['modellen'], nieuw['modellen']) for k in set(a) | set(b) if a.get(k) != b.get(k)]
gelijk = verschil == [('M068', 'amazon')] and {k: v for k, v in live.items() if k != 'modellen'} == {k: v for k, v in nieuw.items() if k != 'modellen'}
print('Alleen M068.amazon.knop verandert:', gelijk, verschil)
if not gelijk:
    sys.exit('Niets geschreven.')
if not SCHRIJF:
    sys.exit(0)
os.makedirs('backups', exist_ok=True)
pad = f'backups/modellen-voor-ronde128-{time.strftime("%Y%m%d-%H%M%S")}.json'
json.dump(live, open(pad, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Kopie:', pad)
print('Opgeslagen (leegt ook LiteSpeed):', api('rmk/v1/modellen', nieuw))
na = api('rmk/v1/modellen')['data']
print('Live gelijk aan bedoeld:', na == nieuw, '| M068 amazon:', next(x for x in na['modellen'] if x['id'] == 'M068')['amazon'])
