#!/usr/bin/env python3
"""Ronde 133, punt 1: scores en rangorde naar v6 (opdracht Mandy 3-12-2026).
1. Modelgegevens: alleen specs.app_rating en scores (het app-onderdeel) van de modellen waar v6 iets anders zegt.
   Daarmee volgen alle scorecellen, scoreblokken, de scoretabel en de snelkeuze vanzelf (thema rekent uit modellen.json).
2. Vaste getallen in de paginatekst: een getal wordt alleen vervangen als het gelijk is aan de oude score van precies
   het model waar het bij hoort (tabel: de rijkop; tekst: de modelnaam ervoor in dezelfde zin of erna tussen haakjes).
   Twijfel (geen of meer dan één model met een andere uitkomst) = niet vervangen, gemeld.
   Waarden die bij alle modellen met die oude score op dezelfde nieuwe score uitkomen (bijv. 92,7: i205 en i206 beide
   90,9) hoeven niet toegewezen te worden.
3. Rangorde: tabellen met een kolom Functiescore die vóór de wijziging aflopend gesorteerd waren, worden opnieuw
   gesorteerd (stabiel; rijen zonder score onderaan zoals ze stonden). Kaartvolgorde: zie KAARTEN.
4. Zinnen met een rangorde ("beide 96,4", "de hoogste … gedeeld met …"): vaste vervangingen in TEKST, elk precies 1x.
Gebruik: python3 scripts/ronde133_scores.py --v6 <omzetting.json> [--schrijf]
"""
import copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import api, arg, fmt, score, SCHRIJF, schrijf_modellen, schrijf_pagina, pagina, blokken, tekst, legen

V6 = {m['id']: m for m in json.load(open(arg('--v6'), encoding='utf-8'))['modellen']}

# Herkenning per model (alleen nodig voor modellen met een oude score die ook een ander model heeft).
SLEUTELS = {
    'M001': [r'i105E'], 'M064': [r'ViAX 500'],
    'M002': [r'i206'], 'M016': [r'i205'],
    'M006': [r'E15'], 'M007': [r'E18'],
    'M008': [r'A1 Pro', r'Dreame'], 'M071': [r'sense 400', r'sense'], 'M072': [r'sense 600', r'sense'],
    'M015': [r'i210'], 'M069': [r'430V'],
    'M052': [r'C15'], 'M053': [r'C15'],
    'M056': [r'Q105'], 'M057': [r'Q110'],
}


def nieuwe_modellen(live):
    nieuw = copy.deepcopy(live)
    toegestaan = set()
    for m in nieuw['modellen']:
        v = V6.get(m['id'])
        if not v or not isinstance(m.get('specs'), dict) or not isinstance(v.get('specs'), dict):
            continue
        if m['specs'].get('app_rating') != v['specs'].get('app_rating') and v['specs'].get('app_rating') is not None:
            m['specs']['app_rating'] = v['specs']['app_rating']
            toegestaan.add((m['id'], 'specs'))
        if isinstance(m.get('scores'), dict) and isinstance(v.get('scores'), dict) and m['scores'].get('app') != v['scores'].get('app'):
            andere = {k for k in set(m['scores']) | set(v['scores']) if m['scores'].get(k) != v['scores'].get(k)}
            if andere != {'app'}:
                sys.exit(f'{m["id"]}: v6 verandert meer scoreonderdelen dan app: {andere}')
            m['scores']['app'] = v['scores']['app']
            toegestaan.add((m['id'], 'scores'))
    # specs: alleen app_rating mag anders zijn
    for a, b in zip(live['modellen'], nieuw['modellen']):
        if isinstance(a.get('specs'), dict) and isinstance(b.get('specs'), dict):
            assert {k for k in set(a['specs']) | set(b['specs']) if a['specs'].get(k) != b['specs'].get(k)} <= {'app_rating'}
    return nieuw, toegestaan


