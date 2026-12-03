"""Ronde 135: snelkeuze bovenaan op de pagina's zonder winkelknop binnen 2 schermen (opdracht Mandy).

Opbouw zoals /stihl-robotmaaier/ en /mova-dreame-robotmaaier/: "Het korte antwoord." + één eigen antwoordzin per pagina,
dan [rmk_snelkeuze], dan de uitleg (de bestaande alinea, zonder label). Op /robotmaaier-test-vergelijking/ (geen
"Het korte antwoord") komt het blok vóór de eerste alinea. De advertentieregel zet het thema één keer boven de eerste knop.

Modelkeuze (vastgelegd hieronder, gecontroleerd bij het draaien): eerst de modellen van de kaarten van die pagina, in
volgorde; merkpagina: de twee beste van dat merk; nooit uitlopend (M001, M010, M015, M023-M026); een model telt alleen met
een echte knop (Bol-ronde van de site "ok" en op de site, of Coolblue-feed op voorraad en op de site).
Niet gedaan: /robotmaaier-mesjes/ (zie KEUZE). Zonder --schrijf: proefdraai.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, pagina, schrijf_pagina

LABEL = '<p><strong>Het korte antwoord.</strong> '
UITLOPEND = {'M001', 'M010', 'M015', 'M023', 'M024', 'M025', 'M026'}
KEUZE = {  # pid: (modellen, antwoordzin)
    15: ('M057,M008', 'Voor een grote tuin zijn dit de twee best scorende modellen uit deze vergelijking die je nu kunt bestellen:'),
    559: ('M002,M056', 'Wil je je maaier kunnen volgen? De Navimow i206 AWD heeft 4G en GPS ingebouwd, bij de Roborock RockNeo Q105 komt GPS met een losse 4G-module:'),
    590: ('M057,M058', 'Twee maaiers uit dit overzicht die je nu kunt bestellen; wat ze bij regen doen, lees je verderop:'),
    531: ('M058,M057', 'Voor een steile tuin: de Ecovacs GOAT A3000 LiDAR Pro haalt volgens Ecovacs 50% helling, de Roborock RockNeo Q110 volgens Roborock 45%, en beide zijn nu te bestellen:'),
    574: ('M004,M005', 'Met 57 dB(A) volgens Mova horen de LiDAX Ultra 800 en 1200 bij de stilste modellen die je nu kunt bestellen:'),
    489: ('M002,M056', 'Voor diefstalbeveiliging: de Navimow i206 AWD heeft een pincode, een alarm en GPS via ingebouwde 4G; de Roborock RockNeo Q105 heeft een pincode en een alarm, GPS met een losse module:'),
    470: ('M056,M053', 'Twee voorbeelden uit dit overzicht die je nu kunt bestellen: de Roborock RockNeo Q105 werkt met RTK en een camera, de Eufy C15 Solo alleen met een camera:'),
    21: ('M055,M011', 'Van Gardena kun je nu de Sileno free 1500 en free 800 bestellen; beide werken zonder draad, met RTK via een gateway:'),
    461: ('M068,M055', 'Wil je meteen bestellen: per merk een van de best scorende modellen die nu te koop zijn, de Husqvarna Automower Aspire R6V en de Gardena Sileno free 1500:'),
    490: ('M058,M052', 'Twee modellen uit dit overzicht die je nu kunt bestellen; laat ook deze maaiers alleen overdag maaien:'),
    16: ('M002,M056', 'Voor een tuin tot 600 m² zijn dit de twee best scorende modellen die je nu kunt bestellen:'),
    24: ('M051,M050', 'Van Worx kun je nu deze twee Landroid-modellen met begrenzingsdraad bij bol.com bestellen; voor de draadloze Vision Cloud-modellen hebben we geen Bol- of Coolblue-aanbod:'),
    264: ('M002,M017', 'Van Navimow kun je nu de i206 AWD (tot 600 m²) en de i220 LiDAR Pro (tot 2.000 m²) bij bol.com bestellen:'),
    366: ('M006,M007', 'Van Eufy scoren de E15 Solo en de E18 het hoogst (61,4), en beide zijn nu te bestellen:'),
    17: ('M002,M056', 'De twee best scorende robotmaaiers zonder grensdraad die je nu kunt bestellen:'),
    12: ('M002,M056', 'Wil je niet de hele tabel door, dan zijn dit de twee hoogst scorende draadloze modellen die nu te koop zijn:'),
}
ANKER_12 = '<p><strong>Zoek je een robotmaaier test?</strong>'

mods = {m['id']: m for m in api('rmk/v1/modellen')['data']['modellen']}
b = api('rmk/v1/bol-status')['modellen']; c = api('rmk/v1/coolblue-status')['modellen']


def knop(i):
    m = mods[i]
    return (bool(m.get('bol')) and b.get(i, {}).get('uitkomst') == 'ok' and bool(b[i].get('op_de_site'))) or \
        (bool(m.get('coolblue')) and bool(c.get(i, {}).get('in_stock')) and bool(c[i].get('op_de_site')))


fout = []
plan = []
for pid, (ids, zin) in KEUZE.items():
    for i in ids.split(','):
        if i in UITLOPEND or (mods[i].get('beschikbaarheid') or '') == 'uitlopend' or not knop(i):
            fout.append(f'#{pid}: {i} uitlopend of zonder echte knop')
    p = pagina(pid)
    raw = p['content']['raw']
    if 'rmk_snelkeuze' in raw:
        fout.append(f'#{pid}: staat al een snelkeuze op'); continue
    blok = f'<p><strong>Het korte antwoord.</strong> {zin}</p>\n[rmk_snelkeuze model="{ids}"]\n'
    if pid == 12:
        if raw.count(ANKER_12) != 1:
            fout.append('#12: anker niet 1x'); continue
        nieuw = raw.replace(ANKER_12, blok + ANKER_12)
    else:
        if raw.count(LABEL) != 1:
            fout.append(f'#{pid}: label {raw.count(LABEL)}x'); continue
        nieuw = raw.replace(LABEL, blok + '<p>')
    print(f'#{pid} {p["slug"]}: {ids} | {zin}')
    plan.append((pid, p, nieuw))
if fout:
    sys.exit('Niets geschreven:\n  ' + '\n  '.join(fout))
if SCHRIJF:
    for pid, p, nieuw in plan:
        schrijf_pagina(pid, p, nieuw, 'r135-snelkeuze')
else:
    print('Proefdraai: niets geschreven (gebruik --schrijf).')
