#!/usr/bin/env python3
"""Ronde 123: /robotmaaier-test-consumentenbond/ (#13, live) één blok invoegen (opdracht Mandy, na thema 1.3.19), via
ronde88_lib.pas_toe: kopie vooraf, het anker precies 1x, status blijft publish. Geen herbouw; verder niets gewijzigd.
Plek: in het hoofdartikel direct na de alinea "Het korte antwoord." en vóór <h2 id="welke-robotmaaier-tests-bestaan-er">.
Blok: H2 "Snel naar ons koopadvies", tekst, tabel met zes gidsen, de regel "Twee draadloze modellen met een hoge score in
ons eigen model:" en [rmk_snelkeuze model="M015,M002"] (in de md: {{snelkeuze model=M015,M002}}; inc/snelkeuze.php).
Weigert zolang het actieve thema ouder is dan 1.3.19 (dan zou de shortcode als tekst op de pagina staan).
Gebruik:  python3 scripts/ronde123.py [--proef-concept | --schrijf]
  --proef-concept: nieuwe inhoud in een TIJDELIJK concept (nooit gepubliceerd), weergave naar scripts/ronde123/proef.json,
                   concept daarna definitief verwijderd.
"""
import html, json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import affiliate_teksten_lib as L
from affiliate_teksten_lib import api
from ronde88_lib import pas_toe

SCHRIJF = '--schrijf' in sys.argv
PROEF = '--proef-concept' in sys.argv and not SCHRIJF
PID = 13
ANKER = '<h2 id="welke-robotmaaier-tests-bestaan-er">Welke robotmaaier tests bestaan er?</h2>'
VOOR = 'We nemen geen testcijfers over: die zijn van de organisaties zelf.</p>\n'
RIJEN = [('Geen begrenzingsdraad, alle tuinen', '/robotmaaier-zonder-draad/', 'Robotmaaier zonder draad'),
         ('Kleine tuin', '/robotmaaier-kleine-tuin/', 'Robotmaaier voor een kleine tuin'),
         ('Grote tuin', '/robotmaaier-grote-tuin/', 'Robotmaaier voor een grote tuin'),
         ('Helling', '/robotmaaier-helling/', 'Robotmaaier voor een helling'),
         ('Stil maaien', '/stilste-robotmaaier/', 'Stilste robotmaaier'),
         ('Regen en schoonspuiten', '/robotmaaier-in-de-regen/', 'Robotmaaier in de regen')]
e = lambda t: html.escape(t, quote=False)
BLOK = ('<h2 id="snel-naar-ons-koopadvies">Snel naar ons koopadvies</h2>\n'
        '<p>Een test geeft geen advies voor jouw tuin. Kies hieronder wat bij jou past; in elke gids staan onze eigen scores en de bronnen erbij.</p>\n'
        '<div class="rmk-tablewrap"><table class="rmk-table"><thead><tr><th scope="col">Jouw situatie</th><th scope="col">Lees</th></tr></thead><tbody>'
        + ''.join(f'<tr><th scope="row">{e(s)}</th><td><a href="{u}">{e(t)}</a></td></tr>' for s, u, t in RIJEN)
        + '</tbody></table></div>\n'
        '<p>Twee draadloze modellen met een hoge score in ons eigen model:</p>\n'
        '[rmk_snelkeuze model="M015,M002"]\n')
STAPPEN = [(VOOR + ANKER, VOOR + BLOK + ANKER, 'Blok "Snel naar ons koopadvies" na het korte antwoord, vóór "Welke robotmaaier tests bestaan er?"')]

if __name__ == '__main__':
    versie = api('wp/v2/themes?status=active&_fields=version')[0]['version']
    if tuple(int(x) for x in versie.split('.')) < (1, 3, 19):
        sys.exit(f'Actief thema {versie}: [rmk_snelkeuze] bestaat pas vanaf 1.3.19. Niets gewijzigd.')
    if PROEF:
        p = api(f'wp/v2/pages/{PID}?context=edit')
        raw = p['content']['raw']
        assert raw.count(VOOR + ANKER) == 1, 'anker niet precies 1x'
        t = api('wp/v2/pages', {'title': 'TIJDELIJK proef ronde 123 (wordt verwijderd)', 'status': 'draft', 'content': raw.replace(VOOR + ANKER, VOOR + BLOK + ANKER)})
        try:
            q = api(f'wp/v2/pages/{t["id"]}?context=edit')
            os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde123'), exist_ok=True)
            json.dump({'rendered': q['content']['rendered'], 'status': q['status']},
                      open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde123', 'proef.json'), 'w'), ensure_ascii=False)
            print('tijdelijk concept', t['id'], q['status'], '-> weergave opgehaald')
        finally:
            req = urllib.request.Request(L.ROOT + f'wp/v2/pages/{t["id"]}?force=true', method='DELETE', headers={'Authorization': L._auth()})
            with urllib.request.urlopen(req, timeout=60) as r:
                print('tijdelijk concept definitief verwijderd:', json.load(r).get('deleted'))
        sys.exit(0)
    raw, meld = pas_toe(PID, STAPPEN, SCHRIJF, 'r123')
    if not SCHRIJF:
        sys.exit(1 if meld else 0)
    q = api(f'wp/v2/pages/{PID}?context=edit&_fields=status,content')
    r = q['content']['raw']
    ok = q['status'] == 'publish' and r.count(BLOK) == 1 and r.count('id="snel-naar-ons-koopadvies"') == 1 and r.count(ANKER) == 1
    print('status', q['status'], '| blok precies 1x en anker 1x:', ok)
    print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data']))
    sys.exit(0 if ok else 1)
