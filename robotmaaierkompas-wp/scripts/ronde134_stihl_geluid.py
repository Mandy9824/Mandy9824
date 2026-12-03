"""Ronde 134, punt 4: geluid iMOW 3 (M026), iMOW 4 (M028) en iMOW 4 EVO (M029) in de modelgegevens naar v7: 58 dB(A)
(gegarandeerd; v7 specs.geluid_dba met bron en datum overgenomen).
Controle score: de geluidsscore volgt uit de dB-klassen in v7 (Instellingen: tot 55 = 8, tot 60 = 6, tot 65 = 4); 56 en 58
vallen allebei in "tot 60" = 6. Het script rekent de score (inc/score.php-regels) vóór en na en schrijft niets als een
geluidsscore of eindscore verandert. Zonder --schrijf: proefdraai.
"""
import copy, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, schrijf_modellen, score, fmt, arg

IDS = ('M026', 'M028', 'M029')
KLASSEN = [(50, 10), (55, 8), (60, 6), (65, 4)]  # v7 Instellingen; boven 65 = 2


def geluidscore(db):
    return None if db is None else next((s for g, s in KLASSEN if db <= g), 2)


v7 = json.load(open(arg('--v7')))
v7 = {m['id']: m for m in (v7['modellen'] if isinstance(v7, dict) else v7)}
live = api('rmk/v1/modellen')['data']
nieuw = copy.deepcopy(live)
veranderd = []
for m in nieuw['modellen']:
    if m['id'] not in IDS:
        continue
    oud = m['specs']['geluid_dba']
    m['specs']['geluid_dba'] = copy.deepcopy(v7[m['id']]['specs']['geluid_dba'])
    o, n = oud['waarde'], m['specs']['geluid_dba']['waarde']
    s_oud = fmt(score(next(x for x in live['modellen'] if x['id'] == m['id'])))
    print(f'{m["id"]} {m["naam"]}: {o} -> {n} dB(A); geluidsscore-klasse {geluidscore(o)} -> {geluidscore(n)}; '
          f'opgeslagen geluidsscore {m["scores"].get("geluid")} (v7 {v7[m["id"]]["scores"].get("geluid")}); eindscore {s_oud} -> {fmt(score(m))}')
    if n != 58 or geluidscore(o) != geluidscore(n) or s_oud != fmt(score(m)) or m['scores'].get('geluid') != v7[m['id']]['scores'].get('geluid'):
        veranderd.append(m['id'])
if veranderd:
    sys.exit(f'Score zou veranderen bij {veranderd}: niet toegepast.')
schrijf_modellen(live, nieuw, 'r134-geluid', {(i, 'specs') for i in IDS})
print('Geschreven.' if SCHRIJF else 'Proefdraai: niets geschreven (gebruik --schrijf).')
