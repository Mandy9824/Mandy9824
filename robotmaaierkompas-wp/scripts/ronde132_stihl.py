#!/usr/bin/env python3
"""Ronde 132 (maandcontrole december, deel 1): /stihl-robotmaaier/ (#22), twee gerichte wijzigingen MET DE HAND
(via ronde88_lib.pas_toe: kopie vooraf, elke zoektekst precies 1x, status blijft gelijk). Opdracht Mandy 3-12-2026.
2. Tabelrij iMOW 3 EVO, kolom Geluid: "56 gemeten (58 gegarandeerd)" -> "58 gegarandeerd (56 gemeten)".
   iMOW 4 en 4 EVO NIET gewijzigd: Excel v5 niet aangeleverd (zie BOUWLOGBOEK ronde 132).
3. M026 (iMOW 3): korte regel over het assortiment en de beschikbaarheid, direct na "Waarom deze" van de iMOW 3.
   Productbox blijft staan. Geen scores, rangposities of app-ratings gewijzigd.
Gebruik: python3 scripts/ronde132_stihl.py [--schrijf]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe

SCHRIJF = '--schrijf' in sys.argv
WAAROM3 = '<p><strong>Waarom deze:</strong> de instap in de iMOW-reeks voor tuinen tot 500 m², zonder mobiele verbinding.</p>'
REGEL3 = ('<p><strong>Beschikbaarheid:</strong> Stihl toont de iMOW 3 niet meer in zijn assortiment. '
          'Of je hem nog kunt kopen, verschilt per dealer.</p>')
STAPPEN = [
    ('<a href="#p-stihl-imow-3-evo">iMOW 3 EVO</a></th><td>500 m²</td><td>45%</td><td>56 gemeten (58 gegarandeerd)</td>',
     '<a href="#p-stihl-imow-3-evo">iMOW 3 EVO</a></th><td>500 m²</td><td>45%</td><td>58 gegarandeerd (56 gemeten)</td>',
     '2. Tabel, iMOW 3 EVO geluid'),
    (WAAROM3, WAAROM3 + '\n' + REGEL3, '3. iMOW 3 (M026) beschikbaarheid'),
]
raw, meld = pas_toe(22, STAPPEN, SCHRIJF, 'r132-stihl')
if not SCHRIJF:
    sys.exit(1 if meld else 0)
q = api('wp/v2/pages/22?context=edit&_fields=status,content')['content']['raw']
print('nieuw 1x:', [q.count(n) for _, n, _ in STAPPEN], '| regel iMOW 3 1x:', q.count(REGEL3))
print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))
