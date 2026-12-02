#!/usr/bin/env python3
"""Ronde 130: /robotmaaier-mesjes/ (#236, live) blok "Originele mesjes kopen" vervangen door mesjes-koopblok_1.md (Mandy):
alleen de uitlegalinea (één extra zin) en de tabel (vier kolommen: Merk en set, Kopen, Aantal, Geschikt voor volgens de winkel).
Kop en de alinea "Wat we niet hebben opgenomen" blijven gelijk (gecontroleerd). Omzetting md -> HTML zoals ronde129_mesjes.py.
Via ronde88_lib.pas_toe (kopie vooraf, elke zoektekst precies 1x, status blijft). Gebruik: python3 scripts/ronde130_mesjes.py [--schrijf]
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe
import ronde129_mesjes as M

OUD = M.BLOK.strip().split('\n')
NIEUW = M.blok(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde129', 'mesjes-koopblok_1.md'), encoding='utf-8').read()).strip().split('\n')
assert len(OUD) == len(NIEUW) == 4, (len(OUD), len(NIEUW))
assert OUD[0] == NIEUW[0] and OUD[3] == NIEUW[3], 'kop of slotalinea verschilt; dan is dit geen gerichte vervanging'
ids = lambda s: re.findall(r'\[rmk_mesjesknop winkel="(\w+)" id="(\w+)"\]', s)
assert ids(OUD[2]) == ids(NIEUW[2]) and len(ids(NIEUW[2])) == 9, 'productnummers of volgorde verschillen'
STAPPEN = [(OUD[1], NIEUW[1], 'Uitlegalinea: zin over partnerwinkels erbij'),
           (OUD[2], NIEUW[2], 'Tabel: vier kolommen, Kopen als tweede kolom')]
if __name__ == '__main__':
    SCHRIJF = '--schrijf' in sys.argv
    _, meld = pas_toe(236, STAPPEN, SCHRIJF, 'r130')
    if SCHRIJF:
        r = api('wp/v2/pages/236?context=edit&_fields=status,content')['content']['raw']
        for oud, nieuw, wat in STAPPEN:
            print(f'  {wat}: nieuw {r.count(nieuw)}x, oud {r.count(oud)}x')
        print('  productnummers in de pagina:', ids(r))
        print('LiteSpeed:', api('rmk/v1/modellen', api('rmk/v1/modellen')['data'])['modellen'])
    sys.exit(1 if meld else 0)
