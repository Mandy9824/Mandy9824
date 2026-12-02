#!/usr/bin/env python3
"""Tests voor inc/snelkeuze.php en de advertentieregel (thema 1.3.19), via tests/thema-paginas.php (echte themacode, geen netwerk).
Gebruik: python3 -I tests/snelkeuze-test.py <themamap>/robotmaaierkompas <modellen.json> <bol-status.json> <cb-status.json> <werkmap>
De invoer is de live stand (GET van de beheerroutes, niet in de repository). Proefpagina's zijn hier gemaakt; er wordt niets
naar de site geschreven.
"""
import json, os, re, subprocess, sys

T, MOD, BOL, CB, W = sys.argv[1:6]
HIER = os.path.dirname(os.path.abspath(__file__))
fout = 0
rijen_in = lambda h: re.findall(r'<div class="rmk-snelkeuze__rij(?: rmk-snelkeuze__rij--zonder-knop)?" data-model="(M\d+)">', h)


def t(naam, ok, info=''):
    global fout
    print(('OK   ' if ok else 'FOUT ') + naam + (f'  ({info})' if info and not ok else ''))
    fout += 0 if ok else 1


modellen = {m['id']: m for m in json.load(open(MOD, encoding='utf-8'))['modellen']}
bol = json.load(open(BOL, encoding='utf-8'))['modellen']
cb = json.load(open(CB, encoding='utf-8'))['modellen']
amazon = lambda i: bool((modellen[i].get('amazon') or {}).get('knop'))
heeft_bol = lambda i: bol.get(i, {}).get('uitkomst') == 'ok'
zonder_knop = next(i for i in modellen if not heeft_bol(i) and not (cb.get(i) or {}).get('in_feed') and not amazon(i))
toc = ('<nav class="rmk-toc" aria-labelledby="toc"><b id="toc" style="font-family: var(--rmk-font-display)">In deze gids</b>'
       '<ol><li><a href="#a">A</a></li></ol></nav>')
kaart = ('<article class="rmk-product" aria-labelledby="p-x"><div class="rmk-product__head rmk-product__head--nomedia"><div class="rmk-product__title">'
         '<h3 id="p-x">X</h3><div class="rmk-scorecell" data-rmk-score data-scores="" data-model="M057"></div></div></div>'
         '<div class="rmk-product__aside rmk-offers"><div class="rmk-offer"></div></div></article>')
html = lambda s: f'<!-- wp:html -->\n{s}\n<!-- /wp:html -->'
paginas = [
    {'id': 901, 'slug': 'p-snel', 'raw': html(f'<p>Intro</p>\n<p>Twee draadloze modellen met een hoge score in ons eigen model:</p>\n[rmk_snelkeuze model="M015,M002"]\n<h2 id="verder">Verder</h2>')},
    {'id': 902, 'slug': 'p-kaart-eerst', 'raw': html(kaart) + '\n' + html('[rmk_snelkeuze model="M015"]')},
    {'id': 903, 'slug': 'p-zonder-knop', 'raw': html(f'[rmk_snelkeuze model="{zonder_knop},M999,M015"]')},
    {'id': 904, 'slug': 'p-alleen-zonder-knop', 'raw': html(f'[rmk_snelkeuze model="{zonder_knop}"]')},
    {'id': 905, 'slug': 'p-onbekend', 'raw': html('[rmk_snelkeuze model="M999"]')},
    {'id': 906, 'slug': 'p-toc', 'raw': html(toc)},
    {'id': 907, 'slug': 'p-toc-ander', 'raw': html(toc.replace('In deze gids', 'Op deze pagina'))},
]
json.dump(paginas, open(os.path.join(W, 'snel-paginas.json'), 'w'), ensure_ascii=False)
uit = {}
for modus in ('live', 'zonder'):
    u = os.path.join(W, f'snel-{modus}.json')
    subprocess.run(['php', os.path.join(HIER, 'thema-paginas.php'), T, modus, os.path.join(W, 'snel-paginas.json'), MOD, BOL, CB, u], check=True, capture_output=True)
    uit[modus] = json.load(open(u, encoding='utf-8'))
    t(f'{modus}: geen HTTP-verzoeken', not uit[modus]['verzoeken'])
L, Z = uit['live']['paginas'], uit['zonder']['paginas']

