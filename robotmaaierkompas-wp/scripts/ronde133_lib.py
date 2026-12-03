"""Ronde 133 (maandcontrole december, deel 2): gedeelde hulp. Bron voor alle getallen: robotmaaierkompas_modeldata_v6.xlsx
(niet in de repository). De omzetting van v6 (scripts/excel_naar_json.py v6.xlsx --uit <omzetting.json>) wordt met
--v6 <omzetting.json> meegegeven.
"""
import copy, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api

SCHRIJF = '--schrijf' in sys.argv


def arg(naam, standaard=None):
    return sys.argv[sys.argv.index(naam) + 1] if naam in sys.argv else standaard


def fmt(x):
    return None if x is None else f'{x:.1f}'.replace('.', ',')


# ---- score (zelfde regels als inc/score.php: gewichten, 5-6 onderdelen = functiescore, 7 = eindscore) ----------------
GEWICHT = {'betrouwbaarheid': 25, 'navigatie': 20, 'prijskwaliteit': 20, 'hellingen': 10, 'app': 10, 'veiligheid': 10, 'geluid': 5}


def score(m):
    """Onafgeronde score zoals inc/score.php; controle tegen PHP gebeurt in ronde133_scores.py."""
    s = m.get('scores') if isinstance(m.get('scores'), dict) else {}
    rev = m.get('reviews_gelezen')
    v = {k: s.get(k) for k in GEWICHT}
    if v['betrouwbaarheid'] is not None and (rev is None or rev < 50):
        v['betrouwbaarheid'] = None
    aanwezig = {k: x for k, x in v.items() if x is not None}
    if len(aanwezig) < 5:
        return None
    w = sum(GEWICHT[k] for k in aanwezig)
    return sum(GEWICHT[k] * x for k, x in aanwezig.items()) / w * 10


def pagina(pid):
    return api(f'wp/v2/pages/{pid}?context=edit')


def kopie(naam, data):
    os.makedirs('backups', exist_ok=True)
    pad = f'backups/ronde133-{naam}-voor-{time.strftime("%Y%m%d-%H%M%S")}.json'
    json.dump(data, open(pad, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return pad


def schrijf_pagina(pid, oud, nieuw_raw, naam):
    """Kopie vooraf, controle dat de pagina sinds het lezen niet veranderde, opslaan, nalezen."""
    vers = pagina(pid)
    if vers['content']['raw'] != oud['content']['raw'] or vers['modified'] != oud['modified']:
        sys.exit(f'#{pid} is sinds het lezen gewijzigd. Niets geschreven.')
    pad = kopie(f'{naam}-pagina{pid}', {k: vers[k] for k in ('id', 'status', 'slug', 'title', 'content', 'meta', 'modified')})
    api(f'wp/v2/pages/{pid}', {'content': nieuw_raw})
    q = pagina(pid)
    ok = q['content']['raw'] == nieuw_raw and q['status'] == vers['status'] and q['title'] == vers['title'] and q['meta'] == vers['meta']
    print(f'  #{pid} opgeslagen (kopie {pad}); status {q["status"]}; zoals bedoeld: {ok}')
    if not ok:
        sys.exit('Live inhoud wijkt af van bedoeld.')


def schrijf_modellen(live, nieuw, naam, toegestaan):
    """toegestaan: set van (model-id, sleutel) die mag veranderen; anders schrijft hij niets."""
    verschil = sorted({(a['id'], k) for a, b in zip(live['modellen'], nieuw['modellen']) for k in set(a) | set(b) if a.get(k) != b.get(k)})
    buiten = [x for x in verschil if x not in toegestaan]
    rest = {k: v for k, v in live.items() if k != 'modellen'} == {k: v for k, v in nieuw.items() if k != 'modellen'}
    print(f'  modelgegevens: {len(verschil)} velden anders; buiten de opdracht: {buiten}; rest gelijk: {rest}')
    if buiten or not rest or [m['id'] for m in live['modellen']] != [m['id'] for m in nieuw['modellen']]:
        sys.exit('Er zou meer veranderen dan bedoeld. Niets geschreven.')
    if not SCHRIJF:
        return verschil
    vers = api('rmk/v1/modellen')['data']
    if vers != live:
        sys.exit('Modelgegevens zijn sinds het lezen gewijzigd. Niets geschreven.')
    pad = kopie(f'{naam}-modellen', live)
    print('  kopie', pad, '| opgeslagen (leegt LiteSpeed):', api('rmk/v1/modellen', nieuw))
    na = api('rmk/v1/modellen')['data']
    print('  live gelijk aan bedoeld:', na == nieuw)
    if na != nieuw:
        sys.exit('Live modelgegevens wijken af.')
    return verschil


def legen():
    print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))


# ---- blokken -------------------------------------------------------------------------------------------------------
_BLOK = re.compile(r'<!-- (/?)wp:([a-z0-9/-]+)(.*?)(/?)-->', re.S)


def topblokken(raw, basis=0):
    diepte, res, cur = 0, [], None
    for m in _BLOK.finditer(raw):
        sluit, naam, zelf = m.group(1), m.group(2), m.group(4)
        if zelf:
            if diepte == 0:
                res.append([m.start() + basis, m.end() + basis, naam])
            continue
        if not sluit:
            if diepte == 0:
                cur = [m.start() + basis, None, naam]
            diepte += 1
        else:
            diepte -= 1
            if diepte == 0:
                cur[1] = m.end() + basis
                res.append(cur)
    return res


def blokken(raw):
    """Blokken van de pagina; bestaat de pagina uit één omhullende groep, dan de blokken daarbinnen."""
    t = topblokken(raw)
    if len(t) == 1:
        st = raw.find('-->', t[0][0]) + 3
        return topblokken(raw[st:t[0][1]], st)
    return t


def tekst(s):
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()
