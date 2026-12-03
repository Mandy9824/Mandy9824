"""Ronde 133, punt 1 (aanvulling): scores in de analyse-teksten van de modelgegevens (productbox) naar v6.
ronde133_scores.py werkte de pagina's bij; de eigen score in drie analyses stond nog op de oude waarde:
M002 92,7 -> 90,9; M056 en M057 84,1 -> 85,9 (alleen de eigen score van dat model, met "In onze functiescore").
Ook in scripts/modellen_analyse.json. Zonder --schrijf: proefdraai.
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, schrijf_modellen, score, fmt

STAPPEN = [('M002', 'In onze functiescore scoort dit model hoog (92,7).', 'In onze functiescore scoort dit model hoog (90,9).'),
           ('M056', 'In onze functiescore krijgt hij 84,1.', 'In onze functiescore krijgt hij 85,9.'),
           ('M057', 'In onze functiescore krijgt hij 84,1, gelijk aan de Q105', 'In onze functiescore krijgt hij 85,9, gelijk aan de Q105')]

live = api('rmk/v1/modellen')['data']
nieuw = copy.deepcopy(live)
per = {m['id']: m for m in nieuw['modellen']}
for mid, o, n in STAPPEN:
    import re
    if re.search(r'\d\d,\d', n).group(0) != fmt(score(per[mid])):
        sys.exit(f'{mid}: nieuwe waarde klopt niet met de score {fmt(score(per[mid]))}.')
    if per[mid]['analyse'].count(o) != 1:
        sys.exit(f'{mid}: zoektekst {per[mid]["analyse"].count(o)} keer.')
    per[mid]['analyse'] = per[mid]['analyse'].replace(o, n)
    print(f'{mid} (score nu {fmt(score(per[mid]))}): "{o}" -> "{n}"')
schrijf_modellen(live, nieuw, 'scores-teksten', {(mid, 'analyse') for mid, _, _ in STAPPEN})
pad = 'scripts/modellen_analyse.json'
s = open(pad, encoding='utf-8').read()
for _, o, n in STAPPEN:
    if s.count(o) != 1:
        sys.exit(f'{pad}: "{o}" {s.count(o)} keer.')
    s = s.replace(o, n)
if SCHRIJF:
    open(pad, 'w', encoding='utf-8').write(s)
print('Geschreven.' if SCHRIJF else 'Proefdraai: niets geschreven (gebruik --schrijf).')