def kandidaten(oud_per_waarde, waarde):
    return oud_per_waarde.get(waarde, [])


def beslis(waarde, ctx, oud_per_waarde, OUD, NIEUW):
    """Geeft (nieuwe waarde of None, uitleg)."""
    kand = kandidaten(oud_per_waarde, waarde)
    uitkomsten = {fmt(NIEUW[i]) for i in kand}
    if not kand:
        return None, 'geen model met deze oude score'
    if len(uitkomsten) == 1:
        u = uitkomsten.pop()
        return (u if u != waarde else None), f'alle modellen met {waarde} ({",".join(kand)}) -> {u}'
    gevonden = [i for i in kand if any(re.search(k, ctx) for k in SLEUTELS.get(i, []))]
    uit = {fmt(NIEUW[i]) for i in gevonden}
    if len(uit) == 1:
        u = uit.pop()
        return (u if u != waarde else None), f'toegewezen aan {",".join(gevonden)} -> {u}'
    return None, f'TWIJFEL: kandidaten {kand}, in de context {gevonden or "geen"}'


GETAL = re.compile(r'(?<![\d,.])(\d{2},\d)(?![\d])')


def cellen(rij):
    return list(re.finditer(r'<(t[hd])\b[^>]*>(.*?)</\1>', rij, re.S))


def tabellen(raw, oud_per_waarde, OUD, NIEUW, OUDE_WAARDEN, meld, wijz, sorteer):
    """Vervangt scores in tabellen met een kolom Functiescore; geeft de nieuwe raw en de posities die al behandeld zijn."""
    uit, pos, behandeld = [], 0, []
    for t in re.finditer(r'<table\b.*?</table>', raw, re.S):
        tab = t.group(0)
        kop = re.search(r'<thead>(.*?)</thead>', tab, re.S)
        koppen = [tekst(c.group(2)) for c in cellen(kop.group(1))] if kop else []
        if 'Functiescore' not in koppen:
            continue
        k = koppen.index('Functiescore')
        body = re.search(r'<tbody>(.*?)</tbody>', tab, re.S)
        rijen = re.findall(r'<tr\b.*?</tr>', body.group(1), re.S)
        nieuwe_rijen, oude_sc, nieuwe_sc = [], [], []
        for r in rijen:
            c = cellen(r)
            if len(c) <= k:
                nieuwe_rijen.append(r); oude_sc.append(None); nieuwe_sc.append(None); continue
            naam = tekst(c[0].group(2)); cel = c[k]; waarde = tekst(cel.group(2))
            rijtekst = ' '.join(tekst(x.group(2)) for j, x in enumerate(c) if j != k)
            w = GETAL.fullmatch(waarde)
            dm = re.search(r'data-model="(M\d+)"', cel.group(0))
            oude_sc.append(float(waarde.replace(',', '.')) if w else (round(OUD[dm.group(1)], 1) if dm and OUD.get(dm.group(1)) is not None else None))
            if w and waarde in OUDE_WAARDEN:
                nw, why = beslis(waarde, rijtekst, oud_per_waarde, OUD, NIEUW)
                if nw:
                    binnen = cel.group(0).replace('>' + waarde + '<', '>' + nw + '<', 1)
                    assert binnen != cel.group(0)
                    r = r[:cel.start()] + binnen + r[cel.end():]
                    wijz.append(f'tabel, rij "{naam}": {waarde} -> {nw} ({why})')
                elif why.startswith('TWIJFEL'):
                    meld.append(f'tabel, rij "{naam}": {waarde} niet vervangen ({why})')
            c2 = cellen(r)
            v2 = tekst(c2[k].group(2))
            nieuwe_sc.append(float(v2.replace(',', '.')) if GETAL.fullmatch(v2) else (round(NIEUW[dm.group(1)], 1) if dm and NIEUW.get(dm.group(1)) is not None else None))
            nieuwe_rijen.append(r)
        # rangorde: alleen als de tabel vóór de wijziging aflopend gesorteerd was op de rijen met een score
        met = [x for x in oude_sc if x is not None]
        gesorteerd = len(met) > 1 and all(a >= b for a, b in zip(met, met[1:])) and \
            all(x is None for x in oude_sc[len(met):]) and all(x is not None for x in oude_sc[:len(met)])
        volgorde = list(range(len(nieuwe_rijen)))
        if gesorteerd and sorteer:
            n = len(met)
            volgorde = sorted(range(n), key=lambda i: -nieuwe_sc[i]) + list(range(n, len(nieuwe_rijen)))
            if volgorde != list(range(len(nieuwe_rijen))):
                wijz.append('tabel "' + ' | '.join(koppen[:2]) + '…": volgorde ' +
                            ' > '.join(tekst(cellen(nieuwe_rijen[i])[0].group(2)) for i in volgorde[:n]))
        elif not gesorteerd and met:
            pass
        nb = body.group(1)
        for r_oud, r_nieuw in zip(rijen, [nieuwe_rijen[i] for i in volgorde]):
            pass
        # body opnieuw opbouwen: rijen op hun plek vervangen in volgorde
        stukken = re.split(r'(<tr\b.*?</tr>)', body.group(1), flags=re.S)
        j = 0
        for idx, s in enumerate(stukken):
            if s.startswith('<tr'):
                stukken[idx] = nieuwe_rijen[volgorde[j]]; j += 1
        nieuwe_tab = tab[:body.start(1)] + ''.join(stukken) + tab[body.end(1):]
        uit.append(raw[pos:t.start()]); uit.append(nieuwe_tab); pos = t.end()
        behandeld.append((t.start(), t.end()))
    uit.append(raw[pos:])
    return ''.join(uit), behandeld


