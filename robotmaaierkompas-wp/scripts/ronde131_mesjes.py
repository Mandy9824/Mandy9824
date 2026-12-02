#!/usr/bin/env python3
"""Ronde 131: /robotmaaier-mesjes/ (#236, live) alleen de tabel in "Originele mesjes kopen" vervangen door die uit
mesjes-koopblok_2.md (Mandy): kolommen Merk, Kopen, Aantal, "Set en geschikt voor volgens de winkel". Kop, uitlegalinea en
"Wat we niet hebben opgenomen" gecontroleerd gelijk aan versie 1 (live). Omzetting zoals ronde129_mesjes.py.
Via ronde88_lib.pas_toe (kopie vooraf, zoektekst precies 1x, status blijft). Gebruik: python3 scripts/ronde131_mesjes.py [--schrijf]
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe
import ronde129_mesjes as M

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde129')
V1 = M.blok(open(os.path.join(D, 'mesjes-koopblok_1.md'), encoding='utf-8').read()).strip().split('\n')
V2 = M.blok(open(os.path.join(D, 'mesjes-koopblok_2.md'), encoding='utf-8').read()).strip().split('\n')
assert len(V1) == len(V2) == 4 and V1[0] == V2[0] and V1[1] == V2[1] and V1[3] == V2[3], 'kop, uitleg of slotalinea verschilt'
ids = lambda s: re.findall(r'\[rmk_mesjesknop winkel="(\w+)" id="(\w+)"\]', s)
assert ids(V1[2]) == ids(V2[2]) and len(ids(V2[2])) == 9, 'productnummers of volgorde verschillen'
STAPPEN = [(V1[2], V2[2], 'Tabel: Merk, Kopen, Aantal, Set en geschikt voor volgens de winkel')]
if __name__ == '__main__':
    SCHRIJF = '--schrijf' in sys.argv
    _, meld = pas_toe(236, STAPPEN, SCHRIJF, 'r131')
    if SCHRIJF:
        r = api('wp/v2/pages/236?context=edit&_fields=status,content')['content']['raw']
        print(f'  tabel: nieuw {r.count(V2[2])}x, oud {r.count(V1[2])}x | uitleg {r.count(V2[1])}x, kop {r.count(V2[0])}x, slot {r.count(V2[3])}x')
        print('  productnummers:', ids(r))
        print('LiteSpeed:', api('rmk/v1/modellen', api('rmk/v1/modellen')['data'])['modellen'])
    sys.exit(1 if meld else 0)
