"""Ronde 133, punt 2: app-ratings in de tekst naar v6 (Bronnen, verversing 3 december 2026).

Welke app en welke winkel bij elk getal hoort, staat in v6 (tabblad Bronnen, 'App-rating (ververst)', 2026-12-03):
  Navimow 4,46 (Google Play; App Store NL 4,60)          MOVAhome 3,21 (Google Play; App Store NL 2,85 uit 7, telt niet)
  Anker eufy 3,96 (Google Play; App Store NL 4,28)       Dreamehome 4,70 (Google Play én App Store NL 4,70)
  ECOVACS HOME 4,31 (Google Play; App Store NL 4,33)     Automower Connect 4,42 (Google Play; App Store NL 4,57)
  GARDENA smart system 4,49 (App Store NL; GP 4,51)      GARDENA Bluetooth 4,37 (App Store NL; GP 4,49)
  MY iMOW (Stihl) 2,42 (Google Play; App Store NL 4,49)  Worx Landroid 2,63 (Google Play; App Store NL 2,75 uit 44, telt niet)
  Roborock 4,65 (Google Play; App Store NL 4,71)

Elke zoektekst moet precies één keer voorkomen, anders schrijft het script niets. Zonder --schrijf: proefdraai.
Werkt ook scripts/modellen_teksten.json en scripts/modellen_analyse.json bij (zelfde vervangingen).
"""
import copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, pagina, schrijf_pagina, schrijf_modellen, api

PAGINAS = {
    10: [('de app staat op 3,87 in Google Play.', 'de app staat op 4,70 in Google Play.')],
    16: [('(2,64 in Google Play)', '(2,63 in Google Play)')],
    22: [('de rating van de app is 2,5 in Google Play (4,49 in de App Store)',
          'de rating van de app is 2,42 in Google Play (4,49 in de App Store)')],
    24: [('Worx Landroid-app staat op 2,64 van de 5 in Google Play', 'Worx Landroid-app staat op 2,63 van de 5 in Google Play')],
    351: [('de MOVAhome-app staat op 2,9 in Google Play, de Dreamehome-app op 3,9',
           'de MOVAhome-app staat op 3,21 in Google Play, de Dreamehome-app op 4,70')],
    366: [('staat op ongeveer 4,1 in Google Play', 'staat op 3,96 in Google Play')],
    461: [('Automower Connect, 4,39 in Google Play', 'Automower Connect, 4,42 in Google Play')],
    508: [('Rating in Google Play of de App Store: Stihl iMOW 2,42, Worx 2,64, Mova 3,08, Dreame 3,87, Eufy 4,01, '
           'Husqvarna 4,39, Gardena sense en free en Roborock 4,49, Gardena minimo, city en max (Bluetooth-app) 4,37, Navimow 4,51.',
           'Rating in Google Play of de App Store (3 december 2026): Stihl iMOW 2,42, Worx 2,63, Mova 3,21, Eufy 3,96, '
           'Gardena minimo, city en max (Bluetooth-app) 4,37, Husqvarna 4,42, Navimow 4,46, Gardena sense en free 4,49, '
           'Roborock 4,65, Dreame 4,70.'),
          ('margin-top: 16px">App-ratings</h3>', 'margin-top: 16px">App-ratings (ververst op 3 december 2026)</h3>')],
}

BT = ('<li><div><a href="{url}">Gardena SILENO minimo 250: app-rating (ververst) ({host}, {pad})</a><div class="rmk-sources__meta">'
      '<span class="rmk-chip">Appwinkel</span><span>geraadpleegd op 3 december 2026</span></div></div></li>')
BT_ITEMS = [BT.format(url='https://apps.apple.com/nl/app/id1532203338', host='apps.apple.com', pad='id1532203338'),
            BT.format(url='https://play.google.com/store/apps/details?id=com.gardena.apps.gardenabluetoothapp&amp;hl=nl&amp;gl=NL',
                      host='play.google.com', pad='details')]

