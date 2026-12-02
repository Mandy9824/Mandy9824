#!/usr/bin/env python3
"""Ronde 127: op /stihl-robotmaaier/ (#22) en /husqvarna-robotmaaier/ (#20), beide live, een gerichte invoeging (opdracht
Mandy) via ronde88_lib.pas_toe (kopie vooraf, anker precies 1x, status blijft): direct onder de eerste alinea ("Het korte
antwoord") de regel "Een alternatief dat je direct kunt bestellen:" met [rmk_snelkeuze model="M015,M002"]
(md: {{snelkeuze model=M015,M002}}). De advertentieregel zet het thema één keer per pagina boven de eerste winkelknop.
Gebruik:  python3 scripts/ronde127_merk.py [--proef-concept | --schrijf]
"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import affiliate_teksten_lib as L
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe

SCHRIJF = '--schrijf' in sys.argv
PROEF = '--proef-concept' in sys.argv and not SCHRIJF
REGEL = '<p>Een alternatief dat je direct kunt bestellen:</p>\n[rmk_snelkeuze model="M015,M002"]\n'
PAGINAS = {22: 'stihl-robotmaaier', 20: 'husqvarna-robotmaaier'}
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde127')


def stappen(raw):
    i = raw.index('<p><strong>Het korte antwoord.</strong>')
    eind = raw.index('</p>\n', i) + len('</p>\n')
    alinea = raw[i:eind]
    assert raw.count(alinea) == 1 and alinea.count('<p') == 1, 'eerste alinea niet eenduidig'
    return [(alinea, alinea + REGEL, 'Onder "Het korte antwoord": regel en snelkeuze M015, M002')]


ok = True
for pid, slug in PAGINAS.items():
    p = api(f'wp/v2/pages/{pid}?context=edit')
    raw = p['content']['raw']
    if 'rmk_snelkeuze' in raw:
        sys.exit(f'#{pid}: staat al een snelkeuze op. Niets gewijzigd.')
    st = stappen(raw)
    if PROEF:
        t = api('wp/v2/pages', {'title': f'TIJDELIJK proef ronde 127 {slug} (wordt verwijderd)', 'status': 'draft',
                                'content': raw.replace(st[0][0], st[0][1]), 'featured_media': p['featured_media']})
        try:
            q = api(f'wp/v2/pages/{t["id"]}?context=edit')
            os.makedirs(D, exist_ok=True)
            json.dump({'rendered': q['content']['rendered']}, open(os.path.join(D, f'proef-{slug}.json'), 'w'), ensure_ascii=False)
            print(f'#{pid}: tijdelijk concept {t["id"]} {q["status"]} -> weergave opgehaald')
        finally:
            req = urllib.request.Request(L.ROOT + f'wp/v2/pages/{t["id"]}?force=true', method='DELETE', headers={'Authorization': L._auth()})
            with urllib.request.urlopen(req, timeout=60) as r:
                print('   tijdelijk concept definitief verwijderd:', json.load(r).get('deleted'))
        continue
    _, meld = pas_toe(pid, st, SCHRIJF, f'r127-{slug}')
    ok &= not meld
    if SCHRIJF:
        r = api(f'wp/v2/pages/{pid}?context=edit&_fields=status,content')['content']['raw']
        goed = r.count(REGEL) == 1 and r.index('Het korte antwoord') < r.index(REGEL)
        print(f'   #{pid}: regel en snelkeuze precies 1x, direct na het korte antwoord: {goed}')
        ok &= goed
if SCHRIJF:
    print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data'])['modellen'])
sys.exit(0 if ok else 1)