def proza(raw, behandeld, oud_per_waarde, OUD, NIEUW, OUDE_WAARDEN, meld, wijz, overslaan):
    """Getallen buiten de scoretabellen. overslaan: zinnen die in TEKST met de hand worden vervangen."""
    tabel_ranges = [(t.start(), t.end()) for t in re.finditer(r'<table\b.*?</table>', raw, re.S)
                    if 'Functiescore' in tekst((re.search(r'<thead>(.*?)</thead>', t.group(0), re.S) or re.match('', '')).group(0))]
    res, pos = [], 0
    for m in GETAL.finditer(raw):
        w = m.group(1)
        if w not in OUDE_WAARDEN or any(a <= m.start() < b for a, b in tabel_ranges):
            continue
        lt, gt = raw.rfind('<', 0, m.start()), raw.rfind('>', 0, m.start())
        if lt > gt:
            continue  # in een attribuut
        links = tekst(raw[max(0, m.start() - 400):m.start()])
        links = re.split(r'(?<=[.!?:])\s|\d{2},\d|\|', links)[-1]
        rechts = tekst(raw[m.end():m.end() + 120])
        rechts = rechts[:rechts.find(')')] if rechts.startswith('(') or rechts.startswith(' (') else ''
        ctx = links + ' ' + w + ' ' + rechts
        alinea = raw[raw.rfind('<p', 0, m.start()):m.start()]
        if tekst(alinea).startswith('Waarom deze:'):
            kaart = re.findall(r'data-model="(M\d+)"', raw[:m.start()])
            ctx = SLEUTELS.get(kaart[-1], [''])[0] if kaart else ''
        zin = tekst(raw[max(0, m.start() - 160):m.end() + 60])
        if any(o in tekst(raw[max(0, m.start() - 400):m.end() + 200]) for o in overslaan):
            continue
        nw, why = beslis(w, ctx, oud_per_waarde, OUD, NIEUW)
        if nw:
            res.append(raw[pos:m.start()] + nw); pos = m.end()
            wijz.append(f'tekst "…{zin[-110:]}": {w} -> {nw} ({why})')
        elif why.startswith('TWIJFEL'):
            meld.append(f'tekst "…{zin[-140:]}": {w} niet vervangen ({why})')
    res.append(raw[pos:])
    return ''.join(res)


