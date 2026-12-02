# robotmaaierkompas.nl — ontwerp naar WordPress

Versie 1.1 · scoremodel v1.0

## Wat zit erin

| Bestand | Doel |
|---|---|
| `tokens.css` | **Het enige tokenbestand.** Kleuren, typografie, ruimte, radius, schaduw, beweging als CSS-variabelen (`--rmk-*`). |
| `rmk.css` | Alle componenten en layout, mobiel eerst. Leest alleen tokens. Statusiconen zitten in de CSS. |
| `rmk.js` | Geen afhankelijkheden. Scoreberekening en label, vergelijkingsfilter, kostencalculator, keuzehulp, cookiebanner. |
| `patterns/*.php` | 17 componentpatronen + 12 paginapatronen (WordPress 6.2+). |
| `patterns-bron/` | De HTML-bronnen van de patronen. |
| `data/modellen.voorbeeld.json` | Opbouw van het modelbestand voor de kostencalculator (alleen placeholders). |
| `robotmaaierkompas-setup.php` | Laadt CSS/JS en instellingen, fonts, patronen, publicatiecontrole en affiliate-rel. |

## Installeren

1. Kopieer de map naar je (child)thema: `wp-content/themes/<thema>/robotmaaierkompas/`.
2. Voeg in `functions.php` toe: `require_once get_stylesheet_directory() . '/robotmaaierkompas/robotmaaierkompas-setup.php';`
3. Zet de fonts als WOFF2 in `robotmaaierkompas/fonts/` (Atkinson Hyperlegible 400/700, Schibsted Grotesk variabel). Niet laden vanaf Google-servers.
4. Maak `data/modellen.json` met `scripts/excel_naar_json.py` uit het modelbestand (alleen velden met bron en datum).
5. Zet `header` en `footer` in je template-parts; plaats `cookiebanner` één keer in de footer-template.

## Scoremodel v1.0

| Onderdeel | Gewicht | Sleutel in de HTML |
|---|---|---|
| Betrouwbaarheid uit reviews | 25% | `betrouwbaarheid` |
| Navigatie en dekking | 20% | `navigatie` |
| Prijs-kwaliteit | 20% | `prijskwaliteit` |
| Hellingen en terrein | 10% | `hellingen` |
| App en bediening | 10% | `app` |
| Veiligheid | 10% | `veiligheid` |
| Geluid | 5% | `geluid` |

- Elk onderdeel heeft een waarde van 0 tot 10. Balkbreedte = waarde × 10%.
- Eindscore 0 tot 100 = som van (gewicht × waarde) ÷ 10.
- Betrouwbaarheid geldt als onbekend bij minder dan 50 gelezen reviews (`data-reviews`).
- **Label wordt berekend, niet ingetypt** (in `rmk.js`):
  - 7 van 7 onderdelen bekend: **Eindscore**.
  - 5 of 6 bekend: **Functiescore** met het label "voorlopig, zonder [namen van de ontbrekende onderdelen]". Rekenregel: gewogen gemiddelde van alleen de bekende onderdelen, omgerekend naar 0 tot 100. *Deze rekenregel heb ik gekozen omdat hij niet in de opdracht stond; pas hem aan als je het anders wilt.*
  - Minder dan 5 bekend: **geen score**.
- Waarden invullen: in het scoreblok per onderdeel `data-value` (getal of leeg); in tabellen en kaarten in `data-scores="betrouwbaarheid=…; navigatie=…; …; reviews=…"`. Leeg = onbekend.
- De score wordt ook server-side berekend (`inc/score.php`, zelfde regels), zodat hij zonder JavaScript in de HTML staat. Weergave met één decimaal (92,7); rangschikken op de onafgeronde waarde. Shortcodes: `[rmk_scoreblok model="M002"]` en `[rmk_scoretabel modellen="M001,M002"]` lezen `data/modellen.json`.

## Statussen

| Status | Klasse | Betekenis |
|---|---|---|
| Gecontroleerd | `rmk-status--ok` | Gelezen in de handleiding of op de officiële pagina van de fabrikant |
| Fabrikantclaim | `rmk-status--maker` | Alleen een datasheet of reclame van de fabrikant |
| Winkelclaim | `rmk-status--shop` | Alleen een winkel noemt het |
| Tegenstrijdig | `rmk-status--conflict` | Bronnen verschillen; beide getoond, gerekend met de minst gunstige waarde |
| Niet gevonden | `rmk-status--missing` | Geen bron gevonden |

## Publicatiecontrole

Berichten en pagina's kunnen niet gepubliceerd of ingepland worden zolang de inhoud `[`, `Alfa`, `Beta` of `gepeild` bevat. Opslaan als concept kan wel. Blokcommentaar en geregistreerde shortcodes tellen niet mee; ingevoegde patronen wel. In de blokeditor zie je een foutmelding; in andere editors wordt de pagina een concept met een melding. Andere berichttypen toevoegen: filter `rmk_checked_post_types`.

Let op: template-onderdelen (header, footer) worden niet gecontroleerd. Zet daar dus geen placeholders in. (Er is geen KvK-nummer; dat is weggehaald.)

