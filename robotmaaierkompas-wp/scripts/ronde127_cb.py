#!/usr/bin/env python3
"""Ronde 127: /robotmaaier-test-consumentenbond/ (#13, live) twee gerichte vervangingen (opdracht Mandy, punt 1 en de tabelrij
van punt 2), via ronde88_lib.pas_toe (kopie vooraf, elke zoektekst precies 1x, status blijft). Teksten letterlijk van Mandy.
Gebruik: python3 scripts/ronde127_cb.py [--schrijf]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe
SCHRIJF = '--schrijf' in sys.argv
STAPPEN = [
    ("Kort: op de Consumentenbond-pagina's over robotgrasmaaiers zagen wij bij onze controle op 2 december 2026 geen openbare lijst met geteste robotmaaiers; de testresultaten staan bij hen achter lidmaatschap.",
     'Kort: op de Consumentenbond-pagina over robotgrasmaaiers stonden bij onze controle op 2 december 2026 alleen gewone grasmaaiers, geen robotmaaiers.',
     '1. Vette alinea, eerste zin'),
    ('<th scope="row">Consumentenbond (Nederland)</th><td>Bij onze controle op 5 oktober 2026 zagen we op hun website alleen tests van gewone grasmaaiers</td>',
     '<th scope="row">Consumentenbond (Nederland)</th><td>Bij onze controle op 5 oktober en 2 december 2026 zagen we op hun website alleen tests van gewone grasmaaiers</td>',
     '2. Tabelrij Consumentenbond'),
]
raw, meld = pas_toe(13, STAPPEN, SCHRIJF, 'r127')
if SCHRIJF:
    r = api('wp/v2/pages/13?context=edit&_fields=status,content')
    for oud, nieuw, wat in STAPPEN:
        print(f'  {wat}: nieuw {r["content"]["raw"].count(nieuw)}x, oud {r["content"]["raw"].count(oud)}x')
    print('status', r['status'], '| LiteSpeed:', api('rmk/v1/modellen', api('rmk/v1/modellen')['data'])['modellen'])
sys.exit(1 if meld else 0)
