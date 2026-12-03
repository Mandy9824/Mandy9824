"""Ronde 133, punt 6: snelkeuze bovenaan op /mova-dreame-robotmaaier/ (#351) en /robotmaaier-zonder-draad/ (#11).

Zelfde plek en opbouw als op /stihl-robotmaaier/: bovenaan de inhoud, direct onder het eerlijkheidsblok. Eén
antwoordzin ("Het korte antwoord."), dan [rmk_snelkeuze], dan de uitleg (de bestaande alinea, zonder het label).

Modellen (winkelstatus van de site zelf, Bol-ronde 3-12 08:15 en Coolblue-feed 3-12 04:30; het thema toont een knop
alleen bij een geldig aanbod):
- #351: M008 Dreame A1 Pro (Coolblue op voorraad, 921) en M004 Mova LiDAX Ultra 800 (Bol, partner VERKTER, 1.040,16).
  Volgorde op score (82,3 en 80,5). Let op: v6 (Maandcontrole) noemt M004 bij Bol "niet leverbaar".
- #11: de twee hoogst scorende modellen zonder draad met een echte Bol- of Coolblue-knop: M069 (96,4), M015 (94,5,
  uitlopend, knoppen uit), M070 (94,5) en M010/M059/M060 (87,3) hebben er geen; M016 (90,9) alleen Amazon (Bol geen
  aanbod). Dus M002 Navimow i206 AWD (90,9; Bol, verkoper bol.com, 899) en M056 Roborock RockNeo Q105 (85,9; Coolblue
  768 op voorraad, Bol partner 799; gelijk met de Q110, die duurder is).
Gebruik: python3 scripts/ronde133_snelkeuze.py [--proef-concept | --schrijf]
"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import affiliate_teksten_lib as L
from ronde133_lib import SCHRIJF, api, pagina, schrijf_pagina

PROEF = '--proef-concept' in sys.argv and not SCHRIJF
LABEL = '<p><strong>Het korte antwoord.</strong> '
PAGINAS = {
    351: ('Wil je direct bestellen, kies dan de Dreame A1 Pro (tot 2.000 m²) of de Mova LiDAX Ultra 800 (tot 800 m²): '
          'allebei met LiDAR, zonder draad of antenne.', 'M008,M004'),
    11: ('Wil je direct bestellen, kies dan de Segway Navimow i206 AWD (tot 600 m²) of de Roborock RockNeo Q105 '
         '(tot 500 m²): de twee best scorende modellen zonder draad die bij onze controle op 3 december 2026 bij '
         'bol.com of Coolblue te koop waren.', 'M002,M056'),
}


def nieuw_raw(raw, zin, modellen):
    if 'rmk_snelkeuze' in raw:
        sys.exit('Er staat al een snelkeuze op de pagina.')
    if raw.count(LABEL) != 1:
        sys.exit(f'"Het korte antwoord" {raw.count(LABEL)} keer.')
    blok = f'{LABEL}{zin}</p>\n[rmk_snelkeuze model="{modellen}"]\n<p>'
    return raw.replace(LABEL, blok)


def main():
    for pid, (zin, modellen) in PAGINAS.items():
        p = pagina(pid)
        raw = nieuw_raw(p['content']['raw'], zin, modellen)
        print(f'#{pid}: antwoordzin + [rmk_snelkeuze model="{modellen}"], daarna de bestaande uitleg zonder label')
        if PROEF:
            t = api('wp/v2/pages', {'title': f'TIJDELIJK proef ronde 133 {p["slug"]} (wordt verwijderd)', 'status': 'draft',
                                    'content': raw, 'featured_media': p['featured_media']})
            try:
                q = api(f'wp/v2/pages/{t["id"]}?context=edit')
                html = q['content']['rendered']
                i = html.find('rmk-snelkeuze')
                d = os.environ.get('PROEF_UIT', '.')
                open(os.path.join(d, f'proef-r133-{pid}.html'), 'w').write(html)
                print(f'   concept {t["id"]}: snelkeuze gevonden: {i > 0}; bol-knoppen {html.count("data-rmk-bol-link")}, '
                      f'coolblue-knoppen {html.count("data-rmk-cb-link")}, rijen zonder knop {html.count("rij--zonder-knop")}')
            finally:
                req = urllib.request.Request(L.ROOT + f'wp/v2/pages/{t["id"]}?force=true', method='DELETE', headers={'Authorization': L._auth()})
                with urllib.request.urlopen(req, timeout=60) as r:
                    print('   tijdelijk concept definitief verwijderd:', json.load(r).get('deleted'))
        elif SCHRIJF:
            schrijf_pagina(pid, p, raw, 'snelkeuze')
    if not SCHRIJF and not PROEF:
        print('Proefdraai: niets geschreven (gebruik --proef-concept of --schrijf).')


if __name__ == '__main__':
    main()
