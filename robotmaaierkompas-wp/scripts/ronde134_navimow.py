"""Ronde 134, punt 2: /segway-navimow-robotmaaier/ (#264), de zin "voor tuinen tot 1.000 m² naar de i210 LiDAR Pro".

Opdracht: de i206 AWD (M002) noemen als v7 zegt dat die geschikt is voor 1.000 m². v7 (Modellen, max. tuingrootte):
M002 600 m², dus niet geschikt. Het best geschikte Navimow-model met een knop: M017 i220 LiDAR Pro (LiDAR zoals de i210
Pro, tot 2.000 m²; v7 Maandcontrole: Bol op voorraad, verkoper bol, 2.119; Bol-ronde site "ok"). De X420 (Bol alleen
via een partner, Coolblue uitverkocht) en de i205 AWD (500 m², geen Bol/Coolblue) niet. Zonder --schrijf: proefdraai.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, pagina, schrijf_pagina, arg

PID = 264
OUD = ('Kort gezegd: voor tuinen tot 600 m² kijk je naar de i205 en i206 AWD, voor tuinen tot 1.000 m² naar de i210 LiDAR Pro, '
       'en voor 2.000 m² en steile hellingen naar de i220 LiDAR Pro of de X420.')
NIEUW = ('Kort gezegd: voor tuinen tot 600 m² kijk je naar de i205 en i206 AWD. Voor een tuin van 1.000 m² met veel obstakels '
         'is de i220 LiDAR Pro (tot 2.000 m²) nu het passende model, want de i210 LiDAR Pro loopt uit. Voor 2.000 m² en '
         'steile hellingen kijk je naar de i220 LiDAR Pro of de X420.')


def main():
    v7 = json.load(open(arg('--v7')))
    v7 = {m['id']: m for m in (v7['modellen'] if isinstance(v7, dict) else v7)}
    opp = lambda i: (v7[i]['specs'].get('max_tuingrootte_m2') or {}).get('waarde')
    print('v7 max. tuingrootte: M002', opp('M002'), '| M017', opp('M017'), '| M018', opp('M018'), '| M016', opp('M016'))
    if opp('M002') is not None and opp('M002') >= 1000:
        sys.exit('v7 zegt dat de i206 AWD geschikt is voor 1.000 m²: dit script is daarvoor niet bedoeld.')
    b = api('rmk/v1/bol-status')['modellen'].get('M017', {})
    print('Bol-ronde M017:', b.get('uitkomst'), b.get('verkoper'), b.get('prijs'), 'op de site:', b.get('op_de_site'))
    if b.get('uitkomst') != 'ok' or not b.get('op_de_site'):
        sys.exit('M017 heeft geen werkende Bol-knop; niets geschreven.')
    p = pagina(PID)
    raw = p['content']['raw']
    if raw.count(OUD) != 1:
        sys.exit(f'Zin {raw.count(OUD)} keer gevonden.')
    raw = raw.replace(OUD, NIEUW)
    print(f'#{PID}: zin vervangen')
    if SCHRIJF:
        schrijf_pagina(PID, p, raw, 'r134-navimow')
    else:
        print('Proefdraai: niets geschreven (gebruik --schrijf).')


if __name__ == '__main__':
    main()
