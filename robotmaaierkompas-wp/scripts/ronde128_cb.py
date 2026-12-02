#!/usr/bin/env python3
"""Ronde 128: /robotmaaier-test-consumentenbond/ (#13, live) vier gerichte vervangingen (opdracht Mandy): de herhaalde
controle van de Consumentenbond op 2 december 2026 vermelden. Via ronde88_lib.pas_toe (kopie vooraf, elke zoektekst
precies 1x, status blijft). Gebruik: python3 scripts/ronde128_cb.py [--schrijf]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe
SCHRIJF = '--schrijf' in sys.argv
STAPPEN = [
    ('<p>Op 5 oktober 2026 konden we op consumentenbond.nl geen robotmaaiertest vinden,',
     '<p>Op 5 oktober en opnieuw op 2 december 2026 konden we op consumentenbond.nl geen robotmaaiertest vinden,',
     '(a) Wat is de beste robotmaaier volgens de Consumentenbond?'),
    ('Wij konden bij onze controle op 5 oktober 2026 alleen tests van gewone grasmaaiers vinden.',
     'Wij konden bij onze controle op 5 oktober en opnieuw op 2 december 2026 alleen tests van gewone grasmaaiers vinden.',
     '(b) FAQ Heeft de Consumentenbond een robotmaaier test?'),
    ('Consumentenbond: grasmaaiers (consumentenbond.nl)</a><div class="rmk-sources__meta"><span class="rmk-chip">Onafhankelijke organisatie</span><span>bekeken op 5 oktober 2026</span>',
     'Consumentenbond: grasmaaiers (consumentenbond.nl)</a><div class="rmk-sources__meta"><span class="rmk-chip">Onafhankelijke organisatie</span><span>bekeken op 5 oktober en 2 december 2026</span>',
     '(c) Bronregel Consumentenbond'),
    ("Gebaseerd op openbare pagina's van de genoemde organisaties, bekeken op 5 oktober 2026.</strong>",
     "Gebaseerd op openbare pagina's van de genoemde organisaties, bekeken op 5 oktober 2026 (de Consumentenbond ook op 2 december 2026).</strong>",
     '(d) Eerlijkheidsblok'),
]
raw, meld = pas_toe(13, STAPPEN, SCHRIJF, 'r128')
if SCHRIJF:
    r = api('wp/v2/pages/13?context=edit&_fields=status,content')
    for oud, nieuw, wat in STAPPEN:
        print(f'  {wat}: nieuw {r["content"]["raw"].count(nieuw)}x, oud {r["content"]["raw"].count(oud)}x')
    print('status', r['status'])
sys.exit(1 if meld else 0)