MODELTEKST = [  # (model-ids, sleutel, oud, nieuw)
    (['M004', 'M005'], 'minpunten', 'Rating van de app op Google Play 2,9', 'Rating van de app op Google Play 3,21'),
    (['M004', 'M005'], 'analyse', 'De app staat op 2,9 in Google Play, uit ruim 1.100 beoordelingen',
     'De app staat op 3,21 in Google Play, uit ruim 1.300 beoordelingen'),  # v6: 1.362 beoordelingen
    (['M059', 'M060', 'M064'], 'minpunten', 'App-rating 2,9 in Google Play', 'App-rating 3,21 in Google Play'),
    (['M059', 'M060'], 'analyse', 'de MOVAhome-app staat op 2,9 in Google Play', 'de MOVAhome-app staat op 3,21 in Google Play'),
    # Met 4,70 is de rating zelf geen minpunt meer; het minpunt blijft dat de app ook voor andere apparaten dient.
    (['M008'], 'minpunten', 'App-rating 3,87 (de app dient ook voor andere Dreame-apparaten)',
     'De app (4,70) dient ook voor andere Dreame-apparaten'),
    (['M008'], 'analyse', 'staat op 3,87 in Google Play', 'staat op 4,70 in Google Play'),
    (['M026', 'M027'], 'minpunten', 'App-rating 2,5 in Google Play', 'App-rating 2,42 in Google Play'),
    (['M026'], 'analyse', 'De app staat op 2,5 in Google Play', 'De app staat op 2,42 in Google Play'),
    (['M046', 'M047'], 'minpunten', 'App-rating 2,64 in Google Play', 'App-rating 2,63 in Google Play'),
    (['M046'], 'analyse', 'De app staat op 2,64 van de 5 in Google Play', 'De app staat op 2,63 van de 5 in Google Play'),
    (['M056'], 'minpunten', 'App-rating 4,47 in Google Play', 'App-rating 4,65 in Google Play'),
    (['M058'], 'analyse', 'De app (4,33)', 'De app (4,31)'),
]


def vervang_een(s, oud, nieuw, waar):
    n = s.count(oud)
    if n != 1:
        sys.exit(f'{waar}: "{oud[:70]}" komt {n} keer voor (verwacht 1). Niets geschreven.')
    return s.replace(oud, nieuw)


def bron_508(raw):
    i = raw.index('App-ratings (ververst op 3 december 2026)</h3>')
    j = raw.index('</ol>', i)
    deel = raw[i:j]
    deel2 = re.sub(r'geraadpleegd op \d{1,2} (?:oktober|november) 2026', 'geraadpleegd op 3 december 2026', deel)
    if 'gardenabluetoothapp' in deel2:
        sys.exit('#508: Bluetooth-bron staat er al.')
    deel2 = deel2.rstrip('\n') + '\n  ' + '\n  '.join(BT_ITEMS) + '\n'
    return raw[:i] + deel2 + raw[j:], len(re.findall('geraadpleegd op', deel))


def main():
    for pid, stappen in PAGINAS.items():
        p = pagina(pid)
        raw = p['content']['raw']
        for oud, nieuw in stappen:
            raw = vervang_een(raw, oud, nieuw, f'#{pid}')
        extra = ''
        if pid == 508:
            raw, n = bron_508(raw)
            extra = f' + {n} brondata naar 3 december 2026 + 2 bronnen GARDENA Bluetooth'
        print(f'#{pid}: {len(stappen)} vervanging(en){extra}')
        if SCHRIJF:
            schrijf_pagina(pid, p, raw, 'apps')

    live = api('rmk/v1/modellen')['data']
    nieuw = copy.deepcopy(live)
    per_id = {m['id']: m for m in nieuw['modellen']}
    toegestaan = set()
    for ids, k, oud, nw in MODELTEKST:
        for mid in ids:
            m = per_id[mid]
            if isinstance(m[k], list):
                hits = [i for i, x in enumerate(m[k]) if oud in x]
                if len(hits) != 1:
                    sys.exit(f'{mid} {k}: "{oud}" {len(hits)} keer. Niets geschreven.')
                m[k][hits[0]] = vervang_een(m[k][hits[0]], oud, nw, f'{mid} {k}')
            else:
                m[k] = vervang_een(m[k], oud, nw, f'{mid} {k}')
            toegestaan.add((mid, k))
            print(f'  {mid} {k}: "{oud}" -> "{nw}"')
    schrijf_modellen(live, nieuw, 'apps', toegestaan)

    # repository-bestanden met dezelfde teksten
    for pad in ('scripts/modellen_teksten.json', 'scripts/modellen_analyse.json'):
        s = open(pad, encoding='utf-8').read()
        oud_s = s
        for _, _, oud, nw in MODELTEKST:
            s = s.replace(oud, nw)
        n = sum(1 for a, b in zip(oud_s.splitlines(), s.splitlines()) if a != b)
        print(f'{pad}: {n} regels anders')
        if SCHRIJF and s != oud_s:
            open(pad, 'w', encoding='utf-8').write(s)
    print('Geschreven.' if SCHRIJF else 'Proefdraai: niets geschreven (gebruik --schrijf).')


if __name__ == '__main__':
    main()
