#!/usr/bin/env python3
"""Ronde 125 vervolg: de nieuwe alinea "Kort: …" op #13 echt vet (font-weight 700 op die ene <strong>). Oorzaak: body heeft
font-weight 300 (hoofdthema), dus <strong> ("bolder") wordt 400 en ziet er niet vet uit; dat geldt sitebreed en blijft hier
ongewijzigd. Via ronde88_lib.pas_toe (kopie vooraf, zoektekst precies 1x). Gebruik: python3 scripts/ronde125_vet.py [--schrijf]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe
import ronde125 as Q
SCHRIJF = '--schrijf' in sys.argv
OUD = f'<p><strong>{Q.KORT}</strong></p>'
NIEUW = f'<p><strong style="font-weight: 700">{Q.KORT}</strong></p>'
raw, meld = pas_toe(13, [(OUD, NIEUW, 'Alinea "Kort: …" vet (font-weight 700)')], SCHRIJF, 'r125vet')
if SCHRIJF:
    r = api('wp/v2/pages/13?context=edit&_fields=status,content')
    print('status', r['status'], '| nieuw 1x, oud 0x:', r['content']['raw'].count(NIEUW) == 1 and r['content']['raw'].count(OUD) == 0)
    print('LiteSpeed:', api('rmk/v1/modellen', api('rmk/v1/modellen')['data'])['modellen'])
sys.exit(1 if meld else 0)