h = L['p-snel']
rijen = re.findall(r'<div class="rmk-snelkeuze__rij[^"]*" data-model="(M\d+)">(.*?)</div></div></div>(?=<div class="rmk-snelkeuze__rij|</div>)', h, re.S)
t('twee rijen, in de opgegeven volgorde M015, M002', [r[0] for r in rijen] == ['M015', 'M002'], str([r[0] for r in rijen]))
for mid in ('M015', 'M002'):
    m = modellen[mid]
    blok = h[h.find(f'data-model="{mid}">'):]
    blok = blok[:blok.find('rmk-snelkeuze__rij', 20)] if 'rmk-snelkeuze__rij' in blok[20:] else blok
    t(f'{mid}: modelnaam "{m["naam"]}"', f'<p class="rmk-snelkeuze__naam">{m["naam"]}</p>' in blok)
    nav = {'rtk+vision': 'RTK + camera', 'lidar+vision': 'LiDAR + camera', 'lidar': 'LiDAR', 'rtk': 'RTK'}.get(m['specs']['navigatie']['waarde'].lower(), m['specs']['navigatie']['waarde'])
    opp = f"{int(m['specs']['max_tuingrootte_m2']['waarde']):,}".replace(',', '.') + ' m²'
    t(f'{mid}: kenmerk "{nav} · tot {opp}" uit de kaartgegevens', f'<p class="rmk-snelkeuze__kenmerk">{nav} · tot {opp}</p>' in blok, re.findall(r'kenmerk">([^<]*)', blok))
    t(f'{mid}: functiescore in de rij (data-ssr, zelfde cel als de scoretabel)', 'class="rmk-scorecell" data-rmk-score data-ssr="1" data-kind="functie"' in blok)
    t(f'{mid}: Bol-regel met rel="sponsored nofollow" en data-rmk-bol-model (klikmeting, prijs via rmk.js)',
      f'data-rmk-bol-model="{mid}"' in blok and 'rel="sponsored nofollow" data-rmk-bol-link>Bekijk bij bol.com</a>' in blok)
    t(f'{mid}: Bol-link met partnercode en subid van de pagina', 's=1549381' in blok and 'subid=p-snel' in blok, re.findall(r'subid=[^"&]*', blok))
t('geen analyse, geen plus- en minpunten, geen specificatiekaart in de snelkeuze', not re.search(r'rmk-analyse|rmk-proscons|rmk-pros|rmk-cons|rmk-speccard', h))
t('geen winkelnaam bij een prijs in de HTML (prijs komt alleen via rmk.js)', 'euro' not in re.sub(r'<[^>]+>', ' ', h.split('rmk-snelkeuze')[1] if 'rmk-snelkeuze' in h else h))
t('advertentieregel precies 1x', h.count('class="rmk-affnote"') == 1, h.count('class="rmk-affnote"'))
t('advertentieregel direct boven het blok, niet in een rij', '</p><div class="rmk-snelkeuze" data-rmk-snelkeuze>' in h and h.find('rmk-affnote') < h.find('rmk-snelkeuze'))
t('noot "Functiescore: wat deze maaier kan. Hoe we scoren" 1x onder het blok', h.count('rmk-snelkeuze__noot') == 1 and 'Functiescore: wat deze maaier kan. <a href="/hoe-we-beoordelen/">Hoe we scoren</a>' in h)

h = L['p-kaart-eerst']
t('kaart vóór de snelkeuze: advertentieregel 1x, boven de kaart', h.count('class="rmk-affnote"') == 1 and h.find('rmk-affnote') < h.find('<article'))
h = L['p-zonder-knop']
t(f'model zonder winkelknop ({zonder_knop}): rij zonder knoppenvak', f'rmk-snelkeuze__rij rmk-snelkeuze__rij--zonder-knop" data-model="{zonder_knop}"' in h
  and h.count('rmk-snelkeuze__knoppen') == 1)
t('onbekend model (M999) overgeslagen', 'M999' not in h and len(rijen_in(h)) == 2, str(rijen_in(h)))
t('advertentieregel boven het blok ook als de eerste rij geen knop heeft', h.count('class="rmk-affnote"') == 1 and h.find('rmk-affnote') < h.find('rmk-snelkeuze'))
h = L['p-alleen-zonder-knop']
t('alleen modellen zonder knop: geen knoppenvak en geen advertentieregel', 'rmk-snelkeuze__knoppen' not in h and 'rmk-affnote' not in h)
t('alleen onbekende modellen: niets voor bezoekers', '<div class="rmk-snelkeuze' not in L['p-onbekend'])
h = Z['p-snel']
t('zonder schakelaars: rijen zonder knoppen, geen advertentieregel, geen winkellinks',
  rijen_in(h) == ['M015', 'M002'] and 'rmk-snelkeuze__knoppen' not in h and 'rmk-affnote' not in h and not re.search(r'bol\.com|awin1|amazon\.nl', h))

h = L['p-toc']
t('"In deze gids": details, standaard open, summary met id "toc"', '<nav class="rmk-toc rmk-toc--klap" aria-labelledby="toc"><details class="rmk-toc__details" open><summary id="toc" style="font-family: var(--rmk-font-display)">In deze gids</summary><ol>' in h)
t('"In deze gids": script direct na de nav klapt dicht onder 600 px', '</nav><script>(function(d){if(d&&window.matchMedia&&window.matchMedia("(max-width: 599.98px)").matches){d.open=false;}})' in h)
t('"Op deze pagina" ongewijzigd', L['p-toc-ander'].strip() == paginas[6]['raw'].replace('<!-- wp:html -->\n', '').replace('\n<!-- /wp:html -->', '').strip())

print(f'\n{fout} FOUT' if fout else '\nAlles OK')
sys.exit(1 if fout else 0)
