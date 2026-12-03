"""Ronde 133, punt 5: geluid in de iMOW-tabel op /stihl-robotmaaier/ (#22), schrijfwijze "58 gegarandeerd (56 gemeten)".

v6 (Bronnen, Stihl):
- M026 iMOW 3: "58 dB(A) (gegarandeerd geluidsvermogen); gemeten 56", handleiding iMOW 3.0/4.0 (0458-074-9601-A) par. 23.8.
- M028 iMOW 4: "58 dB(A) (gegarandeerd; gemeten 56)", dezelfde handleiding 0458-074 par. 23.8.
- M029 iMOW 4 EVO: "58 dB(A) (gegarandeerd; gemeten 56)", handleiding iMOW 3.0 EVO/4.0 EVO (0458-075-9601-A) par. 23.8,
  dezelfde bron als de iMOW 3 EVO (M027), die in ronde 132 al "58 gegarandeerd (56 gemeten)" kreeg.
Alle drie hebben in v6 een gegarandeerde waarde, dus ze krijgen dezelfde schrijfwijze. Zonder --schrijf: proefdraai.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, pagina, schrijf_pagina

PID = 22
STAPPEN = [
    ('<a href="#p-stihl-imow-3">iMOW 3</a></th><td>500 m²</td><td>40%</td><td>56 gemeten (58 gegarandeerd)</td>',
     '<a href="#p-stihl-imow-3">iMOW 3</a></th><td>500 m²</td><td>40%</td><td>58 gegarandeerd (56 gemeten)</td>'),
    ('<th scope="row">iMOW 4</th><td>1.000 m²</td><td>40%</td><td>56 gemeten</td>',
     '<th scope="row">iMOW 4</th><td>1.000 m²</td><td>40%</td><td>58 gegarandeerd (56 gemeten)</td>'),
    ('<th scope="row">iMOW 4 EVO</th><td>1.000 m²</td><td>45%</td><td>56 gemeten</td>',
     '<th scope="row">iMOW 4 EVO</th><td>1.000 m²</td><td>45%</td><td>58 gegarandeerd (56 gemeten)</td>'),
]


def main():
    p = pagina(PID)
    raw = p['content']['raw']
    for o, n in STAPPEN:
        c = raw.count(o)
        if c != 1:
            sys.exit(f'#{PID}: "{o[:70]}" {c} keer (verwacht 1). Niets geschreven.')
        raw = raw.replace(o, n)
    print(f'#{PID}: {len(STAPPEN)} rijen naar "58 gegarandeerd (56 gemeten)"')
    print('  nog "gemeten" eerst:', raw.count('<td>56 gemeten'))
    if SCHRIJF:
        schrijf_pagina(PID, p, raw, 'stihl')
    else:
        print('Proefdraai: niets geschreven (gebruik --schrijf).')


if __name__ == '__main__':
    main()
