#!/usr/bin/env python3
"""Ronde 124: /robotmaaier-test-consumentenbond/ (#13, live) volgorde aanpassen (opdracht Mandy). Alleen verplaatsen, geen
herbouw, tekst van elk blok precies gelijk; via ronde88_lib.pas_toe (kopie vooraf, elke zoektekst precies 1x, status blijft).
Nieuwe volgorde: titel en auteursregel (en kopafbeelding) zoals nu; "Het korte antwoord"; "Twee draadloze modellen …" met
[rmk_snelkeuze model="M015,M002"] (advertentieregel erboven via het thema); het eerlijkheidsblok; "Snel naar ons koopadvies"
met de tabel; de rest ongewijzigd.
1. Het eerlijkheidsblok (wp:group rond <aside class="rmk-honesty">) weg op zijn oude plek.
2. In het hoofdartikel: na het korte antwoord eerst de snelkeuze-regel en de shortcode, dan hetzelfde <aside class="rmk-honesty">
   (ongewijzigd), dan het kopje met de tabel (zonder de snelkeuze erachter).
Gebruik:  python3 scripts/ronde124.py [--proef-concept | --schrijf]
  --proef-concept: nieuwe inhoud in een TIJDELIJK concept met dezelfde uitgelichte afbeelding (kopafbeelding), weergave naar
                   scripts/ronde124/proef.json, concept daarna definitief verwijderd.
"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import affiliate_teksten_lib as L
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe
import ronde123 as R

SCHRIJF = '--schrijf' in sys.argv
PROEF = '--proef-concept' in sys.argv and not SCHRIJF
PID = 13
SNEL = '<p>Twee draadloze modellen met een hoge score in ons eigen model:</p>\n[rmk_snelkeuze model="M015,M002"]\n'
assert R.BLOK.endswith(SNEL)
TABEL = R.BLOK[:-len(SNEL)]  # kopje "Snel naar ons koopadvies", intro en tabel, eindigt op '</div>\n'
GROEP_BEGIN = '<!-- wp:group {"className":"rmk-container rmk-block rmk-column rmk-column\\u002d\\u002dnarrow","layout":{"type":"default"}} -->\n'
GROEP_EIND = '<!-- /wp:group -->\n\n'

raw = api(f'wp/v2/pages/{PID}?context=edit')['content']['raw']
a = raw.find('<aside class="rmk-honesty"')
ASIDE = raw[a:raw.index('</aside>', a) + len('</aside>')]
g0 = raw.rfind(GROEP_BEGIN, 0, a)
GROEP = raw[g0:raw.index(GROEP_EIND, a) + len(GROEP_EIND)]
assert raw.count(ASIDE) == 1 and raw.count(GROEP) == 1 and GROEP.count('<aside') == 1 and len(GROEP) < len(ASIDE) + 400, 'eerlijkheidsblok niet eenduidig'
OUD = R.VOOR + TABEL + SNEL + R.ANKER
NIEUW = R.VOOR + SNEL + ASIDE + '\n' + TABEL + R.ANKER
STAPPEN = [(GROEP, '', '1. Eerlijkheidsblok weg van de oude plek (boven de inhoudsopgave)'),
           (OUD, NIEUW, '2. Na het korte antwoord: snelkeuze, eerlijkheidsblok, kopje met tabel')]

if PROEF:
    nieuw = raw.replace(GROEP, '').replace(OUD, NIEUW)
    t = api('wp/v2/pages', {'title': 'TIJDELIJK proef ronde 124 (wordt verwijderd)', 'status': 'draft', 'content': nieuw,
                            'featured_media': api(f'wp/v2/pages/{PID}?_fields=featured_media')['featured_media']})
    try:
        q = api(f'wp/v2/pages/{t["id"]}?context=edit')
        os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde124'), exist_ok=True)
        json.dump({'rendered': q['content']['rendered'], 'status': q['status']},
                  open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde124', 'proef.json'), 'w'), ensure_ascii=False)
        print('tijdelijk concept', t['id'], q['status'], '-> weergave opgehaald')
    finally:
        req = urllib.request.Request(L.ROOT + f'wp/v2/pages/{t["id"]}?force=true', method='DELETE', headers={'Authorization': L._auth()})
        with urllib.request.urlopen(req, timeout=60) as r:
            print('tijdelijk concept definitief verwijderd:', json.load(r).get('deleted'))
    sys.exit(0)

uit, meld = pas_toe(PID, STAPPEN, SCHRIJF, 'r124')
if not SCHRIJF:
    sys.exit(1 if meld else 0)
q = api(f'wp/v2/pages/{PID}?context=edit&_fields=status,content')
r = q['content']['raw']
ok = (q['status'] == 'publish' and r.count(ASIDE) == 1 and r.count(SNEL) == 1 and r.count(TABEL) == 1 and r.count(NIEUW) == 1
      and r.index(SNEL) < r.index(ASIDE) < r.index(TABEL) and GROEP not in r)
print('status', q['status'], '| volgorde en elk blok precies 1x:', ok)
print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))
sys.exit(0 if ok else 1)
