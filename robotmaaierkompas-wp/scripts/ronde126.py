#!/usr/bin/env python3
"""Ronde 126: /robotmaaier-test-consumentenbond/ (#13, live) één gerichte vervanging in de vette alinea "Kort: …" (tekst van
Mandy, letterlijk), via ronde88_lib.pas_toe (kopie vooraf, zoektekst precies 1x, status blijft). Opmaak (<strong style=
"font-weight: 700">) ongewijzigd. Gebruik: python3 scripts/ronde126.py [--schrijf]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe
SCHRIJF = '--schrijf' in sys.argv
OUD = ('Kort: de Consumentenbond testte bij onze controle op 5 oktober 2026 alleen gewone grasmaaiers, geen robotmaaiers. '
       'Test-Aankoop en Stiftung Warentest wel. Hieronder twee modellen met een hoge score in ons eigen model; daaronder de uitleg.')
NIEUW = ("Kort: op de Consumentenbond-pagina's over robotgrasmaaiers zagen wij bij onze controle op 2 december 2026 geen openbare "
         "lijst met geteste robotmaaiers; de testresultaten staan bij hen achter lidmaatschap. Test-Aankoop en Stiftung Warentest "
         "tonen wel openbare informatie over robotmaaiers. Hieronder twee modellen met een hoge score in ons eigen model; daaronder de uitleg.")
raw, meld = pas_toe(13, [(OUD, NIEUW, 'Vette alinea "Kort: …"')], SCHRIJF, 'r126')
if SCHRIJF:
    r = api('wp/v2/pages/13?context=edit&_fields=status,content')['content']['raw']
    print('nieuwe zin', r.count(NIEUW), 'x | oude zin', r.count(OUD), 'x | in de vette alinea:', r.count(f'<p><strong style="font-weight: 700">{NIEUW}</strong></p>') == 1)
    print('LiteSpeed:', api('rmk/v1/modellen', api('rmk/v1/modellen')['data'])['modellen'])
sys.exit(1 if meld else 0)
