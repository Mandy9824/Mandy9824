"""Ronde 134, punt 3: productbox M015, "De opvolger, de H5 Pro, ..." -> "Het eerstvolgende nieuwe Navimow-model, de H5 Pro,
wordt begin 2027 verwacht." (de H5 Pro nergens als opvolger). Ook in scripts/modellen_analyse.json; controleert dat
"H5" daarna nergens samen met "opvolger" staat (modelgegevens en alle gepubliceerde pagina's). Zonder --schrijf: proefdraai.
"""
import copy, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ronde133_lib import SCHRIJF, api, pagina, tekst, schrijf_modellen

OUD = 'De opvolger, de H5 Pro, wordt begin 2027 verwacht.'
NIEUW = 'Het eerstvolgende nieuwe Navimow-model, de H5 Pro, wordt begin 2027 verwacht.'

live = api('rmk/v1/modellen')['data']
nieuw = copy.deepcopy(live)
m = next(x for x in nieuw['modellen'] if x['id'] == 'M015')
if m['analyse'].count(OUD) != 1:
    sys.exit('Zin niet precies 1x in de M015-analyse.')
m['analyse'] = m['analyse'].replace(OUD, NIEUW)
print('M015 analyse:', m['analyse'][:200])
schrijf_modellen(live, nieuw, 'r134-m015', {('M015', 'analyse')})
pad = 'scripts/modellen_analyse.json'
s = open(pad, encoding='utf-8').read()
if s.count(OUD) != 1:
    sys.exit(f'{pad}: zin {s.count(OUD)} keer.')
if SCHRIJF:
    open(pad, 'w', encoding='utf-8').write(s.replace(OUD, NIEUW))
# controle: H5 met "opvolger" in dezelfde zin
tekst_md = ' '.join(str(x.get('analyse') or '') for x in (api('rmk/v1/modellen')['data']['modellen'] if SCHRIJF else nieuw['modellen']))
hits = [z for z in re.split(r'(?<=\.)\s', tekst_md) if 'H5' in z and 'opvolger' in z.lower()]
for p in api('wp/v2/pages?per_page=100&_fields=id&status=publish'):
    t = tekst(pagina(p['id'])['content']['raw'])
    hits += [f'#{p["id"]}: {z}' for z in re.split(r'(?<=\.)\s', t) if 'H5' in z and 'opvolger' in z.lower()]
print('"H5" als opvolger nog gevonden:', hits or 'nergens')
print('Geschreven.' if SCHRIJF else 'Proefdraai: niets geschreven (gebruik --schrijf).')
