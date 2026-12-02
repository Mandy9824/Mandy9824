#!/usr/bin/env python3
"""Ronde 120: /robotmaaier-in-de-regen/ (#590, concept) zes gerichte vervangingen (opdracht Mandy), via ronde88_lib.pas_toe:
kopie vooraf, elke zoektekst precies 1x, status blijft gelijk (concept). Publiceert niets.
Let op: daarna wijkt #590 af van scripts/ronde119/regen.json; niet opnieuw bouwen zonder deze zes wijzigingen in de md.
Daarna: controle dat elke nieuwe tekst precies 1x en elke oude 0x voorkomt, en LiteSpeed legen via de dataroute.
Gebruik:  python3 scripts/ronde120.py            (proefdraai, schrijft niets)
          python3 scripts/ronde120.py --schrijf
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe

SCHRIJF = '--schrijf' in sys.argv
STAPPEN = [
    ('<th scope="row">Navimow i105E</th><td>Niet vermeld</td><td>Niet gevonden</td><td>Niet gevonden</td><td>Niet gevonden</td></tr>',
     '<th scope="row">Navimow i105E</th><td>Niet vermeld</td><td>Niet vermeld</td><td>Niet genoemd</td><td>Niet vermeld</td></tr>',
     '1. Regentabel, rij Navimow i105E'),
    ('<th scope="row">Eufy C15 en C15 Solo</th><td>Ja</td><td>Niet gevonden</td><td>Niet gevonden</td><td>Niet gevonden</td></tr>',
     '<th scope="row">Eufy C15 en C15 Solo</th><td>Ja</td><td>Niet vermeld</td><td>Niet genoemd</td><td>Niet vermeld</td></tr>',
     '2. Regentabel, rij Eufy C15 en C15 Solo'),
    ('Bij de rest staat het niet in de handleiding.',
     'Bij de rest noemt de handleiding het niet, of hebben we geen handleiding gevonden (Cramer, Zoef Teun en de Worx WR365E, WR312E en WR342E).',
     '3. FAQ Wat doet een robotmaaier als het gaat regenen?'),
    ('Bij de Worx WR365E spreken de bronnen elkaar tegen (IPX5 tegenover mogelijk IPX6), dus daar noemen we geen klasse.',
     'Voor de Worx WR365E hebben we geen eigen bron met een IP-klasse (de handleiding van de WR303E noemt IPX5), dus daar noemen we geen klasse.',
     '4a. Wat we nog niet weten, WR365E'),
    ('Niet vastgesteld: de bronnen spreken elkaar tegen',
     'Niet vastgesteld: geen eigen bron voor dit model',
     '4b. IP-tabel, WR365E'),
    ('die moet op een plek met bescherming tegen zon en regen en goede luchtstroming; bij de Automower 105, 305, 305E en 310E staat het als "in een gebied met een dak"',
     'die moet op een plek met bescherming tegen zon en regen staan; bij de Automower 105 en 305 staat het als "in een gebied met een dak"',
     '5. Laadstation, rij Husqvarna'),
    ('Mova en Ecovacs (instelbaar). De Dreame',
     'Mova LiDAX Ultra en ViAX 500 en Ecovacs (instelbaar). De Dreame',
     '6. Welke regenvoorkeur, eerste rij'),
]

raw, meld = pas_toe(590, STAPPEN, SCHRIJF, 'r120')
if not SCHRIJF:
    sys.exit(1 if meld else 0)
q = api('wp/v2/pages/590?context=edit&_fields=status,content')
ok = q['status'] == 'draft'
for oud, nieuw, wat in STAPPEN:
    n_nieuw, n_oud = q['content']['raw'].count(nieuw), q['content']['raw'].count(oud)
    print(f'  {wat}: nieuwe tekst {n_nieuw}x, oude tekst {n_oud}x')
    ok &= n_nieuw == 1 and n_oud == 0
print('status', q['status'], '| alle nieuwe teksten precies 1x, oude 0x:', ok)
print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))
sys.exit(0 if ok else 1)
