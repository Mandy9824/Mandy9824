#!/usr/bin/env python3
"""Ronde 125: /robotmaaier-test-consumentenbond/ (#13, live) gerichte verplaatsing (opdracht Mandy), via ronde88_lib.pas_toe
(kopie vooraf, elke zoektekst precies 1x, status blijft publish). Geen herbouw.
1. Direct na het kopblok (titel, auteursregel; het thema zet de kopafbeelding daar) een nieuw blok: de vette alinea "Kort: …"
   (tekst van Mandy, letterlijk) en [rmk_snelkeuze model="M015,M002"]; de advertentieregel zet het thema er één keer boven.
2. De snelkeuze en de losse regel "Twee draadloze modellen met een hoge score in ons eigen model:" weg uit het hoofdartikel
   (na "Het korte antwoord"). Daarna blijft: inhoudsopgave, korte antwoord (ongewijzigd), eerlijkheidsblok, koopadvies met
   tabel, rest.
Gebruik:  python3 scripts/ronde125.py [--proef-concept | --schrijf]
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
KORT = ('Kort: de Consumentenbond testte bij onze controle op 5 oktober 2026 alleen gewone grasmaaiers, geen robotmaaiers. '
        'Test-Aankoop en Stiftung Warentest wel. Hieronder twee modellen met een hoge score in ons eigen model; daaronder de uitleg.')
SC = '[rmk_snelkeuze model="M015,M002"]\n'
SNEL = '<p>Twee draadloze modellen met een hoge score in ons eigen model:</p>\n' + SC
KOP_EIND = '</header>\n</div>\n<!-- /wp:html -->\n\n'
SPLIT = '<!-- wp:html -->\n<div class="rmk-container rmk-column rmk-column--narrow"><div class="rmk-split"'
BLOK = ('<!-- wp:html -->\n<div class="rmk-container rmk-block rmk-column rmk-column--narrow"><div class="rmk-prose">'
        f'<p><strong>{KORT}</strong></p>\n{SC}</div></div>\n<!-- /wp:html -->\n\n')
STAPPEN = [(KOP_EIND + SPLIT, KOP_EIND + BLOK + SPLIT, '1. Nieuw blok "Kort: …" met snelkeuze direct onder titel, auteursregel en kopafbeelding'),
           (R.VOOR + SNEL, R.VOOR, '2. Losse regel "Twee draadloze modellen …" en de snelkeuze weg na het korte antwoord')]

if __name__ == '__main__':
    raw = api(f'wp/v2/pages/{PID}?context=edit')['content']['raw']
    if PROEF:
        nieuw = raw
        for a, b, _ in STAPPEN:
            assert nieuw.count(a) == 1, _
            nieuw = nieuw.replace(a, b)
        t = api('wp/v2/pages', {'title': 'TIJDELIJK proef ronde 125 (wordt verwijderd)', 'status': 'draft', 'content': nieuw,
                                'featured_media': api(f'wp/v2/pages/{PID}?_fields=featured_media')['featured_media']})
        try:
            q = api(f'wp/v2/pages/{t["id"]}?context=edit')
            d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde125')
            os.makedirs(d, exist_ok=True)
            json.dump({'rendered': q['content']['rendered'], 'status': q['status']}, open(os.path.join(d, 'proef.json'), 'w'), ensure_ascii=False)
            print('tijdelijk concept', t['id'], q['status'], '-> weergave opgehaald')
        finally:
            req = urllib.request.Request(L.ROOT + f'wp/v2/pages/{t["id"]}?force=true', method='DELETE', headers={'Authorization': L._auth()})
            with urllib.request.urlopen(req, timeout=60) as r:
                print('tijdelijk concept definitief verwijderd:', json.load(r).get('deleted'))
        sys.exit(0)
    uit, meld = pas_toe(PID, STAPPEN, SCHRIJF, 'r125')
    if not SCHRIJF:
        sys.exit(1 if meld else 0)
    q = api(f'wp/v2/pages/{PID}?context=edit&_fields=status,content')
    r = q['content']['raw']
    ok = (q['status'] == 'publish' and r.count(KORT) == 1 and r.count(SC) == 1 and 'Twee draadloze modellen' not in r
          and r.index(KORT) < r.index('rmk-toc') < r.index('Het korte antwoord') < r.index('rmk-honesty') < r.index('snel-naar-ons-koopadvies'))
    print('status', q['status'], '| volgorde en elk blok precies 1x:', ok)
    print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))
    sys.exit(0 if ok else 1)
