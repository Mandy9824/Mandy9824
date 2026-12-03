"""Ronde 133, punt 3: M015 (Segway Navimow i210 LiDAR Pro) uitlopend.

- Modelgegevens M015: blok "bol" uit (EAN blijft), blok "coolblue" weg, beschikbaarheid "uitlopend", en vooraan in de
  analyse (die in de productbox staat) de zin van Mandy. "In onze functiescore staat dit model bovenaan" klopt met v6
  niet meer (430V NERA 96,4 tegen 94,5) en wordt "hoort dit model bij de hoogste". Hetzelfde in
  scripts/modellen_analyse.json. Het importscript (excel_naar_json.py) sluit Bol en Coolblue voor M015 uit.
- Snelkeuze op #13, #20 en #22: M015 eruit. Het hoogst scorende Navimow-model met een echte Bol- of Coolblue-knop is
  M002 (i206 AWD; v6 Maandcontrole 03-12: Bol op voorraad, verkoper bol). M003 is uitverkocht (geen knop). M002
  stond er al, dus het blok wordt [rmk_snelkeuze model="M002"]. Op #13 stond "Hieronder twee modellen": wordt één.
- #10: "Onze keuze" voor de tuin tot 1.000 m² met veel obstakels wordt NIET vervangen: volgens v6 heeft geen enkel
  LiDAR-model tot 1.000 m² een leverbare Bol- of Coolblue-knop (zie het rapport). Wel: de zin "de hoogste
  functiescore in onze selectie" bij M015 klopt niet meer (430V 96,4) en de tabel "Jouw situatie / Onze keuze /
  Functiescore" wordt weer aflopend op score gezet, zoals vóór v6.
Zonder --schrijf: proefdraai.
"""
import copy, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, pagina, schrijf_pagina, schrijf_modellen, tekst

ZIN = 'Uitlopend: nog bij enkele winkels te koop, Coolblue levert hem niet meer. De opvolger, de H5 Pro, wordt begin 2027 verwacht. '
BOVENAAN = ('In onze functiescore staat dit model bovenaan, maar', 'In onze functiescore hoort dit model bij de hoogste, maar')

PAGINAS = {
    13: [('[rmk_snelkeuze model="M015,M002"]', '[rmk_snelkeuze model="M002"]'),
         ('Hieronder twee modellen met een hoge score in ons eigen model; daaronder de uitleg.',
          'Hieronder een model met een hoge score in ons eigen model; daaronder de uitleg.')],
    20: [('[rmk_snelkeuze model="M015,M002"]', '[rmk_snelkeuze model="M002"]')],
    22: [('[rmk_snelkeuze model="M015,M002"]', '[rmk_snelkeuze model="M002"]')],
    10: [('Waarom deze:</strong> de hoogste functiescore in onze selectie: LiDAR met camera',
          'Waarom deze:</strong> een van de hoogste functiescores in onze selectie: LiDAR met camera')],
}


def vervang_een(s, oud, nieuw, waar):
    n = s.count(oud)
    if n != 1:
        sys.exit(f'{waar}: "{oud[:80]}" komt {n} keer voor (verwacht 1). Niets geschreven.')
    return s.replace(oud, nieuw)


def sorteer_keuzetabel(raw):
    """De tabel met kop "Jouw situatie | Onze keuze | Functiescore": rijen aflopend op de getoonde score (stabiel)."""
    tabs = [t for t in re.finditer(r'<table\b.*?</table>', raw, re.S) if 'Onze keuze' in t.group(0) and 'Functiescore' in t.group(0)]
    if len(tabs) != 1:
        sys.exit(f'#10: {len(tabs)} keuzetabellen gevonden.')
    t = tabs[0]
    body = re.search(r'<tbody>(.*?)</tbody>', t.group(0), re.S)
    stukken = re.split(r'(<tr\b.*?</tr>)', body.group(1), flags=re.S)
    rijen = [s for s in stukken if s.startswith('<tr')]
    def sc(r):
        cel = re.findall(r'<td\b.*?</td>', r, re.S)[-1]
        return float(tekst(cel).replace(',', '.'))
    nieuw = sorted(rijen, key=lambda r: -sc(r))
    it = iter(nieuw)
    stukken = [next(it) if s.startswith('<tr') else s for s in stukken]
    print('  keuzetabel: ' + ' > '.join(f'{tekst(re.findall(r"<td.*?</td>", r, re.S)[0])} {fmt_(sc(r))}' for r in nieuw))
    tab = t.group(0)
    tab2 = tab[:body.start(1)] + ''.join(stukken) + tab[body.end(1):]
    return raw[:t.start()] + tab2 + raw[t.end():]


def fmt_(x):
    return f'{x:.1f}'.replace('.', ',')


def main():
    # modelgegevens
    live = api('rmk/v1/modellen')['data']
    nieuw = copy.deepcopy(live)
    m = next(x for x in nieuw['modellen'] if x['id'] == 'M015')
    assert m.get('bol') and m.get('coolblue'), 'M015 heeft geen Bol- of Coolblue-blok meer'
    m['bol'] = None
    del m['coolblue']
    m['beschikbaarheid'] = 'uitlopend'
    if m['analyse'].startswith('Uitlopend:'):
        sys.exit('M015-analyse begint al met "Uitlopend:".')
    m['analyse'] = ZIN + vervang_een(m['analyse'], *BOVENAAN, 'M015 analyse')
    print(f'M015: bol uit, coolblue weg, beschikbaarheid uitlopend; analyse {len(m["analyse"])} tekens:\n  {m["analyse"]}')
    schrijf_modellen(live, nieuw, 'm015', {('M015', 'bol'), ('M015', 'coolblue'), ('M015', 'beschikbaarheid'), ('M015', 'analyse')})

    pad = 'scripts/modellen_analyse.json'
    s = open(pad, encoding='utf-8').read()
    oud_an = next(x for x in live['modellen'] if x['id'] == 'M015')['analyse']
    import json
    zoek = json.dumps(oud_an, ensure_ascii=False)
    if s.count(zoek) != 1:
        sys.exit(f'{pad}: M015-analyse {s.count(zoek)} keer gevonden.')
    s2 = s.replace(zoek, json.dumps(m['analyse'], ensure_ascii=False))
    print(f'{pad}: M015-analyse bijgewerkt')

    # pagina's
    plan = []
    for pid, stappen in PAGINAS.items():
        p = pagina(pid)
        raw = p['content']['raw']
        for o, n in stappen:
            raw = vervang_een(raw, o, n, f'#{pid}')
        print(f'#{pid}: {len(stappen)} vervanging(en)')
        if pid == 10:
            raw = sorteer_keuzetabel(raw)
        plan.append((pid, p, raw))
    if not SCHRIJF:
        print('Proefdraai: niets geschreven (gebruik --schrijf).')
        return
    open(pad, 'w', encoding='utf-8').write(s2)
    for pid, p, raw in plan:
        schrijf_pagina(pid, p, raw, 'm015')
    print('Geschreven.')


if __name__ == '__main__':
    main()
