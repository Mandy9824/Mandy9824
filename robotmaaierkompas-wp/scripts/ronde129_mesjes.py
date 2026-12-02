#!/usr/bin/env python3
"""Ronde 129: blok "Originele mesjes kopen" (scripts/ronde129/mesjes-koopblok.md, van Mandy, letterlijk) op /robotmaaier-mesjes/
(#236, live), direct onder de eerste alinea ("Het korte antwoord"), via ronde88_lib.pas_toe (kopie vooraf, anker precies 1x,
status blijft). {{mesjesknop winkel=… id=…}} wordt [rmk_mesjesknop winkel="…" id="…"] (thema 1.3.20, inc/mesjesknop.php).
Weigert zolang het actieve thema ouder is dan 1.3.20.
Gebruik:  python3 scripts/ronde129_mesjes.py [--proef-concept | --schrijf]
"""
import html, json, os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import affiliate_teksten_lib as L
from affiliate_teksten_lib import api

MD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ronde129', 'mesjes-koopblok.md')
PID = 236
e = lambda t: html.escape(t, quote=False)


def slugid(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def cel(t):
    t = e(t)
    return re.sub(r'\{\{mesjesknop winkel=(bol|amazon) id=([A-Za-z0-9]+)\}\}', r'[rmk_mesjesknop winkel="\1" id="\2"]', t)


def blok(md_tekst):
    uit = []
    for deel in re.split(r'\n\s*\n', md_tekst.strip()):
        r = deel.strip().split('\n')
        if r[0].startswith('## '):
            t = r[0][3:].strip()
            uit.append(f'<h2 id="{slugid(t)}">{e(t)}</h2>')
        elif r[0].startswith('|'):
            rijen = [[c.strip() for c in x.strip().strip('|').split('|')] for x in r if not re.match(r'^\|\s*-', x)]
            h = '<div class="rmk-tablewrap"><table class="rmk-table"><thead><tr>' + ''.join(f'<th scope="col">{e(c)}</th>' for c in rijen[0]) + '</tr></thead><tbody>'
            for x in rijen[1:]:
                h += '<tr><th scope="row">' + cel(x[0]) + '</th>' + ''.join(f'<td>{cel(c)}</td>' for c in x[1:]) + '</tr>'
            uit.append(h + '</tbody></table></div>')
        else:
            assert '{{' not in deel
            uit.append('<p>' + e(' '.join(x.strip() for x in r)) + '</p>')
    return '\n'.join(uit) + '\n'


BLOK = blok(open(MD, encoding='utf-8').read())

if __name__ == '__main__':
    from ronde88_lib import pas_toe
    SCHRIJF = '--schrijf' in sys.argv
    PROEF = '--proef-concept' in sys.argv and not SCHRIJF
    versie = api('wp/v2/themes?status=active&_fields=version')[0]['version']
    if tuple(int(x) for x in versie.split('.')) < (1, 3, 20):
        sys.exit(f'Actief thema {versie}: [rmk_mesjesknop] bestaat pas vanaf 1.3.20. Niets gewijzigd.')
    p = api(f'wp/v2/pages/{PID}?context=edit')
    raw = p['content']['raw']
    if 'rmk_mesjesknop' in raw or 'originele-mesjes-kopen' in raw:
        sys.exit('Het blok staat er al. Niets gewijzigd.')
    i = raw.index('<p><strong>Het korte antwoord.</strong>')
    alinea = raw[i:raw.index('</p>\n', i) + len('</p>\n')]
    assert raw.count(alinea) == 1 and alinea.count('<p') == 1
    STAPPEN = [(alinea, alinea + BLOK, 'Blok "Originele mesjes kopen" onder "Het korte antwoord"')]
    if PROEF:
        t = api('wp/v2/pages', {'title': 'TIJDELIJK proef ronde 129 (wordt verwijderd)', 'status': 'draft',
                                'content': raw.replace(alinea, alinea + BLOK), 'featured_media': p['featured_media']})
        try:
            q = api(f'wp/v2/pages/{t["id"]}?context=edit')
            json.dump({'rendered': q['content']['rendered']}, open(os.path.join(os.path.dirname(MD), 'proef.json'), 'w'), ensure_ascii=False)
            print('tijdelijk concept', t['id'], q['status'], '-> weergave opgehaald')
        finally:
            req = urllib.request.Request(L.ROOT + f'wp/v2/pages/{t["id"]}?force=true', method='DELETE', headers={'Authorization': L._auth()})
            with urllib.request.urlopen(req, timeout=60) as r:
                print('tijdelijk concept definitief verwijderd:', json.load(r).get('deleted'))
        sys.exit(0)
    _, meld = pas_toe(PID, STAPPEN, SCHRIJF, 'r129')
    if not SCHRIJF:
        sys.exit(1 if meld else 0)
    q = api(f'wp/v2/pages/{PID}?context=edit&_fields=status,content')['content']['raw']
    ok = q.count(BLOK) == 1 and q.index('Het korte antwoord') < q.index(BLOK)
    print('blok precies 1x, direct na het korte antwoord:', ok)
    print('LiteSpeed legen via de dataroute (modelgegevens ongewijzigd):', api('rmk/v1/modellen', api('rmk/v1/modellen')['data'])['modellen'])
    sys.exit(0 if ok else 1)
