#!/usr/bin/env python3
"""Tests voor inc/mesjesknop.php (thema 1.3.20) via tests/thema-paginas.php (echte themacode, geen netwerk).
Gebruik: python3 -I tests/mesjesknop-test.py <themamap>/robotmaaierkompas <modellen.json> <bol-status.json> <cb-status.json> <werkmap>
Gebruikt het blok uit scripts/ronde129/mesjes-koopblok.md (omzetting van scripts/ronde129_mesjes.py).
"""
import json, os, re, subprocess, sys
from urllib.parse import urlparse, parse_qs

T, MOD, BOL, CB, W = sys.argv[1:6]
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HIER), 'scripts'))
os.environ.setdefault('RMK_WP_APP_PASSWORD', 'x')  # ronde129_mesjes importeert de API-hulp; er wordt niets opgevraagd
import ronde129_mesjes as M
fout = 0


def t(naam, ok, info=''):
    global fout
    print(('OK   ' if ok else 'FOUT ') + naam + (f'  ({info})' if info and not ok else ''))
    fout += 0 if ok else 1


REG = {'9300000129723346': 'https://www.bol.com/nl/nl/p/husqvarna-robotmaaier-mesjes-carbon-steel-9-stuks/9300000129723346/',
       '9300000030166017': 'https://www.bol.com/nl/nl/p/husqvarna-endurance-mesjes-robotmaaier/9300000030166017/',
       '9300000284868542': 'https://www.bol.com/nl/nl/p/roborock-reservemessen-robotmaaier-12-stuks-originele-vervangende-mesjes-voor-q-s-en-z-serie-robotmaaiers/9300000284868542/'}
AMZ = ['B0C8G2THPV', 'B0BVBY8TXY', 'B06WP6YRKS', 'B0DW9FV7HV', 'B0HCNML85S', 'B0DTY9CBKN']
h = lambda s: f'<!-- wp:html -->\n{s}\n<!-- /wp:html -->'
kaart = ('<article class="rmk-product" aria-labelledby="p-x"><div class="rmk-product__head rmk-product__head--nomedia"><div class="rmk-product__title">'
         '<h3 id="p-x">X</h3><div class="rmk-scorecell" data-rmk-score data-scores="" data-model="M057"></div></div></div>'
         '<div class="rmk-product__aside rmk-offers"><div class="rmk-offer"></div></div></article>')
paginas = [
    {'id': 236, 'slug': 'robotmaaier-mesjes', 'raw': h('<article class="rmk-prose"><p><strong>Het korte antwoord.</strong> Tekst.</p>\n' + M.BLOK + '<h2 id="x">Verder</h2></article>')},
    {'id': 911, 'slug': 'p-twee-blokken', 'raw': h('<p>Een [rmk_mesjesknop winkel="amazon" id="B0DTY9CBKN"] los.</p>\n<p>Tussentekst.</p>\n'
                                                  '<div class="rmk-tablewrap"><table class="rmk-table"><tbody><tr><td>[rmk_mesjesknop winkel="bol" id="9300000284868542"]</td></tr></tbody></table></div>')},
    {'id': 912, 'slug': 'p-kaart-dan-mesjes', 'raw': h(kaart) + '\n' + h('<div class="rmk-tablewrap"><table class="rmk-table"><tbody><tr><td>[rmk_mesjesknop winkel="amazon" id="B06WP6YRKS"]</td></tr></tbody></table></div>')},
    {'id': 913, 'slug': 'p-onbekend', 'raw': h('<p>[rmk_mesjesknop winkel="bol" id="9300000000000001"] [rmk_mesjesknop winkel="amazon" id="9300000129723346"] [rmk_mesjesknop winkel="coolblue" id="975016"]</p>')},
]
json.dump(paginas, open(os.path.join(W, 'mes-paginas.json'), 'w'), ensure_ascii=False)
uit = {}
for modus in ('live', 'zonder'):
    u = os.path.join(W, f'mes-{modus}.json')
    subprocess.run(['php', os.path.join(HIER, 'thema-paginas.php'), T, modus, os.path.join(W, 'mes-paginas.json'), MOD, BOL, CB, u], check=True, capture_output=True)
    uit[modus] = json.load(open(u, encoding='utf-8'))
    t(f'{modus}: geen HTTP-verzoeken', not uit[modus]['verzoeken'])