## Kostencalculator

- Geen standaardwaarden en geen voorinstelling. Alle velden zijn leeg tot de bezoeker iets invult of een model kiest.
- Velden: aanschaf, installatie, **eenmalige opties** (antidiefstalmodule, antenne of gateway), messen per jaar, accuprijs en levensduur, stroomverbruik en stroomprijs, **verbinding per jaar na de gratis periode** (met de gratis periode in jaren), onderhoud per jaar, aantal jaren.
- Kiest de bezoeker een model uit `data/modellen.json`, dan staat bij elk veld "Bron: … · datum". Velden zonder waarde in het bestand tonen "Niet in het modelbestand"; een zelf aangepast veld toont "Eigen invoer".
- Lege velden tellen niet mee en worden onder de uitkomst genoemd.

## Eigen vuistregel (keuzehulp en filter)

De marges zijn **eigen vuistregels, geen bron**: +30% op de oppervlakte voor een open gazon, +50% bij zones, bomen of smalle doorgangen. De reden: fabrikanten noemen de maximale oppervlakte onder gunstige omstandigheden. Beide plekken leggen dit uit op de pagina. De oude factor 1,25 in het filter is vervallen; filter en keuzehulp gebruiken nu dezelfde regel. Aanpassen: `window.rmkConfig.margin = {open: …, complex: …}` via het filter `rmk_config`.

## Affiliate-links

`rel="sponsored nofollow"` wordt toegevoegd aan links naar alle domeinen in `rmk_affiliate_domains()` (inclusief subdomeinen) en aan het eigen redirectpad `/ga/`. Bestaande rel-waarden blijven staan. In de lijst staan bol.com, Coolblue, Amazon.nl (en amzn.to), Awin (awin1.com, zenaps.com) en Daisycon (ds1.nl). Merkprogramma's voeg je later toe in die functie of via het filter `rmk_affiliate_domains`. Werkt in berichtinhoud, alle blokken (ook header en footer) en tekstwidgets.

## Menu

Beste robotmaaiers · Kopersgids · Vergelijkingen · Hulp en onderhoud · Hoe we beoordelen · Over ons (`/over-ons/`).

## Toegankelijkheid en snelheid

Alle tekst/achtergrond-paren ≥ 4,5:1, focusring, klikdoelen ≥ 44 px, `prefers-reduced-motion`. FAQ en mobiel menu werken zonder JS. Brede tabellen scrollen in een eigen vak.

## Toegevoegd bij de bouw (5 oktober 2026)

