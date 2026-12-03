"""Ronde 134, punt 5: /robotmaaier-zonder-draad/ (#11): H1 en antwoordzin boven de snelkeuze korter, zodat de eerste
winkelknop op 390 px binnen 1,9 scherm begint. De paginatitel (en dus de meta-titel; Yoast-titel is leeg) blijft gelijk.
Vooraf gesimuleerd in de live pagina (Playwright, iPhone 13): H1 4 -> 2 regels, antwoordzin 6 -> 3 regels: 2,10 -> 1,85.
Zonder --schrijf: proefdraai.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, pagina, schrijf_pagina

PID = 11
STAPPEN = [
    ('<h1 id="pagina-titel">Robotmaaier zonder draad met GPS (2026): vergeleken op specificaties</h1>',
     '<h1 id="pagina-titel">Robotmaaier zonder draad (2026)</h1>'),
    ('<p><strong>Het korte antwoord.</strong> Wil je direct bestellen, kies dan de Segway Navimow i206 AWD (tot 600 m²) of de '
     'Roborock RockNeo Q105 (tot 500 m²): de twee best scorende modellen zonder draad die bij onze controle op 3 december 2026 '
     'bij bol.com of Coolblue te koop waren.</p>',
     '<p><strong>Het korte antwoord.</strong> De twee best scorende modellen zonder draad die je bij bol.com of Coolblue kunt bestellen:</p>'),
]

p = pagina(PID)
raw = p['content']['raw']
for o, n in STAPPEN:
    if raw.count(o) != 1:
        sys.exit(f'"{o[:60]}" {raw.count(o)} keer. Niets geschreven.')
    raw = raw.replace(o, n)
print(f'#{PID}: H1 en antwoordzin ingekort; paginatitel blijft "{p["title"]["raw"]}"')
if SCHRIJF:
    schrijf_pagina(PID, p, raw, 'r134-zonderdraad')  # controleert dat titel en meta gelijk blijven
else:
    print('Proefdraai: niets geschreven (gebruik --schrijf).')