# Zinnen met een rangorde: (pagina, oud, nieuw). Elk precies 1x. Ingevuld na de proefdraai (zie BOUWLOGBOEK ronde 133).
TEKST = [
    (15, 'De hoogste functiescore hebben de Husqvarna Automower 430V NERA en de Navimow i210 LiDAR Pro (beide 96,4), gevolgd door de Husqvarna 450V NERA (94,5) en',
         'De hoogste functiescore heeft de Husqvarna Automower 430V NERA (96,4), gevolgd door de Husqvarna 450V NERA en de Navimow i210 LiDAR Pro (beide 94,5) en'),
    (470, 'LiDAR met camera en netwerk-RTK, de hoogste functiescore (96,4, gedeeld met de Husqvarna Automower 430V NERA), voor tuinen',
          'LiDAR met camera en netwerk-RTK, een van de hoogste functiescores (94,5), voor tuinen'),
    (489, 'en de hoogste functiescore (96,4, gedeeld met de Husqvarna Automower 430V NERA).',
          'en een van de hoogste functiescores (94,5).'),
    (531, 'een van de hoogste functiescores (96,4, gelijk aan de Husqvarna 430V) met 55% helling',
          'een van de hoogste functiescores (94,5) met 55% helling'),
]
# Pagina's waar de kaarten op score staan en opnieuw gesorteerd worden (stabiel).
KAARTEN = [11, 15, 351]
PAGINAS = [10, 11, 12, 13, 15, 16, 17, 18, 20, 21, 22, 24, 236, 264, 351, 366, 461, 470, 489, 490, 508, 531, 559, 574, 590]


def kaarten_sorteren(raw, NIEUW, wijz):
    """Elke kaart (groep met één data-model) plus een direct volgend blok dat met "Waarom deze:" begint is één eenheid.
    Staat in dat volgende blok meer dan de Waarom-alinea, dan gaat alleen die alinea mee (in dezelfde sectie-omhulling)."""
    bl = blokken(raw)
    eenheden = []
    i = 0
    while i < len(bl):
        s = raw[bl[i][0]:bl[i][1]]
        mm = re.findall(r'data-model="(M\d+)"', s)
        if bl[i][2] == 'group' and len(mm) == 1 and 'rmk-product' in s:
            eind, rest_begin, waarom = bl[i][1], None, ''
            if i + 1 < len(bl):
                v = raw[bl[i + 1][0]:bl[i + 1][1]]
                if tekst(v).startswith('Waarom deze:'):
                    p = re.search(r'<p><strong>Waarom deze:</strong>.*?</p>\n?', v, re.S)
                    if tekst(v) == tekst(p.group(0)):
                        eind = bl[i + 1][1]
                    else:
                        waarom = p.group(0)
                        rest_begin = (bl[i + 1][0] + p.start(), bl[i + 1][0] + p.end())
            eenheden.append({'model': mm[0], 'begin': bl[i][0], 'eind': eind, 'waarom': waarom, 'uit': rest_begin})
        i += 1
    return eenheden


