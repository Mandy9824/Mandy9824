"""Ronde 134, punt 1: "Onze keuze" voor de tuin tot 1.000 m² met veel obstakels op /beste-robotmaaier/ (#10).

Volgorde van Mandy: M005, dan M004; het eerste model met een echte Bol- of Coolblue-knop. M005 Mova LiDAX Ultra 1200:
v7 Maandcontrole 03-12 "Op voorraad, partner quadcopter-shop (949)" bij Bol, en de Bol-ronde van de site geeft "ok"
(het script controleert dat). Dus M005. M005 staat ook al als keuze bij "Veel obstakels, zonder antenne, tot 1.200 m²".
- Tabel: rij "Tuin tot ongeveer 1.000 m² met veel obstakels, zonder antenne" -> Mova LiDAX Ultra 1200, 80,5; tabel weer
  aflopend op score.
- Kop, kaart (M005, eigen id) en "Waarom deze" in plaats van M015. Intro: "acht modellen" -> "zeven modellen voor acht
  situaties". Bronnenblok van de i210 LiDAR Pro weg (model staat niet meer op de pagina).
Zonder --schrijf: proefdraai.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, pagina, schrijf_pagina, blokken, tekst, score, fmt
from ronde133_m015 import sorteer_keuzetabel

PID = 10
ID = 'p-mova-lidax-ultra-1200-tot-1000'


def main():
    b = api('rmk/v1/bol-status')['modellen']
    kandidaat = None
    for mid in ('M005', 'M004'):
        m = next(x for x in api('rmk/v1/modellen')['data']['modellen'] if x['id'] == mid)
        bol = b.get(mid, {}).get('uitkomst') == 'ok' and b[mid].get('op_de_site') and m.get('bol')
        print(f'{mid}: Bol-ronde {b.get(mid, {}).get("uitkomst")} ({b.get(mid, {}).get("verkoper")}, {b.get(mid, {}).get("prijs")}), score {fmt(score(m))}')
        if bol:
            kandidaat = m; break
    if not kandidaat or kandidaat['id'] != 'M005':
        sys.exit('Verwacht M005 met een Bol-knop; niets geschreven.')
    sc = fmt(score(kandidaat))

    p = pagina(PID)
    raw = p['content']['raw']
    i = raw.index('id="p-mova-lidax-ultra-1200"')
    a = raw.rindex('<article', 0, i); z = raw.index('</article>', i) + len('</article>')
    kaart = raw[a:z].replace('p-mova-lidax-ultra-1200', ID)
    assert kaart.count(ID) == 2 and 'data-model="M005"' in kaart
    i = raw.index('data-model="M015"')
    a15 = raw.rindex('<article', 0, i); z15 = raw.index('</article>', i) + len('</article>')
    oud_kaart = raw[a15:z15]
    stappen = [
        ('<td><a href="#p-segway-navimow-i210-lidar-pro">Segway Navimow i210 LiDAR Pro</a></td><td>94,5</td>',
         f'<td><a href="#{ID}">Mova LiDAX Ultra 1200</a></td><td>{sc}</td>'),
        ('<h3>Tuin tot 1.000 m² met veel obstakels: Segway Navimow i210 LiDAR Pro</h3>',
         '<h3>Tuin tot 1.000 m² met veel obstakels: Mova LiDAX Ultra 1200</h3>'),
        (oud_kaart, kaart),
        ('<p><strong>Waarom deze:</strong> een van de hoogste functiescores in onze selectie: LiDAR met camera en netwerk-RTK voor '
         'tuinen tot 1.000 m², helling 55% volgens de handleiding en een optilsensor die het mes stopt. Let op de kosten van 4G na het eerste jaar.</p>',
         '<p><strong>Waarom deze:</strong> LiDAR met camera, zonder antenne of RTK, en volgens de fabrikant geschikt voor tuinen '
         'tot 1.200 m² en 45% helling, dus met ruimte voor een tuin van 1.000 m². Voor GPS-tracking heb je de losse link-module '
         'nodig. De Segway Navimow i210 LiDAR Pro, die hier eerst stond, loopt uit.</p>'),
        ('Daarom kiezen we niet één winnaar maar acht modellen, elk voor een andere situatie,',
         'Daarom kiezen we niet één winnaar maar zeven modellen voor acht situaties,'),
    ]
    for o, n in stappen:
        c = raw.count(o)
        if c != 1:
            sys.exit(f'"{tekst(o)[:70]}" {c} keer (verwacht 1). Niets geschreven.')
        raw = raw.replace(o, n)
    raw = sorteer_keuzetabel(raw)
    bl = blokken(raw)
    k = [j for j, x in enumerate(bl) if x[2] == 'html' and tekst(raw[x[0]:x[1]]) == 'Segway Navimow i210 LiDAR Pro']
    if len(k) != 1 or bl[k[0] + 1][2] != 'group':
        sys.exit('Bronnenblok i210 LiDAR Pro niet eenduidig.')
    weg = raw[bl[k[0]][0]:bl[k[0] + 1][1]]
    raw = raw[:bl[k[0]][0]] + raw[bl[k[0] + 1][1]:].lstrip('\n')
    print(f'#{PID}: tabelrij, kop, kaart, Waarom, intro; bronnenblok i210 LiDAR Pro weg ({weg.count("<li>")} bronnen)')
    print('  nog "i210" op de pagina:', [tekst(raw[m.start() - 60:m.start() + 40]) for m in re.finditer('i210', raw)])
    print('  data-model M005:', raw.count('data-model="M005"'), '| M015:', raw.count('data-model="M015"'))
    if SCHRIJF:
        schrijf_pagina(PID, p, raw, 'r134-keuze')
    else:
        print('Proefdraai: niets geschreven (gebruik --schrijf).')


if __name__ == '__main__':
    main()
