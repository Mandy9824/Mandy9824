#!/usr/bin/env python3
"""Ronde 127: winkelgegevens voor M067 (Husqvarna Automower 312V: Bol) en M068 (Husqvarna Automower Aspire R6V: Bol en
Amazon) uit robotmaaierkompas_modeldata_v3.xlsx in de live modelgegevens, via de dataroute. Opdracht Mandy (2-12-2026).
- Omzetting met dezelfde functies als scripts/excel_naar_json.py (bol_velden: "ean" en "bol" {product_url, afbeelding};
  amazon_velden: "amazon" {asin, knop}). Geen prijzen, verkopers, titels of beoordelingen.
- Eerst per Bol-rij: de Bol-producttitel moet het modelnummer bevatten (312V, Aspire R6V); zo niet: niets toevoegen.
- M068 Amazon: het blad zegt "Knop: nog niet beslist (Mandy kiest)"; Mandy koos in de opdracht "Bol en Amazon": knop true.
- Alleen ean/bol/amazon van M067 en M068 veranderen; alle andere velden, modellen en algemene velden blijven gelijk,
  anders schrijft het script niets. Met --schrijf: kopie in backups/, opslaan, controle, daarna een Bol-ronde (prijzen).
Gebruik:  python3 scripts/ronde127_winkels.py <v3.xlsx> [--schrijf]
"""
import copy, json, os, re, sys, time
import openpyxl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from excel_naar_json import bol_velden, amazon_velden, kolom

SCHRIJF = '--schrijf' in sys.argv
XLSX = next(a for a in sys.argv[1:] if a.endswith('.xlsx'))
DOEL = {'M067': {'bol': True, 'amazon': False, 'nummer': '312V'}, 'M068': {'bol': True, 'amazon': True, 'nummer': 'Aspire R6V'}}

wb = openpyxl.load_workbook(XLSX, data_only=True)
def blad(naam):
    rijen = list(wb[naam].iter_rows(values_only=True))
    kop = [str(k or '') for k in rijen[0]]
    return {str(r[0]).strip(): dict(zip(kop, r)) for r in rijen[1:] if r and r[0]}
bol, amazon = blad('Bol'), blad('Amazon')
live = api('rmk/v1/modellen')['data']
nieuw = copy.deepcopy(live)
meld, rapport = [], {}
for m in nieuw['modellen']:
    mid = m['id']
    if mid not in DOEL:
        continue
    d = DOEL[mid]
    titel = str(kolom(bol.get(mid, {}), 'Bol-producttitel') or '')
    print(f'{mid} {m["naam"]}: Bol-titel "{titel[:90]}"')
    if d['nummer'].lower().replace(' ', '') not in titel.lower().replace(' ', ''):
        meld.append(f'{mid}: Bol-titel bevat het modelnummer "{d["nummer"]}" niet. Niets toegevoegd.')
        continue
    for k in ('ean', 'bol', 'amazon'):
        if m.get(k) not in (None, {}):
            meld.append(f'{mid}: {k} is al gevuld ({m.get(k)}).')
    bv = bol_velden(bol.get(mid), rapport, mid)
    if not bv['bol']:
        meld.append(f'{mid}: Bol-rij ongeldig ({rapport}).')
        continue
    m['ean'], m['bol'] = bv['ean'], bv['bol']
    print(f'   ean {m["ean"]} | bol {json.dumps(m["bol"], ensure_ascii=False)}')
    if d['amazon']:
        av = amazon_velden(amazon.get(mid), rapport, mid)
        if not av:
            meld.append(f'{mid}: geen geldige ASIN in het blad Amazon.')
            continue
        av['amazon']['knop'] = True  # keuze Mandy (blad: "nog niet beslist")
        m['amazon'] = av['amazon']
        print(f'   amazon {m["amazon"]} (blad Knop: "{kolom(amazon[mid], "Knop")}" -> keuze Mandy: true)')
gelijk = all(a == b if a['id'] not in DOEL else {k: v for k, v in a.items() if k not in ('ean', 'bol', 'amazon')} == {k: v for k, v in b.items() if k not in ('ean', 'bol', 'amazon')}
             for a, b in zip(live['modellen'], nieuw['modellen'])) and {k: v for k, v in live.items() if k != 'modellen'} == {k: v for k, v in nieuw.items() if k != 'modellen'}
print('Alleen ean/bol/amazon van M067 en M068 veranderen:', gelijk)
for x in meld:
    print('  - ' + x)
if meld or not gelijk:
    sys.exit('Niets geschreven.' if SCHRIJF else 1)
if not SCHRIJF:
    sys.exit(0)
os.makedirs('backups', exist_ok=True)
pad = f'backups/modellen-voor-ronde127-{time.strftime("%Y%m%d-%H%M%S")}.json'
json.dump(live, open(pad, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Kopie:', pad)
print('Opgeslagen:', api('rmk/v1/modellen', nieuw))
na = api('rmk/v1/modellen')['data']
print('Live na opslaan gelijk aan bedoeld:', na == nieuw, '| modellen:', len(na['modellen']))
print('Bol-ronde (prijzen ophalen):', json.dumps(api('rmk/v1/bol-ronde', {}), ensure_ascii=False)[:300])
