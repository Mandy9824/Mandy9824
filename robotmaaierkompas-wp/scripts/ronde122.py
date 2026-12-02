#!/usr/bin/env python3
"""Ronde 122: /robotmaaier-test-consumentenbond/ (#13, live) één blok invoegen (opdracht Mandy), via ronde88_lib.pas_toe:
kopie vooraf, het anker moet precies 1x voorkomen, status blijft publish. Geen herbouw uit de md; verder niets gewijzigd
(ook de inhoudsopgave "In deze gids" niet).
Plek: in het hoofdartikel direct na de alinea "Het korte antwoord." en vóór <h2 id="welke-robotmaaier-tests-bestaan-er">.
Blok: H2 "Snel naar ons koopadvies", tekst, tabel met zes gidsen, regel en twee productkaarten (patroon productbox):
M015 Segway Navimow i210 LiDAR Pro (96,4) en M002 Segway Navimow i206 AWD (92,7). Het thema vult specificaties,
prijsblok en winkelregels (Bol, Coolblue, Amazon volgens prijstaken en schakelaars) en zet de regel "Advertentie: …"
boven de eerste winkelknop; klik.js telt klikken. Geen winkellinks in de inhoud zelf.
Gebruik:  python3 scripts/ronde122.py [--proef-concept | --schrijf]
  --proef-concept: zet de nieuwe inhoud in een TIJDELIJK concept (nooit gepubliceerd), haalt de weergave op naar
                   scripts/ronde122/proef.json en verwijdert het concept daarna definitief.
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe

SCHRIJF = '--schrijf' in sys.argv
PROEF = '--proef-concept' in sys.argv and not SCHRIJF
PID = 13
ANKER = '<h2 id="welke-robotmaaier-tests-bestaan-er">Welke robotmaaier tests bestaan er?</h2>'
VOOR = 'We nemen geen testcijfers over: die zijn van de organisaties zelf.</p>\n'
KAARTEN = ['M015', 'M002']
RIJEN = [('Geen begrenzingsdraad, alle tuinen', '/robotmaaier-zonder-draad/', 'Robotmaaier zonder draad'),
         ('Kleine tuin', '/robotmaaier-kleine-tuin/', 'Robotmaaier voor een kleine tuin'),
         ('Grote tuin', '/robotmaaier-grote-tuin/', 'Robotmaaier voor een grote tuin'),
         ('Helling', '/robotmaaier-helling/', 'Robotmaaier voor een helling'),
         ('Stil maaien', '/stilste-robotmaaier/', 'Stilste robotmaaier'),
         ('Regen en schoonspuiten', '/robotmaaier-in-de-regen/', 'Robotmaaier in de regen')]
e = lambda t: html.escape(t, quote=False)
modellen = {m['id']: m for m in api('rmk/v1/modellen')['data']['modellen']}


def kaart(mid):  # zelfde opmaak als ronde119_bouw.py
    m = modellen[mid]
    s = m['scores']
    f = lambda v: '' if v is None else str(v)
    ds = '; '.join(f'{k}={f(s.get(k))}' for k in ('betrouwbaarheid', 'navigatie', 'prijskwaliteit', 'hellingen', 'app', 'veiligheid', 'geluid')) + '; reviews='
    a = 'p-' + m['slug']
    return (f'<article class="rmk-product" aria-labelledby="{a}">\n'
            f'  <div class="rmk-product__head rmk-product__head--nomedia" style="grid-template-columns: 1fr">\n'
            f'    <div class="rmk-product__title">\n'
            f'      <h3 id="{a}">{e(m["naam"])}</h3>\n'
            f'      <div class="rmk-scorecell" data-rmk-score data-scores="{ds}" data-model="{mid}"><div class="rmk-minis"><b data-out="total">–</b><small data-out="kind">Score</small></div><span class="rmk-provisional" data-out="label" hidden></span></div>\n'
            f'    </div>\n  </div>\n  <div class="rmk-product__aside rmk-offers">\n    <div class="rmk-offer"></div>\n  </div>\n</article>\n')


BLOK = ('<h2 id="snel-naar-ons-koopadvies">Snel naar ons koopadvies</h2>\n'
        '<p>Een test geeft geen advies voor jouw tuin. Kies hieronder wat bij jou past; in elke gids staan onze eigen scores en de bronnen erbij.</p>\n'
        '<div class="rmk-tablewrap"><table class="rmk-table"><thead><tr><th scope="col">Jouw situatie</th><th scope="col">Lees</th></tr></thead><tbody>'
        + ''.join(f'<tr><th scope="row">{e(s)}</th><td><a href="{u}">{e(t)}</a></td></tr>' for s, u, t in RIJEN)
        + '</tbody></table></div>\n'
        '<p>Twee draadloze modellen met een hoge score in ons eigen model:</p>\n'
        + ''.join(kaart(m) for m in KAARTEN))
STAPPEN = [(VOOR + ANKER, VOOR + BLOK + ANKER, 'Blok "Snel naar ons koopadvies" na het korte antwoord, vóór "Welke robotmaaier tests bestaan er?"')]

if PROEF:
    p = api(f'wp/v2/pages/{PID}?context=edit')
    raw = p['content']['raw']
    assert raw.count(VOOR + ANKER) == 1, 'anker niet precies 1x'
    nieuw = raw.replace(VOOR + ANKER, VOOR + BLOK + ANKER)
    t = api('wp/v2/pages', {'title': 'TIJDELIJK proef ronde 122 (wordt verwijderd)', 'status': 'draft', 'content': nieuw})
    try:
        q = api(f'wp/v2/pages/{t["id"]}?context=edit')
        os.makedirs(os.path.join(os.path.dirname(__file__), 'ronde122'), exist_ok=True)
        json.dump({'rendered': q['content']['rendered'], 'status': q['status']},
                  open(os.path.join(os.path.dirname(__file__), 'ronde122', 'proef.json'), 'w'), ensure_ascii=False)
        print('tijdelijk concept', t['id'], q['status'], '-> weergave opgehaald')
    finally:
        import urllib.request, affiliate_teksten_lib as L
        req = urllib.request.Request(L.ROOT + f'wp/v2/pages/{t["id"]}?force=true', method='DELETE', headers={'Authorization': L._auth()})
        with urllib.request.urlopen(req, timeout=60) as r:
            print('tijdelijk concept definitief verwijderd:', json.load(r).get('deleted'))
    sys.exit(0)

raw, meld = pas_toe(PID, STAPPEN, SCHRIJF, 'r122')
if not SCHRIJF:
    sys.exit(1 if meld else 0)
q = api(f'wp/v2/pages/{PID}?context=edit&_fields=status,content')
r = q['content']['raw']
ok = q['status'] == 'publish' and r.count(BLOK) == 1 and r.count('id="snel-naar-ons-koopadvies"') == 1 and r.count(ANKER) == 1
print('status', q['status'], '| blok precies 1x en anker 1x:', ok)
print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))
sys.exit(0 if ok else 1)