L, Z = uit['live']['paginas'], uit['zonder']['paginas']

p = L['robotmaaier-mesjes']
knoppen = re.findall(r'<span class="rmk-mesjesknop" data-rmk-mesje="(bol|amazon):([A-Z0-9]+)"><a class="rmk-btn rmk-btn--primary" href="([^"]+)" rel="sponsored nofollow">(Bekijk bij bol\.com|Bekijk bij Amazon)</a></span>', p)
t('9 knoppen, in de volgorde van de md', [k[1] for k in knoppen] == ['9300000129723346', '9300000030166017', 'B0C8G2THPV', 'B0BVBY8TXY', 'B06WP6YRKS', 'B0DW9FV7HV', 'B0HCNML85S', 'B0DTY9CBKN', '9300000284868542'], [k[1] for k in knoppen])
for w, i, href, tekst in knoppen:
    href = href.replace('&#038;', '&')
    if w == 'bol':
        q = parse_qs(urlparse(href).query)
        t(f'Bol {i}: partnerlink met s=1549381, f=api, subid=robotmaaier-mesjes, juiste productpagina, tekst "Bekijk bij bol.com"',
          href.startswith('https://partner.bol.com/click/click?p=2&t=url&s=1549381&f=api&url=') and q.get('subid') == ['robotmaaier-mesjes'] and q.get('url') == [REG[i]] and tekst == 'Bekijk bij bol.com', href)
    else:
        t(f'Amazon {i}: https://www.amazon.nl/dp/{i}?tag=robotmaaier-21, tekst "Bekijk bij Amazon"', href == f'https://www.amazon.nl/dp/{i}?tag=robotmaaier-21' and tekst == 'Bekijk bij Amazon', href)
t('geen prijs en geen afbeelding in het blok', not re.search(r'euro|€|<img|data-rmk-bol-prijs|data-rmk-foto', p))
t('geen shortcode of {{ meer zichtbaar', '[rmk_' not in p and '{{' not in p)
t('advertentieregel precies 1x, direct boven de tabel', p.count('class="rmk-affnote"') == 1 and re.search(r'<p class="rmk-affnote">(?:(?!</p>).)*</p><div class="rmk-tablewrap"><table class="rmk-table"><thead><tr><th scope="col">Merk</th>', p) is not None)
t('tekst van het blok ongewijzigd (kop, uitleg en "Wat we niet hebben opgenomen")', 'Originele mesjes kopen</h2>' in p and 'Kijk daarom altijd in de handleiding' in p and 'Wat we niet hebben opgenomen:' in p)
t('geen modelregels (data-rmk-bol-model, data-rmk-amazon) gemaakt', 'data-rmk-bol-model' not in p and 'data-rmk-amazon=' not in p)

p = L['p-twee-blokken']
t('twee blokken (alinea en tabel): elk één advertentieregel', p.count('class="rmk-affnote"') == 2 and p.index('rmk-affnote') < p.index('B0DTY9CBKN') and p.rindex('rmk-affnote') < p.index('9300000284868542') and p.rindex('rmk-affnote') > p.index('Tussentekst'))
p = L['p-kaart-dan-mesjes']
t('productkaart en daarna mesjestabel: regel boven de kaart en boven de tabel', p.count('class="rmk-affnote"') == 2 and p.index('rmk-affnote') < p.index('<article') and p.rindex('rmk-affnote') > p.index('</article>'))
p = L['p-onbekend']
t('onbekend product, verkeerde winkel of Coolblue: geen knop en geen advertentieregel', 'rmk-mesjesknop' not in p and 'rmk-affnote' not in p and 'href' not in p)
p = Z['robotmaaier-mesjes']
t('zonder schakelaars: geen knoppen, geen advertentieregel, geen winkellinks, tekst wel', 'rmk-mesjesknop' not in p and 'rmk-affnote' not in p and not re.search(r'bol\.com/|amazon\.nl', p.replace('Bol en Amazon.nl', '')) and 'Originele mesjes kopen' in p)

print(f'\n{fout} FOUT' if fout else '\nAlles OK')
sys.exit(1 if fout else 0)
