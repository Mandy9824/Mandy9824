"""Ronde 133, punt 4: M026 (Stihl iMOW 3) van /robotmaaier-kleine-tuin/ (#16).

v6: M026 beschikbaarheid "uitlopend" (Stihl toont hem niet meer). Weg: de rij in de modeltabel, de bronnen van het model,
en de vermeldingen in de tekst. Het aantal modellen gaat van vijftien naar veertien (elf zonder draad, drie met draad),
ook in de paginatitel, de H1 en de metabeschrijving. De iMOW 3 EVO (M027) blijft.
De volgorde van de modeltabel na de wissel van punt 1 (Q105 85,9 boven R6V 84,5) wordt gecontroleerd tegen v6.
Zonder --schrijf: proefdraai.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, pagina, kopie, blokken, tekst, score, fmt, arg

PID = 16
STAPPEN = [
    ('<tr><th scope="row">Stihl iMOW 3</th><td>500 m²</td><td>40%</td><td>Begrenzingsdraad</td><td>58 dB(A)</td>'
     '<td>Geen mobiele verbinding</td><td>50,5</td></tr>', ''),
    ('kiezen uit vijftien robotmaaiers die nu nieuw te koop zijn: elf zonder draad en vier met begrenzingsdraad.',
     'kiezen uit veertien robotmaaiers die nu nieuw te koop zijn: elf zonder draad en drie met begrenzingsdraad.'),
    ('De vijftien modellen naast elkaar', 'De veertien modellen naast elkaar'),
    ('Husqvarna Automower 305, Stihl iMOW 3 of Worx WR165E', 'Husqvarna Automower 305, Stihl iMOW 3 EVO of Worx WR165E'),
    ('bij de Stihl iMOW 3 een installatiekit van 87 of 229 euro', 'bij de Stihl iMOW 3 EVO een installatiekit van 87 euro'),
    ('elf van de vijftien modellen werken zonder begrenzingsdraad. Vier werken met draad (Husqvarna Automower 305, Stihl iMOW 3 en 3 EVO, Worx Landroid S WR165E).',
     'elf van de veertien modellen werken zonder begrenzingsdraad. Drie werken met draad (Husqvarna Automower 305, Stihl iMOW 3 EVO, Worx Landroid S WR165E).'),
    ('(zoals de Navimow i105E en de kleinere Gardena Sileno-modellen)',
     '(zoals de Navimow i105E, de kleinere Gardena Sileno-modellen en de Stihl iMOW 3, die Stihl niet meer in zijn assortiment toont)'),
    ('Robotmaaier voor een kleine tuin: 15 modellen tot 600 m² vergeleken (2026)</h1>',
     'Robotmaaier voor een kleine tuin: 14 modellen tot 600 m² vergeleken (2026)</h1>'),
]
TITEL = ('Robotmaaier voor een kleine tuin: 15 modellen tot 600 m² vergeleken (2026)',
         'Robotmaaier voor een kleine tuin: 14 modellen tot 600 m² vergeleken (2026)')
META = ('Vijftien modellen met en zonder draad', 'Veertien modellen met en zonder draad')


def vervang_een(s, oud, nieuw, waar):
    n = s.count(oud)
    if n != 1:
        sys.exit(f'{waar}: "{oud[:80]}" komt {n} keer voor (verwacht 1). Niets geschreven.')
    return s.replace(oud, nieuw)


def main():
    p = pagina(PID)
    raw = p['content']['raw']
    for o, n in STAPPEN:
        raw = vervang_een(raw, o, n, f"#{PID}")
    # bronnen: kop "Stihl iMOW 3" + de groep erna
    bl = blokken(raw)
    k = [i for i, b in enumerate(bl) if b[2] == 'html' and tekst(raw[b[0]:b[1]]) == 'Stihl iMOW 3']
    if len(k) != 1 or bl[k[0] + 1][2] != 'group' or 'stihl' not in raw[bl[k[0] + 1][0]:bl[k[0] + 1][1]].lower():
        sys.exit('Bronnenblok Stihl iMOW 3 niet eenduidig gevonden.')
    a, b = bl[k[0]][0], bl[k[0] + 1][1]
    weg = raw[a:b]
    if 'imow-3-evo' in weg or 'imow-4' in weg:
        sys.exit('Bronnenblok iMOW 3 bevat bronnen van andere modellen.')
    raw = raw[:a] + raw[b:].lstrip('\n')
    raw = raw[:a] + '\n' + raw[a:] if not raw[a - 2:a] == '\n\n' else raw
    print(f'#{PID}: {len(STAPPEN)} vervangingen + bronnenblok iMOW 3 weg ({len(re.findall("<li>", weg))} bronnen)')
    over = [m.start() for m in re.finditer(r'iMOW 3(?! EVO)', raw)]
    print('  resterende vermeldingen "iMOW 3" zonder EVO:', [tekst(raw[i - 80:i + 60]) for i in over])

    # volgorde modeltabel tegen v6
    v6 = json.load(open(arg('--v6'))) if arg('--v6') else None
    t = next(x for x in re.finditer(r'<table\b.*?</table>', raw, re.S) if 'Functiescore' in x.group(0))
    rijen = [(tekst(re.search(r'<th scope="row">(.*?)</th>', r_).group(1)), tekst(re.findall(r'<td>(.*?)</td>', r_)[-1]))
             for r_ in re.findall(r'<tr>(?:(?!</tr>).)*<th scope="row">.*?</tr>', t.group(0), re.S)]
    getallen = [float(s.replace(',', '.')) for _, s in rijen if re.fullmatch(r'\d+,\d', s)]
    print('  modeltabel:', ' > '.join(f'{n} {s}' for n, s in rijen))
    print('  aflopend gesorteerd:', all(x >= y for x, y in zip(getallen, getallen[1:])))
    if v6:
        mods = v6['modellen'] if isinstance(v6, dict) else v6
        sc = {m['naam']: fmt(score(m)) for m in mods}
        print('  v6 Q105:', sc.get('Roborock RockNeo Q105'), '| v6 R6V:', sc.get('Husqvarna Automower Aspire R6V'))

    titel = p['title']['raw']
    meta = dict(p['meta'])
    if titel != TITEL[0] or meta['_yoast_wpseo_metadesc'].count(META[0]) != 1:
        sys.exit('Titel of metabeschrijving anders dan verwacht.')
    titel2 = TITEL[1]
    meta2 = meta['_yoast_wpseo_metadesc'].replace(*META)
    print('  titel ->', titel2, '\n  meta  ->', meta2)
    if not SCHRIJF:
        print('Proefdraai: niets geschreven (gebruik --schrijf).')
        return
    vers = pagina(PID)
    if vers['content']['raw'] != p['content']['raw'] or vers['modified'] != p['modified']:
        sys.exit('Pagina sinds het lezen gewijzigd.')
    pad = kopie(f'kleinetuin-pagina{PID}', {k_: vers[k_] for k_ in ('id', 'status', 'slug', 'title', 'content', 'meta', 'modified')})
    api(f'wp/v2/pages/{PID}', {'content': raw, 'title': titel2, 'meta': {'_yoast_wpseo_metadesc': meta2}})
    q = pagina(PID)
    meta_ok = {k_: v for k_, v in q['meta'].items() if k_ != '_yoast_wpseo_metadesc'} == {k_: v for k_, v in meta.items() if k_ != '_yoast_wpseo_metadesc'}
    ok = q['content']['raw'] == raw and q['title']['raw'] == titel2 and q['meta']['_yoast_wpseo_metadesc'] == meta2 and meta_ok and q['status'] == vers['status']
    print(f'  #{PID} opgeslagen (kopie {pad}); zoals bedoeld: {ok}')
    if not ok:
        sys.exit('Live wijkt af.')


if __name__ == '__main__':
    main()