def main():
    live = api('rmk/v1/modellen')['data']
    nieuw, toegestaan = nieuwe_modellen(live)
    OUD = {m['id']: score(m) for m in live['modellen']}
    NIEUW = {m['id']: score(m) for m in nieuw['modellen']}
    for i in sorted(OUD):
        if fmt(OUD[i]) != fmt(NIEUW[i]):
            print(f'  {i} {next(m["naam"] for m in live["modellen"] if m["id"] == i)}: {fmt(OUD[i])} -> {fmt(NIEUW[i])}')
    oud_per_waarde = {}
    for i, v in OUD.items():
        if v is not None:
            oud_per_waarde.setdefault(fmt(v), []).append(i)
    OUDE_WAARDEN = {fmt(OUD[i]) for i in OUD if OUD[i] is not None and fmt(OUD[i]) != fmt(NIEUW[i])}
    print('Oude waarden die veranderen:', sorted(OUDE_WAARDEN))
    schrijf_modellen(live, nieuw, 'scores', toegestaan)
    plan = []
    for pid in PAGINAS:
        p = pagina(pid)
        raw = p['content']['raw']
        meld, wijz = [], []
        overslaan = [o for (q, o, n) in TEKST if q == pid]
        for (q, o, n) in TEKST:
            if q != pid:
                continue
            c = raw.count(o)
            if c != 1:
                meld.append(f'TEKST {o[:60]!r}: {c}x gevonden')
        r2, beh = tabellen(raw, oud_per_waarde, OUD, NIEUW, OUDE_WAARDEN, meld, wijz, pid != 10)  # #10 Onze keuze: na de M015-wissel (ronde133_m015.py)
        r3 = proza(r2, beh, oud_per_waarde, OUD, NIEUW, OUDE_WAARDEN, meld, wijz, [tekst(o) for o in overslaan])
        for (q, o, n) in TEKST:
            if q == pid and r3.count(o) == 1:
                r3 = r3.replace(o, n); wijz.append(f'zin: {tekst(o)[:90]!r} -> {tekst(n)[:90]!r}')
        if pid in KAARTEN:
            r3 = kaarten_op_volgorde(r3, NIEUW, wijz, meld)
        if wijz or meld:
            print(f'\n#{pid} {p["slug"]}')
            for x in wijz: print('   +', x)
            for x in meld: print('   ?', x)
        if r3 != raw:
            plan.append((pid, p, r3))
    return plan, nieuw


def kaarten_op_volgorde(raw, NIEUW, wijz, meld):
    e = kaarten_sorteren(raw, NIEUW, wijz)
    if not e:
        return raw
    # aaneengesloten reeks van eenheden (tussen eerste begin en laatste eind alleen kaarten en waarom-blokken)
    volg = sorted(range(len(e)), key=lambda i: -(NIEUW.get(e[i]['model']) or -1))
    if volg == list(range(len(e))):
        return raw
    if volg[-1] == len(e) - 1:  # laatste kaart blijft laatste: die (en zijn Waarom-alinea) niet aanraken
        e = e[:-1]; volg = volg[:-1]
    stukken = []
    for x in e:
        s = raw[x['begin']:x['eind']]
        if x['waarom']:
            s += '\n\n<!-- wp:html -->\n<section class="rmk-container rmk-section--tight rmk-column"><div class="rmk-prose">\n' + x['waarom'].rstrip('\n') + '\n</div></section>\n<!-- /wp:html -->'
        stukken.append(s)
    begin, eind = e[0]['begin'], e[-1]['eind']
    # tussen de eenheden mag alleen witruimte staan
    for a, b in zip(e, e[1:]):
        if raw[a['eind']:b['begin']].strip():
            meld.append(f'kaarten: tussen {a["model"]} en {b["model"]} staat iets anders; niet gesorteerd'); return raw
    nieuw = '\n\n'.join(stukken[i] for i in volg)
    staart = raw[eind:]
    laatste = e[-1]
    if laatste['uit']:
        a, b = laatste['uit']
        staart = raw[eind:a] + raw[b:]
    for x in e[:-1]:
        if x['uit']:
            meld.append(f'kaarten: Waarom-alinea van {x["model"]} zit in een groter blok; niet gesorteerd'); return raw
    wijz.append('kaarten: ' + ' > '.join(f'{e[i]["model"]} {fmt(NIEUW.get(e[i]["model"]))}' for i in volg))
    return raw[:begin] + nieuw + staart


if __name__ == '__main__':
    plan, nieuw = main()
    if not SCHRIJF:
        sys.exit(0)
    for pid, p, r in plan:
        schrijf_pagina(pid, p, r, 'scores')
    legen()