| Bestand | Doel |
|---|---|
| `inc/score.php` | Scoremodel v1.0 server-side, gelijk aan `rmk.js` (getest in `tests/score-test.php`). |
| `inc/bol.php` | Bol-partnerkoppeling (1.3.6): prijstaak 4× per dag (max. 10 verzoeken/s, token hergebruikt), prijs 12 uur geldig, Bol-regel en -foto alleen met de drie Bol-constanten én `RMK_AFFILIATE_ACTIVE`, affiliatelink `partner.bol.com/click/click?p=2&t=url&s=…&f=api&url=…&name=…&subid=<paginaslug>`, beheerroute `/rmk/v1/bol-status`. 1.3.7: prijs niet in de HTML maar via de publieke route `/rmk/v1/bol-prijs` (nooit gecachet, ingevuld door `rmk.js`), ronde stopt na de eerste tokenfout, `POST /rmk/v1/bol-ronde` (beheerders) start een ronde. |
| `inc/bol-bewaking.php` | Bewaking van de Bol-prijstaak (1.3.8): één e-mail (wp_mail, admin_email) per storing als de laatste geslaagde Bol-ronde ouder is dan 8 uur, met de tijd van de laatste ronde en de laatste fout, zonder secrets. Elk uur via een eigen taak en als reserve hooguit één keer per uur aan het einde van een verzoek. Zonder de Bol-constanten uit. |
| `inc/coolblue.php` | Coolblue via de Awin-productfeed (1.3.10): elke nacht (04:20) de gzip-CSV ophalen, met PHP uitpakken en regel voor regel lezen; alleen de producten uit het blok `coolblue` van de modelgegevens (blad Coolblue) bewaren (prijs, voorraad, afbeeldings-URL, productpagina), met tijdstip en SHA-256 van de uitgepakte feed. Coolblue-regel alleen met `RMK_COOLBLUE_FEED_URL`, `RMK_COOLBLUE_AWMID`, `RMK_COOLBLUE_AWAFFID` én `RMK_COOLBLUE_ACTIVE`, als het product in de laatste feed staat (in_stock 1, prijs > 0), de feed in 26 uur is opgehaald en in 48 uur veranderd. Prijs via `/rmk/v1/bol-prijs` (deel `coolblue`: model, prijs, tijdstip, winkel), knop naar `awin1.com/cread.php?awinmid=…&awinaffid=…&clickref=<model-slug>&ued=…`. Foto van Coolblue als er geen Bol-foto is, alleen van `https://coolblue.bynder.com` of (sinds 1.3.16) `https://image.coolblue.nl`, ongewijzigde feed-URL. Reserve: na 25 uur zonder ronde één ronde aan het einde van een verzoek. `POST /rmk/v1/coolblue-ronde` en `GET /rmk/v1/coolblue-status` (beheerders; sinds 1.3.15 per model ook `afbeelding_host` en `afbeelding_schema` van merchant_image_url, zonder de URL zelf), `wp rmk coolblue-ronde`. Bewaking: één e-mail per storing. |
| `inc/amazon.php` | Amazon-knop (1.3.13): statische link `https://www.amazon.nl/dp/<ASIN>?tag=<RMK_AMAZON_TAG>` met `rel="sponsored nofollow"`, "Bekijk bij Amazon" en daaronder "Je gaat naar Amazon.nl. Prijs, beschikbaarheid en verkoper bekijk je daar.", altijd onder de Bol- en Coolblue-regel. Alleen met een geldige `RMK_AMAZON_TAG` (eindigt op -21) én `RMK_AMAZON_ACTIVE`, en alleen bij modellen met blok `amazon` {asin, knop: true} in de modelgegevens (blad Amazon). Nooit bij M050 (`rmk_amazon_uitgesloten()`). Geen prijs, foto, beoordelingen of verzoeken naar Amazon. Zonder de constanten elke pagina byte voor byte gelijk aan 1.3.12. |
| `inc/affiliate-redirect.php` | `/ga/[winkel]/[model]/` met kliktelling (zonder persoonsgegevens), noindex, 302. |
| `inc/klikmeting.php` + `klik.js` | Klikmeting (1.3.17): bij een klik op een partnerknop (Bol, Coolblue, Amazon; `rel="sponsored"`) stuurt `klik.js` met `navigator.sendBeacon` alleen winkel, model-id en pad naar `POST /rmk/v1/klik`; opslag in `{prefix}rmk_clicks` (tijd, winkel, model, pagina). Geen cookie, IP-adres of browsergegevens; bots niet; alleen bestaande modellen en gepubliceerde pagina's; max. 5.000 per dag. Links blijven rechtstreeks. Weergave: Extra > Partnerklikken (laatste 30 dagen per pagina en winkel) en `GET /rmk/v1/klikken` (beheerders). |
| `inc/snelkeuze.php` + `css/rmk-snelkeuze.css` | 1.3.19. Shortcode `[rmk_snelkeuze model="M015,M002"]` (md: `{{snelkeuze model=…}}`): per model een compacte rij met naam, functiescore, kenmerk (navigatie · tot max. tuingrootte, uit `rmk_card_specs()`) en dezelfde Bol-, Coolblue- en Amazon-regels als de productbox (rel="sponsored nofollow", prijs via rmk.js, klikmeting); geen analyse of plus- en minpunten; zonder winkelregel geen knoppenvak; onbekend model overgeslagen. De regel "Advertentie: …" (inc/bol.php) komt één keer boven het blok. Inhoudsopgave "In deze gids": `<details>`, standaard open, onder 600 px door een klein script direct erachter dichtgeklapt (zonder JavaScript open); andere inhoudsopgaven ongewijzigd. |
| `inc/mesjesknop.php` | 1.3.20. Shortcode `[rmk_mesjesknop winkel="bol|amazon" id="…"]` (md: `{{mesjesknop winkel=… id=…}}`): één knop "Bekijk bij bol.com" of "Bekijk bij Amazon" voor een los product (mesjes), zonder prijs of afbeelding. Bol: partnerlink zoals de modelknoppen (`rmk_bol_link()`, subid = paginanaam), productpagina uit het register `rmk_mesjes_register()` (blad Mesjes, v3/v4); Amazon: `https://www.amazon.nl/dp/<ASIN>?tag=…`. Alleen producten uit het register en alleen met de bestaande schakelaars. rel="sponsored nofollow". Advertentieregel één keer per blok (tabel of alinea met mesjesknoppen). Klikmeting: `data-rmk-mesje="winkel:id"`; `inc/klikmeting.php` telt producten uit het register (product-ID in de kolom model), met hetzelfde dagmaximum. |
| `inc/techniek.php` | Meetcode pas na toestemming, schema-afspraken voor Yoast (Article/Person/BreadcrumbList, nooit Product/Review), WebP, noindex-vangnet. |
| `inc/bouw.php` | Gereedschap > Robotmaaierkompas: controles, paginastructuur als concepten, Yoast instellen (ook via `wp rmk …`). |
| `data/paginas.json` | De paginastructuur (hoofdstuk 2–4 en 7). |
| `fonts/` | Atkinson Hyperlegible 400/700 en Schibsted Grotesk variabel (WOFF2, latin, SIL OFL 1.1). |

Links in de patronen volgen nu de URL's uit hoofdstuk 2: `/hoe-we-beoordelen/`, `/over-ons/`, `/robotmaaier-kosten/`, `/robotmaaier-test-vergelijking/` (filtertabel), `/cookies/`, `/affiliate-melding/`, `/colofon/`, `/redactiebeleid/`. "KvK [nummer]" is weggehaald uit footer en juridisch patroon. `rmk.js` toont scores met één decimaal.
