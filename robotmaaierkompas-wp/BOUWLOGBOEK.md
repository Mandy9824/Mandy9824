# Bouwlogboek robotmaaierkompas.nl

Bouwronde 1, 5 oktober 2026. Ontwerp v1.1, scoremodel v1.0 (concept tot bevriezing).

## Eerst lezen: wat wel en niet op de echte site is gebeurd

**Op robotmaaierkompas.nl is niets veranderd.** De bouwomgeving kon de site niet bereiken: het netwerkbeleid van de omgeving weigert `robotmaaierkompas.nl` (en ook `bol.com`, `wordpress.org` en de Bol-API-documentatie). Ook het adres van de site stond niet in de opdracht; ik ben uitgegaan van `https://robotmaaierkompas.nl`.

Daarom heb ik alles gebouwd en getest op een **lokale kopie**: WordPress 7.1.2, Twenty Twenty-Five, Yoast SEO 28.6. Het resultaat is een installatiepakket plus een knop in wp-admin die stap 0 controleert en stap 2 en 7 uitvoert. Op de echte site doe je het zelf in ongeveer 20 minuten (zie [Installatie op de live site](#installatie-op-de-live-site)), of je laat de host toe in de omgevingsinstellingen en ik doe het in een volgende sessie.

Er is lokaal en live **niets gepubliceerd** en er zijn **geen artikelen** geschreven. Er staan geen specs, prijzen, reviewcijfers of bronnen in die niet uit het Excel-bestand komen.

Deze repository is **openbaar**. Daarom staan de blauwdruk, het Excel-bestand, wachtwoorden en API-sleutels er niet in (zie `.gitignore`).

---

## Stap 0: veiligheid

| Onderdeel | Lokaal | Live |
|---|---|---|
| Volledige back-up vooraf | Gedaan (database en wp-content, archief buiten de repo) | **Open**: hPanel > Back-ups, of een back-upplugin |
| "Zoekmachines niet laten indexeren" | Aan (`blog_public = 0`) | **Open** |
| Standaardvoorbeeldpagina's weg | "Hallo wereld", "Voorbeeldpagina" en het concept "Privacybeleid" verwijderd | **Open** |
| Lichte blokthema-basis met child theme | Twenty Twenty-Five + child theme `robotmaaierkompas-child` | **Open** (zip uploaden) |
| Toepassingswachtwoord met zo min mogelijk rechten | Aparte gebruiker `rmk-bouw` met rol **Redacteur** en eigen toepassingswachtwoord | **Open**, zie hieronder |
| Permalinks op berichtnaam | `/%postname%/` | **Open** |
| HTTPS controleren | Niet van toepassing (lokaal) | **Open**: kon niet testen. Controle staat in Gereedschap > Robotmaaierkompas |

**Over het toepassingswachtwoord.** Het wachtwoord dat je in de opdracht gaf hoort bij jouw eigen account. Dat account is waarschijnlijk beheerder, dus het heeft niet "zo min mogelijk rechten". Bovendien staat het nu in een chatgesprek. Mijn advies:
1. Trek dat toepassingswachtwoord in (Gebruikers > Profiel > Toepassingswachtwoorden).
2. Maak een aparte gebruiker, bijvoorbeeld `rmk-bouw`, met rol **Redacteur**. Dat is het minimum om pagina's als concept te maken en te bewerken. Geef die gebruiker een eigen toepassingswachtwoord.
3. Thema en plugins installeren kan een redacteur niet. Dat doe je eenmalig zelf als beheerder (stap 1 van de installatie hieronder).
4. Trek ook het wachtwoord van `rmk-bouw` in als de bouw klaar is (BLAUWDRUK hoofdstuk 11).

## Stap 1: ontwerp installeren

- Ontwerp v1.1 staat in `wp-content/themes/robotmaaierkompas-child/robotmaaierkompas/` en wordt geladen vanuit `functions.php` van het child theme (README installatie, punt 1 en 2).
- **Lettertypen** zelf gehost in `robotmaaierkompas/fonts/`: `atkinson-hyperlegible-400.woff2`, `atkinson-hyperlegible-700.woff2`, `schibsted-grotesk-var.woff2` (variabel, gewicht 400 tot 900). Bron: de Fontsource-pakketten op npm (versie 5.3.0), subset latin (dekt het Nederlands). Licentie SIL OFL 1.1, licentiebestanden staan erbij. Er wordt niets van Google-servers geladen (gecontroleerd in de HTML); de lettertypen van Twenty Twenty-Five worden niet geladen.
- Header en footer zitten in de template-onderdelen van het child theme (`parts/header.html`, `parts/footer.html`), de cookiebanner staat één keer in de footer (README punt 5).
- **Patronen in de blokeditor:** alle 29 patronen (17 componenten, 12 pagina's) zijn geregistreerd in de categorieën "Robotmaaierkompas – componenten" en "Robotmaaierkompas – pagina's". Gecontroleerd via de REST-route die de blokeditor gebruikt.
- Paginatemplates `page.html` en `front-page.html` zetten geen extra `<main>` om de inhoud, omdat de paginapatronen dat zelf doen.

## Stap 2: sitestructuur

- **76 conceptpagina's**, structuur in `robotmaaierkompas/data/paginas.json`: homepage (ingesteld als voorpagina), hub, alle 13 kernpagina's, sectiepagina's `/merken/`, `/vergelijken/`, `/kopersgids/`, `/hulp/`, vijf merkpagina's, 39 gidspagina's (clusters A tot D, F en G), 10 hulppagina's (cluster E) en de verplichte pagina's: `/hoe-we-beoordelen/`, `/over-ons/`, `/over-ons/mandy-van-den-broek/`, `/contact/`, `/colofon/`, `/affiliate-melding/`, `/privacy/`, `/cookies/`, `/redactiebeleid/`. De privacypagina is gekoppeld in Instellingen > Privacy.
- Elke pagina heeft het patroon van zijn type (toplijst, vergelijking, kosten, merk, kop-aan-kop, kopersgids, hulp, methode, auteur, juridisch). Placeholders tussen [haken] blijven staan, zodat publiceren geblokkeerd is tot alles is ingevuld. Alle 76 pagina's worden door de publicatiecontrole tegengehouden (gecontroleerd).
- **Menu en footer** volgens het ontwerp, met de URL's uit hoofdstuk 2: Beste robotmaaiers · Kopersgids · Vergelijkingen · Hulp en onderhoud · Hoe we beoordelen · Over ons. Footer: Kiezen, Leren, Over ons (met Contact en Redactiebeleid), en onderaan Privacy, Cookies, Affiliate-melding, Colofon, Cookie-instellingen.
- **"KvK [nummer]" is weg** uit de footer, het juridische patroon (ook de HTML-bron) en de README. Gecontroleerd: geen enkele pagina bevat nog "KvK".
- **Eigenaargegevens** staan als invulvelden in de concepten: `[naam of handelsnaam]`, `[adres of postadres]`, `[e-mailadres]`, `[naam auteur]`, `[initialen]` enzovoort.

Keuzes die ik heb gemaakt (pas aan als je het anders wilt):
- Het ontwerp linkte naar `/methode/`, `/kosten/`, `/cookieverklaring/`, `/disclaimer/` en `/toegankelijkheid/`. Ik heb de URL's uit hoofdstuk 2 aangehouden. `/disclaimer/` is `/affiliate-melding/` geworden; `/toegankelijkheid/` staat niet in de blauwdruk en is uit de footer gehaald.
- "Zelf filteren" en de keuzehulp gaan naar kernpagina 2 `/robotmaaier-test-vergelijking/` (de filtertabel). Het menu-item "Vergelijkingen" gaat naar `/vergelijken/`, de sectie met de X-vs-Y-pagina's.
- Het dropdownmenu onder "Beste robotmaaiers" uit hoofdstuk 2 zit niet in het ontwerp. Ik heb het ontwerp gevolgd, dus geen dropdown.
- Slugs die niet letterlijk in de blauwdruk staan, heb ik afgeleid van de hoofdterm, bijvoorbeeld `/robotmaaier-beste-koop/`, `/robotmaaier-grote-tuin/` en `/robotmaaier-test-consumentenbond/`.
- Niet aangemaakt: "Robotmaaier voor hellingen" (blauwdruk: één pagina met pagina 9 tot volume blijkt), "Robotmaaier voor 500, 1000, 1500 en 2000 m²" (overlapt met 9 en 10, eerst beslissen), cluster H (fase 2, na volumecheck) en "Bosch, Stiga, Honda" (één pagina of drie?).
- "Over ons" is een eigen pagina met de over-ons-tekst uit het ontwerp en het auteursblok. Het methodepatroon bevat ook nog een kopje "Over ons". Dat dubbele stuk moet je bij het invullen weghalen of inkorten.

## Stap 3: data

- Script: `scripts/excel_naar_json.py <pad naar xlsx>` schrijft `robotmaaierkompas/data/modellen.json`.
- Het formaat volgt `modellen.voorbeeld.json` (`algemeen` en `modellen[].slug/naam/kosten`). Er komen extra sleutels bij voor de server-side score: `id`, `specs` (waarde, status, bron, datum), `scores` (zeven onderdelen), `reviews_gelezen`, `prijzen`, `reviews` en `ean`.
- Regels: een veld komt alleen mee als er in blad Bronnen een regel is met een bron en een datum. Bij "niet gevonden" of "niet geopend" blijft de waarde null. Bij "tegenstrijdig" zonder gekozen waarde ook. Bij meerdere bronnen telt gecontroleerd boven fabrikantclaim boven winkelclaim. Modellen met "niet leverbaar" worden overgeslagen.
- Prijzen: een vaste prijs telt alleen mee als hij op voorraad is en niet van bol.com komt. Bol-prijzen mogen alleen via de API (art. 3.7, zie stap 5).
- Scoreonderdelen worden berekend uit alleen de overgenomen velden, met de regels van hoofdstuk 8. Daarbij zijn twee besluiten verwerkt: veiligheid zonder mes-stop (gedeeld door 8, keer 10; hoofdstuk 26) en de app-rating niet afronden (hoofdstuk 28).

**Resultaat met het geleverde bestand:** 14 modellen, geen enkel model gemarkeerd als niet leverbaar.
- Overgeslagen velden zonder bronregel: M001 en M003 (begrenzingsdraad), M004 (navigatie, zones, obstakelontwijking, begrenzingsdraad) en M005 (obstakeldetectie).
- Op null door de status: M002 app iOS/Android ("niet gevonden") en vierwielaandrijving ("tegenstrijdig").
- Scores: M002 heeft vier onderdelen (navigatie 10, hellingen 8, veiligheid 10, geluid 6) en krijgt dus **geen score**. M005 heeft er drie, M001 en M003 elk één. M006 tot en met M014 hebben nog geen data.
- `kosten.aanschaf` is overal null: geen enkele prijsregel is "op voorraad = ja", en de Bol-prijzen gelden niet als vaste prijs.

⚠️ **Vraag 1:** het Excel-bestand lijkt de versie van **4 oktober** te zijn. Alleen M002 is ingevuld, plus een paar velden van M001, M003, M004, M005 en M013. De blauwdruk (hoofdstuk 25 tot 34) beschrijft data van 5 oktober voor M001, M004 tot M006 en M008 tot M011: app-rating 4,51, functiescores, prijzen en "niet leverbaar" voor M009. Die data staat niet in dit bestand. Heb je een nieuwere versie? Dan draai ik het script opnieuw; het script hoeft daarvoor niet te veranderen.

## Stap 4: score server-side

- `inc/score.php` rekent met dezelfde regels als `rmk.js`: zeven onderdelen, betrouwbaarheid pas vanaf 50 gelezen reviews, eindscore alleen bij 7 van 7, functiescore bij 5 of 6 met het label "voorlopig, zonder …", en anders geen score.
- De score staat in de HTML, ook zonder JavaScript. Dat werkt op drie manieren: in de patronen scoreblok en scorecel (bij het renderen), met `[rmk_scoreblok model="M002"]` en met `[rmk_scoretabel modellen="…"]` (gerangschikt).
- Weergave met **één decimaal** (92,7), zowel in PHP als in `rmk.js`. Daarvoor is `rmk.js` aangepast: het rondde eerst af op een geheel getal. Rangschikken gebeurt altijd op de **onafgeronde** waarde (in PHP en in het vergelijkingsfilter).
- Tests (`php tests/score-test.php`), allemaal geslaagd:
  - M002 met de waarden uit de blauwdruk (navigatie 10, hellingen 8, app 10, veiligheid 10, geluid 6): **Functiescore 92,7**, "voorlopig, zonder betrouwbaarheid uit reviews en prijs-kwaliteit".
  - Model met zeven onderdelen (testwaarden, geen echt model): **Eindscore 75,1**.
  - 49 tegenover 50 gelezen reviews, vier onderdelen (geen score), placeholders en rangschikking (80,54 boven 80,5 boven 80,46).
  - PHP en `rmk.js` (in Node) geven in 2.001 gevallen precies dezelfde uitkomst.
  - In een echte paginaweergave zonder JavaScript stond `92,7` met "Functiescore" in de HTML.
- Let op: met het huidige Excel-bestand krijgt M002 géén 92,7, omdat de app-velden daar niet in staan (zie vraag 1). De test gebruikt daarom de waarden uit de blauwdruk.

## Stap 5: prijzen (Bol-partner-API)

- `inc/prijzen-bol.php` haalt de prijzen op. De taak draait **twee keer per dag** via WP-Cron, zodat één mislukte ronde de prijzen nog niet laat verlopen. Er gaan **maximaal 10 verzoeken per seconde** uit (gemeten: minstens 0,1 s tussen verzoeken), en bij een 429-antwoord wacht de taak (Retry-After).
- Per model worden prijs, link, levertekst, verkoper en **tijdstip** opgeslagen. De productbox en de scoretabel tonen een prijs alleen met **"Bron: bol.com · prijs van [datum, tijd]"** en **nooit als hij ouder is dan 24 uur**. Een filter kan die grens niet verruimen. Is er geen prijs, dan staat er "Prijs wordt bijgewerkt" met een knop "Bekijk de prijs bij bol.com".
- Na elke ronde wordt de paginacache (LiteSpeed) geleegd, zodat een gecachte pagina geen verlopen prijs blijft tonen.
- Getest met een nagebootste API: prijs, tijdstip, bron, 404, de grens van 24 uur, de lege toestand en de planning werken. **Niet getest tegen de echte API**: er zijn geen sleutels en `api.bol.com` was niet bereikbaar.
- Nodig voordat het werkt: de API-sleutels in `wp-config.php` en een **EAN per model** (`wp rmk bol-ean M002 <EAN>`). EAN's staan nog niet in het Excel-bestand; ik heb ze niet opgezocht en niet verzonnen.

⚠️ **Voorwaarden art. 3.1, 3.7 en 3.11: niet zelf kunnen lezen.** De voorwaarden (partnerblog.bol.com, affiliate.bol.com) en de API-documentatie (api.bol.com) waren geblokkeerd. Wat ik wel weet, en wat volgens mij niet past bij ons gebruik:

1. **Art. 3.1 (volgens hoofdstuk 24: alleen gebruiken om verkeer naar bol te sturen).** Het ontwerp zet in de productbox een bol-knop met prijs naast knoppen van andere winkels. De scoretabel heeft een kolom "Prijs vanaf", en de kostencalculator kan een prijs als aanschaf gebruiken. Dat is Bol-data naast affiliatelinks naar andere winkels, en dat botst met 3.1. Ik heb het zo gebouwd dat Bol-prijzen alleen in het bol-prijsveld en in "Prijs vanaf" komen, nooit in de calculator of in een vergelijking van winkelprijzen. Maar productboxen met meerdere winkels blijven een vraag voor **Bol-partnersupport** (dat stond al in hoofdstuk 24).
2. **Art. 3.7 (prijs en voorraad actueel; volgens een zoekresultaat staat daar ook wat over lokaal opslaan).** Opgelost met de grens van 24 uur en het legen van de cache. Of Bol "actueel" strenger bedoelt dan 24 uur, kon ik niet nalezen.
3. **Art. 3.11 (opslaan toegestaan).** We slaan alleen prijs, link, levertekst, verkoper en tijdstip op. Geen reviewteksten.
4. **Snelheidslimiet.** De opdracht noemt 10 verzoeken per seconde. Een zoekresultaat over de algemene voorwaarden van de **oude Open API** noemt **maximaal 1.200 verzoeken per uur** (gemiddeld 0,33 per seconde). Er lijkt inmiddels een nieuwe Marketing Catalog API te zijn. Controleer welke API en welke limiet voor jouw account gelden. Met 14 modellen blijven we ruim onder beide grenzen, en de limiet is instelbaar (filter `rmk_bol_max_rps`).
5. **Endpoints niet gecontroleerd.** Ik heb het token-adres (`login.bol.com/token`) en de offer-route (`/marketing/catalog/v1/products/{ean}/offers/best`) uit mijn kennis gehaald, niet uit de documentatie. Controleer ze voordat je de sleutels invult. Ze zijn aan te passen met de filters `rmk_bol_token_url` en `rmk_bol_offer_url`.

Lees de voorwaarden in je Bol-partneraccount na en laat me weten wat er in 3.1, 3.7 en 3.11 staat. Dan pas ik de bouw aan.

## Stap 6: affiliate

- `/ga/[winkel]/[model]/` (`inc/affiliate-redirect.php`): een 302-redirect met **X-Robots-Tag: noindex, nofollow** en no-cache (ook voor LiteSpeed). Het doel moet op een affiliate-domein staan, anders wordt het geweigerd; zo kan het pad niet als open redirect worden misbruikt.
- **Klikregistratie** in de tabel `wp_rmk_clicks`: tijdstip, winkel, model en het pad van de pagina waarop geklikt is. Geen IP-adres, geen user-agent, geen cookie. Bots worden niet geteld. Bekijken met `wp rmk kliks`.
- Doel-URL's instellen met `wp rmk link <winkel> <model-slug> <affiliatelink>`. Er staan nog **geen echte links** in.
- **rel="sponsored nofollow"** komt automatisch op links naar `/ga/` en naar de domeinen in `rmk_affiliate_domains()`. Die lijst bevat nu bol.com, coolblue.nl en coolblue.be, amazon.nl en amzn.to, awin1.com en zenaps.com (Awin), en ds1.nl (Daisycon). Merkprogramma's komen later.
- Getest: redirect, noindex-header, 404 bij een onbekende combinatie, weigeren van een domein dat niet in de lijst staat, kliktelling met paginapad, geen telling voor Googlebot, en rel-attributen op alle domeinen. De testlink en de testklik zijn daarna verwijderd.
- Controleer in je Daisycon-account welk trackingdomein je links echt gebruiken. Daisycon gebruikt meerdere domeinen; ds1.nl is er één van.

## Stap 7: SEO en techniek

- **Gekozen: Yoast SEO.** Reden: het schema van Yoast (Article, WebPage, BreadcrumbList, WebSite, Person) bevat zonder WooCommerce geen Product of Review. Instellen gaat via Gereedschap > Robotmaaierkompas > "Yoast SEO instellen" (of `wp rmk seo`):
  - titels "[titel] - robotmaaierkompas.nl", zonder automatisch sjabloon voor metabeschrijvingen (die schrijf je per pagina);
  - XML-sitemap aan;
  - noindex op tags, datum- en auteursarchieven, bijlagen en zoekresultaten;
  - breadcrumbs aan;
  - pagina's als Article met auteur;
  - reacties uit.
- **Canonicals**: Yoast zet een zelfverwijzende canonical. Zolang de site op noindex staat, laat Yoast de canonical weg; dat is normaal.
- **Schema**: in de lokale paginaweergave stond Article, WebPage, BreadcrumbList, WebSite en Person. Een filter haalt altijd Product, Review, AggregateRating en Offer weg. Pagina's ondersteunen nu "auteur", zodat Article met Person werkt. Voor `alternateName` (Mandy Brook) is er een profielveld `rmk_alternate_name`; `sameAs` vul je in bij de Yoast-profielvelden van je gebruiker.
- **Search Console en analytics pas na toestemming**: de code wordt pas geladen als de bezoeker in de cookiebanner "statistieken" aanvinkt (event `rmk:consent`). De ID's zet je in `wp-config.php` (`RMK_GA4_ID`, `RMK_GSC_VERIFICATIE`). Twee kanttekeningen:
  - Search Console controleert de verificatietag in de HTML. Een tag die pas na toestemming via JavaScript komt, wordt waarschijnlijk niet gevonden. **Gebruik DNS-verificatie** (TXT-record bij Hostinger). Dat vraagt geen code op de site en geen toestemming.
  - Er is nog geen analyticsdienst gekozen. Ik heb Google Analytics 4 voorbereid, omdat dat bij Search Console aansluit. Voor een "privacyvriendelijke" dienst zonder cookies (hoofdstuk 11) is mogelijk geen toestemming nodig. Dat is jouw keuze.
- **WebP**: nieuwe JPEG- en PNG-uploads krijgen WebP-versies (WordPress-kern). De server ondersteunt het lokaal; op Hostinger controleert het statuspaneel dit.
- **Lazy loading**: standaard in WordPress voor afbeeldingen in de inhoud (de eerste grote afbeelding krijgt fetchpriority in plaats van lazy). Het patroon productbox noemt `loading="lazy"` in de instructie voor de productfoto.
- **Caching**: kon ik niet lokaal installeren. Op Hostinger: **LiteSpeed Cache**, met:
  - paginacache aan;
  - browsercache aan;
  - CSS en JS verkleinen (niet combineren, eerst testen);
  - "Do Not Cache URIs": `/ga/`;
  - lazy load voor afbeeldingen aan;
  - WebP via LiteSpeed of de kern.
  De code doet zelf al twee dingen: `/ga/` is uitgesloten van de cache en de cache wordt geleegd na elke prijsronde.
- Verder: emoji-script, generator-tag en wlwmanifest/rsd uit.
- **Core Web Vitals (labmeting, Lighthouse 12, mobiel, lokale server zonder compressie of cache, uitgelogd beeld):**

| Pagina | Prestatie | Toegankelijkheid | Best practices | LCP | CLS | TBT | Grootte |
|---|---|---|---|---|---|---|---|
| Homepage | 98 | 100 | 100 | 2,0 s | 0 | 0 ms | 189 KiB |
| Zonder draad (toplijst) | 98 | 100 | 100 | 2,1 s | 0,028 | 0 ms | 197 KiB |
| Test en vergelijking | 98 | 100 | 100 | 2,0 s | 0,047 | 0 ms | 190 KiB |
| Kosten (calculator) | 96 | 100 | 100 | 2,5 s | 0 | 0 ms | 234 KiB |

  Alles valt binnen de groene grenzen (LCP ≤ 2,5 s, CLS ≤ 0,1). Dit zijn labwaarden. **Veldwaarden** (CrUX, Search Console) komen pas na de lancering. Meet dan opnieuw met PageSpeed Insights op de live site, met de cache aan.
- **www naar non-www** en HTTPS-redirect: regel je bij Hostinger (hPanel), niet in het thema.

## Stap 8: controle

- Publicatiecontrole getest met de blokeditor-route (REST) en met de klassieke route:
  - Een nieuwe pagina met "[" direct publiceren gaf **400 rmk_placeholders**: "Publiceren geblokkeerd: de inhoud bevat nog "[" …".
  - Opslaan als concept: mag wel.
  - Daarna publiceren of inplannen: beide geblokkeerd.
  - Via `wp_insert_post` (WP-CLI): de pagina blijft concept.
  - De echte conceptpagina Colofon publiceren: geblokkeerd.
- Losse controles: een geregistreerde shortcode en JSON-haken in blokcommentaar tellen niet mee; een ingevoegd patroon, "Alfa" en "gepeild" wel.
- Alle 76 conceptpagina's bevatten een markering en zijn dus niet per ongeluk te publiceren. Gepubliceerde pagina's of berichten: **0**.
- Let op (README): header en footer worden niet gecontroleerd. Daar staan nu geen placeholders meer in.

---

## Installatie op de live site

1. **Back-up** maken (hPanel > Websites > Back-ups).
2. Instellingen > Lezen: **"Zoekmachines ontmoedigen"** aanvinken.
3. Berichten > "Hallo wereld!" en Pagina's > "Voorbeeldpagina" en "Privacybeleid" naar de prullenbak, en de prullenbak legen.
4. Instellingen > Permalinks: **Berichtnaam**.
5. Controleer dat Twenty Twenty-Five geïnstalleerd is. Upload `robotmaaierkompas-child.zip` (maken met `scripts/maak-zip.sh`) via Weergave > Thema's > Nieuw thema > Thema uploaden, en activeer het.
6. Plugins: **Yoast SEO** en **LiteSpeed Cache** installeren en activeren. Stel LiteSpeed in zoals in stap 7.
7. Gereedschap > **Robotmaaierkompas**: bekijk de controles, klik op "Paginastructuur als concepten aanmaken" (jij wordt de auteur) en daarna op "Yoast SEO instellen".
8. Instellingen > Privacy: kies de pagina "Privacyverklaring".
9. Zet in `wp-config.php` (via bestandsbeheer, niet in git):
   ```php
   define( 'RMK_BOL_CLIENT_ID', '' );      // uit je Bol-partneraccount
   define( 'RMK_BOL_CLIENT_SECRET', '' );
   // define( 'RMK_GA4_ID', 'G-…' );       // pas als je analytics hebt gekozen
   define( 'DISABLE_WP_CRON', true );     // alleen als je stap 10 doet
   ```
10. hPanel > Geavanceerd > Cronjobs: elke 15 minuten `wp cron event run --due-now --path=<pad naar public_html>` (of `php <pad>/wp-cron.php`). WP-Cron zonder bezoekers draait anders niet.
11. Kijk opnieuw in Gereedschap > Robotmaaierkompas: alles moet groen zijn, behalve de Bol-sleutels als je die nog niet hebt.
12. `data/modellen.json` bijwerken: draai `python3 scripts/excel_naar_json.py <xlsx>` en upload het bestand naar `wp-content/themes/robotmaaierkompas-child/robotmaaierkompas/data/`.

---

## Wat Mandy nog zelf moet invullen of nakijken

**Beslissen of aanleveren**
- [ ] Vraag 1: de nieuwste versie van het Excel-bestand.
- [ ] Bol-voorwaarden art. 3.1, 3.7 en 3.11 nalezen, en de vraag over productboxen met meerdere winkels aan Bol-partnersupport stellen.
- [ ] Bol-API: sleutels in `wp-config.php`, API-versie, limiet en endpoints controleren.
- [ ] EAN per model (bron: verpakking of officiële productpagina).
- [ ] Affiliatelinks per winkel en model (`wp rmk link …`) zodra programma's zijn goedgekeurd. Het juiste Daisycon-trackingdomein.
- [ ] Analytics kiezen (GA4 of een dienst zonder cookies). Search Console via DNS verifiëren.
- [ ] Mediaanprijzen per capaciteitsklasse (blad Instellingen). Zonder die prijzen is prijs-kwaliteit voor geen enkel model te scoren, en is er dus nergens een eindscore.
- [ ] Of er een dropdown onder "Beste robotmaaiers" moet (blauwdruk ja, ontwerp nee).
- [ ] Of de slugs van kernpagina's 4, 5, 9, 10 en 11 goed zijn, en wat er met de pagina's gebeurt die ik niet heb aangemaakt (zie stap 2).
- [ ] Yoast "Organisatie of persoon": nu "organisatie robotmaaierkompas.nl" zonder logo. Een persoon (jij) kan ook. Kies.

**Eigenaargegevens (invulvelden in de concepten)**
- [ ] Colofon: naam of handelsnaam, adres of postadres (eventueel een postadres in plaats van je thuisadres), e-mailadres, en een btw-nummer alleen als je dat hebt.
- [ ] Contact: e-mailadres, en een formulier of niet (zo ja: welke plugin, en noem die in de privacyverklaring).
- [ ] Auteurspagina: naam, echte foto (dezelfde als op je andere sites), bio volgens hoofdstuk 7 (geen "ik heb getest"), links naar je andere sites en LinkedIn. In je gebruikersprofiel: `rmk_alternate_name` = "Mandy Brook" en de sameAs-links in Yoast.
- [ ] Over ons: twee tot drie zinnen. Haal ook het dubbele kopje "Over ons" uit de methodepagina weg.
- [ ] `[e-mailadres]` in het correctieblok van de methodepagina en op Redactiebeleid.

**Juridisch en privacy (laten nakijken; ik ben geen jurist)**
- [ ] Privacyverklaring: verwerkingen, grondslag, bewaartermijnen en rechten (AVG). Neem op wat de site doet: de cookiebanner bewaart de keuze (`rmk_consent`, cookie en localStorage, 1 jaar); de kliktelling slaat geen persoonsgegevens op; analytics en Search Console pas na toestemming; Yoast en LiteSpeed; de host (Hostinger).
- [ ] Cookiebeleid: de tabel invullen (rmk_consent, statistieken, affiliate-cookies van winkels). Controleer of de redirect via `/ga/` (cookies van het netwerk) toestemming vraagt.
- [ ] Affiliate-melding: welke programma's, en uitleg over commissie en de Bol-bron.
- [ ] Redactiebeleid: werkwijze, hoe vaak bijwerken, correcties.
- [ ] Informatieplicht en colofon bij KvK of ACM controleren (zonder KvK-inschrijving: wat is verplicht?).
- [ ] De belofte "volgorde volgt de score, niet de commissie" (methodepagina en footer): klopt technisch (`[rmk_scoretabel]` rangschikt op de score). Laat hem alleen staan als je er ook in de tekst naar handelt (hoofdstuk 32, punt 9).

**Techniek op de live site**
- [ ] De installatiestappen hierboven, en de HTTPS-controle.
- [ ] Na de bouw: het toepassingswachtwoord van `rmk-bouw` intrekken, en het in de chat gedeelde wachtwoord nu al.
- [ ] Bij de lancering: indexering bewust weer aanzetten, PageSpeed Insights draaien en de sitemap indienen in Search Console.

## Wat is gedaan (samengevat)

| Stap | Lokaal gebouwd en getest | Live |
|---|---|---|
| 0 Veiligheid | ✅ | open (niet bereikbaar) |
| 1 Ontwerp, fonts, patronen | ✅ | zip klaar |
| 2 Sitestructuur, menu, footer, KvK weg | ✅ 76 concepten | knop in wp-admin |
| 3 Excel naar JSON | ✅ (met de versie van 4 oktober) | bestand uploaden |
| 4 Score server-side | ✅ alle tests geslaagd | met het thema |
| 5 Bol-prijzen | ✅ met nagebootste API | sleutels, EAN's, voorwaarden open |
| 6 /ga/-redirect | ✅ | links invullen |
| 7 SEO en techniek | ✅ Yoast, schema, consent, WebP, CWV-lab groen | LiteSpeed, DNS-verificatie |
| 8 Publicatiecontrole | ✅ "[" blokkeert publiceren | — |

Gestopt na stap 8.

## Bestanden in deze repository

```
robotmaaierkompas-wp/
├── BOUWLOGBOEK.md                     dit bestand
├── scripts/
│   ├── excel_naar_json.py             stap 3
│   └── maak-zip.sh                    installatiepakket child theme
├── tests/
│   ├── score-test.php (+ score-js.js) stap 4: PHP tegen verwachting en tegen rmk.js
│   └── bol-test.php                   stap 5: prijstaak met nagebootste API (wp eval-file)
└── wp-content/themes/robotmaaierkompas-child/
    ├── style.css, functions.php, theme.json
    ├── parts/ (header, footer + cookiebanner), templates/ (page, front-page, single)
    └── robotmaaierkompas/             ontwerp v1.1 + inc/, fonts/, data/
```

---

## Bouwronde 2 (5 oktober 2026): gestopt bij stap 1

- **Domein niet bereikbaar vanuit de bouwomgeving.** `robotmaaierkompas.nl` bestaat (DNS wijst naar Hostinger), maar de omgeving weigert de verbinding: `403 host_not_allowed` ("Host not in allowlist"). Daardoor heb ik HTTPS niet kunnen controleren, geen back-up gemaakt en niets geïnstalleerd. Op de live site is niets veranderd en niets gepubliceerd.
- **Het nieuwe Excel-bestand is niet aangeleverd.** In de map staat alleen het bestand van 4 oktober, met de bladen Leesmij, Instellingen, Modellen, Bronnen, Prijzen, Reviews en Scores. Daar zit geen blad Overzicht in en het bevat 14 modellen in plaats van 10. Daarom heb ik het script niet opnieuw gedraaid.
- Stap 2 tot en met 6 zijn niet uitgevoerd. Ze hangen af van stap 1 en van het nieuwe bestand.

---

## Bouwronde 3 (5 oktober 2026): live site, eerste stappen

**Besluit: voorlopig geen Bol-gegevens.** De sleutels zijn van een andere site. Daarom:
- **Prijstaak uit.** `rmk_bol_enabled()` is onwaar, tenzij `RMK_BOL_ENABLED` in wp-config.php op true staat. Er gaan geen API-verzoeken uit, er wordt geen taak ingepland en een eerder ingeplande taak wordt weggehaald. EAN's worden niet opgezocht.
- **Productboxen** (beide patronen) en kop-aan-kop tonen alleen de lege toestand "Bekijk de prijs bij de winkel", zonder winkelknop en zonder link. De verwijzingen naar bol.com zijn uit de patronen gehaald, en de prijzenalinea op de methodepagina is een invulveld geworden.
- **Geen affiliatelinks aangemaakt.** De optie `rmk_affiliate_links` is leeg; het statuspaneel controleert dat.
- **Open vraag:** in de opdracht staat "WEL Bol-afbeeldingen". Dat heb ik niet gebouwd. Het staat haaks op "geen Bol-gegevens" en zou de API of een feed nodig hebben. Laat weten wat je bedoelt.

### Stap 1: indexering, Hallo wereld, permalinks
- Bij de start was de site **indexeerbaar** (`max-image-preview:large`, geen noindex) en stond "Hallo wereld" openbaar.
- **"Hallo wereld" verwijderd**, met de voorbeeldreactie erbij. `/hello-world/` geeft nu 404. Er zijn 0 berichten en 0 reacties.
- **Permalinks staan op berichtnaam.** De link was `/hello-world/` en `/wp-json/` werkt.
- **"Zoekmachines niet laten indexeren" staat nu aan.** De homepage geeft `noindex, nofollow` en de sitemaps geven 404. Die instelling is in wp-admin gezet, niet door mij: de standaard-API kan dit niet. Het thema v1.2.0 heeft er nu een route voor, `POST /wp-json/rmk/v1/noindex`, en die kan de indexering alleen aanzetten.
- `robots.txt` noemt nog `wp-sitemap.xml`. Dat is normaal: WordPress zet de blokkade in de meta-tag, niet in robots.txt.

### Stap 2: thema, Yoast, structuur
- **Yoast SEO 28.6 is geïnstalleerd en actief** via de plugin-API.
- De beheerder heet nu **"Mandy van den Broek"** (voor- en achternaam, weergavenaam). De gebruikersnaam en slug blijven `admin`; Yoast zet de auteursarchieven uit.
- **Child theme: nog niet actief.** Twenty Twenty-Five staat nog aan. Mandy uploadt `robotmaaierkompas-child.zip` **versie 1.2.0** zelf. Daarna doe ik via de beheerroutes (alleen voor beheerders):
  - `POST /rmk/v1/noindex` (voor de zekerheid),
  - `POST /rmk/v1/paginas` (76 concepten; daarbij wordt ook de privacypagina gekoppeld),
  - `POST /rmk/v1/seo` (Yoast op **Persoon**, de huidige gebruiker = Mandy van den Broek),
  - `GET /rmk/v1/status`.

  De knoppen in Gereedschap > Robotmaaierkompas doen hetzelfde. Er is bewust geen route om te publiceren of om de indexering uit te zetten.
- Lokaal getest: een redacteur krijgt 403, en noindex, seo (person, gebruiker 1), paginas en status werken.

### Stap 3: data uit het nieuwe Excel-bestand (bladen o.a. Overzicht en Logboek)
- Het script herkent nu de nieuwe kolom **Beschikbaarheid**. Modellen met "uitverkocht" of "niet leverbaar" vallen weg, en alleen die kolom of een bronstatus telt. Vrije tekst in Opmerking telt niet meer: daardoor werd M001 eerst ten onrechte overgeslagen, omdat er "niet leverbaar bij Navimow NL zelf, wel nieuw bij Bol" staat.
- Het script herkent ook samengestelde veldnamen in Bronnen ("Zones / obstakels / draad", "App iOS én Android, kaart/no-go, schema, OTA", toelichting tussen haakjes).
- **Uitvoer:** 13 modellen. **M009 (uitverkocht) staat er niet in.** M001 staat er als "uitlopend" wel in. M006-G is geen eigen rij in Modellen; het is een variant met dezelfde score.
- **Scores:** alle onderdeelscores van alle 13 modellen zijn gelijk aan blad Scores. Volgorde: M002 **92,7**, M010 87,3, M004 80,5, M005 80,5, M008 78,6, M001 75,9, M006 63,2, M011 60,9. M003, M007 en M012 tot en met M014 hebben geen score (nog niet uitgezocht, beschikbaarheid onbekend).
- **Geen prijzen en geen Bol-gegevens in modellen.json** (het bestand is openbaar). Er is geen prijslijst, `aanschaf` is overal null, en 10 Bol-bronregels en 6 Bol-reviewregels zijn overgeslagen. Opmerkingen uit Bronnen gaan niet mee, want die bevatten prijzen en interne notities.
- `tests/score-test.php` controleert dit nu ook: M002 92,7, geen M009, geen niet-leverbare modellen, geen prijzen of bol.com. Alle tests geslaagd.
- Let op: `modellen.json` gaat mee in de zip. Bij een nieuwe Excel-versie: script draaien en de zip opnieuw uploaden (of alleen dat bestand vervangen).

### Stap 4: controle
- Live: **0 berichten, 1 pagina** (het concept "Privacybeleid" van WordPress zelf), **niets gepubliceerd**. De homepage geeft `noindex, nofollow`.
- Geen sleutels, wachtwoorden of toepassingswachtwoorden in de repository (gecontroleerd).

### Nog te doen door Mandy
- [ ] `robotmaaierkompas-child.zip` (v1.2.0) uploaden en activeren. Daarna meld ik dat de bouwstappen gedaan kunnen worden.
- [ ] Bedoeling van "WEL Bol-afbeeldingen" uitleggen.
- [ ] Het concept "Privacybeleid" van WordPress (slug `privacy-policy`) mag weg zodra onze `/privacy/` er staat.
- [ ] Het toepassingswachtwoord van het beheerdersaccount intrekken na de bouw (het staat in de chat).
- [ ] De lijst "Wat Mandy nog zelf moet invullen of nakijken" hierboven (auteurspagina, eigenaargegevens, juridische teksten, DNS-verificatie voor Search Console).

## Bouwronde 3, vervolg: child theme actief, bouwstappen live uitgevoerd

- **Child theme `robotmaaierkompas-child` 1.2.0 is actief.** Mandy heeft het geüpload en geactiveerd. Activeren kan niet via de API.
- `POST /rmk/v1/noindex` geeft `blog_public = 0`. De homepage geeft `noindex, nofollow`.
- **`POST /rmk/v1/paginas`: 76 concepten aangemaakt, zonder fouten.** Auteur is Mandy van den Broek (gebruiker 1). De privacypagina is gekoppeld, en de homepage is de voorpagina (concept, dus `/` geeft 404 tot de lancering).
- **Yoast:** `POST /rmk/v1/seo` gaf ok, en daarna is via Yoast's eigen route `configuration/site_representation` ingesteld: **Persoon = gebruiker 1**. Het schema op de site toont nu de uitgever als **Person "Mandy van den Broek"**.
  - De Yoast-controle in het statuspaneel van 1.2.0 meldt dit ten onrechte als "let op": hij las de waarde met `WPSEO_Options::get`. In **1.2.1** gebruikt hij de helper van Yoast, net als de schema-uitvoer. Upload 1.2.1 wanneer het uitkomt; het is niet dringend.
- Het standaardconcept "Privacybeleid" van WordPress (`privacy-policy`) is verwijderd. Onze `/privacy/` staat er.
- Het concept "Affiliate-melding" is aangepast: het kopje "Prijzen van bol.com" is vervangen door een invulveld over "geen winkelprijzen". Ook het sjabloon in `bouw.php` is aangepast.
- **Bedieningsfout, hersteld:** door een fout in mijn eigen script is één keer een lege conceptpagina (#86) aangemaakt. Die is meteen verwijderd. Hij is nooit gepubliceerd.

### Tests tegen de live omgeving
| Test | Uitkomst |
|---|---|
| Publicatiecontrole: tijdelijk concept met "[" inplannen voor 2030 | **400 rmk_placeholders**; de pagina bleef concept. Daarna verwijderd. (Bewust "inplannen" gebruikt en niet "publiceren": het is dezelfde controle, en bij een fout zou er niets openbaar worden.) |
| Score server-side: `[rmk_scoreblok model="M002"]` in de weergegeven HTML | **`92,7`, "Functiescore", "voorlopig, zonder betrouwbaarheid uit reviews en prijs-kwaliteit"** |
| Prijstaak | Statuspaneel: **uitgeschakeld, niet ingepland**. Geen verzoeken naar bol.com. |
| Affiliatelinks | Statuspaneel: geen links ingesteld. Geen concept bevat bol.com of affiliatelinks. |
| Eindstand | **76 pagina's, alle concept; 0 berichten; niets gepubliceerd.** Geen pagina zonder placeholder, geen "KvK". Indexering geblokkeerd, HTTPS geldig, fonts zelf gehost, Yoast 28.6 actief, WebP mogelijk. |

---

## Besluit 5 oktober 2026: productafbeeldingen

- **Geen Bol-afbeeldingen en geen Google-afbeeldingen. Niets van afbeeldingensites halen.** Tot er een veilige bron is, staan overal de plaatsvervangers uit het ontwerp ("Foto volgt", `rmk-ph`). Daarmee is de open vraag over "WEL Bol-afbeeldingen" uit ronde 3 beantwoord.
- Veilige bronnen voor later:
  1. de persmap of mediapagina van de fabrikant, met de gebruiksvoorwaarden en een bronvermelding;
  2. foto's die de PR-afdeling van de fabrikant aanlevert;
  3. na acceptatie door Bol: Bol-afbeeldingen via de API, met de oorspronkelijke URL.
- Gecontroleerd: het thema en de scripts laden geen externe afbeeldingen. De patronen productbox, productbox-zonder-prijs en kop-aan-kop gebruiken de plaatsvervanger.
- Auteursfoto: Mandy heeft vier versies aangeleverd (400 en 800 px, WebP en JPG). Ze staan **niet in deze openbare repository**. Mandy uploadt ze zelf in Media, met alt-tekst "Mandy van den Broek".

---

## Ronde 4 (5 oktober 2026): teksten, auteursfoto en pagina 12

Bronnen: `teksten-site.md`, `pagina-12-wat-kost-een-robotmaaier.md` en de foto's van Mandy. Alle pagina's zijn **concept** gebleven en er is niets gepubliceerd. De teksten staan woord voor woord zoals aangeleverd. Ik heb alleen links toegevoegd waar de tekst naar een pagina of het e-mailadres verwijst. De bestanden zelf staan niet in deze openbare repository.

### Live gedaan
- **Media:** `mandy-van-den-broek-800.webp` (#89) en `-400.webp` (#90), met alt-tekst "Mandy van den Broek".
- **Auteurspagina** `/over-ons/mandy-van-den-broek/`: foto (400, en 800 voor scherpe schermen), naam, bio (Achtergrond en Werkwijze), drie links (rel="me") en het contactblok. Nog open, want niet in de tekst:
  - `[rol]` (chip onder de naam);
  - "Verantwoordelijk voor" `[taak]`;
  - de kaarten bij "Artikelen van Mandy van den Broek" (er zijn nog geen gepubliceerde artikelen).
- **Over ons:** titel "Over robotmaaierkompas.nl", twee alinea's, met links naar de auteurspagina en naar "Zo verdienen we geld".
- **Contact, Privacyverklaring** ("Laatst bijgewerkt: oktober 2026"), **Cookiebeleid** (tabel), **Affiliate-melding** en **Redactiebeleid** (titel aangepast; het anker `#correcties` zit op "Fouten"): tekst geplaatst. De regel "Versie [versie] · geldig vanaf [datum]" heb ik weggehaald, want daar is geen tekst voor aangeleverd. **Deze vijf pagina's hebben geen invulvelden meer en zijn dus publiceerbaar.** Mandy publiceert ze zelf.
- **Colofon:** tekst geplaatst. De "Opmerking voor Mandy (niet publiceren)" over het adres staat tussen [haken] in een kader, zodat publiceren geblokkeerd blijft tot hij weg is. Er staat geen adres, geen KvK en geen btw.
- **Hoe we beoordelen:** het dubbele kopje "Over ons" is weg; de inhoudsopgave linkt nu naar `/over-ons/`. Het invulveld `[e-mailadres]` in het correctieblok is ingevuld met contact@robotmaaierkompas.nl. Ook het patroon is aangepast. Nog open: zeven keer `[toelichting]` in de scoretabel, en de prijzenalinea.
- **Pagina 12 `/robotmaaier-kosten/`:** titel "Wat kost een robotmaaier? Prijzen en verborgen kosten (2026)", opgebouwd binnen het kostenpatroon:
  - eerlijkheidsblok in de variant zonder reviewaantal;
  - de tekst met twee tabellen;
  - de **kostencalculator** met `data-models="M001,M002,M004,M005,M006,M008,M010,M011"`;
  - de FAQ (drie vragen uit de tekst) en "Wat we nog niet weten";
  - een **bronnenlijst met 18 bronnen** uit blad Bronnen (handleidingen en fabrikantpagina's, met datum), plus het scoremodel.

  Kruimelpad: Home > Kosten, zoals de URL-structuur; het patroon had Kopersgids. Geen productboxen, geen Bol-gegevens, geen affiliatelinks (gecontroleerd in de weergegeven HTML).

### Pagina 12: winkelprijzen in de tekst (besluit nodig)
De opdracht zegt "geen winkelprijzen", maar de tekst bevat ze wel. Ik heb niets weggehaald of herschreven. Elke passage staat tussen haken als `[Winkelprijs, niet tonen zonder besluit: …]`, en dat blokkeert publiceren:
1. "Het korte antwoord": de prijsrange 700 tot 3.050 euro ("van een winkel of de fabrikant").
2. "Wat betaal je voor de maaier zelf?": de prijsranges per model.
3. Messentabel, Navimow i206 AWD: "24,99 euro voor 12". Die prijs komt van **Coolblue** (winkelclaim); de andere messenprijzen komen van de fabrikant.
4. Rekenvoorbeeld: "aanschaf rond 730 euro (Coolblue, …)" en het totaal dat daarop rust.
5. FAQ: "(rond 730 euro)" en "(rond 1.100 euro)".

### Pagina 12: gecontroleerd tegen het Excel-bestand
- **Klopt met fabrikantbronnen:** Access+ 99,99 euro met 1 jaar data en daarna 29,90 euro per jaar (M001); link-module 249 euro (M004, M005); reserve-accu 79 euro (M004); Dreame-module 69 of 99,99 euro; messen van Mova 14,99, Dreame 19,99, Eufy 39,99 en Husqvarna 26,99; referentiestation 309 euro (adviesprijs); Gardena zonder abonnement; Eufy VS 19,99 dollar.
- **Let op:**
  - De tekst noemt bij wifi "Dreame A1 Pro en **Ecovacs-modellen**". Ecovacs (M009) is uitverkocht en zit niet in de selectie van acht.
  - "3 jaar gratis service volgens Mova NL" klopt met Mova NL. In het Excel-bestand staat de gratis periode als tegenstrijdig (Mova US zegt 1 jaar).
  - "Messen voor 160 tot 215 euro over vijf jaar" en "Per jaar (eigen berekening)" zijn eigen berekeningen uit de tekst; die heb ik niet nagerekend.

### Kostencalculator (modellen.json)
- Nieuw: `scripts/kosten_toewijzing.json` legt vast welk kostenveld uit welke bronregel komt. Alleen fabrikant- of handleidingregels tellen, dus geen winkelclaim, niet geopend of tegenstrijdig. Het bedrag komt met een vaste regex uit de kolom Waarde.
- Ingevuld:
  - installatie 0 (alle acht, handleiding);
  - M001: antidiefstal 99,99, verbinding 29,90 per jaar, gratis periode 1 jaar;
  - M004 en M005: antidiefstal 249 en accu 79;
  - M011: verbinding 0 ("geen abonnement").
- **Leeg gelaten, en waarom:**
  - aanschaf: geen winkelprijzen;
  - messen per jaar: alleen een eigen bandbreedte, geen bedrag uit een bron;
  - M002: 4G-verlenging niet gevonden, en de messenprijs komt alleen van een winkel;
  - M006: abonnementsprijs EU niet gevonden;
  - M008: twee module-opties, keuze nodig;
  - M010: referentiestation alleen zonder dekking, en de 4G-kosten zijn niet bevestigd;
  - M011: gateway (fabrikant spreekt zichzelf tegen);
  - accu-levensduur, stroom en onderhoud: overal niet gevonden.
- Op de live site staat nog `modellen.json` uit thema 1.2.0, zonder deze kostenvelden. Die van 1.2.2 heeft ze wel.

### Thema 1.2.2 (in de repository; Mandy moet het nog uploaden)
- `rmk.js`: de calculator toont alleen de modellen uit `data-models`. In 1.2.0 staan alle 13 in de keuzelijst.
- Auteursblok: foto uit Media (`mandy-van-den-broek-400`), naam "Mandy van den Broek" en de profiellink zijn ingevuld. Nog open: `[rol]`, `[Eén of twee zinnen …]` en "Laatst nagekeken op [datum]". Daardoor blijven alle pagina's met een auteursblok geblokkeerd.
- Person-schema:
  - Profielvelden `rmk_alternate_name` en `rmk_same_as`, via de API te zetten.
  - `alternateName` en `sameAs` komen daaruit in het Yoast-schema. Lokaal getest: Person met alternateName "Mandy Brook" en de drie links.
  - Yoast voegt zelf het websiteveld van de gebruiker toe aan sameAs.
- `_yoast_wpseo_metadesc` is via de API te zetten, voor de metabeschrijving van pagina 12.
- Het methodepatroon heeft geen dubbel "Over ons" meer.

### Na het uploaden van 1.2.2 (nog niet gedaan)
- Profiel van gebruiker 1: `rmk_alternate_name` = "Mandy Brook" en `rmk_same_as` = de drie links.
- Metabeschrijving van pagina 12 uit het md-bestand.
- Controle dat de calculator alleen de acht modellen toont, met bron en datum bij de ingevulde kosten.

---

## Ronde 5 (5 oktober 2026): profiel, besluiten pagina 12, methode, pagina 1, dataroute

Alles is **concept** gebleven: 76 pagina's in concept, 0 berichten, niets gepubliceerd, en de homepage geeft `noindex, nofollow`. Er zijn geen prijzen, geen Bol-gegevens en geen affiliatelinks geplaatst.

### Live gedaan (met thema 1.2.2)
- **Profiel van gebruiker 1:** `rmk_alternate_name` = "Mandy Brook" en `rmk_same_as` = keukenapparaatgids.nl, compareaitools.org en de LinkedIn-link. In het schema van de site staat nu Person "Mandy van den Broek", met alternateName "Mandy Brook" en sameAs met die drie links. Yoast voegt zelf ook het siteadres toe.
- **Schemafoto** via Yoast op `mandy-van-den-broek-800.webp`. Dat was een Gravatar.
- **Metabeschrijvingen** van pagina 12, pagina 1 en de methodepagina staan uit de md-bestanden in Yoast; gecontroleerd via `yoast_head_json`.
- **Calculator (thema 1.2.2):** het filter op de acht modellen werkt, en `modellen.json` heeft de kostenvelden van ronde 4. De messen en de Dreame-module uit ronde 5 komen er pas in met 1.2.3 of via de dataroute.
- **Auteursblok (1.2.2):** foto, naam en profiellink staan erin. Rol, bio en datum volgen met 1.2.3.
- **Pagina 12:** de besluiten zijn verwerkt.
  - Alle haken zijn weg.
  - Navimow-messen: "ongeveer 25 euro voor 12 stuks".
  - Rekenvoorbeeld: "aanschaf rond 730 euro (laagste nieuwe prijs op 5 oktober 2026)".
  - "Ecovacs-modellen" is weg; er staat nu "Dreame A1 Pro: een 2,4 GHz wifi-signaal wordt aanbevolen voor de app."
  - Er staat geen winkelnaam meer in de tekst. Afgeronde bedragen met "ongeveer" of "rond" zijn blijven staan.
  - De pagina heeft **geen invulvelden meer en is dus publiceerbaar**.
- **Colofon:** alleen de vier zinnen uit de opdracht. De opmerking voor Mandy is weg. Publiceerbaar.
- **Auteurspagina:** rol "Oprichter en redacteur" en verantwoordelijk voor "Onderzoek, scoremodel en redactie". De vaste artikelkaarten zijn vervangen door `[rmk_artikelen_auteur]`, een automatische lijst van gepubliceerde pagina's van deze auteur, zonder verplichte pagina's, sectiepagina's en homepage. Zonder gepubliceerde artikelen toont die niets, ook geen kop. **Werkt pas met 1.2.3**; tot dan staat de shortcode als tekst in het concept en blijft publiceren geblokkeerd.
- **Hoe we beoordelen:**
  - opnieuw opgebouwd met de tekst uit het md-bestand, binnen het methodepatroon;
  - titel "Hoe we beoordelen: scoremodel, bronnen en statussen";
  - in het kort, wel/niet, scoretabel met de kolom **"Gebaseerd op"** (de zeven omschrijvingen uit punt 5), geluid en helling;
  - eindscore of functiescore, statusbadges met de definities uit de tekst, reviews, keuzehulp en marges, prijzen, verdienmodel;
  - **Versies** met alleen de twee regels uit de tekst, en het correctieblok.

  Er zijn geen invulvelden meer in de pagina zelf. Hij blijft geblokkeerd door het auteursblok tot 1.2.3.
- **Pagina 1 `/robotmaaier-zonder-draad/`:** gebouwd met het toplijstpatroon.
  - Titel uit het md-bestand, "Door Mandy van den Broek · bijgewerkt op 5 oktober 2026", en het eerlijkheidsblok in de variant zonder reviewaantal.
  - Tabel "Welke past bij jouw tuin?" en de keuzehulp.
  - **Scoretabel** `[rmk_scoretabel]` met de acht modellen, op volgorde van de onafgeronde score: M002 92,7, M010 87,3, M005 80,5, M004 80,5, M008 78,6, M001 75,9, M006 63,2, M011 60,9. Elke rij toont "Functiescore" met "voorlopig, zonder betrouwbaarheid uit reviews en prijs-kwaliteit". De lege kolom "Beste voor" verdwijnt met 1.2.3.
  - Acht **productboxen (zonder prijs):** naam, score uit modellen.json, de plaatsvervanger "Foto volgt" en "Bekijk de prijs bij de winkel". Geen knop, geen prijs, geen winkel.
  - Bij elk model staan de teksten uit het md-bestand onder de box.
  - FAQ (drie vragen), "Wat we nog niet weten", **bronnenlijst met 49 bron-URL's** uit blad Bronnen (fabrikanten en handleidingen; winkels, Bol, "niet gevonden/geopend" en winkelclaims weggelaten), en het auteursblok.
  - Weggelaten, omdat er geen tekst voor was: "Snel kiezen", de standaardinleiding en "Zo hebben we vergeleken" uit het patroon, en in de productboxen "beste voor", de reviewregel en plus- en minpunten (die staan als tekst onder de box).
- **Scoreblokken in de productboxen:** in 1.2.2 staat in de HTML nog "–", en de browser rekent de score uit `data-scores`. Met 1.2.3 staat de score al in de HTML (`data-model`).
- **Links:** `/robotmaaier-kosten/`, `/robotmaaier-test-vergelijking/` en `/hoe-we-beoordelen/` bestaan als concept. Voor `/robotmaaier-zonder-grensdraad/` is de slug van kernpagina 11 aangepast (was `robotmaaier-zonder-begrenzingsdraad`), ook in `paginas.json`. Alle vier zijn concept, dus voor bezoekers geven ze 404 tot ze zijn gepubliceerd.
- **Publiceerbaar** (geen invulveld meer): affiliate-melding, colofon, contact, cookies, privacy, redactiebeleid en robotmaaier-kosten.

### Data
- Besluiten in `scripts/kosten_toewijzing.json` ("besluiten"):
  - messen per jaar: M004 en M005 28 euro, M008 38 euro, M006 40 euro, als "eigen berekening uit de opgave van de fabrikant", met de datum en de URL (`bron_url`) van de messenregel;
  - M008 antidiefstal 99,99 euro, met als toelichting "met 3 jaar service; ook verkrijgbaar voor 69 euro met 1 jaar service";
  - Mova accu 79 euro, levensduur leeg;
  - aanschaf leeg.
- De calculator toont de toelichting achter de bron (1.2.3).

### Thema 1.2.3 (gebouwd en lokaal getest; Mandy moet het nog uploaden)
- **Dataroute** `POST /wp-json/rmk/v1/modellen` en `GET` (alleen beheerders). Het bestand wordt gecontroleerd en geweigerd bij: geen lijst, ontbrekend id/slug/naam, een prijslijst, een ingevulde aanschaf, bol.com of meer dan 2 MB. Daarna wordt het opgeslagen in de database (`rmk_modellen`) en in `wp-content/uploads/rmk/modellen.json`, en wordt de cache geleegd. De calculator en de scores gebruiken dan die versie; zonder opgeslagen versie gebruikt de site het bestand uit het thema. Het statuspaneel toont de bron.
  - Script: `RMK_WP_APP_PASSWORD=… python3 scripts/excel_naar_json.py <xlsx> --upload https://robotmaaierkompas.nl --gebruiker <naam>`. Het wachtwoord gaat alleen via een omgevingsvariabele, nooit als argument of in de repository.
  - Lokaal getest: een redacteur krijgt 403, en "geen modellen", "bol.com" en "aanschaf" worden geweigerd met 400. Uploaden lukt: 13 modellen, het uploadbestand bestaat en `modelsUrl` wijst ernaar.
- **Auteursblok:** rol "Oprichter en redacteur", de bio uit de opdracht, en "Laatst nagekeken op" met de datum van de laatste wijziging van de pagina (gevuld bij het renderen). Geen invulvelden meer.
- `[rmk_artikelen_auteur]`; scorecel met `data-model` (server-side score); de kolom "Beste voor" in de scoretabel verdwijnt als die leeg is; de toelichting staat in de calculator.

### Na het uploaden van 1.2.3 (nog niet gedaan)
1. `excel_naar_json.py … --upload` draaien, zodat de messen en de Dreame-module live staan.
2. Controleren: auteursblok (rol, bio, datum), artikellijst (leeg zolang er niets gepubliceerd is), productboxscores in de HTML, scoretabel zonder lege kolom, en de toelichting in de calculator.
3. Daarna zijn ook Over ons, Hoe we beoordelen en pagina 1 vrij van invulvelden. Die blijven concept tot Mandy ze publiceert.

---

## Ronde 6 (5 oktober 2026): data live, homepage, pagina 2 en 11, lanceervoorbereiding

Alles is **concept** gebleven: 76 pagina's, 0 berichten, niets gepubliceerd. "Zoekmachines niet laten indexeren" staat aan. De voorpagina-instelling is niet gewijzigd (pagina 9).

### 1. Modelbestand via de dataroute (thema 1.2.3)
- `excel_naar_json.py … --upload`, met het wachtwoord alleen via `RMK_WP_APP_PASSWORD`, staat nu in de database en in `uploads/rmk/`. Het statuspaneel zegt "via de API opgeslagen", en `modelsUrl` op de site wijst naar `uploads/rmk/modellen.json`.
- **Calculator, getest in Chromium** met de live `rmk.js` en het live modelbestand:
  - de keuzelijst toont precies de acht modellen;
  - Dreame: Link-module 99,99 euro met als toelichting "met 3 jaar service; ook verkrijgbaar voor 69 euro met 1 jaar service", messen 38 euro als "eigen berekening uit de opgave van de fabrikant";
  - Mova 800 en 1200: messen 28 euro, accu 79 euro, levensduur leeg;
  - Eufy: messen 40 euro;
  - aanschaf overal leeg. Daardoor toont de calculator pas een uitkomst als de bezoeker zelf een aanschafprijs invult; zo is hij ontworpen.
- **Auteursblok** op pagina 1, de methodepagina en Over ons: foto, rol "Oprichter en redacteur", de bio, en "Laatst nagekeken op 5 oktober 2026" (de datum van de laatste wijziging).
- **Artikellijst** op de auteurspagina: de shortcode werkt. Hij toont nu niets, ook geen kop, omdat er nog niets gepubliceerd is.
- **Productboxen:** de score staat in de HTML (16 scorecellen op pagina 1, allemaal "functie", 92,7 tot 60,9). De lege kolom "Beste voor" is weg.
- Nieuw in de data: `scripts/verbinding_toewijzing.json`, met per model een korte omschrijving van verbinding en diefstalbeveiliging, de bronregel en een filtercategorie (`geen`, `module`, `ingebouwd`), zonder bedragen. Alleen M011 krijgt "geen", want alleen daar bevestigt de fabrikant "geen abonnement". Bij M010 zijn de 4G-kosten op termijn niet bevestigd, dus "ingebouwd".

### 2. Homepage en pagina 2 (en pagina 11)
- **Homepage (#9):** titel uit het md-bestand. De hero heeft H1 en introtekst, zonder de knoppen en het label "Onafhankelijk vergeleken" uit het patroon (geen tekst in het bestand); de illustratie (geen productfoto) staat erin. Verder:
  - kaarten "Waar wil je mee beginnen?" naar pagina 1, 12, 2 en de methodepagina;
  - de keuzehulp;
  - "Wat we anders doen" en "Wie zit erachter?" (met een link naar Over ons);
  - het auteursblok en de affiliate-melding.

  Weggelaten, omdat er geen tekst voor was: de standaard keuzehulp-inleiding, "Kies per situatie", "Hoe we beoordelen" (stappen) en "Onlangs bijgewerkt".
- **Pagina 2 (#12):** de filterbare **vergelijkingstabel** voor de acht modellen, uit modellen.json:
  - kolommen Functiescore, Navigatie, Oppervlak, Helling, Geluid en Verbinding, elk met een statusbadge;
  - per model "Bijgewerkt op …" en een link naar zijn productbox op pagina 1.
  - Filters: navigatie (RTK of GPS, Camera, LiDAR), oppervlak met marge, helling, en **"Zonder losse module of abonnement"**. Dat laatste filter werkt pas met 1.2.4 (lokaal getest: alleen Gardena blijft over).
  - Weggehaald: het budgetveld, sorteren op prijs, "Alleen met eindscore", de kolommen "Doorgang" en "Prijs vanaf", en de prijszin in het bijschrift.
  - Verder: de tekst, "Wat de kolommen betekenen", de keuzehulp, drie FAQ-vragen, een bronnenlijst met 22 fabrikant- en handleidingbronnen, en de link "de pagina over onafhankelijke tests" naar `/robotmaaier-test-consumentenbond/` (kernpagina 4, concept).
  - Getest in Chromium: navigatie- en oppervlaktefilter werken (900 m² geeft Husqvarna, Mova 1200 en Dreame), net als de keuzehulp.
  - **Eigen fout, hersteld:** mijn eerste versie van de tabel haalde bij het verwijderen van het budgetveld ook het einde van het filterformulier en de sorteerkeuze weg. Daardoor werkte de keuzehulp niet (JavaScript-fout). Opnieuw opgebouwd met een exacte vervanging, en daarna voor alle 14 gebouwde pagina's gecontroleerd dat de HTML goed sluit.
- **Pagina 11 (#17) `/robotmaaier-zonder-grensdraad/`** met het kopersgidspatroon: titel en H1, eerlijkheidsblok, kort antwoord, de gids met inhoudsopgave (vijf koppen), de tabel voor- en nadelen, de keuzehulp, vier FAQ-vragen, een bronnenlijst (18 bronnen) en het auteursblok. Gecontroleerd tegen modellen.json: referentiestation 309 euro, de gateway met LAN-kabel, Mova en Dreame zonder antenne maar met module voor GPS, en Navimow met netwerk-RTK. Dat klopt allemaal.
  - Let op: de FAQ zegt "hellingen tot 30 of 45%". De Eufy E15 Solo staat in het modelbestand op 32,5% (tegenstrijdig, laagste waarde).
- **Metabeschrijvingen** voor homepage, pagina 2 en pagina 11 staan in Yoast.

### 3. Links en woordgebruik
- Alle interne links in de inhoud van de acht pagina's van de eerste golf wijzen naar bestaande concepten, en ankers bestaan. Geen kapotte links.
- Wel en niet gelinkt in de inhoud (afgezien van menu en footer):

| van \ naar | home | p1 | p2 | p12 | methode |
|---|---|---|---|---|---|
| home | — | ja | ja | ja | ja |
| p1 | ja | — | ja | ja | ja |
| p2 | ja | ja | — | **nee** | ja |
| p12 | ja | **nee** | **nee** | — | ja |
| methode | ja | **nee** | **nee** | **nee** | — |

  Niet toegevoegd, omdat er geen tekst voor is. Het menu en de footer bevatten wel links naar de methodepagina en naar kosten.
- **"getest" en "onze test" komen nergens voor**, niet in de 76 concepten en niet in het thema.

### Lanceervoorbereiding
**1. Fotoplaatsvervangers.**
- Pagina 1: de beeldblokken "Foto volgt" zijn uit de inhoud gehaald en de productkoppen zijn één kolom.
- Thema 1.2.4: een filter haalt bij het renderen elk beeldblok weg dat alleen de plaatsvervanger bevat, met CSS als vangnet. Een echte `<img>` blijft staan. Dat geldt voor de latere golven (beste koop, grote en kleine tuin, goedkope robotmaaier, Husqvarna vs Gardena) en de kop-aan-kop-pagina.

**2. SEO per pagina** (homepage, p1, p2, p11, p12, methode, Over ons, auteur), via de Yoast-uitvoer in de API, want concepten zijn niet openbaar:
- **H1:** precies één per pagina.
- **Titels:** uniek.
- **Metabeschrijving:** aanwezig bij zes pagina's; **ontbreekt bij Over ons en de auteurspagina** (niet aangeleverd; niet verzonnen).
- **Canonical:** Yoast laat die weg zolang een pagina noindex of concept is. Lokaal gecontroleerd dat een gepubliceerde, indexeerbare pagina een **zelfverwijzende canonical** krijgt en in de sitemap komt.
- **Schema** (gecontroleerd op structuur, verwijzingen en verplichte velden): per pagina Article, WebPage, BreadcrumbList, WebSite en Person/Organization. Op de auteurspagina komt ImageObject erbij. Er zijn geen fouten, geen ontbrekende verwijzingen en geen Product of Review. `datePublished` staat bij concepten op een nepdatum; dat wordt bij publiceren de echte datum.
  - Een officiële validator (validator.schema.org of de Rich Results Test van Google) kan alleen openbare URL's lezen: draai die na publicatie.
- **Breadcrumbs:** zichtbaar op alle pagina's behalve de homepage, en BreadcrumbList in het schema. Pagina 1 had in het zichtbare pad "Beste robotmaaiers", maar staat niet onder de hub; dat is weggehaald, zodat zichtbaar pad en schema overeenkomen. Yoast gebruikt in het schema de volledige SEO-titel als naam. In 1.2.4 kan de korte kruimelpadtitel (`_yoast_wpseo_bctitle`) via de API worden gezet.
- **Mobiel** (390 px) en desktop (1366 px) in Chromium: geen horizontaal scrollen, geen JavaScript-fouten.

**3. Sitemap, robots en redirects (live):**
- `http://` geeft een 301 naar `https://`, en `www.` een 301 naar het adres zonder www, met behoud van pad en querystring.
- Sitemap: `sitemap_index.xml` geeft 404 en `wp-sitemap.xml` een 301 daarnaartoe; dat is normaal zolang de site noindex is. `page-sitemap.xml` bevat alleen `/`, **geen concepten**.
- `robots.txt` (live, gecachet door LiteSpeed) is de standaard van WordPress met `Sitemap: …/wp-sitemap.xml`, en daarmee na de lancering bruikbaar via de 301. Met 1.2.4 komen er `Disallow: /wp-json/rmk/` en `Disallow: /wp-content/uploads/rmk/` bij, binnen de groep `User-agent: *` (lokaal getest naast het Yoast-blok).
- Er wordt geen HSTS-header meegestuurd. Dat is optioneel; aanzetten kan in hPanel.
- **PageSpeed Insights:** niet uitvoerbaar. De API gaf 429 (geen API-sleutel), en de pagina's zijn concepten, dus voor PSI 404. Gemeten met **Lighthouse 12 (lab)** op de echte paginaschil (header, footer, CSS, JS en lettertypen van robotmaaierkompas.nl) met de weergegeven conceptinhoud:

| Pagina | Mobiel perf | LCP | CLS | TBT | Desktop perf | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|---|
| Homepage | 97 | 2,1 s | 0 | 80 ms | 99 | 0,7 s | 0 | 0 ms |
| P1 zonder draad | 93 | 2,4 s | 0 | 130 ms | 100 | 0,7 s | 0 | 0 ms |
| P2 vergelijken | 93 | 2,4 s | 0 | 120 ms | 100 | 0,6 s | 0 | 0 ms |
| P11 zonder grensdraad | 96 | 2,1 s | 0 | 80 ms | 100 | 0,6 s | 0 | 0 ms |
| P12 kosten | 95 | 2,5 s | 0 | 80 ms | 100 | 0,7 s | 0 | 0 ms |
| Hoe we beoordelen | 96 | 2,2 s | 0 | 80 ms | 100 | 0,6 s | 0 | 0 ms |
| Over ons | 95 | 2,1 s | 0 | 20 ms | 100 | 0,6 s | 0 | 0 ms |
| Auteur | 97 | 2,2 s | 0 | 20 ms | 100 | 0,6 s | 0 | 0 ms |

  - **INP kan een labmeting niet geven** (daar zijn echte bezoekers voor nodig). TBT is de labvervanger en is overal laag. Alle LCP- en CLS-waarden vallen binnen "goed" (LCP ≤ 2,5 s, CLS ≤ 0,1); P12 zit precies op de grens van 2,5 s.
  - Toegankelijkheid 98 en best practices 96. Toegankelijkheid: de automatische skiplink van WordPress wijst naar een niet-bestaand element; die staat in 1.2.4 uit, de eigen skiplink "Naar de inhoud" blijft. Best practices: een lettertypefout die alleen in de testopstelling optreedt (ander domein).
  - Na de lancering, met de pagina's openbaar: PSI mobiel en desktop opnieuw draaien. Velddata (CrUX, INP) komen pas na enkele weken bezoek.

**4. Nooit in de sitemap en nooit indexeerbaar:**
- **Concepten:** Yoast neemt alleen gepubliceerde, indexeerbare pagina's op (lokaal en live gecontroleerd). In 1.2.4 sluit `wpseo_exclude_from_sitemap_by_post_ids` ook alle concepten, ingeplande, wachtende en privépagina's expliciet uit, en de kernsitemap van WordPress vraagt alleen `publish` op. Voor bezoekers geven concepten 404.
- **`/ga/`:** `X-Robots-Tag: noindex, nofollow` (live: 404 met noindex, want er zijn geen links ingesteld), en geen onderdeel van een sitemap.
- **Beheerroutes `/wp-json/rmk/v1/…`:** 401 zonder beheerder, met `X-Robots-Tag: noindex`. In 1.2.4 ook `noindex, nofollow` op de antwoorden en Disallow in robots.txt.
- **`uploads/rmk/modellen.json`** is openbaar (nodig voor de calculator) en heeft in 1.2.4 een Disallow in robots.txt. Er staan geen prijzen en geen Bol-gegevens in.

### Bevindingen en vragen voor Mandy
- ⚠️ **Menu en footer linken naar pagina's buiten de eerste golf:** `/beste-robotmaaier/`, `/vergelijken/`, `/kopersgids/` en `/hulp/`. Na de lancering van alleen de eerste golf geven die op elke pagina een 404. Kies een van deze opties:
  - die vier sectiepagina's mee publiceren (ze hebben nog alleen een invulveld, dus er is tekst nodig);
  - of het menu tijdelijk aanpassen, bijvoorbeeld "Beste robotmaaiers" naar `/robotmaaier-zonder-draad/`, "Vergelijkingen" naar `/robotmaaier-test-vergelijking/`, en Kopersgids en Hulp tot golf 2 uit het menu. Dat is een themawijziging.
- ⚠️ **Hostinger Reach** laadt `cdn-reach.hostinger.com/js/embed.js` op elke pagina, zonder toestemming en zonder vermelding in de privacyverklaring. Ook Hostinger AI Assistant en Easy Onboarding zijn actief. Zet plugins die je niet gebruikt uit, of neem ze op in de privacyverklaring en de cookiebanner.
- Metabeschrijvingen voor **Over ons** en de **auteurspagina** ontbreken.
- Pagina 11: "hellingen tot 30 of 45%" tegenover 32,5% bij de Eufy E15 Solo.
- Pagina 2 linkt in de tekst naar kernpagina 4 (`/robotmaaier-test-consumentenbond/`). Die is nog een leeg concept. Publiceer je pagina 2 in de eerste golf, dan moet die link eruit of moet pagina 4 mee.

### Thema 1.2.4 (gebouwd en lokaal getest; Mandy moet het nog uploaden)
- Lege fotoplaatsvervangers weg (filter en CSS).
- Filter "Zonder losse module of abonnement".
- Noindex op de beheerroutes, en robots.txt-regels binnen de groep `User-agent: *`.
- Uitsluiting van concepten in de sitemap.
- `_yoast_wpseo_bctitle` via de API.
- De automatische skiplink van WordPress uit.

**Na het uploaden van 1.2.4 (nog niet gedaan):**
1. Korte kruimelpadtitels zetten: p1 "Robotmaaier zonder draad", p2 "Robotmaaiers vergelijken", p11 "Robotmaaier zonder grensdraad", p12 "Kosten", methode "Hoe we beoordelen", Over ons "Over ons", auteur "Mandy van den Broek".
2. Controleren: robots.txt, het filter op pagina 2, en het verdwijnen van plaatsvervangers op de latere-golfpagina's.
3. Bij de lancering: indexering aan, sitemap indienen in Search Console (DNS-verificatie), PSI en de Rich Results Test van Google op de openbare URL's.

---

## Ronde 7 (5 oktober 2026): na 1.2.4, menu, plugins, pagina 4, LCP

Alles is **concept**: 76 pagina's, 0 berichten, niets gepubliceerd. "Zoekmachines niet laten indexeren" staat aan.

### 1. Controle na 1.2.4 en de kruimelpadtitels
- **Filter "Zonder losse module of abonnement"** werkt met de live `rmk.js` 1.2.4: alleen de Gardena Smart Sileno Free 800 blijft over, en er zijn geen fouten.
- **robots.txt** heeft nu binnen de groep `User-agent: *` de regels `Disallow: /wp-json/rmk/` en `Disallow: /wp-content/uploads/rmk/`. Dat blijkt uit een verzoek dat de cache omzeilt.
  - De gewone URL gaf nog de oude versie, ook nadat ik de LiteSpeed-cache had geleegd. Die komt waarschijnlijk uit de **Hostinger-CDN** (header `server: hcdn`). Leeg de CDN-cache in hPanel, of wacht tot hij verloopt (max-age 7 dagen).
- **Fotoblokken op latere pagina's** (beste koop, grote en kleine tuin, goedkope robotmaaier, Husqvarna vs Gardena): geen `rmk-ph` meer in de HTML, en de productkoppen staan op één kolom.
- **Korte kruimelpadtitels** gezet. In het schema staat nu bijvoorbeeld "Home › Kosten" en "Home › Over ons › Mandy van den Broek", gelijk aan de zichtbare paden. Ook pagina 4: "Robotmaaier test".

### 2. Menu en footer (tijdelijk)
- De **template-onderdelen header en footer** zijn aangepast als aanpassing in de database (bron `custom`); de themabestanden zijn ongewijzigd.
  - Menu: Robotmaaier zonder draad · Kosten · Vergelijken (`/robotmaaier-test-vergelijking/`) · Hoe we beoordelen · Over ons.
  - Footer "Kiezen": Robotmaaier zonder draad, Vergelijken, Kosten. De kolom "Leren" (Kopersgids, Hulp) is weg. "Over ons" en de juridische links blijven.
  - Live gecontroleerd: geen links meer naar `/beste-robotmaaier/`, `/vergelijken/`, `/kopersgids/` of `/hulp/`, ook niet in de inhoud van de pagina's van de eerste golf.
- **Terugzetten** zodra die pagina's bestaan: in de site-editor bij Patronen > Template-onderdelen > Header en Footer kies je "Aanpassingen wissen". Dan geldt weer het volledige ontwerpmenu uit het thema.
- Let op: zolang de aanpassing bestaat, komen wijzigingen aan het header- of footerpatroon in het thema niet door.

### 3. Plugins en scripts van derden
- **Uitgeschakeld:** Hostinger Reach, Hostinger AI, Hostinger Easy Onboarding en Hostinger Tools. **Actief:** LiteSpeed Cache en Yoast SEO.
- Daarna gecontroleerd: http gaat nog met een 301 naar https, en www naar het adres zonder www (het werkt op serverniveau, niet via Hostinger Tools).
- **Vóór toestemming in Chromium:** geen enkel verzoek naar een ander domein dan robotmaaierkompas.nl. Er wordt geen cookie en geen localStorage gezet (alleen `wordpress_test_cookie`, en dat komt van de inlogpagina die ik zelf opende). De cookiebanner verschijnt. Het script `cdn-reach.hostinger.com/js/embed.js` is weg.

### 4. Metabeschrijvingen
Over ons en de auteurspagina: de teksten uit de opdracht staan in Yoast (gecontroleerd via `yoast_head_json`).

### 5. Tekstwijzigingen
- **Pagina 11:** de FAQ zegt nu "Bij de modellen die wij bekeken noemen fabrikanten hellingen van 30 tot 45%".
- **Pagina 12:** onderaan staat nu de zin over pagina 1 en 2, met links naar `/robotmaaier-zonder-draad/` en `/robotmaaier-test-vergelijking/`.
- **Methodepagina:** onder het scoremodel staat de zin met links naar pagina 1, pagina 2 en `/robotmaaier-kosten/`.

### 6. Pagina 4 `/robotmaaier-test-consumentenbond/` (#13)
- Gebouwd met het kopersgidspatroon:
  - titel en metabeschrijving uit het md-bestand, en de eerlijkheidsblok-variant "Gebaseerd op openbare pagina's van de genoemde organisaties, bekeken op 5 oktober 2026. We testen de maaiers niet zelf en nemen geen testcijfers over.";
  - de tabel, de gids met inhoudsopgave en een genummerd stappenplan;
  - vier FAQ-vragen, "Wat we niet weten" en het auteursblok;
  - interne links naar pagina 2 ("onze vergelijking", "de vergelijkingspagina"), `/robotmaaier-kosten/`, `/robotmaaier-zonder-draad/` ("Onze selectie") en de methodepagina (eerlijkheidsblok).
- **Bronnen:** gewone links, zonder `sponsored` of `nofollow`.
  - ⚠️ Het md-bestand geeft alleen domeinen. De links gaan daarom naar `https://www.test-aankoop.be`, `https://www.test.de/maehroboter/` en `https://www.consumentenbond.nl`. **Vul de precieze URL's in** (het Test-Aankoop-artikel en de vergelijker, de grasmaaierpagina van de Consumentenbond), en controleer de Stiftung Warentest-URL. Vanuit de bouwomgeving kon ik die sites niet openen.
- Gemeld en niet gewijzigd:
  - "getest" komt vier keer voor, telkens over de tests van andere organisaties ("Welke modellen precies zijn getest"), niet over ons.
  - De tekst noemt bedragen: "een set messen bij de geteste modellen tot 15 euro" (Stiftung Warentest) en "verpakkingen messen van ongeveer 15 tot 40 euro". Dat zijn afgeronde bedragen; de opdracht zegt "geen prijzen".
  - De cijfers van de tests (34 en 14 modellen, strook tot 20 cm) heb ik niet kunnen nagaan.

### 7. LCP van pagina 12 (lab, Lighthouse 12, mobiel)
- **LCP-element:** de alinea "Het korte antwoord" (tekst, geen afbeelding). De tijd zit vrijwel helemaal in de **render-vertraging**, door twee render-blokkerende stijlbladen (`tokens.css` en `rmk.css`, elk ongeveer 1,1 s op gesimuleerd 4G).
- Gemeten op de live paginaschil (mediaan van 3 metingen):

| Variant | LCP | FCP |
|---|---|---|
| Nu (twee CSS-bestanden) | 2,62 s | 2,07 s |
| CSS verkleind inline in de `<head>` | **1,23 s** | 1,23 s |
| Inline CSS en vet lettertype vooraf laden | 1,21 s | 1,21 s |

- **Thema 1.2.5:** `tokens.css` en `rmk.css` gaan verkleind inline in de `<head>`, gecachet per themaversie en bestandsdatum. Uitzetten kan met het filter `rmk_inline_css`. De editor gebruikt nog de bestanden. Het vooraf laden van het lettertype heb ik niet toegevoegd, want dat leverde minder dan 0,05 s op.
- Lokaal pixelvergelijking op 390 en 1366 px: inline CSS en de CSS-bestanden geven **identieke** screenshots.
- De inline CSS is ongeveer 39 KB (ongecomprimeerd) per pagina. Dat is de prijs voor één ronde minder.
- **Werkt pas na upload van 1.2.5.** Meet daarna opnieuw op de live site; na de lancering ook met PSI.

### Nog te doen
- [x] Mandy: thema 1.2.5 uploaden en activeren. Daarna meet ik de LCP van pagina 12 opnieuw (ronde 8).
- [ ] Mandy: de CDN-cache in hPanel legen (robots.txt).
- [x] Mandy: de precieze bron-URL's voor pagina 4 (ronde 8).
- [ ] Bij golf 2: de header- en footeraanpassing wissen, of de sectiepagina's eerst vullen en publiceren.

---

## Ronde 8 (6 oktober 2026): 1.2.5 live gemeten, bronnen pagina 4, bevriezing, lanceerlijst

Alles is **concept**: 76 pagina's, 0 berichten. Niets is gepubliceerd, ingepland, privé of wachtend. "Zoekmachines niet laten indexeren" staat aan. Het thema `robotmaaierkompas-child` 1.2.5 is actief.

### 1. Controle van 1.2.5 op de live site
- **De live HTML** bevat `<style id="rmk-inline-css">`, en `tokens.css` en `rmk.css` worden niet meer als bestand geladen.
- **De opzet:** de live paginaschil (`/?nc=…`, met header, footer, CSS, JS en lettertypen van robotmaaierkompas.nl) met de weergegeven conceptinhoud. Ter vergelijking dezelfde inhoud in de 1.2.4-schil van ronde 7 (met de twee CSS-bestanden).
- Lighthouse 12, mobiel, 3 metingen per variant:

| Pagina | Variant | Perf | LCP | FCP | CLS | TBT |
|---|---|---|---|---|---|---|
| P12 `/robotmaaier-kosten/` | 1.2.4 | 88–92 | 2,7–2,9 s | 2,1–2,4 s | 0 | 0–160 ms |
| P12 `/robotmaaier-kosten/` | **1.2.5 live** | **100** | **1,2 s** (3×) | 1,2 s | 0 | 0 ms |
| P1 `/robotmaaier-zonder-draad/` | 1.2.4 | 88–90 | 2,6 s | 2,4 s | 0 | 130–170 ms |
| P1 `/robotmaaier-zonder-draad/` | **1.2.5 live** | **100** | **1,4 s** (3×) | 1,4 s | 0 | 0–20 ms |

- **Ziet het er hetzelfde uit?** Ja, op 390 en 1366 px:
  - Ik heb van elk element op beide pagina's (534 en 871 elementen) de berekende stijlen en de positie en afmetingen vergeleken: **0 verschillen**. Alleen de ruwe tekst van tien CSS-variabelen verschilt: er staat geen spatie meer na een komma. Dat heeft geen invloed op de weergave.
  - De screenshots zijn identiek, op twee na. Bij P1 op 1366 px verschillen 36 pixels in de knoppen van de vaste cookiebanner. Bij P12 op 390 px verschilde bij één meting een handvol pixels, bij de herhaling niet. Dat is anti-aliasing: uitvergroot zijn de knoppen gelijk.

### 2. Bronnen pagina 4 (#13)
- De bronnenlijst heeft nu vier gewone links (zonder `sponsored` of `nofollow`), allemaal "bekeken op 5 oktober 2026":
  1. Test-Aankoop, nieuwsartikel: `https://www.test-aankoop.be/woning-energie/robotmaaiers/nieuws/test-beste-robotmaaiers-2026`
  2. Test-Aankoop, vergelijker: `https://www.test-aankoop.be/woning-energie/robotmaaiers/vergelijker`
  3. Stiftung Warentest: `https://www.test.de/maehroboter/`
  4. Consumentenbond: `https://www.consumentenbond.nl/grasmaaier`
- De afgeronde messenbedragen ("tot 15 euro", "ongeveer 15 tot 40 euro") staan er nog. Verder is er niets gewijzigd. De pagina is nog concept.
- **Bereikbaarheid:** vanuit de bouwomgeving kon ik de sites niet openen. De netwerkproxy blokkeert alle drie de domeinen (`CONNECT 403`, ook via de ophaaltool). Daarom heb ik in een zoekmachine gekeken of de adressen in de index staan:

| Link | Gevonden? |
|---|---|
| Vergelijker Test-Aankoop | ✅ In de index: "Vergelijk en koop de beste robotmaaier van 2026". |
| Consumentenbond `/grasmaaier` | ✅ In de index: "Best geteste grasmaaiers in 2026". Het gaat over grasmaaiers in het algemeen; de robotmaaiers staan onder `/grasmaaier/producten/robot-grasmaaier`. |
| ⚠️ Nieuwsartikel `…/nieuws/test-beste-robotmaaiers-2026` | **Niet gevonden.** Wel gevonden: `https://www.test-aankoop.be/woning-energie/robotmaaiers/nieuws/beste-robotmaaiers-test`, met de titel "Testaankoop test 30 robotmaaiers: dit zijn de beste robotgrasmaaiers van 2026". Misschien is jouw adres nieuwer of een doorverwijzing; dat kan ik niet nagaan. **Open het in je browser.** |
| ⚠️ `https://www.test.de/maehroboter/` | **Niet gevonden** als eigen pagina. De testpagina in de index is `https://www.test.de/Maehroboter-im-Test-4698387-0/` ("Mähroboter im Test"). Misschien verwijst `/maehroboter/` daarnaar door; **open het in je browser.** |

- ⚠️ Pagina 4 noemt bij Test-Aankoop 34 modellen. In de titel van het gevonden artikel staat "30 robotmaaiers", in de samenvatting "meer dan 30". Dat heb ik niet gewijzigd; controleer het in het artikel.

### 3. Thema bevroren op 1.2.5
Er komt geen nieuwe themaversie tenzij er een echte fout is. Wat er aan themawijzigingen opkomt, verzamel ik hier.

**Verzamelde themawijzigingen (niet uitgevoerd):**
- Geen fouten gevonden in deze ronde.
- *Menu en footer:* de themabestanden bevatten nog het volledige ontwerpmenu; live geldt de tijdelijke aanpassing in de database. Dit vraagt geen nieuwe versie: bij golf 2 kies je "Aanpassingen wissen".
- *Lettertype vooraf laden:* levert minder dan 0,05 s op (ronde 7) en is niet nodig.
- *Spaties in CSS-variabelen:* de verkleining haalt de spatie na komma's weg. Dat heeft geen invloed op de weergave en vraagt geen wijziging.

### 4. Lanceerlijst
Zie **`LANCERING.md`**. Daarin staan:
- de voorbereiding;
- de publicatievolgorde van de 15 pagina's: juridisch, dan Over ons en de auteur, dan de methode, dan pagina 12, 11, 4, 1 en 2, en de homepage als laatste;
- de controles vóór de indexering;
- wanneer de indexering aangaat;
- Search Console (DNS-verificatie, sitemap, URL-inspectie);
- Bing Webmaster Tools (importeren uit Search Console);
- de controles van de eerste week.

Op 6 oktober gecontroleerd voor die lijst:
- De 15 concepten van de eerste golf linken in de inhoud alleen naar elkaar. Pagina 2 linkt naar pagina 4, dus die gaan samen.
- Er staat geen `[`, `{{`, "Alfa", "Beta", "gepeild" of "Foto volgt" in de weergegeven tekst.

### Nog te doen
- [ ] Mandy: de twee ⚠️-bronlinks van pagina 4 in je browser openen, en het aantal modellen bij Test-Aankoop (34 of 30) nagaan.
- [ ] Mandy: de CDN-cache in hPanel legen (robots.txt). Dat staat ook in de lanceerlijst.
- [ ] Mandy: de lancering volgens `LANCERING.md`, op een datum die jij kiest.
- [ ] Na de bouw: de toepassingswachtwoorden intrekken.

---

## Ronde 9 (6 oktober 2026): pagina 4, tekstwijzigingen, prijzen in de productbox, thema 1.3.0

Alles is **concept**: 76 pagina's, niets is gepubliceerd. "Zoekmachines niet laten indexeren" staat aan. De themabevriezing op 1.2.5 is opgeheven voor deze ene opdracht: **thema 1.3.0** is gebouwd en lokaal getest. **Mandy moet het nog uploaden**; live draait nog 1.2.5.

### Netwerk
- Vanuit de bouwomgeving zijn alleen robotmaaierkompas.nl en een zoekmachine bereikbaar.
- **Geblokkeerd:** Coolblue, Bol, de sites van de fabrikanten (Navimow, Mova, Dreame, Eufy, Husqvarna, Gardena) en Test-Aankoop.
- Daardoor kon ik vandaag geen winkel- of fabrikantpagina openen. Zie "Prijzen", "Afbeeldingen" en "M003".

### 1. Pagina 4 (#13)
- De bronlink van het nieuwsartikel is nu `https://www.test-aankoop.be/woning-energie/robotmaaiers/nieuws/beste-robotmaaiers-test`.
- In de tabel staat nu "Een test van een dertigtal robotmaaiers in 2026 (34 modellen volgens hun nieuwsartikel)".
- Ook toegepast, uit de tekstwijzigingen:
  - het eerlijkheidsblok van pagina 4 ("… bekeken op 5 oktober 2026. We nemen geen testcijfers over.");
  - de eerste alinea (punt 11).

### 2. Tekstwijzigingen (tekstwijzigingen-afwerking.md)
Alleen de genoemde teksten zijn gewijzigd, en elke "was"-tekst is precies gevonden. De structuur is ongewijzigd: de vervangingen zijn gecontroleerd op hetzelfde aantal `div` en `ul`.

| Punt | Waar | Gedaan |
|---|---|---|
| 1, 2 | Homepage (#9) | Openingstekst en het tweede punt van "Wat we anders doen". De vetgedrukte eerste zin blijft vet. |
| 3 | Eerlijkheidsblok | Op p1, p2, p11 en p12 de nieuwe zin, met een link naar `/hoe-we-beoordelen/`. Pagina 4 kreeg zijn eigen variant. Ook het patroon is bijgewerkt, met `[datum]` als invulveld. |
| 4 | Scoreblok en scorecel | Het label is nu "Betrouwbaarheid en prijs-kwaliteit worden toegevoegd zodra er genoeg reviews en prijzen zijn." (PHP en rmk.js). Het woord "Functiescore" staat er al vlak boven als soort score, dus samen lees je "Functiescore. Betrouwbaarheid …". Daarom staat het er niet nog een keer in. In de balkjes blijft "onvoldoende data", en de rekenregels zijn ongewijzigd. Alle acht modellen met een functiescore missen precies betrouwbaarheid en prijs-kwaliteit, dus het label klopt bij elk model. |
| 5 | Productbox | Zie hieronder. |
| 6 | Over ons (#77) | Nieuwe alinea. |
| 7 | Footer | In het thema en in de tijdelijke live footer (template-onderdeel `custom`): "Wij vergelijken robotmaaiers op specificaties, kosten en reviews. Zie Hoe we beoordelen." Live gecontroleerd. |
| 8 | Methodepagina (#76) | Eerste alinea. De kop "Wat we wel en niet doen" heet nu "Onze werkwijze", ook in de inhoudsopgave; de vier punten zijn vervangen. |
| 9 | Pagina 1 (#11) | De drie teksten, en de kop "Wat we nog uitzoeken". |
| 10 | Pagina 2 (#12) | Openingsalinea. De bestaande link "over onafhankelijke tests" blijft. |
| 11 | Pagina 4 | Zie 1. |
| 12 | Redactiebeleid (#84) | Nieuwe zin. De affiliate-melding heeft geen vergelijkbare zin. |

**Gemeld, niet gewijzigd** (staat niet in de opdracht):
- ⚠️ **Auteursblok** (themapatroon, op elke pagina): "Op deze site test ze de maaiers niet zelf: …". En de **auteurspagina** (#78): "Op robotmaaierkompas.nl test ze de maaiers niet zelf." Volgens de toon hoort deze zin alleen op de methodepagina en Over ons.
- **Methodepagina:**
  - "met het label 'voorlopig, zonder' gevolgd door de ontbrekende onderdelen". Dat label bestaat niet meer.
  - "Op dit moment tonen we nog geen winkelprijzen." Dat klopt niet meer zodra 1.3.0 live staat.
  - Hetzelfde "voorlopig, zonder" staat in de uitleg op de latere pagina's #14, #15, #16 en #64.
- **Pagina 1:**
  - de koppen "(functiescore 92,7, voorlopig)" en "(87,3, voorlopig)";
  - "Alle scores zijn voorlopig".
- **Pagina 2:** "met het label 'voorlopig'".
- **Pagina 12:**
  - "voorlopige functiescores" en "Die scores zijn voorlopig: …";
  - de kop "Wat we nog niet weten" (punt 9 gold alleen voor pagina 1).
- **Footer:** "Koop je via een winkelknop, dan krijgen wij mogelijk een commissie." Er zijn geen affiliatelinks.
- Kop-aan-kop #26 (latere golf, nog met invulvelden): dezelfde lege prijstoestand als het patroon ("Bekijk de actuele prijs" naar `[fabrikantpagina Model A/B]`).

### 3. Prijzen in de productbox (thema 1.3.0, `inc/prijzen.php`)
- **Geldige prijs.** De productbox toont "Laagste nieuwe prijs rond **899 euro** bij Coolblue, gezien op 5 oktober 2026". Daaronder staat de knop "Bekijk bij Coolblue": een gewone link naar de productpagina, zonder `/ga/`, zonder `sponsored` en zonder affiliatecode.
  - Coolblue staat in de lijst met affiliatedomeinen. Knoppen uit `inc/prijzen.php` zijn daarom uitgezonderd van het automatische `rel="sponsored nofollow"` (attribuut `data-rmk-direct`).
- **Geen geldige prijs.** Dan alleen de knop "Bekijk de actuele prijs" naar de fabrikantpagina. Is er ook geen fabrikantpagina bekend, dan is er geen prijsblok.
- **Geldig betekent:**
  - een bedrag, winkel, datum en https-URL zijn ingevuld;
  - het type is winkel of fabrikant (geen marketplace);
  - het is geen Bol (URL en naam) en niet Amazon, eBay, Marktplaats, AliExpress, Temu of een trackingdomein;
  - de datum ligt **niet langer dan 14 dagen** terug (dag 14 telt nog mee, dag 15 niet) en niet in de toekomst.
- Bedragen worden afgerond op hele euro's.
- **Automatisch verdwijnen.** De geldigheid wordt bij elke weergave berekend. Daarnaast leegt een nachtelijke taak (`rmk_prijzen_verloop`, 00:10) de LiteSpeed-cache zodra er een prijs is verlopen, zodat de prijs niet in een gecachte pagina blijft staan.
- **Werking.** De productboxen in de pagina's hebben een scorecel met `data-model`. Het prijsblok in die box wordt bij het weergeven ingevuld, vóór de server-side score.
  - In de inhoud van pagina 1 staat nu `<div class="rmk-offer"></div>`. **Tot 1.3.0 live staat, is dat vak in de voorvertoning leeg.**
- **modellen.json** (script `excel_naar_json.py`): per model `prijs` = {bedrag, winkel, datum, url, type} en `fabrikant_url`, en in `algemeen` de velden `prijzen_gecontroleerd_op` en `prijs_max_dagen`.
  - Bron is het blad **Prijzen** van het Excel-bestand: regels met "Op voorraad" = ja (volgens Leesmij betekent dat ook een nieuw exemplaar), type winkel of fabrikant, en een URL in de kolom Bron. Bol-regels worden overgeslagen.
  - Aanschaf in de calculator blijft leeg, zoals besloten.
  - De dataroute accepteert het veld `prijs` alleen met een heel bedrag, type winkel of fabrikant, en een toegestane https-URL.
- **Live:** het modelbestand is via de dataroute opgeslagen (gegenereerd 6-10-2026 10:11). Met 1.2.5 heeft dat geen zichtbaar effect.
- **Tests:**
  - `tests/prijs-test.php` (nieuw): 18 van 18 geslaagd, onder andere voor 14 en 15 dagen, Bol, marketplace, http, afronding en de dataroute.
  - `tests/score-test.php`: alles geslaagd; PHP en rmk.js zijn gelijk in 2001 gevallen.
  - `tests/bol-test.php`: alles geslaagd.
  - Lokaal weergegeven met de echte inhoud van pagina 1, op 390 en 1366 px: geen horizontaal scrollen en geen JavaScript-fouten.

### 4. Prijzen van de acht modellen
**Gecontroleerd op 6 oktober 2026, maar niet ververst.** De winkel- en fabrikantsites zijn vanuit de bouwomgeving geblokkeerd. Ik kon dus geen enkele prijs met de datum van vandaag bevestigen, en heb er daarom ook geen een met die datum ingevuld.

Gebruikt worden de prijzen uit het blad Prijzen van het Excel-bestand, gezien op **5 oktober 2026**. Ze zijn geldig tot en met 19 oktober.

| Model | Getoond | Bron (blad Prijzen) |
|---|---|---|
| M002 Navimow i206 AWD | rond 899 euro bij Coolblue | coolblue.nl/product/975016 |
| M004 Mova LiDAX Ultra 800 | rond 699 euro bij Mova | nl.mova.tech (fabrikant) |
| M005 Mova LiDAX Ultra 1200 | rond 814 euro bij Mova | nl.mova.tech (fabrikant) |
| M006 Eufy E15 Solo | rond 918 euro bij Coolblue | coolblue.nl/product/975391 |
| M008 Dreame A1 Pro | rond 729 euro bij Coolblue | coolblue.nl/product/962143 |
| M010 Husqvarna 410VE NERA | rond 3.049 euro bij Husqvarna | husqvarna.com/nl (fabrikant) |
| M011 Gardena Sileno Free 800 | rond 1.099 euro bij Coolblue | coolblue.nl/product/959330 |
| M001 Navimow i105E | **geen prijs.** Alleen Bol of een marketplace-verkoper had het op voorraad; Navimow en Hornbach niet. Daarom staat er alleen de knop "Bekijk de actuele prijs" naar de Navimow-pagina. | — |

- Opgevallen: M002 heeft in het blad Prijzen geen fabrikantregel. Verloopt de Coolblue-prijs, dan is er bij M002 geen knop meer.
- **Vóór 19 oktober** (en vlak voor de lancering): prijs en voorraad opnieuw controleren in het Excel-bestand, de datum aanpassen, en het script met `--upload` draaien. Dit staat ook in `LANCERING.md`.

### 5. Afbeeldingen
Ik heb niets gedownload en niets geplaatst. De fabrikantsites zijn geblokkeerd, dus geen enkele gebruiksvoorwaarde kon ik lezen. Dit vond ik via de zoekmachine:

| Fabrikant | Pers- of mediapagina | Voorwaarde |
|---|---|---|
| Segway-Ninebot / Navimow | Geen persmap gevonden. Wel "About us" (navimow.segway.com/pages/about-us) en nieuws (navimow.segway.com/ie/news/…). | Onbekend: **weggelaten** |
| Mova | Geen persmap gevonden; alleen persberichten via PR Newswire. | Onbekend: **weggelaten** |
| Dreame | Geen persmap gevonden. | Onbekend: **weggelaten** |
| Eufy | Geen persmap gevonden. | Onbekend: **weggelaten** |
| Husqvarna | Press room per land (bijv. `https://www.husqvarna.com/ie/learn-and-discover/press-room/`); volgens een persbericht staan de beelden in een image bank op `www.husqvarna.com/press`. Perscontact: press@husqvarna.se. | De algemene gebruiksvoorwaarden zeggen "alleen persoonlijk, niet-commercieel gebruik, tenzij anders vermeld in de Husqvarna Social Media Newsroom". De voorwaarde van de image bank zelf kon ik niet lezen: **weggelaten** |
| Gardena | Geen persmap gevonden. | Onbekend: **weggelaten** |

De productboxen blijven zonder foto. Het bijschrift "Foto: (fabrikant)" en de alt-tekst kunnen erbij zodra een beeld met een duidelijke voorwaarde er is.

### 6. Layout (voorlopig, tot het pakket van Claude Design er is)
- De containers stonden al gecentreerd (1152 px). De paginakop, het kruimelpad, het eerlijkheidsblok en de tekstkolom stonden daarbinnen links.
- In 1.3.0 staan ze nu gecentreerd op leesbreedte (42rem), met één CSS-regel in `rmk.css`. Tabellen, de calculator en tweekolomsblokken blijven op de volle containerbreedte, ook gecentreerd.
- Mobiel is ongewijzigd.
- Klein verschil: paginakoppen met een eigen `max-width: 48rem` in de inhoud (kopersgids, juridisch, hulp) staan iets breder dan het kruimelpad.
- Logo, favicon en het deelbeeld volgen met het Claude Design-pakket.

### 7. M003 Segway Navimow i210 LiDAR (één model per sessie)
- **Niet afgerond.** Voor dezelfde stappen als eerder (waarde met bron en datum in het Excel-bestand, dan het script) moet ik de pagina's van de fabrikant en de winkels kunnen openen. Die zijn geblokkeerd. Ik heb niets ingevuld en niets geschat.
- **Te koop in Nederland: alleen een aanwijzing uit de zoekmachine, niet geopend.**
  - Proshop.nl noemt de "Segway Navimow i210e LiDAR Pro", op voorraad.
  - MediaMarkt **België** noemt de "i210 LiDAR Pro".
  - Bij Coolblue of Navimow NL heb ik niets kunnen controleren.
- ⚠️ **Vraag:** is M003 "i210 LiDAR" hetzelfde model als de "i210E LiDAR Pro" bij de winkels? Dat kan ik niet nagaan.
- M003 is niet als niet leverbaar gemarkeerd: dat is niet vastgesteld. De volgende modellen (Husqvarna Automower 305 en 310, Gardena Sileno Minimo 250 en 500) volgen in latere sessies, één per sessie.

### Nog te doen
- [ ] Mandy: **thema 1.3.0 uploaden en activeren** (`robotmaaierkompas-child.zip`). Daarna controleer ik de productboxen, het label en de centrering live.
- [ ] Mandy: zet in de netwerkinstellingen van deze omgeving de nodige domeinen open. Dan kan ik prijzen verversen, M003 en de volgende modellen uitzoeken en de persvoorwaarden lezen. Nodig zijn onder andere coolblue.nl, nl.navimow.com, navimow.segway.com, nl.mova.tech, nl.dreametech.com, eufy.com, husqvarna.com, gardena.com, proshop.nl en mediamarkt.nl. Een andere mogelijkheid: jij vult de Excel-rijen aan.
- [ ] Mandy: beslissen over de gemelde zinnen (auteursblok, methode, pagina 1, 2 en 12, en de commissiezin in de footer).
- [ ] Prijzen verversen vóór 19 oktober.

---

## Ronde 10 (6 oktober 2026): thema 1.3.1, het afwerkpakket van Claude Design en 1.3.0 samen

Alles is **concept**: 76 pagina's, niets is gepubliceerd. "Zoekmachines niet laten indexeren" staat aan. Er is geen netwerktoegang gebruikt voor beelden of prijzen; die blijven voor de datasessie. **Mandy moet 1.3.1 nog uploaden**; live draait nog 1.2.5.

### Afwerkpakket (README stap 1 tot 9)
| Stap | Gedaan |
|---|---|
| 1. Samenvoegen | `css/`, `logo/`, `iconen/`, `illustraties/` en `deelafbeelding/` staan naast `tokens.css` en `rmk.css`. De snippets en de README staan in `patterns-bron/afwerking/` (niet in de zip). De voorbeeldpagina's zijn alleen lokaal gebruikt. Ik heb de SVG's nagekeken: geen scripts en geen externe verwijzingen. |
| 2. CSS laden | **In de inline CSS** (punt 5 van de opdracht): `rmk_inline_css()` verkleint nu `tokens.css`, `rmk.css` en `css/rmk-afwerking.css`. `url()` wordt per bestand goed gezet, dus `../illustraties/…` werkt. Valt de inline CSS uit (filter `rmk_inline_css`), dan wordt `rmk-afwerking.css` na `rmk.css` geladen. Ook toegevoegd aan `add_editor_style()`. De tijdelijke centreerregels uit 1.3.0 zijn weg; de hoofdkolom komt nu uit `.rmk-column`. |
| 3. Favicon en deelafbeelding | `favicon.svg`, `favicon-32.png` en `apple-touch-icon-180.png` gaan via `wp_head`. De standaard-icoontags van WordPress staan uit, zodat er geen dubbele zijn; Yoast zet zelf geen favicon. **Sitepictogram** (`favicon-512.png`) en **standaard og:image in Yoast** (`deelafbeelding-1200x630.png`): de knop **Gereedschap > Robotmaaierkompas > Huisstijl toepassen** (of `POST /wp-json/rmk/v1/huisstijl`) zet beide als PNG in de mediabibliotheek. De omzetting naar WebP staat daarbij uit, want WebP gaf een verkeerd `og:image:type`. Lokaal getest: `og:image` = de PNG van 1200×630. **Kan pas na de upload van 1.3.1.** De statuspagina heeft er twee controles bij. |
| 4. Logo | Header (`logo-horizontaal-licht.svg`) en footer (`logo-horizontaal-donker.svg`, lazy, onder de vouw). Een filter vervangt elk `a.rmk-logo` bij het weergeven, ook in de live header- en footeraanpassing (template-onderdelen `custom`). Daardoor hoefde ik daar niets aan te passen en is er vóór de upload geen kapot logo. |
| 5. Hoofdkolom | Alle `rmk-container`s in de 76 concepten en de paginapatronen kregen `rmk-column`. `--narrow` voor kopersgidsen (o.a. pagina 4 en 11), hulp, methode, Over ons, auteur en juridisch; `--wide` voor de groep met de vergelijkingstabel op pagina 2. Groepsblokken: `className` en HTML zijn gelijk aangepast (blokvalidatie). |
| 6. Kernpagina's | Pagina 1, 2 en 12, de latere toplijsten en de patronen toplijst, vergelijking en kosten hebben nu de lichte kop met hoogtelijnen (`rmk-pageband`), het icoon en een gecentreerde kop. De eigen eyebrow, H1 en "Door … bijgewerkt op" blijven; de snippettekst is niet gebruikt. |
| 7. Homepage | Zie hieronder. |
| 8. Productfoto's | Zie "Productbox". |
| 9. Publicatiecontrole | Ongewijzigd. In de concepten van de eerste golf staan geen `[haken]` (gecontroleerd); de invulplekken staan alleen in de patronen. |

### Correcties en besluiten
1. **Hero:**
   - Lead: de tekst uit tekstwijzigingen-afwerking.md, niet de snippettekst. De eigen H1 blijft.
   - Eyebrow: "Onafhankelijk vergeleken", uit het ontwerp.
   - Knoppen: de snippet linkte naar `/beste-robotmaaier/` en `/vergelijken/`, die er nog niet zijn. Nu gaan ze naar "Bekijk de robotmaaiers zonder draad" (`/robotmaaier-zonder-draad/`) en "Zelf vergelijken" (`/robotmaaier-test-vergelijking/`).
   - **Eerlijkheidsblok:** overal de nieuwe tekst. Pagina's met het patroon gebruiken de patroontekst uit 1.3.0, de andere hebben de tekst in de inhoud. Er staat nergens meer oude tekst.
2. **Vier ingangen:** naar `/robotmaaier-zonder-draad/`, `/robotmaaier-test-vergelijking/`, `/robotmaaier-zonder-grensdraad/` en `/robotmaaier-kosten/`.
   - Titels en regels komen van de bestaande kaarten. Voor "Robotmaaier zonder grensdraad" is de regel afgeleid van de titel van die pagina: "Hoe werkt het met RTK, camera of LiDAR, en wanneer kies je het?"
   - Het onderdeel "Hoe we beoordelen" is nu een donkere sectie met de bestaande kaarttekst.
   - **Keuzehulp:** de sectie "Begin bij je tuin, niet bij het merk" met de illustratie `tuin.svg` en de knop "Naar de keuzehulp" gaat naar `/robotmaaier-zonder-draad/#keuzehulp`. Het keuzehulpblok op pagina 1 kreeg dat anker. De keuzehulp zelf staat niet meer op de homepage.
   - **Onlangs bijgewerkt:** de shortcode `[rmk_onlangs_bijgewerkt]` toont de drie laatst bijgewerkte gepubliceerde pagina's, met Nederlandse datum. De homepage, verplichte pagina's en sectiepagina's tellen niet mee. Bij minder dan drie verschijnt er niets; live is dat nu het geval, want er is niets gepubliceerd.
   - Verder op de homepage: "Wat we anders doen", "Wie zit erachter?", het auteursblok en de affiliate-melding, in de hoofdkolom.
   - **Achtergronden:** donker (hero), vertrouwensstrook, wit (ingangen), licht groen (keuzehulp), standaard, en donker groen (Hoe we beoordelen).
3. **Productbox:**
   - Geen Bol; de prijsregel uit 1.3.0 blijft.
   - Het fotokader uit het pakket (`rmk-photo--square`, bijschrift "Foto: (fabrikant)", alt "(model), productfoto") komt er alleen als het model in modellen.json een `foto` heeft. Bol-, Amazon- en marketplace-domeinen worden geweigerd, ook de beeldserver van Bol `s-bol.com`. De dataroute controleert dit veld ook.
   - In de patronen staat de plaatsvervanger uit het pakket. Die wordt bij het weergeven altijd weggehaald (filter, plus CSS als vangnet), dus nooit getoond op een gepubliceerde pagina.
   - Er zijn nu geen foto's: dat is voor de datasessie.
4. **Tekstwijzigingen:**
   - **Auteursblok** (patroon) en de tweede alinea van de **auteurspagina** (#78): de nieuwe teksten.
   - **Methodepagina** (#76): de prijszin is vervangen door "Een prijs noemen we alleen met de winkel en een datum. Prijzen ouder dan 14 dagen verdwijnen automatisch, en we tonen geen prijzen van marketplace-verkopers." Het label "voorlopig, zonder" is vervangen door het nieuwe scorelabel.
   - **Pagina 1** (#11): de koppen "(functiescore 92,7)", "(87,3)" enzovoort, zonder "voorlopig". "Alle scores zijn voorlopig en komen uit …" is "Alle scores komen uit …" geworden.
   - **Pagina 2** (#12): ", met het label 'voorlopig'" is weggehaald.
   - **Pagina 12** (#18): "voorlopige functiescores" is "functiescores" geworden, en "Die scores zijn voorlopig:" is "Die scores zijn functiescores:" geworden.
   - In de eerste golf staat nergens meer "voorlopig" of "niet zelf".
   - **Footer** (thema en live aanpassing, live gecontroleerd): "Wij kunnen een commissie ontvangen bij aankopen via links op deze site. Zie de affiliate-melding."
   - Niet gewijzigd: de zin van het patroon affiliate-melding ("Advertentie: via deze knoppen krijgen wij mogelijk een commissie …"). Die stond niet in de opdracht.
5. **CSS en LCP:** zie hieronder.
6. **Logo, favicon, sitepictogram en deelafbeelding:** zie stap 3 en 4.
7. **Afbeeldingen en prijzen:** niet aangeraakt.

### Browsertest (Chromium, lokale testsite met de live header en footer en de nieuwe inhoud)
| Breedte | Menu | Overig |
|---|---|---|
| 1440 en 1366 px | **Vijf items zichtbaar**, elk op één regel (44 px), geen menuknop | Hoofdkolom 1088 px gecentreerd, tekstpagina's 864 px. Geen horizontaal scrollen. |
| 1280 en 1024 px | Menuknop. Het pakket klapt het menu in tussen 64 en 82rem, zodat items nooit over twee regels lopen. | Geen horizontaal scrollen |
| 390 px (mobiel) | **Ingeklapt** tot de menuknop; uitgeklapt staan alle vijf items onder elkaar | Geen horizontaal scrollen |

- Getest: homepage, pagina 1, 2, 4 en 12, de methodepagina en de auteurspagina. Geen JavaScript-fouten. De enige consolemelding was de auteursfoto van het live domein, die het testcertificaat in de testomgeving niet laadde.
- Gecontroleerd:
  - de links van de homepage (zie hierboven);
  - het anker `#keuzehulp` op pagina 1;
  - de prijsregels in de productboxen ("Laagste nieuwe prijs rond 899 euro bij Coolblue, gezien op 5 oktober 2026");
  - het nieuwe label in de scorecellen;
  - de kostencalculator (730 euro over 5 jaar geeft 146 euro per jaar);
  - het filter met de tabel op pagina 2 (8 rijen);
  - favicon, logo's en `og:image`;
  - dat er geen plaatsvervanger op de pagina's staat.

### LCP (Lighthouse 12, mobiel, 3 metingen, met gzip zoals de live server)
- **Het LCP-element is nu de H1 in de nieuwe kop**, in Schibsted Grotesk.
  - In 1.3.1 wordt dat lettertype vooraf geladen. Dat scheelt 0,4 s in FCP.
  - Het footerlogo laadt lazy.

| Pagina | LCP | FCP | CLS | TBT | Score |
|---|---|---|---|---|---|
| P1 `/robotmaaier-zonder-draad/` | **1,8 s** (3×) | 0,9 s | 0 | 40 ms | 100 |
| P12 `/robotmaaier-kosten/` | **1,9 / 1,9 / 1,8 s** | 0,9 s | 0 | 10–40 ms | 100 |

- Doel onder 2 s: gehaald, maar met weinig marge. Dat komt door de lettertypen van de kop (47 KB) en de basistekst.
- **Eerlijk vergeleken met eerdere rondes:**
  - De metingen van ronde 7 en 8 (1,2 en 1,4 s) waren te gunstig. De lettertypen laadden daar niet in de testopstelling (ander domein).
  - Zonder gzip komt dezelfde pagina op 2,4 s.
  - Na de upload meet ik het opnieuw op de live site, na de lancering ook met PSI.

### Thema 1.3.1 (gebouwd en lokaal getest; Mandy moet het nog uploaden)
- **Tests:**
  - `tests/score-test.php`: geslaagd.
  - `tests/prijs-test.php`: 23 van 23 geslaagd, nu ook voor foto en plaatsvervanger. De teller werkte niet goed binnen `wp eval-file`; dat is hersteld.
  - `tests/bol-test.php`: geslaagd.
  - PHP-lint: alles in orde.
- Zip `robotmaaierkompas-child.zip`: 392 KB.
- **Let op tot de upload:** de concepten verwijzen al naar het icoon in de kop (`logo/icoon-*.svg`) en naar `illustraties/tuin.svg`. In de voorvertoning ontbreken die beelden tot 1.3.1 actief is.

### Nog te doen
- [ ] Mandy: **1.3.1 uploaden en activeren**, en daarna **Huisstijl toepassen** (Gereedschap > Robotmaaierkompas). Daarna controleer ik live het logo, het favicon, `og:image`, het menu en de LCP.
- [ ] Datasessie: foto's (met een duidelijke voorwaarde), prijzen verversen vóór 19 oktober, en M003.

---

## Ronde 11 (6 oktober 2026): thema 1.3.2, productbox met specificatiekaart

Alles is **concept**: 76 pagina's, niets is gepubliceerd. "Zoekmachines niet laten indexeren" staat aan. Live draait **1.3.1**, dat Mandy heeft geüpload. **1.3.2 is gebouwd en lokaal getest; Mandy moet het nog uploaden.**

### 1. Titel en score
- Op pagina 1 (#11) zijn de zeven H3's boven de kaarten weg, zoals "Segway Navimow i206 AWD (functiescore 92,7)".
- Naam en score staan nu alleen in de kaart.

### 2. Scorelabel
- Het gestippelde kader is weg.
- Onder de score staat nu "Functiescore: wat deze maaier kan. Hoe we scoren", met een link naar `/hoe-we-beoordelen/`. Dat geldt in de productbox, in het scoreblok en in rmk.js; PHP en JS zijn gelijk (2001 gevallen getest).
- **In tabellen** staat de regel één keer onder de tabel in plaats van in elke rij. Dat geldt voor de scoretabel (shortcode) en voor de vergelijkingstabel op pagina 2 (#12, één regel toegevoegd).

### 3. Teksten in de kaart
- `modellen-teksten.json` staat in de repository als `scripts/modellen_teksten.json`.
  - Het script zet `beste_voor`, `pluspunten` en `minpunten` in modellen.json; de acht modellen worden alle acht gevonden.
  - Live opgeslagen via de dataroute (gegenereerd 6-10-2026 15:45).
  - De dataroute controleert de velden: een tekst of een lijst van hoogstens 8 teksten, elk hoogstens 300 tekens.
- In de kaart:
  - "Beste voor" met de tekst;
  - de pluspunten en minpunten als lijsten met de plus- en mintekens uit het ontwerp, over de volle kaartbreedte.
- Op pagina 1 zijn de losse alinea's weg: twaalf alinea's "Voor wie / Pluspunten / Minpunten", en de drie vrije alinea's bij de i105E, de E15 Solo en de Gardena (die herhaalden hetzelfde). Lege secties zijn opgeruimd.
- ⚠️ **Daarmee verdwenen ook drie zinnen die niet in de nieuwe teksten staan:**
  - i105E: "Het stond nog bij een winkel nieuw te koop."
  - E15 Solo: "die twee cijfers komen niet overeen" (de minpunt noemt wel 40% en 32,5%).
  - Gardena: "geen 4G".
  Wil je ze terug, zet ze dan in modellen_teksten.json.
- Gevolg: de scoretabel op pagina 1 toont nu ook de kolom "Beste voor", omdat die tekst er is. De kolom "Prijs vanaf" zegt nog "bij de winkel"; de prijs staat in de kaart.

### 4. Specificatiekaart (pakket v1.3, README stap 1 tot 5)
- **Samengevoegd:**
  - `css/rmk-specificatiekaart.css`, 5 iconen en 2 illustraties;
  - de snippets in `patterns-bron/specificatiekaart/`.
  - Er wordt niets overschreven. De bestanden bevatten geen scripts en geen externe verwijzingen.
- **CSS:** in de inline CSS, na rmk-afwerking. De verkleining laat `url(...)` en de ingebedde SVG-iconen nu onaangetast. Als bestand alleen als de inline CSS uit staat; ook in de editor.
- **Productbox** (wordt bij het weergeven gevuld uit modellen.json):
  - Zonder foto: de kaart met merk en model in het vlak (`aria-hidden`, want de H3 noemt ze), en "Geen productfoto beschikbaar".
  - Met foto: de fotovariant met "Foto: (fabrikant)" en alt-tekst. Bol-, Amazon- en marketplace-domeinen worden geweigerd.
  - **Vijf kenmerken:** oppervlak (`max_tuingrootte_m2`), helling (`max_helling_pct`), navigatie (RTK + camera, camera, LiDAR, RTK), geluid (`geluid_dba`, als "59 dB") en verbinding (4G, module, geen).
  - Ontbreekt een waarde, dan komt de `is-missing`-chip, met "onbekend" voor schermlezers. Bij de acht modellen ontbreekt niets.
- **Patronen:** de productboxen en kop-aan-kop hebben de kaart met invulvelden.
- **Indeling op desktop** (vanaf 768 px): de kaart staat links; rechts staan titel, "Beste voor", score en prijs; de plus- en minpunten staan eronder over de volle breedte. Op mobiel staat alles onder elkaar. Eerst stond de titel in een smalle middenkolom; dat is aangepast.
- **Geen lege ruimte onderin:** gemeten 1 px tussen de laatste inhoud en de rand, bij alle 8 kaarten en op alle breedtes.

### 5. Browsertest (Chromium, lokaal, live header en footer)
| Breedte | Resultaat |
|---|---|
| 1440 / 1366 px | Menu met vijf items zichtbaar. Kaarten in twee kolommen. Geen horizontaal scrollen. |
| 1024 / 768 px | Menuknop. Kaarten in twee kolommen. Geen horizontaal scrollen. |
| 390 px | Menuknop. De kaart staat bovenaan in de productbox, de chips in twee kolommen en de vijfde over de volle breedte. Geen horizontaal scrollen. |

- Geen JavaScript-fouten op de homepage, pagina 1, 2 en 12.
- Er zijn geen gestippelde kaders meer bij de scores.
- Op pagina 1 staan 8 kaarten, elk met "Beste voor", plus- en minpunten en een prijsregel (bij de i105E de knop "Bekijk de actuele prijs").

### 6. LCP (Lighthouse 12, mobiel, gzip, 3 metingen)
| Pagina | LCP | FCP | CLS | TBT | Score |
|---|---|---|---|---|---|
| P1 | **1,8 s** (3×) | 0,9–1,0 s | 0 | 0–120 ms | 99–100 |
| P12 | **1,8 / 1,8 / 1,7 s** | 0,9 s | 0 | 0–30 ms | 100 |

Het doel van onder 2 s is gehaald. Het LCP-element is de H1 in de kop.

### 7. Gevonden en hersteld: een beheerroute stond in de cache
- **Fout:** LiteSpeed cachete het antwoord van `GET /wp-json/rmk/v1/status` op een verzoek met een toepassingswachtwoord. LiteSpeed ziet zo'n verzoek niet als ingelogd. Daardoor was de statuslijst ook **zonder inloggen** te zien.
  - Inhoud: de bouwcontroles, zoals indexering, permalinks, plugininstellingen en de naam van de Yoast-persoon.
  - Geen wachtwoorden, sleutels of conceptteksten.
  - Andere routes heb ik nagelopen (pagina's met `context=edit`, instellingen, template-onderdelen, thema's, gebruikers, modellen): die gaven zonder inloggen 401 en werden niet gecachet.
- **Direct gedaan:** de cache geleegd via de dataroute. Daarna gaf `/rmk/v1/status` zonder inloggen 401.
- **In 1.3.2:** antwoorden van `/rmk/v1/` en elk REST-antwoord aan een ingelogde gebruiker of een verzoek met Basic-authenticatie krijgen `litespeed_control_set_nocache`, `Cache-Control: no-store, private` en `X-LiteSpeed-Cache-Control: no-cache`. Lokaal gecontroleerd.
- **Tot 1.3.2 live staat:** de status alleen bekijken via Gereedschap > Robotmaaierkompas, niet via de REST-route.

### Ook gedaan
**Huisstijl:** live toegepast via de route `rmk/v1/huisstijl` (onderdeel van ronde 10, punt 6).
- Sitepictogram is bijlage 216 (`favicon-512.png`).
- De standaard og:image in Yoast is `deelafbeelding-1200x630-1.png` (bijlage 217).
- De statuscontroles voor beide zijn groen.

### Tests
- `score-test.php`: geslaagd.
- `prijs-test.php`: **29 van 29** geslaagd, nu ook voor kaart, kenmerken, `is-missing`, foto, Bol-beeld, dubbel vullen en label.
- `bol-test.php`: geslaagd.
- PHP-lint: in orde.
- De zip is 404 KB.

### Nog te doen
- [ ] Mandy: **1.3.2 uploaden en activeren.** Daarna controleer ik live de kaarten, het label, de cacheheaders van `/rmk/v1/status` en de LCP.
- [ ] Mandy: beslissen over de drie verdwenen zinnen (zie punt 3).
- [ ] Datasessie: foto's (alleen met een duidelijke voorwaarde), prijzen verversen vóór 19 oktober, en M003.

---

## Ronde 12 (6 oktober 2026): thema 1.3.3, prijzen in de tabellen en geen cache voor de REST-API

Alles is **concept**: niets is gepubliceerd. "Zoekmachines niet laten indexeren" staat aan. Live draait **1.3.2**. **1.3.3 is gebouwd en lokaal getest; Mandy moet het nog uploaden.**

Er is nog geen release met uitgelichte beelden, dus dit werk zit in 1.3.3.

### 1. Prijs in de scoretabel (pagina 1) en de vergelijkingstabel (pagina 2)
- **Pagina 1** (shortcode `[rmk_scoretabel]`):
  - De kolom "Prijs vanaf" ("bij de winkel") heet nu **"Laagste nieuwe prijs"**.
  - Inhoud: "rond 899 euro" met de winkel klein eronder.
  - De regels zijn dezelfde als in de productbox: nieuw, op voorraad, winkel of fabrikant, geen Bol of marketplace, hoogstens 14 dagen oud. Anders "–" (schermlezers horen "geen actuele prijs").
- **Pagina 2** (#12) had geen prijskolom. Die heb ik toegevoegd: de kopkolom "Laagste nieuwe prijs" en per rij een cel `data-rmk-price="Mxxx"`, die bij het weergeven uit modellen.json wordt gevuld en dus ook vanzelf verloopt.
  - Rijen met een geldige prijs krijgen ook `data-price`, zodat sorteren op prijs en het budgetfilter werken.
- **Onder elke tabel** staat één regel: "Prijzen gezien op 5 oktober 2026. Laagste nieuwe prijs bij een winkel of de fabrikant, afgerond." Zijn er geen geldige prijzen, dan verdwijnt die regel.
- De patronen scoretabel en vergelijkingstabel zijn op dezelfde manier aangepast.
- Lokaal weergegeven:

| Model | Prijs in de tabel |
|---|---|
| M002 Navimow i206 AWD | rond 899 euro, Coolblue |
| M010 Husqvarna 410VE NERA | rond 3.049 euro, Husqvarna |
| M005 Mova LiDAX Ultra 1200 | rond 814 euro, Mova |
| M004 Mova LiDAX Ultra 800 | rond 699 euro, Mova |
| M008 Dreame A1 Pro | rond 729 euro, Coolblue |
| M001 Navimow i105E | – |
| M006 Eufy E15 Solo | rond 918 euro, Coolblue |
| M011 Gardena Sileno Free 800 | rond 1.099 euro, Coolblue |

- **Twee fouten gevonden en hersteld:**
  - Op pagina 2 werd de pagina op 1366 px **breder dan het scherm** (scrollWidth 1754). Oorzaak: de verborgen schermlezertekst (`.rmk-sr`, absoluut) in de prijscel viel buiten het scrollvak van de tabel. `.rmk-tablewrap` heeft nu `position: relative`; de tabel scrolt binnen haar vak, met de eerste kolom vast.
  - Op mobiel viel bij de scoretabel op pagina 1 "Functiescore, van 100" **buiten de kaart**. Dat komt door de kolom "Beste voor" uit 1.3.2. Nu staat "Beste voor" over de volle breedte onder naam en score, en de score is smaller en loopt door op de volgende regel.
- **Browsertest** (Chromium, 1366 en 390 px):
  - pagina 1 en 2 zonder horizontaal scrollen en zonder JavaScript-fouten;
  - de datumregel en de scoreregel staan onder beide tabellen.

### 2. Geen cache voor `/wp-json/`
- **1.3.3:**
  - Elk antwoord van een echte REST-aanvraag krijgt `litespeed_control_set_nocache`, `Cache-Control: no-store, no-cache, private, max-age=0`, `X-LiteSpeed-Cache-Control: no-cache`, `CDN-Cache-Control: no-store` en `Surrogate-Control: no-store`.
  - Gebeurt al bij `rest_api_init`, dus ook bij fouten.
  - Interne REST-aanroepen op gewone pagina's laten de paginacache met rust: lokaal gecontroleerd dat gewone pagina's geen no-store krijgen.
- **`/wp-json/rmk/` alleen voor beheerders:**
  - Ook de naamruimte-index `/wp-json/rmk/v1` geeft zonder beheerder 401 "Alleen voor beheerders".
  - `rmk/v1` en de routes staan niet meer in de openbare index `/wp-json/`.
  - Lokaal gecontroleerd zonder inloggen.
- **Live nu (1.3.2), zonder inloggen:**

| Adres | Antwoord |
|---|---|
| `/wp-json/rmk/v1/status` en `/modellen` | 401, met no-store |
| `/wp-json/rmk/v1` | 200, met alleen de lijst van routes. Geen gegevens, maar wel zichtbaar. Na 1.3.3: 401. |
| `/wp-json/` | noemt `rmk/v1` en zijn zeven routes. Na 1.3.3 niet meer. |

- **Hostinger-CDN:** de CDN gaf voor `/wp-json/rmk/v1` de status `DYNAMIC` (niet gecachet). Met `CDN-Cache-Control: no-store` hoort dat zo te blijven. Een uitzondering voor `/wp-json/*` in hPanel bij de CDN-instellingen is een extra vangnet; dat kan alleen Mandy.
- **Na de upload van 1.3.3** (gaat niet vóór de upload): ik controleer zonder inloggen of `/wp-json/rmk/`, `/wp-json/rmk/v1` en `/wp-json/rmk/v1/status` geen gegevens teruggeven, en of de cacheheaders en `x-hcdn-cache-status` kloppen. Mandy kan hetzelfde in een privévenster doen (zie LANCERING.md, stap 3).

### 3. De drie weggehaalde zinnetjes
Die blijven weg, zoals besloten.

### Tests
- `prijs-test.php`: **34 van 34** geslaagd, nu ook voor de tabelcel, "–", prijzen ouder dan 14 dagen en de datumregel.
- `score-test.php`: geslaagd.
- `bol-test.php`: geslaagd. De prijscel zonder prijs is nu "–".
- PHP-lint: in orde.
- De zip is 404 KB.

### Nog te doen
- [ ] Mandy: **1.3.3 uploaden en activeren.** Daarna controleer ik zonder inloggen `/wp-json/rmk/` en de cacheheaders.
- [ ] Mandy, als extra vangnet: in hPanel bij de CDN-instellingen `/wp-json/*` uitsluiten van de cache.
- [ ] Datasessie: prijzen verversen vóór 19 oktober (anders tonen beide tabellen "–" en verdwijnt de datumregel), foto's en M003.

### Aanvulling ronde 12: uitgelichte beelden (in dezelfde release 1.3.3)
1.3.3 was nog niet geüpload, dus de beelden zitten in dezelfde release.

**Gekoppeld (live, concepten):**

| Pagina | Uitgelicht beeld (bijlage) |
|---|---|
| homepage (#9) | homepage-hero (225), 1440×810 |
| /robotmaaier-zonder-draad/ (#11) | zonder-draad-header (226), 1440×810 |
| /robotmaaier-kosten/ (#18) | kosten-header (223), 1600×900 |
| /robotmaaier-test-vergelijking/ (#12) | vergelijken-header (224), 1280×720 |
| /robotmaaier-zonder-grensdraad/ (#17) | zonder-grensdraad-header (222), 1600×900 |
| /robotmaaier-test-consumentenbond/ (#13) | tests-header (221), 1600×900 |
| /hoe-we-beoordelen/ (#76) | methode-header (220), 1600×900 |

- Alle zeven zijn 16:9 WebP, met de WordPress-formaten 768, 1024 en (bij 1600) 1536.
- Het zijn sfeerfoto's van tuinen, een tafel en een vergrootglas, zonder herkenbaar merk of model. **Alt-tekst:** in de mediabibliotheek leeg, dus decoratief. De H1 ernaast zegt waar de pagina over gaat. Vult Mandy een alt-tekst in, dan wordt die gebruikt.

**Deelbeeld in Yoast:** per pagina het uitgelichte beeld, gecontroleerd via `yoast_head_json`.
- Eerst gaf Yoast nog het standaardbeeld. De REST-API zet het uitgelichte beeld pas ná het opslaan, en Yoast had zijn index al bijgewerkt. Na een tweede opslag kloppen ze alle zeven.
- ⚠️ De deelbeelden zijn **WebP**. De meeste platforms tonen dat, maar niet allemaal; een JPEG- of PNG-versie van 1200×630 is het veiligst. Dat is een keuze voor Mandy.

**Thema (`inc/beeld.php`):**
- **Kernpagina's, gidsen en de methodepagina:** het beeld staat onder de paginakop, in een 16:9-kader, met `width`, `height`, `srcset` en `sizes` (60rem of, in een smalle kolom, 50rem).
- **Homepage:** het beeld is de achtergrond van de hero. Daarop ligt een donkergroen verloop (`#133B26` op 90 / 85 / 92%) en daarboven het hoogtelijnen- en kompasmotief op 35%.
- **Contrast** (gemeten in Chromium op het lichtste punt achter de tekst, tekst onzichtbaar gemaakt):

| Tekst | 1366 px | 390 px |
|---|---|---|
| H1 | 6,42:1 | 7,09:1 |
| Introductie | 7,50:1 | 7,49:1 |
| "Onafhankelijk vergeleken" | 4,74:1 | 4,88:1 |

  Alles haalt AA. Bij het eerste verloop (86/80/90%) kwam "Onafhankelijk vergeleken" op 4,14:1; daarom is het verloop donkerder gemaakt.
- **Laden:** het kopbeeld heeft `fetchpriority="high"` en `loading="eager"`. Alle andere beelden in de inhoud laden lazy (`wp_omit_loading_attr_threshold` = 0): auteursfoto, kompasicoon, tuinillustratie, footerlogo en foto's in de kaarten.
  - Uitzondering: het headerlogo, klein en boven de vouw, laadt gewoon.
- **Browsertest** (1366 en 390 px): homepage, pagina 1, 4 en 12 en de methodepagina, zonder horizontaal scrollen en zonder JavaScript-fouten.
  - Mobiel laadt het 768-formaat, desktop het 1024-formaat (hero: 1440).

**LCP (Lighthouse 12, mobiel, gzip, 3 metingen per pagina):**

| Pagina | LCP | FCP | LCP-element |
|---|---|---|---|
| Homepage | 2,3 / 2,3 / 2,3 s | 0,9 s | hero-foto |
| P1 | 2,3 / 2,3 / 2,3 s | 0,9 s | kopfoto |
| P12 | 2,1 / 2,1 / 2,1 s | 0,9 s | kopfoto |

- CLS is 0, TBT 0–70 ms, score 98–99.
- ⚠️ **Het doel van onder 2,0 s wordt met de foto als LCP-element niet gehaald.** Wel valt het binnen "goed" van Core Web Vitals (≤ 2,5 s).
- **Proeven:**

| Proef | LCP |
|---|---|
| Kopbeeld 640 px (36–45 KB) of 480 px (23–28 KB) in plaats van 768 px (78–82 KB) | 2,0 s |
| Plus een preload van het beeld bovenaan de `<head>` | 2,0 s |
| Zonder preload van het kop-lettertype | 2,0 s (FCP 1,4 s) |
| Pagina 1 zonder kopbeeld | 1,9 s |
| Lettertypen als Latin-subset | scheelt maar 3 KB, dus geen winst |

  De ondergrens in deze labopstelling ligt rond 1,9–2,0 s: een gesimuleerde TTFB van 450 ms, plus de lettertypen (samen ruim 80 KB).
- **Opties** (Mandy kiest):
  1. **Een kleinere mobiele versie** (bijv. 680 px breed, kwaliteit 60–75, ongeveer 40 KB): ongeveer 2,0 s. Vraagt een extra beeldformaat in het thema en het opnieuw aanmaken van de formaten voor de zeven beelden.
  2. **Op mobiel het beeld kleiner of lager in de pagina**, zodat de H1 het LCP-element blijft: ongeveer 1,9 s.
  3. **Zo laten** (2,1–2,3 s in het lab) en na de lancering de echte cijfers van PSI en Search Console afwachten. De lab-TTFB is strenger dan een gecachte LiteSpeed-pagina.
  4. Het kop-lettertype (variabel, 47 KB) beperken tot de gebruikte gewichten. Verwachte winst: 0,05–0,1 s.
- **Mijn advies:** 1 en 2 samen als 2,0 s een harde grens is, anders 3.

**Tests:** score-, prijs- (34/34) en Bol-tests geslaagd, PHP-lint in orde, de zip is 408 KB.

---

## Ronde 13 (7 oktober 2026): thema 1.3.4, inhoudsopgave, analyse in de kaart, hub en deelbeeld

Alles is **concept**: 76 pagina's, niets is gepubliceerd. "Zoekmachines niet laten indexeren" staat aan. Live draait **1.3.3**. **1.3.4 is gebouwd en lokaal getest; Mandy moet het nog uploaden.**

### Controle na de upload van 1.3.3 (live, zonder inloggen)
- **`/wp-json/rmk/`:**
  - `/wp-json/rmk` en `/rmk/` geven 404.
  - `/rmk/v1`, `/rmk/v1/`, `/status`, `/modellen` en `/huisstijl` geven 401 "Alleen voor beheerders".
  - Allemaal met `Cache-Control: no-store` en `X-LiteSpeed-Cache-Control: no-cache`. Er komen geen gegevens terug.
- **De index `/wp-json/`** kwam nog uit een cache van vóór 1.3.3 (LiteSpeed én CDN: HIT) en noemde `rmk/v1` nog.
  - Ik heb LiteSpeed geleegd via de dataroute (bij het opslaan van de analyseteksten).
  - Daarna: `rmk/v1` staat niet meer in de index, `no-store` en `CDN-Cache-Control: no-store`, en de CDN-status is DYNAMIC.
- **Gewone pagina's** blijven cachebaar.
  - Kanttekening: `/` geeft nu 404, omdat de homepage concept is, en krijgt daardoor geen cache.

### 1. Inhoudsopgave (methodepagina, pagina 4 en 11) en filters (pagina 2)
- **Oorzaak:** vanaf 64rem (1024 px) was het blok vastgeplakt. In de smalle kolom stond het dan bóven de tekst in plaats van ernaast, en tijdens het scrollen schoof het over de tekst.
- **In 1.3.4:**
  - Onder 75rem (1200 px) is het nooit vastgeplakt (`position: static`); het staat dan boven de tekst.
  - Vanaf 75rem staat het in een eigen gridkolom (13–16rem) naast de tekst, alleen dáár vastgeplakt, met een maximale hoogte en eigen scroll.
  - Op die schermen is de smalle kolom van pagina's met een inhoudsopgave 64rem breed. Paginakop en kopbeeld blijven op 50rem.
- **Getest in Chromium** (methodepagina, pagina 4, 11 en 2; 390, 768, 1024 en 1440 px). Bij het scrollen door de hele pagina gemeten of het blok tekst, kopjes, lijsten of tabellen bedekt:

| Breedte | Stand | Overlap |
|---|---|---|
| 390 / 768 / 1024 px | `static` (pagina 2 op 1024 px: filters naast de tabel, niet vastgeplakt) | 0 |
| 1440 px | `sticky`, naast de tekst | 0 |

  Geen horizontaal scrollen en geen JavaScript-fouten.

### 2. Analyse in de kaart
- `modellen-analyse.json` staat als `scripts/modellen_analyse.json` in de repository. Het script zet per model het veld `analyse`; de acht modellen worden alle acht gevonden.
- Live opgeslagen via de dataroute (gegenereerd 7-10-2026 12:37). De dataroute controleert het veld (tekst van hoogstens 1500 tekens).
- **Kaart:** de analyse staat als eigen alinea onder "Beste voor" en het prijsblok en boven de plus- en minpunten, over de volle breedte en op leesbreedte. Lokaal gecontroleerd: bij alle 8 kaarten staat ze op die plek. Op 1440 en 390 px is er geen horizontaal scrollen.
- **Pas zichtbaar met 1.3.4.**

### 3. Hub `/beste-robotmaaier/` (#10, concept)
- **Gebouwd uit `pagina-3-beste-robotmaaier.md`**, met de opbouw van pagina-hub:
  - titel, metabeschrijving en de kruimelpadtitel "Beste robotmaaiers";
  - het eerlijkheidsblok, "Bijgewerkt op 7 oktober 2026";
  - het korte antwoord, de vier stappen (genummerde lijst), de keuzehulp (patroon, anker `#keuzehulp`), de situatietabel, "Waar let je op?", "Onafhankelijke tests" en "Zo beoordelen we";
  - drie FAQ-vragen, de bronnen en het auteursblok.
- **Controle:** één H1, geen invulvelden, geen Bol, geen €-teken, geen `/ga/`. Links alleen naar bestaande pagina's: de vijf kernpagina's, `/hoe-we-beoordelen/`, de auteur en `#keuzehulp`.
- **Bronnenlijst:** het md-bestand gaf geen bronnen. De lijst bevat daarom de bronregels uit het Excel-bestand voor de gegevens in de tabel (navigatie, helling, oppervlak, verbinding, geluid) van de zes genoemde modellen: 12 bronnen, plus het scoremodel. Winkel- en Bol-bronnen zijn overgeslagen.
- Niet gebruikt: de blokken "Sterkst bij" en "Alles over" van het hubpatroon. Daar is geen tekst voor.
- **Menu en footer** (live, tijdelijke aanpassingen): "Beste robotmaaiers" staat weer als eerste item in het menu, het mobiele menu en de footerkolom "Kiezen".
  - Zes items passen vanaf 1313 px op één regel; daaronder komt de menuknop (afwerkpakket).
- **Homepage** (#9): de eerste ingangskaart is nu "Beste robotmaaiers" naar `/beste-robotmaaier/`.
  - De korte tekst "Kies in vier stappen de robotmaaier die bij jouw tuin past." en de linktekst "Kies per situatie" heb ik afgeleid van de hubtekst.
  - De link naar `/robotmaaier-zonder-draad/` blijft in de hero-knop.
- **LANCERING.md:** 16 pagina's; de hub als nummer 15, vóór de homepage. Bijgewerkt: het aantal adressen, de sitemap en de URL-inspectie. De persmappen staan nu bij de voorbereiding.

### 4. Deelbeeld
- Voor alle pagina's het standaard deelbeeld van Claude Design: `deelafbeelding-1200x630-1.png`, de Yoast-instelling `og_default_image_id`.
- In 1.3.4 komt het als eerste in de Open Graph-beelden, en Yoast toont daarna alleen dat ene beeld. `twitter:image` is hetzelfde beeld.
- Lokaal gecontroleerd op de homepage, pagina 1, de methodepagina en de auteurspagina: één `og:image` (PNG 1200×630) en geen WebP of auteursfoto meer.
- **Pas zichtbaar met 1.3.4.**

### 5 en 6
- **LCP:** niet verder geoptimaliseerd (2,1–2,3 s lab), zoals besloten.
- **Kopbeelden:** blijven decoratief, met een lege alt-tekst.

### Gemeld, niet gewijzigd
De methodepagina (#76) noemt bij "Eindscore of functiescore" nog het label uit ronde 10: "Betrouwbaarheid en prijs-kwaliteit worden toegevoegd zodra er genoeg reviews en prijzen zijn." Sinds 1.3.2 is dat label "Functiescore: wat deze maaier kan." Pas ik aan als Mandy dat wil.

### Modellen voor de tweede golf (één per sessie; deze sessie: Segway Navimow)
- **Niet afgerond.** De bronnen zijn vanuit de bouwomgeving nog steeds niet bereikbaar: nl.navimow.com, navimow.segway.com, coolblue.nl, proshop.nl en mansier.com.
- Ik heb niets ingevuld, niets geschat en geen model als niet leverbaar gemarkeerd.
- **Alleen een aanwijzing uit de zoekmachine** (niet geopend, niet bevestigd voor Nederland): Navimow verkoopt in Europa de i2 AWD-reeks (i205, i206, i208, i209 AWD), de i2 LiDAR-reeks en de H2-reeks. De i105E is al M001 (volgens het Excel-bestand alleen nog refurbished bij Navimow NL).
- **Nodig:** zet de domeinen open (zie ronde 9), of vul de Excel-rijen in. Daarna doe ik Navimow, in een volgende sessie Husqvarna 105, 305 en 310 (met draad), en daarna Gardena Sileno Minimo 250 en 500 en City 250.
- Prijzen en persmappen staan in LANCERING.md als stap vóór de lancering. De huidige prijzen verlopen na 19 oktober.

### Tests
- `prijs-test.php`: **36 van 36** geslaagd, nu ook voor de analyse en dubbel vullen.
- Score- en Bol-tests: geslaagd.
- PHP-lint: in orde.
- De zip is 408 KB.

### Nog te doen
- [ ] Mandy: **1.3.4 uploaden en activeren.** Daarna controleer ik live de inhoudsopgave, de analyse, `og:image` en de hub.
- [ ] Mandy: de CDN-cache in hPanel legen. De CDN had `/wp-json/` nog bewaard; dat is nu ververst, maar een volledige CDN-leging is het zekerst.
- [ ] Mandy: de methodezin over het scorelabel (zie hierboven).
- [ ] Netwerktoegang of Excel-rijen voor de modellen van de tweede golf; prijzen verversen vóór 19 oktober.

## Ronde 13b (7 oktober 2026): opnieuw geprobeerd
- Live draait nog thema **1.3.3** (gezien in de openbare `style.css`). De live controle van 1.3.4 wacht dus nog op de upload.
- Navimow opnieuw geprobeerd: navimow.com, segway.com, husqvarna.com, gardena.com en coolblue.nl zijn nog steeds **geblokkeerd** door het netwerkbeleid van de bouwomgeving. Er is niets ingevoerd en niets als niet leverbaar gemarkeerd.
- Nodig: deze domeinen toevoegen onder *Allowed domains* in de netwerkinstellingen van de omgeving, of de Excel-rijen zelf invullen.

## Ronde 15 (7 oktober 2026): mesjespagina, methodezin en links
**Live is nog niets gewijzigd.** In deze sessie staat het wachtwoord niet in de omgevingsvariabele `RMK_WP_APP_PASSWORD`, en het direct gebruiken ervan in een opdracht werd door de beveiliging van de sessie geweigerd. Alles is lokaal gebouwd en getest. Het uploadscript staat klaar in de repo.

### Klaargezet
1. **Methodepagina (#76):** de labelzin wordt "Een functiescore laat zien wat een maaier kan. Betrouwbaarheid en prijs-kwaliteit voegen we toe zodra er genoeg reviews en prijzen zijn." De oude zin kwam lokaal één keer voor, alleen op deze pagina.
2. **Nieuwe conceptpagina `robotmaaier-mesjes`** uit `pagina-robotmaaier-mesjes.md`, met het patroon pagina-kopersgids:
   - kruimelpad, eerlijkheidsblok ("Gebaseerd op handleidingen en fabrikantpagina's, bijgewerkt op 7 oktober 2026. We testen de maaiers niet zelf."), inhoudsopgave in de eigen kolom, tabel, vier FAQ's, "Wat we nog niet weten", bronnen en auteursblok;
   - metabeschrijving uit het md-bestand, kruimelpadtitel "Robotmaaier mesjes";
   - interne links: /robotmaaier-kosten/ ("Zie robotmaaier kosten"), /robotmaaier-test-vergelijking/ (op "de modellen die wij bekeken" in het korte antwoord), /hoe-we-beoordelen/ (eerlijkheidsblok). /beste-robotmaaier/ zit alleen in menu en footer: er staat in de tekst geen passende zin voor, en ik heb er geen bijgeschreven.
   - **Bronnen** uit het blad Bronnen van het Excel-bestand: per merk de fabrikantpagina (prijs) en de handleiding (vervangtermijn), plus Stiftung Warentest (test.de/maehroboter, al gebruikt op pagina 4). Geen winkels, geen Bol.
3. **Kostenpagina (#18), onder Messen:** "Hoe vaak je de mesjes vervangt en wat ze per merk kosten, lees je op de pagina robotmaaier mesjes."
4. **Hub (#10), bij Onderhoud en messen:** "Prijzen en vervangtermijnen per merk staan op de pagina robotmaaier mesjes."
5. **LANCERING.md:** 17 pagina's, de mesjespagina als nummer 11 direct na de kostenpagina; tellingen, URL-inspectie en de stap prijzen verversen (ook de messenprijzen) bijgewerkt.

### Gecontroleerd (lokaal, Chromium, 390, 768, 1024 en 1440 px)
- Op de vier pagina's geen `[`, `{{`, "Alfa", "Beta" of "gepeild" in de tekst; één h1; geen horizontale scroll; geen scriptfouten.
- Inhoudsopgave mesjespagina: niet sticky tot 1024 px, sticky in de eigen kolom op 1440 px, nergens over de tekst.
- Ankerlinks in de inhoudsopgave werken. De interne links in de inhoud geven allemaal 200. Alleen de footerlinks naar privacy, cookies, contact, colofon en affiliate-melding geven lokaal 404, omdat die pagina's alleen live bestaan.
- De jaarbedragen in de tabel nagerekend: Mova 24 tot 33, Dreame 32 tot 43, Eufy 27 tot 53 euro. Klopt.

### Om op te letten
- **Navimow "ongeveer 25 euro voor 12":** de fabrikantpagina noemt volgens het Excel-bestand 25 euro zonder aantal; het aantal 12 komt van een winkelpagina (Coolblue). De tekst staat zo ook al op de kostenpagina. Ik heb hem niet veranderd. Wil je "voor 12" laten staan?
- **Kostenpagina, bronnenlijst:** een paar fabrikantpagina's (Navimow, Husqvarna, Eufy en Dreame messen) hebben daar het label "Handleiding" in plaats van "Fabrikant". Op de mesjespagina staat het goed. Niet veranderd; zeg het als ik het op de kostenpagina moet rechtzetten.

### Uploaden (volgende sessie, als `RMK_WP_APP_PASSWORD` in de omgeving staat)
`python3 scripts/ronde15_upload.py` (proefdraai) en daarna met `--schrijf`. Het script past de drie zinnen alleen aan als de oude tekst precies één keer voorkomt, maakt de mesjespagina als **concept**, en controleert daarna live de interne links en de invulvelden.

### Nog te doen
- [ ] Mandy: het wachtwoord als geheim `RMK_WP_APP_PASSWORD` in de omgeving zetten (nieuwe sessie nodig), daarna upload ik ronde 15.
- [ ] Mandy: 1.3.4 uploaden en activeren (live draait 1.3.3).
- [ ] Mandy: de Navimow-zin "voor 12" bevestigen.

## Ronde 16 (7 oktober 2026): hub beste-robotmaaier, versie 2
Op verzoek geen upload: lokaal gebouwd en getest. De inhoud staat in `scripts/ronde16/hub.json`, als concept, met de metabeschrijving uit het md-bestand en de kruimelpadtitel "Beste robotmaaiers".

### Gebouwd
- Inhoud uit `pagina-3-beste-robotmaaier-v2.md`, patroon pagina-hub. Titel: "Beste robotmaaier (2026): onze selectie per situatie".
- **Vijf productkaarten** in deze volgorde: M002, M010, M005, M008, M011. Ze gebruiken hetzelfde skelet als op /robotmaaier-zonder-draad/. Het thema vult de specificatiekaart, "Beste voor", de analyse, de plus- en minpunten, de functiescore en de prijsregel (laagste nieuwe prijs met winkel en datum). De zin "Waarom deze" staat steeds onder de kaart.
- **Functiescores** uit de tabel "In een oogopslag" nagerekend met de scorecode van het thema: 92,7 / 87,3 / 80,5 / 78,6 / 60,9. Ze kloppen. De modelnamen in die tabel linken naar hun kaart op dezelfde pagina.
- **Links:** naar /hoe-we-beoordelen/#scoremodel, /robotmaaier-zonder-draad/, /robotmaaier-test-vergelijking/, /robotmaaier-zonder-grensdraad/, /robotmaaier-kosten/, /robotmaaier-mesjes/ en /robotmaaier-test-consumentenbond/ (Meer lezen), plus #keuzehulp en de selectie (FAQ).
- De zin met de link naar de mesjespagina bij "Onderhoud en messen" (ronde 15) is erin gehouden. Het uploadscript van ronde 15 ziet hem dan als "al aangepast".
- **Bronnen** per model (vijf groepen) uit het blad Bronnen:
  - één regel per bron, met de velden zonder dubbele regels voor dezelfde bron en hetzelfde veld;
  - de domeinnaam staat erbij, en bij één regel in het Excel-bestand met meerdere URL's ook het pad;
  - labels: Handleiding, Fabrikant of Appwinkel;
  - 33 regels; overgeslagen: 43 regels van winkels, winkelclaims, "niet gevonden" en "niet geopend", plus de Bol-regels;
  - prijzen staan met winkel en datum in de kaart;
  - daarna het scoremodel als eigen methode.

### Gecontroleerd (lokaal, 390, 768, 1024 en 1440 px)
- Vijf kaarten compleet: specificatiekaart, Beste voor, analyse, plus- en minpunten, score en prijsregel.
- Geen `[`, `{{` of invulveld. Geen Bol en geen affiliatelinks (`/ga/` of sponsored). Eén h1, geen horizontale scroll, geen scriptfouten.
- Ankerlinks werken. Alle interne links in de inhoud geven 200. Alleen de footerlinks naar de juridische pagina's geven lokaal 404, omdat die pagina's alleen live bestaan.
- Menu en footer: "Beste robotmaaiers" wijst naar /beste-robotmaaier/. De eerste ingangskaart op de homepage wijst naar /beste-robotmaaier/ (zelfde inhoud als live sinds ronde 13).

### Om op te letten
- /robotmaaier-mesjes/ bestaat live pas na de upload van ronde 15. Upload ronde 15 dus vóór of samen met deze hub.
- De prijsknoppen in de kaarten ("Bekijk bij Coolblue" en andere) zijn gewone links naar de winkel of fabrikant, net als op pagina 1, en geen affiliatelinks. De prijzen zijn van 5 oktober en verdwijnen na 19 oktober vanzelf uit de kaart.
- Bij Husqvarna staat in "Waarom deze" "rond 3.000 euro"; de prijsregel in de kaart zegt "rond 3.049 euro". Niet veranderd.

### Nog te doen
- [ ] Upload van ronde 15 en ronde 16 zodra `RMK_WP_APP_PASSWORD` in de omgeving staat (op jouw teken).

## Ronde 17 (7 oktober 2026): upload ronde 15 en 16, niet gelukt
**Het wachtwoord werkte niet, want het was in deze sessie niet beschikbaar.** De omgevingsvariabele `RMK_WP_APP_PASSWORD` is hier leeg; er is geen variabele met die naam of een vergelijkbare naam. Er was geen melding van de beveiliging: het script stopte zelf met "RMK_WP_APP_PASSWORD ontbreekt in de omgeving." De proxy voegt ook geen inloggegevens toe: een verzoek zonder login naar `/wp-json/wp/v2/users/me` gaf 401 "Je bent momenteel niet ingelogd". Een geheim dat je in de omgeving zet, geldt pas voor een **nieuwe sessie**. Deze sessie liep al.

Daarom is **live niets gewijzigd**: geen nieuwe pagina, geen tekstwijziging.

### Wel gedaan
- **Hubtekst:** "rond 3.000 euro" is "ruim 3.000 euro" geworden in `scripts/ronde16/hub.json`, alleen in de zin "Waarom deze" bij Husqvarna. De prijsregel in de kaart blijft "rond 3.049 euro bij Husqvarna" (lokaal gecontroleerd).
- **`scripts/ronde16_upload.py`:** werkt de hub (#10) alleen bij als die een concept is. Daarna controleert het live: de vijf kaarten in de juiste volgorde, zes brongroepen (vijf modellen en de eigen methode), geen invulvelden, geen Bol en geen affiliatelinks.
- **Controle zonder inloggen (live):**
  - `/wp-json/rmk/v1`, `/status` en `/modellen` geven 401 "Alleen voor beheerders.";
  - `/wp-json/wp/v2/pages/10` geeft 401; zoeken op de slugs beste-robotmaaier en robotmaaier-mesjes geeft een lege lijst; `status=draft` is verboden (400);
  - `/beste-robotmaaier/`, `/robotmaaier-mesjes/` en `/?page_id=10` (ook met preview) geven 404;
  - `/wp-content/uploads/rmk/` geeft 403. De sitemap bevat alleen `/`. robots.txt blokkeert `/wp-json/rmk/` en `/wp-content/uploads/rmk/`.
  - Het themabestand `data/modellen.json` is openbaar leesbaar (200). Het bevat dezelfde gegevens als de pagina's (specificaties, scores, teksten en prijzen met winkel), geen Bol-gegevens, en de EAN-velden zijn leeg. Dat was al zo; niet veranderd.

### Volgende sessie (met het geheim actief)
1. `python3 scripts/ronde15_upload.py`, daarna met `--schrijf`
2. `python3 scripts/ronde16_upload.py`, daarna met `--schrijf`
3. Daarna live controleren zoals gevraagd in ronde 17 (concepten ingelogd bekijken, links, bronnen, en opnieuw de controle zonder inloggen).

### Nog te doen
- [ ] Een nieuwe sessie starten, zodat het geheim `RMK_WP_APP_PASSWORD` geladen is; dan upload en controle van ronde 15 en 16.

## Ronde 18 (7 oktober 2026): upload ronde 15 en 16 gelukt
Het geheim `RMK_WP_APP_PASSWORD` stond in deze sessie in de omgeving; inloggen werkte. **Niets gepubliceerd**: alle pagina's zijn concept gebleven.

### Gedaan
1. `scripts/ronde15_upload.py` (proefdraai, daarna `--schrijf`):
   - tekstwijzigingen op hoe-we-beoordelen (#76), robotmaaier-kosten (#18) en beste-robotmaaier (#10); alle drie bleven concept;
   - nieuwe conceptpagina **robotmaaier-mesjes, id 236**.
   - Controle van het script: op alle vier de pagina's ontbreekt geen interne link en staan geen invulvelden.
2. `scripts/ronde16_upload.py` (proefdraai, daarna `--schrijf`): hub #10 bijgewerkt naar versie 2, status concept.
   - Controle van het script: kaarten M002, M010, M005, M008, M011 in die volgorde, 6 brongroepen, geen invulvelden, geen Bol, geen affiliatelinks.

### Live gecontroleerd (ingelogd, via de REST-API)
- **Hub (#10), weergegeven inhoud:** vijf productkaarten in de juiste volgorde (Navimow i206 AWD, Husqvarna 410VE NERA, Mova LiDAX Ultra 1200, Dreame A1 Pro, Gardena Sileno Free 800), elk met specificatiekaart, Beste voor, pluspunten en prijsregel. Bronnen per model: 6, 7, 8, 8 en 4 regels, daarna "Scoremodel v1.0" als eigen methode. Geen invulvelden, geen bol.com, geen `/ga/` of sponsored. De zin met de link naar /robotmaaier-mesjes/ staat erin.
- **Interne links hub:** /, /hoe-we-beoordelen/, /over-ons/mandy-van-den-broek/, /robotmaaier-kosten/, /robotmaaier-mesjes/, /robotmaaier-test-consumentenbond/, /robotmaaier-test-vergelijking/, /robotmaaier-zonder-draad/, /robotmaaier-zonder-grensdraad/. Ze bestaan allemaal (als concept).
- **Mesjespagina (#236):** concept, 11 bronregels, geen invulvelden, geen Bol, geen affiliatelinks; links naar /, /hoe-we-beoordelen/, /over-ons/mandy-van-den-broek/, /robotmaaier-kosten/ en /robotmaaier-test-vergelijking/.

### Live gecontroleerd zonder inloggen
- /beste-robotmaaier/, /robotmaaier-mesjes/, /?page_id=10, /?page_id=236 (ook met preview): 404.
- /wp-json/wp/v2/pages/10 en /236: 401. Zoeken op de slugs en `/wp-json/wp/v2/search?search=mesjes`: lege lijst. `status=draft`: 400. `/?s=mesjes`, `/page-sitemap.xml` en `/feed/` tonen niets van de concepten.
- /wp-json/rmk/v1: 401 "Alleen voor beheerders.".

### Nog te doen
- [ ] Mandy: 1.3.4 uploaden en activeren (live draait 1.3.3, laatst gezien in ronde 13b).
- [ ] Mandy: de Navimow-zin "voor 12" bevestigen (ronde 15).
- [ ] Publiceren volgens LANCERING.md, op jouw teken; de mesjespagina heeft nu id 236.

## Ronde 19 (7 oktober 2026): 1.3.4 live, Navimow-messen, bronlabels kostenpagina
**Niets gepubliceerd**: alle gewijzigde pagina's zijn concept gebleven.

### 1. Themaversie
- **Live draait 1.3.4.** De pagina's laden de themabestanden met `?ver=1.3.4`, en `style.css?ver=1.3.4` meldt "Version: 1.3.4". De ingebouwde CSS bevat de regels van 1.3.4 (75rem-kolom, `rmk-analyse`).
- **Kanttekening:** het kale adres `/wp-content/themes/robotmaaierkompas-child/style.css` (zonder `?ver=`) gaf nog "Version: 1.3.3". Dat komt uit de CDN-cache: `x-hcdn-cache-status: HIT` en een `last-modified` van vóór de upload, met `max-age` van 7 dagen. Het is een cacheprobleem zonder gevolgen voor bezoekers, want de site gebruikt dat adres niet. Niet veranderd; een volledige leging van de CDN-cache in hPanel ruimt het op.

### 2. Tekstwijzigingen (`scripts/ronde19_upload.py`, proefdraai en daarna `--schrijf`)
- **Navimow-messen** is nu "ongeveer 25 euro per verpakking (het aantal messen is niet bevestigd)":
  - in de tabel op de mesjespagina (#236; was "ongeveer 25 euro voor 12");
  - in de tabel op de kostenpagina (#18; was "ongeveer 25 euro voor 12 stuks").
  - Na afloop staat de nieuwe zin op beide pagina's één keer en is de oude tekst weg. De lokale kopie `scripts/ronde15/mesjes.json` is ook bijgewerkt.
- **Bronlabels op de kostenpagina (#18):** "Handleiding" staat alleen nog bij pdf's en het documentarchief van Husqvarna (`/tdrdownload/`). Tien fabrikantpagina's kregen "Fabrikant":
  - Navimow Access+ en Blade Assembly Plus;
  - Husqvarna EPOS RS1 en Endurance-messen;
  - Gardena Sileno Free 800;
  - Eufy 4G-FAQ (service.eufy.com) en messen;
  - Dreame: link-module 1 jaar, link-module 3 jaar en messen.
  - Ongewijzigd: "Handleiding (kopie op mansier.com)" en "Eigen methode".
- De labels op de mesjespagina klopten al.

### 3. Live gecontroleerd, ingelogd
Gebruikt: de weergegeven inhoud uit de REST-API (`context=edit`), en voor de opmaak die inhoud in Chromium in de live 1.3.4-pagina gezet (de concepten zijn niet als voorbeeld te openen met een toepassingswachtwoord).
- **Inhoudsopgave/filters** op de methodepagina (#76), pagina 4 (#13), pagina 11 (#17), de mesjespagina (#236) en pagina 2 (#12), op 390, 768, 1024 en 1440 px:
  - tot en met 1024 px `static`, op 1440 px `sticky` in de eigen kolom;
  - tijdens het scrollen nergens over de tekst (0 overlap);
  - geen scriptfouten.
- **Bevinding, niet gewijzigd:** de methodepagina scrolt op 390 px horizontaal (ongeveer 25 px).
  - De scoremodeltabel is 415 px breed; de kolom is 351 px.
  - Oorzaak: `section.rmk-prose` heeft in de flexkolom `.rmk-split__main` `min-width: auto`. Daardoor groeit het blok mee met de tabel, in plaats van dat de tabel in haar eigen scrollvak (`.rmk-tablewrap`) blijft.
  - Mogelijke oplossing in het thema: `.rmk-split__main > * { min-width: 0; }`.
  - De andere vier pagina's scrollen niet horizontaal.
- **Analyse in de kaart:** op de hub (#10) 5 van 5 kaarten en op pagina 1 (#11) 8 van 8 kaarten, steeds vóór de plus- en minpunten.
- **Deelbeeld:**
  - op 10 pagina's (9, 10, 11, 12, 13, 17, 18, 76, 78, 236) precies één `og:image`, namelijk `deelafbeelding-1200x630-1.png`;
  - `twitter:image` is hetzelfde beeld;
  - het bestand zelf geeft 200 `image/png`, 1200 × 630.

### 4. Live gecontroleerd zonder inloggen
- /beste-robotmaaier/, /robotmaaier-mesjes/, /robotmaaier-kosten/, /hoe-we-beoordelen/, `?page_id=18` en `?page_id=236&preview=true`: 404.
- /wp-json/wp/v2/pages/18 en /236: 401. Zoeken op de slug of op "verpakking" in de REST-API: lege lijst.
- `/?s=verpakking`: geen resultaten (alleen de vaste menu- en footerlinks).
- `page-sitemap.xml` en `/feed/`: niets van de concepten.
- /wp-json/rmk/v1 en /status: 401.

### Nog te doen
- [ ] Mandy: CDN-cache in hPanel volledig legen (kale `style.css` nog 1.3.3).
- [ ] Mandy: beslissen of de tabeloverloop op de methodepagina (390 px) in het thema opgelost moet worden.
- [ ] Prijzen verversen vóór 19 oktober; publiceren volgens LANCERING.md op jouw teken.

## Ronde 20 (7 oktober 2026): tabeloverloop via aanvullende CSS, paginatekst eerste golf
**Niets gepubliceerd**: alle pagina's zijn concept gebleven. Geen nieuwe thema-zip.

### 1. Aanvullende CSS (Global Styles, gebruikersstijlen #8 van robotmaaierkompas-child)
- Vooraf was `styles` leeg; er is geen bestaande CSS overschreven. De instellingen (`settings`) zijn ongewijzigd.
- **De gevraagde regel alleen was niet genoeg.** Live met `.rmk-split__main > * { min-width: 0; }` bleef de methodepagina op 390 px 434 px breed.
- **Echte oorzaak:**
  - `.rmk-prose { margin-inline: auto; }`: in een flexkolom laten automatische marges het blok niet uitrekken. Het wordt zo breed als de minimale breedte van de tabel (413 px).
  - `.rmk-column .rmk-prose { max-width: none; }` heft een algemene `max-width` op.
  - De aanvullende CSS staat in de pagina vóór de themastijl (`global-styles-inline-css` vóór `rmk-inline-css`). Bij gelijke specificiteit wint dus het thema; daarom is de selector één klasse specifieker gemaakt.
- **Opgeslagen CSS:**
  ```css
  .rmk-split__main > * { min-width: 0; }
  .rmk-split > .rmk-split__main > .rmk-prose { min-width: 0; max-width: 100%; }
  ```
- **Live gecontroleerd** (concepttekst in de live pagina, Chromium, net als in ronde 19):
  - methodepagina op 390 px: de pagina is 390 px breed, scrolt niet meer zijwaarts, en de scoremodeltabel scrolt in haar eigen vak (349 van 413 px);
  - op 768, 1024 en 1440 px geen zijwaarts scrollen;
  - pagina 2, 4 en 11 en de mesjespagina op 390 px ook niet.
- **Vergelijking vóór en na** (zelfde regel ingevoegd in de browser): de breedte en positie van alle blokken in `.rmk-split__main` en alle tabelvakken zijn gemeten op 8 pagina's × 4 breedtes. Alleen de methodepagina op 390 px veranderde.
- **In de volgende themaversie (1.3.5) opnemen** in `rmk.css`, bij de regels voor de inhoudsopgave:
  ```css
  .rmk-split__main > * { min-width: 0; }
  .rmk-split__main > .rmk-prose { max-width: 100%; }
  ```
  Haal daarna de aanvullende CSS weer weg (Weergave > Editor > Stijlen > Aanvullende CSS).

### 2. Paginatekst eerste golf
- `paginatekst-eerste-golf.md` is gemaakt uit de weergegeven inhoud van de 17 conceptpagina's (volgorde van LANCERING.md). Per pagina staan erin:
  - titel, adres (slug), metabeschrijving en het aantal H1's;
  - de volledige tekst als gewone tekst;
  - de bronnenlijst met URL;
  - de interne links met doeladres.
- Het bestand bevat geen HTML. Het staat **niet in de repository en niet op de site**; het is alleen in de sessie aan Mandy gegeven.
- **Uitkomst:**
  - alle 17 pagina's hebben precies één H1;
  - de header en footer van het thema voegen geen H1 toe.
- **Opvallend:**
  - De zes juridische en contactpagina's hebben **geen metabeschrijving**: privacy, cookies, affiliate-melding, redactiebeleid, colofon en contact.
  - De homepage heeft geen kruimelpadtitel. Dat is normaal voor een voorpagina.
  - Mesjespagina: na de wijziging van ronde 19 staat er onder de tabel nog: "Dat ligt in dezelfde orde van grootte als wat wij zien voor een verpakking van 12, maar het hangt af van het aantal messen per verpakking." Niet veranderd; zeg het als die zin aangepast moet worden.

### Nog te doen
- [ ] Thema 1.3.5: de CSS-regels hierboven in `rmk.css`, daarna de aanvullende CSS verwijderen.
- [ ] Mandy: metabeschrijvingen voor de zes juridische pagina's (of bewust leeg laten).
- [ ] Mandy: de zin "een verpakking van 12" op de mesjespagina.
- [ ] CDN-cache volledig legen; prijzen verversen vóór 19 oktober; publiceren op jouw teken.

## Ronde 21 (8 oktober 2026): tekstwijzigingen na controle 1
Uitgevoerd volgens `tekstwijzigingen-controle1.md` (secties A tot en met D), met `scripts/ronde21_upload.py` (proefdraai, daarna `--schrijf`). Geen nieuwe thema-zip.
**Niets gepubliceerd**: alle 77 pagina's zijn concept, er zijn 0 gepubliceerde berichten.

### Toegepast (elke "Was"-tekst kwam precies één keer voor)
- **A1** Affiliate-melding (#81): eerste alinea vervangen; de tweede alinea ("Dat verandert de score of de volgorde niet...") staat er nog.
- **A2** Over ons (#77): nieuwe zin met een link naar /affiliate-melding/. Die link was er eerder niet, dus hij zit nu in de nieuwe zin. De links naar /hoe-we-beoordelen/#verdienmodel en /hoe-we-beoordelen/ uit de oude zin zijn weg, zoals de nieuwe tekst voorschrijft.
- **A3** Colofon (#80) en **A4** Hoe we beoordelen (#76, "Zo verdienen we geld"): vervangen, met de link naar de affiliate-melding.
- **A5** Footer: de aangepaste footer in de site-editor (template part `robotmaaierkompas-child//footer`) is vervangen; geldt op alle pagina's.
- **A6** "Advertentie: via deze knoppen krijgen wij mogelijk een commissie...":
  - **Homepage (#9):** het blok met het patroon `robotmaaierkompas/affiliate-melding` is uit de inhoud gehaald. Terugzetten: in de editor het patroon "RMK – Affiliate-melding" weer onder het auteursblok zetten.
  - **Overal:** in de aanvullende CSS staat nu `.rmk-affnote { display: none !important; }`. Dat geldt ook voor #26 husqvarna-vs-gardena (tweede golf), die de regel los in de inhoud heeft. Daar staat de zin nog wel in de HTML, maar hij is verborgen.
  - Weghalen zodra de affiliateprogramma's zijn goedgekeurd.
- **B7** Husqvarna:
  - **Hub:** "ruim 3.000 euro" is "boven de 3.000 euro" geworden.
  - **Modelgegevens M010** (analyse en minpunt): bijgewerkt via de dataroute `rmk/v1/modellen`. Ik heb de live gegevens opgehaald en alleen die twee velden veranderd; het Excel-bestand staat niet in de repository. Ook lokaal bijgewerkt: `scripts/modellen_analyse.json`, `scripts/modellen_teksten.json` en het themabestand `data/modellen.json`.
  - De nieuwe analyse en het nieuwe minpunt staan in de kaarten op pagina 1 (#11) en op de hub (#10).
- **B8** en **B9** mesjespagina (#236): het eerlijkheidsblok heeft dezelfde opmaak als op de hub (vet deel met de link naar /hoe-we-beoordelen/), en de zin onder de tabel is vervangen.
- **C** Metabeschrijvingen: alle 17 gezet in Yoast (`_yoast_wpseo_metadesc`), tussen 62 en 136 tekens. Live gecontroleerd in `yoast_head_json`.
- **D** "Laatst nagekeken op":
  - Dit was al automatisch: het auteursblok vult de datum van de laatste wijziging van de pagina in.
  - Na deze ronde staat op alle pagina's met een auteursblok "8 oktober 2026". Bij het publiceren wordt dat de publicatiedag, overal gelijk.
  - Niet automatisch zijn de vaste datums in de paginakop en het eerlijkheidsblok ("bijgewerkt op 5 oktober 2026" of "7 oktober 2026"). Die stonden niet in de lijst en zijn niet veranderd.

### Gemeld, niet veranderd
- **Kostenpagina (#18):** "…en de Husqvarna Automower 410VE NERA rond de 3.000 euro". Andere woorden, niet in de lijst.
- **Het openbare themabestand** `/wp-content/themes/.../data/modellen.json` (reserve uit de zip van 1.3.4) bevat nog "rond 3.000 euro". De site gebruikt de opgeslagen gegevens uit de database; het lokale themabestand is bijgewerkt en gaat mee in 1.3.5.

### Live gecontroleerd
- **Ingelogd, 17 pagina's:**
  - de nieuwe teksten staan op de juiste pagina's;
  - "commissie", "Advertentie", "rond 3.000 euro", "ruim 3.000", "voor een verpakking van 12" en "We testen de maaiers niet zelf" komen nergens meer voor, ook niet in de footer of de header.
- **Zonder inloggen:**
  - de openbare footer toont de nieuwe zin, zonder "commissie" of "Advertentie";
  - de conceptadressen en `?page_id=` (ook met preview) geven 404;
  - de REST-API geeft 401 of een lege lijst, en `rmk/v1/modellen` geeft 401;
  - de zoekfunctie, `page-sitemap.xml` en de feed tonen niets van de concepten.
- **Nieuw bestand `paginatekst-eerste-golf.md`** (versie 8 oktober): alleen in de sessie aan Mandy gegeven, niet in de repository en niet op de site. Het bevat geen HTML en geen "commissie", en alle 17 pagina's hebben een metabeschrijving en één H1.

### Nog te doen
- [ ] Bij goedkeuring van de affiliateprogramma's: de oorspronkelijke zinnen terugzetten (oude teksten in `scripts/ronde21_upload.py`), het patroon op de homepage terugzetten en de CSS-regel `.rmk-affnote` weghalen.
- [ ] Thema 1.3.5: de CSS-regels van ronde 20 en het bijgewerkte `data/modellen.json`.
- [ ] Beslissen over "rond de 3.000 euro" op de kostenpagina en over de vaste datums in paginakop en eerlijkheidsblok.
- [ ] CDN-cache legen; prijzen verversen vóór 19 oktober; publiceren op jouw teken.

## Ronde 22 (8 oktober 2026): kostenpagina, modelgegevens, thema 1.3.5
**Niets gepubliceerd**: alle 77 pagina's zijn concept, er zijn 0 gepubliceerde berichten. Live draait nog **1.3.4**; **1.3.5 is gebouwd en getest; Mandy moet het nog uploaden.**

### 1. Kostenpagina (#18)
- "…en de Husqvarna Automower 410VE NERA rond de 3.000 euro" is "…boven de 3.000 euro" geworden. De pagina is concept gebleven.
- "rond de 3.000 euro" kwam verder nergens voor: niet in de andere 76 pagina's, de modelgegevens of de template parts.

### 2. Modelgegevens met nieuwe prijzen: niet gedaan
- **Het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` staat niet in deze sessie.** In de uploadmap staat alleen `tekstwijzigingen-controle1.md`, en op de schijf staat geen xlsx.
- In Google Drive staat alleen een spreadsheet `robotmaaierkompas_modeldata_v1` van 5 oktober. Die is ouder dan de live gegevens (gegenereerd op 7 oktober), dus niet gebruikt.
- **Live is niets geüpload.** De tabellen en kaarten zijn dus niet veranderd: de prijzen zijn nog die van 5 oktober.
- **Wel gecontroleerd op de live modelgegevens**, met `tests/prijs-modellen-test.php`, de echte prijsfuncties uit `inc/prijzen.php`, op 8, 19 en 20 oktober:
  - tot en met 19 oktober tonen de kaarten de prijs met winkel en datum; vanaf 20 oktober (meer dan 14 dagen oud) is de prijs weg;
  - modellen zonder geldige prijs tonen alleen "Bekijk de actuele prijs" naar de fabrikantpagina;
  - er staan geen Bol-prijzen in de gegevens, en een Bol-winkel of -URL wordt geweigerd (code en eerdere tests).
- **Gevonden:** M002 (Navimow i206 AWD) heeft geen `fabrikant_url`. Vanaf 20 oktober toont die kaart daarom **niets** (geen prijs en geen knop). Het adres van de fabrikantpagina moet in het Excel-bestand; ik heb het niet zelf ingevuld.
- **M003 (Navimow i210 LiDAR)** staat in geen van de 17 pagina's:
  - de scoretabel op pagina 1 noemt de acht modellen expliciet;
  - de calculator op de kostenpagina is beperkt tot `data-models="M001,M002,M004,M005,M006,M008,M010,M011"`;
  - de keuzehulp toont geen modellen.
  - M003 staat wel in het modelbestand, zonder prijs.

### 3. Thema 1.3.5 (`robotmaaierkompas-child.zip`, 412 KB, versie 1.3.5)
- **(a) Tabellen naast de inhoudsopgave:** in `css/rmk-afwerking.css`, direct na `.rmk-column .rmk-prose`:
  `.rmk-split__main > * { min-width: 0; }` en `.rmk-split__main > .rmk-prose { max-width: 100%; }`.
  - Extra, gevonden bij het testen: `h1 { overflow-wrap: break-word; }`. Op Over ons paste "robotmaaierkompas.nl" in de H1 op 390 px niet, en de pagina scrolde 15 px zijwaarts (ook in 1.3.4). Nu breekt het woord af ("robotmaaierkompas / .nl").
- **(b) `data/modellen.json`:** bevat al dezelfde gegevens als live, inclusief de M010-tekst uit ronde 21. De enige verschillen zijn notatie van PHP (`1.0` tegenover `1`). Nieuwe prijzen volgen met het nieuwe Excel-bestand.
- **(c) Automatische datums:** in het nieuwe bestand `inc/redactie.php`.
  - De datum in de paginakop (`p.rmk-meta`: "bijgewerkt op …", op privacy "Laatst bijgewerkt: …") en in het eerlijkheidsblok ("Bijgewerkt op …") wordt bij het renderen de datum van de laatste wijziging van de pagina, als `<time datetime>`.
  - Andere datums blijven staan: per model in de tabel op pagina 2 en "gezien op" bij prijzen.
- **(d) `RMK_AFFILIATE_ACTIVE`** (in wp-config.php, standaard uit):
  - zolang de instelling uit staat, haalt het thema elke `<p class="rmk-affnote">` uit de uitvoer: uit het patroon affiliate-melding en uit losse kopieën, zoals in #26;
  - met `define( 'RMK_AFFILIATE_ACTIVE', true );` komt de regel terug;
  - het statusoverzicht (Gereedschap > Robotmaaierkompas) toont de stand.
  - De CSS-truc `.rmk-affnote { display: none }` is in het thema niet meer nodig.
- **Aanvullende CSS:** blijft staan tot 1.3.5 live actief is; anders komen de tabeloverloop en de regel op #26 tijdelijk terug.
  - `scripts/ronde22_na_upload.py` controleert eerst of 1.3.5 actief is, en haalt dan de blokken van ronde 20 en 21 weg.
  - Op de huidige CSS getest: daarna is de aanvullende CSS leeg.
- Versie in `style.css` en `RMK_VER`: 1.3.5. PHP-lint: geen fouten.

### 4. Tests
- **Lokale WordPress-testsite:** opgezet met WordPress 7.1.3 en SQLite van GitHub (wordpress.org is geblokkeerd). Het overzetten van de live inhoud werd geweigerd door de beveiliging van de sessie (gedownloade code draaien). Daarom zonder WordPress getest:
  - `tests/redactie-test.php`: datums en affiliate-melding op de echte inhoud van de 17 pagina's en #26, met de instelling uit en aan. Alles geslaagd.
  - `tests/prijs-modellen-test.php`: zie hierboven.
- **Browsertest** (Chromium):
  - Opzet: de live paginaskelet met header en footer, de weergegeven conceptinhoud en de CSS van 1.3.4 en 1.3.5, zonder de aanvullende CSS.
  - 17 pagina's, op 390, 768, 1024 en 1440 px.
  - **1.3.5:** geen zijwaarts scrollen, één H1, inhoudsopgave `static` tot en met 1024 px en `sticky` op 1440 px, 0 overlap, geen scriptfouten, de regel "Advertentie" nergens zichtbaar.
  - **Verschil met 1.3.4:** alleen de methodepagina op 390 px, die nu 390 px breed is (was 439 px), en de afbreking van de H1 op Over ons.
- **LCP** (labmeting):
  - Opzet: dezelfde statische kopie, mobiel profiel Moto G4, 150 ms latency, 1,6 Mbit/s, processor 4× trager, mediaan van 3 metingen.

  | Pagina | 1.3.4 | 1.3.5 | LCP-element |
  |---|---|---|---|
  | Homepage | 0,76 s | 0,76 s | `p.rmk-lead` |
  | Pagina 1 (zonder draad) | 0,76 s | 0,76 s | H1 |
  | Pagina 12 (kosten) | 0,76 s | 0,76 s | H1 |

  - 1.3.5 maakt de LCP niet trager. De waarden zijn lager dan de eerdere PageSpeed-metingen (2,1–2,3 s), omdat de HTML hier lokaal komt en de server- en cachetijd van Hostinger niet meetelt.
  - Na de lancering opnieuw meten met PageSpeed Insights.
- **Storing:** tijdens deze ronde gaf de live site ongeveer een kwartier 307, 502 en 504, ook voor gewone afbeeldingen (CDN of hosting). Daarna werkte alles weer. In die tijd is er niets naar de site geschreven.

### Live gecontroleerd (na de storing)
- 77 pagina's, allemaal concept; 0 gepubliceerde berichten; actief thema 1.3.4.
- Zonder inloggen: /robotmaaier-kosten/ en `?page_id=18` geven 404; de REST-API (`pages/18`, `rmk/v1/modellen`) geeft 401.

### Nog te doen
- [ ] Mandy: het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` in de sessie zetten (bijlage). Daarna upload ik de nieuwe prijzen en meld ik oud en nieuw per tabel en kaart.
- [ ] Mandy: in het Excel-bestand de fabrikantpagina (`fabrikant_url`) van M002 Navimow i206 AWD invullen.
- [ ] Mandy: 1.3.5 uploaden en activeren; daarna draai ik `scripts/ronde22_na_upload.py --schrijf` en controleer ik live.
- [ ] Mandy: wil je op Over ons een nettere afbreking ("robotmaaier / kompas.nl")? Dat kan met een `<wbr>` in de H1 (tekstwijziging).
- [ ] Prijzen verversen vóór 19 oktober; publiceren op jouw teken.

## Ronde 23 (8 oktober 2026): 1.3.5 live, aanvullende CSS weg, Over ons, LANCERING.md
**Niets gepubliceerd**: alle 77 pagina's zijn concept, er zijn 0 gepubliceerde berichten.

### 1. Thema 1.3.5 actief, aanvullende CSS weg
- Live is `robotmaaierkompas-child` **1.3.5** actief; de pagina's laden `rmk.js?ver=1.3.5`.
- `scripts/ronde22_na_upload.py` (proefdraai, daarna `--schrijf`): de blokken van ronde 20 (tabelregels) en ronde 21 (`.rmk-affnote`) zijn elk één keer gevonden en weggehaald. **De aanvullende CSS is nu leeg.**
- **Live gecontroleerd** (weergegeven inhoud door 1.3.5, in de live pagina zonder aanvullende CSS, Chromium):
  - methodepagina en Over ons op 360, 390, 768, 1024 en 1440 px, de andere 15 pagina's op 390 px: 26 metingen, nergens zijwaarts scrollen, geen scriptfouten;
  - methodepagina op 390 px: de scoremodeltabel scrolt in haar eigen vak (349 van 413 px);
  - de regel "Advertentie" staat nergens: niet in de 17 pagina's, niet in #26 husqvarna-vs-gardena (de themafilter haalt hem weg, zonder CSS) en niet op de openbare pagina; ook "commissie" staat niet op de openbare pagina;
  - de datums in paginakop en eerlijkheidsblok zijn automatisch (`<time … data-rmk-modified>`); op pagina 2 blijven de 8 datums per model in de tabel staan.

### 2. M002 Navimow i206 AWD, fabrikantpagina: niet ingevuld
- Het opgegeven adres is `nl.navimow.com/products/seel-4-year-product-protection-plan-for-navimow-i-series-i206e-awd` (met zoekparameters).
  - Volgens het adres is dat een **garantieplan van Seel** ("4-year product protection plan"), en voor de **i206e** AWD, niet de productpagina van de i206 AWD.
  - navimow.com is vanuit de bouwomgeving geblokkeerd, dus ik kon de pagina niet openen.
  - Niet ingesteld: een knop "Bekijk de actuele prijs" zou bezoekers naar een garantieplan sturen. In de opdracht stond bovendien nog "PLAK HIER HET ADRES".
- **Het thema doet het al goed.** Op een lokale kopie met een voorbeeldadres toont de kaart van M002 tot en met 19 oktober de prijs (899 euro bij Coolblue), en vanaf 20 oktober alleen "Bekijk de actuele prijs" met een link naar dat adres. Er hoeft alleen het juiste adres in de modelgegevens.
- **De andere zeven modellen van de eerste golf hebben een fabrikantpagina:** M001, M004 en M005 (dezelfde Mova-pagina voor de 800 en de 1200), M006, M008, M010 en M011. Of die adressen nog werken, kon ik niet nakijken: de fabrikantdomeinen zijn hier geblokkeerd.

### 3. Over ons (#77): zachte koppelstreep
- In de inhoud is `<h1>Over robotmaaierkompas.nl</h1>` (één keer gevonden) `<h1>Over robotmaaier&shy;kompas.nl</h1>` geworden. De pagina is concept gebleven.
- De paginatitel (voor `<title>`, het kruimelpad en Yoast) is ongewijzigd "Over robotmaaierkompas.nl", zodat er geen zachte koppelstreep in zoekresultaten komt.
- **Uitkomst, gezien op schermafbeeldingen:**
  - op 360 en 390 px staat er "Over robotmaaier-" / "kompas.nl", zonder zijwaarts scrollen;
  - op 768 en 1024 px staat de kop op één regel;
  - vanaf 1280 px staat de kop door de grotere letter (56 px) en `text-wrap: balance` toch op twee regels: nu "Over robotmaaier-" / "kompas.nl", zonder de koppelstreep zou het "Over" / "robotmaaierkompas.nl" zijn.

### 4. LANCERING.md
- De stap "Prijzen verversen" is uit de voorbereiding gehaald. Onder "Bewust nog niet" staat nu waarom: prijzen verversen we pas als er bezoekers zijn, en na 19 oktober tonen de kaarten alleen "Bekijk de actuele prijs". Ook de messenprijzen blijven zo staan.
- **Nieuw, in "De eerste week":** op de lanceerdag een uptimemonitor instellen voor de homepage en pagina 12 (`/robotmaaier-kosten/`). Elke 5 minuten, met een mail bij storing, en pas aanzetten na het publiceren.
- De themastap (1.3.5) staat op "gedaan", en de standregel is bijgewerkt.

### Live gecontroleerd zonder inloggen
- /over-ons/, /hoe-we-beoordelen/ en `?page_id=77` geven 404; `/wp-json/wp/v2/pages/77` geeft 401; zoeken in de REST-API geeft een lege lijst.

### Nog te doen
- [ ] Mandy: het adres van de **productpagina** van de Navimow i206 AWD (niet het garantieplan, niet de i206e) aanleveren; daarna zet ik het in de modelgegevens van M002.
- [ ] Mandy: het nieuwste Excel-bestand als bijlage, voor de nieuwe prijzen (zie ronde 22). Volgens LANCERING.md niet nodig vóór de lancering.
- [ ] Publiceren volgens LANCERING.md op jouw teken; daarna de uptimemonitor.

## Ronde 24 (8 oktober 2026): fabrikantpagina M002
**Niets gepubliceerd**: alle 77 pagina's zijn concept, er zijn 0 gepubliceerde berichten.

### Gedaan
- **Live modelgegevens:** bij M002 (Segway Navimow i206 AWD) is `fabrikant_url` gezet op `https://be.navimow.com/products/navimow-i2-awd-robot-lawn-mower` (de pagina van de i2 AWD-serie, opgegeven door Mandy).
  - Via de dataroute `rmk/v1/modellen`: de live gegevens zijn opgehaald, alleen dit ene veld is veranderd, en het geheel is teruggezet.
  - Vóór en na vergeleken: het enige verschil is `modellen[1]/fabrikant_url` (was leeg).
  - Back-up van vóór de wijziging in de sessie.
- **Lokale themakopie** `data/modellen.json` (reserve): hetzelfde adres, zodat een volgende themaversie gelijk loopt. Niet opnieuw gezipt; de site gebruikt de gegevens uit de database.

### Gecontroleerd
- **Kaart van M002** (met de prijsfuncties van het thema op de live gegevens, `tests/prijs-modellen-test.php`):
  - 9 en 19 oktober: "Laagste nieuwe prijs rond 899 euro bij Coolblue, gezien op 5 oktober 2026" met "Bekijk bij Coolblue";
  - 20 oktober (prijs ouder dan 14 dagen): alleen de knop "Bekijk de actuele prijs", met de link naar `https://be.navimow.com/products/navimow-i2-awd-robot-lawn-mower`.
- **Live (ingelogd, weergegeven inhoud):** op de hub (#10) en pagina 1 (#11) toont de kaart van M002 vandaag nog de prijs van 5 oktober, zoals bedoeld.
- **Fabrikantpagina van de andere zeven modellen** (alleen of het veld is ingevuld; de domeinen zijn hier niet te openen): alle zeven ingevuld met een https-adres: M001 (nl.navimow.com), M004 en M005 (dezelfde pagina op nl.mova.tech), M006 (eufy.com/nl), M008 (nl.dreametech.com), M010 (husqvarna.com/nl), M011 (gardena.com/nl).
- **Zonder inloggen:** `rmk/v1/modellen` geeft 401.

### Om op te letten
- Het adres van M002 staat op de **Belgische** Navimow-site (be.navimow.com); M001 linkt naar de Nederlandse (nl.navimow.com). Op verzoek zo ingesteld.

### Nog te doen
- [ ] Publiceren volgens LANCERING.md op jouw teken; daarna de uptimemonitor.
- [ ] Nieuwe prijzen pas als er bezoekers zijn (zie LANCERING.md).

## Ronde 25 (9 oktober 2026): live site, #66 naar de prullenbak, robots.txt en sitemaps
De site is live: **17 pagina's gepubliceerd** (de eerste golf), 59 concepten, 1 in de prullenbak. Niets teruggezet naar concept; geen nieuwe thema-zip.

### 1. Conceptsjabloon #66 "Onderhoud en mesjes vervangen" naar de prullenbak
- #66 had slug `robotmaaier-mesjes-vervangen` en stond als concept onder #65 `hulp` (pad /hulp/robotmaaier-mesjes-vervangen/). Het is een dubbel onderwerp met de gepubliceerde mesjespagina #236.
- **Vooraf gecontroleerd: er linkt niets naar #66.** Gezocht op de slug, `?page_id=66` en `?p=66` in:
  - de ruwe en weergegeven inhoud van de 17 gepubliceerde pagina's;
  - de aangepaste header en footer;
  - het navigatiemenu;
  - de andere concepten;
  - de openbare homepage.
  Geen treffers. #66 had geen subpagina's.
- Via `DELETE /wp/v2/pages/66` zonder `force`: status nu `trash`, dus herstelbaar via Pagina's > Prullenbak. Er is een back-up van de inhoud in de sessie.
- **Voor en na:** 60 concepten, 17 gepubliceerd → 59 concepten, 17 gepubliceerd, 1 in de prullenbak. De andere conceptsjablonen zijn niet aangeraakt.

### 2. robots.txt en sitemaps
- **robots.txt**, gewoon en met `?nc=<tijd>`: beide 200, `text/plain`, CDN `MISS`, en precies dezelfde inhoud (**geen verschil**):
  ```
  # START YOAST BLOCK
  User-agent: *
  Disallow: /wp-json/rmk/
  Disallow: /wp-content/uploads/rmk/
  Disallow: /?s=
  Disallow: /page/*/?s=
  Disallow: /search/

  Sitemap: https://robotmaaierkompas.nl/sitemap_index.xml
  # END YOAST BLOCK
  ```
  - Geen `Disallow: /`.
  - Wel `/wp-json/rmk/` en `/wp-content/uploads/rmk/`.
  - Eén `Sitemap:`-regel, naar `sitemap_index.xml`.
  - **Geen verwijzing naar wp-sitemap.xml** en geen dubbele of tegenstrijdige regels.
  - **Niets veranderd**; dat was niet nodig.
- **(a) Yoast XML-sitemaps staan aan.** `sitemap_index.xml` wordt door Yoast SEO 28.6 gemaakt, en `wp-sitemap.xml` stuurt met een 301 door naar `sitemap_index.xml`.
- **(b) `sitemap_index.xml`:** geeft 200 (ook met cacheparameter) en verwijst alleen naar `page-sitemap.xml` (lastmod 2026-10-09 09:32).
  - `page-sitemap.xml` bevat precies de 17 gepubliceerde pagina's, en geen concepten of prullenbakpagina's. Vergeleken met de lijst uit de REST-API: identiek.
  - `post-sitemap.xml` geeft 200 maar is leeg (0 URL's, 0 gepubliceerde berichten) en staat niet in de index.
  - `author-sitemap.xml` en `category-sitemap.xml` geven 404.
- **(c)** Zie robots.txt hierboven: in orde.
- **LiteSpeed-cache geleegd** via de dataroute: `POST /rmk/v1/modellen` met de huidige gegevens, ongewijzigd teruggezet (inhoud identiek, alleen `opgeslagen` is bijgewerkt).
  - Daarna gaf de eerste aanvraag op /, /beste-robotmaaier/ en /robotmaaier-zonder-draad/ `x-litespeed-cache: miss`, en de tweede `hit`.
  - **Bewust niet gebruikt:** de route `/rmk/v1/noindex`. Die leegt ook de cache, maar zet "Zoekmachines niet laten indexeren" weer **aan** (`blog_public = 0`). Op de live site nooit aanroepen.
- **Mandy:** leeg ook de **CDN-cache in hPanel** (Website > Prestaties > CDN > Cache legen). Bij deze controles gaf de CDN overal `MISS`, maar een volledige leging is het zekerst.

### 3. Controle van drie pagina's (als browser en als Googlebot)

| Pagina | HTTP | X-Robots-Tag | meta robots | canonical | in sitemap |
|---|---|---|---|---|---|
| / | 200 | geen | index, follow (+ max-image-preview:large, max-snippet:-1, max-video-preview:-1) | https://robotmaaierkompas.nl/ (zelf) | ja |
| /beste-robotmaaier/ | 200 | geen | index, follow (idem) | …/beste-robotmaaier/ (zelf) | ja |
| /robotmaaier-zonder-draad/ | 200 | geen | index, follow (idem) | …/robotmaaier-zonder-draad/ (zelf) | ja |

### Statusoverzicht (Gereedschap > Robotmaaierkompas)
- "Zoekmachines niet laten indexeren staat aan": **NEE**. Dat is nu juist goed: indexeren staat aan.
- "Niets gepubliceerd": **NEE** (17 gepubliceerd). Ook dat is goed.
- Die twee controles zijn nog geformuleerd voor de tijd vóór de lancering. Alle andere controles zijn OK: Yoast 28.6, `RMK_AFFILIATE_ACTIVE` uit, geen affiliatelinks, prijstaak uit.

### Nog te doen
- [ ] Mandy: CDN-cache legen in hPanel.
- [ ] Mandy: Search Console en Bing (LANCERING.md, stap 5 en 6) en de uptimemonitor (stap 7).
- [ ] Bij een volgende themaversie: de twee statuscontroles omzetten naar de situatie na de lancering, en de route `/rmk/v1/noindex` weghalen of beveiligen.

## Ronde 26 (9 oktober 2026): hercontrole #66, drie pagina's, page-sitemap en robots.txt
Alleen controles; **niets gewijzigd**. Niets teruggezet naar concept, geen thema-zip, robots.txt niet aangeraakt.

### 1. #66 "Onderhoud en mesjes vervangen"
- Stond al sinds ronde 25 in de prullenbak (status `trash`, slug nu `robotmaaier-mesjes-vervangen__trashed`). Niet opnieuw verwijderd.
- Opnieuw gecontroleerd: er linkt niets naar #66. Niet vanuit de 17 gepubliceerde pagina's (ruw en weergegeven), niet vanuit de header, de footer of het navigatiemenu. Het oude adres /hulp/robotmaaier-mesjes-vervangen/ geeft 404.
- Stand: 17 gepubliceerd, 59 concepten, 1 in de prullenbak. De andere conceptsjablonen zijn niet aangeraakt.

### 2. Drie pagina's (als browser en als Googlebot)
- /, /beste-robotmaaier/ en /robotmaaier-zonder-draad/:
  - HTTP 200, zonder doorverwijzing;
  - geen X-Robots-Tag-header;
  - meta robots "index, follow" (plus de max-…-waarden van Yoast);
  - een canonical naar het eigen adres;
  - alle drie staan in /page-sitemap.xml.

### 3. /page-sitemap.xml (met cacheparameter, HTTP 200)
- Precies de 17 gepubliceerde pagina's, zonder concepten of de prullenbakpagina. Vergeleken met de REST-API: identiek. De lijst:
  - /
  - /privacy/
  - /cookies/
  - /affiliate-melding/
  - /redactiebeleid/
  - /colofon/
  - /contact/
  - /over-ons/
  - /over-ons/mandy-van-den-broek/
  - /hoe-we-beoordelen/
  - /robotmaaier-kosten/
  - /robotmaaier-mesjes/
  - /robotmaaier-zonder-grensdraad/
  - /robotmaaier-test-consumentenbond/
  - /robotmaaier-zonder-draad/
  - /robotmaaier-test-vergelijking/
  - /beste-robotmaaier/

### 4. /robots.txt?nc=… (HTTP 200, CDN MISS, last-modified 09:46:47 GMT)
```
# START YOAST BLOCK
User-agent: *
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php
Disallow: /wp-json/rmk/
Disallow: /wp-content/uploads/rmk/

Sitemap: https://robotmaaierkompas.nl/sitemap_index.xml
# END YOAST BLOCK
```
- **Veranderd sinds ronde 25** (een paar minuten eerder; niet door mij):
  - **erbij:** `Disallow: /wp-admin/` en `Allow: /wp-admin/admin-ajax.php`;
  - **weg:** `Disallow: /?s=`, `Disallow: /page/*/?s=` en `Disallow: /search/`.
- Geen `Disallow: /`. `/wp-json/rmk/` en `/wp-content/uploads/rmk/` staan er nog, met één `Sitemap:`-regel naar `sitemap_index.xml`, zonder verwijzing naar wp-sitemap.xml.
- Op verzoek niets gewijzigd: Mandy regelt robots.txt zelf in Yoast of hPanel.

## Voor de volgende themaversie (1.3.6)
**Pas maken bij een echte wijziging aan het thema, of wanneer Mandy erom vraagt.** Nu geen zip gemaakt.

1. **Route `/rmk/v1/noindex` en de bijbehorende knop volledig verwijderen.**
   - De route (`inc/bouw.php`, in `rest_api_init`) zet `blog_public` op `0`: "Zoekmachines niet laten indexeren" gaat dan weer aan. Daarna leegt hij de LiteSpeed-cache.
   - Op de live site is dat schadelijk. Haal de route weg en ook de knop of actie in Gereedschap > Robotmaaierkompas die hem aanroept.
   - Controleer daarna dat `POST /wp-json/rmk/v1/noindex` 404 geeft (`rest_no_route`).
2. **De twee controles in het statusoverzicht omkeren of vervangen** (`rmk_status_checks()` in `inc/bouw.php`), zodat ze de lancering weerspiegelen:
   - "Zoekmachines niet laten indexeren staat aan" is nu OK als `blog_public = 0`. Dat moet worden: "Zoekmachines mogen de site indexeren", OK als `blog_public = 1`.
   - "Niets gepubliceerd" is nu OK bij 0 gepubliceerde pagina's. Vervangen door bijvoorbeeld "De eerste golf is gepubliceerd" (de 17 pagina's uit LANCERING.md hebben status `publish`, en verder niets onverwachts), of weglaten.
3. **Alle andere beheerroutes die de indexering of publicatie kunnen aanpassen controleren en melden.**
   - Startpunt, de routes die ik eerder in `inc/bouw.php` en `inc/data.php` zag (allemaal `manage_options`):
     - `POST /rmk/v1/paginas`: `rmk_build_pages()`, maakt of wijzigt pagina's, en zet de privacypagina;
     - `POST /rmk/v1/seo`: `rmk_configure_seo()`, past Yoast-instellingen aan (mogelijk ook indexering of sitemaps);
     - `POST /rmk/v1/huisstijl`: sitepictogram en standaard deelafbeelding;
     - `POST /rmk/v1/modellen`: modelgegevens en het legen van de cache;
     - `GET /rmk/v1/status`: alleen lezen.
   - Per route nagaan of hij `blog_public`, de paginastatus (publiceren of terug naar concept), Yoast-noindex of de sitemap kan veranderen.
   - Melden wat elke route doet. Routes die alleen bij de bouw nodig waren (zoals `/paginas` en `/seo`) weghalen of achter een extra instelling zetten (bijvoorbeeld `RMK_BOUWMODUS` in wp-config.php).
   - Ook de knoppen in Gereedschap > Robotmaaierkompas en de WP-CLI-commando's (als die er zijn) meenemen.
   - Pas daarna de zip maken en testen.

### Aanvulling voor 1.3.6 (9 oktober 2026)
Alleen genoteerd; geen zip.

- **(a) Bouwroutes achter `RMK_BOUW_ACTIVE`.** `/rmk/v1/paginas`, `/rmk/v1/seo` en `/rmk/v1/huisstijl`, en hun knoppen in Gereedschap > Robotmaaierkompas, alleen als `define( 'RMK_BOUW_ACTIVE', true );` in wp-config.php staat. **Standaard uit.**
  - Zonder die constante worden de routes **niet geregistreerd** (niet alleen geweigerd), en de knoppen worden niet getoond.
  - Een aanroep geeft dan 404 `rest_no_route`.
- **(b) `/rmk/v1/modellen` en `/rmk/v1/status` blijven:**
  - uitsluitend voor beheerders (`permission_callback` met `current_user_can( 'manage_options' )`);
  - nooit gecachet (`Cache-Control: no-store` en `X-LiteSpeed-Cache-Control: no-cache`, zoals nu voor `/wp-json/rmk/`);
  - zonder mogelijkheid om de indexering (`blog_public`), de publicatiestatus van pagina's, Yoast-instellingen of de sitemap te wijzigen.
  - `/modellen` slaat alleen de modelgegevens op en leegt de cache; `/status` leest alleen.
  - Bij het bouwen nalopen welke functies `/modellen` aanroept: `rmk_validate_modellen()` en `rmk_save_modellen()` mogen niets anders schrijven dan de opties `rmk_modellen` en `rmk_modellen_data` en het bestand in `uploads/rmk/`.
- **(c) Nieuwe test: elke rmk-route geeft zonder inloggen 401 of 404.**
  - Haal (zonder inloggen) de index `/wp-json/` en, als die bestaat, `/wp-json/rmk/v1` op. Neem daarnaast de bekende lijst mee (`/rmk/v1`, `/status`, `/modellen`, `/noindex`, `/paginas`, `/seo`, `/huisstijl`), zodat ook routes die niet in de index staan getest worden.
  - Roep elke route aan met GET en POST, zonder inloggegevens en zonder cookies.
  - Verwacht: 401 (`rest_forbidden` of "Alleen voor beheerders.") of 404 (`rest_no_route`), nooit 200 of een andere code. Geen gegevens in de antwoorden. Na 1.3.6 moeten `/noindex`, en zonder `RMK_BOUW_ACTIVE` ook `/paginas`, `/seo` en `/huisstijl`, 404 geven.
  - Als script in `tests/` (bijvoorbeeld `tests/rmk-routes-test.py`), te draaien tegen de live site. Een POST zonder inloggen kan niets wijzigen, dus de test is ook live veilig.

## Ronde 27 (10 oktober 2026): fabrikantpagina M002 naar de Nederlandse Navimow-site
### Gewijzigd (live)
- In de live modelgegevens (`rmk/v1/modellen`) staat bij **M002 (Segway Navimow i206 AWD)** `fabrikant_url` nu op `https://nl.navimow.com/products/navimow-i2-awd-robot-lawn-mower`. Dat is de Nederlandse pagina van de i2 AWD-serie, die de datasessie als bron heeft gebruikt. Eerst stond hier de Belgische pagina `https://be.navimow.com/products/navimow-i2-awd-robot-lawn-mower` (ronde 24). Nu linken M001 en M002 allebei naar nl.navimow.com.
- Werkwijze: de live gegevens opgehaald, alleen dit ene veld veranderd en het geheel teruggezet. Daarna opnieuw opgehaald en vóór en na vergeleken: het enige verschil is `modellen[1]/fabrikant_url`. De andere velden en modellen (13 in totaal), de prijzen, scores en teksten zijn gelijk gebleven. Bij het opslaan wordt de paginacache zelf geleegd.
- **Niet gewijzigd:** pagina's, thema, en de lokale themakopie `data/modellen.json` in deze repository. Daar staat bij M002 nog de be-pagina. De site gebruikt de gegevens uit de database, dus dat heeft live geen effect. Geen zip.

### Gecontroleerd
- **Kaart van M002:** de prijsfuncties van het thema (`rmk_offer_html`, ongewijzigd sinds 1.3.0) gedraaid op de live gegevens van na de wijziging.
  - 19 oktober (dag 14): "Laagste nieuwe prijs rond 899 euro bij Coolblue, gezien op 5 oktober 2026", met de knop "Bekijk bij Coolblue".
  - 20 oktober (dag 15, prijs verlopen): alleen de knop **"Bekijk de actuele prijs"**, met de link naar `https://nl.navimow.com/products/navimow-i2-awd-robot-lawn-mower`.
- **Live** op /robotmaaier-zonder-draad/ toont de kaart van M002 vandaag nog de Coolblue-prijs van 5 oktober, zoals bedoeld.
- De Navimow-pagina zelf is vanuit deze omgeving niet te openen (de proxy blokkeert nl.navimow.com). Het adres is overgenomen zoals je het opgaf.

### Om op te letten
- De lokale themakopie (be-pagina) loopt nu niet gelijk met de live gegevens (nl-pagina). Bij een volgende themaversie of upload van het modelbestand de nl-pagina overnemen, anders komt de be-pagina terug.

## Ronde 28 (12 oktober 2026): Navimow-modellen M015 tot en met M018, conceptpagina Segway Navimow
**Niets gepubliceerd**: 17 gepubliceerd (ongewijzigd), 60 concepten (was 59, plus de nieuwe pagina), 0 gepubliceerde berichten. Geen thema-zip.

Aangeleverd: het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (M018 toegevoegd op 12 oktober), `pagina-segway-navimow.md` en `modellen-teksten-navimow.json`.

### 1. Modelgegevens (live, via `rmk/v1/modellen`)
- **Geüpload: de 13 live modellen ongewijzigd, plus M015, M016, M017 en M018**: 17 modellen. Ook de algemene velden (`gegenereerd`, `algemeen`) zijn ongewijzigd, zodat de datums op de pagina's niet verschuiven.
- De vier nieuwe modellen komen uit het Excel-bestand via `scripts/excel_naar_json.py` (zelfde regels als altijd: alleen velden met bron en datum, geen Bol).
  - **M015 Navimow i210 LiDAR Pro:** functiescore **96,4** (navigatie 10, hellingen 10, app 10, veiligheid 10, geluid 6).
  - **M016 Navimow i205 AWD:** functiescore **92,7**. Beide gelijk aan het blad Scores.
  - **M017 Navimow i220 LiDAR Pro** en **M018 Navimow X420**: niveau basis, `"niveau": "basis"`, alle scoreonderdelen leeg, dus **geen score**. Alleen de kernvelden (navigatie, draad, oppervlak, helling, geluid, verbinding).
  - **Prijzen: geen.** Het blad Prijzen heeft geen regels voor M015 tot en met M018, dus er staat ook geen Bol-gegeven in (de hele upload bevat geen "bol").
  - **Fabrikantpagina** (`fabrikant_url`, voor de knop "Bekijk de actuele prijs"): uit de bronregel "Beschikbaarheid fabrikant" (gecontroleerd):
    - M015 en M017: `https://nl.navimow.com/products/navimow-i2-lidar-pro-robot-lawn-mower`
    - M016: `https://nl.navimow.com/products/navimow-i2-awd-robot-lawn-mower` (dezelfde als M002)
    - M018: `https://nl.navimow.com/products/navimow-x4-robot-lawn-mower`
    - M001 en M002 hadden al een nl.navimow.com-pagina (ongewijzigd).
  - **Teksten** (beste_voor, analyse, plus- en minpunten) uit `modellen-teksten-navimow.json`.
  - **Verbinding** "4G ingebouwd; na het eerste jaar betaald" (kaartveld "4G"), en de kosten 29,99 euro per jaar na 1 gratis jaar.
- **Vóór en na vergeleken:** de 13 bestaande modellen zijn identiek; de vier nieuwe staan erin zoals verstuurd (alleen notatieverschil 10.0 tegenover 10).
- **Weergave van alle 17 gepubliceerde pagina's vóór en na de upload vergeleken** (kaarten, scores, scorecellen, tabelrijen en de volledige tekst): **alles gelijk**.
  - Hub /beste-robotmaaier/: dezelfde 5 kaarten (i206 AWD 92,7, 410VE NERA 87,3, LiDAX Ultra 1200 80,5, A1 Pro 78,6, Sileno Free 800 60,9).
  - Pagina 1 /robotmaaier-zonder-draad/: dezelfde 8 kaarten en scoretabel.
  - **M003 (i210 LiDAR) staat op geen enkele gepubliceerde pagina**; M015 tot en met M018 ook niet.
- **Scriptaanpassingen** (`scripts/`), zodat een nieuwe run hetzelfde oplevert:
  - `excel_naar_json.py`:
    - herkent de veldnaam "App: iOS/Android, …, smart home, …" (anders ontbrak de app-score en kreeg M015 geen score);
    - neemt de fabrikantpagina uit "Beschikbaarheid fabrikant" als er geen prijsregel van de fabrikant is;
    - geeft modellen met "NIVEAU BASIS" in de opmerking geen score.
  - `modellen_teksten.json` en `modellen_analyse.json`: de Navimow-teksten erbij.
  - `verbinding_toewijzing.json` en `kosten_toewijzing.json`: de regels voor M015 tot en met M018.
- **Lokale themakopie** `data/modellen.json` (reserve): gelijk aan live. Daarmee staat de nl-pagina van M002 (ronde 27) er nu ook in.

### 2. Conceptpagina segway-navimow-robotmaaier (#264)
- **Status concept**, hoofdniveau (`/segway-navimow-robotmaaier/`, net als de gepubliceerde pagina's; niet onder het concept /merken/). Titel en metabeschrijving uit de md; kruimelpadtitel "Segway Navimow robotmaaier".
- Opbouw: patroon pagina-merk (eyebrow "Merk"), met het skelet van de hub. Gebouwd met `scripts/ronde28_bouw.py`, de inhoud staat in `scripts/ronde28/navimow.json`, en `scripts/ronde28_upload.py` maakt of werkt de pagina alleen als concept bij.
- **Zes productkaarten** in de volgorde van de tekst: i205 AWD (M016), i206 AWD (M002), i210 LiDAR Pro (M015), i220 LiDAR Pro (M017), X420 (M018), i105E (M001). De kop "### …" uit de md is de titel van de kaart (geen dubbele kop).
  - Het thema vult per kaart de specificatiekaart, Beste voor, analyse, plus- en minpunten en het prijsblok in.
  - **Scores:** 92,7 / 92,7 / 96,4 / – / – / 75,9.
  - **M017 en M018: "Niet beoordeeld"**, als vaste cel zonder `data-rmk-score`. Het thema hoeft daarvoor niet te veranderen.
  - **Prijsblok:** vijf kaarten tonen "Bekijk de actuele prijs" naar de Navimow-pagina. M002 toont tot en met 19 oktober "rond 899 euro bij Coolblue" en daarna ook de knop. Zo laten op verzoek: de regel "geen prijzen van winkels met naam" gaat over de lopende tekst.
- **Lopende tekst:** geen winkelnamen bij prijzen. Alle bedragen zijn van Navimow (4G, Access+, messen, garage, antenneset).
- **Interne links:**
  - in de tekst: Hoe we beoordelen (#scoremodel), de keuzehulp op /robotmaaier-zonder-draad/#keuzehulp, /robotmaaier-mesjes/, /robotmaaier-kosten/ en /robotmaaier-zonder-grensdraad/ (FAQ);
  - een lijst "Meer lezen" (toegevoegd, de md had er geen) met /beste-robotmaaier/, /robotmaaier-zonder-draad/, /robotmaaier-test-vergelijking/ en /robotmaaier-kosten/;
  - de modelnamen in beide tabellen linken naar hun kaart.
- **FAQ:** zes vragen. Daarna "Wat we nog niet weten" met een mailto-link.
- **Bronnen** per model uit het blad Bronnen (handleidingen, fabrikantpagina's en appwinkels; geen winkels, winkelclaims of Bol), en het scoremodel als eigen methode.
  - Bij een regel met twee adressen op hetzelfde domein staat "pdf-bijlage" of "supportartikel" in plaats van het lange pad; anders scrolde de pagina op 360 px zijwaarts.
- Auteursblok als patroon.

### 3. Links vanaf de hub en pagina 1: klaargezet, niet geplaatst
- **Besluit Mandy:** de hub en pagina 1 zijn gepubliceerd, de Navimow-pagina is een concept. Een link zou nu een 404 geven, dus de links worden nog niet geplaatst.
- `scripts/ronde28_links.py` voegt toe: "Alle Segway Navimow-modellen die nu nieuw te koop zijn, met kosten: zie Segway Navimow robotmaaier." (link naar /segway-navimow-robotmaaier/):
  - **/beste-robotmaaier/ (#10):** als eerste regel onder "Meer lezen";
  - **/robotmaaier-zonder-draad/ (#11):** als alinea direct onder "De modellen een voor een".
- Getest op kopieën van de live inhoud: precies één ankerpunt, en verder verandert er niets.
- **Live geweigerd:** "/segway-navimow-robotmaaier/ is niet gepubliceerd". Het script schrijft pas als de pagina gepubliceerd is.
- De hub en pagina 1 zijn niet aangeraakt (inhoud en wijzigingsdatum gelijk aan vóór deze ronde).

### 4. Controles
- **Interne links** op de nieuwe pagina: alle 12 adressen geven 200 (zonder inloggen), alle ankers bestaan (6 kaarten, #scoremodel, #verdienmodel, #keuzehulp).
- **Geen `[`, geen `{{` of invulveld**, geen Bol, geen affiliatelinks (`/ga/`, sponsored). Eén h1.
- **Browser** (Chromium, de weergegeven conceptinhoud in het live paginaskelet), op 360, 390, 768, 1024 en 1440 px: geen zijwaarts scrollen, geen scriptfouten, 6 kaarten, twee keer "Niet beoordeeld".
- **Niets gepubliceerd:**
  - 17 gepubliceerd (dezelfde lijst), 60 concepten, geen statuswijzigingen, 0 berichten;
  - zonder inloggen geven /segway-navimow-robotmaaier/ en `?page_id=264` 404;
  - de REST-API zonder inloggen geeft een lege lijst;
  - de page-sitemap bevat 17 URL's, zonder Navimow-pagina.
- **paginatekst-navimow.md** (de volledige weergegeven tekst, met kaarten en bronnen) als download aan Mandy gegeven, niet in de repository.

### Om op te letten
- **Analyse van M002** (bestaande tekst, niet gewijzigd): "In onze functiescore staat dit model bovenaan". Op de Navimow-pagina scoort M015 hoger (96,4), en die analyse zegt hetzelfde. Op de hub en pagina 1 klopt de zin wel, want daar staat M015 niet. Aanpassen kan alleen in de modelgegevens, en dan geldt het voor alle pagina's.
- **Het nieuwe Excel-bestand heeft nieuwere prijzen (7 oktober) voor de bestaande modellen.** Die zijn niet geüpload: de bestaande modellen moesten ongewijzigd blijven. Live staan nog de prijzen van 5 oktober, die na 19 oktober vervallen.
- **M002 in het Excel-bestand** heeft geen fabrikantpagina (geen prijsregel van de fabrikant en geen regel "Beschikbaarheid fabrikant"). Wie de modelgegevens opnieuw uit het Excel-bestand maakt, verliest de nl-pagina van M002, tenzij die regel erin komt.
- **M001 in de kaart:** navigatie "RTK + camera" (bestaande modelgegevens); de tabel in de md zegt "Eigen GNSS-antenne met camera". Niet gewijzigd.

### Nog te doen
- [ ] Mandy: de conceptpagina #264 nalezen en publiceren op jouw teken. Daarna draai ik `python3 scripts/ronde28_links.py --schrijf` voor de links op de hub en pagina 1, en controleer ik live.

## Ronde 29 (12 oktober 2026): analyse M002, "Waarom deze" op de hub, App Store-links
**Niets gepubliceerd**: 17 gepubliceerd, 60 concepten (ongewijzigd), 0 berichten. Geen thema-zip. Gebruikt: `scripts/ronde29_upload.py` (proefdraai, daarna `--schrijf`), en voor het concept #264 `ronde28_bouw.py` en `ronde28_upload.py`.

### 1. Analyse M002 (live modelgegevens)
- "In onze functiescore staat dit model bovenaan." is "In onze functiescore scoort dit model hoog (92,7)." geworden.
- **Vóór en na vergeleken:** het enige verschil in de 17 modellen is `M002.analyse`; de algemene velden zijn ongewijzigd.
- **Live zichtbaar:** op de hub, pagina 1 en de Navimow-pagina (#264, ingelogd) staat de nieuwe zin, en de oude nergens meer.
- `scripts/modellen_analyse.json` is ook aangepast, zodat een nieuwe omzetting uit het Excel-bestand de nieuwe zin houdt. De lokale themakopie `data/modellen.json` is gelijk aan live.
- **Wel nog "bovenaan":** de analyse van M015 (i210 LiDAR Pro, 96,4) zegt "In onze functiescore staat dit model bovenaan, maar …". Op de Navimow-pagina klopt dat; M015 staat op geen andere pagina. Niet gewijzigd.

### 2. Hub (#10), "Waarom deze" bij de i206 AWD
- "de hoogste functiescore in onze selectie, helling tot 45%" is "een van de hoogste functiescores in onze selectie, helling tot 45%" geworden (één keer gevonden). De status is "gepubliceerd" gebleven.
- **Komt de zin elders voor?** Gezocht in de ruwe inhoud van alle 77 pagina's:
  - de zin met "helling tot 45%" alleen op de hub;
  - **"de hoogste functiescore in onze selectie"** staat ook op de Navimow-pagina (#264, concept), maar bij de **i210 LiDAR Pro** (M015, 96,4): "Waarom deze: de hoogste functiescore in onze selectie. LiDAR met camera …". Dat klopt daar, dus niet gewijzigd.

### 3. App Store-links in de bronnenlijsten
- **Vervangen:** alle itunes.apple.com-links (`lookup?id=…` en `search?term=…`) door de App Store-pagina van dezelfde app. Het label is niet veranderd. Op de hub en #264 staat in de linktekst nu "(apps.apple.com)".

  | App | Nieuw adres |
  |---|---|
  | Navimow | https://apps.apple.com/nl/app/navimow/id1602205067 |
  | MOVAhome | https://apps.apple.com/nl/app/movahome/id6499421624 |
  | Automower Connect | https://apps.apple.com/nl/app/id983601778 |
  | Dreamehome | https://apps.apple.com/nl/app/id1564419343 |
  | GARDENA smart system | https://apps.apple.com/nl/app/id971199503 |
  | Anker eufy | https://apps.apple.com/nl/app/id1424956516 |

  - De naam in het pad staat er alleen bij Navimow en MOVAhome: die adressen staan zo in het Excel-bestand.
  - apps.apple.com is vanuit de bouwomgeving geblokkeerd, dus de andere namen kon ik niet controleren. Daarom de vorm zonder naam (`/nl/app/id<nummer>`); dat is ook een geldig App Store-adres, en Apple stuurt het door naar de app-pagina.
- **Per pagina:**
  - **hub (#10):** 5 links. De twee regels van de i206 AWD met nu hetzelfde adres zijn één regel geworden: "App iOS én Android, App-rating (apps.apple.com)" (34 naar 33 regels);
  - **pagina 1 (#11):** 6 links;
  - **Navimow-pagina (#264, concept):** opnieuw gebouwd, alleen de app-regels zijn veranderd (bij M002 ook samengevoegd).
  - Op de andere 74 pagina's stonden geen itunes-links.
  - Live (zonder inloggen) staan op de hub en pagina 1 0 itunes-links.
- **Script:**
  - `excel_naar_json.py` heeft nu de functie `app_store()`. Die zet elk itunes-adres in de bronnen (specificaties, reviews, verbinding en kosten) om naar apps.apple.com.
  - Getest op het Excel-bestand: geen itunes-adressen meer, en verder dezelfde uitvoer als ronde 28.
  - Eén uitzondering: ECOVACS HOME (M009) heeft in het Excel-bestand geen app-nummer en blijft dus staan. M009 wordt overgeslagen (uitverkocht).
  - `ronde28_bouw.py` gebruikt dezelfde functie.
- **Gezien, niet gewijzigd:** op pagina 1 hebben de app-bronnen het label **"Handleiding"** in plaats van "Appwinkel" (alle 16 app-regels). Dat was al zo.

### 4. Controles
- **Weergave van alle 17 gepubliceerde pagina's vóór en na vergeleken:**
  - hub: dezelfde 5 kaarten in dezelfde volgorde (92,7 / 87,3 / 80,5 / 78,6 / 60,9);
  - pagina 1: dezelfde 8 kaarten (92,7 / 87,3 / 80,5 / 80,5 / 78,6 / 75,9 / 63,2 / 60,9);
  - de scorecellen en tabelrijen op de hub, pagina 1 en de vergelijkingspagina zijn gelijk.
  - De tekst verschilt alleen waar bedoeld. Op / en /over-ons/mandy-van-den-broek/ staat bij de hub en pagina 1 in "Onlangs bijgewerkt" nu "Bijgewerkt op 12 oktober 2026" (automatisch, omdat ze zijn opgeslagen).
- **M002 heeft nog de fabrikantpagina** `https://nl.navimow.com/products/navimow-i2-awd-robot-lawn-mower`. Met de prijsfunctie van het thema op de live gegevens:
  - 19 oktober: "rond 899 euro bij Coolblue";
  - 20 oktober: alleen "Bekijk de actuele prijs" naar die pagina.
- **Niets gepubliceerd:** 17 gepubliceerd, 60 concepten, 0 berichten. #264 is nog concept.

## Ronde 30 (13 oktober 2026): thema 1.3.6, Bol-koppeling
**Niets gepubliceerd** (17 gepubliceerd, 60 concepten). Live is alleen de modelgegevens gewijzigd (stap 7, eerste deel). Thema 1.3.6 is gebouwd en getest; **Mandy moet het nog uploaden**. Zip: `robotmaaierkompas-child.zip`, 420 KB, versie 1.3.6.

Bronnen: het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (blad "Bol", Logboek rijen 136-148) en `tekstwijzigingen-affiliate-live.md`. Geen van beide staat in de repository of op de site. **Enige bron voor de vorm van de API en de links: Logboek rijen 137-145.** Besluiten Mandy: f=api (niet TXL), subid = paginaslug, geen Bol-beoordelingen.
- **Sleutels:** volgens Logboek rij 136 heeft het onderzoeksvenster de sleutels in de chat gekregen. Ze staan niet in het Excel-bestand; ik heb ze nergens gezien of gebruikt. Alle tests gebruiken nep-waarden. Advies uit rij 136: het secret roteren.

### 1. Bol-regel in de productkaart (`inc/bol.php`, nieuw; `inc/prijzen-bol.php` verwijderd)
- Alleen bij een **geldig Bol-aanbod**, onder het bestaande prijsblok (Coolblue of "Bekijk de actuele prijs" blijft staan):
  - "**899 euro**. Prijs bij bol.com, bijgewerkt om 14:05." Bij een eerdere dag: "bijgewerkt gisteren om …".
  - Bij een partner: "…, via een partner van bol.com." Partner = seller.name is niet "bol.com" (Logboek 141).
  - De knop "Bekijk bij bol.com" met `rel="sponsored nofollow"`.
  - Eronder: "Je gaat naar bol.com. Bron: bol.com."
  - Geen beoordelingen: /ratings wordt niet opgehaald.
- **Geldig betekent:**
  - 200 van /offers/best met een prijs groter dan 0;
  - condition NEW, geen voorbestelling, met een verkopernaam en dezelfde EAN;
  - niet ouder dan 12 uur;
  - model met EAN en bol-product-URL in de modelgegevens;
  - de drie Bol-constanten aanwezig **en** `RMK_AFFILIATE_ACTIVE` aan.
- **Eigen keuze, niet uit het Logboek:** een aanbod dat voorbesteld moet worden (`isPreOrder`) of niet nieuw is, toon ik niet. Zo'n maaier is nu niet nieuw te koop.
- **Paginacache:** de LiteSpeed-TTL van een pagina met een Bol-regel is nooit langer dan de resterende geldigheid van de prijs (`litespeed_control_set_ttl`).

### 2. Affiliatelink (Logboek 144-145)
- `https://partner.bol.com/click/click?p=2&t=url&s=<RMK_BOL_SITE_ID>&f=api&url=<bol-product-URL>&name=<modelnaam>&subid=<paginaslug>`
- **Codering:** de waarden volledig gecodeerd met PHP `rawurlencode`. Dat is gelijk aan Python `quote(waarde, safe="")` uit het Logboek.
- **Subid:** de slug van de pagina waarop de knop staat; alleen kleine letters, cijfers en koppeltekens.
- **Getest:** de link van de i206 AWD is gelijk aan die uit het blad Bol, met f=TXL vervangen door f=api en `&subid=robotmaaier-zonder-draad` erachter.
- `/ga/` blijft voor links die geen Bol zijn; de Bol-knop gaat rechtstreeks naar partner.bol.com.

### 3. Prijstaak
- **Planning:** vier keer per dag (WP-Cron, eigen schema "rmk_zes_uur"). Handmatig, of als echte cron: `wp rmk bol-ronde`. Stappen voor een echte cron in hPanel: LANCERING.md, "Bol-koppeling aanzetten".
- **Token** (Logboek 137): POST login.bol.com met Basic base64(id:secret). Hergebruikt tot 30 s voor `expires_in`, bewaard als transient en nooit gelogd. Bij een 401 vernieuwt de taak het token één keer en probeert opnieuw.
- **Aanbod** (Logboek 138, 141): GET `/products/{ean}/offers/best?country-code=NL&include-seller=true` met Bearer, `Accept: application/json` en `Accept-Language: nl`.
- **Snelheid:** minstens 0,1 s tussen verzoeken (maximaal 10 per seconde). Bij `x-ratelimit-remaining` 0 of een 429 wacht de taak `x-ratelimit-reset` af en probeert één keer opnieuw.
- **Uitkomst per model:** ok, geen_aanbod (404 "Unable to find offer"), ongeldig of fout. Bij geen aanbod, een fout of 404 verdwijnt de Bol-regel bij de volgende weergave.
- **Na elke ronde:** de LiteSpeed-cache wordt geleegd.
- **Log** (laatste 20 rondes) zonder secrets of tokens: per model de uitkomst, de HTTP-code en title/detail/X-Request-ID uit problem+json.
- **`/rmk/v1/bol-status`:** alleen voor beheerders, nooit gecachet (alle /wp-json/). Toont per model uitkomst, prijs, verkoper, tijd, geldig tot en of de regel op de site staat. De constanten alleen als ja/nee.
- **Constanten zonder schakelaar:** de taak draait (zodat bol-status gevuld is), maar de site toont niets.
- **Zonder constanten:** geen verzoeken, geen taak, geen Bol-regel. Alles zoals in 1.3.5.

### 4. Afbeeldingen
- Bij een geldig aanbod vervangt de foto van bol.com het beeldvlak van de specificatiekaart:
  - de oorspronkelijke 550-px-URL op media.s-bol.com, met `width` en `height` en `loading="lazy"`;
  - "Foto: bol.com";
  - nooit lokaal opgeslagen.
- Zonder aanbod blijft de specificatiekaart zonder foto.

### 5. Schakelaar
- **`RMK_AFFILIATE_ACTIVE` uit (standaard):** geen Bol-regel, geen Bol-foto, geen advertentie-regel. Getest: de kaart is byte voor byte gelijk aan 1.3.5.
- **Aan:** de advertentie-regel komt één keer per pagina, direct boven de eerste kaart met een Bol-knop (als er nog geen staat).
  - De tekst is voorlopig de huidige ("Advertentie: via deze knoppen krijgen wij mogelijk een commissie. Dat verandert de score niet.").
  - Hij is instelbaar via de instelling `rmk_advertentie_tekst`, zodat de tekst uit het md-bestand (punt 8) later zonder nieuwe zip kan.
- **Teksten uit tekstwijzigingen-affiliate-live.md: niet toegepast.** Klaargezet in `scripts/ronde30_affiliate_teksten.py`.
  - Proefdraai: alle "Was"-teksten precies één keer gevonden: #81 (eerste alinea, en de alinea over score en volgorde blijft), #77, #80, #76, de footer, #82 en #83.
  - Letterlijk zoeken vond #77, #80, #76 en de footer niet, omdat "affiliate-melding" daar een link is. Het script zoekt met tags ertussen en houdt die link in de nieuwe tekst.
  - Punt 8 (advertentie-tekst) kan pas met 1.3.6 actief.

### 6. Lijst voor 1.3.6
- **`/rmk/v1/noindex` en de knop:** verwijderd.
- **Statuscontroles omgekeerd:**
  - "Zoekmachines mogen de site indexeren": OK bij `blog_public = 1`;
  - "De eerste golf is gepubliceerd": de 17 pagina's van ronde 26.
  - De oude controle "Prijstaak uitgeschakeld" is vervangen door "Bol-koppeling" en "Bol-prijstaak draait": laatste ronde minder dan 7 uur geleden, anders het advies voor een echte cron.
- **`RMK_BOUW_ACTIVE`** (standaard uit): /paginas, /seo en /huisstijl worden zonder deze constante niet geregistreerd. Hun knoppen en de WP-CLI-commando's `rmk paginas` en `rmk seo` ook niet.
- **404 in plaats van 401:** `inc/techniek.php` gaf voor elke /rmk/-route 401, ook voor routes die niet bestaan. Nu geeft een niet-bestaande route 404 `rest_no_route`; bestaande routes geven niet-beheerders nog steeds 401.
- **`/modellen` en `/status`:** ongewijzigd, alleen voor beheerders en nooit gecachet. `rmk_save_modellen()` schrijft alleen de opties `rmk_modellen` en `rmk_modellen_data`, het bestand in uploads/rmk en leegt de cache.
- **`tests/rmk-routes-test.py`** (nieuw): elke route met GET en POST, zonder inloggen, moet 401 of 404 geven zonder gegevens. Met `--na-136` moeten de vier verwijderde of uitgeschakelde routes 404 `rest_no_route` geven. Live (1.3.5): 0 fouten (alles 401).
- **Dataroute:** accepteert nu per model `ean` (8-14 cijfers) en een blok `bol` met alleen `product_url` (www.bol.com) en `afbeelding` (media.s-bol.com). Een Bol-prijs, een Bol-beoordeling of bol.com buiten dat blok wordt geweigerd.
- **Themabestand `data/modellen.json`:** gelijk aan live, plus het blok "bol". De nl-fabrikantpagina van M002 staat erin.

### 7. Modelgegevens
- **`scripts/excel_naar_json.py`:**
  - leest de kolom "Fabrikantpagina (URL)"; die gaat voor, en is hij leeg, dan zoals voorheen;
  - leest het blad Bol: `ean` en `bol` {product_url, afbeelding {url, breedte, hoogte}} uit de 550-px-URL;
  - geen prijzen, verkopers of beoordelingen;
  - gekoppeld: M001, M002, M004, M005, M006, M008, M011, M015, M016, M017, M018. Niet op Bol: M010.
- **Upload (`scripts/ronde30_upload.py`):** neemt alleen `fabrikant_url`, `ean` en `bol` over in de live gegevens; prijzen, scores, teksten en specificaties blijven zoals live. Een volledige nieuwe omzetting zou ook de prijzen van 7 oktober en de bronvermeldingen veranderen; dat is niet gedaan.
  - **Nu live:** EAN bij 11 modellen en de fabrikantpagina van M003 (nl.navimow.com i2 LiDAR; M003 staat op geen pagina).
  - **Het blok "bol" nog niet:** de live dataroute (1.3.5) weigert elke "bol.com". Na de activering van 1.3.6 hetzelfde script opnieuw draaien; het zet "bol" er dan bij.
  - **Weergave van alle 17 gepubliceerde pagina's vóór en na de upload: identiek.** Hub: 5 kaarten (92,7 / 87,3 / 80,5 / 78,6 / 60,9); pagina 1: 8 kaarten in dezelfde volgorde.

### 8. Tests
- **`tests/bol-test.php`** (nieuw, `php tests/bol-test.php`): 45 controles met nagebootste antwoorden in de vorm van het Logboek, via `tests/wp-stub.php` (nagebootste WordPress, geen netwerk). **Alles geslaagd.** Getest:
  - zonder constanten;
  - met constanten en de schakelaar uit;
  - schakelaar aan: aanbod van bol zelf, van een partner, geen aanbod (404), een foutmelding (500), een model zonder EAN;
  - verlopen prijs (11 uur 59 nog zichtbaar, 12 uur en 1 seconde weg);
  - token hergebruikt, nieuw token 30 s voor afloop, verlopen token (401), 429 met wachten;
  - de exacte linkvorm, subid alleen kleine letters, cijfers en koppeltekens, maximaal 10 verzoeken per seconde;
  - geen secrets of tokens in opslag, log of bol-status;
  - bol-status alleen voor beheerders;
  - de validatie van de dataroute.
- **Oude `tests/prijs-test.php` tegen de nieuwe code:** alles geslaagd tot het onderdeel over fotoplaatsvervangers. Dat gebruikt `inc/techniek.php`, die de nagebootste omgeving niet laadt; los van Bol.
- **Browser** (Chromium):
  - Opzet: de live pagina's met de 1.3.6-weergave via de echte themafuncties, Bol aan met nagebootste uitkomsten. Pagina 1 heeft 6 Bol-regels en de hub 4. De afbeeldingen van media.s-bol.com (hier geblokkeerd) vervangen door afbeeldingen van dezelfde afmetingen.
  - Op 360, 390, 768, 1024 en 1440 px: geen zijwaarts scrollen, geen scriptfouten, één h1, één advertentie-regel per pagina met Bol-knoppen, alle foto's geladen.
- **LCP** (zelfde opzet als ronde 22: mobiel, 150 ms, 1,6 Mbit/s, processor 4× trager, mediaan van 3, statische kopie):

  | Pagina | 1.3.5 | 1.3.6, Bol aan | LCP-element |
  |---|---|---|---|
  | Homepage | 1,16 s | 1,16 s | afbeelding `rmk-hero__bg` |
  | Pagina 1 (zonder draad) | 0,58 s | 0,62 s | H1 |
  | Pagina 12 (kosten) | 0,37 s | 0,40 s | H1 |

  Binnen de meetruis. De Bol-foto's staan onder de vouw en laden lui. Na het aanzetten opnieuw meten met PageSpeed Insights (met de echte foto's en de serverlatency).

### Om op te letten
- **CDN van Hostinger:** de cache in hPanel wordt niet automatisch geleegd na een prijsronde. Als de CDN pagina's bewaart, kan een Bol-prijs daar langer staan. Na het aanzetten controleren (header `x-hcdn-cache-status`) en zo nodig de CDN voor HTML uitzetten.
- **Twijfels uit het blad Bol** (Logboek 147): M004 heeft een serietitel, M018 een titelfout (55% tegenover 84%), en de specificaties van M015/M016 op bol.com wijken af. We tonen alleen prijs en foto, geen Bol-specificaties.

### Nog te doen
- [ ] Mandy: 1.3.6 uploaden en activeren; daarna de stappen in LANCERING.md, "Bol-koppeling aanzetten" (sleutels, echte cron, controle).
- [ ] Claude, na de activering: `scripts/ronde30_upload.py … --schrijf` (blok "bol") en `tests/rmk-routes-test.py --na-136`, en live controleren.
- [ ] Mandy: zeggen wanneer de schakelaar aan mag; dan `scripts/ronde30_affiliate_teksten.py --schrijf`.

## Ronde 31 (13 oktober 2026): 1.3.6 live, Bol-blok in de modelgegevens, routetest, CDN
**Niets gepubliceerd door mij.** Live gewijzigd door mij: alleen de modelgegevens (blok "bol"). `RMK_AFFILIATE_ACTIVE` niet aangezet, teksten niet toegepast.

### 1. Thema 1.3.6 live
- **Versie:** actief thema `robotmaaierkompas-child` **1.3.6** (REST). Het publieke `style.css` zegt Version 1.3.6, en de pagina's laden `rmk.js?ver=1.3.6`.
  - De CSS van het thema staat inline in de `<head>` (sinds 1.3.x, voor de LCP). Een apart stylesheet met `?ver=` bestaat daardoor niet.
- **Weergave van de 17 gepubliceerde pagina's: gelijk aan de meting na ronde 30.**
  - Hub: 5 kaarten (92,7 / 87,3 / 80,5 / 78,6 / 60,9).
  - Pagina 1: 8 kaarten in dezelfde volgorde.
  - Nergens een Bol-regel, -knop of -foto.
- **Navimow-pagina (#264):** 6 kaarten met dezelfde scores en prijsblokken als in ronde 29, geen Bol.

### Navimow-pagina gepubliceerd (niet door mij)
- #264 `/segway-navimow-robotmaaier/` is om **12:19:57 gepubliceerd** (revisie 12:19:47), op het account van Mandy. Om 12:1x was hij bij mijn eerste controle nog concept.
- Deze sessie heb ik geen enkel schrijfverzoek naar een pagina gedaan, alleen naar de modelgegevens (12:20:00).
- **Inhoud:** gelijk aan ronde 29, op één ding na: de blokeditor heeft het auteursblok-patroon uitgeschreven. Dat gebeurt bij openen en opslaan in de editor.
- **Openbaar sinds de publicatie:**
  - HTTP 200, geen noindex, in de page-sitemap (nu 18 URL's);
  - genoemd op de homepage en de auteurspagina ("Onlangs bijgewerkt"). Daarom verschilt de tekst van die twee pagina's van de eerste meting; kaarten en scores niet.
- Nu er 18 pagina's gepubliceerd zijn, zegt het statusoverzicht "17 van 17 (in totaal 18 gepubliceerde pagina's)". Dat is correct.
- **Gevolg:** de links vanaf de hub en pagina 1 naar deze pagina (ronde 28, `scripts/ronde28_links.py`) kunnen nu. **Niet gedaan:** dat is niet gevraagd.

### 2. Blok "bol" in de modelgegevens
- `scripts/ronde30_upload.py` (proefdraai, daarna `--schrijf`): alleen het veld `bol` bij de 11 gekoppelde modellen veranderd. De rest is gelijk aan vóór de upload (op de notatie 10.0/10 na). Opgeslagen om 12:20.

  | Model | EAN | bol-product-URL (pad) | foto (550 px) |
  |---|---|---|---|
  | M001 Navimow i105E | 8720254406855 | …/segway-navimow-i105e-robotmaaier-500-m-…/9300000177752213/ | 550×434 |
  | M002 Navimow i206 AWD | 8721264220318 | …/navimow-robotgrasmaaier-i206-600m2-nrtk-vision-awd/9300000251586857/ | 550×424 |
  | M004 Mova LiDAX Ultra 800 | 6977973410621 | …/mova-robotmaaier-lidax-ultra-serie-…/9300000262912566/ | 550×269 |
  | M005 Mova LiDAX Ultra 1200 | 6977973410782 | …/mova-lidax-ultra-1200-robotmaaier-…/9300000268371191/ | 550×357 |
  | M006 Eufy E15 Solo | 0194644388737 | …/eufy-robotgrasmaaier-e15-…/9300000275806803/ | 550×489 |
  | M008 Dreame A1 Pro | 6977328063366 | …/dreame-roboticmower-a1-pro-…/9300000225519126/ | 550×348 |
  | M011 Gardena Smart Sileno Free 800 | 4066407025219 | …/gardena-smart-sileno-free-800-robotmaaier/9300000222525633/ | 550×368 |
  | M015 Navimow i210 LiDAR Pro | 8721264220455 | …/navimow-i210-lidar-pro-robotgrasmaier-…/9300000251586859/ | 550×550 |
  | M016 Navimow i205 AWD | 8721264220424 | …/segway-navimow-i205-awd-robotmaaier-…/9300000269439068/ | 550×540 |
  | M017 Navimow i220 LiDAR Pro | 8721264220486 | …/segway-navimow-i220-lidar-pro-…/9300000266952936/ | 550×497 |
  | M018 Navimow X420 | 8721264221216 | …/segway-navimow-x420e-…/9300000266952935/ | 550×392 |

  - Alle 11 gelijk aan het blad Bol: EAN, product-URL en de afbeeldings-URL van 550 px.
  - **Geen blok "bol":** M003, M007, M010 (niet op Bol), M012, M013 en M014.
  - Geen Bol-prijzen, -verkopers of -beoordelingen in de gegevens, en "bol.com" komt alleen in het blok "bol" voor.
- **Na de upload:**
  - de 17 eerste-golfpagina's: kaarten, scores en volgorde gelijk;
  - 0 Bol-sporen (`partner.bol.com`, `media.s-bol.com`, `data-rmk-bol`, "Prijs bij bol.com") op de openbare pagina's en in de Navimow-pagina;
  - `/rmk/v1/bol-status` (ingelogd): constanten_aanwezig **false**, affiliate_actief **false**, geen ronde ingepland, alle 11 modellen "nog niet opgehaald";
  - statusoverzicht: alles OK, "Bol-koppeling: uit, constanten ontbreken".

### 3. Routetest (`python3 tests/rmk-routes-test.py --na-136`, zonder inloggen): 0 fouten
| Route | GET | POST |
|---|---|---|
| /rmk/v1 | 401 | 401 |
| /rmk/v1/status | 401 | 401 |
| /rmk/v1/modellen | 401 | 401 |
| /rmk/v1/bol-status | 401 | 401 |
| /rmk/v1/noindex | 404 rest_no_route | 404 rest_no_route |
| /rmk/v1/paginas | 404 rest_no_route | 404 rest_no_route |
| /rmk/v1/seo | 404 rest_no_route | 404 rest_no_route |
| /rmk/v1/huisstijl | 404 rest_no_route | 404 rest_no_route |

Geen gegevens in de antwoorden. De bouwroutes geven 404, omdat `RMK_BOUW_ACTIVE` niet aan staat.

### 4. Hostinger-CDN en de Bol-prijzen (onderzoek; niets aan de site gedaan)
**Gemeten** (zonder inloggen, 13 oktober 12:22-12:27, elke 10 s de hub):
- De CDN **cachet de HTML**: `x-hcdn-cache-status: HIT` met `age` tot **292 s**, op randservers in Boston (bos), Istanbul (imm) en Kuala Lumpur (kul). Na 5 minuten nog steeds HIT, dus de bewaartijd is minstens 5 minuten; het maximum is niet gemeten.
- De HTML-pagina's krijgen **geen Cache-Control-header** van de site. Statische bestanden krijgen `public, max-age=604800`.
- De REST-API krijgt al `Cache-Control: no-store`, `CDN-Cache-Control: no-store` en `X-LiteSpeed-Cache-Control: no-cache` (sinds 1.3.3).
- De `litespeed_control_set_ttl` uit 1.3.6 geldt alleen voor LiteSpeed op de server, **niet voor de CDN**. `litespeed_purge_all` na een prijsronde leegt ook alleen LiteSpeed.

**Wat Hostinger erover zegt** (de sites van Hostinger zijn hier geblokkeerd; dit komt uit zoekresultaten en is dus niet zelf nagelezen):
- De CDN legen kan in hPanel alleen voor de **hele site**: Websites > Prestaties > CDN > "Flush cache"; het werkt binnen seconden. Per URL legen kan alleen in Cache Manager, en dat is de LiteSpeed-cache, niet de CDN.
- De instellingen zijn **per domein**; een uitzondering per pagina of pad is niet gevonden.
- Hostinger zegt dat HTML "in het algemeen" niet aan de rand wordt gecachet. Mijn meting laat zien dat het hier wel gebeurt.
- De Hostinger-API heeft volgens kopieën van de documentatie `DELETE https://developers.hostinger.com/api/hosting/v1/accounts/{username}/websites/{domain}/cache/clear`. Volgens die beschrijving leegt dat de servercache en, als de CDN aan staat, ook de CDN. Niet gecontroleerd tegen de officiële documentatie.
- Of de CDN `Cache-Control`/`CDN-Cache-Control` van de site volgt, is niet gedocumenteerd gevonden.

**Voorstel** (in deze volgorde):
1. **Eerst meten, voordat de schakelaar aan gaat** (kan ik doen, alleen lezen): een uur lang elke minuut de hub opvragen om de echte bewaartijd van de CDN te vinden.
   - **Bewaartijd een paar minuten:** dan is het risico klein. De Bol-regel zegt zelf "bijgewerkt om …", en een prijs staat hooguit enkele minuten langer dan 12 uur.
2. **Kortere cache voor pagina's met een Bol-regel (thema 1.3.7, klein):** op pagina's met een Bol-regel `Cache-Control: public, max-age=0, s-maxage=600` en `CDN-Cache-Control: max-age=600` meesturen, en op andere pagina's niets veranderen.
   - Of de Hostinger-CDN dat volgt, testen we na de upload met dezelfde meting.
   - Volgt de CDN het niet, dan doet het ook geen kwaad.
3. **Automatisch legen na elke prijsronde (thema 1.3.7):** na `rmk_bol_ronde` de Hostinger-API aanroepen (bovenstaand endpoint).
   - Daarvoor zijn een **API-token van Hostinger** en de gebruikersnaam van het hostingaccount nodig, als constanten in wp-config.php (`RMK_HOSTINGER_API_TOKEN`, `RMK_HOSTINGER_USERNAME`); nooit in git.
   - Dat leegt vier keer per dag de hele site-cache. Bij deze kleine site is dat geen probleem; de eerste bezoeker daarna wacht iets langer.
4. **Werkt geen van beide:** de CDN voor het hele domein uitzetten. Die pagina's kunnen niet als enige buiten de CDN. De afbeeldingen en CSS hebben er dan ook geen baat meer van. De LCP opnieuw meten; LiteSpeed op de server cachet de pagina's nog steeds.

**Stappen voor Mandy in hPanel** (namen volgens de gevonden documentatie; kunnen iets afwijken):
- **Nu niets.**
- **Bij het aanzetten van de schakelaar:** Websites > robotmaaierkompas.nl > Prestaties > CDN > "Flush cache" (hele site). Daarna leeg ik de LiteSpeed-cache via de site.
- **Voor punt 3, alleen als je kiest voor automatisch legen:** in hPanel een API-token aanmaken (Account > API; alleen rechten voor hosting/cache als dat kan) en het token en de gebruikersnaam in wp-config.php zetten. Het token nooit in een chat of e-mail. Dan maak ik 1.3.7.
- **Voor punt 4:** Prestaties > CDN > CDN uitschakelen (per domein). Zeg het vooraf, dan meet ik de LCP voor en na.

### 5. Nog te doen door Mandy voor de activering (LANCERING.md, "Bol-koppeling aanzetten")
- [ ] **Secret roteren** in het Bol-Partnerplatform (het stond in een chatbericht, Logboek rij 136).
- [ ] **Constanten in wp-config.php:** `RMK_BOL_CLIENT_ID`, `RMK_BOL_CLIENT_SECRET`, `RMK_BOL_SITE_ID` (1549381). Nog niet aanwezig (bol-status: constanten_aanwezig false).
- [ ] **Echte cron** in hPanel (Geavanceerd > Cron-taken), één van de twee:
  - elke 15 minuten `wget -q -O /dev/null "https://robotmaaierkompas.nl/wp-cron.php?doing_wp_cron"` en `define( 'DISABLE_WP_CRON', true );`, of
  - elke 6 uur `wp --path=<WordPress-map> rmk bol-ronde`.
- [ ] Daarna laat je het mij weten. Ik controleer dan `/rmk/v1/bol-status`: de eerste ronde, de uitkomst per model, en dat er nog niets op de site staat.
- [ ] **CDN:** kies uit het voorstel hierboven (eerst meten aanbevolen).
- [ ] **Schakelaar:** zeggen wanneer `RMK_AFFILIATE_ACTIVE` aan mag. Dan pas ik de teksten toe (`scripts/ronde30_affiliate_teksten.py --schrijf`), en daarna leeg je de CDN.
- [ ] **Links:** wil je nu de links vanaf de hub en pagina 1 naar de (inmiddels gepubliceerde) Navimow-pagina? Dan draai ik `scripts/ronde28_links.py --schrijf`.

## Ronde 32 (13 oktober 2026): links naar de Navimow-pagina, CDN-meting, eerste Bol-ronde, labels pagina 1
**Gepubliceerd:** alleen de twee links in stap 1 (op al gepubliceerde pagina's). `RMK_AFFILIATE_ACTIVE` niet aangezet, teksten niet toegepast. Geen thema-zip.

### 1. Links naar /segway-navimow-robotmaaier/ (13:21:38 UTC)
- `scripts/ronde28_links.py --schrijf`:
  - **hub (#10):** eerste regel onder "Meer lezen";
  - **pagina 1 (#11):** alinea direct onder "De modellen een voor een".
  - Tekst: "Alle Segway Navimow-modellen die nu nieuw te koop zijn, met kosten: zie Segway Navimow robotmaaier." Beide pagina's zijn gepubliceerd gebleven.
- **Gecontroleerd:**
  - De ruwe inhoud vóór en na vergeleken: op #10 alleen die ene regel, op #11 die ene alinea (plus stap 4). Titel en meta gelijk.
  - Openbaar (met cacheparameter): de regel en `href="/segway-navimow-robotmaaier/"` staan op beide pagina's. Het doel geeft 200.
  - Kaarten, scorecellen en tabelrijen van de hub en pagina 1 zijn gelijk aan ronde 31.
  - Op / en de auteurspagina verandert alleen de datum in "Onlangs bijgewerkt".

### 4. Pagina 1 (#11) (13:21:44 UTC)
- `scripts/ronde32_upload.py --schrijf`: de **16 app-bronnen** (App Store en Google Play) hebben nu het label **"Appwinkel"** in plaats van "Handleiding". Verder niets veranderd (gecontroleerd met de omgekeerde vervanging).
- **"In onze functiescore staat dit model bovenaan":** was al gedaan in ronde 29. De analyse van M002 in de modelgegevens zegt "scoort dit model hoog (92,7)", en op pagina 1 en de hub staat "bovenaan" nergens meer.
  - Alleen de Navimow-pagina toont het nog, bij **M015** (i210 LiDAR Pro, 96,4). Daar klopt het; niet gewijzigd.

### 2. CDN-meting (13:12-14:12 UTC, elke minuut de hub en pagina 1, alleen lezen; 122 metingen)
- **Alles HTTP 200.** Hub: 43 keer HIT en 18 keer MISS op de CDN; pagina 1: 40 HIT, 21 MISS.
  - 13 randservers in Boston, Istanbul, Tokio en San Francisco.
  - Geen `Cache-Control` op de HTML.
  - **0 Bol-sporen** en geen Bol-regel (die bestaat nog niet).
- **Maximale bewaartijd:** de CDN serveerde de HTML tot **`age` 3140 s (52 minuten)** als HIT. Na de bekende wijziging was het maximum 2879 s (48 minuten, kopie van 13:23 nog op 14:11).
  - Binnen het meetuur is **geen enkele verlooptijd** gezien: de kopieën blijven staan tot ze worden vervangen. De echte bovengrens is dus langer dan 52 minuten en onbekend.
  - `age` loopt gelijk op met de tijd sinds de pagina opnieuw is opgebouwd (bij LiteSpeed). Het is de leeftijd van de kopie, niet alleen de tijd op de rand.
- **Gedrag bij de bekende wijziging (13:21:38-13:21:44):**
  - vanaf de eerste meting erna (13:22:20) gaf **elk antwoord de nieuwe versie** met de link, op alle randservers;
  - ook servers die om 13:21 nog de oude versie als HIT gaven (bos-edge8, imm-edge5);
  - **geen enkele keer de oude versie na de wijziging.**
  - Opslaan in WordPress leegt dus (via LiteSpeed) ook de kopieën op de Hostinger-CDN van die pagina.
- **Gevolg voor de Bol-prijzen:**
  - Zonder legen zou een pagina met Bol-regel minstens een uur, waarschijnlijk veel langer, de oude prijs tonen.
  - Met legen verdwijnt de oude versie wel meteen. De prijsronde roept na elke ronde `litespeed_purge_all` aan. Of dát ook de CDN leegt, is niet gemeten (opslaan van een pagina wel).
  - **Te controleren bij de eerste geslaagde ronde:** de tijd in de Bol-regel op de openbare pagina moet direct na de ronde de nieuwe tijd zijn. Dat kan ik meten zodra de schakelaar aan staat, of eerder op een testpagina.
  - **Restrisico:** valt de prijstaak weg (geen cron, geen ronde), dan wordt er niet geleegd, en kan een prijs na 12 uur nog op de CDN staan. Voorstel voor 1.3.7: bij het verlopen van een prijs (12 uur na de ronde) zelf de cache legen met een eenmalige geplande taak. Klein; nog niet gebouwd.

### 3. Eerste Bol-ronde (constanten door Mandy gezet)
- **`/rmk/v1/bol-status` (ingelogd):** constanten_aanwezig **true**, affiliate_actief **false**.
- **Eerste ronde: 13:15:06-13:15:07 UTC**, 11 verzoeken.
  - **Alle 11 modellen "fout: Token: HTTP 401"**: login.bol.com weigert de inloggegevens bij het ophalen van het token. 0 aanbiedingen, 0 verkopers, 0 geen-aanbod.
  - Er is dus nog niets opgehaald. Het log bevat geen sleutels of tokens.
- **Volgende ronde:** 19:13 UTC (vier keer per dag). Of er een echte cron staat, is van buiten niet te zien. Deze ronde is gestart door een bezoek (WP-Cron); de meting deed elke minuut een bezoek.
- **Statusoverzicht:** "Bol-koppeling: constanten aanwezig, Bol-regel verborgen" en "Bol-prijstaak draait": OK.
- **Geen Bol-regel op de site:** 0 Bol-sporen in alle 122 metingen. Ook na de ronde is de kaart gelijk aan 1.3.5.

### Om op te letten (voor Mandy)
- **Token 401:** controleer in wp-config.php `RMK_BOL_CLIENT_ID` en `RMK_BOL_CLIENT_SECRET`:
  - precies zoals in het Partnerplatform (Open API), zonder spaties of regeleinde binnen de aanhalingstekens;
  - bij een geroteerd secret het **nieuwe** secret.
  - Daarna draait de volgende ronde (19:13 UTC) vanzelf, of eerder met `wp rmk bol-ronde` (WP-CLI). Ik kijk dan opnieuw in bol-status.
- **Tijdzone van de site staat op UTC** (Instellingen > Algemeen: geen tijdzone). De Bol-regel zegt "bijgewerkt om HH:MM" in de tijd van de site, dus nu twee uur te vroeg voor Nederland.
  - **Vóór het aanzetten:** Instellingen > Algemeen > Tijdzone op "Amsterdam" zetten.
  - Dat verandert ook de tijden in het statusoverzicht en in bol-status. De datums op de pagina's blijven gelijk, op een wijziging rond middernacht na.
- **Verbetering voor 1.3.7 (klein, nog niet gebouwd):** na een mislukt token stopt de ronde nu niet. Hij probeert per model opnieuw een token (11 keer per ronde). Beter: na de eerste tokenfout stoppen.

### Nog te doen
- [ ] Mandy: Client ID en secret in wp-config.php controleren (401); de tijdzone op Amsterdam zetten.
- [ ] Claude: na de volgende ronde bol-status bekijken (aanbiedingen, verkopers, fouten).
- [ ] Bij de eerste geslaagde ronde met de schakelaar aan: meten of de CDN de nieuwe prijs meteen toont.
- [ ] Besluit over 1.3.7: cache legen bij het verlopen van een prijs; stoppen na een tokenfout.

## Ronde 33 (13 oktober 2026): bol-status na de nieuwe sleutels, thema 1.3.7 (prijs uit een niet-gecachete route)

### 1. Bol-status (ingelogd, 17:13 UTC)
- **Nog geen ronde na de update.** De laatste ronde is nog die van **13:15 UTC**: 11 verzoeken, alle 11 modellen "fout: Token: HTTP 401", 0 aanbiedingen.
  - Constanten aanwezig: true; affiliate_actief: false; volgende ronde: "2026-10-13 19:13".
  - Of de nieuwe sleutels werken, is dus nog niet te zien: er is sinds de update geen token gevraagd.
- **Tijdzone:** de REST-instellingen geven `timezone` nog leeg, en de tijden in bol-status zijn dezelfde als vóór de wijziging (13:15, 19:13). Met Amsterdam zou dat 15:15 en 21:13 zijn. De nieuwe tijdzone lijkt dus nog niet opgeslagen (of een UTC-verschuiving is gekozen in plaats van de stad).

### Checklist 401 (voor Mandy, zonder aannames over de waarden)
1. In wp-config.php staan `RMK_BOL_CLIENT_ID` en `RMK_BOL_CLIENT_SECRET` precies zoals in het Partnerplatform (Open API): geen spatie of regeleinde binnen de aanhalingstekens, gewone rechte aanhalingstekens.
2. Het secret is het **nieuwe** (na het roteren), niet het oude.
3. De constanten staan boven de regel `/* That's all, stop editing! */` en er staat geen tweede `define` van dezelfde naam.
4. Na 1.3.7: één ronde starten (POST `/wp-json/rmk/v1/bol-ronde`, ingelogd), of wachten op de volgende geplande ronde. Daarna bol-status bekijken.
5. Tijdzone: Instellingen > Algemeen > Tijdzone "Amsterdam" kiezen en op **Wijzigingen opslaan** klikken.

### 2. Thema 1.3.7
- **(a) Prijs niet meer in de HTML.** De Bol-regel in de HTML bevat alleen de knop, de bronregel en een leeg, verborgen prijsvak (`data-rmk-bol-prijs hidden`).
  - rmk.js haalt bij het laden `GET /wp-json/rmk/v1/bol-prijs?modellen=…` op (één verzoek per pagina, `cache: 'no-store'`, zonder cookies) en vult het vak met textContent: "**X euro**. Prijs bij bol.com, bijgewerkt om HH:MM[, via een partner van bol.com]."
  - De route is publiek en geeft alleen wat al op de site mag staan: status, model, EAN, prijs, prijs_tekst, verkoper, partner, tijd, tijd_tekst, geldig_tot. Geen links met site-ID, geen tokens, geen sleutels. Maximaal 30 model-ID's (`M` + 3-4 cijfers).
  - Headers via inc/techniek.php (alle /wp-json/): `Cache-Control: no-store, no-cache, private, max-age=0`, `CDN-Cache-Control: no-store`, `Surrogate-Control: no-store`, LiteSpeed no-cache.
  - Zonder JavaScript, bij een fout of bij een verlopen prijs (`geldig_tot` voorbij) blijft alleen de knop. Bij "geen aanbod" verdwijnt de hele regel.
  - Met de schakelaar uit: geen Bol-regel en geen `bolPrijsUrl` in de configuratie; de route geeft dan een lege lijst.
  - Daarmee is het CDN-probleem uit ronde 32 (HTML > 52 minuten op de CDN) voor de prijs opgelost; een oude HTML-kopie bevat geen prijs meer.
- **(b) Stoppen na de eerste tokenfout.** De ronde vraagt eerst één token. Mislukt dat, dan stopt de ronde (1 verzoek in plaats van 11), blijft de vorige uitkomst per model staan, en meldt bol-status `gestopt: true` met "Gestopt na de eerste tokenfout (…). Geen aanbiedingen opgehaald; controleer RMK_BOL_CLIENT_ID en RMK_BOL_CLIENT_SECRET." Ook een tokenfout halverwege (vernieuwen) stopt de ronde.
- **(c) Beheerroute** `POST /wp-json/rmk/v1/bol-ronde`: alleen `manage_options`, nooit gecachet; start één ronde en geeft het rondelog terug (aantallen en melding, geen sleutels).
- **(d) Routetest** `tests/rmk-routes-test.py`: alle rmk-routes zonder inloggen 401/404 en zonder gegevens, behalve GET bol-prijs: die mag 200 geven, maar alleen met de toegestane velden, zonder verboden tekst (partner.bol.com, secret, token, …) en met no-store in Cache-Control én CDN-Cache-Control. Nieuwe vlag `--na-137` (bol-prijs 200, POST bol-ronde 401). Live op 1.3.6: 0 fouten.
- Versie 1.3.7 in robotmaaierkompas-setup.php, style.css en README.

### 3. Tests (niets gepubliceerd; RMK_AFFILIATE_ACTIVE niet aangezet; teksten niet toegepast)
- **`php tests/bol-test.php`: 59 OK, alles geslaagd.** Nagebootst: bol zelf, partner, geen aanbod, fout (500), verlopen token (vernieuwen), geweigerd token (stopt na 1 verzoek, store blijft), verlopen prijs, schakelaar uit en aan, beheerroute start een ronde, geen prijs in de HTML.
- **Browser (Chromium, statische kopie van de live pagina's met de 1.3.7-weergave, nagebootste prijsroute), pagina 1:**

  | Scenario | Uitkomst |
  |---|---|
  | ok | 5 regels met prijs, M011 "via een partner van bol.com", M005 (fout in de ronde) alleen de knop; 1 verzoek |
  | geen aanbod M005 | regel M005 verborgen, de rest met prijs |
  | route geeft 500 | alle 6 alleen de knop, 0 JavaScript-fouten |
  | prijzen verlopen | alle 6 alleen de knop |
  | zonder JavaScript | alle 6 alleen de knop |
  | schakelaar uit | 0 Bol-regels, 0 verzoeken naar de route |
- **Breedtes 360, 390, 768, 1024, 1440 px** (pagina 1, hub, home, kosten): nergens horizontaal scrollen, 0 fouten; pagina 1 6 regels (5 met prijs), hub 4 (3 met prijs).
- **LCP** (zelfde opzet als ronde 22/30: mobiel, 150 ms, 1,6 Mbit/s, processor 4× trager, mediaan van 3; prijsroute met 300 ms vertraging):

  | Pagina | 1.3.6, Bol aan | 1.3.7, Bol aan | LCP-element |
  |---|---|---|---|
  | Home | 1,16 s | 1,11 s | hero-afbeelding |
  | Pagina 1 (zonder draad) | 0,47 s | 0,52 s | H1 |
  | Pagina 12 (kosten) | 0,32 s | 0,31 s | H1 |

  Binnen de meetruis; de prijs komt later binnen maar is nooit het LCP-element.
- PHP-lint van alle bestanden en `node --check rmk.js`: geen fouten. Zip gecontroleerd: alleen de plaatsaanduiding `'…'` bij de constanten, geen xlsx en geen tekstwijzigingen-md.

### Na de upload van 1.3.7 (Claude)
1. `python3 tests/rmk-routes-test.py --na-136 --na-137` (verwacht 0 fouten; controleert ook de no-store-headers van bol-prijs op de CDN).
2. Ingelogd POST `/rmk/v1/bol-ronde`, dan `/rmk/v1/bol-status`: werken de nieuwe sleutels (aanbiedingen, verkopers), of "gestopt na de eerste tokenfout"?
3. Met de schakelaar nog uit blijft de site gelijk: geen Bol-regel, geen verzoek naar de prijsroute.

### Nog te doen
- [ ] Mandy: 1.3.7 uploaden; de checklist hierboven bij een nieuwe 401; tijdzone opslaan.
- [ ] Claude: na de upload de drie stappen hierboven.
- [ ] Schakelaar en teksten (ronde30_affiliate_teksten.py) pas op Mandy's woord.

## Ronde 34 (13 oktober 2026): na de upload van 1.3.7, eerste ronde via de beheerroute

Tijden in Amsterdamse tijd. Niets gepubliceerd; RMK_AFFILIATE_ACTIVE niet aangezet; teksten niet toegepast.

### 1. Controles
- **Actief thema 1.3.7**; tijdzone van de site nu `Europe/Amsterdam` (de tijden in bol-status zijn mee verschoven: de ronde van 13:15 UTC staat nu als 15:15).
- **`python3 tests/rmk-routes-test.py --na-136 --na-137`: 0 fouten.**
  - Alle rmk-routes zonder inloggen 401 (`rest_forbidden`) of, voor noindex/paginas/seo/huisstijl, 404 `rest_no_route`.
  - GET `/rmk/v1/bol-prijs`: 200 met 0 modellen (schakelaar uit), `Cache-Control: no-store, no-cache, private, max-age=0`, CDN `DYNAMIC` (niet gecachet).
  - POST `/rmk/v1/bol-ronde` zonder inloggen: 401.

### 2. Eén ronde via POST /rmk/v1/bol-ronde (ingelogd, 19:24:21)
- **Token: HTTP 401.** De ronde **stopte na 1 verzoek** (het tokenverzoek), zoals bedoeld in 1.3.7: "Gestopt na de eerste tokenfout (Token: HTTP 401). Geen aanbiedingen opgehaald; controleer RMK_BOL_CLIENT_ID en RMK_BOL_CLIENT_SECRET."
- **Per model:** geen aanbod en geen verkoper opgehaald. Alle 11 (M001, M002, M004, M005, M006, M008, M011, M015-M018) houden de uitkomst van de vorige ronde (15:15): "fout: Token: HTTP 401", niet op de site.
- Constanten aanwezig: true; affiliate_actief: false; volgende geplande ronde: 21:13.
- Het antwoord en bol-status bevatten geen sleutels of tokens.

### 3. Geen Bol-regel op de site (schakelaar uit)
- Alle 18 openbare adressen (home en 17 pagina's), elk twee keer (gewoon en met een extra parameter om de CDN-kopie te omzeilen): HTTP 200, thema 1.3.7.
- **0 keer** `data-rmk-bol`, `rmk-offer--bol`, "Bekijk bij bol.com", `partner.bol.com`, `media.s-bol.com`, `bolPrijsUrl` of `bol-prijs`. Ook geen advertentie-regel in `<main>`; `rmk-affnote` komt alleen voor als CSS-klasse in de inline stijl.

### Checklist 401 (bijgewerkt; tijdzone en constanten zijn al gecontroleerd)
1. Staan de waarden tussen **dubbele** aanhalingstekens, zet ze dan tussen **enkele**: binnen dubbele aanhalingstekens vervangt PHP een `$` met wat erop volgt.
2. Client ID en secret komen uit **hetzelfde, actieve sleutelpaar**, aangemaakt voor de Open API (Marketing Catalog) in het Partnerplatform van het account met de site-ID. Na roteren of een nieuw paar: beide waarden van het nieuwe paar.
3. Gelijk aan het Partnerplatform: geen spatie, tab of regeleinde vóór of na de waarde binnen de aanhalingstekens; niets weggevallen bij kopiëren.
4. Om te scheiden of het aan de sleutels of aan de site ligt: laat het onderzoeksvenster (dat de sleutels mag zien) met dezelfde waarden één tokenverzoek doen. Lukt dat daar wel, dan ligt het aan de site; zeg het mij.
5. Daarna: zeg het, dan start ik één ronde via de beheerroute (of wacht op 21:13) en kijk in bol-status.

### Nog te doen
- [ ] Mandy: checklist 401.
- [ ] Claude: daarna één ronde starten en bol-status bekijken.
- [ ] Schakelaar en teksten pas op Mandy's woord.

## Ronde 35 (13 oktober 2026): eerste geslaagde Bol-ronde

Tijden in Amsterdamse tijd. Niets gepubliceerd; RMK_AFFILIATE_ACTIVE niet aangezet; teksten niet toegepast.

### 1. Ronde via POST /rmk/v1/bol-ronde (ingelogd, 19:29:59-19:30:03)
- **Token geslaagd.** 12 verzoeken (1 token + 11 aanbiedingen), niet gestopt, geen melding.
- **8 met aanbod, 3 zonder aanbod, 0 ongeldig, 0 fout.** Geldig tot 14 oktober 07:29/07:30 (12 uur).

  | Model | Uitkomst | Prijs | Verkoper |
  |---|---|---|---|
  | M001 Segway Navimow i105E | aanbod | 799 | bol.com |
  | M002 Segway Navimow i206 AWD | aanbod | 899 | bol.com |
  | M004 Mova LiDAX Ultra 800 | geen aanbod (404 "Unable to find offer") | – | – |
  | M005 Mova LiDAX Ultra 1200 | aanbod | 763 | bol.com |
  | M006 Eufy E15 Solo | aanbod | 824 | bol.com |
  | M008 Dreame A1 Pro | aanbod | 719 | bol.com |
  | M011 Gardena Smart Sileno Free 800 | aanbod | 799,99 | JGStore.nl (partner van bol.com) |
  | M015 Segway Navimow i210 LiDAR Pro | geen aanbod (404) | – | – |
  | M016 Segway Navimow i205 AWD | geen aanbod (404) | – | – |
  | M017 Segway Navimow i220 LiDAR Pro | aanbod | 2.439 | bol.com |
  | M018 Segway Navimow X420 | aanbod | 2.906 | bol.com |

- Alle modellen `op_de_site: false` (schakelaar uit). Constanten aanwezig; affiliate_actief false; volgende geplande ronde 21:13.
- Antwoord en bol-status bevatten geen sleutels of tokens.

### 2. Niets op de site
- 18 openbare adressen, elk twee keer (gewoon en langs de CDN-kopie): **0** Bol-regels, knoppen, `partner.bol.com`, `media.s-bol.com`, `bolPrijsUrl`, prijsteksten of verkopersnamen; geen advertentie-regel in `<main>`.
- Publieke prijsroute GET `/rmk/v1/bol-prijs`: 200 met **0 modellen** (schakelaar uit), no-store, CDN `DYNAMIC`.
- Routetest `--na-136 --na-137`: 0 fouten.

### Nog te doen
- [ ] Mandy: besluit over de schakelaar. Bij aan: tegelijk `scripts/ronde30_affiliate_teksten.py --schrijf` en de CDN-meting uit ronde 32 (prijs direct zichtbaar).
- [ ] Ter info: M004, M015 en M016 hebben nu geen aanbod bij bol.com; met de schakelaar aan krijgen die kaarten geen Bol-regel.

## Ronde 36 (13-14 oktober 2026): activering voorbereid, controle van de geplande Bol-rondes

Tijden in Amsterdamse tijd. Niets gepubliceerd; RMK_AFFILIATE_ACTIVE niet aangezet; teksten niet toegepast; geen script met `--schrijf` gedraaid.

### 1. Activering voorbereid (niet uitgevoerd)
- **`scripts/affiliate_teksten_lib.py`** (nieuw): alle oude en nieuwe teksten op één plek, plus zoeken/vervangen en schrijven.
  - Nieuwe teksten letterlijk uit tekstwijzigingen-affiliate-live.md (automatisch vergeleken: alle paginateksten komen overeen; het md-bestand staat niet in de repository).
  - Oude teksten zoals ze nu live staan (#81 eerste alinea, #82 punt "Winkels en affiliatenetwerken", #83 tabelrij letterlijk overgenomen).
  - Elke stap zoekt zijn tekst; niet precies één keer gevonden → melding en **niets geschreven**. Al toegepast → "al gedaan" (nogmaals draaien verandert niets).
- **`scripts/ronde30_affiliate_teksten.py`** (herschreven): punten 1-8 uit het md-bestand (#81, #77, #80, #76, footer, #82, #83, advertentie-tekst).
  - Proefdraai nu: **geen meldingen**, alle 8 "Was"-teksten precies één keer gevonden; thema 1.3.7; advertentie-tekst nu leeg.
  - Met `--schrijf`: eerst een volledige kopie van de zeven teksten en de instelling in `backups/` (niet in git), dan alleen `content` sturen (pagina's houden hun status), en per pagina controleren dat de inhoud is zoals bedoeld.
- **`scripts/ronde30_affiliate_terug.py`** (nieuw): zet de oude teksten terug en maakt de advertentie-tekst leeg; vervangt alleen de nieuwe tekststukken, andere wijzigingen blijven. Noodgeval: `--backup <kopie>` zet de volledige inhoud uit de kopie terug.
  - Proefdraai nu: alles "al gedaan" (de oude teksten staan er).
  - **Heen-en-terugtest in het geheugen** op de live inhoud: aanzetten en daarna terugdraaien geeft **exact** de huidige inhoud van alle zeven teksten (ook de links naar de affiliate-melding); twee keer aanzetten of twee keer terugdraaien verandert niets.
- **`scripts/bol_regel_controle.py`** (nieuw, alleen lezen): per model de uitkomst van de laatste ronde, of de Bol-regel met de schakelaar aan zichtbaar zou zijn, wat de publieke prijsroute geeft, op welke pagina's de kaart staat en waar nu een Bol-regel staat. Van elke gevonden link alleen de **vorm** (`https://partner.bol.com/click/click?p=2&t=url&s=<SITE_ID>&f=api&url=https://www.bol.com/nl/nl/p/…&name=<modelnaam>&subid=<paginaslug>`), plus `rel="sponsored nofollow"` en de bronregel. **Volgt geen link**; de site-ID wordt nooit getoond.
  - Getest op de 1.3.7-weergave uit ronde 33 (6 regels, alle vormen goed) en op een foute link (verkeerde subid en url-host worden gemeld).
  - Live nu (schakelaar uit): **0 Bol-regels op 18 adressen, prijsroute leeg, geen fouten.** Met de schakelaar aan zouden er Bol-regels komen bij M001, M002, M005, M006, M008, M011, M017, M018; niet bij M004, M015, M016 (geen aanbod).

### Volgorde bij het aanzetten (pas op Mandy's woord)
1. Mandy: `define( 'RMK_AFFILIATE_ACTIVE', true );` in wp-config.php.
2. Claude: `python3 scripts/ronde30_affiliate_teksten.py` (proefdraai, geen meldingen?) en dan `--schrijf`.
3. LiteSpeed-cache en CDN legen; `python3 scripts/bol_regel_controle.py` (verwacht: Bol-regels precies op de kaarten van de 8 modellen met aanbod, alle links in de juiste vorm, 0 fouten).
4. **Terug:** Mandy haalt de regel `RMK_AFFILIATE_ACTIVE` weg; Claude draait `python3 scripts/ronde30_affiliate_terug.py --schrijf`; cache legen; controle opnieuw (0 Bol-regels).

### 2. Controle geplande rondes (uitgevoerd vrijdag 16 oktober, 21:23)
- **De geplande controles van 13 en 14 oktober (21:45, 03:45, 09:45) zijn niet op tijd uitgevoerd**: deze werksessie lag stil en kreeg ze pas op 16 oktober 21:22. Tussenstanden zijn daardoor niet vastgelegd.
- **bol-status bij aankomst (21:23:00):** laatste ronde nog steeds de handmatige van **13 oktober 19:29:59-19:30:03**; volgende ronde "**13 oktober 21:13**", dus ruim drie dagen te laat. Statusoverzicht: "Bol-prijstaak draait (laatste ronde minder dan 7 uur geleden)": **niet OK**.
- **Conclusie: de rondes van 13 oktober 21:13 en alle daarna (14, 15 en 16 oktober, vier per dag) zijn overgeslagen.** De prijzen waren vanaf 14 oktober 07:30 verlopen (met de schakelaar aan hadden de kaarten alleen de knop getoond).
  - Waarschijnlijke oorzaak: WP-Cron start alleen als een bezoek PHP laat draaien. De pagina's komen uit de LiteSpeed-cache en de CDN, dus gewone bezoeken starten de taak niet (of `DISABLE_WP_CRON` staat aan zonder echte cron). Van buiten niet te onderscheiden.
- **Na een aanroep van `wp-cron.php` (21:23)** startte de achterstallige ronde meteen: **21:23:21-21:23:22, 12 verzoeken, token geslaagd, 8 aanbod, 3 geen aanbod, 0 fout**; volgende ronde 17 oktober 03:13. Die aanroep is precies wat de cron in hPanel moet doen.

  | Model | Prijs | Verkoper | Verschil met 13-10 |
  |---|---|---|---|
  | M001 Segway Navimow i105E | 799 | bol.com | gelijk |
  | M002 Segway Navimow i206 AWD | 899 | bol.com | gelijk |
  | M004 Mova LiDAX Ultra 800 | geen aanbod | – | gelijk |
  | M005 Mova LiDAX Ultra 1200 | 763 | bol.com | gelijk |
  | M006 Eufy E15 Solo | 814 | Startbuy.eu (partner) | was 824 bij bol.com |
  | M008 Dreame A1 Pro | 719 | bol.com | gelijk |
  | M011 Gardena Smart Sileno Free 800 | 633 | bol.com | was 799,99 bij JGStore.nl (partner) |
  | M015 Segway Navimow i210 LiDAR Pro | geen aanbod | – | gelijk |
  | M016 Segway Navimow i205 AWD | geen aanbod | – | gelijk |
  | M017 Segway Navimow i220 LiDAR Pro | 2.379 | bol.com | was 2.439 |
  | M018 Segway Navimow X420 | 2.759 | bol.com | was 2.906 |

- **Niets van Bol op de site:** `scripts/bol_regel_controle.py`: schakelaar uit, 0 Bol-regels op 18 openbare adressen, publieke prijsroute leeg, geen fouten; alle modellen `op_de_site: false`.

### Wat Mandy met de cron moet doen (vóór het aanzetten)
1. hPanel > Geavanceerd > **Cron-taken**, een nieuwe taak **elke 15 minuten** (LANCERING.md stap 3), één van beide:
   - `wget -q -O /dev/null "https://robotmaaierkompas.nl/wp-cron.php?doing_wp_cron"`, en in wp-config.php `define( 'DISABLE_WP_CRON', true );` (zodat bezoeken het niet meer hoeven te doen); of
   - elke 6 uur `wp --path=<map van WordPress> rmk bol-ronde` (als WP-CLI beschikbaar is).
2. Staat `DISABLE_WP_CRON` al in wp-config.php zonder zo'n taak, dan is dat de oorzaak: de taak toevoegen.
3. Daarna controleer ik na twee geplande rondes (bijvoorbeeld 03:13 en 09:13) of bol-status ze laat zien en het statusoverzicht weer OK is.

### Nog te doen
- [ ] Mandy: echte cron in hPanel.
- [ ] Claude: daarna twee rondes controleren. De schakelaar pas aan als de rondes vanzelf draaien.

## Ronde 37 (16-17 oktober 2026): rondes na het corrigeren van de cron

Tijden in Amsterdamse tijd. Mandy: cron in hPanel elke 15 minuten op `wp-cron.php`, `DISABLE_WP_CRON` gezet. Niets gepubliceerd; RMK_AFFILIATE_ACTIVE niet aangezet; teksten niet toegepast.

### Eerste lezing (16 oktober 21:47)
- **Nog geen geplande ronde na het instellen van de cron.** Laatste ronde is nog die van **21:23:21** (door mijn aanroep van `wp-cron.php` in ronde 36, niet door de cron): 8 aanbod, 3 geen aanbod, 0 fout. Volgende geplande ronde: **17 oktober 03:13**.
- Statusoverzicht "Bol-prijstaak draait": OK. (Kleine onvolkomenheid in het thema: de info-tekst zegt ook bij OK "Te oud: stel een echte cron in"; alleen tekst, niet aangepast.)
- Controles ingepland om 03:35 en 09:35, zonder zelf een ronde te starten of `wp-cron.php` aan te roepen.

### Controle 1 (17 oktober 03:36, op tijd)
- **Geplande ronde vanzelf gedraaid: 03:15:02-03:15:04** (gepland 03:13; de cron van elk kwartier pakte hem op). Niet door mij gestart; geen `wp-cron.php` aangeroepen.
- 12 verzoeken, token geslaagd, **8 aanbod, 3 geen aanbod, 0 fout**, niet gestopt. Volgende: 09:13.
- Per model gelijk aan 16-10 21:23: M001 799, M002 899, M005 763, M008 719, M011 633, M017 2.379, M018 2.759 (bol.com); M006 814 (Startbuy.eu, partner); M004, M015, M016 geen aanbod.

### Controle 2 (17 oktober 09:36, op tijd) en conclusie
- **Geplande ronde vanzelf gedraaid: 09:15:03-09:15:04** (gepland 09:13). Niet door mij gestart; geen `wp-cron.php` aangeroepen. 12 verzoeken, token geslaagd, **8 aanbod, 3 geen aanbod, 0 fout**. Volgende: 15:13. Statusoverzicht "Bol-prijstaak draait": OK.
- **Twee geplande rondes achter elkaar vanzelf gedraaid: 03:15 en 09:15**, elk ongeveer 2 minuten na het geplande tijdstip (de cron draait elk kwartier). Geen ronde overgeslagen; beide controles op tijd uitgevoerd.
- **Per model in beide rondes gelijk** (ook gelijk aan 16-10 21:23): M001 799, M002 899, M005 763, M008 719, M011 633, M017 2.379, M018 2.759 bij bol.com; M006 814 bij Startbuy.eu (partner); M004, M015, M016 geen aanbod. Geen verschillen.
- **Niets van Bol op de site:** `scripts/bol_regel_controle.py`: schakelaar uit, 0 Bol-regels op 18 openbare adressen, publieke prijsroute leeg, geen fouten.
- De cron werkt. Volgende stap (alleen op Mandy's woord): de schakelaar aan en de teksten toepassen volgens de volgorde in ronde 36.

### Herbevestiging op verzoek (17 oktober 12:12)
- bol-status nu: laatste ronde **09:15** (8 aanbod, 3 geen aanbod, 0 fout, 12 verzoeken), volgende 15:13; statusoverzicht OK. Dit klopt met de vastgelegde lezingen van 03:36 (ronde **03:15**) en 09:36 (ronde **09:15**).
- bol-status bewaart alleen de laatste ronde; de ronde van 03:15 is bevestigd via de lezing van 03:36. Tussen 03:15 en 09:15 was geen andere ronde gepland, dus niets overgeslagen.
- Per model ongewijzigd (zie controle 2). `scripts/bol_regel_controle.py`: 0 Bol-regels op 18 adressen, prijsroute leeg, geen fouten.

## Ronde 38 (17 oktober 2026): schakelaar aan, controle vóór de teksten (gestopt bij afwijking)

Tijden in Amsterdamse tijd. Mandy: `RMK_AFFILIATE_ACTIVE` aan. Stap 2 (teksten) en stap 3 **niet** uitgevoerd; niets geschreven op de site.

### 1. Controle per model (12:24)
- **Afwijking:** `scripts/bol_regel_controle.py` op de gewone adressen: schakelaar **aan**, publieke prijsroute geeft de prijzen, maar **0 Bol-regels** op 18 adressen → 8 fouten (kaarten van M001, M002, M005, M006, M008, M011, M017, M018 zonder Bol-regel).
- **Oorzaak:** de pagina's komen nog uit de **LiteSpeed-cache** van vóór het aanzetten (`x-litespeed-cache: hit`, geen `data-rmk-bol`, geen `bolPrijsUrl`). Dezelfde pagina met een extra parameter (`?rmkvers=…`, `x-litespeed-cache: miss`) heeft wél 6 Bol-regels en de advertentie-regel. De cache is na het aanzetten niet geleegd (LANCERING stap 6).
- **Verse weergave (alleen lezen, met extra parameter, links niet gevolgd): alles goed, 0 fouten.**
  - **14 Bol-regels**: precies op de kaarten van de 8 modellen met aanbod (hub 4, pagina 1 6, Navimow-pagina 4). **M004, M015, M016 geen Bol-regel.**
  - Elke link: `https://partner.bol.com/click/click?p=2&t=url&s=<SITE_ID>&f=api&url=https://www.bol.com/nl/nl/p/…&name=<modelnaam>&subid=<paginaslug>`, overal dezelfde (numerieke) site-ID, `rel="sponsored nofollow"`, bronregel "Je gaat naar bol.com. Bron: bol.com.".
  - **Prijs uit de route** (1 verzoek naar `/rmk/v1/bol-prijs` per pagina), bijvoorbeeld "899 euro. Prijs bij bol.com, bijgewerkt om 09:15."; **M006: "814 euro. Prijs bij bol.com, bijgewerkt om 09:15, via een partner van bol.com."**
  - Advertentie-regel boven de eerste Bol-knop: nog de standaardtekst van het thema ("Advertentie: via deze knoppen krijgen wij mogelijk een commissie. …"); de tekst uit het md-bestand komt pas met stap 2.
  - 390 en 1440 px: geen horizontaal scrollen, 0 JavaScript-fouten. Foto's: `img` met de oorspronkelijke URL op media.s-bol.com; laden kon niet in de sandbox (die host is daar geblokkeerd), dus de foto zelf is niet visueel gecontroleerd.

### Wat nodig is om verder te gaan
1. Mandy (of na akkoord ik): **LiteSpeed-cache legen** (LiteSpeed Cache > Alles legen) en **CDN legen** (hPanel > Prestaties > CDN > Cache legen).
2. Daarna opnieuw `scripts/bol_regel_controle.py` op de gewone adressen (verwacht: 14 Bol-regels, 0 fouten), en pas dan stap 2 (teksten) en stap 3.

## Ronde 39 (17 oktober 2026): Bol-regels live, affiliateteksten toegepast

Tijden in Amsterdamse tijd. Mandy: LiteSpeed- en CDN-cache geleegd na het aanzetten van `RMK_AFFILIATE_ACTIVE`.

### 1. Controle per model op de gewone adressen (12:35, zonder cache-omzeiling)
- `scripts/bol_regel_controle.py`: **14 Bol-regels, 0 fouten**: hub 4, pagina 1 6, Navimow-pagina 4, precies op de kaarten van M001, M002, M005, M006, M008, M011, M017, M018. **M004, M015, M016 geen Bol-regel.**
- Elke link `https://partner.bol.com/click/click?p=2&t=url&s=<SITE_ID>&f=api&url=https://www.bol.com/nl/nl/p/…&name=<modelnaam>&subid=<paginaslug>`, één numerieke site-ID, `rel="sponsored nofollow"`, bronregel aanwezig. Links niet gevolgd.

### 2. Affiliateteksten (12:36)
- `scripts/ronde30_affiliate_teksten.py` proefdraai: **geen meldingen**. Daarna `--schrijf`:
  - #76, #77, #80, #81, #82, #83 opgeslagen (status publish blijft publish; inhoud telkens zoals bedoeld), footer opgeslagen, `rmk_advertentie_tekst` = "Advertentie: via deze knoppen naar bol.com krijgen wij mogelijk een commissie. Dat verandert de score niet."
  - Kopie van de oude teksten: `backups/affiliate-voor-20261017-103623.json` (niet in git, alleen in deze werkomgeving; `ronde30_affiliate_terug.py` werkt ook zonder deze kopie).
- **Controle op alle 18 adressen** (tekst zonder HTML, verse weergave én gewone adressen):
  - "Op dit moment verdienen we niets": **0 keer**, op geen enkele pagina.
  - Nieuwe footer ("Wij kunnen een commissie ontvangen bij aankopen via links naar bol.com.") op **18 van 18**.
  - Nieuwe zinnen op hun pagina: affiliate-melding (eerste alinea en slotalinea), over-ons, colofon, hoe-we-beoordelen ("…volgt de score, niet de commissie."), privacy (cookie van bol.com), cookies (rij "Cookies van bol.com na een klik").
  - Advertentie-regel met de nieuwe tekst en bronvermelding "Je gaat naar bol.com. Bron: bol.com." op de 3 pagina's met Bol-regels (hub, pagina 1, Navimow).

### 3. Na het opslaan
- Mandy moet de **caches opnieuw legen** (LiteSpeed en CDN), omdat de footer op elke pagina staat.
- Gewone adressen direct na het opslaan (12:37, nog vóór dat legen): alle 18 HTTP 200, LiteSpeed `miss`, CDN `MISS`, overal de nieuwe teksten en 0 oude zinnen (het opslaan van de footer leegde kennelijk de LiteSpeed-cache al). Bol-controle: 14 regels, 0 fouten. Routetest `--na-136 --na-137`: **0 fouten**.
- **Niets ging mis; het terugdraaiscript is niet gebruikt.**

### Voor de volgende themaversie
- **Productfoto van bol.com laadt niet:** het fotovak verbergen en alleen de specificatiekaart tonen. Dus geen alt-tekst in een grijs vak (zoals in de schermafbeeldingen van ronde 38, waar media.s-bol.com geblokkeerd was). Bijvoorbeeld met `onerror` op de `img` (of een kleine listener in rmk.js) die het hele fotoblok inclusief "Foto: bol.com" weghaalt; zonder JavaScript blijft het gewone gedrag.

## Ronde 40 (17 oktober 2026): nieuwe Navimow-modellen op pagina 1 en de hub

Bron: tekstwijzigingen-navimow-op-pagina1-en-hub.md (Mandy, 17 oktober; niet in de repository). Uitgevoerd met `scripts/ronde40_navimow_p1_hub.py` via de WordPress-API en de dataroute, zonder thema-zip. Pagina's bleven gepubliceerd.

### Kopieën
- `backups/pagina10-11-voor-20261017-110533.json` en `backups/ronde40-voor-20261017-112010.json` (inhoud, status en meta van #10 en #11 vóór de wijziging; niet in git, alleen in deze werkomgeving).

### A. Pagina 1 (#11)
- Metabeschrijving: "Acht robotmaaiers…" → "Tien robotmaaiers…".
- "acht" → "tien" op 2 plekken: korte antwoord ("We vergeleken tien modellen…") en kop "Vergelijking van de tien modellen". De zinnen "De volledige vergelijking van acht modellen" en "de acht modellen" uit het md staan niet op pagina 1.
- "Welke past bij jouw tuin?": rij "Tuin tot ongeveer 1.000 m² met veel obstakels | Segway Navimow i210 LiDAR Pro | LiDAR met camera en netwerk-RTK, helling 55% volgens de handleiding" direct onder de eerste rij.
- Scoretabel: `[rmk_scoretabel modellen="M015,M002,M016,M010,M005,M004,M008,M001,M006,M011"]`. Kaarten M015 (vóór) en M016 (na) de i206, hetzelfde kaartskelet als op de Navimow-pagina; het thema vult analyse, plus- en minpunten en de knop.
- "Hoogste functiescore" bij M002: komt op pagina 1 niet voor; niets te vervangen. De kaart van M015 zegt "In onze functiescore staat dit model bovenaan" (uit de modelgegevens).

### B. Hub (#10)
- Metabeschrijving "Vijf keuzes…" → "Zes keuzes…"; korte antwoord "vijf modellen" → "zes modellen".
- "In een oogopslag": rij "Tuin tot ongeveer 1.000 m² met veel obstakels, zonder antenne | Segway Navimow i210 LiDAR Pro | 96,4" onder de eerste rij; de modelnaam linkt, net als de andere rijen, naar de kaart (`#p-segway-navimow-i210-lidar-pro`).
- Na de i206-kaart: H3 "Tuin tot 1.000 m² met veel obstakels: Segway Navimow i210 LiDAR Pro", kaart M015, "Waarom deze:" zoals in het md.
- "Alle acht modellen naast elkaar" → "Alle tien modellen naast elkaar". **Extra (zelfde verwijzing naar pagina 1):** in "Meer lezen" "Robotmaaier zonder draad: de acht modellen vergeleken." → "de tien modellen vergeleken.".
- Niet gewijzigd: "Waarom deze" bij de i206 ("een van de hoogste functiescores in onze selectie"); klopt nog (92,7, tweede plaats).

### C. Controle (live, na het legen van LiteSpeed via de dataroute)
- **Pagina 1**, 10 kaarten en scoretabel in deze volgorde: i210 LiDAR Pro 96,4 · i206 AWD 92,7 · i205 AWD 92,7 · Husqvarna 410VE NERA 87,3 · Mova 1200 80,5 · Mova 800 80,5 · Dreame A1 Pro 78,6 · i105E 75,9 · Eufy E15 63,2 · Gardena 800 60,9. Klopt met het modelbestand en het md.
- **Hub**: 6 kaarten (i206, i210 LiDAR Pro, Husqvarna, Mova 1200, Dreame, Gardena); tabel "In een oogopslag" met de nieuwe rij als tweede.
- Alle kaarten tonen "Functiescore: wat deze maaier kan. Hoe we scoren". **M015 en M016: geen Bol-regel**, knop "Bekijk de actuele prijs" naar nl.navimow.com; "Geen productfoto beschikbaar"-vak (geen bol-foto), zoals op de Navimow-pagina.
- Geen "[", "]" of "{" in de zichtbare tekst; de enige invulvelden zijn die van de bestaande tuingrootte-keuzehulp.
- 390 en 1440 px: geen horizontale scroll, 0 JavaScript-fouten. Alle 11 interne adressen HTTP 200; alle ankers (#p-…) bestaan.
- Bol-controle: 14 Bol-regels (hub 4, pagina 1 6, Navimow 4), 0 fouten.
- **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punt (niet in het md, niet gedaan)
- De bronnenlijsten van pagina 1 en de hub bevatten per model bronnen; voor M015 en M016 staan daar nog geen bronnen (wel op de Navimow-pagina). Overnemen kan, op Mandy's woord.

## Ronde 41 (17 oktober 2026): bronnen M015/M016, Husqvarna 305E NERA op de mesjespagina

Uitgevoerd met `scripts/ronde41_bronnen_mesjes.py` (proefdraai zonder meldingen, daarna `--schrijf`), zonder thema-zip. Kopie vooraf: `backups/ronde41-voor-20261017-125109.json` (niet in git). #10, #11 en #236 bleven gepubliceerd; inhoud telkens zoals bedoeld. LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen.**

### 1. Bronnen M015 en M016 (overgenomen van de Navimow-pagina #264, 5 regels per model)
- **Hub (#10):** blok "Segway Navimow i210 LiDAR Pro" (kop + 5 bronnen) direct na het i206-blok, net als op #264. M016 staat niet op de hub (geen kaart), dus geen bronnen van M016 op de hub.
- **Pagina 1 (#11):** die bronnenlijst is één platte lijst met de modelnaam vóór elke regel (niet per model gegroepeerd zoals #264). Om de rest niet te veranderen: 10 regels ("Segway Navimow i210 LiDAR Pro: …" en daarna "Segway Navimow i205 AWD: …") direct na de laatste i206-regel, zodat de Navimow-bronnen bij elkaar staan.
- Geen dubbele regels (live gecontroleerd: hub 38 bronnen, pagina 1 60 bronnen, 0 dubbel).

### 2. Mesjespagina (#236)
- Tabel: rij "Husqvarna Automower 305E NERA | Endurance 26,99 euro of Classic 22,99 euro (het aantal messen per verpakking is niet bevestigd) | hoofdschijf elke 3 tot 6 weken | niet berekend: het aantal per schijf is onbekend" direct onder de 410VE NERA.
- Onder "Husqvarna robotmaaier mesjes", na de bestaande alinea: "Voor de Automower 305E NERA noemt Husqvarna Endurance-messen (26,99 euro) en Classic-messen (22,99 euro); de messen van de hoofdschijf gaan volgens Husqvarna 3 tot 6 weken mee."
- **Klopt niet meer (niet gewijzigd, op Mandy's woord):** de bestaande alinea eindigt met "Voor andere Husqvarna-modellen hebben we de mesjes nog niet uitgezocht." Die staat nu direct boven de nieuwe alinea over de 305E NERA. Voorstel: "Voor andere Husqvarna-modellen dan de 410VE NERA en de 305E NERA hebben we de mesjes nog niet uitgezocht." Elders noemt de pagina alleen de 410VE NERA in de bronnenlijst (twee regels); voor de 305E NERA staat daar nog geen bron.
- Live: 390 en 1440 px zonder horizontale scroll, 0 JavaScript-fouten, geen "[" of "{".

### Voor thema 1.3.8
- (a) De regel "Geen productfoto beschikbaar" (en het placeholder-vak met de modelnaam) weghalen.
- (b) Als de Bol-foto niet laadt: het fotovak verbergen en alleen de specificatiekaart tonen (geen alt-tekst in een grijs vak; zie ronde 39).
- (c) Statusoverzicht "Bol-prijstaak draait": de tekst "Te oud: stel een echte cron in (wp rmk bol-ronde)." alleen tonen als de controle mislukt; bij OK alleen laatste en volgende ronde.
- (d) E-mail naar de beheerder als de prijstaak langer dan acht uur niet heeft gedraaid (één keer per storing, niet bij elke paginaweergave; bijvoorbeeld via een dagelijkse controle die naar `laatste_ronde.start` kijkt).

## Ronde 42 (17 oktober 2026): mesjespagina, 305E NERA afgemaakt

Uitgevoerd met `scripts/ronde42_mesjes_305e.py` (proefdraai zonder meldingen, daarna `--schrijf`). Kopie vooraf: `backups/ronde42-voor-20261017-130310.json` (niet in git). #236 bleef gepubliceerd; inhoud zoals bedoeld. LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen.** Het nieuwe Excel-bestand (17 oktober) is alleen gelezen en staat niet in de repository.

- **Zin vervangen:** "Voor andere Husqvarna-modellen hebben we de mesjes nog niet uitgezocht." → "Voor andere Husqvarna-modellen dan de 410VE NERA en de 305E NERA hebben we de mesjes nog niet uitgezocht."
- **Bronnen (3 regels, direct na de twee 410VE NERA-regels), uit het blad Bronnen, M020, veld "Extra kosten: messen", 17 oktober 2026:**
  - "Husqvarna Automower 305E NERA: Endurance-messen, prijs" (husqvarna.com, endurance-blades, fits-to 970819612), Fabrikant;
  - "Husqvarna Automower 305E NERA: Classic-messen, prijs" (husqvarna.com, classic-blades, fits-to 970819612), Fabrikant;
  - "Husqvarna Automower 305E NERA: vervangtermijn messen" (Gebruiksaanwijzing Automower 305E/310E NERA NL, 2866-001, par. 7.1), Handleiding.
  - Live: 14 bronnen, 0 dubbel.
- **Nog een zin die alleen van de 410VE NERA uitgaat (niet gewijzigd):** onder "Wat we nog niet weten": "De mesjes van Gardena en andere Husqvarna-modellen: die hebben we nog niet uitgezocht." Voorstel: "De mesjes van Gardena en van andere Husqvarna-modellen dan de 410VE NERA en de 305E NERA: die hebben we nog niet uitgezocht." De overige zinnen met 410VE NERA gaan echt over dat model (alinea en tabelrij).
- Ter info uit het Excel-bestand (niet toegepast): bij de 305E NERA zitten 6 reservemessen in de doos, en de handleiding noemt ook de EdgeCut-schijf (9 tot 12 weken).

## Ronde 43 (17 oktober 2026): Husqvarna-modellen, conceptpagina husqvarna-robotmaaier

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository), `pagina-husqvarna-robotmaaier.md`, `modellen-teksten-husqvarna.json`. Gepubliceerd is alleen de wijziging op de mesjespagina (stap 4).

### 1. Modelgegevens (dataroute, `scripts/ronde43_upload.py`)
- **De 17 live modellen en de algemene velden ongewijzigd** (ook M010 met zijn teksten); erbij: M019, M020, M021, M022 (21 modellen). Kopie vooraf: `backups/modellen-voor-ronde43.json` (niet in git).
- M020 (305E NERA), M021 (305, met draad) en M022 (310E NERA) uit `excel_naar_json.py`, met fabrikantpagina (husqvarna.com/nl/…) en de teksten uit `modellen-teksten-husqvarna.json` (toegevoegd aan `scripts/modellen_teksten.json` en `modellen_analyse.json`). Geen EAN, geen Bol, geen prijs.
- **Omzetter gerepareerd:** de veldnaam "App: kaart/no-go, schema, …" (M020) werd niet herkend, waardoor M020 geen app-score kreeg. Nu herkend; functiescores (berekend met de themacode): **M020 69,5, M022 69,5, M021 52,7**, M010 ongewijzigd 87,3 (gelijk aan de md).
- **M019 (Automower 105):** de omzetter slaat niet-leverbare modellen over; daarom als leeg record (zoals M013): naam, slug, beschikbaarheid "niet leverbaar", fabrikantpagina = de Husqvarna-ondersteuningspagina "Niet meer leverbaar". Geen specificaties, scores, prijs of teksten.
- **Controle:** alle 18 openbare pagina's vóór en na de upload vergeleken (kaarten, scores, volledige tekst): **geen enkel verschil**. Volgorde en scores van hub, pagina 1 en Navimow-pagina ongewijzigd. M019 staat op geen enkele pagina als kaart of gegeven. (De hub-FAQ noemt al "Husqvarna Automower 105 en 305 … voegen we toe": bestaande tekst, zie open punten.)
- Live opgeslagen M019 `specs` als `[]` in plaats van `{}` (PHP); onschuldig.

### 2. Conceptpagina husqvarna-robotmaaier (id 20, concept)
- Gebouwd met `scripts/ronde43_bouw.py` (afgeleid van ronde 28, patroon pagina-merk), inhoud in `scripts/ronde43/husqvarna.json`, op de site gezet met `scripts/ronde43_pagina.py` (alleen als concept).
- Er bestond al een concept met deze slug (id 20): het lege sjabloon "[Merknaam] robotmaaiers …" van 6 oktober. Dat is bijgewerkt; de oude versie staat als revisie 147 in WordPress.
- Vier kaarten in de volgorde van de md: 410VE NERA 87,3 · 310E NERA 69,5 · 305E NERA 69,5 · 305 (met draad) 52,7. **Geen Bol-regel** en geen advertentie-regel. M020, M021, M022: knop "Bekijk de actuele prijs" naar de fabrikantpagina. M010 toont nog "rond 3.049 euro bij Husqvarna, gezien op 5 oktober" met "Bekijk bij Husqvarna" (fabrikantprijs, zoals op hub en pagina 1; na 14 dagen vanzelf "Bekijk de actuele prijs").
- Bronnen per model uit het blad Bronnen (handleidingen, husqvarna.com, appwinkels; geen winkels, geen "niet gevonden"): 410VE 7, 310E 13, 305E 15, 305 13 regels.
- Controle (weergegeven inhoud in de omhulling van de hub, 390 en 1440 px): geen horizontale scroll (de modellentabel schuift binnen haar vak), 0 JavaScript-fouten, geen "[", "]", "{" of invulveld, alle ankers bestaan; interne links (/, hub, pagina 1, zonder-grensdraad, test-vergelijking, kosten, mesjes, hoe-we-beoordelen, auteur) allemaal HTTP 200.
- **Download:** `paginatekst-husqvarna.md` (volledige weergegeven tekst; niet in de repository).

### 3. Links naar de nieuwe pagina: klaargezet, niet gedraaid
- `scripts/ronde43_links.py`: hub "Meer lezen" (na de Navimow-regel), pagina 1 onder "De modellen een voor een" (na de Navimow-zin), mesjespagina onder "Husqvarna robotmaaier mesjes": "Welke Automower past bij welke tuin? Zie Husqvarna robotmaaier." Weigert zolang de pagina geen status publish heeft (getest). Alle drie ankers komen nu precies één keer voor.

### 4. Mesjespagina (#236), gepubliceerd (`scripts/ronde43_mesjes.py`)
- "Wat we nog niet weten": "… andere Husqvarna-modellen dan de 410VE NERA, 305E NERA en 310E NERA: die hebben we nog niet uitgezocht."
- Tabelrij: "Husqvarna Automower 305E en 310E NERA".
- Kopie: `backups/ronde43-mesjes-voor-20261017-133245.json`. Live gecontroleerd; 390/1440 px zonder scroll, geen "[" of "{". LiteSpeed geleegd via de dataroute. **Mandy: CDN-cache legen.**

### Controles
- Routetest `--na-136 --na-137`: 0 fouten. Bol-controle: 14 Bol-regels, 0 fouten (ongewijzigd).

### Open punten (niet gedaan)
- Mesjespagina, alinea onder "Husqvarna robotmaaier mesjes": "Voor andere Husqvarna-modellen dan de 410VE NERA en de 305E NERA …" noemt de 310E NERA niet.
- Hub-FAQ "Zijn dit alle robotmaaiers?": "Modellen met begrenzingsdraad, zoals de Husqvarna Automower 105 en 305 …, voegen we toe." De 105 is niet meer leverbaar en de 305 staat nu op de Husqvarna-pagina.
- Specificatiekaart van M020, M021, M022: "Verbinding –" (geen regel in `verbinding_toewijzing.json`); de md-tabel noemt wifi/Bluetooth. Kan in de toewijzing worden aangevuld.

## Ronde 44 (17 oktober 2026): tekstwijzigingen na de Husqvarna-pagina (zonder thema-zip)
Bron: `tekstwijzigingen-husqvarna-ronde.md` met aanvulling (niet in de repository). Alles via de WordPress-API en de dataroute.

### Kopieën vooraf (niet in git)
- `backups/ronde44-paginas-voor-20261017-175607.json` (pagina's 10, 11, 18, 20, 236, 264), `backups/ronde44-modellen-voor-20261017-175607.json`, `backups/ronde44-teksten-voor-20261017-175748.json`.

### Teksten (`scripts/ronde44_teksten.py`): elke "Was"-tekst precies één keer gevonden
- **A** hub #10, FAQ: "… zoals de Husqvarna Automower 305 (zie de pagina Husqvarna robotmaaier) en de Gardena Sileno Minimo …".
- **B** mesjes #236: "Voor de Automower 305E en 310E NERA noemt …".
- **C1** kosten #18, Yoast-metabeschrijving: "… Meer dan tien modellen, met bron en datum."
- **C2** "Bij de modellen die wij hebben uitgezocht". "acht" kwam verder nergens op de kostenpagina voor.
- **C3** drie rijen vóór Gardena in "Verbinding en antidiefstal" (Navimow i205/i210/i220/X420, Husqvarna 305E en 310E NERA, Husqvarna 305 met draad).
- **C4** punt na de 410VE NERA onder "Antenne, gateway of dekking".
- Husqvarna-concept #20 (blijft concept): "… dan is de 305 met draad het meest vergelijkbare model met draad in ons overzicht". Ook in `scripts/ronde43/husqvarna.json`.
- Statussen ongewijzigd (#10, #18, #236 publish; #20 draft).
- **"Automower 105"** staat op geen enkele gepubliceerde pagina meer (alleen nog op het Husqvarna-concept, bewust).

### Modelgegevens (`scripts/ronde44_data.py`, dataroute)
- **D** verbinding M020 "Wifi" (extra wifi), M022 "Wifi" (wifi), M021 "Bluetooth" (bluetooth). Toewijzing in `scripts/verbinding_toewijzing.json`, die `excel_naar_json.py` gebruikt (docstring bijgewerkt); een volgende upload maakt het niet meer leeg.
- M010: alleen het minpunt "IPX5" weg (ook in `scripts/modellen_teksten.json`). Verder niets aan M010.
- Het script controleert dat alleen deze velden veranderen; alle andere modellen en algemene velden gelijk.
- **Beperking:** de chip "Verbinding" op de kaarten van M020-M022 toont nog "–". Het thema (`rmk_card_specs()` in `inc/prijzen.php`) kent alleen ingebouwd/module/geen. Zonder thema-zip niet op te lossen. **Voor 1.3.8:** `wifi` → "Wifi" en `bluetooth` → "Bluetooth" in die mapping.

### Controles
- Momentopname van alle 18 openbare pagina's vóór en na: **kaarten, scores en volgorde overal gelijk.** Tekstverschillen alleen waar verwacht: hub (A + kaart M010 zonder IPX5), pagina 1 (kaart M010), kosten, mesjes, en op home en de auteurspagina de lijst "recent bijgewerkt" (de kostenpagina staat nu bovenaan).
- 390 en 1440 px (hub, pagina 1, kosten, mesjes, Navimow, Husqvarna-concept in de omhulling van de hub): geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}". De enige invoervelden zijn de bestaande tuinkeuzehulp (hub, pagina 1) en kostencalculator. Husqvarna-concept: 87,3 / 69,5 / 69,5 / 52,7 ongewijzigd, IPX5 weg, verbinding nog [4G, –, –, –] (zie beperking).
- LiteSpeed geleegd via de dataroute. **Mandy: CDN-cache legen.**

### Klaargezet, niet gedraaid: `scripts/ronde44_links.py`
- Pas draaien als Mandy meldt dat husqvarna-robotmaaier gepubliceerd is (weigert anders). Vervangt `scripts/ronde43_links.py` (het mesjes-anker daarvan klopt niet meer na B; gemarkeerd als niet meer draaien).
- Zes regels: hub "Meer lezen", pagina 1, mesjespagina, kosten **C5**, Navimow "Meer lezen" ("Husqvarna robotmaaier: de Automower-modellen vergeleken."), Husqvarna "Meer lezen" ("Segway Navimow robotmaaier: alle modellen die nu nieuw te koop zijn."). Alle ankers komen nu precies één keer voor.
- Gebruik: `python3 scripts/ronde44_links.py` (proef), daarna `--schrijf`; dan links controleren, cache legen.

### Open punten (niet gedaan)
- Navimow-pagina #264, "Meer lezen": "Robotmaaier zonder draad: acht modellen vergeleken." (pagina 1 heeft nu meer modellen).
- Mesjespagina #236: de alinea "Voor andere Husqvarna-modellen dan de 410VE NERA en de 305E NERA hebben we de mesjes nog niet uitgezocht" noemt de 310E NERA niet (de zin onder "Wat we nog niet weten" wel).
- Thema 1.3.8: verbindingschip wifi/bluetooth (zie boven).

## Ronde 45 (17-18 oktober 2026): twee teksten, thema 1.3.8 (niet geüpload)

### 1. Teksten (zonder zip, `scripts/ronde45_teksten.py`): beide "Was"-teksten precies één keer gevonden
- Navimow-pagina #264, "Meer lezen": "Robotmaaier zonder draad: tien modellen vergeleken."
- Mesjespagina #236: "Voor andere Husqvarna-modellen dan de 410VE NERA, 305E NERA en 310E NERA hebben we de mesjes nog niet uitgezocht."
- Kopie: `backups/ronde45-teksten-voor-20261017-180528.json` (niet in git). Beide bleven gepubliceerd; inhoud zoals bedoeld. LiteSpeed geleegd via de dataroute. **Mandy: CDN-cache legen.**

### 2. Thema 1.3.8 (`robotmaaierkompas-child.zip`, klaar om te uploaden)
Alleen deze wijzigingen; `inc/bol.php`, de schakelaar en de teksten zijn niet aangeraakt.
- **(a) Chip "Verbinding"** (`rmk_card_specs`/`rmk_speccard_html`, inc/prijzen.php): kent nu ook `wifi` → "Wifi" en `bluetooth` → "Bluetooth". Onbekende of lege waarde: geen chip (geen streepje). De andere vier kenmerken houden hun streepje als ze onbekend zijn.
- **(b) Fotovak:**
  - zonder foto geen beeldvlak met merk/model en geen "Geen productfoto beschikbaar" meer; de kaart is dan alleen de kenmerken (`rmk-speccard--specs`). Op smalle schermen staan die onder de naam (CSS, `order: 1` onder 48rem);
  - laadt de foto (bol.com) niet, dan haalt rmk.js (blok 7) het hele fotovak met "Foto: bol.com" weg en wordt het dezelfde kaart. Zonder JavaScript blijft het oude gedrag;
  - patronen productbox, productbox-zonder-prijs en kop-aan-kop: zelfde opbouw (zonder beeldvlak).
- **(c) Statusoverzicht** (inc/bouw.php): "Te oud: stel een echte cron in (wp rmk bol-ronde)." alleen als de controle mislukt; bij OK alleen laatste en volgende ronde.
- **(d) E-mail bij een storing** (nieuw `inc/bol-bewaking.php`):
  - wp_mail naar `admin_email` als de laatste geslaagde Bol-ronde ouder is dan 8 uur. Geslaagd = niet gestopt én voor minstens één model een antwoord van bol.com (ok, geen aanbod of ongeldig);
  - één e-mail per storing (sleutel: de laatste geslaagde ronde); na een geslaagde ronde is de storing voorbij. Mislukt wp_mail, dan probeert de volgende controle het opnieuw;
  - inhoud: tijd van de laatste geslaagde ronde, de laatste ronde (gestopt of niet), de laatste fout sinds die geslaagde ronde, de volgende geplande ronde (met "al voorbij: de cron lijkt niet te draaien" als die meer dan 15 minuten voorbij is) en wat te controleren. Waarden van de drie Bol-constanten en tokens worden er altijd uit gefilterd;
  - controle elk uur (eigen taak `rmk_bol_bewaking`) en, omdat juist de cron kan stilliggen, hooguit één keer per uur aan het einde van een verzoek (automatisch geladen optie, geen extra query);
  - leest alleen het rondelog en luistert naar `rmk_bol_na_ronde`; bewaart de laatste geslaagde ronde ook los (`rmk_bol_laatst_geslaagd`), want het log houdt 20 rondes;
  - zonder de Bol-constanten: niets (geen taak, geen opties, geen mail).
- **(e) Lijst "voor 1.3.8"** (ronde 39 en 41): valt volledig onder (a)-(d).
- Versie 1.3.8 in style.css en robotmaaierkompas-setup.php; README noemt `inc/bol-bewaking.php`. Zip (niet in git, zoals eerder; als download gegeven): 114 bestanden, zelfde opbouw als 1.3.7 (zonder patterns-bron) plus `inc/bol-bewaking.php`; alleen de plaatsaanduiding `'…'` bij de constanten. SHA-256 `f984bdaa906af9ab7fd2ac48ff16637e6e350e2a1d57162ac60c65c1c90b5321`.

### 3. Tests (niets gepubliceerd)
- **Nagebootst:** `php tests/bewaking-test.php`: 28 OK. Bevat: geen mail binnen 8 uur, één mail na 8 uur, geen tweede bij dezelfde storing (5 uur, ook via de reserve), nieuwe storing geeft weer één mail, mislukte wp_mail, nooit geslaagd, geen secrets in de mail, chip Wifi/Bluetooth/onbekend, kaart zonder foto, data-rmk-foto op de bol-foto.
- `php tests/bewaking-test.php zonder`: zonder Bol-constanten geen mail, geen taken, **geen enkele optie veranderd**.
- `php tests/status-test.php`: 3 OK (en `zonder`: geen regel over de prijstaak).
- `php tests/bol-test.php`: 59 OK (ongewijzigd).
- `php tests/score-test.php`: alles OK behalve "modellen.json: geen prijslijsten, geen aanschaf en geen bol.com". Die faalde in 1.3.7 al (de lokale themakopie `data/modellen.json`), los van deze ronde.
- PHP-lint van alle bestanden en `node --check rmk.js`: geen fouten.
- **Browser** (Chromium): de 18 openbare pagina's en het Husqvarna-concept. Live HTML van 1.3.7 naast dezelfde HTML met de kaarten, inline-CSS en rmk.js van 1.3.8 (gegenereerd met de themafuncties op de live modelgegevens). 390 en 1440 px; op hub, pagina 1, Navimow en Husqvarna ook met een bol-foto die niet laadt. 93 weergaven:
  - **kaarten, scores, volgorde en alle tabellen op elke pagina gelijk aan 1.3.7**;
  - 1.3.8: nergens horizontaal scrollen, 0 JavaScript-fouten, geen "[", "{", "Geen productfoto" of "Verbinding –"; geen kapotte afbeelding zichtbaar;
  - 1.3.7 ter vergelijking: "Geen productfoto beschikbaar" 2× (hub), 4× (pagina 1), 2× (Navimow), 4× (Husqvarna); "Verbinding –" 3× op Husqvarna; bij een foto die niet laadt 4-6 kapotte afbeeldingen met alt-tekst;
  - Husqvarna-concept 1.3.8: 410VE 4G, 310E Wifi, 305E Wifi, 305 Bluetooth;
  - foto laadt: fotovak blijft met "Foto: bol.com"; foto faalt: vak weg, kenmerken onder de naam (390 px), links (1440 px);
  - zonder JavaScript: fotovakken blijven staan (zoals 1.3.7), geen "Geen productfoto".
- **LCP** (mobiel, 150 ms, 1,6 Mbit/s, processor 4× trager, mediaan van 3; bol-foto's nagebootst, prijsroute +300 ms):

  | Pagina | 1.3.7 | 1.3.8 | LCP-element |
  |---|---|---|---|
  | Home | 1,53 s | 1,48 s | hero-afbeelding |
  | Pagina 1 (zonder draad) | 0,45 s | 0,52 s | H1 |
  | Pagina 12 (kosten) | 0,35 s | 0,27 s | H1 |

  Binnen de meetruis.

### Na de upload van 1.3.8 (Claude)
1. `python3 tests/rmk-routes-test.py --na-136 --na-137` (verwacht 0 fouten).
2. Statusoverzicht: regel "Bol-prijstaak draait" zonder "Te oud" (als de laatste ronde vers is).
3. Momentopname van alle pagina's: kaarten, scores en volgorde gelijk aan nu; Husqvarna-kaarten (na publicatie) met Wifi/Bluetooth.
4. `wp cron event list` of bol-status: taak `rmk_bol_bewaking` elk uur gepland.

### Nog te doen
- [ ] Mandy: 1.3.8 uploaden (Weergave > Thema's > Nieuw thema > Uploaden, bestaand thema vervangen), daarna LiteSpeed en CDN legen.
- [ ] Claude: de vier stappen hierboven.
- [ ] Links naar de Husqvarna-pagina: `scripts/ronde44_links.py` zodra die pagina gepubliceerd is.

## Ronde 46 (18 oktober 2026): na de upload van 1.3.8, Husqvarna-pagina gepubliceerd, links gezet

Mandy heeft 1.3.8 geüpload, de caches geleegd en /husqvarna-robotmaaier/ (#20) gepubliceerd.

### 1. Controles na de upload
- **1.3.8 actief:** de pagina's laden `rmk.js?ver=1.3.8`.
- **Statusoverzicht** (`/rmk/v1/status`): "Bol-prijstaak draait": OK, "laatste ronde 18-10 09:15, volgende 18-10 15:13." **zonder "Te oud"**. Die ronde slaagde (9 ok, 2 geen aanbod, 0 fout), dus de bewaking hoort geen e-mail te sturen. De uurtaak `rmk_bol_bewaking` is via de routes niet te zien (geen WP-CLI hier). Controle kan via WP Crontrol of `wp cron event list`.
- **Routetest** `--na-136 --na-137` zonder inloggen: 0 fouten.
- **Husqvarna-pagina:** kaarten 410VE NERA 87,3 · 310E NERA 69,5 · 305E NERA 69,5 · 305 (met draad) 52,7. Verbinding: 4G, Wifi, Wifi, Bluetooth. Nergens "Verbinding –".
- **Fotovak:**
  - live: alleen kaarten met een geldig Bol-aanbod krijgen een fotovak. Op hub, pagina 1 en de Navimow-pagina stuurt de server 5 tot 7 bol-foto's mee; de Husqvarna-pagina heeft er geen;
  - in deze testomgeving is media.s-bol.com geblokkeerd. Daar haalde rmk.js alle fotovakken weg: 0 kapotte afbeeldingen en 0 alt-teksten in een grijs vak op alle 19 pagina's. Zo is (b) ook live getest;
  - nergens meer "Geen productfoto beschikbaar";
  - schakelaar uit (nagebootst met de themacode op de live modelgegevens): geen enkel fotovak, alle 17 kaarten alleen kenmerken. Schakelaar aan: alleen het model met een geldig aanbod krijgt een fotovak; modellen zonder aanbod alleen kenmerken.

### 2. Links (`scripts/ronde44_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde44-links-voor-20261018-083826.json` (niet in git). Alle zes pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd, en live elk precies één keer gevonden (HTTP 200):
  - hub #10, "Meer lezen": "Alle Husqvarna Automower-modellen die nu nieuw te koop zijn, met kosten: zie Husqvarna robotmaaier." → /husqvarna-robotmaaier/;
  - pagina 1 #11, "De modellen een voor een": dezelfde zin;
  - mesjespagina #236: "Welke Automower past bij welke tuin? Zie Husqvarna robotmaaier.";
  - kostenpagina #18 (C5), achter het punt over de 305E en 310E NERA: "Meer over de Automower-modellen lees je op Husqvarna robotmaaier.";
  - Navimow-pagina #264, "Meer lezen": "Husqvarna robotmaaier: de Automower-modellen vergeleken.";
  - Husqvarna-pagina #20, "Meer lezen": "Segway Navimow robotmaaier: alle modellen die nu nieuw te koop zijn." → /segway-navimow-robotmaaier/.
- Alle 18 interne adressen in de inhoud van de 19 pagina's: HTTP 200.
- Tekstverschillen vóór/na: alleen deze zes zinnen, de datums "bijgewerkt op 18 oktober" (automatisch) en de lijsten "Onlangs bijgewerkt" op home en de auteurspagina.

### 3. `tests/score-test.php`
- Controle vervangen door "modellen.json: geen prijslijsten, geen aanschaf, geen beoordelingen en geen opgeslagen afbeeldingen; wel EAN's, productlinks en afbeeldings-URL's van bol.com".
  - Per model met een blok "bol" alleen `product_url` (https://www.bol.com/nl/nl/p/…) en `afbeelding` {url (https://media.s-bol.com/…jpg), breedte, hoogte}, met een EAN van 8 of 13 cijfers.
  - "bol.com" verder nergens buiten dat blok; geen `data:image`; geen `prijzen`; aanschaf leeg.
- Uitkomst: OK (11 modellen met bol-blok), **alle tests geslaagd**. Het thema is niet gewijzigd.

### 4. Alle 19 openbare adressen (home en 18 pagina's, nu met /husqvarna-robotmaaier/)
- HTTP 200; **kaarten, scores en volgorde gelijk aan vóór de links** (en aan ronde 44 voor de 18 oude adressen).
- 390 en 1440 px (38 weergaven): geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}", geen "Geen productfoto", geen "Verbinding –".
- Invulvelden alleen de bestaande hulpmiddelen: tuinkeuzehulp (hub, pagina 1, zonder-grensdraad, test-vergelijking), filter (test-vergelijking) en kostencalculator.
- Routetest zonder inloggen: 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/husqvarna-robotmaaier/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /husqvarna-robotmaaier/.
- [ ] Optioneel: met WP Crontrol nagaan dat `rmk_bol_bewaking` elk uur gepland staat.

## Ronde 47 (18 oktober 2026): thema 1.3.9, verificatietag Daisycon (niet geüpload)
- Mandy wil zich aanmelden bij Daisycon; daarvoor moet `<meta name="cadaf37aec93644" content="4cd8b4a935262a58027e392efdf18882" />` in de `<head>` van de homepage.
- Kan niet zonder thema: er is geen plugin voor eigen head-code (alleen LiteSpeed en Yoast actief) en Yoast kent alleen verificatie voor Google, Bing, Baidu, Yandex en Pinterest.
- **1.3.9:** in `inc/techniek.php` een `wp_head`-hook (prioriteit 1) die de tag alleen op de homepage (`is_front_page()`) gewoon in de HTML zet, niet via JavaScript of de cookiebanner (de crawler voert geen JavaScript uit; het is geen meetcode). Versie 1.3.9 in style.css en robotmaaierkompas-setup.php. Verder niets gewijzigd.
- Getest: op de homepage precies de tag, op andere pagina's niets. bol-, score-, bewaking- en statustest: alles geslaagd. Zip: 114 bestanden, SHA-256 `15c3ae21d00a67f6c957414b5dcc391d65713927a1d40e9b1ed64844a382413e`.

### Na de upload (Mandy)
- 1.3.9 uploaden (bestaand thema vervangen), LiteSpeed en CDN legen, dan bij Daisycon op "verifiëren" klikken.
- Claude kan daarna controleren dat de tag in de bron van https://robotmaaierkompas.nl/ staat.

## Ronde 48 (19 oktober 2026): Gardena-modellen M023-M025, conceptpagina gardena-robotmaaier

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository), `pagina-gardena-robotmaaier.md`, `modellen-teksten-gardena.json`. **Niets gepubliceerd.**

### 1. Modelgegevens (dataroute, `scripts/ronde48_upload.py`)
- **De 21 live modellen en de algemene velden ongewijzigd** (ook M011 met zijn teksten en Bol-blok); erbij: M023, M024, M025 (24 modellen). Kopie vooraf: `backups/modellen-voor-ronde48.json` (niet in git).
- M023 (Sileno Minimo 250), M024 (Minimo 500) en M025 (City 250) uit `excel_naar_json.py`, beschikbaarheid "uitlopend", met fabrikantpagina (gardena.com/nl/…) en de teksten uit `modellen-teksten-gardena.json` (toegevoegd aan `scripts/modellen_teksten.json` en `modellen_analyse.json`; het script controleert dat ze gelijk zijn). Geen EAN, geen Bol, geen prijs.
- Functiescores (themacode `inc/score.php`): **M025 44,5, M023 40,9, M024 40,9**, M011 ongewijzigd 60,9 (gelijk aan de md).
- **Controle:** alle 19 openbare adressen vóór en na de upload (Chromium, na rmk.js): **kaarten, scores, volgorde en zichtbare tekst overal gelijk**; Bol-links per pagina gelijk. M023-M025 staan op geen enkele openbare pagina (geen "Kandidaat voor pagina" in de xlsx). M011 op hub en pagina 1: eigen teksten en Bol-regel ("Bekijk bij bol.com") ongewijzigd.

### 2. Conceptpagina gardena-robotmaaier (id 21, concept)
- Gebouwd met `scripts/ronde48_bouw.py` (afgeleid van ronde 43, patroon pagina-merk), inhoud in `scripts/ronde48/gardena.json`, op de site gezet met `scripts/ronde48_pagina.py` (alleen als concept).
- Er bestond al een concept met deze slug (id 21): het lege sjabloon "Gardena robotmaaier" van 6 oktober. Dat is bijgewerkt; de oude versie staat als revisie in WordPress en in `backups/ronde48-pagina21-voor.json` (niet in git).
- **Volgorde kaarten volgens de tabel** (zoals de instructie zegt): Free 800 60,9 · City 250 44,5 · Minimo 250 40,9 · Minimo 500 40,9. In de md stond de Minimo 500 vóór de 250 onder "De modellen een voor een"; het script zet de blokken (kop, kaart, "Waarom deze") in de volgorde van `modellen:`.
- M023-M025: **geen Bol-regel**, alleen "Bekijk de actuele prijs" naar de fabrikantpagina. M011: prijsblok van het thema (Bol-regel uit de prijstaak, subid gardena-robotmaaier).
- Bronnen per model uit het blad Bronnen (handleidingen, gardena.com, appwinkels; geen winkels, geen "niet gevonden"): Free 800 4, City 250 11, Minimo 250 11, Minimo 500 10 regels. De gearchiveerde Gardena-pagina van de City 250 (web.archive.org) heeft het label "Fabrikant (archief)" ("gardena.com, gearchiveerd"). Kop per model = de kaarttitel.
- "Meer lezen" zoals bij Husqvarna (hub, pagina 1, vergelijken, kosten, mesjes); Husqvarna en Navimow komen via het linkscript.
- Controle (weergegeven inhoud in de omhulling van de hub, 390 en 1440 px): geen horizontale scroll, 0 JavaScript-fouten (alleen de geblokkeerde bol-foto in deze omgeving), geen "[", "]", "{", "}" of invulveld, alle ankers bestaan; interne links (/, auteur, hoe-we-beoordelen#scoremodel, zonder-grensdraad, mesjes, kosten, hub, pagina 1, test-vergelijking) allemaal HTTP 200.
- **Download:** `paginatekst-gardena.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository).

### 3. Links naar de nieuwe pagina: klaargezet, niet gedraaid (`scripts/ronde48_links.py`)
- Hub "Meer lezen" en pagina 1 (na de Husqvarna-regel): "Alle Gardena Sileno-modellen, met beschikbaarheid en kosten: zie Gardena robotmaaier."
- Navimow- en Husqvarna-pagina, "Meer lezen": "Gardena robotmaaier: de Sileno-modellen vergeleken."
- Gardena-pagina, "Meer lezen": "Husqvarna robotmaaier: de Automower-modellen vergeleken." en "Segway Navimow robotmaaier: alle modellen die nu nieuw te koop zijn."
- **Mesjespagina: geen regel**: er is geen Gardena-gedeelte (Gardena staat alleen onder "Wat we nog niet weten").
- Weigert zolang #21 geen status publish heeft (getest). Alle vijf ankers komen nu precies één keer voor.
- Gebruik: `python3 scripts/ronde48_links.py` (proef), daarna `--schrijf`; dan links controleren, cache legen.

### Controles
- Routetest `--na-136 --na-137`: 0 fouten. Bol-controle: 17 Bol-regels op 19 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan, op Mandy's woord)
- **Geluid City 250:** de kaart toont "56 dB" (xlsx: gemeten LWA 56), de tabel in de md "58 dB(A)" met de zin "Het geluid is het gegarandeerde geluidsvermogen (LWA)" (gegarandeerd 58). Eén van beide aanpassen.
- **Winkelprijs bij de Free 800:** de kaart toont (zoals op hub en pagina 1) "Laagste nieuwe prijs rond 1.099 euro bij Coolblue, gezien op 5 oktober 2026 / Bekijk bij Coolblue". De md zegt "geen prijzen van winkels met naam". Die regel komt uit de modelgegevens en verdwijnt vanzelf na 14 dagen; niet gewijzigd omdat M011 ongewijzigd moest blijven.
- Verbindingschip: M023-M025 hebben geen regel in `verbinding_toewijzing.json`, dus geen chip (de md-tabel noemt "Alleen Bluetooth" en "Display met toetsen"). Kan worden aangevuld zoals bij Husqvarna.
- Modelnamen in de data volgen de xlsx ("Gardena SILENO minimo 250"); op de pagina staan de kaarttitels uit de md ("Gardena Sileno Minimo 250").

### Nog te doen
- [ ] Mandy: CDN legen; de Gardena-pagina nalezen en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde48_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 49 (19 oktober 2026): testpagina en pagina 1, link naar de hub (zonder thema-zip)

Uitgevoerd met `scripts/ronde49_teksten.py` (proefdraai zonder meldingen, daarna `--schrijf`). Kopie vooraf: `backups/ronde49-teksten-voor-20261019-183940.json` (inhoud en status van #11 en #13, niet in git). Beide pagina's bleven gepubliceerd; inhoud zoals bedoeld. LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen.**

### 1. Testpagina /robotmaaier-test-consumentenbond/ (#13)
- Nieuwe H2 "Wat is de beste robotmaaier volgens de Consumentenbond?" (id `wat-is-de-beste-robotmaaier-volgens-de-c`, zelfde vorm als de andere koppen) met de alinea uit de opdracht, aan het einde van de tekst, direct vóór "Veelgestelde vragen"; "beste robotmaaier" → /beste-robotmaaier/.
- **Kop met dezelfde strekking bestond al:** "Wat vonden we bij de Consumentenbond?" (zelfde bevinding van 5 oktober: alleen tests van gewone grasmaaiers), en in de FAQ "Heeft de Consumentenbond een robotmaaier test?". Niet gewijzigd; de nieuwe tekst herhaalt die bevinding deels.

### 2. Pagina 1 /robotmaaier-zonder-draad/ (#11)
- Het kopje heet precies "De nadelen van een robotmaaier zonder draad". Na de opsomming: "Wil je ook weten wat laboratoria meten? Lees dan wat de Consumentenbond, Test-Aankoop en de Stiftung Warentest publiceren op robotmaaier test." met "robotmaaier test" → /robotmaaier-test-consumentenbond/.

### 3. Hub /beste-robotmaaier/ (#10): alleen gecontroleerd, niet gewijzigd
- **Er is geen sectie "Onafhankelijke tests"** (ook niet in de weergegeven pagina). De enige link naar /robotmaaier-test-consumentenbond/ staat onder "Meer lezen": linktekst "Robotmaaier test" (met hoofdletter, als begin van het punt), gevolgd door ": wat Test-Aankoop en Stiftung Warentest publiek hebben."

### Controles
- Momentopname van alle 19 openbare adressen vóór en na: kaarten, scores en volgorde overal gelijk. Tekstverschillen alleen de twee nieuwe teksten, de datums "bijgewerkt/nagekeken op 19 oktober" (automatisch) en de lijsten "Onlangs bijgewerkt" op home en de auteurspagina.
- #13, #11 en de hub op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}". Invulvelden alleen de bestaande tuinkeuzehulp (hub, pagina 1); op #13 geen. De nieuwe kop staat direct boven "Veelgestelde vragen"; beide nieuwe links werken (HTTP 200).

## Ronde 50 (20 oktober 2026): mesjespagina (Automower messen) en testpagina, zonder thema-zip

Bron: `tekstwijzigingen-mesjes-testpagina.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (20 oktober, blad Bronnen tot rij 584; alleen gelezen, niet in de repository). Het bestand van 19 oktober stopte bij rij 545; daarom eerst om het nieuwe bestand gevraagd. Uitgevoerd met `scripts/ronde50_teksten.py <xlsx>` (proefdraai, daarna `--schrijf`). Kopie vooraf: `backups/ronde50-teksten-voor-20261020-133754.json` (inhoud en status van #10, #13, #20, #236; niet in git). Alle "Was"-teksten precies één keer gevonden. Alle vier pagina's bleven gepubliceerd; inhoud zoals bedoeld. LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen.**

### A. Testpagina (#13)
- Toegevoegd na "…kunnen we dus niet noemen.": "Websites en nieuwsberichten verwijzen soms naar een robotmaaiertest van de Consumentenbond; wat daar precies in staat en hoe actueel het is, kunnen we niet nagaan."
- **Verwijderd:** de kop "Wat vonden we bij de Consumentenbond?" (id `wat-vonden-we-bij-de-consumentenbond`) en de alinea eronder: "Bij onze controle op 5 oktober 2026 zagen we op consumentenbond.nl alleen testen van gewone grasmaaiers (accu, snoer en hand). Websites en nieuwsberichten verwijzen soms naar een robotmaaiertest van de Consumentenbond; wat daar precies in staat en hoe actueel het is, kunnen we niet nagaan. We nemen daarom geen uitspraken over wat de Consumentenbond over robotmaaiers zegt. Zoek je een Nederlandse test, kijk dan zelf op hun website of vraag het hen."
- **Gevolg (niet in het md, wel nodig):** de vaste inhoudsopgave "In deze gids" linkte naar de verwijderde kop. Die regel is weg, en de nieuwe kop "Wat is de beste robotmaaier volgens de Consumentenbond?" staat er nu achteraan (die ontbrak sinds ronde 49). Alle vijf links van de inhoudsopgave wijzen naar een bestaande kop.
- FAQ "Heeft de Consumentenbond een robotmaaier test?" ongewijzigd.

### B. Hub (#10), "Meer lezen"
- "Robotmaaier test: wat de Consumentenbond, Test-Aankoop en Stiftung Warentest publiek hebben." (link op "Robotmaaier test" zoals voorheen).

### C. Mesjespagina (#236)
1. Tabelrij Husqvarna 305E en 310E NERA: "Endurance 26,99 euro voor 6 of Classic 22,99 euro voor 9".
2. Nieuwe sectie "Automower messen: Endurance of Classic?" (id `automower-messen-endurance-of-classic`) tussen "Husqvarna robotmaaier mesjes" en "Zo houd je de kosten laag": alinea, tabel (6 rijen), twee alinea's, letterlijk uit het md. Rekensommen nagerekend (26,99/6 = 4,50 … 579/300 = 1,93; 4,50/2 = 2,25). Ook in de inhoudsopgave, tussen "Husqvarna robotmaaier mesjes" en "Zo houd je de kosten laag".
   - **Bronnen** (rijen 546-554, per adres één regel, direct na de drie 305E NERA-regels, chip "Fabrikant", geraadpleegd op 19 oktober 2026): Endurance, Classic, Endurance HSS en de twee Enhance-pagina's (`automower-enhance-hss-blades`, `enhance-hss-mes`). Het md noemt alleen de Endurance- en Classic-pagina's, maar de alinea "Welke messen passen?" (Endurance HSS, Enhance HSS, HSS+) steunt op de andere drie; die staan in dezelfde rijen. Husqvarna.com was vanuit deze omgeving niet bereikbaar, dus de twee Enhance-adressen heten allebei "Enhance HSS- en HSS+-messen" met de paginanaam erachter (niet geraden welke HSS en welke HSS+ is).
   - Geen dubbele regels: de bestaande 305E NERA-regels wijzen naar dezelfde Endurance- en Classic-pagina's met `?fits-to=970819612` (andere adressen, eigen onderwerp); die zijn blijven staan.
3. "Wat we nog niet weten": "… dan de 410VE NERA, 305E NERA, 310E NERA en 305: die hebben we nog niet uitgezocht."

### D. Husqvarna-pagina (#20), FAQ "Wat kosten Automower-mesjes?"
- "Het verschil tussen Endurance en Classic lees je bij Automower messen op robotmaaier mesjes." met "Automower messen" → `/robotmaaier-mesjes/#automower-messen-endurance-of-classic` (anker bestaat live).

### Controles
- Momentopname van alle 19 openbare adressen vóór en na: **kaarten, scores en volgorde overal gelijk**. Tekstverschillen alleen de wijzigingen hierboven, de datums "bijgewerkt/nagekeken op 20 oktober" en de lijsten "Onlangs bijgewerkt" op home en de auteurspagina.
- #13, hub, mesjes en Husqvarna op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}". Invulvelden alleen de bestaande tuinkeuzehulp op de hub. Alle ankers bestaan (behalve het bestaande `#cookie-instellingen` in de voettekst, dat via JavaScript werkt). Geen dubbele bronnen op de mesjespagina.

## Ronde 51 (21 oktober 2026): Gardena-pagina gepubliceerd, links gezet

Mandy heeft /gardena-robotmaaier/ (#21) gepubliceerd.

### Links (`scripts/ronde48_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde48-links-voor-20261021-124011.json` (niet in git). Alle vijf pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd, en live gecontroleerd:
  - hub #10, "Meer lezen", na de Husqvarna-regel: "Alle Gardena Sileno-modellen, met beschikbaarheid en kosten: zie Gardena robotmaaier.";
  - pagina 1 #11, "De modellen een voor een": dezelfde zin;
  - Navimow-pagina #264 en Husqvarna-pagina #20, "Meer lezen": "Gardena robotmaaier: de Sileno-modellen vergeleken.";
  - Gardena-pagina #21, "Meer lezen": "Husqvarna robotmaaier: de Automower-modellen vergeleken." en "Segway Navimow robotmaaier: alle modellen die nu nieuw te koop zijn."
- Mesjespagina: geen regel (geen Gardena-gedeelte, zie ronde 48).

### Controles
- Momentopname van alle 20 openbare adressen (nu met /gardena-robotmaaier/) vóór en na: **kaarten, scores en volgorde overal gelijk**, Bol-links per pagina gelijk. Tekstverschillen alleen de zes zinnen, de datums en de lijsten "Onlangs bijgewerkt" (home, auteurspagina).
- Gardena-pagina live: Free 800 60,9 · City 250 44,5 · Minimo 250 40,9 · Minimo 500 40,9.
- De vijf gewijzigde pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}". Invulvelden alleen de bestaande tuinkeuzehulp (hub, pagina 1).
- Alle 19 interne adressen in de inhoud: HTTP 200. Bol-controle: 18 Bol-regels op 20 adressen, 0 fouten.
- Open punt uit ronde 48 vervallen: de M011-kaart toont niet meer "rond 1.099 euro bij Coolblue" (prijs ouder dan 14 dagen). Nog open: geluid City 250 (kaart 56 dB, tabel 58 dB(A)) en de verbindingschip van M023-M025.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/gardena-robotmaaier/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /gardena-robotmaaier/.

## Ronde 52 (23 oktober 2026): M025-M045 (Stihl, Cramer), Gardena 58 dB(A) en Bluetooth, conceptpagina stihl-robotmaaier

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository), `pagina-stihl-robotmaaier.md`, `modellen-teksten-stihl.json`. (Het verzoek van 21 oktober kwam zonder nieuw Excel-bestand; toen niets gedaan.) **Niets gepubliceerd.**

### 1. Modelgegevens (dataroute, `scripts/ronde52_upload.py`)
- **M001-M022 en de algemene velden ongewijzigd** (het script weigert als er meer verandert). Kopie vooraf: `backups/modellen-voor-ronde52.json` (niet in git). 44 modellen live.
- **M025:** alleen `specs.geluid_dba` 56 → 58 (gegarandeerd, datum 21 oktober). Score blijft 44,5.
- **M026-M045** nieuw uit `excel_naar_json.py`, met fabrikantpagina (stihl.nl / cramertools.com). Geen EAN, Bol of prijs. M026 en M027 met de teksten uit `modellen-teksten-stihl.json` (toegevoegd aan `scripts/modellen_teksten.json` en `modellen_analyse.json`).
  - Scores (themacode): **M026 50,5, M027 55,0** (gelijk aan de md); M028-M045 geen score.
  - **M035:** extra installatiekosten leeg (bronstatus tegenstrijdig; ook `kosten.installatie` leeg).
  - Beschikbaarheid leeg in de xlsx bij M036-M040 en M042-M045.
  - Voor M028-M045 neemt de omzetter oppervlak en navigatie niet over: hun bronregel heet "Kernvelden: navigatie / draad / oppervlak / helling / geluid / verbinding", een veldnaam die de omzetter niet kent. Op de site niet zichtbaar (geen kaarten); de Stihl-tabel is tekst uit de md.
- **Controle:** alle 20 openbare adressen vóór en na de upload: kaarten, scores, volgorde en Bol-links overal gelijk. Enige tekstverschil: de Gardena-pagina (City 250 "56 dB" → "58 dB"; Minimo 250 en 500 "Verbinding Bluetooth"). "Stihl", "iMOW", "Cramer" en "AiConic" komen op geen enkele openbare pagina voor.

### 2. Verbinding M023/M024
- `scripts/verbinding_toewijzing.json`: M023 en M024 "Bluetooth" (extra bluetooth), bronveld "App: iOS/Android, kaart/no-go, schema, smart home, knoppen, OTA" (gecontroleerd, 18 oktober, handleiding SILENO minimo). M025 bewust zonder regel. Docstring van `scripts/excel_naar_json.py` bijgewerkt.
- Live: Gardena-kaarten Free 800 "Verbinding geen", Minimo 250 en 500 "Verbinding Bluetooth", City 250 geen chip. **Nergens "Verbinding –".** Kaart City 250 "Geluid 58 dB", tabel "58 dB(A)".

### 3. Conceptpagina stihl-robotmaaier (id 22, concept)
- Gebouwd met `scripts/ronde52_bouw.py` (afgeleid van ronde 48, patroon pagina-merk), inhoud in `scripts/ronde52/stihl.json`, op de site gezet met `scripts/ronde52_pagina.py`. Het lege sjabloon "Stihl robotmaaier" van 6 oktober (id 22) is bijgewerkt; oude versie als revisie en in `backups/ronde52-pagina22-voor.json` (niet in git).
- Yoast-metabeschrijving zoals Mandy opgaf: "Bestaat er een Stihl robotmaaier zonder draad? Alle iMOW-modellen vergeleken op oppervlak, helling, verbinding en kosten, met bron en datum." (wijkt af van de md).
- Kaarten alleen M027 (55,0) en M026 (50,5), in die volgorde; **geen Bol-regel**, knop "Bekijk de actuele prijs" naar stihl.nl. M028-M034 alleen in de tabel. In de tabellen linken alleen "iMOW 3" en "iMOW 3 EVO" naar hun kaart.
- Bronnen uit het blad Bronnen (handleidingen op ssc.stihl.com, stihl.nl, appwinkels; geen winkels, geen "niet gevonden"), ook voor de tabelmodellen M028-M034 (anders stonden hun gegevens zonder bron): M027 12, M026 16, M028-M029 4, M030-M034 3 regels. Het API-adres van Stihl (adobeioruntime.net, geeft data in plaats van een pagina) is weggelaten.
- Extra tekstlinks: "robotmaaier zonder draad" (korte antwoord en FAQ) → /robotmaaier-zonder-draad/.
- Controle (weergegeven inhoud in de omhulling van de hub, 390 en 1440 px): geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan; interne links allemaal HTTP 200 (behalve het eigen adres, dat als concept nog 404 geeft).
- **Download:** `paginatekst-stihl.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository).

### 4. Links: klaargezet, niet gedraaid (`scripts/ronde52_links.py`)
- Hub "Meer lezen" en pagina 1 (na de Gardena-regel): "Alle Stihl iMOW-modellen vergeleken: zie Stihl robotmaaier."
- Navimow-, Husqvarna- en Gardena-pagina, "Meer lezen": "Stihl robotmaaier: de iMOW-modellen vergeleken."
- Stihl-pagina, "Meer lezen": Husqvarna ("de Automower-modellen vergeleken") en Gardena ("de Sileno-modellen vergeleken").
- Weigert zolang #22 geen status publish heeft (getest). Alle zes ankers komen nu precies één keer voor.

### Controles
- Routetest `--na-136 --na-137`: 0 fouten. Bol-controle: 18 Bol-regels op 20 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan)
- Stihl-kaarten hebben geen verbindingschip (geen regel in `verbinding_toewijzing.json` voor M026/M027).
- Omzetter: veldnaam "Kernvelden: …" (M028-M045) herkennen als bron voor navigatie, oppervlak, helling en geluid, als die modellen later een kaart krijgen.
- Beschikbaarheid M036-M040 en M042-M045 leeg.

### Nog te doen
- [ ] Mandy: CDN legen; de Stihl-pagina nalezen en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde52_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 53 (23 oktober 2026): Stihl-concept, kolom "Meer info" in de modellentabel

Uitgevoerd met `scripts/ronde53_meer_info.py` (proefdraai, daarna `--schrijf`). Kopie vooraf: `backups/ronde53-pagina22-voor-20261023-192634.json` (niet in git). #22 bleef concept; inhoud zoals bedoeld. LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd).

- De live inhoud van #22 week af van `scripts/ronde52/stihl.json`: het auteursblok is in de editor omgezet van patroonverwijzing naar uitgeschreven HTML (revisies 320 en 321, 23 oktober). Het script bouwt op de live inhoud; die wijziging is blijven staan.
- Tabel "De Stihl iMOW-modellen naast elkaar": laatste kolom "Meer info", per rij `<a href="{fabrikant_url}" rel="noopener">Bekijk bij Stihl</a>` (geen sponsored of nofollow; zo ook in de weergegeven HTML). **Alle negen modellen (M026-M034) hebben een fabrikant_url**; die adressen komen uit de live modelgegevens (stihl.nl/nl/p/…). Verder niets gewijzigd (het script controleert dat alleen deze tabel verandert).
- Controle (weergegeven inhoud in de omhulling van de hub): 390 en 1440 px zonder horizontale scroll van de pagina, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, ankers in orde. De tabel (8 kolommen, 1.049 px breed) schuift binnen haar vak (`overflow-x: auto`): op 390 px in een vak van 349 px, op 1440 px in een vak van 958 px (daar dus ook een klein stukje schuiven).
- `scripts/ronde52/stihl.json` is niet bijgewerkt: opnieuw bouwen met `ronde52_bouw.py` zou de kolom en het omgezette auteursblok weghalen.

## Ronde 54 (24 oktober 2026): Stihl-pagina gepubliceerd, links gezet

Mandy heeft /stihl-robotmaaier/ (#22) gepubliceerd.

### Links (`scripts/ronde52_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Er stond nog geen enkele regel (geen eerdere, half gelukte poging). Kopie: `backups/ronde52-links-voor-20261024-150439.json` (niet in git). Alle zes pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd, en live gecontroleerd:
  - hub #10 ("Meer lezen") en pagina 1 #11 ("De modellen een voor een"), na de Gardena-regel: "Alle Stihl iMOW-modellen vergeleken: zie Stihl robotmaaier.";
  - Navimow #264, Husqvarna #20 en Gardena #21, "Meer lezen": "Stihl robotmaaier: de iMOW-modellen vergeleken.";
  - Stihl #22, "Meer lezen": "Husqvarna robotmaaier: de Automower-modellen vergeleken." en "Gardena robotmaaier: de Sileno-modellen vergeleken."

### Controles
- Momentopname van alle 21 openbare adressen (nu met /stihl-robotmaaier/) vóór en na: **kaarten, scores en volgorde overal gelijk**, Bol-links per pagina gelijk. Tekstverschillen alleen de acht zinnen, de datums en de volgorde in "Onlangs bijgewerkt" (home, auteurspagina).
- Stihl-pagina live: iMOW 3 EVO 55,0 · iMOW 3 50,5; geen Bol-regel.
- De zes gewijzigde pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}". Invulvelden alleen de bestaande tuinkeuzehulp (hub, pagina 1).
- Alle 20 interne adressen in de inhoud: HTTP 200. Bol-controle: 18 Bol-regels op 21 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen**, daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/stihl-robotmaaier/.

### Kolom "Meer info" (ronde 53) staat niet op de gepubliceerde pagina
- Revisies van #22: 321 (23-10 21:12, auteursblok omgezet), **322 (21:26, ronde 53: kolom "Meer info")**, **323 (21:41): precies gelijk aan 321**, dus zonder de kolom; 328 (24-10, de links van nu). Waarschijnlijk is in een editortab die nog de versie van vóór ronde 53 had, opgeslagen of gepubliceerd.
- Niet teruggezet (gepubliceerde pagina, niet gevraagd in deze ronde). Terugzetten kan met `scripts/ronde53_meer_info.py` na een kleine aanpassing (het weigert nu omdat #22 geen concept meer is), op Mandy's woord.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /stihl-robotmaaier/.
- [ ] Mandy: beslissen of de kolom "Meer info" terug moet; daarbij de pagina eerst in de editor herladen.

## Ronde 55 (24-26 oktober 2026): thema 1.3.10, Coolblue via de Awin-feed (niet geüpload)

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (met het blad Coolblue; alleen gelezen, niet in de repository), `coolblue-feed-robotmaaiers.csv` (voorbeeld van de Awin-feed, 15 robotmaaiers; niet in de repository) en `tekstwijzigingen-coolblue-affiliate.md`. Awin en Coolblue zijn vanuit deze omgeving niet bereikbaar: gebouwd op het voorbeeldbestand en het Logboek (rijen 316-328), getest met nagebootste antwoorden. **Geen enkele affiliatelink gevolgd of aangeklikt. Niets gepubliceerd, niets op de site veranderd.**

### Versienummer: 1.3.10 (niet 1.3.9)
1.3.9 (Daisycon-tag, ronde 47) draait al live. Met hetzelfde nummer laadt de site `rmk.js?ver=1.3.9` en blijven browser en CDN de oude JavaScript geven. Daarom 1.3.10 (style.css en `RMK_VER`).

### Afwijking van tekstwijzigingen-coolblue-affiliate.md punt 9
Punt 9 (geen prijs, geen foto, eerst Bol, clickref = paginaslug) botst met de opdracht van deze ronde (prijs uit de feed, foto van Coolblue, laagste prijs bovenaan, clickref = model-ID + slug). De opdracht is gevolgd; het tekstscript past alleen punt 1-8 toe.

### Thema (nieuw `inc/coolblue.php`, aanpassingen in bol.php, prijzen.php, data.php, bouw.php, rmk.js, functions.php)
- **Constanten** (wp-config.php): `RMK_COOLBLUE_FEED_URL` (geheim), `RMK_COOLBLUE_AWMID` (85161), `RMK_COOLBLUE_AWAFFID` (3126598) en de schakelaar `RMK_COOLBLUE_ACTIVE` (standaard uit; los van `RMK_AFFILIATE_ACTIVE`). Zonder de eerste drie: geen taak, geen verzoek, niets anders. Met de drie maar zonder schakelaar: de taak draait (status zichtbaar), op de site verandert niets.
- **Nachtelijke taak** 04:20 (WP-Cron, dagelijks) + `wp rmk coolblue-ronde` voor een echte cron. **Reserve:** is er 25 uur geen ronde gestart, dan start hooguit één keer per uur een ronde aan het einde van een verzoek, nadat het antwoord al verstuurd is (`litespeed_finish_request`/`fastcgi_finish_request`). Slot (transient, 15 minuten): een tweede ronde tijdens het ophalen stopt meteen.
- **Ophalen en lezen:** download naar een tijdelijk bestand (max. 50 MB), uitpakken met PHP (inflate, met controle op het einde van de gzip-stroom: afgebroken of beschadigd = fout), regel voor regel lezen (`fgetcsv`), alleen producten waarvan merchant_product_id in het blok `coolblue` van de modelgegevens staat (= blad Coolblue). Per product bewaard: prijs (search_price), voorraad (in_stock), merchant_image_url, merchant_deep_link; per feed: tijdstip van ophalen, SHA-256 van het **uitgepakte** bestand (de gzip-kop bevat een tijdstempel, dus een hash van het gecomprimeerde bestand zou ook bij gelijke inhoud veranderen), en sinds wanneer die hash gelijk is. De feed zelf wordt niet bewaard; het tijdelijke bestand wordt verwijderd. Bij een fout blijft de vorige feed staan. Log zonder feed-URL of sleutel (ook niet in foutmeldingen van de verbinding).
- **Versheid:** Coolblue-regel alleen als het product in de laatste feed staat met in_stock 1 en prijs > 0, de feed in de laatste 26 uur is opgehaald én de hash in de laatste 48 uur is veranderd.
- **Kaart:** onder de Bol-regel: knop "Bekijk bij Coolblue" (`rel="sponsored nofollow"`), eronder "Je gaat naar Coolblue. Bron: Coolblue.", leeg prijsvak. Link (Logboek 327): `https://www.awin1.com/cread.php?awinmid=85161&awinaffid=3126598&clickref=<model-slug>&ued=<merchant_deep_link gecodeerd>`; clickref model-ID + paginaslug, kleine letters, letters/cijfers/koppeltekens, max. 50 tekens (bijv. `m002-beste-robotmaaier`). Geen beoordelingen, korting of verzendteksten. LiteSpeed bewaart de pagina niet langer dan de feed vers is.
- **Prijs** via de bestaande publieke route `/rmk/v1/bol-prijs` (nooit gecachet): nieuw deel `coolblue` met per model alleen `model`, `prijs`, `tijdstip`, `winkel`. Zonder schakelaar is het antwoord gelijk aan 1.3.9. Zo blijft dit de enige rmk-route die zonder inloggen gegevens geeft.
- **rmk.js:** vult de Coolblue-prijs ("899 euro. Prijs bij Coolblue, bijgewerkt om 04:20."), haalt de regel (en een Coolblue-foto) weg als de route het model niet geldig teruggeeft, en zet bij twee prijzen de laagste bovenaan (gelijk: Bol eerst). Zonder JavaScript: Bol eerst, geen prijs.
- **Advertentie-regel** ook boven de eerste Coolblue-knop (de tekst komt uit de instelling, zie het tekstscript).
- **Foto:** geldige Bol-foto blijft; anders bij een geldige Coolblue-regel merchant_image_url (originele URL van coolblue.bynder.com, nooit lokaal) met "Foto: Coolblue"; laadt hij niet, dan verdwijnt het fotovak.
- **Beheer:** `POST /rmk/v1/coolblue-ronde` en `GET /rmk/v1/coolblue-status` (alleen beheerders, nooit gecachet). Statusoverzicht: regels "Coolblue-koppeling" en "Coolblue-feed vers". **Bewaking:** één e-mail per storing (feed niet opgehaald in 26 uur, of 48 uur dezelfde hash), elk uur en via de reserve; zonder secrets.
- **Dataroute** (`inc/data.php`): blok `coolblue` alleen met merchant_product_id (cijfers) en product_url (https://www.coolblue.nl/…).
- **Zip:** `robotmaaierkompas-child.zip`, 115 bestanden (1.3.9 + `inc/coolblue.php`), SHA-256 `8154dce14ab5cadbd305862e08f9f4f04e5e5f5cd1ca7e76b3d38235e152b3e7`. Geen sleutel, xlsx of csv erin.

### Scripts (klaargezet, niet gedraaid)
- `scripts/excel_naar_json.py` leest nu het blad Coolblue (blok `coolblue`, alleen bij modellen in dat blad). Gekoppeld: M002, M006, M007, M008, M011, M015, M018 (live) en M052-M058 (nog niet live).
- `scripts/ronde55_coolblue_data.py <omzetting.json> [--schrijf]`: zet alleen het blok `coolblue` bij de zeven live modellen; weigert als het thema ouder is dan 1.3.10 of als er meer verandert.
- `scripts/ronde55_coolblue_teksten.py [--schrijf]` met `coolblue_teksten_lib.py`: punt 1-8 van het md (#81, #77, #80, #76, footer, #82, #83, instelling advertentie-tekst). Proefdraai: alle "Was"-teksten precies één keer gevonden. Weigert zolang het thema ouder is dan 1.3.10 of het statusoverzicht geen "Coolblue-regel zichtbaar" meldt. Kopie vooraf in backups/. Terugdraaien: `scripts/ronde55_coolblue_terug.py [--schrijf] [--backup <kopie>]`.

### Tests (zonder netwerk naar Awin/Coolblue)
- `php tests/coolblue-test.php <coolblue-feed-robotmaaiers.csv>`: **84 OK**. Voorbeeldbestand (15 rijen, 5 van onze modellen in de testgegevens); model aanwezig, afwezig, uit voorraad, prijs veranderd, prijs 0; verouderd (zelfde inhoud, andere compressie: zelfde hash; na 49 uur geen regel; één e-mail, niet opnieuw; nieuwe inhoud: storing voorbij); feed ouder dan 26 uur; kapotte gzip (afgebroken en beschadigd), lege gzip, gzip zonder inhoud, alleen kopregel, geen gzip, kolommen ontbreken, HTTP 500/403, verbindingsfout met de URL in de melding (vorige feed blijft, geen sleutel in log, opties of e-mail); tweede ronde tijdens het ophalen; reserve na 26 uur, niet binnen het uur; samen met Bol (Bol eerst, Bol-foto blijft); dataroute; beheerroutes; geen nieuwe publieke route. Met `uit` (constanten zonder schakelaar): 16 OK. Met `zonder`: 7 OK, **geen enkele optie veranderd**, route gelijk aan 1.3.9.
- Bestaande tests: bol 59, bewaking 28 (+4 zonder), status 3 (+1 zonder), score 20: alles OK. Routetest tegen de live site: 0 fouten (de Coolblue-routes geven daar nog 404; na de upload met `--na-1310`: 401).
- **Hele pagina's (PHP, kaartfilters van het thema, live inhoud van alle 21 openbare pagina's, live modelgegevens + blok coolblue, Bol aan):** zonder Coolblue-constanten en met constanten zonder schakelaar **byte voor byte gelijk aan 1.3.9**. Met Coolblue aan: scores, scorecellen en volgorde gelijk; alleen 13 Coolblue-regels erbij (hub 4, pagina 1 5, Navimow 3, Gardena 1), steeds onder de Bol-regel; Bol-foto's blijven.
- **Browser** (Chromium, live HTML 1.3.9 naast dezelfde HTML met de Coolblue-regels en rmk.js van 1.3.10; prijsroute nagebootst: Bol-deel live, Coolblue-deel uit de feed): hub, pagina 1, Navimow, Gardena en een hubvariant met Coolblue-foto, 390 en 1440 px, scenario's feed / Coolblue goedkoper / model ontbreekt in de route / zonder JavaScript / foto laadt / foto laadt niet: **46 weergaven, 0 problemen**: geen horizontale scroll, 0 JavaScript-fouten, geen "[" of "{", alleen de bestaande invulvelden, scores en volgorde gelijk aan de live pagina, geen enkel verzoek naar awin1.com, coolblue.nl of partner.bol.com. Laagste prijs steeds bovenaan (0 fouten); zonder JavaScript Bol eerst zonder prijs; ontbreekt het model in de route, dan verdwijnen regel en foto.
- **LCP** (mobiel, 150 ms, 1,6 Mbit/s, CPU 4×, prijsroute +300 ms, mediaan van 3): home 1,45 → 1,42 s (hero-afbeelding), pagina 1 1,25 → 1,15 s, pagina 12 (kosten) 1,08 → 1,12 s (kopafbeelding). Binnen de meetruis.

### Wat Mandy moet doen
1. **Thema 1.3.10 uploaden** (Weergave > Thema's > Nieuw thema > Uploaden, bestaand thema vervangen), daarna LiteSpeed en CDN legen. Zonder de nieuwe constanten verandert er niets.
2. **In wp-config.php** (boven "That's all, stop editing"), nog zonder schakelaar:
   ```php
   define( 'RMK_COOLBLUE_FEED_URL', 'https://…' );   // de feed-URL uit Awin (Toolbox > Create-a-Feed), gzip-CSV; bevat je sleutel, nooit delen
   define( 'RMK_COOLBLUE_AWMID', 85161 );
   define( 'RMK_COOLBLUE_AWAFFID', 3126598 );
   ```
   De feed-URL moet de kolommen merchant_product_id, search_price, in_stock, merchant_image_url en merchant_deep_link bevatten (zoals het voorbeeldbestand) en gzip-gecomprimeerd zijn.
3. **Echte cron** in hPanel voor de nacht: `wp --path=<pad> rmk coolblue-ronde` (of de bestaande wp-cron.php-aanroep elke 15 minuten laten staan).
4. Daarna doet Claude: routetest `--na-1310`; `POST /rmk/v1/coolblue-ronde` (één ronde) en `/rmk/v1/coolblue-status` controleren; `scripts/ronde55_coolblue_data.py --schrijf` (blok coolblue in de modelgegevens).
5. **"Coolblue aan"** (Mandy beslist): `define( 'RMK_COOLBLUE_ACTIVE', true );` in wp-config.php en tegelijk `scripts/ronde55_coolblue_teksten.py --schrijf`; dan LiteSpeed en CDN legen en de pagina's controleren.

## Ronde 56 (26 oktober 2026): 1.3.10 live, eerste Coolblue-ronde: fatale fout, thema 1.3.11

Mandy heeft 1.3.10 geüpload en de vier Coolblue-constanten (ook `RMK_COOLBLUE_ACTIVE`) in wp-config.php gezet.
- Live: `rmk.js?ver=1.3.10`; statusoverzicht "Coolblue-koppeling: constanten aanwezig, Coolblue-regel zichtbaar"; routetest `--na-136 --na-137 --na-1310`: **0 fouten** (`/coolblue-ronde` en `/coolblue-status` 401 zonder inloggen; `/bol-prijs` met leeg deel coolblue, no-store).
- **Eerste ronde (`POST /rmk/v1/coolblue-ronde`): HTTP 500, "Call to undefined function wp_tempnam()"** (inc/coolblue.php regel 287). `wp_tempnam()` staat in wp-admin/includes/file.php en bestaat niet bij REST, cron of een bezoek; de test bootste de functie na, daarom zag de test het niet. Gevolg: de ronde (ook de reserve bij een bezoek) brak af en liet het slot 15 minuten staan; geen feed opgehaald. Op de site niets zichtbaar (het blok coolblue staat nog niet in de modelgegevens).
- **1.3.11** (alleen inc/coolblue.php, versienummer, test): tijdelijk bestand met `tempnam( get_temp_dir(), … )`; `set_time_limit( 300 )`; vangnet (`register_shutdown_function`): breekt een ronde af, dan wordt het slot vrijgegeven en komt "Ronde afgebroken: …" (zonder adres of sleutel) in het log. De test definieert `wp_tempnam` niet meer en controleert het vangnet. coolblue-test 87 OK (+16 uit, +7 zonder); bol 59, bewaking 28, status 3, score 20 OK. Zip 115 bestanden, SHA-256 `fb8f1bfafc823962b132e2099fec1fbfc24afc95fd321faf834956dcd7f2bfcf`.
- Open vragen aan Mandy: staat in wp-config.php de echte feed-URL (in haar bericht stond `'https://…'`)? Mogen de Coolblue-teksten tegelijk met het blok coolblue live?

### Nog te doen
- [ ] Mandy: 1.3.11 uploaden, LiteSpeed en CDN legen.
- [ ] Claude: één ronde via de beheerroute (het oude slot vervalt uiterlijk 15 minuten na 13:15), status controleren; daarna, op Mandy's woord, `scripts/ronde55_coolblue_data.py --schrijf` en `scripts/ronde55_coolblue_teksten.py --schrijf` tegelijk.

## Ronde 57 (26 oktober 2026): 1.3.11 live, feed-URL gezet, ronde: "Geen gzip-bestand", thema 1.3.12

- In mijn instructie stond `'https://…'` als plaatsaanduiding zonder te zeggen dat daar de echte Awin-download-URL moest komen; Mandy had die letterlijk overgenomen. Toegelicht hoe ze de URL in Awin vindt (Toolbox > Create-a-Feed, Coolblue NL, CSV, gzip); Mandy heeft hem gezet en 1.3.11 geüpload.
- Live: thema 1.3.11. Ronde via de beheerroute: 2,3 s, HTTP 200 van Awin, maar **"Geen gzip-bestand."**: het antwoord begon niet met de gzip-kop. Mogelijk een feed zonder compressie (CSV), onderweg uitgepakt, of een foutpagina. Niets op de site veranderd (blok coolblue nog niet in de modelgegevens).
- **1.3.12** (inc/coolblue.php, versienummer, test): geen gzip maar wel een CSV waarvan de kopregel merchant_product_id bevat: lezen zoals hij is (hash over de inhoud, log `bestand: "niet gecomprimeerd"`); anders de melding met de eerste 80 tekens van het antwoord, zonder adressen of sleutels. coolblue-test 88 OK (+16 uit, +7 zonder); bol, bewaking, status, score OK. Zip 115 bestanden, SHA-256 `43315439b0dde6b67d813c9ae97fc0d0067161b879a3f37037c9f225fe8425bd`.
- Tekstscript bijgewerkt naar `tekstwijzigingen-coolblue-affiliate_1.md` (slotalinea #81 met de zin over de productfeed); proefdraai zonder meldingen, niet gedraaid.

### Nog te doen
- [ ] Mandy: 1.3.12 uploaden, cache legen.
- [ ] Claude: ronde, status; daarna blok coolblue + teksten tegelijk.

## Ronde 58 (26 oktober 2026): 1.3.12 live, feed-URL is de feedlijst

- Live thema 1.3.12. Ronde via de beheerroute (2,0 s): "Geen gzip-bestand en geen CSV met merchant_product_id; het antwoord begint met: "Advertiser ID,Advertiser Name,Primary Region,Membership Status,Datafeed Format,F…"". **De URL in wp-config.php is de feedlijst van Awin** (overzicht van adverteerders en feeds), niet de download van de Coolblue-productfeed. Logboek 319 noemt die lijst ("Product Feed List Download").
- Het thema werkt zoals bedoeld (geen fout, geen secret in de melding, vorige toestand ongewijzigd; niets op de site).
- Mandy moet de **download-URL van de Coolblue NL-productfeed** zetten: in Awin via Toolbox > Create-a-Feed (Coolblue NL, CSV, gzip, met de kolommen merchant_product_id, search_price, in_stock, merchant_image_url, merchant_deep_link). Herkenbaar aan `/datafeed/download/` en (volgens het voorbeeldbestand, kolom data_feed_id) `fid/95886`; niet `/datafeed/list/`.

## Ronde 59 (26 oktober 2026): Coolblue live

Mandy heeft de download-URL van de Coolblue NL-productfeed in wp-config.php gezet en gaf akkoord: **"ja, Coolblue live"**.

- Ronde (beheerroute): gzip, **2.324 producten**, feed vers.
- `scripts/ronde55_coolblue_data.py --schrijf`: blok coolblue bij M002, M006, M007, M008, M011, M015, M018; verder niets veranderd (gecontroleerd). Kopie: `backups/modellen-voor-ronde55.json` (niet in git). M052-M058 overgeslagen (niet live).
- Tweede ronde: **6 van de 7 gevonden en op voorraad**: M006 950, M007 1.249, M008 729, M011 1.129, M015 1.599, M018 2.499 euro. **M002 (975016, Navimow i206 AWD) staat niet in de feed**: geen Coolblue-regel (verschijnt vanzelf als hij terugkomt).
- `scripts/ronde55_coolblue_teksten.py --schrijf` (md-versie `tekstwijzigingen-coolblue-affiliate_1.md`): #76, #77, #80, #81 (+ slotalinea), #82, #83 (rij Coolblue en Awin), footer en de advertentie-tekst; alle pagina's bleven gepubliceerd, inhoud zoals bedoeld. Kopie: `backups/coolblue-teksten-voor-20261026-133546.json`. Terugdraaien: `scripts/ronde55_coolblue_terug.py --schrijf`.
- LiteSpeed geleegd via de dataroute.

### Controles (live)
- Momentopname alle 21 openbare adressen vóór en na: **kaarten, scores en volgorde overal gelijk, Bol-links per pagina gelijk**. Tekstverschillen alleen: de Coolblue-teksten (#76, #77, #80, #81, #82, #83, footer), de advertentie-regel en de Coolblue-regels op hub (M015, M008, M011), pagina 1 (M015, M008, M006, M011), Navimow (M015, M018) en Gardena (M011), steeds "… euro. Prijs bij Coolblue, bijgewerkt om 14:35.", "Bekijk bij Coolblue", "Je gaat naar Coolblue. Bron: Coolblue."
- Links (alleen gelezen, niet gevolgd): alle in de vorm `https://www.awin1.com/cread.php?awinmid=85161&awinaffid=3126598&clickref=<model-slug>&ued=https%3A%2F%2Fwww.coolblue.nl%2Fproduct%2F…`, `rel="sponsored nofollow"`, clickref bijv. `m011-gardena-robotmaaier`.
- Hub, pagina 1, Navimow, Gardena en affiliate-melding op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[" of "{"; invulvelden alleen de bestaande tuinkeuzehulp.
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten (`/bol-prijs`: 11 Bol-modellen, 6 Coolblue, no-store). Bol-controle: 16 Bol-regels op 21 adressen, 0 fouten (per pagina gelijk aan vóór).
- **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), want de footer en de teksten staan op alle pagina's.

## Ronde 60 (26 oktober 2026): M046-M058 en M007, conceptpagina worx-robotmaaier

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository), `pagina-worx-robotmaaier.md`, `modellen-teksten-worx.json`. **Niets gepubliceerd.**

### 1. Modelgegevens (dataroute, `scripts/ronde60_upload.py`)
- **De 43 andere live modellen en de algemene velden ongewijzigd** (het script weigert als er meer verandert; de xlsx wijkt bij bestaande modellen op veel plekken af van live, dat is bewust niet overgenomen). Kopie vooraf: `backups/modellen-voor-ronde60.json` (niet in git). **57 modellen live.**
- **M007 (Eufy E18):** stond live leeg (alleen het blok coolblue); nu de kernvelden uit de xlsx (niveau basis), beschikbaarheid nieuw, fabrikantpagina eufy.com. Naam, slug, coolblue, kosten en scores gelijk; geen score.
- **M046-M058** nieuw uit `excel_naar_json.py`, met fabrikantpagina. Geen EAN, Bol of prijs. M046 en M047 met de teksten uit `modellen-teksten-worx.json` (toegevoegd aan `scripts/modellen_teksten.json` en `modellen_analyse.json`). M052-M058 met het blok coolblue uit het blad Coolblue (zichtbaar pas als ze een kaart krijgen).
- **Omzetter aangevuld** (`excel_naar_json.py`, `bron_velden`): "Veiligheid (pincode, alarm, GPS, geofence, mes-stop, detectie)" (de velden staan tussen de haakjes), "IP / …", en "Kernvelden: navigatie / draad / oppervlak / …" (open punt uit ronde 52). Zonder die aanvulling kreeg M047 geen veiligheid en dus geen score, en M046 geen IP-klasse. Effect op bestaande modellen alleen in de omzetting (M028-M045 krijgen oppervlak en navigatie, M035 veiligheid en IP); live niet doorgevoerd, want bestaande modellen bleven ongewijzigd.
- Functiescores (themacode `inc/score.php`): **M046 72,3, M047 72,3** (gelijk aan de md). M007 en M048-M058 geen score (M053 en M056 missen het onderdeel app). Bestaande scores ongewijzigd (M001 75,9 … M027 55,0).
- **Controle:** momentopname van alle 21 openbare adressen vóór en na (Chromium, na rmk.js): **kaarten, scores, volgorde, Bol- en Coolblue-links én zichtbare tekst overal gelijk**. "Worx", "Landroid", "Eufy E18", "C15", "RockNeo", "A3000", "max 1200", "free 1500" en `data-model` van M007/M046-M058 komen op geen enkele openbare pagina voor.

### 2. Conceptpagina worx-robotmaaier (id 24, concept)
- Gebouwd met `scripts/ronde60_bouw.py` (afgeleid van ronde 52, patroon pagina-merk), inhoud in `scripts/ronde60/worx.json`, op de site gezet met `scripts/ronde60_pagina.py`. Het lege sjabloon "Worx robotmaaier" van 6 oktober (id 24) is bijgewerkt; oude versie als revisie 151 en in `backups/ronde60-pagina24-voor.json` (niet in git).
- **Bovenliggende pagina:** het sjabloon hing onder #19 (/merken/); nu bovenaan, zoals Stihl, dus straks /worx-robotmaaier/ (het linkscript gaat daarvan uit).
- Yoast-metabeschrijving uit de md: "Welke Worx Landroid past bij jouw tuin? Vision Cloud WR303E, WR365E, WR312E en WR342E plus de modellen met draad vergeleken op oppervlak, helling en kosten."
- Kaarten alleen M046 en M047, in die volgorde, beide 72,3. **Geen Bol- of Coolblue-regel** (Worx staat in geen van beide bladen), alleen "Bekijk de actuele prijs" naar eu.worx.com. M048-M051 alleen in de tabel; in de tabellen linken alleen WR303E en WR365E naar hun kaart.
- Bronnen uit het blad Bronnen (eu.worx.com "Fabrikant", de pdf op storage.onpage.it "Handleiding", manualslib.com "Handleiding (kopie op manualslib.com)", appwinkels; geen Amazon of "niet gevonden"): M046 8, M047 6, M048-M049 2, M050-M051 1 regel(s).
- "Meer lezen": beste, zonder draad, vergelijken, kosten, zonder grensdraad (geen mesjes: geen Worx-mesjes op die pagina). Navimow, Husqvarna, Gardena en Stihl komen via het linkscript.
- Controle (weergegeven inhoud in de omhulling van de hub, 390 en 1440 px): geen horizontale scroll, 0 JavaScript-fouten, geen verzoek naar bol.com/awin/coolblue, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan; interne links (/, auteur, hoe-we-beoordelen, kosten, hub, zonder draad, vergelijken, zonder grensdraad) allemaal HTTP 200.
- **Download:** `paginatekst-worx.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository).

### 3. Links: klaargezet, niet gedraaid (`scripts/ronde60_links.py`)
- Hub "Meer lezen" en pagina 1 (na de Stihl-regel): "Alle Worx Landroid-modellen vergeleken: zie Worx robotmaaier."
- Navimow-, Husqvarna-, Gardena- en Stihl-pagina, "Meer lezen": "Worx robotmaaier: de Landroid-modellen vergeleken."
- Worx-pagina, "Meer lezen": Segway Navimow, Husqvarna, Gardena en Stihl (zelfde teksten als op de andere merkpagina's).
- Weigert zolang #24 geen status publish heeft (getest). Alle zeven ankers komen nu precies één keer voor (proef zonder die controle).

### Controles
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 16 Bol-regels op 21 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan)
- Worx-kaarten hebben geen verbindingschip (geen regel in `verbinding_toewijzing.json` voor M046/M047); de kaart toont "Geluid 57 dB", de tabel "57 dB(A) gegarandeerd".
- M057 (RockNeo Q110): de fabrikantpagina in de xlsx is een coolblue.nl-adres (geen Roborock-pagina gevonden). Zo geüpload; niet zichtbaar zolang er geen kaart is.
- M053 en M056: onderdeel app ontbreekt in de omzetting (geen score); nakijken als ze een kaart krijgen.

### Nog te doen
- [ ] Mandy: CDN legen; de Worx-pagina nalezen en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde60_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 61 (26 oktober 2026): Worx-pagina gepubliceerd, links gezet

Mandy heeft /worx-robotmaaier/ (#24) gepubliceerd. De live inhoud wijkt alleen af van `scripts/ronde60/worx.json` in het auteursblok (in de editor omgezet van patroonverwijzing naar uitgeschreven HTML, revisie 341, net als bij Stihl); verder gelijk, metabeschrijving zoals gezet.

### Links (`scripts/ronde60_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Er stond nog geen enkele Worx-link. Kopie: `backups/ronde60-links-voor-20261026-143943.json` (niet in git). Alle zeven pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd, en live gecontroleerd:
  - hub #10 ("Meer lezen") en pagina 1 #11 ("De modellen een voor een"), na de Stihl-regel: "Alle Worx Landroid-modellen vergeleken: zie Worx robotmaaier.";
  - Navimow #264, Husqvarna #20, Gardena #21 en Stihl #22, "Meer lezen": "Worx robotmaaier: de Landroid-modellen vergeleken.";
  - Worx #24, "Meer lezen": Segway Navimow ("alle modellen die nu nieuw te koop zijn"), Husqvarna, Gardena en Stihl.

### Controles
- Momentopname van alle 22 openbare adressen (nu met /worx-robotmaaier/) vóór en na: **kaarten, scores en volgorde overal gelijk**, Bol- en Coolblue-links per pagina gelijk. Tekstverschillen alleen de nieuwe zinnen, de datums "bijgewerkt/nagekeken op 26 oktober" (automatisch) en de volgorde in "Onlangs bijgewerkt" (home, auteurspagina).
- Worx-pagina live: WR303E 72,3 · WR365E 72,3; geen Bol- of Coolblue-regel.
- De zeven gewijzigde pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}". Invulvelden alleen de bestaande tuinkeuzehulp (hub, pagina 1).
- Alle 15 interne adressen in de inhoud: HTTP 200. Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 16 Bol-regels op 22 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/worx-robotmaaier/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /worx-robotmaaier/.

## Ronde 62 (26 oktober 2026): Husqvarna-pagina, GPS-sectie en drie vragen (zonder thema-zip)

Uitgevoerd met `scripts/ronde62_husqvarna.py` (proefdraai zonder meldingen, daarna `--schrijf`). Kopieën vooraf: `backups/ronde62-husqvarna-voor-20261026-144600.json` en `-144744.json` (inhoud en status van #20, niet in git). #20 bleef gepubliceerd; inhoud zoals bedoeld.

- **Nieuwe sectie** "Husqvarna robotmaaier met GPS: welke Automower heeft het?" (id `husqvarna-robotmaaier-met-gps-welke-automower-heeft-het`) met de alinea uit de opdracht, direct vóór "Waar op te letten". **Let op:** die kop bestaat precies één keer, maar staat op deze pagina **ná** de veelgestelde vragen. De sectie staat dus tussen de FAQ en "Waar op te letten", zoals de opdracht letterlijk vraagt (de terugvaloptie "vóór de veelgestelde vragen" gold alleen als de kop anders heette). Moet ze vóór de FAQ, dan is dat een kleine verschuiving.
- **Veelgestelde vragen:** drie vragen achteraan toegevoegd (na "Is de Automower 105 nog te koop?"): "Welke Husqvarna Automower heeft GPS?", "Is er een Husqvarna robotmaaier zonder draad?", "Waar kan ik een Husqvarna Automower kopen?", met de antwoorden uit de opdracht.
- **Inhoudsopgave:** de pagina heeft er geen; niets toegevoegd.

### Controles
- Momentopname van alle 22 openbare adressen vóór en na: **kaarten, scores en volgorde overal gelijk** (Husqvarna: 410VE NERA 87,3 · 310E NERA 69,5 · 305E NERA 69,5 · 305 52,7), Bol- en Coolblue-links gelijk. Tekstverschillen alleen de nieuwe sectie en vragen en de volgorde in "Onlangs bijgewerkt" (home, auteurspagina).
- #20 op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}", geen invulveld.
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 16 Bol-regels op 22 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

## Ronde 63 (26 oktober 2026): Husqvarna-sectie verplaatst, conceptpagina mova-dreame-robotmaaier (zonder thema-zip)

Aangeleverd: `pagina-mova-dreame-robotmaaier.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository). **Niets gepubliceerd.** Modelgegevens niet gewijzigd.

### 1. Husqvarna-pagina (#20, gepubliceerd): sectie GPS verplaatst
- `scripts/ronde63_husqvarna.py` (proefdraai zonder meldingen, daarna `--schrijf`). **Kopie vooraf:** `backups/ronde63-husqvarna-voor-20261026-150122.json` (inhoud en status van #20, niet in git).
- De sectie "Husqvarna robotmaaier met GPS: welke Automower heeft het?" (uit ronde 62) staat nu direct vóór de kop "Veelgestelde vragen" (dus na "Meer lezen"). Het script controleert dat alleen de volgorde verandert (zelfde tekens, zelfde blokken). #20 bleef gepubliceerd; inhoud zoals bedoeld.
- Live: kopvolgorde … Wat met de Automower 105? · Meer lezen · **Husqvarna robotmaaier met GPS** · Veelgestelde vragen · Waar op te letten · Wat we nog niet weten · Bronnen. Momentopname van alle 22 openbare adressen vóór en na: enige verschil de plaats van deze sectie; kaarten, scores, volgorde, Bol- en Coolblue-links overal gelijk.

### 2. Conceptpagina mova-dreame-robotmaaier (id 351, concept)
- **Er bestond geen concept met deze slug** (ook niet in de prullenbak; geen pagina met "Mova" of "Dreame" in de titel). Daarom een nieuw concept, bovenaan (geen bovenliggende pagina).
- Gebouwd met `scripts/ronde63_bouw.py` (afgeleid van ronde 60, patroon pagina-merk), inhoud in `scripts/ronde63/mova-dreame.json`, op de site gezet met `scripts/ronde63_pagina.py`.
- **Yoast-metabeschrijving uit de md:** "Mova of Dreame robotmaaier? LiDAX Ultra 800 en 1200 en Dreame A1 Pro vergeleken op LiDAR, oppervlak, link-module, garantie en kosten, met bron en datum." (live gecontroleerd). Kruimelpad "Mova of Dreame robotmaaier".
- Kaarten M004, M005, M008 in die volgorde, met de teksten die al in de modelgegevens staan: **80,5 · 80,5 · 78,6** (gelijk aan de md en aan hub/pagina 1). Prijsblok van het thema:
  - M004 en M005: alleen "Bekijk de actuele prijs" (nl.mova.tech). De prijstaak geeft voor beide nu geen Bol-aanbod; ook op hub en pagina 1 heeft M005 op dit moment geen Bol-regel. Geen van beide staat in het blad Coolblue.
  - M008: Bol-regel (719 euro) en Coolblue-regel (729 euro), clickref `m008-mova-dreame-robotmaaier`, met de advertentie-regel en "Foto: bol.com".
- In de tabellen linken de drie modelnamen naar hun kaart. Tekstlinks: Hoe we beoordelen (#scoremodel), robotmaaier zonder grensdraad, robotmaaier kosten, mailto. "Meer lezen": beste, zonder draad, vergelijken, kosten, mesjes; Navimow en Worx komen via het linkscript (zoals gevraagd).
- Bronnen uit het blad Bronnen: handleidingen (pdf's van Mova en Dreame op cdn.shopify.com), nl.mova.tech, us.mova.tech, nl./ee.dreametech.com ("Fabrikant"), appwinkels. Weggelaten: winkels (o.a. de datasheet op media.hornbach.de, MediaMarkt, alza, agrieuro), Bol en de rijen "niet gevonden". M004 10, M005 8, M008 8 regels.
- **Let op:** de zin "Dreame NL verkoopt een verlenging van een jaar voor 79 euro" heeft geen bronregel op de pagina: de enige rij (M008 Garantie, nl.dreametech.com/products/a1-pr…) heeft status "niet gevonden" en valt dus weg.

### 3. Links: klaargezet, niet gedraaid (`scripts/ronde63_links.py`)
- Hub "Meer lezen" en pagina 1 (na de Worx-regel): "Mova en Dreame: de LiDAR-robotmaaiers vergeleken, zie Mova of Dreame robotmaaier."
- Navimow-, Husqvarna-, Gardena-, Stihl- en Worx-pagina, "Meer lezen": "Mova of Dreame robotmaaier: de LiDAR-modellen vergeleken."
- Mova/Dreame-pagina, "Meer lezen": Segway Navimow ("alle modellen die nu nieuw te koop zijn") en Worx ("de Landroid-modellen vergeleken").
- Weigert zolang #351 geen status publish heeft (getest, ook met `--schrijf`). Met `--proef-concept` (alleen lezen): alle acht ankers precies één keer gevonden, geen meldingen.

### Controles
- Concept (weergegeven inhoud in de omhulling van de hub, 390 en 1440 px): geen horizontale scroll (de modellentabel schuift op 390 px binnen haar vak, 905 px in 349 px), 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan, geen verzoek naar bol.com/awin/coolblue. Interne links (/, auteur, hoe-we-beoordelen met #scoremodel en #verdienmodel, zonder grensdraad, kosten, hub, zonder draad, vergelijken, mesjes; en voor het linkscript Navimow en Worx) allemaal HTTP 200; het eigen adres geeft als concept 404.
- Momentopname van alle 22 openbare adressen na het aanmaken van het concept: geen enkel verschil (kaarten, scores, volgorde, winkel-links, tekst). "Mova of Dreame" en "mova-dreame" komen op geen openbare pagina voor.
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 16 Bol-regels op 22 adressen, 0 fouten.
- **Download:** `paginatekst-mova-dreame.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan)
- Bronregel voor de Dreame-garantieverlenging (79 euro) ontbreekt, zie boven.
- M004/M005 tonen geen Bol-regel zolang de prijstaak geen aanbod vindt (vanzelf terug zodra bol.com weer aanbod heeft).

### Nog te doen
- [ ] Mandy: CDN legen; de Mova/Dreame-pagina nalezen en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde63_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 64 (26 oktober 2026): Mova/Dreame-concept, groep en merken (zonder thema-zip)

Uitgevoerd met `scripts/ronde64_mova_dreame.py` (proefdraai zonder meldingen, daarna `--schrijf`). **Kopie vooraf:** `backups/ronde64-pagina351-voor-20261026-172429.json` (inhoud, status en meta van #351, niet in git). #351 bleef concept; inhoud zoals bedoeld; metabeschrijving ongewijzigd. **Niets gepubliceerd.**

- **Live inhoud wijkt af van `scripts/ronde63/mova-dreame.json`:** het auteursblok is in de editor omgezet van patroonverwijzing naar uitgeschreven HTML (revisie 352, 17:10), net als bij Stihl en Worx. Het script bouwt op de live inhoud; die wijziging is blijven staan. Opnieuw bouwen met `ronde63_bouw.py` zou deze ronde weghalen.
- Elk anker precies één keer gevonden; de nieuwe teksten stonden er nog niet.
1. Direct na de alinea "Het korte antwoord.": "**Mova en Dreame: één groep, twee merken.** Mova is een merk van de Dreame-groep. … eigen modellen, apps en garantie." (rechte aanhalingstekens rond "Dreame Mova"; WordPress toont ze gekruld).
2. Veelgestelde vragen, vooraan: "Is Mova hetzelfde als Dreame?" en "Wat is een Dreame Mova LiDAX Ultra 1200?" met de antwoorden uit de opdracht (nu 7 vragen).
3. Bronnen: nieuw kopje "Mova en Dreame" tussen de Dreame A1 Pro-bronnen en "Scoremodel", met "Persbericht van Mova en Dreame (Business Wire, 21 oktober 2024)" → https://www.businesswire.com/news/home/20241021856800/de, chip "Persbericht". **Geen "geraadpleegd op"-datum:** businesswire.com was vanuit deze omgeving niet bereikbaar, dus de link is niet geopend of gecontroleerd.

### Controles
- Concept (weergegeven inhoud in de omhulling van de hub, 390 en 1440 px): geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan. Kaarten en scores gelijk aan ronde 63: **Mova LiDAX Ultra 800 80,5 · Ultra 1200 80,5 · Dreame A1 Pro 78,6**, prijsregels gelijk.
- Momentopname van alle 22 openbare adressen: geen enkel verschil (kaarten, scores, volgorde, winkel-links, tekst).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; de Mova/Dreame-pagina nalezen (ook of de Business Wire-link werkt) en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde63_links.py --schrijf` (ankers raken deze ronde niet), daarna links en pagina's controleren en de cache legen.

## Ronde 65 (26 oktober 2026): Mova/Dreame-pagina gepubliceerd, links gezet; ronde 64 niet meegepubliceerd

Mandy heeft /mova-dreame-robotmaaier/ (#351) gepubliceerd (metabeschrijving zoals gezet, geen bovenliggende pagina).

### Ronde 64 staat niet op de gepubliceerde pagina
- Revisies van #351: 352 (17:10, auteursblok omgezet), **353 (ronde 64: alinea "één groep, twee merken", twee vragen, bron Business Wire)**, **354 (publicatie): precies gelijk aan 352** en aan de kopie `backups/ronde64-pagina351-voor-20261026-172429.json`. Waarschijnlijk is gepubliceerd vanuit een editortab die nog de versie van vóór ronde 64 had (net als bij Stihl, ronde 54).
- Niet teruggezet (gepubliceerde pagina, niet gevraagd). Terugzetten kan met `scripts/ronde64_mova_dreame.py` na een kleine aanpassing (het weigert nu omdat #351 geen concept meer is); de ankers staan er nog. Op Mandy's woord, en eerst de pagina in de editor herladen.

### Links (`scripts/ronde63_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Er stond nog geen enkele Mova/Dreame-link. Kopie: `backups/ronde63-links-voor-20261026-173128.json` (niet in git). Alle acht pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd, en live gecontroleerd:
  - hub #10 ("Meer lezen") en pagina 1 #11 ("De modellen een voor een"), na de Worx-regel: "Mova en Dreame: de LiDAR-robotmaaiers vergeleken, zie Mova of Dreame robotmaaier.";
  - Navimow #264, Husqvarna #20, Gardena #21, Stihl #22 en Worx #24, "Meer lezen": "Mova of Dreame robotmaaier: de LiDAR-modellen vergeleken.";
  - Mova/Dreame #351, "Meer lezen": Segway Navimow ("alle modellen die nu nieuw te koop zijn") en Worx ("de Landroid-modellen vergeleken").

### Controles
- Momentopname van alle 23 openbare adressen (nu met /mova-dreame-robotmaaier/) vóór en na: **kaarten, scores en volgorde overal gelijk**, Bol- en Coolblue-links per pagina gelijk. Tekstverschillen alleen de tien nieuwe regels en de volgorde in "Onlangs bijgewerkt" (home, auteurspagina).
- Mova/Dreame-pagina live: Mova LiDAX Ultra 800 80,5 · Ultra 1200 80,5 · Dreame A1 Pro 78,6.
- De acht gewijzigde pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{" of "}", alle ankers bestaan. Invulvelden alleen de bestaande tuinkeuzehulp (hub, pagina 1). (In de console alleen bol-foto's van media.s-bol.com die vanuit deze omgeving niet laden.)
- Alle 16 interne adressen in de inhoud: HTTP 200. Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 17 Bol-regels op 23 adressen (+1: M008 op de Mova/Dreame-pagina), 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/mova-dreame-robotmaaier/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /mova-dreame-robotmaaier/.
- [ ] Mandy: beslissen of ronde 64 (alinea, twee vragen, bron) alsnog op de pagina moet; daarbij de pagina eerst in de editor herladen.

## Ronde 66 (26 oktober 2026): Mova/Dreame-pagina (gepubliceerd) compleet gemaakt

Mandy: "check de pagina en zet alles correct erin, 100% compleet".

### Wat er mis was
- Revisie **363** (18:36, na het linkscript van ronde 65) is opnieuw opgeslagen vanuit een editortab met de oude versie: precies gelijk aan de publicatieversie 354. Daardoor ontbraken op #351 **ronde 64** (alinea, twee vragen, bron Business Wire) én de twee regels onder "Meer lezen" (Navimow, Worx). In 363 zaten geen bewuste wijzigingen (titel en inhoud gelijk aan 354). De regels op de zeven andere pagina's stonden er nog.

### Hersteld (pagina bleef gepubliceerd)
1. `scripts/ronde64_mova_dreame.py --gepubliceerd --schrijf` (nieuwe optie: ook op een gepubliceerde pagina, status blijft gelijk). Kopie: `backups/ronde64-pagina351-voor-20261026-173840.json`. Alinea, twee vragen vooraan, bron "Mova en Dreame" vóór Scoremodel: elk anker precies één keer.
2. `scripts/ronde65_mova_links_herstel.py --schrijf`: alleen op #351 de regels Segway Navimow en Worx onder "Meer lezen". Kopie: `backups/ronde65-pagina351-voor-20261026-173957.json`.
- **Live inhoud is nu precies revisie 353 (ronde 64) plus de twee regels**; metabeschrijving ongewijzigd.

### Controle op volledigheid (live, openbaar adres)
- Elke tekst uit `pagina-mova-dreame-robotmaaier.md` (alinea's, tabelcellen, lijstpunten, koppen), plus ronde 64 en de links: aanwezig.
- Veelgestelde vragen (opengeklapt): **7 vragen, tekst en volgorde precies** zoals md + ronde 64 (de twee nieuwe vooraan).
- Alle interne links uit de md-instructie staan erop: /beste-robotmaaier/, /robotmaaier-zonder-draad/, /robotmaaier-zonder-grensdraad/, /robotmaaier-test-vergelijking/, /robotmaaier-kosten/, /robotmaaier-mesjes/, /segway-navimow-robotmaaier/, /worx-robotmaaier/, /hoe-we-beoordelen/. Business Wire-link aanwezig (niet geopend: vanuit deze omgeving niet bereikbaar).
- 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, ankers in orde. Kaarten 80,5 · 80,5 · 78,6.
- Momentopname alle 23 openbare adressen: kaarten, scores, volgorde en winkel-links gelijk; tekstverschil alleen op /mova-dreame-robotmaaier/ (de herstelde teksten).
- LiteSpeed geleegd via de dataroute. **Mandy: CDN-cache legen**, en **sluit of herlaad alle open editortabs van deze pagina** vóór ze opnieuw op Opslaan/Bijwerken drukt; anders gaat dit weer verloren.

### Nog te doen
- [ ] Mandy: editortabs van #351 sluiten/herladen; CDN legen; Search Console: indexering aanvragen voor /mova-dreame-robotmaaier/.

## Ronde 67 (26 oktober 2026): M007, M050-M064 met Bol-blok, conceptpagina eufy-robotmaaier (zonder thema-zip)

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository), `pagina-eufy-robotmaaier.md`, `modellen-teksten-eufy.json`. **Niets gepubliceerd.**

### 1. Modelgegevens (dataroute, `scripts/ronde67_upload.py`)
- **De 47 andere live modellen (M001-M049 zonder M007) en de algemene velden ongewijzigd** (het script weigert als er meer verandert). Kopie vooraf: `backups/modellen-voor-ronde67.json` (niet in git). **63 modellen live.**
- **M007 en M050-M058** (stonden al live) vervangen door de omzetting: nu met EAN en blok `bol` (productlink, afbeelding 550 px) uit het blad Bol, fabrikantpagina, en M007/M052/M053 met de teksten uit `modellen-teksten-eufy.json` (toegevoegd aan `scripts/modellen_teksten.json` en `modellen_analyse.json`). Id, slug, naam en blok coolblue gelijk (gecontroleerd). M007, M052, M054, M055, M057 en M058 zijn geen niveau basis meer; M057 heeft nu de Roborock-pagina als fabrikantpagina.
- **M059-M064** (Mova LiDAX Ultra 1600, Ultra 1000/1600/2000 AWD, ViAX 250, ViAX 500) nieuw, niveau basis, fabrikantpagina nl.mova.tech; geen EAN, Bol, Coolblue of prijs.
- **Omzetter aangevuld** (`excel_naar_json.py`): veldnamen "Navigatie / draad / zones / no-go / schema", "Zones / no-go / schema", "App iOS/Android / …", "App / knoppen / OTA / smart home" en "Slimme-thuiskoppeling". Zonder die aanvulling kregen M007, M052, M053 en M055-M058 geen bron voor app iOS/Android, kaart en schema, en dus geen app-score. "App" als eerste deel = de kolom "App iOS én Android" (waarde 1 in Modellen; de Scores van het Excel-bestand rekenen er ook mee).
- Functiescores (themacode): **M006 63,2 (ongewijzigd), M007 63,2, M052 62,3, M053 62,3** (gelijk aan md en blad Scores). Verder M054 46,4, M055 60,9, M056 84,1, M057 84,1 (gelijk aan het blad Scores; nergens zichtbaar). M058 geen score (alarm leeg door bronstatus; Excel 79,5). M050, M051, M059-M064 geen score.
- **Controle:** momentopname van alle 23 openbare adressen vóór en na de upload (Chromium, na rmk.js): **kaarten, scores, volgorde, Bol- en Coolblue-links en zichtbare tekst overal gelijk**; geen `data-model` en geen naam van de nieuwe modellen op een openbare pagina.
- **Bol-ronde** (beheerroute) direct na de upload, zodat de nieuwe EAN's een uitkomst hebben (anders staat de knop er zonder prijs): ok 16, geen aanbod 5, fout 0. Nieuw met aanbod (nieuw, geen pre-order): M007 1.238,72 (bol.com), M050 368,44, M052 819 (Anker Direct, partner), M054 799, M055 1.013, M056 799, M057 1.099. **Geen aanbod: M051, M053, M058** (dus geen Bol-regel). Bestaand: M004 en M016 geen aanbod; **M005 heeft weer aanbod** (partner), daardoor staat er nu een Bol-regel bij M005 op /beste-robotmaaier/, /robotmaaier-zonder-draad/ en /mova-dreame-robotmaaier/. Dat komt door de markt, niet door de modelgegevens (M005 ongewijzigd). Kaarten, scores en volgorde bleven ook na de ronde overal gelijk.

### 2. Tekst van pagina-eufy-robotmaaier.md tegen het Excel-bestand
- **Oppervlak, helling, geluid, verbinding en score per model: geen afwijkingen.** E15 Solo 800 m², E18 1.200 m², C15 en C15 Solo 500 m²; helling alle vier 32,5% (tegenstrijdig, laagste waarde); geluid 66,3 / 66,3 / 58,2 / 58,2 dB(A) (LWA); 4G ingebouwd bij E15/E18, losse 4G-module van 99 euro bij de C15; 63,2 / 63,2 / 62,3 / 62,3. Ook garantie, pincode/kinderslot, alarm, mes-stop bij de C15, app-rating (Google Play 4,12 en 4,07 ≈ 4,1) en databundel kloppen.
- **Gemeld, niet aangepast:**
  1. "Bij de C15 moet er wifi bij het gazon zijn" (en minpunt "Wifi bij het gazon nodig" bij M052/M053): geen bronregel van Eufy; alleen Coolblue-klantreviews ("wifi nodig", "wifi 2,4 GHz nodig").
  2. "C15 Solo: de goedkoopste route in de reeks": het blad Prijzen heeft geen prijzen voor M007, M052 en M053 (alleen M006); niet te controleren.
  3. "De extra installatiekosten zijn nul": alleen M006 heeft een bronregel. M007, M052 en M053 hebben 0 in Modellen (uitleg in Opmerking) maar geen bronregel, dus geen installatiekosten in hun modelgegevens.
  4. EAN M052: blad Bol 0194644319335 (bol-titel "eufy Robotgrasmaaier C15", volgens de opmerking met garage); de kolom Generatie noemt voor de eufy-bundel EAN 194644333072. De Bol-regel van M052 wijst naar het product van het blad Bol.
  5. M053 heeft twee bronregels GPS-tracking (24-10 "1" en 26-10 "0 (was 1)", beide fabrikantclaim). De site toont de waarde uit Modellen (0), maar als bron en datum de eerste regel (24-10).

### 3. Conceptpagina eufy-robotmaaier (id 366, concept)
- Er bestond geen pagina met deze slug of met "Eufy" in de titel (ook niet in de prullenbak): **nieuw concept**, bovenaan (geen bovenliggende pagina).
- Gebouwd met `scripts/ronde67_bouw.py` (afgeleid van ronde 63, patroon pagina-merk), inhoud in `scripts/ronde67/eufy.json`, op de site gezet met `scripts/ronde67_pagina.py`.
- **Yoast-metabeschrijving uit de md** (live gecontroleerd): "Eufy robotmaaier: welke past bij jouw tuin? E15 Solo, E18, C15 en C15 Solo vergeleken op oppervlak, helling, 4G, GPS en kosten, met bron en datum." Kruimelpad "Eufy robotmaaier".
- Kaarten M006, M007, M052, M053 in die volgorde: **63,2 · 63,2 · 62,3 · 62,3**. Prijsblok van het thema:
  - M006: Bol-regel (879 euro) en Coolblue-regel (950 euro); M007: Bol (1.238,72) en Coolblue (1.249); M052: Bol (819, via een partner); **M053: geen Bol-regel** (geen aanbod). Alle vier "Bekijk de actuele prijs" naar eufy.com. clickref `m006-eufy-robotmaaier`, subid `eufy-robotmaaier`.
  - **Coolblue M052/M053:** staan in de modelgegevens, maar de laatste feedronde (ronde 59) was vóór hun blok coolblue; nu "niet in de feed", dus geen regel. Na de nachtelijke ronde (04:20) verschijnen ze vanzelf als ze op voorraad zijn.
- In de tabellen linken E15 Solo, E18, C15 met garage en C15 Solo naar hun kaart. Tekstlinks: Hoe we beoordelen (#scoremodel), robotmaaier zonder grensdraad, robotmaaier kosten, mailto. "Meer lezen": beste, zonder draad, vergelijken, kosten, mesjes en **Worx** (al gepubliceerd; staat in de lijst interne links van de md). Navimow en Mova/Dreame komen via het linkscript (opdracht).
- Bronnen uit het blad Bronnen: handleidingen (pdf's op salesforce-knowledge-download.s3…amazonaws.com en de User Guide-pagina's op service.eufy.com), eufy.com en service.eufy.com ("Fabrikant"), appwinkels. Weggelaten: Coolblue, Amazon, x-kom (Poolse winkel), Bol, de rijen "niet gevonden"/winkelclaim, en de EU-conformiteitsverklaring van de C15 (pdf 000038406; noemt geen geluidswaarde). M006 9, M007 5, M052 12, M053 10 regels.

### 4. Links: klaargezet, niet gedraaid (`scripts/ronde67_links.py`)
- Hub "Meer lezen" en pagina 1 (na de Mova/Dreame-regel): "Alle Eufy-robotmaaiers vergeleken: zie Eufy robotmaaier."
- Navimow-, Husqvarna-, Gardena-, Stihl-, Worx- en Mova/Dreame-pagina, "Meer lezen": "Eufy robotmaaier: de E15, E18 en C15 vergeleken."
- Eufy-pagina, "Meer lezen" (na Worx): Segway Navimow ("alle modellen die nu nieuw te koop zijn") en Mova of Dreame ("de LiDAR-modellen vergeleken").
- Weigert zolang #366 geen status publish heeft (getest, ook met `--schrijf`). Met `--proef-concept`: alle negen ankers precies één keer gevonden, geen meldingen.

### 5. Controles
- Concept (weergegeven inhoud in de omhulling van de hub, 390 en 1440 px): geen horizontale scroll (de modellentabel schuift op 390 px binnen haar vak, 785 px in 349 px), 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan, geen verzoek naar bol.com/awin/coolblue. (In de console alleen bol-foto's van media.s-bol.com die vanuit deze omgeving niet laden.)
- Alle tekst uit de md staat op de weergegeven pagina (automatisch nagelopen: 0 ontbrekend).
- Interne links (/, auteur, hoe-we-beoordelen, kosten, hub, zonder draad, vergelijken, zonder grensdraad, mesjes, Worx; en voor het linkscript Navimow en Mova/Dreame): allemaal HTTP 200; het eigen adres geeft als concept 404.
- Momentopname van alle 23 openbare adressen na het aanmaken van het concept: geen verschil met na de Bol-ronde.
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 20 Bol-regels op 23 adressen (+3: M005), 0 fouten.
- **Download:** `paginatekst-eufy.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan)
- Verbindingschip: de kaart van M006 toont "Verbinding 4G", M007, M052 en M053 hebben geen chip (geen regel in `scripts/verbinding_toewijzing.json`). Op de Eufy-pagina dus ongelijk.
- De vijf meldingen bij punt 2.
- M058: geen score (alarm leeg door bronstatus), het Excel-bestand rekent 79,5. Niet zichtbaar.

### Nog te doen
- [ ] Mandy: CDN legen; de Eufy-pagina nalezen (ook de meldingen bij punt 2) en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde67_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 68 (31 oktober 2026): M059-M064 met teksten, Mova-pagina vervangen door versie 2 (zonder thema-zip)

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository), `pagina-mova-robotmaaier-v2.md`, `modellen-teksten-mova.json`.

### 1. Modelgegevens (dataroute, `scripts/ronde68_upload.py`)
- Omzetting met `excel_naar_json.py` (ongewijzigd). **M001-M058 en de algemene velden ongewijzigd** (het script weigert anders); de omzetting van het nieuwe Excel-bestand wijkt voor veel bestaande modellen af (specs, prijs, beschikbaarheid; M019 valt eruit), maar die zijn bewust niet overgenomen. Kopie vooraf: `backups/modellen-voor-ronde68.json` (niet in git). **63 modellen live.**
- **M059-M064** vervangen door de omzetting; id, slug, naam en fabrikantpagina (nl.mova.tech) gelijk. M059, M060, M063 en M064 zijn geen niveau basis meer en hebben de teksten uit `modellen-teksten-mova.json` (toegevoegd aan `scripts/modellen_teksten.json` en `modellen_analyse.json`). M061 en M062 ongewijzigd (basis).
- **Blok bol:** geen van M059-M064 staat in het blad Bol (en niet in Coolblue): geen EAN, Bol, Coolblue of prijs. De Bol-blokken van de bestaande modellen bleven zoals ze waren.
- Functiescores (themacode): **M059 87,3 · M060 87,3 · M064 75,9 · M063 68,6**; M004 80,5, M005 80,5, M008 78,6 ongewijzigd. Gelijk aan het blad Scores en de md. M061/M062 geen score.
- **Controle:** momentopname van alle 24 openbare adressen (Eufy-pagina is inmiddels gepubliceerd) vóór en na: kaarten, scores, volgorde, Bol- en Coolblue-links en zichtbare tekst **overal gelijk**; geen openbare pagina noemde de nieuwe modellen.

### 2. Tekst van pagina-mova-robotmaaier-v2.md tegen het Excel-bestand
- **Oppervlak, helling, geluid, 4G en score per model: geen afwijkingen** (alle negen rijen van de tabel, ook M061/M062 en de link-moduleprijzen 249 euro en 69/99,99 euro).
- **Gemeld, niet aangepast:**
  1. App-rating: de tekst zegt "MOVAhome-app 2,9 in Google Play"; voor M004 en M005 staat in Modellen en Bronnen **2,7** (5 oktober), voor M059-M064 2,90 (31 oktober). Zelfde app, andere peildatum.
  2. Garantie: "Voor de andere modellen hebben we dat niet gecontroleerd" klopt niet meer: het Excel-bestand heeft voor M059, M060, M063 en M064 garantie met status gecontroleerd (Mova-aftersalesbeleid; bij de ViAX 250 zonder LiDAR).
  3. "Alleen de ViAX 500 heeft onafhankelijke reviews": M004 heeft in Reviews 5 gelezen reviews van MediaMarkt NL (blad Scores: 5 gelezen).
  4. "Mova verkoopt in Nederland acht robotmaaiers": de Opmerking bij M063 noemt een ViAX 300 bij Coolblue; die staat niet in het Excel-bestand. Niet te controleren.
  5. M061 heeft in Modellen geen waarde voor vierwielaandrijving (alleen in de Opmerking: AWD met 4 naafmotoren); de tabel noemt "vierwielaandrijving". Inhoudelijk gelijk, maar zonder veld.

### 3. Pagina /mova-dreame-robotmaaier/ (#351) vervangen
- **Kopie vooraf:** `backups/ronde68-pagina351-voor-20261031-130824.json` en `-131014.json` (inhoud, status, meta; niet in git). Laatste wijziging vóór deze ronde: 26 oktober 18:39 (revisie 365); er stond dus geen latere editorversie.
- Gebouwd met `scripts/ronde68_bouw.py` (afgeleid van ronde 63, patroon pagina-merk), inhoud in `scripts/ronde68/mova.json`, gezet met `scripts/ronde68_pagina.py`. **Status publish, slug en ouder gelijk**; titel uit de md; **Yoast-metabeschrijving uit de md** (live gecontroleerd); kruimeltitel "Mova of Dreame robotmaaier" behouden.
- Kaarten M059, M060, M004, M005, M008, M064, M063 in die volgorde: **87,3 · 87,3 · 80,5 · 80,5 · 78,6 · 75,9 · 68,6**. M061 en M062 alleen in de tabel (zonder kaartlink), hun bronnen wel in de bronnenlijst.
- Behouden van de live pagina: "Meer lezen" (met Navimow en Worx), de bron "Mova en Dreame" (Business Wire) en het uitgeschreven auteursblok. **Toegevoegd onder "Meer lezen": Eufy robotmaaier** (staat in de lijst interne links van de md, pagina is gepubliceerd).
- Prijsblok van het thema: M005 Bol-regel (949 euro, partner), M008 Bol (719) en Coolblue (729); M004 (geen Bol-aanbod) en de nieuwe modellen alleen "Bekijk de actuele prijs".
- Links van andere pagina's naar deze pagina staan er nog (Worx, Stihl, Gardena, Husqvarna, Navimow, hub, pagina 1).

### 4. Controles
- 390 en 1440 px: HTTP 200, geen horizontale scroll (de modellentabel schuift op 390 px binnen haar vak, 833 px in 349 px), 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan (behalve de bestaande footerknop #cookie-instellingen, JavaScript).
- Alle tekst uit de md staat op de weergegeven pagina (automatisch nagelopen: 0 ontbrekend). Alle 12 interne adressen in de inhoud: HTTP 200.
- Momentopname alle 24 openbare adressen na de vervanging: kaarten, scores, volgorde en winkel-links overal gelijk; tekstverschil alleen op deze pagina en de nieuwe titel in "Onlangs bijgewerkt" (home, auteurspagina).
- Bol-controle: 23 Bol-regels op 24 adressen, 0 fouten. Routetest `--na-136 --na-137 --na-1310`: 0 fouten.
- **Download:** `paginatekst-mova.md` (volledige weergegeven tekst, FAQ opengeklapt; in `backups/`, niet in de repository).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan)
- Verbindingschip: M004, M005 en M008 tonen "Verbinding module", M059, M060, M063 en M064 geen chip (geen regel in `scripts/verbinding_toewijzing.json`).
- `scripts/ronde67_links.py` (Eufy-links, nog niet gedraaid) meldt nu "#351: link staat er al"; vóór `--schrijf` de stap voor #351 eruit halen.
- De vijf meldingen bij punt 2.

### Nog te doen
- [ ] Mandy: CDN legen; de vernieuwde Mova-pagina nalezen (ook de meldingen bij punt 2); editortabs van #351 sluiten/herladen vóór opslaan.
- [ ] Mandy: Search Console: indexering opnieuw aanvragen voor /mova-dreame-robotmaaier/.

## Ronde 69 (31 oktober 2026): verbindingschip M059-M064, drie tekstwijzigingen Mova-pagina, Eufy-linkscript (zonder thema-zip)

**Kopie vooraf:** `backups/ronde69-pagina351-voor-20261031-131832.json` (live inhoud gelijk aan `scripts/ronde68/mova.json`) en vlak voor de tekstwijziging `backups/ronde69-tekst-pagina351-voor-20261031-132145.json` (niet in git).

### 1. Verbinding op de kaarten (`scripts/verbinding_toewijzing.json`, `scripts/ronde69_verbinding.py`)
- Vier toewijzingen erbij, alle met bronveld "Verbinding / 4G" (precies één bronregel per model, gecontroleerd, 26 oktober, handleiding NL): **M059 en M060 `ingebouwd`** (chip "4G"; teksten "4G ingebouwd; na het eerste jaar betaald" en "… na 3 jaar betaald"), **M063 en M064 `module`** ("Losse link-module").
- Omzetting opnieuw (`excel_naar_json.py`, ongewijzigd); alleen het veld `verbinding` van deze vier geüpload. Het script weigert als er iets anders verandert (gecontroleerd: alle andere velden en modellen en de algemene velden gelijk). Kopie: `backups/modellen-voor-ronde69.json`.
- Momentopname alle 24 openbare adressen vóór en na: alleen op /mova-dreame-robotmaaier/ vier chips erbij (1600 en 1000 AWD "Verbinding 4G", ViAX 500 en 250 "Verbinding module"); verder overal gelijk.

### 2-4. Tekst Mova-pagina (#351, `scripts/ronde69_mova_tekst.py`)
Elke oude tekst precies één keer gevonden; status, slug, titel en meta ongewijzigd.
- Garantie: "Voor de andere modellen hebben we dat niet gecontroleerd." → "Bij de LiDAX Ultra 1600, de LiDAX Ultra 1000 AWD en de ViAX 500: 3 jaar hoofdeenheid, laadstation, adapter en motoren; 2 jaar accu en LiDAR; messen geen garantie (Mova aftersales-beleid NL). Bij de ViAX 250: 3 jaar hoofdeenheid, laadstation, adapter en motoren; 2 jaar accu; messen geen garantie (Mova aftersales-beleid NL)." (letterlijk uit Modellen/Bronnen, rij Garantie).
- Wat we nog niet weten: de zin over de ViAX 500 vervangen door de zin met de ViAX 500 (6 bij Coolblue) en de LiDAX Ultra 800 (5 bij MediaMarkt NL).
- Het korte antwoord: "acht" → "minstens acht".
- **Let op:** opnieuw bouwen met `scripts/ronde68_bouw.py` uit de md zet deze drie zinnen terug.

### 5. Eufy-linkscript (`scripts/ronde67_links.py`)
- Stap voor #351 eruit (de link staat er sinds ronde 68). Proefdraai: 8 regels toe te voegen, geen meldingen. **Niet gedraaid.**

### Controles
- Mova-pagina op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, ankers in orde (behalve de bestaande footerknop #cookie-instellingen). Kaarten en scores: 87,3 · 87,3 · 80,5 · 80,5 · 78,6 · 75,9 · 68,6.
- Momentopname alle 24 adressen na de tekstwijziging: alleen de drie zinnen op de Mova-pagina anders; kaarten, scores, volgorde en winkel-links overal gelijk. Bol-controle: 23 Bol-regels op 24 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; editortabs van #351 sluiten/herladen vóór opslaan.
- [ ] Claude, op Mandy's woord: `scripts/ronde67_links.py --schrijf` (Eufy-links).

## Ronde 70 (31 oktober 2026): Eufy-links gezet (zonder thema-zip)

Mandy: /eufy-robotmaaier/ (#366) is gepubliceerd.

### Links (`scripts/ronde67_links.py`, zonder de stap voor #351)
- Proefdraai zonder meldingen, daarna `--schrijf`. Kopie: `backups/ronde67-links-voor-20261031-133127.json` (niet in git). Alle acht pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd en live gecontroleerd (openbare HTML, elke Eufy-link **precies één keer**):
  - hub #10 ("Meer lezen") en pagina 1 #11: "Alle Eufy-robotmaaiers vergeleken: zie Eufy robotmaaier.";
  - Navimow #264, Husqvarna #20, Gardena #21, Stihl #22 en Worx #24, "Meer lezen": "Eufy robotmaaier: de E15, E18 en C15 vergeleken.";
  - Eufy #366, "Meer lezen": Segway Navimow en Mova of Dreame.
  - Mova/Dreame #351 had de Eufy-link al (ronde 68): ook daar precies één keer.
- Alle 23 interne adressen in de inhoud van de 24 openbare pagina's: HTTP 200.

### Controles
- Momentopname alle 24 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen alleen de nieuwe regels, plus (automatisch, uit de wijzigingsdatum) "bijgewerkt op 31 oktober 2026" en "Laatst nagekeken op 31 oktober 2026" op de acht gewijzigde pagina's, en de volgorde in "Onlangs bijgewerkt" (home, auteurspagina).
- Alle 24 adressen op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten (alleen bol-foto's van media.s-bol.com die vanuit deze omgeving niet laden), geen "[", "]", "{", "}", alle ankers bestaan (behalve de footerknop #cookie-instellingen, JavaScript). Invoervelden alleen de bestaande hulpmiddelen: tuinkeuzehulp (hub, pagina 1, zonder grensdraad), filter (pagina 2), calculator (kosten).
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 23 Bol-regels op 24 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Besluit: Mova-pagina nooit opnieuw bouwen
- **De Mova-pagina /mova-dreame-robotmaaier/ (#351) mag nooit opnieuw met `scripts/ronde68_bouw.py` gebouwd worden.** Wijzigen alleen via de API: gerichte vervangingen (elk anker precies één keer), met een kopie vooraf, zoals `scripts/ronde69_mova_tekst.py`. Opnieuw bouwen zou o.a. de drie zinnen van ronde 69 weghalen. Dit staat ook bovenaan `scripts/ronde68_bouw.py`.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /eufy-robotmaaier/.

## Ronde 71 (31 oktober 2026): Roborock-teksten, M065, kleine wijzigingen in de modelgegevens, conceptpagina robotmaaier-kleine-tuin (zonder thema-zip)

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, niet in de repository), `pagina-robotmaaier-kleine-tuin.md`, `modellen-teksten-roborock.json`. **Niets gepubliceerd.**

**Let op, naamgeving:** deze sessie begon op de stand van ronde 67 en noemde haar scripts eerst "ronde68_*". Rondes 68-70 (andere sessie, klaar om 13:36, vóór deze sessie) stonden al op de remote tak; ze liepen dus niet tegelijk. Mijn scripts heten nu `ronde71_*`. Bij het bijwerken van de tak werden drie nog niet vastgelegde scripts overschreven door de gelijknamige bestanden van ronde 68. Ik heb ze opnieuw gemaakt (zelfde inhoud); `ronde71_bouw.py` levert byte voor byte de inhoud die op #16 staat (gecontroleerd). De kopieën staan lokaal nog onder de oude naam: `backups/modellen-voor-ronde68.json` (modelgegevens vóór deze ronde) en `backups/ronde68-pagina16-voor.json` (niet in git).

### 1. Modelgegevens (dataroute, `scripts/ronde71_upload.py`)
- Omzetting met `excel_naar_json.py` (ongewijzigd) na het toevoegen van de Roborock-teksten aan `scripts/modellen_teksten.json` en `modellen_analyse.json`. Het script neemt **alleen** dit over en weigert als er meer verandert:
  - **M056 en M057:** beste_voor, pluspunten, minpunten en analyse uit `modellen-teksten-roborock.json` (verder was de omzetting al gelijk aan live).
  - **M061 en M062:** vierwielaandrijving leeg → "ja" (gecontroleerd, 31-10, nl.mova.tech en de handleiding).
  - **M004 en M005:** app-rating 2,7 → 2,9 (alleen de waarde; bron, status en datum ongewijzigd).
  - **M065 (Mova ViAX 300):** de omzetter slaat uitverkochte modellen over, dus als leeg record zoals M019 (ronde 43): naam, slug `mova-viax-300`, beschikbaarheid "uitverkocht", fabrikantpagina uit de kolom Fabrikantpagina (de pdf-handleiding ViAX 250/300). Geen specificaties, scores, prijs, EAN of teksten. Live slaat PHP `specs` op als `[]` (zoals bij M019); onschuldig.
- **Niet overgenomen** (de omzetting wijkt ook voor veel andere modellen af: o.a. appwinkel-adressen in de bron, prijs, beschikbaarheid M036-M045, M019 valt eruit). **64 modellen live.**
- Scores: de app-rating telt pas mee vanaf 4,0, dus 2,9 verandert niets; M061/M062 hebben geen score (basis).
- **Controle:** momentopname (nieuw: `scripts/momentopname.js`, Chromium na rmk.js) van alle 24 openbare adressen vóór en na: **kaarten, scores, volgorde, winkel-links en zichtbare tekst overal gelijk.** "ViAX 300"/"mova-viax-300" komt op geen enkele openbare pagina voor.
- **Let op:** de teksten van M004 en M005 zeggen nog "Rating van de app op Google Play 2,7" (minpunt) en "De app staat op 2,7 in Google Play" (analyse); zichtbaar op /beste-robotmaaier/, /robotmaaier-zonder-draad/ en /mova-dreame-robotmaaier/. Niet aangepast (opdracht: niets anders wijzigen).

### 2. Tekst van pagina-robotmaaier-kleine-tuin.md tegen de bladen Kleine tuin, Modellen en Scores
- **Geen afwijkingen** in oppervlak, helling, geluid, 4G/GPS en score per model (alle twaalf rijen), en de twaalf modellen zijn precies de twaalf van het blad Kleine tuin (acht zonder draad, vier met). Ook kloppen: 149 euro Find My Landroid (M046), 99 euro Eufy-module, app 2,64 (M046), draadkits Stihl 87/229 euro, Husqvarna 239 euro als bovengrens, i105E en Sileno-modellen als niet opgenomen (uitlopend).
- **Gemeld, niet aangepast:**
  1. "De Roborock Q105 heeft nog helemaal geen reviews": volgens Modellen heeft ook de **Stihl iMOW 3 EVO** geen productreviews bij NL-winkels, en de ViAX 250 geen onafhankelijke. In het blad Scores hebben zeven van de twaalf 0 gelezen reviews. De zin klopt voor de Roborock, maar noemt hem als enige.
  2. "Bij de Husqvarna 305 kost een set 95 tot 239 euro": in Modellen staat 94,99 (Small); 95 is afgerond.
  3. "4G en GPS: … bij de Roborock Q105, Mova ViAX en Eufy C15 is het een losse module": de Worx WR303E ook (Find My Landroid, 149 euro; staat wel in de tabel).
  4. Keuzetabel "Tuin tot 500 m² met hellingen tot 45%": de Stihl iMOW 3 EVO (met draad) voldoet ook; staat wel bij Hellingen.
  5. Het blad Kleine tuin noemt bij "niet opgenomen" ook M065 ViAX 300 (uitverkocht) en M013 Zoef Robot Teun (beschikbaarheid niet onderzocht); de pagina noemt alleen uitlopende/uitverkochte voorbeelden.

### 3. Conceptpagina robotmaaier-kleine-tuin (#16, concept)
- Er stond een leeg concept met deze slug (#16, sitestructuur 6 oktober, alleen het toplijstpatroon met invulvelden, één revisie): **bijgewerkt**, geen bovenliggende pagina. Kopie vooraf (lokaal).
- Gebouwd met `scripts/ronde71_bouw.py` (afgeleid van ronde 67), inhoud in `scripts/ronde71/kleine-tuin.json`, gezet met `scripts/ronde71_pagina.py`. Opmaak van pagina-merk met bovenschrift "Kopersgids" (het patroon pagina-kopersgids heeft een smalle kolom met vaste inhoudsopgave; past niet bij de tabel met zeven kolommen en de kaarten).
- **Yoast-metabeschrijving uit de md** (live gecontroleerd), kruimelpad "Robotmaaier kleine tuin".
- Kaarten M016, M002, M056, M064, M046, M063, M053 in die volgorde: **92,7 · 92,7 · 84,1 · 75,9 · 72,3 · 68,6 · 62,3**. M052, M027, M021, M026, M050 alleen in de tabel. Prijsblok van het thema (Bol/Coolblue volgens prijstaken en schakelaars, anders "Bekijk de actuele prijs"); in de inhoud geen winkellinks of prijzen.
- Eerste tabel: de zeven modelnamen met een kaart linken naar hun kaart. Tekstlinks: Hoe we beoordelen (#scoremodel), mailto. "Meer lezen": beste, zonder draad, zonder grensdraad, kosten; de merkpagina's komen via het linkscript.
- Bronnen voor alle twaalf modellen uit het blad Bronnen (handleidingen, fabrikantpagina's, appwinkels; geen winkels, winkelclaims, "niet gevonden" of Bol).

### 4. Links: klaargezet, niet gedraaid (`scripts/ronde71_links.py`)
- Hub "Meer lezen" en pagina 1 (na de Eufy-regel): "Op zoek naar een robotmaaier voor een kleine tuin? Zie Robotmaaier kleine tuin."
- Navimow-, Husqvarna-, Gardena-, Stihl-, Worx-, Mova/Dreame- en Eufy-pagina, "Meer lezen", laatste regel: "Robotmaaier voor een kleine tuin: twaalf modellen tot 600 m²."
- Kleine-tuinpagina, "Meer lezen": Segway Navimow, Mova of Dreame, Worx, Eufy, Stihl, Husqvarna (Roborock heeft geen merkpagina).
- Weigert zolang #16 geen status publish heeft (getest). Met `--proef-concept` (alleen lezen): alle tien ankers precies één keer, geen meldingen.

### 5. Controles
- Concept (weergegeven inhoud in de omhulling van de hub, `scripts/ronde71_controle.js`), 390 en 1440 px: geen horizontale scroll (modellentabel schuift op 390 px binnen haar vak, 861 px in 349 px), 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan, geen verzoek naar winkels.
- Alle tekst uit de md staat op de pagina (verschillen alleen hoofdletters via CSS in tabelkoppen en gekrulde apostrofs).
- Interne links (/, auteur, hoe-we-beoordelen met #scoremodel/#verdienmodel, hub, zonder draad, zonder grensdraad, kosten; voor het linkscript de zeven merkpagina's): HTTP 200; het eigen adres geeft als concept 404.
- Momentopname alle 24 openbare adressen na het concept: geen verschil. Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 23 Bol-regels op 24 adressen, 0 fouten.
- **Download:** `paginatekst-kleine-tuin.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository; gemaakt met `scripts/paginatekst.js`).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan)
- Verbindingschip: op de kleine-tuinpagina hebben de Roborock Q105, Worx WR303E en Eufy C15 Solo geen chip (geen regel in `scripts/verbinding_toewijzing.json`); Navimow "4G", ViAX "module".
- M004/M005-teksten noemen nog app-rating 2,7 (zie punt 1).
- De vijf meldingen bij punt 2.

### Nog te doen
- [ ] Mandy: CDN legen; de kleine-tuinpagina nalezen (ook de meldingen bij punt 2) en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde71_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 72 (31 oktober 2026): kleine-tuinpagina gepubliceerd, links gezet

Mandy: /robotmaaier-kleine-tuin/ (#16) is gepubliceerd (slug en metabeschrijving zoals gezet, geen bovenliggende pagina).

- **Gepubliceerde inhoud vergeleken met `scripts/ronde71/kleine-tuin.json`:** het enige verschil is het auteursblok, dat in de editor is omgezet van patroonverwijzing naar uitgeschreven HTML (revisie 380), net als bij Stihl, Worx en Mova. Verder gelijk; de metabeschrijving is gelijk. Opnieuw bouwen met `ronde71_bouw.py` zou de links hieronder weghalen.

### Links (`scripts/ronde71_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde71-links-voor-20261031-170022.json` (niet in git). Alle tien pagina's bleven gepubliceerd; de inhoud is zoals bedoeld.
- Toegevoegd en live gecontroleerd (openbare HTML):
  - hub #10 ("Meer lezen") en pagina 1 #11: "Op zoek naar een robotmaaier voor een kleine tuin? Zie Robotmaaier kleine tuin.";
  - Navimow #264, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351 en Eufy #366, "Meer lezen": "Robotmaaier voor een kleine tuin: twaalf modellen tot 600 m²." Op elke pagina staat de link naar /robotmaaier-kleine-tuin/ **precies één keer**;
  - kleine-tuinpagina #16, "Meer lezen": Segway Navimow, Mova of Dreame, Worx, Eufy, Stihl, Husqvarna (elk één keer).

### Controles
- Momentopname van alle 25 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen zijn alleen de nieuwe regels en de volgorde in "Onlangs bijgewerkt" (home, auteurspagina).
- Kleine-tuinpagina live: 92,7 · 92,7 · 84,1 · 75,9 · 72,3 · 68,6 · 62,3.
- De tien gewijzigde pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle ankers bestaan, 0 JavaScript-fouten (in de console alleen bol-foto's van media.s-bol.com, die in de test geblokkeerd zijn).
- De interne adressen (14) en de nieuwe pagina: HTTP 200. Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 25 Bol-regels op 25 adressen (+2 op de nieuwe pagina: M002 en M056), 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /robotmaaier-kleine-tuin/; editortabs van #16 sluiten/herladen vóór opnieuw opslaan.
- [ ] Open uit ronde 71: teksten M004/M005 (app-rating 2,7), verbindingschips Roborock/Worx/Eufy, de vijf tekstmeldingen.

## Ronde 73 (31 oktober 2026): app-rating 2,9 in de teksten van M004/M005, drie verbindingschips, vier tekstwijzigingen op de kleine-tuinpagina (zonder thema-zip)

**Kopieën vooraf** (niet in git): `backups/ronde73-pagina16-voor-20261031-172530.json` (inhoud, status en meta van #16) en `backups/modellen-voor-ronde73.json`. Elke plek is vooraf geteld: alles kwam precies één keer voor, dus er waren geen meldingen.

### 1. Modelgegevens (`scripts/ronde73_modellen.py`, dataroute)
- **M004 en M005:** in de minpunten "Rating van de app op Google Play 2,7" → "2,9", en in de analyse "De app staat op 2,7 in Google Play" → "2,9" (in `scripts/modellen_teksten.json` en `modellen_analyse.json`). Per model stond 2,7 precies één keer in de minpunten en één keer in de analyse, niet in de pluspunten. Niet aangepast: "uit ruim 1.100 beoordelingen" in dezelfde zin (het aantal beoordelingen bij 2,9 staat niet in het Excel-bestand).
- **Verbinding** (`scripts/verbinding_toewijzing.json`, omzetting met `excel_naar_json.py`): M056 "module" ("Losse 4G-module", bronveld "Verborgen kosten"), M053 "module" ("Losse 4G-module", bronveld "Verborgen kosten"), M046 "wifi" ("Wifi", bronveld "Extra kosten: abonnement / verbinding"). Elk bronveld heeft precies één regel, alle drie met status fabrikantclaim.
- Alleen die velden zijn geüpload; het script weigert als er meer verandert (gecontroleerd). LiteSpeed is daarbij geleegd.
- **Kaarten op openbare pagina's die nog geen verbindingschip hebben:** Eufy E18 (M007) en C15 met garage (M052) op de Eufy-pagina; Worx WR365E (M047) op de Worx-pagina; Stihl iMOW 3 EVO (M027) en iMOW 3 (M026) op de Stihl-pagina; Gardena Sileno city 250 (M025, bewust zonder chip sinds ronde 52) op de Gardena-pagina. Daarnaast hebben deze modellen met een score geen verbinding, maar staan ze op geen openbare kaart: M003, M035, M054, M055, M057, M058.

### 2. Kleine-tuinpagina (#16, `scripts/ronde73_kleine_tuin.py`), met de hand
- (a) Betrouwbaarheid: "De Roborock Q105 heeft nog helemaal geen reviews." → "Voor zeven van de twaalf modellen hebben we geen reviews gevonden, waaronder de Roborock Q105 en de Stihl iMOW 3 EVO."
- (b) "95 tot 239 euro" → "94,99 tot 239 euro".
- (c) 4G en GPS: "… Mova ViAX en Eufy C15 is het een losse module" → "… Mova ViAX, Eufy C15 en Worx WR303E (149 euro) is het een losse module".
- (d) Keuzetabel, rij "Tuin tot 500 m² met hellingen tot 45%": "Navimow i205 AWD of Roborock RockNeo Q105 (zonder draad), of Stihl iMOW 3 EVO (met draad)".
- Status, slug, titel en metabeschrijving zijn gelijk gebleven; de inhoud is zoals bedoeld en live gecontroleerd (elke nieuwe tekst één keer).
- **Let op: deze teksten zijn met de hand gewijzigd en staan niet in `pagina-robotmaaier-kleine-tuin.md` of `scripts/ronde71/kleine-tuin.json`. De pagina is dus niet uit de md opnieuw te bouwen:** `ronde71_bouw.py` + `ronde71_pagina.py` zouden ronde 73, de links van ronde 72 en het uitgeschreven auteursblok weghalen. Wijzigen alleen nog via de API met gerichte vervangingen en een kopie vooraf (zoals bij de Mova-pagina, besluit ronde 70).

### 3. Controles
- Momentopname van alle 25 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk.** Tekstverschillen:
  - de vier zinnen op de kleine-tuinpagina;
  - de M004/M005-teksten (2,9) op /beste-robotmaaier/, /robotmaaier-zonder-draad/ en /mova-dreame-robotmaaier/;
  - de nieuwe chips (kleine-tuinpagina; Worx-pagina "Wifi" bij de WR303E; Eufy-pagina "module" bij de C15 Solo);
  - de volgorde in "Onlangs bijgewerkt" (home).
- Kleine-tuinpagina, chips: Navimow 4G, 4G; Roborock Q105 **module**; ViAX 500 module; Worx WR303E **Wifi**; ViAX 250 module; Eufy C15 Solo **module**.
- M004/M005 noemen nu op elke kaart twee keer 2,9 en geen 2,7: hub /beste-robotmaaier/ (alleen M005; M004 staat daar niet als kaart), pagina 1 /robotmaaier-zonder-draad/ (M004 en M005) en de Mova-pagina (M004 en M005).
- De zes gewijzigde pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle ankers bestaan, 0 JavaScript-fouten. Invulvelden: geen op de kleine-tuinpagina.
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 25 Bol-regels op 25 adressen, 0 fouten.
- LiteSpeed geleegd via de dataroute (bij de upload, na de paginawijziging). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; editortabs van #16, de Mova-pagina, de hub en pagina 1 sluiten of herladen vóór opnieuw opslaan.
- [ ] Open: de verbindingschips hierboven.

## Ronde 74 (31 oktober 2026): thema 1.3.13, Amazon-knop (niet geüpload), tekstscript klaargezet

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (blad Amazon; alleen gelezen, **niet in de repository**) en `tekstwijzigingen-amazon-affiliate.md` (niet in de repository). **Niets gepubliceerd, niets op de site veranderd.** Van de live site alleen gelezen (GET): paginainhoud, modelgegevens, `/rmk/v1/bol-status`, `/rmk/v1/coolblue-status`, openbare pagina's en de prijsroute. **Geen enkele affiliatelink gevolgd of aangeklikt; er is geen enkel verzoek naar Amazon gedaan** (alleen de vorm van de links is gecontroleerd).

### Versienummer: 1.3.13
Live draait 1.3.12 (`rmk.js?ver=1.3.12`), dus het eerstvolgende nummer is 1.3.13 (style.css). **`RMK_VER` blijft bewust 1.3.12**: dat is de cache-versie van rmk.js en de CSS (`?ver=…`), en die veranderen in deze ronde niet. Met 1.3.13 als `RMK_VER` zou elke pagina een ander `?ver=` krijgen en dus niet byte voor byte gelijk zijn zonder de Amazon-constanten. Opmerking staat bij de definitie in `robotmaaierkompas-setup.php`; hoog `RMK_VER` pas op als rmk.js of de CSS verandert.

### M050 uitgesloten (Worx Landroid S WR165E, ASIN B0913J9BTB)
In het blad Amazon staat M050 op "Knop: ja", maar bij de hercontrole van 31-10 (kolom I) verkoopt nu een **partner (Nesk®, verzending door Amazon)** de standaardaanbieding; bij de eerste controle die dag was dat Amazon zelf. Op Mandy's aanwijzing krijgt M050 **geen** Amazon-knop. Dit staat op drie plekken vast:
- in het thema: `rmk_amazon_uitgesloten()` in `inc/amazon.php` (M050 met reden; ook met knop true in de modelgegevens geen knop; weghalen kan alleen met een nieuwe themaversie);
- in de omzetter: `AMAZON_UITGESLOTEN` in `scripts/excel_naar_json.py` zet knop op false en meldt het in het rapport (`amazon_uitgesloten`);
- in het datascript: `scripts/ronde74_amazon_data.py` zet voor M050 knop altijd op false.
M050 staat op dit moment op geen enkele kaart van een openbare pagina.

### Thema (nieuw `inc/amazon.php`; kleine aanpassingen in prijzen.php, bol.php, data.php, bouw.php, functions.php)
- **Constanten** (wp-config.php, geen geheimen): `RMK_AMAZON_TAG` (`robotmaaier-21`) en de schakelaar `RMK_AMAZON_ACTIVE` (standaard uit; los van `RMK_AFFILIATE_ACTIVE` en `RMK_COOLBLUE_ACTIVE`). Zonder een van de twee, of met een tag die niet op `-21` eindigt of andere tekens bevat: nergens een knop, en alle pagina's zijn byte voor byte gelijk aan 1.3.12.
- **Knop op de productkaart:** alleen bij een model met blok `amazon` = `{ "asin": "<10 tekens A-Z/0-9>", "knop": true }` en niet uitgesloten. HTML: `<div class="rmk-offer rmk-offer--stack rmk-offer--amazon" data-rmk-amazon="M004"><a class="rmk-btn rmk-btn--primary" href="https://www.amazon.nl/dp/B0GD2CXRNY?tag=robotmaaier-21" rel="sponsored nofollow">Bekijk bij Amazon</a><span class="rmk-offer__src">Je gaat naar Amazon.nl. Prijs, beschikbaarheid en verkoper bekijk je daar.</span></div>`. De link is exact `https://www.amazon.nl/dp/<ASIN>?tag=<tag>`: geen andere parameters, geen verkorte link (`esc_attr`, niet `esc_url`, zodat er niets aan verandert; ASIN en tag zijn streng gecontroleerd).
- **Altijd onder de Bol- en Coolblue-regel:** in `rmk_fill_offers()` (prijzen.php) als laatste. Een statische link: rmk.js raakt hem niet (rmk.js zet alleen Coolblue vóór Bol bij een lagere prijs). Werkt zonder JavaScript. Geen prijs, foto, beoordelingen, doorgestreepte prijs of korting; geen API, feed, taak of verzoek naar Amazon. Bestaande CSS (`rmk-offer--stack`), dus geen CSS-wijziging.
- **Advertentie-regel** (bol.php): komt boven de eerste knop, nu ook als dat een Amazon-knop is. Gevolg op de live pagina's met de schakelaar aan: de regel schuift op de kleine-tuin-, Mova/Dreame- en Navimow-pagina naar de eerste kaart met een Amazon-knop, en verschijnt nieuw op de Worx-pagina (daar staat nu geen Bol- of Coolblue-knop). De tekst komt uit de instelling; daarom moet het tekstscript tegelijk met de schakelaar draaien (punt 8: "… naar bol.com, Coolblue en Amazon …").
- **Dataroute** (data.php): blok `amazon` alleen met `asin` (10 tekens, hoofdletters/cijfers) en `knop` (true/false); extra velden (prijs, afbeelding), ongeldige ASIN of knop als tekst worden geweigerd.
- **Statusoverzicht** (bouw.php): regel "Amazon-knop" alleen als een van de twee constanten bestaat ("uit: …", "tag aanwezig, Amazon-knop verborgen (RMK_AMAZON_ACTIVE uit)" of "tag aanwezig, Amazon-knop zichtbaar (n modellen met een knop …)"). Zonder constanten is ook het statusoverzicht gelijk aan 1.3.12.
- **Ongewijzigd:** rmk.js, CSS, `/rmk/v1/bol-prijs`, de configuratie van rmk.js, Bol- en Coolblue-code.
- **Zip:** `robotmaaierkompas-child.zip`, 116 bestanden (1.3.12 + `inc/amazon.php`), SHA-256 `d933f250849dc9f2a8c7d86331da10ecb64dbd3a1435dab14d081d1fc454cbfa`. Geen xlsx, md van Mandy of sleutel erin.

### Modelgegevens en scripts (klaargezet, niet gedraaid met --schrijf)
- `scripts/excel_naar_json.py` leest nu het blad Amazon: blok `amazon` {asin, knop} alleen bij een ASIN; knop true alleen bij "Knop: ja". Uitkomst: **knop bij 12 modellen** M004, M005, M007, M008, M016, M018, M046, M048, M052, M059, M063, M064; ASIN zonder knop: M011, M051, M054 ("Knop: nee") en M050 (uitgesloten). Geen titels, verkopers of datums uit het blad overgenomen.
- `scripts/ronde74_amazon_data.py <omzetting.json> [--schrijf]`: zet alleen het blok `amazon` bij de 16 live modellen met een ASIN; weigert als er meer verandert of als het thema ouder is dan 1.3.13. Kopie vooraf `backups/modellen-voor-ronde74.json`. **Proefdraai tegen live:** 16 blokken, 12 met knop, 0 overgeslagen, verder alles ongewijzigd. Mag na de upload van 1.3.13 al draaien (zonder schakelaar verandert er niets).
- `scripts/ronde74_amazon_teksten.py [--schrijf]` met `scripts/amazon_teksten_lib.py`: punten 1-8 van het md (#81 eerste zin + slotalinea "Als Amazon-partner …", #77, #80, #76, footer, #82, #83 rij "Cookies van Amazon na een klik", instelling advertentie-tekst). **Proefdraai tegen live: alle "Was"-teksten precies één keer gevonden** (geen meldingen; geen tags binnen de vervangen stukken). Weigert `--schrijf` zolang het thema ouder is dan 1.3.13 of het statusoverzicht geen "Amazon-knop zichtbaar" meldt, en bij elke tekstmelding. Kopie vooraf in `backups/amazon-teksten-voor-<tijd>.json`.
- Terugdraaien: `scripts/ronde74_amazon_terug.py [--schrijf] [--backup <kopie>]` (per tekststuk terug naar de Coolblue-teksten, of in nood de volledige kopie). Offline getest op de live stand: aanzetten en daarna terugdraaien geeft exact de huidige inhoud; twee keer aanzetten meldt "al gedaan".
- Punt 9 van het md (de knop) zit in het thema, niet in het tekstscript.

### Tests (nagebootste gegevens, geen netwerk naar Amazon)
- `php tests/amazon-test.php [aan|uit|zonder|tagfout]`: **aan 46 OK, uit 20 OK, zonder 19 OK, tagfout 20 OK**. Nagebootst: M004 (ASIN, knop ja), M008 (ASIN, knop ja, met Bol- en Coolblue-regel), M002 (geen ASIN), M011 (knop nee), M050 (knop ja in het blad, uitgesloten). Gecontroleerd: knop alleen bij M004 en M008; href exact; alleen de parameter `tag`; `rel="sponsored nofollow"`; tekst en regel eronder; geen prijs/foto/korting/beoordeling; volgorde Bol, Coolblue, Amazon (Amazon als laatste); scorecellen gelijk; advertentie-regel; ongeldige ASIN's en knop als tekst geven geen knop; dataroute; prijsroute en rmk.js-configuratie gelijk aan 1.3.12; **0 HTTP-verzoeken**; geen ingeplande taak. In uit/zonder/tagfout: kaarten en pagina-inhoud byte voor byte gelijk aan 1.3.12.
- Bestaande tests: bol, bewaking, status en score OK. (prijs-, prijs-modellen- en redactie-test verwachten invoerbestanden en falen zonder argumenten op dezelfde manier als vóór deze ronde; coolblue-test vraagt het Awin-voorbeeldbestand, dat er niet is.)
- **Hele pagina's** (`tests/amazon-paginas.php` + `tests/amazon-paginas-vergelijk.py`; live inhoud van alle 25 gepubliceerde pagina's, live modelgegevens, Bol- en Coolblue-stand uit de beheerroutes): **212 OK**. 1.3.13 zonder Amazon-constanten en met `RMK_AMAZON_TAG` zonder schakelaar: **alle 25 pagina's byte voor byte gelijk aan 1.3.12** (ook met het blok amazon in de modelgegevens). Met de schakelaar aan: **21 Amazon-knoppen op 7 pagina's** (beste-robotmaaier 2, zonder draad 4, kleine tuin 4, Mova/Dreame 6, Eufy 2, Navimow 2, Worx 1), elk met de juiste ASIN en als laatste regel; volgorde van de kaarten, scores en Bol- en Coolblue-regels gelijk; verder alleen de advertentie-regel (zie boven). Gardena, Husqvarna en Stihl: geen knop (geen model met "Knop: ja").
- **Browser** (Chromium; de live HTML van 1.3.12 naast dezelfde HTML met de Amazon-regels uit de paginatest; prijsroute live, Bol- en Coolblue-foto's vervangen door vlakke beelden van dezelfde maat omdat die hosts hier niet bereikbaar zijn): 7 pagina's × 390 en 1440 px × oud / aan / aan zonder JavaScript: **686 OK, 0 fouten**. Geen horizontale scroll, 0 JavaScript-fouten, geen "[" of "{{", aantal knoppen per pagina klopt, href exact, knop zichtbaar binnen de kaart en de laatste regel (ook na rmk.js), geen afbeelding in de regel, geen knop bij M050; scores, volgorde en de Bol-, Coolblue- en prijsregels (na rmk.js) gelijk aan de live pagina; **geen enkel verzoek naar Amazon**. Niets aangeklikt.
- **LCP** (mobiel 390 px, DPR 3, 150 ms, 1,6 Mbit/s, CPU 4×, prijsroute +300 ms, mediaan van 3, lokale testserver met dezelfde bestanden voor oud en nieuw): beste 1,04 → 1,04 s; zonder draad 2,46 → 2,47 s (kopafbeelding, bij DPR 3 de grootste variant; gelijk in beide); kleine tuin 1,01 → 1,02; Mova/Dreame 1,01 → 0,98; Eufy 1,07 → 0,99; Navimow 0,99 → 1,00; Worx 1,07 → 1,01 s. LCP-element telkens hetzelfde; verschillen −80 tot +16 ms, binnen de meetruis.

### Wat Mandy moet doen
1. **Thema 1.3.13 uploaden** (Weergave > Thema's > Nieuw thema > Uploaden, bestaand thema vervangen). Zonder de nieuwe constanten verandert er niets (ook geen nieuwe `?ver=`), dus cache legen is niet nodig.
2. Daarna doet Claude (op Mandy's woord): `scripts/ronde74_amazon_data.py --schrijf` (blok amazon in de modelgegevens; zonder schakelaar onzichtbaar).
3. **In wp-config.php** (boven "That's all, stop editing"), eerst alleen de tag (geen geheim):
   ```php
   define( 'RMK_AMAZON_TAG', 'robotmaaier-21' );
   ```
   Het statusoverzicht toont dan "Amazon-knop: tag aanwezig, Amazon-knop verborgen (RMK_AMAZON_ACTIVE uit)".
4. **"Amazon aan"** (Mandy beslist en meldt het): op hetzelfde moment
   ```php
   define( 'RMK_AMAZON_ACTIVE', true );
   ```
   in wp-config.php, en Claude draait `scripts/ronde74_amazon_teksten.py --schrijf`. Daarna LiteSpeed en CDN legen (de footer staat op alle pagina's) en de pagina's controleren.
5. **Uitzetten kan altijd:** de regel `RMK_AMAZON_ACTIVE` weghalen (knoppen weg na het legen van de cache) en `scripts/ronde74_amazon_terug.py --schrijf` (teksten terug).

### Nog te doen
- [ ] Mandy: 1.3.13 uploaden; `RMK_AMAZON_TAG` zetten.
- [ ] Claude: `ronde74_amazon_data.py --schrijf` na Mandy's akkoord; status controleren.
- [ ] Mandy: "Amazon aan" melden → schakelaar + `ronde74_amazon_teksten.py --schrijf` tegelijk, cache legen, controle.

## Ronde 75 (31 oktober 2026): 1.3.13 live, Amazon aan

Mandy heeft 1.3.13 geüpload en `RMK_AMAZON_TAG` en `RMK_AMAZON_ACTIVE` in wp-config.php gezet. Vooraf gecontroleerd (alleen lezen): actief thema 1.3.13, `rmk.js?ver=1.3.12` (zoals bedoeld), statusoverzicht "Amazon-knop: tag aanwezig, Amazon-knop zichtbaar (0 modellen …)", geen Amazon-knop op de site. Haar bericht zei niet letterlijk "Amazon aan"; gevraagd en bevestigd: **"Ja, Amazon aan"**.

- Momentopname van alle 25 openbare adressen vooraf.
- `scripts/ronde74_amazon_teksten.py --schrijf`: #76, #77, #80, #81 (eerste zin + slotalinea "Als Amazon-partner …"), #82, #83 (rij "Cookies van Amazon na een klik"), footer en de advertentie-tekst. Alle "Was"-teksten precies één keer gevonden; pagina's bleven gepubliceerd, inhoud zoals bedoeld. Kopie: `backups/amazon-teksten-voor-20261031-181335.json`. Terugdraaien: `scripts/ronde74_amazon_terug.py --schrijf`.
- `scripts/ronde74_amazon_data.py --schrijf`: blok amazon bij 16 modellen, knop bij 12 (M004, M005, M007, M008, M016, M018, M046, M048, M052, M059, M063, M064); M050 knop false. Verder niets veranderd (gecontroleerd). Kopie: `backups/modellen-voor-ronde74.json`. Het opslaan via de dataroute heeft de LiteSpeed-cache geleegd.

### Controles (live, niets aangeklikt)
- Momentopname na: **21 Amazon-knoppen** (beste 2, zonder draad 4, kleine tuin 4, Mova/Dreame 6, Eufy 2, Navimow 2, Worx 1), alle in de vorm `https://www.amazon.nl/dp/<ASIN>?tag=robotmaaier-21` met de juiste ASIN, `rel="sponsored nofollow"`, steeds de laatste regel van de kaart; geen knop bij M050. Kaarten, scores en Bol-/Coolblue-regels per pagina gelijk aan vooraf (tijdstip van de prijs buiten beschouwing). Eén advertentie-regel per pagina met kaarten, met de nieuwe tekst. Footer met Amazon op alle 25 adressen; teksten op #76, #77, #80, #81, #82, #83 aanwezig.
- Links met "amazon" zonder `rel="sponsored nofollow"`: alleen bronlinks naar handleidingen van Eufy op `…s3.us-west-2.amazonaws.com` (geen affiliatelinks, stonden er al).
- Chromium, 9 pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, knoppen zichtbaar en als laatste regel (ook na rmk.js), **geen enkel verzoek naar Amazon**. Enige mislukte verzoeken: foto's van media.s-bol.com (vanuit deze omgeving niet bereikbaar; geen fout van de site).

### Nog te doen
- [ ] Mandy: **CDN-cache legen** (hPanel > Prestaties > CDN), want de footer en de teksten staan op alle pagina's.

## Ronde 76 (31 oktober 2026): controle affiliate-ID's, voettekst, "Versie en wijzigingen" op de methodepagina (zonder thema-zip)

### 1. Affiliate-ID's (alleen gelezen; geen link gevolgd of aangeklikt)
Alle 25 openbare adressen (page-sitemap), alle `<a href>`:
- **partner.bol.com: 25 links**, overal s=1549381, f=api, p=2, t=url. Geen directe bol.com-links.
- **awin1.com: 15 links**, overal awinmid=85161, awinaffid=3126598. Geen directe Coolblue-links.
- **amazon.nl: 21 links**, overal tag=robotmaaier-21, vorm `https://www.amazon.nl/dp/<ASIN>?tag=robotmaaier-21` zonder andere parameters. Geen amzn.to of andere Amazon-domeinen.
- Geen enkele afwijkende waarde, geen Bol-, Awin- of Amazon-link zonder die parameters, geen andere netwerken (Daisycon e.d.) in links. Ook buiten links (tekst, JSON in de pagina) komen alleen deze waarden voor.
- **Code (repository):** geen andere Site_ID, awinaffid/awinmid of tag dan hierboven; het thema bevat geen ID's in code (ze komen uit wp-config.php), alleen in commentaar/README en tests. De Daisycon-verificatiemetatag (ronde 47, alleen op de homepage) is geen affiliate-ID.
- **Modelgegevens (live):** geen affiliatelinks, tags of Site-ID's. Wel bron-URL's met "amazon": de Eufy-handleidingen op `…s3.us-west-2.amazonaws.com` (geen Amazon-winkel), de reviewbron "Amazon.nl" (tekst) en bij M046 (vierwielaandrijving) de bron `https://www.amazon.nl/dp/B0FVG36W3Z` zonder tag. Die verschijnt niet als link op een openbare pagina (gecontroleerd: alle 21 Amazon-links hebben de tag).
- Optie `rmk_affiliate_links` (/ga/-redirect): leeg ("Geen affiliatelinks ingesteld").

### 2. Voettekst
De live voettekst staat in het **aangepaste template-onderdeel "footer"** (database, inhoud), dus nu aangepast: "© robotmaaierkompas.nl · Scoremodel v1.0 · Hoe we scoren", met "Hoe we scoren" als link naar /hoe-we-beoordelen/ (`scripts/ronde76_footer_methode.py`). Op alle 25 adressen aanwezig.
Dezelfde oude tekst stond ook in het themapatroon `patterns/footer.php` (reserve; live niet gebruikt zolang het aangepaste onderdeel bestaat). In de repository bijgewerkt: **gaat mee in de eerstvolgende themaversie (1.3.14)**; er is nu geen zip gemaakt.
Niet veranderd (buiten de opdracht): "Scoremodel v1.0 (concept tot bevriezing)" staat nog in het scoreblok en de tabelbijschriften (`inc/score.php`, patronen), op 14 openbare pagina's, en in de eyebrow van het methodepatroon.

### 3. Methodepagina (#76, /hoe-we-beoordelen/)
Kopie vooraf: `backups/footer-methode-voor-20261031-183008.json` (#76 en de footer; terugzetten: `scripts/ronde76_footer_methode.py --terug <kopie> --schrijf`). Na de sectie "Versies" (het laatste inhoudsblok, vóór auteursblok en "Fouten en correcties") de sectie **"Versie en wijzigingen"** (id `versie-en-wijzigingen`) met de tekst van Mandy, en een regel in "Op deze pagina". Pagina bleef gepubliceerd. Let op: de bestaande sectie "Versies" (v1.0 (concept), 5 oktober 2026, met de geplande aanpassingen) staat er nog; beide naast elkaar.

### 4. Controles
- Momentopname van alle 25 adressen vóór en na: enige verschil de voettekst (en op #76 de nieuwe sectie en de inhoudsregel).
- Chromium 390 en 1440 px (home, methode, beste, affiliate-melding, Worx): HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, voettekst en link zichtbaar (wit op de donkere footer), sectie en inhoudsregel aanwezig, geen verzoek naar Amazon.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd opgeslagen, gecontroleerd).
- **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), want de footer staat op alle pagina's.

## Ronde 77 (31 oktober 2026): versiesecties samengevoegd, "(concept tot bevriezing)" uit de paginatekst (met de hand, zonder thema-zip)

**Deze teksten zijn met de hand gewijzigd** (via `scripts/ronde77_versies_scoremodel.py`, niet uit een md van Mandy): ze staan in geen enkel bron- of patroonbestand en een nieuwe paginabouw uit de oude scripts zet de oude tekst terug. Kopie van alle 14 pagina's vooraf: `backups/versies-scoremodel-voor-20261031-183523.json` (terugzetten: `scripts/ronde77_versies_scoremodel.py --terug <kopie> --schrijf`). Elke zoektekst precies zo vaak gevonden als verwacht; alle pagina's bleven gepubliceerd, inhoud zoals bedoeld.

### 1. Methodepagina (#76)
- Oude sectie "Versies" (kop en sectie, id `versies`) weg. In "Versie en wijzigingen" blijven de kop en de tekst van ronde 76; eronder een lijst:
  - "5 oktober 2026: eerste concept, zeven onderdelen met vaste gewichten. Voor het bevriezen aangepast: … (de volledige tekst van de oude eerste regel). Voor het bevriezen vervangen we de trappen in de schalen voor helling, geluid, betrouwbaarheid en app-rating door vloeiende schalen. Dat noteren we hier." (de oude tweede regel, letterlijk, toegevoegd aan de concept-regel)
  - "oktober 2026: v1.0."
- "Op deze pagina": de link "Versies" weg; één link naar de versiesectie ("Versie en wijzigingen"). Geen andere pagina linkte naar `#versies`.
- Eyebrow bovenaan: "Scoremodel v1.0".
- **Open vraag aan Mandy:** de zin "Voor het bevriezen vervangen we de trappen … door vloeiende schalen" was een voornemen. Als v1.0 nu vaststaat zonder die vloeiende schalen, klopt die zin niet meer; ik heb hem niet aangepast.

### 2. "Scoremodel v1.0 (concept tot bevriezing)" in de paginatekst: 15 plekken op 14 pagina's
- Bronnenlijst-regel (link naar /hoe-we-beoordelen/#scoremodel) → "Scoremodel v1.0", 1× op elk van: beste-robotmaaier, robotmaaier-zonder-draad, robotmaaier-test-vergelijking, robotmaaier-zonder-grensdraad, robotmaaier-kosten, robotmaaier-kleine-tuin, husqvarna-, gardena-, stihl-, worx-, segway-navimow-, mova-dreame- en eufy-robotmaaier (13×). Die regel is zelf al de link naar de methode; er is geen "Hoe we scoren"-link bijgezet.
- Tabelbijschrift robotmaaier-test-vergelijking: "Voorlopige functiescores volgens scoremodel v1.0 (concept tot bevriezing). …" → "…volgens scoremodel v1.0. …" (1×; geen link in dat bijschrift, dus geen toegevoegd).
- Eyebrow #76 (1×, zie boven).
- Geen concepten of andere pagina's met deze tekst.

### Blijft staan tot thema 1.3.14 (themacode, niet in de paginatekst)
- `inc/score.php`: scoreblok-voet "Scoremodel v1.0 (concept tot bevriezing)" (regel 205) en het bijschrift van de scoretabel "Scores volgens scoremodel v1.0 (concept tot bevriezing)…" (regel 262). Live nog zichtbaar: 1× op robotmaaier-zonder-draad (bijschrift scoretabel).
- Patronen met dezelfde tekst: `patterns/scoreblok.php`, `scoreblok-voorlopig.php`, `scoretabel.php`, `vergelijkingstabel.php`, `bronnenlijst.php`, `pagina-methode.php` (en `patterns-bron/`), plus `data/modellen.json` ("scoremodel") en het commentaar in rmk.js.
- **Mee in 1.3.14:** deze plekken en `patterns/footer.php` (al bijgewerkt in ronde 76).

### 3. Controles
- Momentopname van alle 25 adressen vóór en na: kaarten, scores, volgorde en alle affiliatelinks gelijk; geen nieuwe "[" in de tekst. Verschillen alleen de bedoelde teksten, plus: het automatische blok "Onlangs bijgewerkt" op de homepage en de auteurspagina toont nu deze pagina's, en de datum "bijgewerkt op" van de 14 pagina's is nu 31 oktober 2026 (automatisch uit de wijzigingsdatum, `inc/redactie.php`).
- Chromium 390 en 1440 px (de 14 gewijzigde pagina's en de homepage): HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[" of invulveld (de invoervelden zijn de bestaande filters, keuzehulp en calculator), scores en volgorde gelijk, geen verzoek naar Amazon.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

## Ronde 78 (31 oktober 2026): nieuwe topmodellen op pagina 1 en de hub, MET DE HAND gewijzigd (zonder thema-zip), zonder M058

Aangeleverd: `tekstwijzigingen-pagina1-hub-nieuwe-modellen.md`, `modellen-teksten-ecovacs.json` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alle drie alleen gelezen, **niet in de repository**).

**Let op: pagina 1 (#11) en de hub (#10) zijn in deze ronde met de hand gewijzigd** (gerichte vervangingen via de API met `scripts/ronde78_p1_hub.py`, niet uit een md gebouwd). Ze zijn niet uit een md of bouwscript opnieuw te bouwen zonder deze wijzigingen (en eerdere links) kwijt te raken. Wijzigen alleen via de API, met gerichte vervangingen en een kopie vooraf.

**Kopieën vooraf** (niet in git): `backups/ronde78-pagina11-10-voor-20261031-184319.json` (eerste kopie, vóór alles), `backups/ronde78-voor-20261031-185524.json` (vlak vóór het schrijven; gelijk aan de eerste) en `backups/modellen-voor-ronde78-20261031-184741.json`.
Naamgeving: deze sessie begon op de stand van ronde 67; rondes 68-77 stonden al op de remote tak. Eerst bijgewerkt, daarna verder als ronde 78.

### 1. M058-teksten (dataroute, `scripts/ronde78_m058_teksten.py`)
- `modellen-teksten-ecovacs.json` toegevoegd aan `scripts/modellen_teksten.json` (beste_voor, plus- en minpunten) en `modellen_analyse.json` (analyse). Omzetting met `excel_naar_json.py` (ongewijzigd): voor M058 verschillen alleen die vier velden met live. **Alleen die vier velden van M058 zijn geüpload**; de andere 63 modellen, de andere velden van M058 en de algemene velden zijn gelijk gebleven (het script weigert anders; na de upload gecontroleerd).
- Momentopname van de 25 openbare adressen vóór en na: geen verschil (M058 staat op geen enkele openbare pagina).

### 2. M058 heeft op de site geen score: besluit Mandy
- Excel (blad Scores) geeft M058 **79,5** met Veiligheid 3,75, dus alarm = 0. In het blad Bronnen heeft Alarm voor M058 de status **"niet gevonden"**. De omzetter maakt daar null van, dus heeft Veiligheid geen waarde, en met 4 van 7 onderdelen is er **geen functiescore** (themacode). Het nieuwe Excel-bestand verandert dat niet.
- Gevolg als M058 was geplaatst: onderaan de scoretabel van pagina 1 met "–", kaart "Geen score", terwijl de hub 79,5 noemt en de analyse zegt "In onze functiescore krijgt hij 79,5".
- **Besluit Mandy:** alles toepassen behalve M058; hub "zeven" in plaats van "acht", pagina 1 "vierentwintig" in plaats van "vijfentwintig". De M058-teksten blijven (onzichtbaar) in de modelgegevens.

### 3. Pagina 1 (#11, /robotmaaier-zonder-draad/)
- A1 metabeschrijving: "Tien robotmaaiers …" → "Meer dan twintig robotmaaiers …".
- A2 "tien" → "vierentwintig" op de **enige twee plekken**: het korte antwoord ("We vergeleken vierentwintig modellen …") en de kop "Vergelijking van de vierentwintig modellen". Verder komt "tien" niet voor op pagina 1.
- A3 scoretabel, 24 modellen: `M015,M002,M016,M010,M059,M060,M056,M057,M005,M004,M008,M001,M064,M046,M047,M020,M022,M063,M006,M007,M052,M053,M011,M055` (op functiescore; bij gelijke score op ID; de bestaande tien in hun volgorde). Live: 96,4 · 92,7 · 92,7 · 87,3 · 87,3 · 87,3 · 84,1 · 84,1 · 80,5 · 80,5 · 78,6 · 75,9 · 75,9 · 72,3 · 72,3 · 69,5 · 69,5 · 68,6 · 63,2 · 63,2 · 62,3 · 62,3 · 60,9 · 60,9.
  - **"uitlopend" bij M001: op pagina 1 staat nu geen aantekening "uitlopend"** (niet in de tabel en niet op de kaart; de analyse zegt "verkoopt hem nog alleen refurbished"). Niets toegevoegd.
- A4 "Welke past bij jouw tuin?" (drie kolommen; de derde cel is de tekst van Mandy): Steile tuin (80% helling volgens Mova) | Mova LiDAX Ultra 1000 AWD | "80% helling, vierwielaandrijving en 4G ingebouwd met 3 jaar gratis service volgens Mova"; Tuin tot 1.600 m² met 4G en GPS ingebouwd | Mova LiDAX Ultra 1600 | "Tot 1.600 m² en 45% helling, 4G en GPS ingebouwd met 1 jaar gratis service volgens Mova"; Kleine tuin tot 600 m² | Zie Robotmaaier kleine tuin (link) | "Twaalf modellen tot 600 m² vergeleken, van de Mova ViAX 250 tot de Navimow i206 AWD". Rij "Grote tuin tot 3.000 m²" (M058) weggelaten.
- A5 kaarten M059, M060 en M056 direct na M010 (skelet van de Mova-pagina #351 en de kleine-tuinpagina #16). M058-kaart weggelaten.
- A6 onder de tabel (na de alinea "De volgorde volgt de functiescore …"): "Per merk vergelijken we de modellen uitgebreider op Segway Navimow, Husqvarna, Gardena, Stihl, Worx, Mova en Dreame en Eufy." met zeven links. **Gemeld:** de zin stond er niet, maar **alle zeven merklinks stonden al op pagina 1**, in de regels onder "De modellen een voor een". Ze staan er nu dus twee keer.

### 4. Hub (#10, /beste-robotmaaier/)
- B1 metabeschrijving: "Zes keuzes …" → "Zeven keuzes …". B2 korte antwoord: "zes modellen" → "zeven modellen".
- B3 "In een oogopslag": rij "Steile tuin (80% helling volgens Mova) | Mova LiDAX Ultra 1000 AWD | 87,3" na Husqvarna (87,3, gelijke score, op ID). De modelnaam linkt, net als de andere rijen, naar de kaart. **Gemeld:** de bestaande tabel staat niet helemaal op score (i206 92,7 vóór i210 96,4); niet veranderd. Rij Ecovacs weggelaten.
- B4 na het Husqvarna-onderdeel: H3 "Steile tuin: Mova LiDAX Ultra 1000 AWD", kaart M060, "Waarom deze" uit de md. Onderdeel Ecovacs weggelaten.
- B5 **"zes keuzes" staat niet in de inhoud van de hub** (alleen "Zes keuzes" in de metabeschrijving, zie B1). "Alle tien modellen naast elkaar" → "Alle vierentwintig modellen naast elkaar". **Extra (zelfde verwijzing naar pagina 1, zoals in ronde 40):** in "Meer lezen" "de tien modellen vergeleken" → "de vierentwintig modellen vergeleken".

### 5. Gegevens in de tekst tegen het Excel-bestand
- Alle scores in de md en in de tabellen gelijk aan het blad Scores en aan de themacode, **behalve M058** (zie punt 2).
- M060: 80% (38,7°), vierwielaandrijving, 4G 3 jaar gratis, 66 dB(A), 1.000 m². M059: 1.600 m², 45%, 4G en GPS ingebouwd, 1 jaar gratis. Kleine tuin: 12 modellen tot 600 m², kleinste ViAX 250 (250 m²), grootste i206 AWD (600 m²). M058 (teksten): 3.000 m², 50% (fabrikantclaim), 62 dB(A), app 4,33, pincode, kantknipper, egels, garantie 3/2 jaar, geen smart home, 0 reviews, GPS/4G alleen met module. **Geen afwijkingen, behalve:**
  1. M058-analyse "In onze functiescore krijgt hij 79,5": klopt met Excel, maar de site berekent geen score (punt 2). Zichtbaar zodra M058 een kaart krijgt.
  2. "De grootste draadloze maaier in onze selectie" (hub-tekst en analyse M058): in het Excel-bestand staan ook Cramer AiConic 3 (3.000 m²) en AiConic 5/8/12 (5.000-12.000 m², RTK+vision, zonder draad), met beschikbaarheid "niet bevestigd". Klopt alleen voor de modellen die nieuw te koop zijn of op de site staan.

### 6. Controles
- Momentopname van de 25 openbare adressen vóór en na: **op de andere 23 pagina's zijn kaarten, scores, volgorde, winkel-links en tekst gelijk gebleven.** Verschillen alleen op de hub en pagina 1 (de bedoelde wijzigingen) en in het automatische blok "Onlangs bijgewerkt" (home, auteurspagina).
- Hub: 7 kaarten 92,7 · 96,4 · 87,3 · 87,3 · 80,5 · 78,6 · 60,9. Pagina 1: 13 kaarten. Nergens "M058", "Ecovacs", "tien", "zes", "acht" of "vijfentwintig" in de inhoud van #10 en #11.
- Winkelregels per kaart (hub en pagina 1, 20 kaarten): Coolblue alleen bij `op_de_site` in de Coolblue-status; Amazon alleen bij `knop: true`, href exact `https://www.amazon.nl/dp/<ASIN>?tag=robotmaaier-21`, `rel="sponsored nofollow"`, als laatste regel: **0 fouten**. Nieuw: M059 Amazon-knop; M056 Bol (799, partner) en Coolblue; M060 alleen "Bekijk de actuele prijs". Bol-controle: **26 Bol-regels op 25 adressen (+1: M056 op pagina 1), 0 fouten.** Geen link gevolgd of aangeklikt; geen verzoek naar Amazon.
- Chromium op 390 en 1440 px (hub, pagina 1): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", invoervelden alleen de bestaande tuinkeuzehulp, 0 JavaScript-fouten (in de console alleen bol-foto's van media.s-bol.com, die in de test geblokkeerd zijn). Hub: alle ankers bestaan.
- **Gevonden, niet opgelost:** in de scoretabel van pagina 1 zet het thema bij elke rij een link "Details" naar `#p-<slug>`. Bij de **11 modellen die alleen in de tabel staan** (M057, M064, M046, M047, M020, M022, M063, M007, M052, M053, M055) bestaat dat anker niet, dus de link doet niets. Oplossen kan met kaarten voor die modellen, of in de themacode ("Details" alleen als de kaart op de pagina staat, voor 1.3.14).
- Ook gezien: bij M055 (Gardena SILENO free 1500) is "Beste voor" leeg (geen tekst in de modelgegevens). Het bijschrift van de scoretabel zegt nog "(concept tot bevriezing)" (themacode, gaat mee in 1.3.14, zie ronde 77).
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Beide pagina's: status publish, slug ongewijzigd.
- LiteSpeed geleegd via de dataroute (bij de M058-upload en na de paginawijziging; modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### M058 later toevoegen (open)
Zodra de alarmbron van M058 is vastgelegd en de score op de site zichtbaar is (79,5): in een nieuwe ronde, via de API met gerichte vervangingen:
- hub: "zeven" → "acht" (metabeschrijving en korte antwoord), rij "Grote tuin tot 3.000 m² | Ecovacs GOAT A3000 LiDAR Pro | 79,5" na Mova 1200, onderdeel "Grote tuin tot 3.000 m²: Ecovacs GOAT A3000 LiDAR Pro" met kaart en "Waarom deze" uit de md, na het Mova 1200-onderdeel;
- pagina 1: "vierentwintig" → "vijfentwintig" (korte antwoord, kop, en op de hub "Alle … modellen naast elkaar" en "Meer lezen"), M058 tussen M004 en M008 in de scoretabel, rij "Grote tuin tot 3.000 m²" (derde cel nog aan te leveren), kaart vóór M008.

### Nog te doen
- [ ] Mandy: CDN legen; editortabs van #10 en #11 sluiten of herladen vóór opnieuw opslaan.
- [ ] Mandy: alarmbron M058 vastleggen; daarna M058 toevoegen (zie hierboven).
- [ ] Mandy: besluit over de "Details"-links naar modellen zonder kaart op pagina 1.
- [ ] Open: bronnenlijsten van pagina 1 en de hub hebben nog geen bronnen voor de nieuwe modellen (niet in de md).

## Ronde 79 (1 november 2026): M058 met score, pagina 1 en de hub MET DE HAND gewijzigd, M055 "Beste voor", bronnen (zonder thema-zip)

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). Opdracht van Mandy in zes punten.

**Let op: pagina 1 (#11) en de hub (#10) zijn ook in deze ronde met de hand gewijzigd** (gerichte vervangingen en toevoegingen via de API met `scripts/ronde79_p1_hub.py`, niets uit een md gebouwd). Ze zijn niet opnieuw te bouwen uit een md of bouwscript zonder rondes 78 en 79 en eerdere links kwijt te raken. Wijzigen alleen via de API, met gerichte vervangingen en een kopie vooraf.

**Kopieën vooraf** (niet in git): `backups/ronde79-pagina11-10-voor-20261101-090900.json` (eerst, vóór alles), `backups/ronde79-voor-20261101-091422.json` (vlak vóór het schrijven; gelijk), `backups/modellen-voor-ronde79-m058-20261101-091031.json` en `backups/modellen-voor-ronde79-m055-20261101-091057.json`.

### 1. M058: alarmstatus (dataroute, `scripts/ronde79_modellen.py --stap m058`)
- Nieuw Excel-bestand: Alarm M058 = 0, status **gecontroleerd** (31-10-2026; was "niet gevonden"). In de omzetting verschillen voor M058 alleen `specs.alarm` en `scores.veiligheid` (null → 3,75). **Alleen die twee zijn geüpload**; de andere 63 modellen, de andere velden en de algemene velden zijn gelijk gebleven (het script weigert anders).
- **M058 heeft nu functiescore 79,5** in de live gegevens (onafgerond 79,545; themacode), gelijk aan het blad Scores. Daarom zijn stap 2-4 uitgevoerd.

### 2. Pagina 1 (#11)
- Scoretabel: M058 na M004, vóór M008 (25 modellen). Live: … 80,5 · 80,5 · **79,5** · 78,6 …
- Kaart M058 (skelet zoals `ronde71_bouw.py`) direct vóór de kaart van M008. Pagina 1: 14 kaarten.
- "Welke past bij jouw tuin?": rij "Grote tuin tot 3.000 m² | Ecovacs GOAT A3000 LiDAR Pro | Tot 3.000 m² en 50% helling volgens Ecovacs, met LiDAR zonder draad", na de rij "Tuin tot 1.600 m²" (dus vóór "Kleine tuin", zoals in de oorspronkelijke md).
- "vierentwintig" → "vijfentwintig": korte antwoord en kop "Vergelijking van de vijfentwintig modellen" (elk 1×). Op pagina 1 staat geen "Meer lezen"; "Alle … modellen naast elkaar" en "Meer lezen" staan op de hub (zie 3).
- De zin met de zeven merklinks onder de tabel (ronde 78) is weg; op die plek staat nu: "De Navimow i105E loopt uit: controleer de beschikbaarheid voor je kiest." (M001 heeft in Excel beschikbaarheid "uitlopend"). De regels onder "De modellen een voor een" zijn ongewijzigd.

### 3. Hub (#10)
- Metabeschrijving "Zeven keuzes …" → "Acht keuzes …"; korte antwoord "zeven modellen" → "acht modellen".
- "Alle vierentwintig modellen naast elkaar" → "Alle vijfentwintig …"; "Meer lezen": "de vierentwintig modellen vergeleken" → "de vijfentwintig …".
- Tabel "In een oogopslag": rij "Grote tuin tot 3.000 m² | Ecovacs GOAT A3000 LiDAR Pro (link naar de kaart) | 79,5", en de tabel staat nu **op functiescore**: i210 LiDAR Pro 96,4 · i206 AWD 92,7 · Husqvarna 410VE NERA 87,3 · Mova LiDAX Ultra 1000 AWD 87,3 · Mova LiDAX Ultra 1200 80,5 · Ecovacs 79,5 · Dreame A1 Pro 78,6 · Gardena Free 800 60,9 (gelijke score: volgorde ongewijzigd).
- Onderdeel "Grote tuin tot 3.000 m²: Ecovacs GOAT A3000 LiDAR Pro" (H3, kaart, "Waarom deze" van Mandy). **Plaats:** "na de Mova LiDAX Ultra 1000 AWD, op volgorde van score" → na het Mova 1200-onderdeel (80,5) en vóór Dreame (78,6), dus na M060 en op score. De volgorde van de onderdelen zelf is niet aangepast: i206 (92,7) staat nog vóór i210 (96,4), anders dan in de tabel.
- "de grootste draadloze maaier met een score in onze selectie": klopt met het Excel-bestand (de Cramer AiConic-modellen van 3.000-12.000 m² hebben geen score).

### 4. M055 "Beste voor" (dataroute, `scripts/ronde79_modellen.py --stap m055`)
- "Tuinen tot 1.500 m² zonder begrenzingsdraad, met RTK via een gateway op je router". Alleen dit veld is gewijzigd, ook in `scripts/modellen_teksten.json` (zodat een volgende omzetting het houdt). Zichtbaar in de scoretabel van pagina 1.

### 5. Bronnen (uit het blad Bronnen van het nieuwe Excel-bestand)
- Regels met dezelfde regels als de merkpagina's (`soort()`/`bronnen()` uit `ronde71_bouw.py`, Gardena zoals `ronde48_bouw.py`), aangevuld voor Ecovacs: ecovacs.com en help.ecovacs.com = Fabrikant, de pdf op site-static.ecovacs.com = Handleiding. Overgeslagen: winkels (Coolblue, Amazon, Hornbach, x-kom, testfreaks), Bol, de EU-conformiteitsverklaring van de C15 en rijen met status winkelclaim, niet gevonden of niet geopend.
- **Pagina 1** (platte lijst, "Modelnaam: " voor elke regel, zoals de bestaande regels), vóór de regel "Scoremodel v1.0": **133 regels**. Per model: M059 5, M060 5, M056 12, M057 12, M058 5, M064 5, M046 8, M047 6, M020 20, M022 18, M063 5, M007 5, M052 12, M053 10, M055 5. Geen dubbele regels op de pagina.
- **Hub** (kop + lijst per model, zoals de bestaande blokken): M060 (5 regels) na het Husqvarna-blok, M058 (5 regels) na het Mova 1200-blok.
- **Gemeld:**
  - Op de hub staan de app-rating-regels van de MOVAhome-app (App Store en Google Play) nu onder Mova 1200 én onder M060: zelfde link en tekst, ander model. Dat is zo op alle pagina's met bronnen per model (Mova, kleine tuin, Eufy, Husqvarna); binnen één model zijn er geen dubbele regels.
  - M020/M022 krijgen 20/18 regels; op de Husqvarna-pagina staan er 15/13 (het blad Bronnen is sindsdien aangevuld).
  - De bronnen van de modellen die al op pagina 1 stonden zijn niet bijgewerkt.

### 6. Controles
- Momentopname van alle 25 openbare adressen vóór en na: **op de andere 23 pagina's zijn kaarten, scores, volgorde, winkel-links en tekst gelijk gebleven** (home en auteurspagina alleen "Bijgewerkt op 1 november 2026" in het blok "Onlangs bijgewerkt").
- Winkelregels per kaart (pagina 1 en hub): Coolblue alleen bij `op_de_site`, Amazon alleen bij `knop: true` (exacte link, `rel="sponsored nofollow"`, laatste regel): **0 fouten**. M058: Coolblue-regel (in de feed), geen Bol-regel (geen aanbod), geen Amazon-knop. Bol-controle: 26 Bol-regels op 25 adressen, 0 fouten. Geen link gevolgd of aangeklikt.
- Chromium 390 en 1440 px (pagina 1, hub): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", invoervelden alleen de bestaande tuinkeuzehulp, geen JavaScript-fouten van de site (alleen bol-foto's van media.s-bol.com, geblokkeerd in de test). Hub: alle ankers bestaan. Pagina 1: de 11 "Details"-links naar modellen zonder kaart werken nog niet (zie 1.3.14 a).
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Beide pagina's: status publish, slug ongewijzigd.
- LiteSpeed geleegd via de dataroute (bij beide uploads en na de paginawijziging; modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Thema 1.3.14: te doen (lijst voor de volgende themaversie)
- (a) **Scoretabel, link "Details"** (`inc/score.php`, `[rmk_scoretabel]`): alleen tonen als de kaart van het model op de pagina staat. Anders een link naar de merkpagina van het model: Segway Navimow → /segway-navimow-robotmaaier/, Husqvarna → /husqvarna-robotmaaier/, Gardena → /gardena-robotmaaier/, Stihl → /stihl-robotmaaier/, Worx → /worx-robotmaaier/, Mova en Dreame → /mova-dreame-robotmaaier/, Eufy → /eufy-robotmaaier/. **Geen link voor Roborock en Ecovacs** (geen merkpagina). Nu op pagina 1: 11 rijen zonder kaart (M057, M064, M046, M047, M020, M022, M063, M007, M052, M053, M055).
- (b) **"Scoremodel v1.0 (concept tot bevriezing)" → "Scoremodel v1.0"** in het scoreblok (`inc/score.php` regel 205), en zie ronde 77 voor de andere plekken (bijschrift scoretabel regel 262, patronen, `data/modellen.json`, commentaar in rmk.js).
- (c) **`patterns/footer.php` met de nieuwe tekst** ("© robotmaaierkompas.nl · Scoremodel v1.0 · Hoe we scoren"; in de repository al bijgewerkt in ronde 76, nog niet in een zip).

### Nog te doen
- [ ] Mandy: CDN legen; editortabs van #10 en #11 sluiten of herladen vóór opnieuw opslaan.
- [ ] Thema 1.3.14 (lijst hierboven).

## Ronde 80 (1 november 2026): thema 1.3.14 (niet geüpload), verbinding M007/M052/M047

**Niets gepubliceerd; het thema is niet geüpload.** Op de site is alleen het veld `verbinding` van drie modellen gezet (dataroute, op Mandy's opdracht). Live draait nog 1.3.13 (`rmk.js?ver=1.3.12`).

### Thema 1.3.14 (alleen deze wijzigingen)
- **(a) Link "Details" in de scoretabel** (`inc/score.php`, `[rmk_scoretabel]`): nieuwe functies `rmk_details_link()` en `rmk_merkpaginas()` (filter `rmk_merkpaginas`).
  - Staat de kaart van het model (`id="p-<slug>"`) in de inhoud van dezelfde pagina (`get_post_field('post_content', get_the_ID())`): "Details" naar `#p-<slug>`, zoals voorheen.
  - Anders: "**Merkpagina**" naar de merkpagina (Segway Navimow, Husqvarna, Gardena, Stihl, Worx, Mova en Dreame, Eufy; veld `merk`).
  - Merken zonder merkpagina (Roborock, Ecovacs, Cramer, Mammotion, Zoef Robot, Bosch): een lege cel, zodat de kolommen gelijk blijven.
  - **Linktekst "Merkpagina":** gekozen omdat "Details" voor een link naar een andere pagina misleidend is. Wil Mandy een andere tekst, dan is dat één regel.
- **(b) "Scoremodel v1.0 (concept tot bevriezing)" → "Scoremodel v1.0"**, op alle 14 plekken in het thema:
  - scoreblok-voet en bijschrift van de scoretabel (`inc/score.php`; de bestaande link "Hoe we scoren" blijft);
  - patronen `scoreblok`, `scoreblok-voorlopig`, `scoretabel`, `vergelijkingstabel`, `bronnenlijst`, `pagina-methode`;
  - `patterns-bron/` (niet in de zip), met in `c-footer.html` dezelfde voettekst als `patterns/footer.php`;
  - `README.md`, `data/modellen.json` ("scoremodel": "v1.0") en een commentaarregel in `rmk.js`.
- **(c) `patterns/footer.php`** met de nieuwe tekst ("© robotmaaierkompas.nl · Scoremodel v1.0 · Hoe we scoren"; al sinds ronde 76 in de repository).
- `style.css` Version 1.3.14. **`RMK_VER` blijft 1.3.12**: in rmk.js veranderde alleen een commentaarregel en de CSS niet. Met een nieuwe `?ver=` zou elke pagina anders zijn (opmerking in `robotmaaierkompas-setup.php`).
- **Ongewijzigd:** Bol-, Coolblue- en Amazon-logica (`bol.php`, `coolblue.php`, `amazon.php`, `prijzen.php`), de schakelaars, de CSS, de werking van rmk.js en de routes.
- Niet in het thema: het veld `scoremodel` in de **live modelgegevens** zegt nog "v1.0 (concept tot bevriezing)". Het wordt nergens getoond en is niet aangepast (modelgegevens, geen thema).
- **Zip:** `robotmaaierkompas-child.zip`, 116 bestanden, SHA-256 `9df89e30c6ed2e3931e5e13d50efd3d9cff1bde05c4afca338832f8c05c57a58`. Geen xlsx, md van Mandy, kopieën of `patterns-bron` erin.

### Verbinding M007, M052, M047 (dataroute, `scripts/ronde80_verbinding.py`)
- In `scripts/verbinding_toewijzing.json` (ook in `_uitleg`), omgezet met `excel_naar_json.py` uit het nieuwste Excel-bestand. Per bronveld is gecontroleerd dat er **precies één regel** in het blad Bronnen staat:
  - **M007** `ingebouwd` (chip 4G), "4G ingebouwd; databundel na gratis proefdata", bronveld "Verborgen kosten" (gecontroleerd, 26-10, handleiding E15/E18). De Opmerking in Modellen zegt "4G-module met simkaart ingebouwd … geen losse module nodig".
  - **M052** `module`, "Losse 4G-module", bronveld "Verborgen kosten" (fabrikantclaim, 26-10: optionele 4G-module 99,00 euro). Bedragen staan niet in de chiptekst (regel van dit bestand; zoals M053).
  - **M047** `wifi`, "Wifi", bronveld "Extra kosten: abonnement / verbinding" (fabrikantclaim, 24-10: wifi bij het laadstation; zoals M046).
- **Alleen `verbinding` van deze drie geüpload**; de andere velden en modellen en de algemene velden zijn gelijk gebleven (het script weigert anders). Kopie: `backups/modellen-voor-ronde80-20261101-093041.json`.
- Opmerking: het bronveld van M007 begint met een omschrijving vóór de URL ("eufy Robot Lawn Mower … User Guide (EN): https://…"). Het thema gebruikt alleen `extra` (de chip) en toont de bron niet.
- **Momentopname van de 25 adressen vóór en na:** alleen nieuwe chips: Worx-pagina "Verbinding Wifi" (WR365E), Eufy-pagina "Verbinding 4G" (E18) en "Verbinding module" (C15 met garage). Kaarten, scores, volgorde en winkel-links overal gelijk. Opslaan via de dataroute heeft LiteSpeed geleegd.

### Tests
- **Hele pagina's** (nieuw: `tests/thema-paginas.php` + `tests/thema-paginas-vergelijk.py`):
  - Invoer: live inhoud van de 25 gepubliceerde pagina's, live modelgegevens, Bol- en Coolblue-stand.
  - Anders dan de test van ronde 74 voert deze ook de shortcodes van het thema uit (`rmk_scoretabel`, `rmk_scoreblok`). Daarvoor kent `tests/wp-stub.php` nu `add_shortcode`/`do_shortcode` en `get_post_field('post_content')`.
  - **Zonder constanten of schakelaars én met alles aan zoals live:** 24 van de 25 pagina's **byte voor byte gelijk** aan 1.3.13; 0 HTTP-verzoeken.
  - /robotmaaier-zonder-draad/ is **precies** de oude pagina, met alleen het bijschrift (zonder "(concept tot bevriezing)") en de Details-cellen anders. Daarmee zijn scores, volgorde en Bol-/Coolblue-/Amazon-regels gelijk.
  - Details-cellen: 14 naar de kaart, 10 naar een merkpagina (Mova ViAX 500 en 250, Worx WR303E en WR365E, Husqvarna 305E en 310E NERA, Eufy E18, C15 met garage en C15 Solo, Gardena SILENO free 1500), 1 zonder link (Roborock RockNeo Q110).
- Bestaande tests: score, bol, bewaking, status OK; amazon-test aan/uit/zonder/tagfout OK.
- **Browser** (Chromium; de live HTML van pagina 1 als 1.3.13 naast dezelfde HTML met de wijzigingen van 1.3.14, de rest van de site live; niets aangeklikt), 390 en 1440 px, met en zonder JavaScript:
  - geen horizontale scroll, geen "[", "]", "{", "}", geen JavaScript-fouten;
  - invoervelden alleen de bestaande tuinkeuzehulp;
  - 25 rijen met volgorde en scores gelijk, kaartscores gelijk, 18 winkelregels gelijk;
  - **dode ankers 11 → 0**; alle links in de cellen zichtbaar binnen de breedte.
  - Zonder JavaScript laden beide versies één Coolblue-productfoto (coolblue.bynder.com, kaart M058). Geen link of tracking, en gelijk aan 1.3.13.
- **LCP** (390 px, DPR 3, 150 ms, 1,6 Mbit/s, CPU 4×, mediaan van 3): 1,66 s → 1,65 s, binnen de meetruis. LCP-element ongewijzigd.
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten.

### Wat Mandy moet doen
1. **Thema 1.3.14 uploaden:** Weergave > Thema's > Nieuw thema > Thema uploaden > `robotmaaierkompas-child.zip` > "Vervang huidige met geüploade". wp-config.php hoeft niet te veranderen (geen nieuwe constanten).
2. Daarna **LiteSpeed en CDN legen** (hPanel > Prestaties > CDN), zodat pagina 1 de nieuwe Details-links en het nieuwe bijschrift toont. Claude kan LiteSpeed via de dataroute legen en daarna pagina 1 en alle 25 adressen controleren.
3. **Nu al: CDN legen** voor de nieuwe verbindingschips op de Worx- en Eufy-pagina.
4. Optioneel: een andere linktekst dan "Merkpagina" kiezen.

### Nog te doen
- [ ] Mandy: 1.3.14 uploaden, LiteSpeed en CDN legen; daarna controle door Claude.

## Ronde 81 (1 november 2026): 1.3.14 live, controle

Mandy heeft 1.3.14 geüpload en de LiteSpeed- en CDN-cache geleegd. Live: style.css Version 1.3.14, `rmk.js?ver=1.3.12` (zoals bedoeld). Alleen gelezen; niets gewijzigd.

- **Momentopname van de 25 openbare adressen** tegen de stand vlak vóór de upload (na de verbindingschips van ronde 80): **één verschil, alleen op /robotmaaier-zonder-draad/**: het bijschrift "Scores volgens scoremodel v1.0. …" (zonder "(concept tot bevriezing)") en de tekst "Merkpagina". Kaarten, scores, volgorde en winkel-links op alle 25 adressen gelijk.
- **"concept tot bevriezing"** komt op geen van de 25 adressen meer voor.
- **Scoretabel pagina 1 (live):** 25 rijen; 14 × "Details" (alle naar een kaart die op de pagina staat), 10 × "Merkpagina" (eufy, gardena, husqvarna, mova-dreame, worx; alle HTTP 200), 1 lege cel (Roborock RockNeo Q110). Geen dode ankers meer (was 11).
- Chromium 390 en 1440 px (pagina 1, hub, Worx, Eufy, home): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", geen dode ankers, geen verzoek naar winkels. Invoervelden alleen de bestaande tuinkeuzehulp. Console alleen bol-foto's van media.s-bol.com (in de test geblokkeerd).
- **LCP live**, pagina 1 (390 px, DPR 3, 150 ms, 1,6 Mbit/s, CPU 4×): 2,12 / 2,37 / 2,59 s, mediaan **2,37 s**. Ronde 74 mat 2,46 s met dezelfde instellingen. Deze meting is inclusief de serverresponstijd en dus niet te vergelijken met de lokale test van ronde 80 (1,65 s).
- Bol-controle: 26 Bol-regels op 25 adressen, 0 fouten. Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Statusoverzicht in orde.

### Nog te doen
- Niets open uit 1.3.14.

## Ronde 82 (1 november 2026): conceptpagina robotmaaier-grote-tuin, linkscript klaargezet (zonder thema-zip)

Aangeleverd: nieuwste `robotmaaierkompas_modeldata_v1.xlsx` en `pagina-robotmaaier-grote-tuin.md` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd**; modelgegevens niet gewijzigd.

### 1. Tekst van pagina-robotmaaier-grote-tuin.md tegen de bladen Modellen en Scores
- **Geen afwijkingen** in oppervlak, helling, geluid, 4G/GPS en score bij de elf modellen met score (M015, M059, M060, M010, M057, M005, M058, M008, M022, M007, M055) en de zes zonder score (M017, M018, M061, M062, M048, M049). Ook gecontroleerd en in orde: met-draadlijst (Stihl iMOW 4-7 EVO, Cramer RM1000-RM2700, Worx L1000, Gardena Sileno max 1200 met 46,4), "prijs boven de 3.000 euro" (M010, laagste 3.049 in Prijzen), Dreame-module goedkoper dan Mova (69/99,99 tegen 249 euro, Bronnen), Q110 zonder reviews, satellietklachten 310E NERA (blad Reviews, vertaald, niet meegeteld), minimum 50 reviews (Instellingen; het hoogste aantal gelezen is 10).
- **Gemeld, niet aangepast:**
  1. **M003 Segway Navimow i210 LiDAR** (zonder Pro): in Excel 1.000 m², 45%, 59 dB(A), 4G ingebouwd, beschikbaarheid nieuw, **functiescore 92,7**. Hoort volgens de definitie van de pagina ("nu nieuw te koop en een score") bij de modellen met score en bij "Robotmaaier voor 1.000 m²" ("drie scoremodellen" zouden er vier zijn). Live heeft M003 geen volledige score (alleen geluid) en staat op geen enkele pagina (al gemeld in ronde 22); de Opmerking zegt dat Navimow NL hem niet verkoopt, alleen bol.com (7-10).
  2. **M035 Cramer AiConic 2:** zonder draad, 2.000 m², beschikbaarheid nieuw, geen score. Staat niet bij de zes zonder score en niet bij 2.000 m². (AiConic 1, 3, 5, 8 en 12 hebben "niet bevestigd", zoals de FAQ zegt.)
  3. Keuzetabel, "Tuin van 1.500 tot 1.600 m²": de Husqvarna 310E NERA (1.500 m², 69,5) ontbreekt, en de Mova 1600 AWD (zonder score). "Robotmaaier voor 2.000 m²": de Worx WR342E staat wel in de tekst onder dat kopje en in de FAQ, niet in de keuzetabel.
  4. "Welke grote maaier heeft 4G ingebouwd?" en de rij "4G en GPS ingebouwd": de Navimow X420 heeft ook 4G ingebouwd (tabel zonder score: "4G ingebouwd"). In "Waar je op moet letten" valt hij onder "de grote Navimow".
  5. Navigatie M015/M017 "LiDAR en netwerk-RTK": zo staat het op de Navimow-productpagina; de handleiding noemt LiDAR met camera en GNSS, en kolom F = LiDAR (zie Opmerking).

### 2. Conceptpagina robotmaaier-grote-tuin (#15, concept)
- Er stond een leeg concept met deze slug (#15, sitestructuur 6 oktober, toplijstpatroon met invulvelden, één revisie): **bijgewerkt**, geen bovenliggende pagina. Kopie vooraf: `backups/ronde82-pagina15-voor.json` (lokaal, niet in git; het oude concept staat ook als revisie in WordPress).
- Gebouwd met `scripts/ronde82_bouw.py` (afgeleid van `ronde71_bouw.py`), inhoud in `scripts/ronde82/grote-tuin.json`, gezet met `scripts/ronde82_pagina.py`. Opmaak als de kleine-tuinpagina (pagina-merk, bovenschrift "Kopersgids"). Titel uit de md.
- **Yoast-metabeschrijving uit de md** (live gecontroleerd), kruimelpad "Robotmaaier grote tuin".
- Kaarten M015, M060, M059, M010, M057, M058, M008 in die volgorde: **96,4 · 87,3 · 87,3 · 87,3 · 84,1 · 79,5 · 78,6** (gelijk aan md en blad Scores). Prijsblok van het thema (Bol/Coolblue/Amazon volgens prijstaken en schakelaars, anders "Bekijk de actuele prijs"); in de inhoud geen winkellinks of prijzen. Op het moment van controleren: 3 Bol-, 4 Coolblue- en 2 Amazon-regels.
- Modellentabellen: alleen de zeven namen met een kaart linken naar hun kaart (exacte celtekst; anders zou "Mova LiDAX Ultra 1600 AWD" naar de kaart van de Ultra 1600 linken). Tekstlinks: Hoe we beoordelen (#scoremodel), Stihl-pagina en robotmaaier kosten (onder "Met draad"), mailto. "Meer lezen": beste, zonder draad, kosten.
- Bronnen voor de zeventien modellen in de tabellen, uit het blad Bronnen (regels als ronde 71/79; Gardena, Ecovacs en Dreame als fabrikant; Gardena-handleiding op content.tdr.dss.husqvarnagroup.net). Geen winkels, winkelclaims, "niet gevonden", "niet geopend" of Bol. De met-draadmodellen (alleen in lopende tekst) hebben geen bronnenblok. Scoremodel-regel "Scoremodel v1.0" (zonder "concept tot bevriezing", ronde 77).

### 3. Links: klaargezet, niet gedraaid (`scripts/ronde82_links.py`)
- Hub "Meer lezen" en pagina 1 (na de kleine-tuinzin): "Op zoek naar een robotmaaier voor een grote tuin? Zie Robotmaaier grote tuin." (gerichte vervanging; #10/#11 niet opnieuw bouwen).
- Kleine-tuinpagina en de Navimow-, Husqvarna-, Gardena-, Stihl-, Worx-, Mova/Dreame- en Eufy-pagina, "Meer lezen", laatste regel: "Robotmaaier voor een grote tuin: modellen van 1.000 tot 3.000 m²."
- Grote-tuinpagina, "Meer lezen": Segway Navimow, Mova of Dreame, Husqvarna, Eufy, Gardena, Worx, Stihl (teksten zoals op de andere pagina's) en Robotmaaier voor een kleine tuin. Roborock en Ecovacs hebben geen merkpagina.
- Weigert zolang #15 geen status publish heeft (getest zonder `--schrijf`). Met `--proef-concept` (alleen lezen): alle elf ankers precies één keer, geen meldingen.

### 4. Controles
- Concept (weergegeven inhoud in de omhulling van de hub, `scripts/ronde82_controle.js`), 390 en 1440 px: geen horizontale scroll (tabellen schuiven op 390 px binnen hun vak: 895 en 700 px in 349 px), 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan, geen verzoek naar winkels.
- Alle tekst uit de md staat op de weergegeven pagina (automatisch nagelopen: 0 ontbrekend).
- Interne links (/, auteur, hoe-we-beoordelen met #scoremodel/#verdienmodel, Stihl, kosten, hub, zonder draad; voor het linkscript de kleine-tuinpagina en de zeven merkpagina's): HTTP 200; het eigen adres geeft als concept 404.
- Momentopname van alle 25 openbare adressen vóór en na het concept: **geen verschillen** (kaarten, scores, volgorde, winkel-links, tekst).
- **Download:** `paginatekst-grote-tuin.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository; `scripts/paginatekst.js`).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).
- Niet gedraaid deze ronde: routetest en Bol-controle (geen thema- of datawijziging).

### Open punten (niet gedaan)
- Verbindingschip: de kaarten van de Roborock Q110 (M057) en Ecovacs A3000 (M058) hebben geen chip (geen regel in `scripts/verbinding_toewijzing.json`); de andere vijf wel.
- De vijf meldingen bij punt 1 (vooral M003).

### Nog te doen
- [ ] Mandy: CDN legen; de grote-tuinpagina nalezen (ook de meldingen bij punt 1) en publiceren.
- [ ] Claude: na Mandy's bericht `scripts/ronde82_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 83 (1 november 2026): grote-tuinpagina gepubliceerd, links gezet

Mandy: /robotmaaier-grote-tuin/ (#15) is gepubliceerd (titel, slug en metabeschrijving zoals gezet, geen bovenliggende pagina).

- **Gepubliceerde inhoud vergeleken met `scripts/ronde82/grote-tuin.json`:** het enige verschil is het auteursblok, dat in de editor is omgezet van patroonverwijzing naar uitgeschreven HTML (revisie 422), net als bij de andere pagina's. Opnieuw bouwen met `ronde82_bouw.py` zou de links hieronder weghalen.

### Links (`scripts/ronde82_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde82-links-voor-20261101-124801.json` (niet in git). Alle elf pagina's bleven gepubliceerd; de inhoud is zoals bedoeld.
- Toegevoegd en live gecontroleerd (openbare HTML):
  - hub #10 ("Meer lezen") en pagina 1 #11: "Op zoek naar een robotmaaier voor een grote tuin? Zie Robotmaaier grote tuin.";
  - kleine-tuinpagina #16 en Navimow #264, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366, "Meer lezen": "Robotmaaier voor een grote tuin: modellen van 1.000 tot 3.000 m²." Op elke pagina staat de link naar /robotmaaier-grote-tuin/ **precies één keer**;
  - grote-tuinpagina #15, "Meer lezen": Segway Navimow, Mova of Dreame, Husqvarna, Eufy, Gardena, Worx, Stihl en Robotmaaier voor een kleine tuin (elk één keer; Stihl staat er twee keer, want ook de tekstlink onder "Met draad").

### Controles
- Momentopname van alle 26 openbare adressen (nu met /robotmaaier-grote-tuin/) vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen: de nieuwe regels, de volgorde in "Onlangs bijgewerkt" (home) en op de acht merk- en kleine-tuinpagina's de datum "bijgewerkt op" / "Laatst nagekeken op" (31 oktober → 1 november: het thema toont de wijzigingsdatum).
- Grote-tuinpagina live: 96,4 · 87,3 · 87,3 · 87,3 · 84,1 · 79,5 · 78,6.
- De elf gewijzigde pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle ankers bestaan, geen JavaScript-fouten van de site (alleen bol-foto's van media.s-bol.com, in de test geblokkeerd). Invoervelden alleen de bestaande tuinkeuzehulp (hub, pagina 1).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/robotmaaier-grote-tuin/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen voor /robotmaaier-grote-tuin/; editortabs van #15 sluiten of herladen vóór opnieuw opslaan.
- [ ] Open uit ronde 82: de meldingen bij punt 1 (M003, AiConic 2, keuzetabel, X420 4G) en de verbindingschips van M057/M058.

## Ronde 84 (1 november 2026): grote-tuinpagina MET DE HAND gewijzigd, verbinding M057/M058 (zonder thema-zip)

**Let op: /robotmaaier-grote-tuin/ (#15) is in deze ronde met de hand gewijzigd** (gerichte vervangingen en een toevoeging via de API met `scripts/ronde84_grote_tuin.py`, niets uit de md gebouwd). Niet opnieuw bouwen met `ronde82_bouw.py`: dan gaan deze wijzigingen en de links van ronde 83 verloren. Wijzigen alleen via de API, met gerichte vervangingen en een kopie vooraf.

**Kopieën vooraf** (niet in git): `backups/ronde84-pagina15-voor-20261101-125706.json` (eerst, vóór alles), `backups/ronde84-pagina15-schrijf-20261101-125919.json` (vlak vóór het schrijven; gelijk) en `backups/modellen-voor-ronde84-20261101-125923.json`.

### Wijzigingen op #15 (proefdraai zonder meldingen; elke zoektekst het verwachte aantal keren gevonden)
1. Tabel "Modellen zonder score": rij **Cramer AiConic 2 | 2.000 m² | 45% | RTK met camera | niet bekend | 4G, Bluetooth en wifi** achteraan (na de Worx WR342E). Klopt met Modellen/Bronnen (M035: RTKVision, 2.000 m², 45%, geen geluidswaarde, "Connectivity 4G, BLE & WiFi").
   - "zes" → "zeven" in het korte antwoord en in "Wat we nog niet weten" (elk 1×). **De tekst onder de tabel bevat geen "zes"** ("Deze modellen hebben we op basisniveau uitgezocht: zonder score."): niet gewijzigd.
   - Yoast-metabeschrijving: "… en zes zonder score …" → "… en zeven zonder score …" (live gecontroleerd in de HTML).
2. Keuzetabel: "Tuin van 1.500 tot 1.600 m²" + Husqvarna Automower 310E NERA; "Robotmaaier voor 2.000 m²" + "de Worx Landroid 4WD WR342E" (in het bestaande deel "zonder score ook …", dus zonder extra "(zonder score)"); "4G en GPS ingebouwd" + Navimow X420.
3. FAQ "Welke grote maaier heeft 4G ingebouwd?": "de Navimow X420" na de i210 en i220 Pro.
4. "LiDAR en netwerk-RTK" → "LiDAR met camera en netwerk-RTK (volgens Navimow)" (2×: i210 Pro en i220 Pro).
- **Gemeld:** "De zeven modellen zonder score hebben we alleen op basisniveau uitgezocht": M035 is in Excel niet als niveau basis gemarkeerd; er is breder gezocht, maar zonder handleiding blijven geluid en veiligheid leeg en is er geen score. Beschikbaarheid M035: via dealers (Lozeman "op voorraad", winkelclaim). M035 heeft geen bronnenblok op de pagina (niet gevraagd).

### Verbinding M057 en M058 (dataroute, `scripts/ronde84_verbinding.py`)
- In `scripts/verbinding_toewijzing.json` (ook in `_uitleg`): M057 en M058 `module`, "Losse 4G-module", bronveld "Verborgen kosten". Per model **precies één** bronregel (M057: fabrikantclaim, 24-10, garden-support.roborock.com; M058: fabrikantclaim, 26-10, EU-handleiding Ecovacs). Omgezet met `excel_naar_json.py` uit het nieuwste Excel-bestand.
- **Alleen `verbinding` van deze twee geüpload**; andere velden, modellen en algemene velden gelijk (gecontroleerd; het script weigert anders).
- Chip "Verbinding module" nu op de grote-tuinpagina (Q110 en A3000) en op de Ecovacs-kaart van de hub en pagina 1.

### Controles
- Momentopname van alle 26 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen alleen de bedoelde regels op #15 en de volgorde in "Onlangs bijgewerkt" (home). Grote-tuinpagina: 96,4 · 87,3 · 87,3 · 87,3 · 84,1 · 79,5 · 78,6.
- 390 en 1440 px (grote tuin, hub, pagina 1): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle ankers bestaan, geen invulveld op #15 (hub/pagina 1 alleen de tuinkeuzehulp), geen JavaScript-fouten van de site (alleen in de test geblokkeerde bol-foto's).
- LiteSpeed geleegd via de dataroute (modelgegevens daarna ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #15 sluiten of herladen vóór opnieuw opslaan.

### Nog open
- M003 Navimow i210 LiDAR (92,7 in Excel) staat nog niet op de pagina (ronde 82, melding 1).

## Ronde 85 (1 november 2026): één zin op de grote-tuinpagina MET DE HAND gewijzigd (zonder thema-zip)

- `scripts/ronde85_grote_tuin.py` (gerichte vervanging via de API; #15 is met de hand gewijzigd, niet opnieuw bouwen). Kopie vooraf: `backups/ronde85-pagina15-voor-20261101-131215.json` (niet in git).
- "Wat we nog niet weten": "De zeven modellen zonder score hebben we alleen op basisniveau uitgezocht." (precies 1× gevonden) → "Zes van de zeven modellen zonder score hebben we op basisniveau uitgezocht; de Cramer AiConic 2 is breder uitgezocht, maar zonder handleiding is er geen score." (melding uit ronde 84).
- Status bleef publish; inhoud zoals bedoeld; metabeschrijving ongewijzigd. Live HTML: nieuwe zin 1×, oude zin 0×.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #15 herladen vóór opnieuw opslaan.

## Ronde 86 (1 november 2026): uitlopende Husqvarna Automower 410VE NERA (M010), vier pagina's MET DE HAND gewijzigd (zonder thema-zip)

**Let op: de Husqvarna-pagina (#20), pagina 1 (#11), de hub (#10) en de grote-tuinpagina (#15) zijn met de hand gewijzigd** (gerichte toevoegingen via de API met `scripts/ronde86_410ve.py`). Niet opnieuw bouwen uit een md of bouwscript; wijzigen alleen met gerichte vervangingen en een kopie vooraf.

- Kopie vooraf van alle vier pagina's: `backups/ronde86-voor-20261101-141453.json` (niet in git; de schrijfdraai maakte nog een kopie, gelijk). Proefdraai zonder meldingen: elke plek precies één keer.
- Aanleiding (Mandy): Husqvarna NL toont de 410VE NERA alleen nog als ondersteuningspagina; een dealer had hem op 1 november nog op voorraad. **Niet gecontroleerd** vanuit deze omgeving en **niet in de modelgegevens** gezet (beschikbaarheid M010 live/Excel nog "nieuw").
1. **#20** onder de modellentabel ("De Husqvarna Automower-modellen naast elkaar"), na het bijschrift: "De Automower 410VE NERA loopt uit: Husqvarna NL toont hem alleen nog als ondersteuningspagina en een dealer had hem op 1 november nog op voorraad. Controleer de beschikbaarheid voor je kiest." **Keuze:** de pagina heeft twee tabellen (ook de keuzetabel "Welke Automower past bij jouw tuin?"); de zin staat onder de modellentabel, net als de i105E-zin op pagina 1.
2. **#11:** "De Navimow i105E loopt uit: …" → "De Navimow i105E en de Husqvarna Automower 410VE NERA lopen uit: controleer de beschikbaarheid voor je kiest."
3. **#10:** "Waarom deze" van de Husqvarna-keuze + "Hij loopt uit: controleer de beschikbaarheid."
4. **#15:** "Waarom deze" bij de 410VE NERA + dezelfde zin; "Wat we nog niet weten" + punt "De Husqvarna Automower 410VE NERA loopt uit."

### Controles
- Momentopname van alle 26 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen de vijf bedoelde regels en de volgorde in "Onlangs bijgewerkt" (home).
- De vier pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle ankers bestaan, geen JavaScript-fouten van de site (alleen in de test geblokkeerde bol-foto's). Invoervelden alleen de tuinkeuzehulp (hub, pagina 1).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van deze vier pagina's herladen vóór opnieuw opslaan.

### Open
- M010 in Excel en de modelgegevens op "uitlopend" zetten (met bronregel), als Mandy dat wil; nu staat het alleen in de paginatekst.

## Ronde 87 (1 november 2026): M066-M072 en M010 uitlopend, Husqvarna-pagina vervangen door versie 2, MET DE HAND (zonder thema-zip)

Aangeleverd: `pagina-husqvarna-robotmaaier-v2.md`, `modellen-teksten-husqvarna-2026.json` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alle drie alleen gelezen, **niet in de repository**).

**Let op: /husqvarna-robotmaaier/ (#20) is in deze ronde met de hand vervangen en mag NIET opnieuw uit de md gebouwd worden** (ook niet met `scripts/ronde87_bouw.py`/`ronde87_pagina.py`; die staan er alleen ter verantwoording). Latere wijzigingen alleen via de API, met gerichte vervangingen en een kopie vooraf.

### 1. Modelgegevens (dataroute, `scripts/ronde87_upload.py`)
- Teksten uit `modellen-teksten-husqvarna-2026.json` (M066-M072) toegevoegd aan `scripts/modellen_teksten.json` en `modellen_analyse.json`; omzetting met `excel_naar_json.py` (ongewijzigd).
- **M066-M072 nieuw** (Husqvarna Automower 308V, 312V, Aspire R6V, 430V NERA, 450V NERA; Gardena smart SILENO sense 400 en 600), volledig niveau, met fabrikantpagina uit de kolom Fabrikantpagina en de teksten. **Geen blok bol**: geen van de zeven staat in het blad Bol (ook niet in Coolblue of Amazon; het script controleert dat). Geen EAN, prijs of verbinding.
- **M010: alleen beschikbaarheid "nieuw" → "uitlopend"** (blad Modellen en Bronnen, 1-11, gecontroleerd). Het thema toont het veld niet.
- **M054 en M055 stonden al live** (ronde 67); niets aan gedaan. Uit het Excel-bestand ontbreekt live alleen nog **M009 Ecovacs GOAT O1200 LiDAR Pro** (uitverkocht, geen fabrikantpagina; de omzetter slaat uitverkochte modellen over): niet toegevoegd.
- Alle 63 andere live modellen, de andere velden van M010 en de algemene velden ongewijzigd (gecontroleerd; het script weigert anders). Kopie: `backups/modellen-voor-ronde87-20261101-153339.json`. **71 modellen live.**
- Functiescores (themacode): **M069 96,4 · M070 94,5 · M066/M067/M068 84,5 · M071/M072 78,6** (gelijk aan het blad Scores en de md). Scores van alle 64 bestaande modellen gelijk (vóór/na vergeleken).
- Momentopname van alle 26 openbare adressen vóór en na de upload: **geen verschillen** (de nieuwe modellen staan nergens; niet op pagina 1, de hub of de tuinpagina's).

### 2. Tekst van pagina-husqvarna-robotmaaier-v2.md tegen het Excel-bestand
- **Oppervlak, helling, geluid, verbinding en score van de negen modellen: geen afwijkingen** (Modellen, Bronnen, Scores). Ook in orde: acht modellen plus de uitlopende 410VE, geofence-melding bij de V-modellen (1-11 0 → 1), 4G 10 jaar gratis (KA-01298), Connect Kit 329 euro bij de 305, 209/309 euro bij 305E/310E, draadset 94,99/154,99/239, messen 26,99/22,99, garage 209/249, 4 van 20 reviews met satellietverlies (310E), 430V bij Husqvarna NL alleen via de dealer, 105 niet meer leverbaar.
- **Gemeld, niet aangepast:**
  1. Connect Kit voor de V-modellen: de md zegt "Voor de V-modellen hebben we de prijs niet gevonden" (kosten) en "wat de Connect Kit voor de V-modellen kost" (Wat we nog niet weten). Bronnen M066-M068: **209 euro adviesprijs** (fabrikantclaim; kit 541 07 58-01 past op Aspire R6V/308V/312V, gelezen 17-10 bij M020, "prijs niet opnieuw gecontroleerd").
  2. FAQ "Welke Husqvarna Automower heeft GPS?": "Bij de andere modellen is er geen GPS zonder losse Connect Kit", maar de 410VE NERA (ook op de pagina) heeft 4G en GPS ingebouwd (de GPS-sectie noemt dat wel).

### 3. Pagina /husqvarna-robotmaaier/ (#20) vervangen
- **Kopie vooraf:** `backups/ronde87-pagina20-voor-20261101-153559.json` en `-153806.json` (inhoud, status, meta; niet in git). Laatste wijziging vóór deze ronde: 1 november 15:16 (ronde 86); geen latere editorversie.
- **Vervangen:** de versie met vier modellen (410VE, 310E, 305E, 305), metabeschrijving "… 305, 305E NERA, 310E NERA en 410VE NERA vergeleken, met de kosten voor wifi, Connect Kit, draad en messen.", de handmatige wijzigingen van ronde 62/63 (GPS-sectie, drie vragen) en 86 (410VE-zin); die staan in de nieuwe versie.
- Gebouwd met `scripts/ronde87_bouw.py` (van ronde 82/68), inhoud `scripts/ronde87/husqvarna.json`, gezet met `scripts/ronde87_pagina.py`. **Status publish, slug en ouder gelijk**; titel en **Yoast-metabeschrijving uit de md** (live gecontroleerd); kruimeltitel "Husqvarna robotmaaier" behouden.
- Kaarten M069, M070, M010, M068, M066, M067, M022, M020, M021: **96,4 · 94,5 · 87,3 · 84,5 · 84,5 · 84,5 · 69,5 · 69,5 · 52,7**. Alleen "Bekijk de actuele prijs" naar husqvarna.com (geen winkelregels). De GPS-sectie staat nu waar de md haar zet (na "Zonder draad", vóór de kosten).
- Behouden: "Meer lezen" van de live pagina (alle merk- en tuinlinks) plus **"Robotmaaier zonder grensdraad"** (staat in de lijst interne links van de md; tekst als op #16), en het uitgeschreven auteursblok.
- Bronnen uit het blad Bronnen: M069 6, M070 6, M010 13, M068 6, M066 6, M067 6, M022 18, M020 20, M021 18 regels (husqvarna.com, appwinkels).
- Links van andere pagina's naar /husqvarna-robotmaaier/ staan er nog (hub, pagina 1, kleine en grote tuin, Navimow, Gardena, Stihl, Worx, kosten, mesjes); geen link naar een anker op deze pagina.

### 4. Controles
- 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan (behalve de bestaande footerknop #cookie-instellingen, JavaScript), geen verzoek naar winkels. Alle 18 interne adressen HTTP 200; anker #automower-messen-endurance-of-classic bestaat op de mesjespagina.
- Alle tekst uit de md staat op de pagina (alleen gekrulde aanhalingstekens anders).
- Momentopname alle 26 openbare adressen vóór/na: **kaarten, scores, volgorde en winkel-links op alle andere pagina's gelijk**; tekstverschil alleen op #20 en de volgorde in "Onlangs bijgewerkt" (home, auteurspagina).
- Routetest `--na-136 --na-137 --na-1310`: 0 fouten. Bol-controle: 29 Bol-regels op 26 adressen, 0 fouten.
- **Download:** `paginatekst-husqvarna.md` (volledige weergegeven tekst, FAQ opengeklapt; in `backups/`, niet in de repository).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Open punten (niet gedaan)
- Verbindingschip: de vijf nieuwe Husqvarna-kaarten hebben geen chip (geen regel in `scripts/verbinding_toewijzing.json`); 410VE, 310E, 305E en 305 wel.
- De twee meldingen bij punt 2; M009 (zie punt 1).
- M071/M072 (Gardena sense) staan in de modelgegevens met teksten, maar op geen pagina.

### Nog te doen
- [ ] Mandy: CDN legen; editortabs van #20 sluiten of herladen vóór opnieuw opslaan; Search Console: indexering opnieuw aanvragen voor /husqvarna-robotmaaier/.

## Ronde 88 (1 november 2026): verbindingschips M066-M072, teksten M054/M055, Gardena-pagina vervangen, vijf pagina's MET DE HAND gewijzigd (zonder thema-zip)

Aangeleverd: `pagina-gardena-robotmaaier-v2.md`, `modellen-teksten-gardena-2026.json`, `tekstwijzigingen-nieuwe-modellen-overig.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alle vier alleen gelezen, **niet in de repository**).

**Let op: alle vijf pagina's zijn in deze ronde met de hand gewijzigd en mogen NIET opnieuw uit een md of bouwscript gebouwd worden:** Husqvarna (#20), Gardena (#21, vervangen), pagina 1 (#11), hub (#10), kleine tuin (#16), grote tuin (#15). Latere wijzigingen alleen via de API, met gerichte vervangingen en een kopie vooraf (`scripts/ronde88_lib.py`). `scripts/ronde88_gardena_bouw.py`/`ronde88_gardena_pagina.py` staan er alleen ter verantwoording.

Kopieën vooraf (niet in git, `backups/`): `ronde88-husqvarna-faq-pagina20-voor-20261101-154637.json`, `ronde88-gardena-pagina21-voor-*.json` en `ronde88-pagina21-voor-20261101-155036.json`, `ronde88-pagina1-pagina11-voor-20261101-155440.json`, `ronde88-hub-pagina10-voor-20261101-155443.json`, `ronde88-kleine-tuin-pagina16-voor-20261101-155446.json`, `ronde88-grote-tuin-pagina15-voor-20261101-155449.json`, `modellen-voor-ronde88-verbinding-20261101-154743.json`, `modellen-voor-ronde88-teksten-*.json`.

### 1. Husqvarna-pagina (#20), FAQ "Welke Husqvarna Automower heeft GPS?"
- `scripts/ronde88_husqvarna_faq.py`: "Bij de andere modellen is er geen GPS zonder losse Connect Kit." → "Ook de uitlopende 410VE NERA heeft GPS-tracking standaard. Bij de andere modellen is er geen GPS zonder losse Connect Kit." (precies 1×; live inhoud was vooraf gelijk aan `scripts/ronde87/husqvarna.json`).

### 2. Verbindingschips (`scripts/verbinding_toewijzing.json`, `scripts/ronde88_verbinding.py`)
- Per model **precies één** bronregel (gecontroleerd), alleen het veld `verbinding` geüpload; de rest gelijk:
  - M069, M070 `ingebouwd` (chip 4G), "4G ingebouwd; volgens Husqvarna NL 10 jaar gratis", bronveld "Verborgen kosten: 4G-datapakket" (fabrikantclaim, 1-11, KA-01298). Niet "Extra kosten: verbinding / abonnement": die regel heeft status niet gevonden.
  - M066, M067, M068 `wifi`, "Wifi", bronveld "Extra kosten: verbinding / abonnement" (fabrikantclaim, 1-11).
  - M071, M072 `ingebouwd` (chip 4G), "4G ingebouwd; gratis simkaart", bronveld "Extra kosten: verbinding / abonnement" (fabrikantclaim, 1-11, ingebouwde SIM).
- Live op /husqvarna-robotmaaier/: 430V/450V/410VE 4G, R6V/308V/312V/310E/305E Wifi, 305 Bluetooth.

### 3. Teksten M054 en M055 (`scripts/ronde88_gardena_teksten.py`)
- `modellen-teksten-gardena-2026.json` in `scripts/modellen_teksten.json` en `modellen_analyse.json`; beste_voor, pluspunten, minpunten en analyse van M054 en M055 geüpload (M055 beste_voor was al gelijk). Andere velden en modellen gelijk (gecontroleerd).
- Momentopname alle 26 adressen na stap 1-3: enige verschil de FAQ-zin op #20; kaarten, scores, volgorde en winkel-links overal gelijk.

### 4. Gardena-pagina (#21)
**Tekst tegen het Excel-bestand:** oppervlak, helling, geluid, navigatie, beschikbaarheid en score van de acht modellen kloppen (Modellen, Scores, themacode: 78,6 · 78,6 · 60,9 · 60,9 · 46,4 · 44,5 · 40,9 · 40,9). Ook in orde: draad in de doos 150/200 m, extra draad 38,19/87,49, messen 21,79 (4-7 weken), garage 214,99, 3 jaar garantie (accu uitgesloten), geen alarm, Bluetooth ~10 m en USB-firmware bij de minimo's. **Gemeld, niet aangepast:**
1. City 250, geluid: het bijschrift zegt "gemeten geluidsvermogen (LWA)"; bij de city 250 is 58 dB(A) de **gegarandeerde** waarde (gemeten 56).
2. City 250, kolom Verbinding "Display met toetsen": hij heeft ook de GARDENA Bluetooth App (App iOS/Android = 1, ~10 m).
3. Max 1200: "kaart, zones en GPS alleen met een losse smart Gateway" (korte antwoord) en minpunt "GPS dan pas mogelijk": Excel heeft GPS-tracking 0 en noemt met de Gateway alleen kaart, no-go en realtime volgen in de tuin; geen GPS-tracking.
4. FAQ minimo "Gardena verkoopt hem zelf niet meer": Excel zegt "niet op voorraad in de Gardena NL-webshop (wel nog vermeld)".
5. M055 minpunt "Geen onafhankelijke reviews gelezen": blad Reviews heeft 2 gelezen Coolblue-reviews (meegeteld). M072: 1 gelezen (Coolblue).
**Vervangen** (`scripts/ronde88_gardena_bouw.py`, inhoud `scripts/ronde88/gardena.json`, gezet met `scripts/ronde88_gardena_pagina.py`): de versie met vier modellen (Free 800, City 250, Minimo 250/500) en metabeschrijving "… Sileno Free 800, Minimo 250 en 500 en City 250 vergeleken, met draad, app, kosten en beschikbaarheid."; laatste wijziging daarvoor 1-11 13:48 (linkscript). Status publish, slug, ouder en kruimeltitel gelijk; titel en **metabeschrijving uit de md** (live gecontroleerd). Behouden: "Meer lezen" (alle merk- en tuinlinks) en het uitgeschreven auteursblok. Kaarten M072, M071, M055, M011, M054, M025, M024, M023. Bronnen uit het blad Bronnen (gardena.com, Gardena-handleidingen op content.tdr.dss.husqvarnagroup.net, de gearchiveerde city-pagina als "Fabrikant (archief)", appwinkels): 4 · 4 · 5 · 4 · 6 · 11 · 10 · 11 regels. Links van 7 andere pagina's naar /gardena-robotmaaier/ staan er nog.

### 5. Pagina 1, hub, kleine en grote tuin (`scripts/ronde88_paginas.py`, proefdraai zonder meldingen, elke zoektekst precies 1×)
- **A, pagina 1 (#11):** "vijfentwintig" → "tweeëndertig" (korte antwoord, kop); scoretabel +M066-M072 (32 rijen, live op score: 96,4 · 96,4 · 94,5 · 92,7 …; gelijke score in volgorde van de lijst = op ID); rij "Zeer grote tuin (tot 7.500 m²) …" onderaan de keuzetabel; kaart M069 na M015 en M070 na M016 (pagina 1: 16 kaarten).
- **B, hub (#10):** kop, kaart (M069), "Waarom deze" (zonder "Hij loopt uit") en de tabelrij (96,4, na de i210 LiDAR Pro) van de 430V NERA in plaats van de 410VE; "vijfentwintig" → "tweeëndertig" (2×); **ook** het bronnenblok van de 410VE vervangen door dat van de 430V (regels van de Husqvarna-pagina), zodat de hub geen bronnen van een model zonder kaart toont.
- **C, kleine tuin (#16):** titel en H1 "12" → "15", metabeschrijving "Twaalf" → "Vijftien", korte antwoord "vijftien … elf zonder draad en vier met begrenzingsdraad", kop "De vijftien modellen naast elkaar" (anker-id `de-twaalf-modellen-naast-elkaar` ongewijzigd), rijen Aspire R6V (na i206), sense 600 en 400 (na Q105), twee rijen in de keuzetabel, FAQ "elf van de vijftien", FAQ stilste: "De Gardena Sileno sense 400 en 600 (55 dB(A))." vóór de bestaande zin.
- **D, grote tuin (#15):** rijen 430V en 450V na de i210 LiDAR Pro, 312V na de 410VE, "(loopt uit)" achter de 410VE in de tabel; sectie "Robotmaaier voor 5.000 m² en meer" vóór "Draadloos bij een grote tuin"; korte antwoord vervangen; kaart M069 na M015 (na diens "Waarom deze"); "Husqvarna 430V NERA" in de rij "4G en GPS ingebouwd".
- **Niet uitgevoerd, gemeld:**
  1. A3 "uitlopend" bij M010 in de scoretabel: de shortcode toont de naam uit de modelgegevens, een aantekening kan alleen met een themawijziging (zip) of door de naam te veranderen (zou op alle pagina's zichtbaar zijn). De zin onder de tabel noemt de 410VE al als uitlopend.
  2. D4 "Tuin van 1.500 tot 1.600 m²": de cel is "Mova LiDAX Ultra 1600, Husqvarna Automower 410VE NERA, Husqvarna Automower 310E NERA of Gardena Sileno Free 1500" (310E sinds ronde 84); de vervanging zou 310E en Ultra 1600 dubbel noemen. Ongewijzigd.
- **Keuzes, graag nakijken:** A5 "M070 na M016" letterlijk uitgevoerd: de 450V (94,5) staat nu na de i205 (92,7), dus niet op score. D1 de 430V na de i210 (gelijke score, op ID), niet erboven. Hub: situatie "Grote tuin tot ongeveer 1.500 m², systematisch maaien" (rij en kop) ongewijzigd, terwijl de 430V tot 4.800 m² gaat. M069 heeft op pagina 1 en de grote-tuinpagina geen "Waarom deze" (niet aangeleverd).
- **Niet aangepast, klopt niet meer:** kleine tuin: "Voor zeven van de twaalf modellen hebben we geen reviews gevonden" (aantal van vijftien niet zeker), korte antwoord en FAQ "beste" (R6V 84,5 boven Q105 84,1), keuzerij "Stil: 57 dB(A)", keuzerij/FAQ "4G en GPS zonder losse module" (sense heeft een ingebouwde simkaart), FAQ "kleinste" (onveranderd juist). Grote tuin: "elf robotmaaiers … met een score" in korte antwoord en metabeschrijving (nu veertien), FAQ 4G zonder 430V/450V. Pagina 1 keuzetabel en de "Meer lezen"-regel op negen pagina's: "twaalf modellen tot 600 m²". Pagina 1 en grote tuin: geen bronnen voor de nieuwe modellen.

### 6. Controles
- Momentopname alle 26 adressen vóór/na: verschillen **alleen** op #20, #21, #11, #10, #16, #15 (de bedoelde wijzigingen) en "Onlangs bijgewerkt" (home, auteurspagina). Op alle andere pagina's kaarten, scores, volgorde, winkel-links en tekst gelijk.
- Zes pagina's op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", geen JavaScript-fouten van de site (op de hub alleen in de test geblokkeerde bol-foto's), ankers in orde (behalve de bestaande footerknop #cookie-instellingen); invulvelden alleen de tuinkeuzehulp (hub, pagina 1). Alle interne links HTTP 200; geen link van een pagina naar een anker dat niet meer bestaat.
- Winkelregels (`scripts/ronde88_winkelregels.py`): 77 kaarten op 26 adressen, Coolblue alleen bij `op_de_site`, Amazon alleen bij `knop: true` met de exacte link: **0 fouten**. Bol-controle: **31 Bol-regels** op 26 adressen (+2: M055 en M054 op de Gardena-pagina), 0 fouten. Routetest: 0 fouten.
- Gardena-pagina: alle tekst uit de md staat erop. Verbindingschips: sense 4G, free 800 "geen", minimo's Bluetooth; **free 1500, max 1200 en city 250 zonder chip** (open punt).
- **Download:** `paginatekst-gardena.md` (in `backups/`, niet in de repository).
- LiteSpeed geleegd via de dataroute (na alle paginawijzigingen; modelgegevens ongewijzigd, gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; editortabs van #20, #21, #11, #10, #16 en #15 sluiten of herladen vóór opnieuw opslaan; Search Console: indexering opnieuw aanvragen voor /gardena-robotmaaier/.
- [ ] Mandy: besluiten over de meldingen bij punt 4 en 5.

## Ronde 89 (1 november 2026): elf pagina's MET DE HAND gewijzigd, teksten M054/M055, chips M025/M054 (zonder thema-zip)

**Let op: deze pagina's zijn met de hand gewijzigd en mogen NIET opnieuw uit een md of bouwscript gebouwd worden:** Gardena (#21), pagina 1 (#11), hub (#10), kleine tuin (#16), grote tuin (#15), Husqvarna (#20), Navimow (#264), Stihl (#22), Worx (#24), Mova/Dreame (#351), Eufy (#366). Gerichte vervangingen met `scripts/ronde89_paginas.py` (via `scripts/ronde88_lib.py`): kopie vooraf per pagina in `backups/r89-pagina<id>-voor-20261101-1616*.json` (niet in git); proefdraai zonder meldingen, elke zoektekst precies 1×; alle pagina's bleven gepubliceerd, inhoud zoals bedoeld.

### Paginawijzigingen
1. **Gardena (#21):** (a) voetnoot geluid (gegarandeerde waarde bij de city 250); (b) city 250 "Display met toetsen en Bluetooth-app"; (c) Smart Gateway: "kaart en zones … GPS-tracking heeft hij ook met die gateway niet"; (d) korte antwoord "Gardena heeft ze niet op voorraad of noemt ze een voorgaand model" en FAQ minimo "Gardena heeft hem niet op voorraad …". **Niet gevraagd, nog zo:** het korte antwoord zegt nog "bij de max 1200 werken kaart, zones en GPS alleen met een losse smart Gateway".
2. **Pagina 1 (#11):** "Twaalf modellen tot 600 m² vergeleken" → "Vijftien …" (keuzetabel). **Gemeld:** de opdracht noemt "twaalf" met kleine letter; dat komt 0× voor, met hoofdletter 1×; die is vervangen. **Scoretabel niet gewijzigd:** de shortcode sorteert zelf op score; live staat de 450V (94,5) al boven de i206 en i205 (92,7). Wat níet op score staat zijn de **kaarten** (M070 na de i205, zoals in ronde 88 letterlijk uitgevoerd); niet verplaatst (niet gevraagd).
3. **Hub (#10):** tabelrij en kop van het onderdeel: situatie "Grote tot zeer grote tuin (tot 4.800 m²)" (de kop was "Grote tuin, systematisch maaien: …", de rij "Grote tuin tot ongeveer 1.500 m², systematisch maaien").
4. **Kleine tuin (#16):** "Voor de meeste modellen hebben we geen reviews gevonden, …".
5. **Grote tuin (#15):** **alleen de Yoast-metabeschrijving** ("Veertien modellen met score en zeven zonder score …", live gecontroleerd). **Gemeld:** "elf modellen met score" staat niet in het korte antwoord; daar staat "elf robotmaaiers zonder draad die nu nieuw te koop zijn en een score hebben" (niet gewijzigd).
6. **"Meer lezen" kleine tuin "vijftien modellen tot 600 m²"** op acht pagina's (elk 1×): Navimow, Husqvarna, Gardena, Stihl, Worx, Mova/Dreame, Eufy en grote tuin. Hub en pagina 1 hebben een andere zin.
7. **Husqvarna (#20):** (a) kosten: Connect Kit 209 euro en EPOS RS1 309 euro voor de 308V/312V/R6V (tekst van Mandy; de opmerking over de RS1-pagina "geschikt voor" staat niet in het blad Bronnen); (b) "Wat we nog niet weten": "… wat een dealer rekent voor het inbouwen van de Connect Kit of het referentiestation".

### Modelgegevens (`scripts/ronde89_modellen.py`, dataroute; alleen deze velden, de rest gelijk, gecontroleerd)
- **M054** analyse ("Kaart en zones werken alleen met een losse smart Gateway; … en GPS-tracking zit er ook met die gateway niet bij.") en minpunt ("Kaart en zones alleen met een losse smart Gateway; GPS-tracking ook met die gateway niet"); **M055** minpunt "Weinig reviews gelezen (2 bij Coolblue): geen betrouwbaarheidsscore". Ook in `scripts/modellen_teksten.json` en `modellen_analyse.json`.
- **Chips** (`scripts/verbinding_toewijzing.json`): M025 en M054 `bluetooth`, bronveld "App: iOS/Android, kaart/no-go, schema, smart home, knoppen, OTA" (elk precies 1 regel, gecontroleerd, zoals M023/M024). M055 had al geen chip en geen regel: niets veranderd. Live op de Gardena-pagina: sense 4G · 4G, free 1500 geen chip, free 800 "geen", max 1200 · city 250 · minimo 500 · minimo 250 Bluetooth.
- Kopie: `backups/modellen-voor-ronde89-20261101-161510.json`.

### Controles
- Momentopname alle 26 adressen vóór/na: **kaarten, scores, volgorde en winkel-links overal gelijk**; alleen de bedoelde tekstverschillen en "Onlangs bijgewerkt" (home, auteurspagina).
- Elf pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle interne links HTTP 200, ankers in orde (behalve de bestaande footerknop #cookie-instellingen); invulvelden alleen de tuinkeuzehulp (hub, pagina 1); JavaScript-meldingen alleen de in de test geblokkeerde bol-foto's (media.s-bol.com).
- Winkelregels: 77 kaarten, 0 fouten; Bol-controle 31 regels, 0 fouten.
- LiteSpeed geleegd via de dataroute (modelgegevens daarna ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van deze elf pagina's herladen vóór opnieuw opslaan.

### Thema: te doen voor de volgende themaversie
- **"Uitlopend" bij M010 in de scoretabel tonen** (`inc/score.php`, `[rmk_scoretabel]`): een aanduiding achter de modelnaam uit het veld `beschikbaarheid` (= "uitlopend"); geldt dan ook voor M001 en de Gardena-draadmodellen als die in een scoretabel staan.

## Ronde 90 (1 november 2026): drie gerichte wijzigingen MET DE HAND (zonder thema-zip)

**Let op: pagina 1 (#11), de grote-tuinpagina (#15) en de Gardena-pagina (#21) zijn met de hand gewijzigd en mogen NIET opnieuw uit een md of bouwscript gebouwd worden.** `scripts/ronde90_paginas.py` (via `scripts/ronde88_lib.py`): kopie vooraf `backups/r90-pagina{11,15,21}-voor-20261101-1624*.json` (niet in git); proefdraai zonder meldingen, elke zoektekst precies 1×; status publish gebleven, inhoud zoals bedoeld.

1. **Pagina 1:** kaart M070 (450V NERA) verplaatst naar direct na M069 (430V NERA). Kaartvolgorde live: i210 LiDAR Pro 96,4 · 430V 96,4 · 450V 94,5 · i206 92,7 · i205 92,7 · 410VE 87,3 …; de scoretabel stond al op score (ongewijzigd).
2. **Grote tuin, korte antwoord:** "elf robotmaaiers zonder draad …" → "veertien …". **"zes zonder score" komt niet voor:** het korte antwoord zegt al "plus zeven zonder score" (sinds ronde 84); niets aan veranderd.
3. **Gardena, korte antwoord:** "kaart, zones en GPS alleen met een losse smart Gateway" → "kaart en zones alleen met een losse smart Gateway; GPS heeft hij ook dan niet".

### Controles
- Momentopname alle 26 adressen vóór/na: scores en winkel-links overal gelijk; verschillen alleen de kaartvolgorde op pagina 1, de twee zinnen en "Onlangs bijgewerkt" (home, auteurspagina).
- De drie pagina's op 390 en 1440 px: HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", geen JavaScript-fouten, ankers in orde (behalve de bestaande footerknop #cookie-instellingen), interne links HTTP 200; invulvelden alleen de tuinkeuzehulp op pagina 1.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #11, #15 en #21 herladen vóór opnieuw opslaan.

## Ronde 91 (2 november 2026): metabeschrijving Stihl-pagina (zonder thema-zip)

Mandy: alleen de Yoast-metabeschrijving van /stihl-robotmaaier/ (#22, gepubliceerd) vervangen. Uitgevoerd met `scripts/ronde91_stihl_meta.py` (proefdraai, daarna `--schrijf`).

- Kopie vooraf: `backups/ronde91-pagina22-voor-20261102-083811.json` (id, status, titel, inhoud, meta; niet in git).
- **Oud:** "Bestaat er een Stihl robotmaaier zonder draad? Alle iMOW-modellen vergeleken op oppervlak, helling, verbinding en kosten, met bron en datum."
- **Nieuw** (135 tekens): "Geen draadloze Stihl, wel negen iMOW-modellen met draad: installatiekit 87 of 229 euro, 4G bij de EVO. Welke past bij 500 tot 5.000 m²?"
- Status bleef publish; inhoud en titel ongewijzigd (gecontroleerd). De cijfers in de tekst zijn Mandy's tekst; niet opnieuw tegen het Excel-bestand gecontroleerd.
- **Live HTML gecontroleerd** (openbaar adres, met en zonder cache-omzeiling): `<meta name="description">` en `og:description` staan precies op de nieuwe tekst.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd teruggestuurd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; eventueel in Search Console indexering aanvragen voor /stihl-robotmaaier/.

## Ronde 92 (3 november 2026): metabeschrijving Stihl-pagina opnieuw aangepast (zonder thema-zip)

Mandy: alleen de Yoast-metabeschrijving van /stihl-robotmaaier/ (#22, gepubliceerd) vervangen ("4G bij de EVO" → "mobiel bij 3 EVO en 4 EVO"). Uitgevoerd met `scripts/ronde92_stihl_meta.py` (proefdraai, daarna `--schrijf`; weigert als de huidige tekst afwijkt van de verwachte).

- Kopie vooraf: `backups/ronde92-pagina22-voor-20261103-113719.json` (id, status, titel, inhoud, meta; niet in git).
- **Oud** (uit ronde 91): "Geen draadloze Stihl, wel negen iMOW-modellen met draad: installatiekit 87 of 229 euro, 4G bij de EVO. Welke past bij 500 tot 5.000 m²?"
- **Nieuw:** "Geen draadloze Stihl, wel negen iMOW-modellen met draad: installatiekit 87 of 229 euro, mobiel bij 3 EVO en 4 EVO. Welke past bij 500 tot 5.000 m²?"
- Status bleef publish; inhoud en titel ongewijzigd (gecontroleerd). Mandy's tekst; niet opnieuw tegen het Excel-bestand gecontroleerd.
- **Live HTML gecontroleerd** (openbaar adres, HTTP 200, met en zonder cachebreker): `<meta name="description">` en `<meta property="og:description">` staan precies op de nieuwe tekst.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd teruggestuurd en daarna gelijk gecontroleerd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; eventueel in Search Console indexering aanvragen voor /stihl-robotmaaier/.

## Ronde 93 (3 november 2026): conceptpagina husqvarna-of-gardena-robotmaaier, linkscript klaargezet (zonder thema-zip)

Aangeleverd: `pagina-husqvarna-of-gardena.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd**; modelgegevens niet gewijzigd.

**Let op, stand van de tak:** deze sessie begon op ronde 67; de rondes 68-92 stonden al op de remote tak en zijn eerst binnengehaald (fast-forward). Alles hieronder bouwt op ronde 92.

### 1. Tekst van pagina-husqvarna-of-gardena.md tegen de bladen Modellen en Scores (en Bronnen, Instellingen)
- **Geen afwijkingen** in oppervlak (Husqvarna 600-7.500 m², Gardena 250-1.500 m²), helling (30-50% en 25-35%), geluid (55-62 en 55-58 dB(A); 308V/312V/R6V 62, 430V en sense 55), camera (308V, 312V, R6V, 410VE, 430V, 450V; sense 400/600), GPS (430V, 450V, 410VE; sense 400/600), alarm (alle Husqvarna 1, alle Gardena 0), pincode (alle 1), app-rating (Automower Connect 4,39 Google Play; smart system 4,49), garantie (2 jaar, accu 2 jaar; 3 jaar na registratie), zonder draad (alle Husqvarna behalve 305; sense/free tegen max/city/minimo) en de **score per model** (M069 96,4 · M070 94,5 · M066/M067/M068 84,5 · M010 87,3 · M020/M022 69,5 · M021 52,7 · M071/M072 78,6 · M011/M055 60,9 · M054 46,4 · M025 44,5 · M023/M024 40,9).
- **Aantallen:** 17 modellen met functiescore in Scores (9 Husqvarna, 8 Gardena; de uitverkochte Automower 105, M019, heeft geen gegevens) = "17 modellen" in de metabeschrijving. Ook in orde: Connect Kit 209 euro en RS1 309 euro (Bronnen M066-M068, 1-11), 4G 10 jaar gratis (KA-01298), draadset 305 94,99-239 euro, 150 m draad in de doos bij minimo/city, uitlopend 410VE/minimo/city, minimum 50 reviews (Instellingen), reviews op merksites niet meegeteld (TestFreaks, vertaald).
- **Gemeld, niet aangepast:**
  1. **Alarm Gardena "Niet genoemd"** (tabel, keuzetabel, "Waar Husqvarna beter in is", FAQ): de Gardena-productpagina's zeggen uitdrukkelijk **"Alarm: Nee"** (M011, M025, M054, M055, M071, M072); de handleiding van de max 1200 (M054) noemt in een algemene veiligheidszin wel "het ingebouwde alarm" (meerderheid 0). "Bij geen van de Gardena-modellen noemt Gardena er een" klopt dus strikt niet; "geen alarm" zou beter bij de gegevens passen.
  2. **App Gardena "Gardena smart system, 4,49"**: geldt voor sense en free (M011, M055, M071, M072). De minimo 250/500, city 250 en max 1200 (zonder Gateway) werken met de **GARDENA Bluetooth App, 4,37** (App Store NL). Bij Husqvarna staat "in Google Play", bij Gardena is 4,49 de App Store NL-waarde (Google Play 4,52).
  3. **FAQ "Heeft Gardena of Husqvarna GPS?"**: "de kleinere Husqvarna-modellen alleen met een losse Connect Kit": de uitlopende 410VE NERA (1.500 m²) heeft 4G/GPS ingebouwd (de tabel noemt hem wel), en voor de 305 is het een andere kit van 329 euro (M021) in plaats van 209.
  4. **Keuzetabel "Tot 1.500 m²"**: Husqvarna 310E NERA (69,5); de uitlopende 410VE NERA (1.500 m², camera, 87,3) staat er niet bij.
  5. **Garantie:** Husqvarna is in Excel ook "2 jaar consument (voorwaarden: registratie en onderhoud volgens handleiding)"; de pagina noemt alleen bij Gardena "na registratie". "De accu valt buiten de gewone voorwaarden" staat zo bij minimo, city, max 1200 en free 1500 ("accu uitgesloten"); bij sense 400/600 "accu-voorwaarden niet op de productpagina", bij de free 800 komt de garantie uit een zoekresultaat ("voorwaarden niet zelf gelezen"). Dat laatste past ook niet bij "Alle waarden volgens de handleidingen en productpagina's".
  6. **"Gardena is een merk van de Husqvarna Group"** (FAQ) en "horen bij dezelfde groep" (korte antwoord): geen bronregel in het Excel-bestand (alleen de Gardena-handleidingen op content.tdr.dss.husqvarnagroup.net en husqvarnagroup.com bij de beeldrechten in Logboek).
  7. **Kaarttekst M055** (modelgegevens, niet de md): pluspunt "App-rating 4,48"; Excel sinds de verversing van 1-11: 4,49 (de pagina zegt 4,49).

### 2. Conceptpagina husqvarna-of-gardena-robotmaaier (#461, concept)
- Er bestond geen pagina met deze slug (ook niet in de prullenbak): **nieuw concept**, geen bovenliggende pagina. **Niet aangeraakt:** het oude lege sjabloonconcept #26 `husqvarna-vs-gardena` ("Kop-aan-kop" met invulvelden, sitestructuur); zelfde onderwerp, andere slug. Mandy: weggooien of laten staan?
- Gebouwd met `scripts/ronde93_bouw.py` (van `ronde88_gardena_bouw.py`/`ronde82_bouw.py`), inhoud `scripts/ronde93/husqvarna-of-gardena.json`, gezet met `scripts/ronde93_pagina.py`. Opmaak als de kopersgidsen (patroon pagina-merk) met het bovenschrift **"Vergelijking"**; kruimelpad "Husqvarna of Gardena robotmaaier"; auteursblok als patroonverwijzing.
- **Yoast-metabeschrijving uit de md** (live gecontroleerd): "Husqvarna Automower of Gardena Sileno? Zo verschillen ze in navigatie, GPS, alarm, geluid en garantie, met onze functiescores voor 17 modellen."
- Kaarten M069, M068, M067, M072, M071, M055 in die volgorde: **96,4 · 84,5 · 84,5 · 78,6 · 78,6 · 60,9** (gelijk aan md en Scores). Prijsblok van het thema: bij de vijf Husqvarna/sense-kaarten alleen "Bekijk de actuele prijs" (fabrikant; niet bij Bol, Coolblue of Amazon), bij de free 1500 ook Bol (1.013 euro) en Coolblue (1.909 euro). In de inhoud geen winkellinks of prijzen.
- Keuzetabel: Aspire R6V, 312V, 430V NERA, Sileno sense 600 en Sileno free 1500 (2×) linken naar hun kaart. Tekstlinks: Hoe we beoordelen (#scoremodel), mailto. "Meer lezen": beste, zonder draad, kosten, mesjes, Stihl (uit de lijst interne links van de md); Husqvarna, Gardena, kleine en grote tuin via het linkscript (opdracht). Het lege eerste kopvak van de eerste tabel is zoals in de md.
- Bronnen uit het blad Bronnen voor de zes kaarten en de tien modellen die de tekst verder bij naam noemt (450V, 308V, 410VE, 310E, 305; free 800, max 1200, city 250, minimo 250/500): 6 · 8 · 8 · 4 · 4 · 5 en 6 · 8 · 13 · 18 · 18 · 4 · 6 · 11 · 11 · 10 regels. De 305E NERA (niet bij naam genoemd) heeft geen bronnenblok.

### 3. Links: klaargezet, niet gedraaid (`scripts/ronde93_links.py`)
- Husqvarna #20 en Gardena #21, "Meer lezen", laatste regel (na grote tuin): "**Husqvarna of Gardena robotmaaier**? De twee merken vergeleken." (tekst Mandy, link op de paginanaam).
- Hub #10 ("Meer lezen", na de grote-tuinregel) en pagina 1 #11 (na de grote-tuinzin): dezelfde zin (hiervoor gaf de opdracht geen eigen tekst).
- Nieuwe pagina #461, "Meer lezen" (na Stihl): Husqvarna, Gardena, kleine tuin ("vijftien modellen tot 600 m²"), grote tuin, met de teksten van de andere pagina's.
- Weigert zolang #461 geen status publish heeft (getest zonder opties). Met `--proef-concept` (alleen lezen): alle vijf ankers precies één keer, geen meldingen.

### 4. Controles
- Concept (weergegeven inhoud in de omhulling van de hub, `scripts/ronde93_controle.js`), 390 en 1440 px: geen horizontale scroll (eerste tabel schuift op 390 px binnen haar vak, 509 px in 349 px), 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan, geen verzoek naar winkels.
- Alle tekst uit de md staat op de weergegeven pagina (162 stukken, 0 ontbrekend).
- Interne links (/, auteur, hoe-we-beoordelen met #scoremodel/#verdienmodel, hub, zonder draad, kosten, mesjes, Stihl; voor het linkscript Husqvarna, Gardena, kleine en grote tuin): HTTP 200; het eigen adres geeft als concept 404.
- Momentopname van alle 26 openbare adressen vóór en na het concept: **geen verschillen** (kaarten, scores, volgorde, winkel-links, tekst).
- **Download:** `paginatekst-husqvarna-of-gardena.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository; `scripts/paginatekst.js`).
- LiteSpeed geleegd via de dataroute (kopie `backups/modellen-voor-ronde93-20261103-115716.json`; modelgegevens daarna ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).
- Niet gedraaid: routetest en Bol-controle (geen thema- of datawijziging).

### Nog te doen
- [ ] Mandy: CDN legen; de pagina nalezen (ook de zeven meldingen bij punt 1) en publiceren; besluiten over concept #26.
- [ ] Claude: na Mandy's bericht `scripts/ronde93_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 94 (3 november 2026): Husqvarna-of-Gardena-pagina gepubliceerd, links gezet

Mandy: /husqvarna-of-gardena-robotmaaier/ (#461) is gepubliceerd (titel, slug en metabeschrijving zoals gezet, geen bovenliggende pagina; één revisie, 462, 13:00).

- **Gepubliceerde inhoud vergeleken met `scripts/ronde93/husqvarna-of-gardena.json`:** het enige verschil is het auteursblok, dat in de editor is omgezet van patroonverwijzing naar uitgeschreven HTML, net als bij de andere pagina's. Opnieuw bouwen met `ronde93_bouw.py` zou de links hieronder weghalen.

### Links (`scripts/ronde93_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde93-links-voor-20261103-120450.json` (niet in git). Alle vijf pagina's bleven gepubliceerd; de inhoud is zoals bedoeld.
- Toegevoegd en live gecontroleerd (openbare HTML):
  - Husqvarna #20 en Gardena #21, "Meer lezen", laatste regel: "Husqvarna of Gardena robotmaaier? De twee merken vergeleken.";
  - hub #10 ("Meer lezen", na de grote-tuinregel) en pagina 1 #11 (na de grote-tuinzin): dezelfde zin;
  - #461, "Meer lezen" (na Stihl): Husqvarna, Gardena, kleine tuin, grote tuin.

### Controles
- Momentopname van alle 27 openbare adressen (nu met /husqvarna-of-gardena-robotmaaier/) vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen alleen de nieuwe regels, de datum "bijgewerkt op" / "Laatst nagekeken op" op de vier gewijzigde oudere pagina's (1 → 3 november; het thema toont de wijzigingsdatum) en "Onlangs bijgewerkt" (home).
- Nieuwe pagina live: 96,4 · 84,5 · 84,5 · 78,6 · 78,6 · 60,9; free 1500 met Bol en Coolblue, de andere vijf "Bekijk de actuele prijs".
- De vijf gewijzigde pagina's op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle interne links HTTP 200, ankers in orde (behalve de bestaande footerknop #cookie-instellingen), geen JavaScript-fouten van de site (op de hub alleen de in de test geblokkeerde bol-foto's); invulvelden alleen de tuinkeuzehulp (hub, pagina 1).
- LiteSpeed geleegd via de dataroute (door het linkscript; modelgegevens ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/husqvarna-of-gardena-robotmaaier/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen; editortabs van #10, #11, #20, #21 en #461 sluiten of herladen vóór opnieuw opslaan.
- [ ] Open uit ronde 93: de zeven tekstmeldingen en concept #26 `husqvarna-vs-gardena`.

## Ronde 95 (3 november 2026): Husqvarna-of-Gardena-pagina MET DE HAND gewijzigd, tekst M055, concept #26 naar de prullenbak (zonder thema-zip)

**Let op: /husqvarna-of-gardena-robotmaaier/ (#461) is in deze ronde met de hand gewijzigd en mag NIET opnieuw uit de md of met `scripts/ronde93_bouw.py` gebouwd worden** (dan gaan deze wijzigingen en de links van ronde 94 verloren). Latere wijzigingen alleen via de API, met gerichte vervangingen en een kopie vooraf.

Uitgevoerd met `scripts/ronde95.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen, daarna `--schrijf`. Kopieën vooraf (niet in git): `backups/ronde88-r95-pagina461-voor-20261103-121223.json` (de naam begint door de bibliotheek met "ronde88-"), `backups/modellen-voor-ronde95-20261103-121225.json`, `backups/r95-pagina26-voor-*.json`.

### Pagina #461 (elke zoektekst precies 1×; status publish gebleven, inhoud zoals bedoeld)
1. Tabel "in één oogopslag": Diefstalalarm/Gardena "Niet genoemd" → "Nee volgens de productpagina's van Gardena" (gezocht mét de rij, want "Niet genoemd" staat 2× op de pagina); App/Gardena → "Gardena smart system 4,49 (sense en free); Bluetooth-app 4,37 (minimo, city en max)"; Garantie/Husqvarna → "2 jaar op de maaier en de accu, onder voorwaarden"; Garantie/Gardena → "3 jaar na registratie (bevestigd bij de minimo's en de sense-modellen); de accuvoorwaarden verschillen per model".
2. Korte antwoord: "geeft bij de modellen waar we dat bevestigden 3 jaar garantie na registratie".
3. Keuzetabel "Tot 1.500 m²", Husqvarna: "…, zonder camera, of de uitlopende 410VE NERA (87,3, met camera)".
4. Bullets Alarm en Garantie vervangen zoals opgegeven.
5. FAQ GPS (410VE, Connect Kit 209 euro, 305 met andere kit 329 euro), FAQ diefstalalarm, FAQ garantie vervangen zoals opgegeven.
- Punt 8: "Gardena is een merk van de Husqvarna Group" ongewijzigd (bron volgt in het blad Bronnen).
- **Gemeld, niet gewijzigd:** keuzetabel rij "Een alarm", Gardena-cel staat nog op "Niet genoemd". In de kaartteksten (analyse M071, M072, M055) staat nog "een diefstalalarm noemt Gardena niet".

### Modelgegevens M055 (dataroute)
- Pluspunt "App-rating 4,48, koppeling met slimme thuissystemen" → "4,49". **4,48 kwam verder nergens voor** in de modelgegevens (alle velden van alle 71 modellen nagelopen) en in `scripts/modellen_analyse.json` niet; in `scripts/modellen_teksten.json` 1× (M055), daar ook aangepast. Alleen dit veld veranderd (gecontroleerd); live na upload gelijk aan bedoeld.

### Concept #26 husqvarna-vs-gardena
- Gecontroleerd: geen link naar `husqvarna-vs-gardena`, `?page_id=26` of `?p=26` in de inhoud van de 27 gepubliceerde pagina's en ook niet in hun openbare HTML (menu, footer). **Naar de prullenbak** (status trash, terug te zetten in WordPress); kopie vooraf in backups/.

### Controles
- Momentopname van alle 27 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen op #461 (de bedoelde zinnen) en op /gardena-robotmaaier/ (kaart M055: 4,48 → 4,49; de kaart staat ook op #461).
- #461 op 390 en 1440 px: HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, ankers in orde (behalve de bestaande footerknop #cookie-instellingen), interne links HTTP 200. Kaarten 96,4 · 84,5 · 84,5 · 78,6 · 78,6 · 60,9. Alle nieuwe teksten 1× in de openbare HTML.
- LiteSpeed geleegd via de dataroute (de upload van M055). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #461 sluiten of herladen vóór opnieuw opslaan.

## Ronde 96 (4 november 2026): keuzetabel "Een alarm" en kaartteksten M071, M072, M055 (zonder thema-zip)

Uitgevoerd met `scripts/ronde96.py` (via `scripts/ronde88_lib.py`): proefdraai, daarna `--schrijf`. Kopieën vooraf (niet in git): `backups/ronde68-pagina461-voor-20261103-185300.json` en `backups/ronde68-modellen-voor-20261103-185300.json` (eerste poging, gisteren afgebroken vóór er iets werd geschreven), `backups/ronde88-r96-pagina461-voor-20261104-090212.json`, `backups/modellen-voor-ronde96-20261104-090214.json`. #461 blijft met de hand gewijzigd (zie ronde 95): niet opnieuw bouwen.

### 1. Pagina #461 /husqvarna-of-gardena-robotmaaier/
- Keuzetabel, rij "Een alarm": Gardena-cel "Niet genoemd" → "Nee volgens de productpagina's van Gardena" (gezocht mét de rij, precies 1×). Status publish gebleven, inhoud zoals bedoeld.

### 2. Modelgegevens (dataroute, alleen analyse en minpunten)
- **Analyse M071, M072, M055:** "een diefstalalarm noemt Gardena niet" (elk precies 1×) → "volgens de productpagina's van Gardena heeft hij geen diefstalalarm". De zoektekst kwam bij geen ander model voor. Alleen het veld analyse van deze drie veranderd (gecontroleerd); live na upload gelijk aan bedoeld, 71 modellen.
- **Minpunten niet gewijzigd (gemeld, niet gegokt):** "Geen diefstalalarm genoemd" staat bij geen van de drie. Er staat: M071 en M072 "Geen diefstalalarm", M055 "Geen GPS-tracking en geen diefstalalarm".
- **Repository:** de analyse staat in `scripts/modellen_analyse.json` (daar 3× aangepast, gelijk aan live). In `scripts/modellen_teksten.json` (beste_voor, plus- en minpunten) kwam geen van beide zoekteksten voor: ongewijzigd.
- **Kaarten bijgewerkt op:** /gardena-robotmaaier/ (sense 600, sense 400, free 1500) en /husqvarna-of-gardena-robotmaaier/ (dezelfde drie). Op geen andere openbare pagina staat de tekst.

### Controles
- Momentopname van alle 28 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen alleen de bedoelde zinnen op de twee pagina's hierboven en de datum "bijgewerkt op 4 november 2026" (#461, home, auteurspagina's).
- #461 en /gardena-robotmaaier/ op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, 0 JavaScript-fouten, geen "[", "]", "{", "}", geen invulveld, interne links HTTP 200, ankers in orde (behalve de bestaande footerknop #cookie-instellingen). Kaarten #461 96,4 · 84,5 · 84,5 · 78,6 · 78,6 · 60,9; Gardena 78,6 · 78,6 · 60,9 · 60,9 · 46,4 · 44,5 · 40,9 · 40,9.
- LiteSpeed geleegd via de dataroute (upload en daarna nogmaals). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #461 sluiten of herladen vóór opnieuw opslaan.

### Nog te doen
- [ ] Mandy: CDN legen.
- [ ] Mandy: beslissen of de minpunten "Geen diefstalalarm" (M071, M072) en "Geen GPS-tracking en geen diefstalalarm" (M055) ook anders moeten.

## Ronde 97 (4 november 2026): minpunten M071, M072, M055; conceptpagina robotmaaier-rtk-lidar-camera, linkscript klaargezet (zonder thema-zip)

Aangeleverd: `pagina-robotmaaier-rtk-lidar-camera.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd.**

### 1. Modelgegevens (dataroute, `scripts/ronde97_minpunten.py`): alleen het veld minpunten
- Proefdraai zonder meldingen, daarna `--schrijf`. **Kopie vooraf:** `backups/modellen-voor-ronde97-20261104-092156.json` (niet in git).
- M071 en M072: "Geen diefstalalarm" → "Geen diefstalalarm volgens de productpagina's van Gardena"; M055: "Geen GPS-tracking en geen diefstalalarm" → "Geen GPS-tracking; geen diefstalalarm volgens de productpagina's van Gardena". Elk precies 1× als heel minpunt.
- Het script weigert bij elk ander verschil: alleen `minpunten` van deze drie veranderd (gecontroleerd), algemene velden gelijk; live na upload gelijk aan bedoeld, 71 modellen. Hetzelfde in `scripts/modellen_teksten.json` (daarna gelijk aan live).
- **Niet gewijzigd (niet gevraagd), wel vergelijkbaar:** M054 (max 1200) "Geen diefstalalarm"; M007, M052, M053 "Geen pincode en geen diefstalalarm"; M058 "…; geen diefstalalarm genoemd".
- Kaarten bijgewerkt op /gardena-robotmaaier/ en /husqvarna-of-gardena-robotmaaier/ (de enige openbare pagina's met deze drie kaarten).

### 2. Tekst van pagina-robotmaaier-rtk-lidar-camera.md tegen het Excel-bestand (Modellen, Scores, Overzicht, Reviews, Instellingen)
- **Klopt:** navigatie per genoemd model (RTK: i205/i206/X420, Husqvarna 305E/310E/V-modellen/430V/450V, Gardena free en sense, Worx Vision Cloud, Roborock Q105/Q110; LiDAR: Mova LiDAX Ultra, Dreame A1 Pro, Ecovacs A3000, ViAX 500 met camera's, i210/i220 LiDAR Pro; camera: Eufy C15/E15/E18, ViAX 250); geen camera en obstakel pas na botsing bij 305E, 310E, free; Connect Kit 209 en RS1 309 euro; 430V/450V 4G ingebouwd; Gardena free gateway met LAN-kabel; sense gratis ingebouwde sim; Worx cloud-RTK levenslang gratis, wifi alleen bij het laadstation; Roborock referentiestation in de doos; helling Mova AWD 80%, X420 en WR342E 84%, gewone modellen 25-55%; geluid Mova AWD 66, X420 68; i205/i206 tegenstrijdig AWD (geen 4WD-bonus); scores M015 96,4 · M059 87,3 · M056 84,1 · M053 62,3 · M060 87,3 · M058 79,5 · M069 96,4; oppervlak van de zes kaarten; minimum 50 reviews.
- **Gemeld, niet aangepast:**
  1. **M058 "de grootste draadloze maaier met een score (3.000 m²)"**: klopt niet. Husqvarna 430V NERA (4.800 m², 96,4) en 450V NERA (7.500 m², 94,5) zijn ook draadloos en hebben een score. Wel de grootste met LiDAR.
  2. **4WD "luider" en FAQ "66 tot 68 dB(A)"**: voor de Worx WR342E staat geen geluidswaarde in Modellen; de opmerking noemt 55,4/55,7 gemeten en 57/58 gegarandeerd voor de reeks, zonder koppeling per type (dus juist niet luider). Bij X420 en WR342E is de kolom Vierwielaandrijving leeg (niveau basis); alleen de opmerkingen noemen vierwielaandrijving.
  3. **"Een stille maaier"**: de Gardena sense 400 en 600 hebben ook 55 dB(A) (zelfde als de 430V); ze staan er niet bij.
  4. **M015 "de hoogste functiescore (96,4)"**: gedeeld met de Husqvarna 430V NERA (96,4; de FAQ noemt dat wel).
  5. **Navimow "anders gebruik je de antenne uit de doos"** (ook FAQ antenne): geldt voor i205, i206 en X420; de i210/i220 LiDAR Pro hebben geen antenne in de doos (Overzicht: "Network RTK, geen antenne in de doos"), en de uitlopende i105E heeft geen netwerk-RTK (alleen antenne).
  6. **"LiDAR en camera niet" (korte antwoord) en "LiDAR en camera hebben dat bezwaar niet" (praktijk)**: bij de Eufy C15 (M052/M053) zegt de handleiding "Reliable 2.4G or 5G Wi-Fi coverage" bij het gazon (Overzicht: "wifi bij het gazon"). Voor navigatie geldt het voor LiDAR wel; voor de app vragen Mova, Dreame, Ecovacs en Roborock wifi.
  7. **Reviews 310E NERA**: Excel zegt "satelliet-/verbindingsverlies of slechte GPS-dekking onder bomen in 4 teksten" (20 gelezen, niet meegeteld). Dat de maaier dan "stopt" staat er niet zo.
  8. **Praktijk "Gardena free … moet je het hele gazon kunnen bereiken"**: Excel noemt bij de free "thuisinternet + LAN-poort; GNSS-signaal" (gateway-bereik circa 100 m in de opmerking), geen dekking over het hele gazon. Die eis staat juist bij de sense ("mobiele dekking over het hele gazon"), die in deze opsomming ontbreekt.
  9. **Husqvarna "Zonder wifi heb je een Connect Kit (209 euro) of een referentiestation (309 euro) nodig"**: geldt voor 305E, 310E, 308V, 312V, R6V; bij de 430V/450V (4G) alleen een referentiestation als er geen mobiele of wifi-dekking is (prijs voor die modellen niet in Excel).
  10. **GPS via 4G "Navimow"** (praktijk): de i105E heeft geen 4G (Access+ los); Gardena sense (GPS 1 via ingebouwde sim) ontbreekt in die opsomming (staat wel in de keuzetabel). "Mova AWD": alleen de 1000 AWD heeft GPS 1; 1600/2000 AWD zijn niveau basis (4G ingebouwd volgens de opmerking bij de 1600 AWD).
  11. **"Mova … LiDAR; zonder antenne of basisstation"** (merkenlijst): de Mova ViAX 250 is camera, geen LiDAR (de tabel zegt dat wel goed).
  12. **"Navimow noemt het 'aandrijving op alle wielen'"** bij i205/i206: die woorden staan in Excel bij de i210/i220 LiDAR Pro; bij de i205 "Driewielaandrijving"/"all-wielaandrijving", bij de i206 "3 AWD". De strekking (drie wielen, handleiding vierwielaandrijving, tegenstrijdig) klopt.
- "Meer dan dertig modellen": 72 modellen in Modellen, waarvan 41 met een functiescore in Scores; klopt.

### 3. Conceptpagina robotmaaier-rtk-lidar-camera (#470, concept)
- Er bestond geen pagina met deze slug (ook niet in de prullenbak): **nieuw concept**, geen bovenliggende pagina.
- **Oude lege sjablonen over hetzelfde onderwerp (niet verplaatst, niet aangeraakt):** #35 `rtk-of-begrenzingsdraad` ("RTK of begrenzingsdraad"), #36 `gps-vision-lidar-robotmaaier` ("GPS, vision en LiDAR bij robotmaaiers"), #37 `rtk-antenne-robotmaaier` ("Wat is een RTK-antenne"), #38 `robotmaaier-4wd-of-2wd` ("4WD of 2WD robotmaaier"); alle vier concept onder #27 Kopersgids, met de lege sjablooninhoud ("Een robotmaaier kiezen in 5 stappen", "[Naam auteur]", "[datum]"). Verwant: #48 `robotmaaier-gps-bomen` en #43 `robotmaaier-abonnement-4g` (ook leeg).
- Gebouwd met `scripts/ronde97_bouw.py` (van `ronde93_bouw.py`), inhoud `scripts/ronde97/rtk-lidar-camera.json`, gezet met `scripts/ronde97_pagina.py`. Opmaak als de kopersgidsen (patroon pagina-merk) met bovenschrift **"Uitleg"**; kruimelpad en Yoast-kruimeltitel "RTK, LiDAR of camera"; auteursblok als patroonverwijzing.
- **Yoast-metabeschrijving uit de md** (live gecontroleerd): "RTK, LiDAR of camera? Zo navigeert een robotmaaier zonder draad, met 4WD erbij en voorbeelden uit onze vergelijking van meer dan dertig modellen."
- Kaarten M015, M059, M056, M053, M060, M058 in die volgorde: **96,4 · 87,3 · 84,1 · 62,3 · 87,3 · 79,5**, met de teksten uit de modelgegevens. Prijsblok van het thema: M015 Bol en Coolblue, M059 Amazon, M056 Coolblue en Bol, M053 Coolblue, M058 Coolblue, M060 alleen "Bekijk de actuele prijs"; alle zes ook de fabrikant. In de inhoud geen winkellinks of prijzen.
- Geen modellinks in de tabellen (cellen noemen merken en reeksen). Tekstlink: mailto. "Meer lezen": beste, kosten, Husqvarna of Gardena; de rest via het linkscript (opdracht).
- Bronnen uit het blad Bronnen voor de zes kaarten (5 · 5 · 13 · 11 · 5 · 5 regels) en de modellen die de tekst bij typenaam noemt: i205, i206, X420, i220 LiDAR Pro, 305E, 310E, 430V, 450V, WR342E, Q110, LiDAX Ultra 1600/2000 AWD, ViAX 250, ViAX 500, Dreame A1 Pro, Eufy C15, E15, E18 (5 · 5 · 3 · 2 · 20 · 18 · 6 · 6 · 2 · 13 · 2 · 2 · 5 · 5 · 8 · 13 · 9 · 6).

### 4. Links: klaargezet, niet gedraaid (`scripts/ronde97_links.py`)
- Pagina 1 #11, direct na "Meer over RTK of begrenzingsdraad lees je op de pagina …", en zonder grensdraad #17, direct na de lijst met de drie technieken: "Hoe werkt zonder draad? Zie **RTK, LiDAR of camera**."
- "Meer lezen", laatste regel, op Navimow #264, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366, kleine tuin #16, grote tuin #15 en Husqvarna of Gardena #461: "**RTK, LiDAR of camera**: hoe navigeert een robotmaaier zonder draad?" De hub #10 niet (niet gevraagd).
- #470, "Meer lezen" (na Husqvarna of Gardena): pagina 1, zonder grensdraad, de zeven merkpagina's, kleine en grote tuin, met de teksten van de andere pagina's.
- Weigert zolang #470 geen status publish heeft (getest zonder opties). Met `--proef-concept` (alleen lezen): alle 13 ankers precies één keer, geen meldingen.

### 5. Controles
- Concept (weergegeven inhoud in de omhulling van de hub, `scripts/ronde97_controle.js`), 390 en 1440 px: geen horizontale scroll (eerste tabel schuift op 390 px binnen haar vak, 682 px in 349 px), 0 JavaScript-fouten van de site, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan. Op 1440 px alleen het verzoek naar de bol-foto (media.s-bol.com), die vanuit deze omgeving niet laadt.
- Alle tekst uit de md staat op de weergegeven pagina (99 stukken, 0 ontbrekend).
- Interne links (/, auteur, hoe-we-beoordelen met #scoremodel/#verdienmodel, hub, kosten, Husqvarna of Gardena; voor het linkscript pagina 1, zonder grensdraad, de zeven merkpagina's, kleine en grote tuin): HTTP 200; het eigen adres geeft als concept 404.
- Momentopname van alle 27 openbare adressen vóór (vóór stap 1) en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen de nieuwe minpunten op /gardena-robotmaaier/ en /husqvarna-of-gardena-robotmaaier/. Die twee op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen scroll, 0 JS-fouten, geen haken, geen invulveld; alleen de bestaande footerknop #cookie-instellingen als anker.
- **Download:** `paginatekst-rtk-lidar-camera.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository; `scripts/paginatekst.js`).
- LiteSpeed geleegd via de dataroute (upload stap 1 en nogmaals na het concept; kopie `backups/modellen-voor-ronde97-leeg-20261104-092858.json`, modelgegevens ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).
- Niet gedraaid: routetest en Bol-controle (geen thema- of winkelwijziging).

### Nog te doen
- [ ] Mandy: CDN legen; de pagina nalezen (ook de twaalf meldingen bij punt 2) en publiceren; besluiten over de oude sjablonen #35-#38.
- [ ] Claude: na Mandy's bericht `scripts/ronde97_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 98 (4 november 2026): RTK-LiDAR-camerapagina gepubliceerd, links gezet

Mandy: /robotmaaier-rtk-lidar-camera/ (#470) is gepubliceerd (titel, slug en metabeschrijving zoals gezet, geen bovenliggende pagina; één revisie, 471, 10:34).

- **Gepubliceerde inhoud vergeleken met `scripts/ronde97/rtk-lidar-camera.json`:** het enige verschil is het auteursblok, dat de editor van patroonverwijzing naar uitgeschreven HTML heeft omgezet (zoals bij de andere pagina's). Opnieuw bouwen met `ronde97_bouw.py` zou de links hieronder weghalen.

### Links (`scripts/ronde97_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde97-links-voor-20261104-093733.json` (niet in git). Alle dertien pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd en live gecontroleerd (openbare HTML):
  - pagina 1 #11 (na "Meer over RTK of begrenzingsdraad …") en zonder grensdraad #17 (na de drie technieken): "Hoe werkt zonder draad? Zie RTK, LiDAR of camera.";
  - "Meer lezen", laatste regel, op Navimow #264, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366, kleine tuin #16, grote tuin #15 en Husqvarna of Gardena #461: "RTK, LiDAR of camera: hoe navigeert een robotmaaier zonder draad?";
  - #470, "Meer lezen": pagina 1, zonder grensdraad, de zeven merkpagina's, kleine en grote tuin.

### Controles
- Momentopname van alle 28 openbare adressen (nu met /robotmaaier-rtk-lidar-camera/) vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen alleen de nieuwe regels, de datum "bijgewerkt op" / "Laatst nagekeken op" (→ 4 november) op de twaalf gewijzigde oudere pagina's, en "Onlangs bijgewerkt" (home, auteurspagina).
- Nieuwe pagina live: 96,4 · 87,3 · 84,1 · 62,3 · 87,3 · 79,5.
- De dertien gewijzigde pagina's op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle interne links HTTP 200, ankers in orde (behalve de bestaande footerknop #cookie-instellingen). De enige "fouten" en winkelverzoeken zijn de in de test geblokkeerde bol-foto's van media.s-bol.com (#470, Navimow, Eufy). Invulvelden alleen de bestaande tuinkeuzehulp (pagina 1, zonder grensdraad).
- LiteSpeed geleegd via de dataroute (door het linkscript; modelgegevens ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/robotmaaier-rtk-lidar-camera/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen; editortabs van de dertien pagina's sluiten of herladen vóór opnieuw opslaan.
- [ ] Open uit ronde 97: de twaalf tekstmeldingen en de oude sjablonen #35-#38.

## Ronde 99 (4 november 2026): RTK-pagina, Ecovacs "grootste", 310E-reviews MET DE HAND gewijzigd; sjablonen #35-#38 naar de prullenbak (zonder thema-zip)

**Let op: /robotmaaier-rtk-lidar-camera/ (#470), /beste-robotmaaier/ (#10), /robotmaaier-grote-tuin/ (#15) en /husqvarna-robotmaaier/ (#20) zijn in deze ronde met de hand gewijzigd en mogen NIET opnieuw uit de md of met een bouwscript gebouwd worden.** Latere wijzigingen alleen via de API, met gerichte vervangingen en een kopie vooraf.

Uitgevoerd met `scripts/ronde99.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen, daarna `--schrijf`. Elke zoektekst precies 1×; alle pagina's bleven gepubliceerd; inhoud zoals bedoeld. Kopieën vooraf (niet in git): `backups/ronde88-r99-pagina{470,10,15,20}-voor-20261104-12495x.json`, `backups/modellen-voor-ronde99-20261104-125002.json`, `backups/r99-pagina{35..38}-voor-*.json`.

### A. #470 /robotmaaier-rtk-lidar-camera/
1. Korte antwoord: "de Mova LiDAX Ultra-modellen, de Mova ViAX 500, de Ecovacs-modellen en de Dreame A1 Pro met LiDAR".
2. Praktijk: "via wifi, een gateway of mobiele dekking (… Gardena free en sense)"; reviews 310E "problemen door satelliet- of verbindingsverlies" plus de zin over geen satellietsignaal / wifi bij het gazon (Eufy C15).
3. 4WD-alinea en FAQ 4WD/AWD: Mova AWD 66 en X420 68 dB(A); WR342E geluid onbekend.
4. Keuzetabel "Een stille maaier": 430V en Gardena sense 400/600 (55), Mova niet-4WD (57).
5. Waarom deze i210: "(96,4, gedeeld met de Husqvarna Automower 430V NERA)".
6. Navimow-bullet: "(bij de i205, i206 en X420; de LiDAR Pro-modellen hebben geen antenne nodig)"; FAQ antenne aangepast.
7. Waarom deze Ecovacs: "een van de grootste draadloze maaiers met een score (3.000 m²; alleen de Husqvarna 430V en 450V zijn groter)"; Husqvarna-bullet begint met "Bij de 308V, 312V, Aspire R6V, 305E en 310E: Zonder wifi …" (letterlijk, met hoofdletter Z na de dubbele punt, zoals opgegeven).

### B. Zoekopdrachten op alle 28 gepubliceerde pagina's en in de modelgegevens
1. **"grootste draadloze maaier" bij de Ecovacs** → "een van de grootste draadloze maaiers met een score in onze selectie (3.000 m²)":
   - #10 hub, Waarom deze Ecovacs: "…in onze selectie (3.000 m²): 50% helling volgens Ecovacs, met LiDAR zonder draad."
   - #15 grote tuin, "Robotmaaier voor 3.000 m²": "De Ecovacs GOAT A3000 LiDAR Pro (79,5) is een van de grootste …"; Waarom deze Ecovacs; FAQ "Wat is de grootste robotmaaier zonder draad?" met het opgegeven antwoord (450V, 430V, Ecovacs, Cramer AiConic).
   - #470: zie A7 (eigen tekst van Mandy).
   - Modelgegevens M058 analyse: "is een van de grootste draadloze maaiers met een score in onze selectie (3.000 m²), met een helling tot 50% volgens Ecovacs." Alleen dat veld veranderd (gecontroleerd), ook in `scripts/modellen_analyse.json`. Zichtbaar in de kaart op /beste-robotmaaier/, /robotmaaier-zonder-draad/, /robotmaaier-grote-tuin/ en #470. In beste_voor, plus- en minpunten en `modellen_teksten.json` kwam het niet voor.
2. **"stopt als hij het satellietsignaal kwijtraakt"** → "problemen door satelliet- of verbindingsverlies": #20 Husqvarna ("Waar op te letten") en #470 (A2). Verder nergens op de pagina's.
- **Gemeld, niet gewijzigd (andere bewoording, niet gegokt):** minpunt M022 (310E NERA, live en `modellen_teksten.json`): "In vier van de twintig gelezen reviews (vertaald, niet in de score) stopt de maaier als het satellietsignaal wegvalt". Analyse M008 (Dreame A1 Pro): "opgegeven oppervlak tot 2.000 m²: het grootste in onze selectie" (klopt niet meer: 430V, 450V, Ecovacs zijn groter).

### C. Sjablonen
- #35 `rtk-of-begrenzingsdraad`, #36 `gps-vision-lidar-robotmaaier`, #37 `rtk-antenne-robotmaaier`, #38 `robotmaaier-4wd-of-2wd`: geen link (slug, `?page_id=` of `?p=`) in de inhoud of de openbare HTML (menu, footer) van de 28 gepubliceerde pagina's. **Naar de prullenbak** (status trash, terug te zetten in WordPress).

### Controles
- Momentopname van alle 28 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen de bedoelde zinnen (ook in de kaart M058 op vier pagina's), de datum "bijgewerkt op" op de gewijzigde pagina's en "Onlangs bijgewerkt" (home, auteurspagina). De oude zinnen staan op geen van de vijf pagina's meer.
- #470, #10, #15, #20 op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", interne links HTTP 200; alleen de bestaande footerknop #cookie-instellingen als anker; de enige fouten/winkelverzoeken zijn de geblokkeerde bol-foto's (media.s-bol.com); invulvelden alleen de tuinkeuzehulp op de hub.
- LiteSpeed geleegd via de dataroute (upload M058). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #470, #10, #15 en #20 sluiten of herladen vóór opnieuw opslaan.

### Nog te doen
- [ ] Mandy: CDN legen.
- [ ] Mandy: beslissen over het minpunt van M022 en de analyse van M008 (zie B).

## Ronde 100 (4 november 2026): conceptpagina's robotmaaier-diefstal-verzekering en robotmaaier-egels, linkscript klaargezet (zonder thema-zip)

Aangeleverd: `pagina-robotmaaier-diefstal-verzekering.md`, `pagina-robotmaaier-egels.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd.** Modelgegevens niet gewijzigd.

### 1. Tekst tegen het Excel-bestand
**Diefstalpagina** (beveiligingstabel tegen Modellen kolommen Pincode/Alarm/GPS-tracking/Geofence-melding en Scores; verzekering en politie tegen het blad "Diefstal en verzekering").
- **Klopt:** alle 18 rijen van de beveiligingstabel (pincode, alarm, GPS, geofence per model gelijk aan Modellen; alle genoemde modellen hebben een score); de modulekosten (Connect Kit 209 en 329, Mova Link 249, Dreame 69 of 99,99, Eufy 99, Worx Find My Landroid 149); Navimow 1 jaar + 29,99 (i205, i210 LiDAR Pro), Mova 1600 1 jaar en 1000 AWD 3 jaar, Husqvarna 430V/450V 10 jaar (KA-01298), Gardena sense gratis sim, Eufy proefdata; de vijf verzekeraars (bij naam, tuinbepaling, eigen risico, Univé dagwaarde en Buitenshuisdekking); geen eis tot vastzetten of afgesloten tuin; politie.nl (DigiD of bureau, "overige diefstal"); NOS 10-08-2023; Husqvarna KA-01421 en de fabrikantclaim.
- **Gemeld, niet aangepast:**
  1. "Waarom deze" i210 LiDAR Pro: "de hoogste functiescore (96,4)" is gedeeld met de Husqvarna 430V NERA (96,4), die op deze pagina ook een kaart heeft.
  2. Tabel: de Navimow i105E (M001, uitlopend, score 75,9: pincode ja, alarm/GPS/geofence alleen met Access+ 99,99 euro) ontbreekt, terwijl de toelichting zegt "voor de modellen waarvan we de beveiliging hebben uitgezocht en een score hebben". Ook de uitverkochte i210 LiDAR (M003, alle vier) en Ecovacs O1200 (M009) staan er niet in.
  3. 305E en 310E NERA "GPS standaard: Nee": de Connect Kit (209 euro) past volgens Bronnen ook op deze twee (zelfde artikel); de tabel noemt hem alleen bij 308V/312V/R6V.
  4. "Navimow 1 jaar, daarna 29,99 euro": voor de i206 AWD zegt Excel "prijs na het eerste jaar niet bevestigd voor NL" (deels gedekt door "Wat we nog niet weten").
  5. "De AWD-modellen 3 jaar" en FAQ "de Mova LiDAX Ultra 1600 en AWD-modellen" (GPS standaard): alleen de 1000 AWD (M060) is uitgezocht en heeft een score; 1600 AWD en 2000 AWD zijn niveau basis (opmerking: 4G ingebouwd, 3 jaar gratis), zonder pincode/alarm/geofence.
  6. "Bij een schade vragen verzekeraars meestal bewijs van eigendom, waarde en leeftijd, en aangifte": in Excel alleen bij Interpolis en Centraal Beheer (beide Achmea); ANWB en NN "niet nagezocht", Univé "niets op deze pagina's".
  7. "Het Verbond van Verzekeraars heeft geen standpunt": Excel zegt "op de gevonden pagina's geen standpunt" (status niet gevonden).
  8. "Braaksporen alleen bij bijgebouwen en bergingen": Excel noemt ook opslag elders en een garage op een ander adres (Interpolis/CB), kelder, garagebox en gemeenschappelijke ruimte (ANWB). Klein.
  9. Eigen risico: All Risk bij Centraal Beheer (altijd 100 euro) en Interpolis (100 euro bij zelf veroorzaakt, 0 bij diefstal) niet genoemd. Klein.

**Egelpagina** (fabrikanten tegen blad Egels kolom "Dierenherkenning (fabrikant)", nachtpauze en bewoording; adviezen en regels tegen (a) en (c)).
- **Klopt:** Egelbescherming (16-04-2026), Zoogdiervereniging/Zodion (659 eigenaren, 1 op 30, lage rand onder 4,5 cm, intrekbare messen), Egelwerkgroep Amsterdam-Noord, Dierenbescherming en Vogelbescherming; NOS april 2026; motie-Kostić (Waals verbod 18:00-9:00, aangenomen, verzoek); art. 431 Sr; Rijksoverheid-route; geen APV gevonden. Fabrikantentabel: Ecovacs A3000, Worx Vision Cloud (FiatLux) en draadmodellen ("Save the Hedgehogs"), Eufy C15 met garage vs. C15 Solo/E15/E18, Husqvarna 430V/450V en de merkbrede persvragen, Navimow "Diervriendelijk" zonder nachtpauze, Mova, Roborock "Diervriendelijk", Gardena/Stihl/Cramer/Dreame, handleidingwaarschuwingen Gardena en Husqvarna; "Tips voor een egelvriendelijke tuin" bij 305, 305E, 310E.
- **Gemeld, niet aangepast:**
  1. "De Tweede Kamer nam in juni 2026 een motie aan": Excel heeft 16-06-2026 als datum van indienen; dat hij is aangenomen staat er (gegevensmagazijn), de datum van de stemming niet.
  2. Zoogdiervereniging: Excel noemt ook "voor de biodiversiteit het beste: geen robotmaaier"; staat niet in de tabel.
  3. Ter info: de Navimow-handleidingen i205/i206 noemen BioLife-zones (no-go) voor o.a. egels; volgens de regel van Mandy blijft Navimow "ja, kleine dieren".
  4. Cramer AiConic 8 en RM1500/2000/2700 zijn "niet geopend" (Too many requests; "Overnemen van serie: Mandy beslist"); de tekst zegt "enkele Cramer-modellen hebben we niet onderzocht".

### 2. Conceptpagina's (#489 en #490, concept)
- Geen pagina's met deze slugs (ook niet in de prullenbak): **twee nieuwe concepten**, geen bovenliggende pagina.
- **Oude lege sjablonen over deze onderwerpen (niet verplaatst, niet aangeraakt):** #57 `robotmaaier-diefstal` ("Diefstalbeveiliging en GPS-tracking"), #61 `robotmaaier-verzekering` ("Robotmaaier verzekeren"), #58 `robotmaaier-egels-huisdieren` ("Robotmaaier en egels, huisdieren en kinderen"), #59 `robotmaaier-nacht` ("Robotmaaier 's nachts: regels en overlast"), #43 `robotmaaier-abonnement-4g` ("Robotmaaier met abonnement of 4G"). Alle vijf concept onder #27 Kopersgids, met de lege sjablooninhoud ("Een robotmaaier kiezen in 5 stappen", "[Naam auteur]", "[datum]"); geen link ernaar in de inhoud of openbare HTML van de 28 gepubliceerde pagina's.
- **De kopen-pagina bestaat niet:** /robotmaaier-kopen-waar-op-letten/ (in beide md's als interne link) geeft 404; geen pagina met die slug, ook niet als concept of in de prullenbak (verwant: leeg sjabloon #28 `hoe-kies-je-een-robotmaaier`). Er staat nergens een link naar.
- Gebouwd met `scripts/ronde100_bouw.py` (van `ronde97_bouw.py`; nieuw: genummerde lijsten, bronnen uit de rijen "Onderzoek …"), inhoud `scripts/ronde100/diefstal-verzekering.json` en `egels.json`, gezet met `scripts/ronde100_pagina.py`. Opmaak als de kopersgidsen (patroon pagina-merk) met bovenschrift **"Uitleg"**; auteursblok als patroonverwijzing.
- **Yoast** (live gecontroleerd): metabeschrijvingen uit de md; kruimeltitel "Diefstal, GPS en verzekering" en "Robotmaaier en egels".
- Kaarten diefstal: M015, M069, M059, M016, M071 = **96,4 · 96,4 · 87,3 · 92,7 · 78,6**; egels: M058, M046, M052, M069, M016 = **79,5 · 72,3 · 62,3 · 96,4 · 92,7**. Teksten en prijsblok uit de modelgegevens (Bol, Coolblue, Amazon volgens prijstaken en schakelaars, verder "Bekijk de actuele prijs"); in de inhoud geen winkellinks of prijzen. Geen modellinks in de tabellen.
- Tekstlinks: robotmaaier kosten (diefstal), mailto. "Meer lezen": beste, zonder draad (+ kosten bij diefstal); de rest via het linkscript.
- **Bronnen** uit het blad Bronnen, veld begint met "Onderzoek diefstal" resp. "Onderzoek egels": per adres één regel (titel, domein, datum, chip Verzekeraar/Brancheorganisatie/Officieel/Nieuws/Fabrikant/Organisatie), geen dubbele adressen: **17** en **12** regels, plus het scoremodel. Bij een rij met meer adressen krijgt het eerste adres de datum van de rij. **Weggelaten:** "Onderzoek diefstal: gemeenten" en "Onderzoek egels: APV / huurders" (geen adres, alleen "Zoekmachine"), "Onderzoek egels: gemeente Groningen" (status niet geopend, niet zelf gelezen, niet in de tekst) en het OData-adres van het gegevensmagazijn bij de motie (API-adres; de motie-pdf staat er wel). Geen bronnen per model (niet gevraagd).
- Let op: het eerlijkheidsblok is het vaste patroon ("handleidingen, fabrikantpagina's en winkelinformatie"); op deze pagina's komen ook verzekeraars, organisaties en overheid aan bod.

### 3. Links: klaargezet, niet gedraaid (`scripts/ronde100_links.py`)
- Hub #10 ("Meer lezen") en pagina 1 #11 ("De modellen een voor een"), direct na de Eufy-regel: "Robotmaaier gestolen? Zie **Diefstalbeveiliging, GPS en verzekering**." en "**Robotmaaier en egels**: advies, regels en welke maaiers egels noemen." **Kopen-pagina: niets (bestaat niet).**
- "Meer lezen", laatste regel, op Navimow #264, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366 en RTK #470: de diefstalzin.
- #489 en #490, "Meer lezen": de andere nieuwe pagina, RTK, en de zeven merkpagina's (teksten als op de andere pagina's).
- Weigert zolang #489 of #490 geen status publish heeft (getest zonder opties). Met `--proef-concept` (alleen lezen): alle 12 ankers precies één keer, geen meldingen.

### 4. Controles
- Concepten (weergegeven inhoud in de omhulling van de hub, `scripts/ronde97_controle.js`), 390 en 1440 px: geen horizontale scroll (de tabellen schuiven op 390 px binnen hun vak), 0 JavaScript-fouten van de site, geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan. Enige geblokkeerde verzoek: de productfoto van M058 op coolblue.bynder.com (afbeelding, geen link), egelpagina 1440 px.
- Alle tekst uit de md staat op de weergegeven pagina (156 en 84 stukken, 0 ontbrekend).
- Interne links (/, auteur, hoe-we-beoordelen met #scoremodel/#verdienmodel, kosten, hub, zonder draad; voor het linkscript RTK en de zeven merkpagina's): HTTP 200; de eigen adressen geven als concept 404; /robotmaaier-kopen-waar-op-letten/ 404 (bestaat niet).
- Momentopname van alle 28 openbare adressen vóór en na het aanmaken van de concepten (`scripts/momentopname.js`): **geen verschillen** (kaarten, scores, volgorde, winkel-links, tekst).
- **Downloads** (niet in de repository): `paginatekst-robotmaaier-diefstal-verzekering.md` en `paginatekst-robotmaaier-egels.md` (volledige weergegeven tekst, FAQ opengeklapt; `scripts/paginatekst.js`).
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN).

### Nog te doen
- [ ] Mandy: CDN legen; beide pagina's nalezen (ook de meldingen bij punt 1) en publiceren; besluiten over de kopen-pagina en de oude sjablonen #43, #57, #58, #59, #61.
- [ ] Claude: na Mandy's bericht `scripts/ronde100_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 101 (4 november 2026): diefstal- en egelpagina gepubliceerd, links gezet

Mandy: /robotmaaier-diefstal-verzekering/ (#489) en /robotmaaier-egels/ (#490) zijn gepubliceerd (slug, metabeschrijving en ouder zoals gezet).

- **Gepubliceerde inhoud vergeleken met `scripts/ronde100/*.json`:** het enige verschil is het auteursblok, dat de editor van patroonverwijzing naar uitgeschreven HTML heeft omgezet (zoals bij de andere pagina's). Opnieuw bouwen met `ronde100_bouw.py` zou de links hieronder weghalen.

### Links (`scripts/ronde100_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde100-links-voor-20261104-170316.json` (niet in git). Alle twaalf pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd en live gecontroleerd (openbare HTML):
  - hub #10 (Meer lezen) en pagina 1 #11, na de Eufy-regel: "Robotmaaier gestolen? Zie Diefstalbeveiliging, GPS en verzekering." en "Robotmaaier en egels: advies, regels en welke maaiers egels noemen.";
  - "Meer lezen", laatste regel, op Navimow #264, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366 en RTK #470: de diefstalzin;
  - #489 en #490, "Meer lezen": de andere nieuwe pagina, RTK en de zeven merkpagina's.
- Kopen-pagina: niets (bestaat niet, zie ronde 100).

### Controles
- Momentopname van alle 30 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**. Tekstverschillen alleen de nieuwe regels en "Onlangs bijgewerkt" (home).
- De twaalf gewijzigde pagina's op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle interne links HTTP 200; alleen de bestaande footerknop #cookie-instellingen als anker en de in de test geblokkeerde productfoto's (bol/Coolblue) als fout. Invulvelden alleen de bestaande tuinkeuzehulp (hub, pagina 1).
- Kaarten live: diefstal 96,4 · 96,4 · 87,3 · 92,7 · 78,6; egels 79,5 · 72,3 · 62,3 · 96,4 · 92,7.
- LiteSpeed geleegd via de dataroute (door het linkscript; modelgegevens ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN), daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/robotmaaier-diefstal-verzekering/ en https://robotmaaierkompas.nl/robotmaaier-egels/.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console: indexering aanvragen; editortabs van de twaalf pagina's sluiten of herladen vóór opnieuw opslaan.
- [ ] Open uit ronde 100: de tekstmeldingen, de kopen-pagina en de oude sjablonen #43, #57, #58, #59, #61.

## Ronde 102 (7 november 2026): diefstal-, egel- en RTK-pagina MET DE HAND gewijzigd, M022, sjablonen naar de prullenbak, conceptpagina robotmaaier-kopen-waar-op-letten, linkscript klaargezet (zonder thema-zip)

**Let op: /robotmaaier-diefstal-verzekering/ (#489), /robotmaaier-egels/ (#490) en /robotmaaier-rtk-lidar-camera/ (#470) zijn in deze ronde met de hand gewijzigd en mogen NIET opnieuw uit de md of met een bouwscript gebouwd worden.** Latere wijzigingen alleen via de API, met gerichte vervangingen en een kopie vooraf.

Aangeleverd: `pagina-robotmaaier-kopen-waar-op-letten.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd.**

**Stand van de tak:** deze sessie begon op ronde 67; de rondes 68-101 stonden al op de remote tak en zijn eerst binnengehaald (fast-forward).

Uitgevoerd met `scripts/ronde102.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen, daarna `--schrijf`. Elke zoektekst precies 1×; de drie pagina's bleven gepubliceerd; inhoud zoals bedoeld. Kopieën vooraf (niet in git): `backups/ronde88-r102-pagina{489,490,470}-voor-20261107-0912*.json`, `backups/modellen-voor-ronde102-20261107-091224.json`, `backups/r102-pagina{57,61,58,59,43}-voor-*.json`.

### A. Diefstalpagina #489
1. Waarom deze i210: "de hoogste functiescore (96,4, gedeeld met de Husqvarna Automower 430V NERA)".
2. Beveiligingstabel: laatste rij "Navimow i105E (loopt uit) | Ja | Nee | Nee | Nee"; direct onder de tabel (vóór "Alle waarden …") de zin over de Connect Kit bij 305E en 310E NERA.
3. Wat kost GPS volgen?: Navimow i205 en i210 LiDAR Pro … (i206 einddatum, verlenging niet bevestigd); Mova 1600 1 jaar en de Mova LiDAX Ultra 1000 AWD 3 jaar (1600 en 2000 AWD alleen basisniveau).
4. "Interpolis en Centraal Beheer vragen op verzoek bewijs van eigendom …".
5. "Het Verbond van Verzekeraars heeft op de pagina's die we vonden geen standpunt …".
6. Braaksporen: "… bijgebouwen, bergingen, opslag elders, een garage op een ander adres, een kelder of een garagebox".
7. **"de AWD-modellen" kwam maar 1× voor** (in punt 3, daar vervangen). **Niet gewijzigd:** de FAQ "Welke robotmaaier heeft GPS?" zegt "de Mova LiDAX Ultra 1600 en AWD-modellen" (zonder "de" vóór AWD, dus niet de opgegeven tekst).
- Ter info: de i105E-rij zegt bij Alarm en GPS "Nee"; volgens Excel kan het wel met Access+ (99,99 euro); andere rijen schrijven dan "Nee, alleen met …".

### B. Egelpagina #490
2. Zoogdiervereniging, advies: "Voor de biodiversiteit is het volgens de Zoogdiervereniging het beste geen robotmaaier te gebruiken." toegevoegd.
3. Navimow-rij (dierenherkenning): "; de handleidingen noemen ook BioLife-zones (no-go) voor onder andere egels" toegevoegd.
1. **Niet gewijzigd (gemeld):** "In juni 2026 aangenomen" staat nergens (0×); het korte antwoord zegt "de Tweede Kamer nam in juni 2026 wel een motie aan". "Volgens het gegevensmagazijn van de Tweede Kamer is hij aangenomen" staat 1×, maar letterlijk vervangen geeft "… 9:00). ingediend op 16 juni 2026 en … aangenomen; …" (zin zonder onderwerp en hoofdletter). Voorstel klaar in het script (`--met-voorstellen`, niet gedraaid): "Hij is ingediend op 16 juni 2026 en volgens het gegevensmagazijn van de Tweede Kamer aangenomen;".

### C. Sjablonen #57, #61, #58, #59, #43
- `robotmaaier-diefstal`, `robotmaaier-verzekering`, `robotmaaier-egels-huisdieren`, `robotmaaier-nacht`, `robotmaaier-abonnement-4g`: geen link (slug als heel pad, `?page_id=` of `?p=`) in de inhoud of de openbare HTML (menu, footer) van de 30 gepubliceerde pagina's. **Naar de prullenbak** (status trash, terug te zetten in WordPress).

### D1. Modelgegevens (dataroute)
- **M022** minpunt → "In vier van de twintig gelezen reviews (vertaald, niet in de score) worden problemen door satelliet- of verbindingsverlies genoemd". Alleen dat veld veranderd (gecontroleerd), 71 modellen, live gelijk aan bedoeld; ook in `scripts/modellen_teksten.json`. In `modellen_analyse.json` stond de zin niet. Zichtbaar op /husqvarna-robotmaaier/.
- **M008 niet gewijzigd (gemeld):** de analyse is "… een opgegeven oppervlak tot 2.000 m²: het grootste in onze selectie." Letterlijk vervangen geeft "tot 2.000 m²: tot 2.000 m²". Voorstel (`--met-voorstellen`, niet gedraaid): ": het grootste in onze selectie" weghalen. Ter info: analyse en minpunt van M008 noemen app-rating 3,91; Excel nu 3,87.

### D2. RTK-pagina #470
- Husqvarna-bullet: "Bij de 308V, 312V, Aspire R6V, 305E en 310E: zonder wifi …" (kleine letter).

### D3. Tekst van pagina-robotmaaier-kopen-waar-op-letten.md tegen het Excel-bestand
- **Klopt:** helling (25% minimo 250/500 en sense 400/600; 84% X420 en WR342E; Mova AWD 80%); draadset 305 (Small 94,99 / Medium 154,99 / Large 239), Stihl Installatiekit 1 87 en 2 Plus 229, draad in de doos bij minimo en city; Mova 800/1200 module 249, Dreame 69/99,99, Eufy C15 99, Worx 149; Mova 1600 1 jaar, 1000 AWD 3 jaar, 430V/450V 10 jaar; beveiliging (Eufy geen pincode en alarm, Gardena geen alarm, Husqvarna alarm); geluid 55 (430V, sense) tot 68 (X420), Mova AWD 66; app-ratings Stihl 2,42, Worx 2,64, Mova 3,08, Dreame 3,87, Eufy 4,01, Husqvarna 4,39, Roborock 4,49, Navimow 4,51; uitlopend i105E, 410VE, minimo, city; messen (Navimow 1-2 maanden, 25 euro; Husqvarna 3-6 weken, Endurance 26,99, Classic 22,99; Gardena 4-7 weken, 21,79 per 9); 72 modellen ("meer dan zeventig"); reviews uit andere landen tellen niet (Leesmij), minimum 50.
- **Gemeld, niet aangepast:**
  1. "Modellen in ons overzicht van 250 tot 7.500 m²": Modellen heeft ook Cramer AiConic 8 en 12 (8.000 en 12.000 m², niet bevestigd, basis). Met score klopt 250-7.500.
  2. "Voor boven 3.000 m² zijn er de Husqvarna 430V en 450V NERA": ook Stihl iMOW 7 en 7 EVO (5.000 m², met draad, nieuw, basis) en Cramer AiConic 5/8/12 (niet bevestigd). Met score klopt het.
  3. Rij 4 "LiDAR en camera volgens de fabrikanten niet": de handleiding van de Eufy C15 (camera) vraagt wifi-dekking bij het gazon (zelfde melding als ronde 97).
  4. 4G Navimow "1 jaar (daarna 29,99)": geldt voor i205 en i210 LiDAR Pro; bij de i206 einddatum, prijs na het eerste jaar niet bevestigd; de i105E heeft geen 4G ingebouwd (Access+ 99,99 euro, 1 jaar data, daarna 29,90 per jaar) en staat niet bij de losse modules. "Mova AWD 3 jaar": alleen de 1000 AWD is uitgezocht. Ook niet bij de losse modules: Husqvarna Connect Kit 209 (308V, 312V, R6V, 305E, 310E) en 329 euro (305).
  5. FAQ abonnement "een gratis periode (1 tot 10 jaar)": de Eufy E15/E18 hebben alleen proefdata (eufy-FAQ: 7 dagen); de module van de C15 2 jaar.
  6. App "Gardena … 4,49": geldt voor sense en free (smart system); minimo, city en max werken met de Bluetooth-app, 4,37.
  7. Garantie "2 tot 3 jaar": Cramer AiConic 2 "3+2 jaar" (na registratie en onderhoud); Dreame A1 Pro: geen fabrieksgarantie in de handleiding (Dreame NL verkoopt +1 jaar); Ecovacs O1200 niet gevonden (uitverkocht).

### D4. Conceptpagina robotmaaier-kopen-waar-op-letten (#508, concept)
- Bestond niet (ook niet in de prullenbak; zie ronde 100): **nieuw concept**, geen bovenliggende pagina. Gebouwd met `scripts/ronde102_bouw.py` (van `ronde100_bouw.py`/`ronde97_bouw.py`), inhoud `scripts/ronde102/kopen-waar-op-letten.json`, gezet met `scripts/ronde102_pagina.py`.
- Opmaak als de kopersgidsen (patroon pagina-merk) met bovenschrift **"Kopersgids"**; kruimelpad en Yoast-kruimeltitel "Robotmaaier kopen"; eerlijkheidsblok, FAQ (5 vragen) en auteursblok als patroon. **Geen productkaarten**, geen winkelnamen of winkellinks.
- **Yoast-metabeschrijving uit de md** (live gecontroleerd).
- Tekstlinks (allemaal naar gepubliceerde pagina's): kosten (2×), kleine en grote tuin (3×), RTK (2×), zonder draad (2×), mesjes, Husqvarna of Gardena, Navimow, Stihl, Worx, Mova en Dreame, Eufy, beste, mailto. "Meer lezen": beste en zonder draad; de rest via het linkscript.
- **Bronnen per onderwerp** van de checklist (blad Bronnen; alleen fabrikant, handleiding, appwinkel; geen winkels, winkelclaims, "niet gevonden", "niet geopend", "tegenstrijdig" of Bol): oppervlak en helling 15, draad en installatie 23, 4G/GPS/modules 20, beveiliging 20, geluid 4, app-ratings 19, garantie en beschikbaarheid 22, messen 20; plus het scoremodel.

### D5. Links: klaargezet, niet gedraaid (`scripts/ronde102_links.py`)
- Hub #10 ("Meer lezen") en pagina 1 #11, direct na de egelregel: "Wat moet je weten voor je koopt? Zie **Robotmaaier kopen: waar let je op?**"
- Dezelfde zin als laatste regel onder "Meer lezen" op Navimow #264, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366, kleine tuin #16, grote tuin #15, Husqvarna of Gardena #461, RTK #470, diefstal #489 en egels #490.
- #508, "Meer lezen": de 15 pagina's uit de md-lijst die er nog niet staan (zonder grensdraad, kleine en grote tuin, RTK, Husqvarna of Gardena, kosten, mesjes, de zeven merkpagina's, Hoe we beoordelen), met de teksten van de andere pagina's.
- Weigert zolang #508 geen status publish heeft (getest). Met `--proef-concept`: alle ankers en elk blok "Meer lezen" precies één keer, geen meldingen.

### Controles
- Momentopname van alle 30 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen de bedoelde zinnen (#489, #490, #470, minpunt M022 op /husqvarna-robotmaaier/) en de datum "bijgewerkt op" (→ 7 november; home, auteurspagina).
- #489, #490, #470, #20 op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", geen invulveld, interne links HTTP 200; alleen de bestaande footerknop #cookie-instellingen als anker en de geblokkeerde productfoto's als fout. Kaarten diefstal 96,4 · 96,4 · 87,3 · 92,7 · 78,6.
- Concept #508 (weergegeven inhoud in de omhulling van de hub, `scripts/ronde97_controle.js`), 390 en 1440 px: geen horizontale scroll (de tabel schuift op 390 px binnen haar vak, 490 px in 349 px), geen "[", "]", "{", "}", geen invulveld, alle ankers bestaan, geen verzoek naar winkels. De enige "fout" is googletagmanager.com (vanuit deze omgeving niet bereikbaar). Alle 18 interne links HTTP 200. Alle tekst uit de md staat op de pagina (57 stukken; tabelkoppen in hoofdletters door de CSS).
- **Download:** `paginatekst-robotmaaier-kopen-waar-op-letten.md` (volledige weergegeven tekst, FAQ opengeklapt; niet in de repository; `scripts/paginatekst.js`).
- LiteSpeed geleegd via de dataroute (upload M022 en nogmaals na het concept; kopie `backups/modellen-voor-ronde102-leeg-20261107-092136.json`, modelgegevens daarna ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #470, #489 en #490 sluiten of herladen vóór opnieuw opslaan.

### Nog te doen
- [ ] Mandy: CDN legen; de kopen-pagina nalezen (ook de meldingen bij D3) en publiceren.
- [ ] Mandy: beslissen over B1 (motie) en M008 (zie voorstellen); en de FAQ GPS op #489 ("1600 en AWD-modellen").
- [ ] Claude: na Mandy's bericht `scripts/ronde102_links.py --schrijf`, daarna links en pagina's controleren en de cache legen.

## Ronde 103 (7 november 2026): kopen-pagina gepubliceerd, links gezet

Mandy: /robotmaaier-kopen-waar-op-letten/ (#508) is gepubliceerd (één revisie, 509, 10:28). **Gepubliceerde inhoud, titel en metabeschrijving precies gelijk aan `scripts/ronde102/kopen-waar-op-letten.json`** (auteursblok deze keer niet omgezet).

### Links (`scripts/ronde102_links.py`): proefdraai zonder meldingen, daarna `--schrijf`
- Kopie: `backups/ronde102-links-voor-20261107-093044.json` (niet in git). Alle 16 pagina's bleven gepubliceerd; inhoud zoals bedoeld.
- Toegevoegd: hub #10 (Meer lezen) en pagina 1 #11, na de egelregel, en als laatste regel onder "Meer lezen" op Navimow, Husqvarna, Gardena, Stihl, Worx, Mova/Dreame, Eufy, kleine tuin, grote tuin, Husqvarna of Gardena, RTK, diefstal en egels: "Wat moet je weten voor je koopt? Zie Robotmaaier kopen: waar let je op?"; #508 "Meer lezen": de 15 overige pagina's uit de md.

### Controles
- Momentopname van alle 31 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen de nieuwe regels, de datum "bijgewerkt op" (→ 7 november) en "Onlangs bijgewerkt" (home).
- De 16 pagina's op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle interne links HTTP 200; alleen de bestaande footerknop #cookie-instellingen als anker; als "fout" alleen googletagmanager.com en de in de test geblokkeerde productfoto's. Invulvelden alleen de tuinkeuzehulp (hub, pagina 1).
- LiteSpeed geleegd via de dataroute (door het linkscript; modelgegevens ongewijzigd, 71 modellen). **Mandy: CDN-cache legen**, daarna in Search Console indexering aanvragen voor https://robotmaaierkompas.nl/robotmaaier-kopen-waar-op-letten/.
- Lengte (woorden zonder bronnen): kopen 1.226; ter vergelijking diefstal 2.693, egels 2.412, RTK 2.954, kleine tuin 2.866, grote tuin 3.434, kosten 1.316, zonder grensdraad 871.

### Nog te doen
- [ ] Mandy: CDN legen; Search Console; editortabs van de 16 pagina's sluiten of herladen vóór opnieuw opslaan.
- [ ] Open uit ronde 102: B1 (motie), M008, FAQ GPS op #489, de meldingen bij D3; eventueel de kopen-pagina uitbreiden.

## Ronde 104 (7 november 2026): kopen-, egel- en diefstalpagina MET DE HAND gewijzigd, teksten M008 (zonder thema-zip)

**Let op: /robotmaaier-kopen-waar-op-letten/ (#508), /robotmaaier-egels/ (#490) en /robotmaaier-diefstal-verzekering/ (#489) zijn met de hand gewijzigd en mogen NIET opnieuw uit de md of met een bouwscript gebouwd worden** (#508 wijkt nu af van `scripts/ronde102/kopen-waar-op-letten.json`). Latere wijzigingen alleen via de API, met gerichte vervangingen en een kopie vooraf.

Uitgevoerd met `scripts/ronde104.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen, daarna `--schrijf`. Elke zoektekst precies 1×; pagina's bleven gepubliceerd; inhoud zoals bedoeld. Kopieën vooraf (niet in git): `backups/ronde88-r104-pagina{508,490,489}-voor-20261107-1556*.json`, `backups/modellen-voor-ronde104-20261107-155807.json`.

### A. Kopen-pagina #508
1-7. Rij 1 (met een score), rij 4 (geen satellietsignaal; Eufy C15 wifi voor de app), rij 5 (Navimow i205/i210 LiDAR Pro, i206 einddatum, Mova 1000 AWD; losse modules plus Navimow i105E Access+ en Husqvarna Connect Kit), rij 8 (Gardena sense/free 4,49, Bluetooth-app 4,37), rij 9 (garantie "meestal", Dreame), stap 1 (Stihl iMOW 7/7 EVO, Cramer AiConic 5/8/12), FAQ abonnement (Eufy proefdata 7 dagen): zoals opgegeven.
8. Vóór "Waar je minder op moet vertrouwen": "Drie voorbeelden" (lijst van drie, links naar kleine tuin, zonder draad, grote tuin) en "Waar koop je een robotmaaier?" (alinea). Cijfers gecontroleerd tegen Modellen/Scores: ViAX 500 LiDAR 500 m² 75,9; Ultra 1200 80,5 en 1600 87,3, beide 45%; Mova AWD 80%; 430V 4.800 m² 96,4; iMOW 7 5.000 m². Verkoop: Husqvarna 430V "InStoreOnly" (via dealer), Stihl "verkoop via dealers (geen eigen webshopvoorraad)", Cramer via dealers (Bronnen).
- Ter info: de eufy-FAQ noemt 7 dagen proefdata; de handleiding zegt "binnen een maand opwaarderen".

### B. Egelpagina #490
1. Korte antwoord: "…(stand april 2026); een motie van de Tweede Kamer, ingediend op 16 juni 2026 en volgens het gegevensmagazijn aangenomen, vraagt om overleg met de provincies." ("wel" valt weg met de oude bijzin.)
2. Motie-Kostić: "… (tussen 18:00 en 9:00). Hij is ingediend op 16 juni 2026 en volgens het gegevensmagazijn van de Tweede Kamer aangenomen; het is een verzoek en geen regel." Geen verdere aanpassing nodig: de zin heeft met "Hij is" een onderwerp en een hoofdletter.

### C. Diefstalpagina #489
- FAQ GPS: "de Mova LiDAX Ultra 1600 en 1000 AWD".

### D. Modelgegevens M008 (dataroute)
- Analyse: ": het grootste in onze selectie" weg ("… tot 2.000 m². Hij rijdt …") en "staat op 3,87 in Google Play"; minpunt "App-rating 3,87 (…)". 3,87 is de Google Play-waarde van de verversing van 1-11 (Bronnen). Alleen analyse en minpunten van M008 veranderd (gecontroleerd), 71 modellen, live gelijk aan bedoeld; ook in `modellen_teksten.json` en `modellen_analyse.json`.
- **Kaart bijgewerkt op:** /beste-robotmaaier/, /robotmaaier-zonder-draad/, /robotmaaier-grote-tuin/, /mova-dreame-robotmaaier/ (op /robotmaaier-test-vergelijking/ alleen de scorecel, geen kaarttekst).
- **Gemeld, niet gewijzigd (paginatekst, niet gevraagd):** hub #10, "Waarom deze" Dreame A1 Pro: "het grootste opgegeven oppervlak (2.000 m²) … de app staat op 3,91 in Google Play." Komt op geen andere pagina voor.

### Controles
- Momentopname van alle 31 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen de bedoelde zinnen, de kaarttekst M008 op de vier pagina's, de datum "bijgewerkt op" en "Onlangs bijgewerkt".
- #508, #490, #489 en de vier pagina's met de M008-kaart plus /robotmaaier-test-vergelijking/ op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle interne links HTTP 200; alleen #cookie-instellingen als anker; als "fout" alleen googletagmanager.com en de geblokkeerde productfoto's. Invulvelden alleen de bestaande tuinkeuzehulp (hub, pagina 1) en de filters van de vergelijkingstabel.
- LiteSpeed geleegd via de dataroute (upload M008, na de paginawijzigingen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #508, #490, #489 sluiten of herladen vóór opnieuw opslaan.

### Nog te doen
- [ ] Mandy: CDN legen.
- [ ] Mandy: beslissen over de Dreame-zin op de hub (3,91, "grootste opgegeven oppervlak").

## Ronde 105 (7 november 2026): hub en kopen-pagina MET DE HAND gewijzigd (zonder thema-zip)

**Let op: /beste-robotmaaier/ (#10) en /robotmaaier-kopen-waar-op-letten/ (#508) zijn met de hand gewijzigd en mogen NIET opnieuw uit een md of bouwscript gebouwd worden.** Uitgevoerd met `scripts/ronde105.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen, daarna `--schrijf`; elke zoektekst precies 1×; status publish gebleven, inhoud zoals bedoeld. Kopieën vooraf (niet in git): `backups/ronde88-r105-pagina{10,508}-voor-20261107-1625*.json`.

1. **Zoekopdracht** op alle 31 gepubliceerde pagina's (inhoud zonder de productkaarten) naar "het grootste opgegeven oppervlak" en "3,91": alleen gevonden op de **hub #10**, "Waarom deze" bij de Dreame A1 Pro (beide in dezelfde alinea, elk 1×). Vervangen: "een opgegeven oppervlak tot 2.000 m²" en "de app staat op 3,87 in Google Play". Op geen andere pagina gevonden.
2. **Kopen-pagina #508**, FAQ "Heeft een robotmaaier een abonnement nodig?": "… alleen proefdata van 7 dagen volgens de FAQ van Eufy".

### Controles
- Momentopname van alle 31 openbare adressen vóór en na: **kaarten, scores, volgorde en winkel-links overal gelijk**; tekstverschillen alleen de twee bedoelde zinnen en "Onlangs bijgewerkt" (home).
- #10 en #508 op 390 en 1440 px (`scripts/ronde87_controle.js`): HTTP 200, geen horizontale scroll, geen "[", "]", "{", "}", alle interne links HTTP 200; alleen #cookie-instellingen als anker; als "fout" alleen googletagmanager.com en de geblokkeerde productfoto's; invulvelden alleen de tuinkeuzehulp op de hub.
- LiteSpeed geleegd via de dataroute (modelgegevens ongewijzigd, 71 modellen). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en editortabs van #10 en #508 sluiten of herladen vóór opnieuw opslaan.

## Ronde 106 (16 november 2026): conceptpagina robotmaaier-helling, linkscript klaargezet; Stihl-intro NIET gewijzigd (zonder thema-zip)

Aangeleverd: `pagina-robotmaaier-helling.md`. **Het Excel-bestand is deze ronde niet aangeleverd** (op Google Drive staat alleen een versie van 5 oktober). Gecontroleerd tegen de **live modelgegevens** (`rmk/v1/modellen`, 71 modellen, met de wijzigingen t/m ronde 104) met de functiescore volgens `inc/score.php`. **Niets gepubliceerd.**

### 1. Conceptpagina robotmaaier-helling (#531, concept)
- Nieuw concept, geen bovenliggende pagina. Gebouwd met `scripts/ronde106_bouw.py` (van `ronde97_bouw.py`/`ronde102_bouw.py`), inhoud `scripts/ronde106/helling.json`, gezet met `scripts/ronde106_pagina.py`.
- Opmaak als de grote-tuinpagina: pagina-merk, bovenschrift "Kopersgids", kruimelpad en Yoast-kruimeltitel "Robotmaaier helling", eerlijkheidsblok, FAQ (5), auteursblok. Yoast-metabeschrijving uit de md.
- **Kaarten M015, M060, M069, M058, M057, M002 in die volgorde** (instructie en kop `modellen:`). In de hoofdtekst van de md stond de Mova (M060) vóór de i210 (M015); het i210-blok (kop, kaart, "Waarom deze") is naar voren gehaald. Thema vult kaarten en prijsblok; geen winkelnamen of winkellinks in de inhoud.
- Tekstlinks: Hoe we beoordelen, Stihl-pagina, RTK, mailto. "Meer lezen": beste, zonder draad, kleine en grote tuin, kosten, kopen, de zeven merkpagina's. Alle interne links HTTP 200.
- **Bronnen uit de live modelgegevens** (helling, oppervlak, geluid, vierwielaandrijving; filterregels als ronde 97) voor de 6 kaarten en 13 tabelmodellen, niet uit het blad Bronnen. Met het Excel-bestand opnieuw te bouwen zolang de pagina concept is.
- Controle (`scripts/ronde97_controle.js`, 390 en 1440 px): geen horizontale scroll, geen "[", "]", "{", "}", geen invulvelden, ankers in orde, geen winkelverzoeken; enige "fout" googletagmanager.com. Kaarten 96,4 · 87,3 · 96,4 · 79,5 · 84,1 · 92,7.

### 2. Controle van de md (gemeld, niet aangepast)
- **Klopt:** alle hellingen, oppervlakken, geluid en functiescores in de twee tabellen; 40%-groep (308V/312V/R6V 84,5; ViAX 250/500); lager dan 40% (Eufy 32,5; WR303E/WR365E, 310E, 410VE, Sileno free 30; sense 25); Stihl EVO 45, zonder EVO 40; Cramer RM1000-RM2700 35; Mova AWD vierwielaandrijving; graden (afgerond) en de meetmethode.
1. "Waarom deze" Ecovacs: "de grootste draadloze maaier met een score" klopt niet: 430V (4.800 m², 96,4) en 450V (7.500 m², 94,5) zijn groter.
2. "Waarom deze" i210: "de hoogste functiescore (96,4)" is gedeeld met de 430V (zie ronde 102).
3. Keuzetabel "45 tot 55%": 430V, 450V en GOAT halen 50%, niet 55%; tot 55% alleen i210 (en i220, zonder score).
4. Niet te controleren zonder Excel: virtuele grens 25% bij 430V/450V; Navimow 55% "voor werkgebied en grens"; Stihl Upgrade Kit (50% voor 3/4 EVO, 55% voor 5/6/7 EVO). Ook de Stihl-pagina noemt de Upgrade Kit niet.
5. Ter info: Sileno minimo (25%) loopt uit; de Husqvarna 305 (draad, 40%) staat niet in "Met draad".

### 3. Stihl-pagina #22: intro NIET vervangen
Voorwaarde was dat de pagina alternatieven en hellingen behandelt. De pagina heeft geen deel met draadloze alternatieven met score en prijs (alleen een link naar /robotmaaier-zonder-draad/) en noemt de Upgrade Kit en 55% nergens (alleen 40/45%). De nieuwe intro belooft beide ("Hieronder zie je … welke draadloze maaiers daar het dichtst bij komen"). Niets gewijzigd.

### 4. Links: klaargezet, niet gedraaid (`scripts/ronde106_links.py`)
- "Meer lezen", laatste regel, op Stihl #22, Husqvarna #20, Mova/Dreame #351, Navimow #264, grote tuin #15, kleine tuin #16; op pagina 1 #11 als alinea na de kopenregel: "Is je tuin steil? Zie Robotmaaier voor hellingen: welke kan hoe steil?"
- Weigert zolang #531 geen status publish heeft (getest). `--proef-concept` (alleen lezen): alle ankers precies één keer, geen meldingen.

### Nog te doen
- [ ] Mandy: beslissen over de meldingen bij 2 (en eventueel het Excel-bestand aanleveren voor de bronnen en punt 4); de Stihl-intro aanvullen of de pagina eerst uitbreiden.
- [ ] Mandy: de hellingpagina nalezen en publiceren; daarna Claude: `scripts/ronde106_links.py --schrijf`, controleren, cache legen.

### 5. Tweede bouw (16 november, na Mandy's bericht): md versie 2 en Excel-bestand
Aangeleverd: `pagina-robotmaaier-helling_1.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd.**
- #531 was nog concept en precies gelijk aan de eerste bouw (geen handwerk); kopie vooraf `backups/ronde106-pagina531-voor-20261116-133032.json` (niet in git). Opnieuw gebouwd met `scripts/ronde106_bouw.py <md> <xlsx> <modellen.json>` en gezet met `scripts/ronde106_pagina.py --schrijf`: status draft, kaarten, meta en inhoud zoals bedoeld.
- Wijzigingen in de md: kaartvolgorde **M060, M015, M069, M058, M057, M002** (kop, instructie en tekst nu gelijk; het script stopt bij verschil, het naar voren halen is eruit); keuzetabel "Tot 25%" (sense 400 en 600), nieuwe rijen "45 tot 50%" en "50 tot 55%"; Husqvarna 305 bij "Met draad"; "Waarom deze" i210 (gelijk aan de 430V) en Ecovacs (LiDAR en AI-camera).
- **Bronnen nu uit het blad Bronnen** (velden helling, oppervlak, geluid, aandrijving, navigatie, verbinding/4G, kernvelden; filterregels als ronde 97/102) voor de 6 kaarten en 17 tabelmodellen, nu ook Stihl iMOW 4, 5, 6 en 7 EVO (Upgrade Kit). Geen winkels.
- **Controle tegen Modellen en Scores: geen afwijkingen.** Alle hellingen, oppervlakken, geluid (LWA) en functiescores in de tabellen kloppen; 40%-groep, lager dan 40%, keuzetabel, Husqvarna 305 (40%), Cramer RM1000-RM2700 (35%) ook. Nu wel bevestigd (opmerkingen blad Modellen): 430V en 450V 50% werkgebied en 25% virtuele grens; i210 en i220 55% werkgebied en grens, drie wielen; i206 aandrijving tegenstrijdig; Mova AWD vier naafmotoren; Upgrade Kit 50% (3 en 4 EVO) en 55% (5, 6 en 7 EVO); Q110 referentiestation meegeleverd; GOAT LiDAR en AI-camera; 4G ingebouwd bij i210 (blad Overzicht).
- Ter info: niet in de tabel met score staan de Navimow i210 LiDAR (zonder Pro, 45%, 92,7) en Ecovacs GOAT O1200 (45%, 75,9); beide uitverkocht. Stihl iMOW 3 EVO geluid: Excel 58, live 56 (niet op deze pagina).
- Controle (390 en 1440 px): als de eerste bouw; kaarten 87,3 · 96,4 · 96,4 · 79,5 · 84,1 · 92,7.
- `scripts/ronde106_links.py` ongewijzigd en niet gedraaid.

### 6. Grote-tuinpagina #15 (gepubliceerd, niet gewijzigd)
De zin "grootste draadloze maaier met een score" staat er **niet** (0×). Wel, in de inhoud: "De Ecovacs GOAT A3000 LiDAR Pro (79,5) is een van de grootste draadloze maaiers met een score in onze selectie (3.000 m²)." (onder "Robotmaaier voor 3.000 m²") en "Waarom deze: een van de grootste draadloze maaiers met een score in onze selectie (3.000 m²)."; in de kaarttekst M058 (modelgegevens, ook op de hellingpagina en andere pagina's met deze kaart): "… is een van de grootste draadloze maaiers met een score in onze selectie (3.000 m²), met een helling tot 50% volgens Ecovacs." Ter info: met score zijn 450V (7.500 m²) en 430V (4.800 m²) groter; de FAQ op #15 zegt dat ook.

## Ronde 106 vervolg en ronde 107 (23 november 2026): links naar de hellingpagina, Stihl-intro (zonder thema-zip)

Mandy: /robotmaaier-helling/ (#531) is gepubliceerd, CDN geleegd en indexering aangevraagd.

### 0. Eerder op 23 november: links MET DE HAND gezet, buiten de scripts om
Vóór deze ronde zijn met een los script (niet in de repo) op tien gepubliceerde pagina's tekstlinks naar /robotmaaier-helling/ gezet, elk een gerichte vervanging (zoektekst 1×):
- **Nog live:** RTK #470 ("bij steile tuinen" → link), kopen #508 ("kijk naar de steilste stukken (zie robotmaaier voor hellingen)"), hub #10 ("hangt af van je tuin: hellingen" → link), zonder grensdraad #17 (FAQ helling, zin erbij), Worx #24 (FAQ steile hellingen, zin erbij), vergelijking #12 (uitleg "Helling:", "(zie robotmaaier voor hellingen)"). Alleen een zin of link toegevoegd, geen bestaande tekst of cijfers gewijzigd. #10 en #508 blijven "met de hand gewijzigd".
- **Teruggedraaid** (botsten met `ronde106_links.py`, dat weigert als er al een link staat): Stihl #22, grote tuin #15, kleine tuin #16, pagina 1 #11. Per pagina eerst gecontroleerd dat de inhoud nog precies gelijk was aan de handversie (niemand anders had gewijzigd), daarna exact de vorige inhoud teruggezet. Kopie: `backups/terug-handlinks-voor-20261123-121433.json` (niet in git).

### 1. `scripts/ronde106_links.py --schrijf`
- Proefdraai zonder meldingen, daarna `--schrijf`. Kopie: `backups/ronde106-links-voor-20261123-121459.json` (niet in git). Alle 7 pagina's status publish gebleven, inhoud zoals bedoeld; LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- **Controle** (opgeslagen inhoud én live pagina met cache-omzeiling): de zin "Is je tuin steil? Zie Robotmaaier voor hellingen: welke kan hoe steil?" staat **precies 1×** op Stihl #22, Husqvarna #20, Mova/Dreame #351, Navimow #264, grote tuin #15, kleine tuin #16 en pagina 1 #11; op elk van die pagina's verder geen andere link naar de hellingpagina (Stihl: zie 2).

### 2. Ronde 107: Stihl #22, tekst van "Het korte antwoord." vervangen (`scripts/ronde107.py`)
- De tekst stond niet in een eigen alinea maar in dezelfde `<p>` direct na `<strong>Het korte antwoord.</strong>`. Die opening is gebleven; alleen de tekst daarna tot `</p>` is vervangen (precies 1×, exacte oude tekst in het script).
- **Oude tekst:** "Nee: Stihl verkoopt in Nederland negen iMOW-robotmaaiers en ze werken allemaal met begrenzingsdraad. Een draadloze Stihl hebben we niet gevonden. Wil je geen draad aanleggen, kijk dan naar robotmaaier zonder draad. Kies je toch een Stihl, dan bepaalt je gazon het model: de iMOW 3 is er voor 500 m², de 4 voor 1.000 m², de 5 voor 1.500 m², de 6 EVO voor 3.000 m² en de 7 voor 5.000 m². De EVO-varianten halen 45% helling in plaats van 40%. Let op: de installatiekit met draad zit niet in de doos en kost 87 of 229 euro."
- **Nieuwe tekst:** "Nee: alle negen iMOW-robotmaaiers die Stihl in Nederland verkoopt werken met begrenzingsdraad. Wil je geen draad, kijk dan bij onze robotmaaiers zonder draad [→ /robotmaaier-zonder-draad/]. Heb je een helling? De iMOW EVO-modellen halen 45% en volgens Stihl met een Upgrade Kit 50 of 55%; zie robotmaaier voor hellingen [→ /robotmaaier-helling/] voor de vergelijking."
- Wat uit de intro verdween (oppervlak per model, installatiekit 87/229 euro) staat elders op de pagina nog (tabel, "Met draad: wat dat kost", FAQ).
- **Negen:** live modelgegevens hebben precies 9 Stihl-modellen (M026-M034: iMOW 3, 3 EVO, 4, 4 EVO, 5, 5 EVO, 6 EVO, 7, 7 EVO), alle met begrenzingsdraad "ja". Klopt.
- **Upgrade Kit:** staat niet in de live modelgegevens en het Excel-bestand is deze ronde niet aanwezig. Bevestigd in ronde 106 §5 (opmerkingen blad Modellen, 16 november): 50% voor 3 en 4 EVO, 55% voor 5, 6 en 7 EVO; de intro zegt "50 of 55%", dat past. Niet opnieuw tegen het Excel-bestand gecontroleerd.
- Vergelijking met de kopie vooraf: alleen deze ene regel gewijzigd. Status publish gebleven. Live: beide links HTTP 200; Stihl heeft nu 2 links naar de hellingpagina (intro + "Meer lezen"), de zin "Is je tuin steil?" 1×. Kopie: `backups/ronde107-pagina22-voor-20261123-121645.json` (niet in git). LiteSpeed geleegd via de dataroute.

### Nog te doen
- [ ] Mandy: CDN-cache legen (hPanel > Prestaties > CDN).
- [ ] Mandy: indexering aanvragen voor /stihl-robotmaaier/ (Search Console).
- [ ] Mandy: editortabs van de gewijzigde pagina's (#10, #11, #12, #15, #16, #17, #20, #22, #24, #264, #351, #470, #508) sluiten of herladen vóór opnieuw opslaan.

## Ronde 109 (24 november 2026): conceptpagina robotmaaier-gps, linkscript klaargezet (zonder thema-zip)

Aangeleverd: `pagina-robotmaaier-gps.md`. **Het Excel-bestand is deze ronde niet aangeleverd** (op Google Drive staat alleen de versie van 5 oktober). Gecontroleerd tegen de **live modelgegevens** (`rmk/v1/modellen`, 71 modellen) met de functiescore volgens `inc/score.php`, plus de bronnenlijsten van de RTK-pagina #470 en Husqvarna-pagina #20 (gebouwd uit het blad Bronnen) en eerdere Excel-controles in dit logboek. husqvarna.com is vanuit deze omgeving niet bereikbaar. **Niets gepubliceerd.**

### 1. Conceptpagina robotmaaier-gps (#559, concept)
- Nieuw concept, geen bovenliggende pagina. Gebouwd met `scripts/ronde109_bouw.py` (van `ronde106_bouw.py`), inhoud `scripts/ronde109/gps.json`, gezet met `scripts/ronde109_pagina.py --schrijf`.
- Opmaak als de RTK-pagina: pagina-merk, bovenschrift "Uitleg", kruimelpad en Yoast-kruimeltitel "Robotmaaier met GPS", eerlijkheidsblok, FAQ (6), auteursblok. Yoast-metabeschrijving uit de md.
- **Kaarten M015, M069, M059, M071, M047, M056 in die volgorde** (instructie, kop `modellen:` en tekst gelijk; het script stopt bij verschil). Thema vult kaarten en prijsblok; geen winkelnamen of winkellinks in de inhoud (het script controleert dat).
- Tekstlinks: RTK-pagina (2×), diefstalpagina (4×, waaronder "zie de diefstalpagina" bij Wat we nog niet weten), mailto. "Meer lezen": beste, zonder draad, zonder grensdraad, kleine en grote tuin, helling, kopen, de zeven merkpagina's. Hoe we beoordelen via het eerlijkheidsblok. Alle 19 interne links HTTP 200.
- **Bronnen** (6 kaarten + 24 modellen uit de tabellen): uit de live modelgegevens (navigatie, draad, GPS-tracking, oppervlak, geluid, verbinding/4G, modulekosten), aangevuld met `--extra` uit de bronnenlijsten van #470 en #20 (alleen nieuwe adressen met velden navigatie/GPS/verbinding/module/Connect Kit/referentiestation; zo komen de Connect Kit-pagina's bij 305E, 310E, 308V, 312V en R6V mee). Filterregels als ronde 97/106. Met het Excel-bestand opnieuw te bouwen zolang de pagina concept is: `python3 scripts/ronde109_bouw.py <md> <modellen.json> <xlsx>` en `scripts/ronde109_pagina.py --schrijf`.
- Controle (`scripts/ronde97_controle.js`, 390 en 1440 px): geen horizontale scroll (tabellen schuiven op 390 px binnen hun vak), geen "[", "]", "{", "}", geen invulvelden, ankers in orde; als "fout" alleen googletagmanager.com en één geblokkeerde productfoto van het thema (media.s-bol.com). Alle tekst uit de md staat op de pagina. Kaarten 96,4 · 96,4 · 87,3 · 78,6 · 72,3 · 84,1.

### 2. Husqvarna 305E en 310E NERA: Connect Kit ja of nee
- **De Connect Kit past wel.** Bij M020 en M022 staat in het blad Bronnen (17-10, op #470 en #20) "Extra kosten: Connect Kit (mobiel) + dealerinstallatie" met de accessoirepagina van Husqvarna gefilterd op deze modellen (`automower-connect-kit/?fits-to=970819612` en `?fits-to=970819712`); 209 euro (ronde 88 en 93; ook live minpunt M022 "Connect Kit (209 euro, alleen via een dealer)").
- **GPS-tracking: nee, standaard niet.** Modellen GPS-tracking 0 (gecontroleerd, handleiding 305E/310E 2866-001). Het blad Bronnen koppelt de kit bij deze twee niet aan GPS-tracking, alleen aan de mobiele verbinding (RTK zonder wifi). Of de kit tracking toevoegt is niet vastgesteld; de diefstalpagina zegt dat ook zo.
- Dus: de tabelregel "Niet standaard" klopt, de diefstalpagina "Nee" + de zin eronder ook. **Niet juist:** "Wat we nog niet weten: Of de Husqvarna Connect Kit ook op de 305E en 310E NERA past": hij past; open is of hij GPS-tracking toevoegt.
- **Ongelijke behandeling:** bij de 308V, 312V en Aspire R6V is het bewijs hetzelfde (GPS-tracking 0, kit alleen als "Extra kosten: Connect Kit (mobiel)", zelfde `fits-to=970819612` als de 305E). Alleen bij de 305 (andere kit, 329 euro) staat de kit onder "GPS-tracking, geofence-melding". Toch zeggen de tabel ("Alleen met een Connect Kit (209 euro)"), de FAQ "Kan ik GPS-tracking later toevoegen?" (308V) en de diefstal- en Husqvarna-pagina dat de V-modellen met de kit tracking krijgen. Of de 305E/310E krijgen dezelfde formulering, of de V-modellen dezelfde voorzichtigheid. Niet te beslissen zonder Excel of husqvarna.com.

### 3. Overige controle van de md (gemeld, niet aangepast)
- **Klopt:** alle groepen in het korte antwoord en de FAQ (ingebouwde tracking en satellietnavigatie per model); navigatie en tracking in alle 14 tabelrijen (Modellen); functiescores 96,4 (i210 LiDAR Pro), 96,4 (430V), 78,6 (sense 400), 72,3 (WR365E); 4.800 m², 1.600 m² en 57 dB(A); Q105 0 reviews; Mova Link 249, Dreame 69 of 99,99 (live); iMOW 3 EVO eSIM (handleiding, pluspunt M027) met draad, overige iMOW en Cramer RM met draad; Gardena free gateway, sense gratis sim; Worx cloud-RTK; Roborock referentiestation in de doos; netwerk-RTK Navimow.
- Niet opnieuw tegen het nieuwste Excel-bestand te controleren (niet in de live gegevens): Find My Landroid 149, Eufy-module 99, Connect Kit 209, referentiestation 309 (eerder in orde bevonden, ronde 88/93/97/100).
1. "reviews bij de Husqvarna 310E NERA … noemden dat de maaier stopt als hij het satellietsignaal kwijtraakt": Excel (ronde 97 §7) zegt "satelliet-/verbindingsverlies of slechte GPS-dekking onder bomen in 4 teksten"; "stopt" staat er niet. De RTK-pagina zegt "problemen door satelliet- of verbindingsverlies".
2. Navimow "anders gebruik je de antenne uit de doos": geldt voor i205, i206 en X420; de LiDAR Pro-modellen hebben geen antenne nodig (RTK-pagina).
3. Husqvarna "De 430V en 450V NERA hebben 4G ingebouwd": ook de uitlopende 410VE NERA (staat wel in tabel en FAQ). De zin over Connect Kit/referentiestation zonder wifi geldt voor 305E, 310E, 308V, 312V en R6V.
4. Niet in de tabel, wel met score en relevant voor GPS: Navimow i105E (RTK met camera, 75,9; tracking alleen met Access+ 99,99 euro), Mova ViAX 250 en 500 (Link-module), Husqvarna 305 (draad; Connect Kit 329 euro geeft GPS). Zonder GPS-gegevens (basisniveau): X420, i220 LiDAR Pro, Mova 1600/2000 AWD (4G ingebouwd volgens opmerking Excel, ronde 100), Worx WR312E/WR342E, Cramer AiConic.

### 4. Links: klaargezet, niet gedraaid (`scripts/ronde109_links.py`)
- "Meer lezen", laatste regel, op RTK #470, diefstal #489, Husqvarna #20, Navimow #264, Gardena #21, Worx #24, Mova/Dreame #351: "Wil je weten welke maaier GPS heeft? Zie Robotmaaier met GPS: welke modellen hebben het echt?"
- Pagina 1 #11 heeft **geen** blok "Meer lezen": daar dezelfde zin als alinea direct na de hellingregel (onder "De modellen een voor een", tussen de andere leesverwijzingen), zoals ronde 106.
- Weigert zolang #559 geen status publish heeft. Ankers los (alleen lezen) gecontroleerd: elk blok "Meer lezen" 1×, hellingregel op #11 1×, nergens al een link naar /robotmaaier-gps/. Het script zelf is niet gedraaid.

### Nog te doen
- [ ] Mandy: beslissen over §2 (formulering 305E/310E tegenover 308V/312V/R6V en "Wat we nog niet weten") en de meldingen in §3; eventueel het nieuwste Excel-bestand aanleveren voor de bronnen.
- [ ] Mandy: de GPS-pagina nalezen en publiceren; daarna Claude: `scripts/ronde109_links.py` (proef), `--schrijf`, controleren, cache legen.

### 5. Tweede bouw (24 november, na Mandy's bericht): md versie 2 en Excel-bestand
Aangeleverd: `pagina-robotmaaier-gps_1.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd.**
- #559 was nog concept en precies gelijk aan de eerste bouw (geen handwerk); kopie vooraf `backups/ronde109-pagina559-voor-20261124-135242.json` (niet in git). Opnieuw gebouwd met `scripts/ronde109_bouw.py <md> <modellen.json> <xlsx>` en gezet met `scripts/ronde109_pagina.py --schrijf`: status draft, kaarten, meta en inhoud zoals bedoeld.
- Script: tabelmodellen + Mova ViAX 250/500 (M063, M064), Navimow i105E (M001) en Husqvarna 305 (M021); linkplek "zie de diefstalpagina" vervallen (staat niet meer in de md). **Bronnen nu uit het blad Bronnen** (34 modellen), filterregels als ronde 97/106; geen `--extra` meer.
- Controle (390 en 1440 px) als de eerste bouw: geen horizontale scroll, geen "[", "]", "{", "}", geen invulvelden, ankers in orde; alleen googletagmanager.com en één productfoto van het thema als "fout". Alle tekst uit md versie 2 staat op de pagina. Kaarten 96,4 · 96,4 · 87,3 · 78,6 · 72,3 · 84,1.

**Controle tegen Modellen, Scores en Bronnen**
- **Klopt:** navigatie en GPS-tracking in alle 16 tabelrijen (Modellen); functiescores 96,4 · 96,4 · 78,6 · 72,3 en Q105 0 reviews (Scores); 4.800 m², 1.600 m², 57 dB(A); korte antwoord en FAQ "ingebouwd". Modules en prijzen (Bronnen/Overzicht): Connect Kit 209 euro, art. 541 07 58-01, past op Aspire R6V, 308V, 312V, 305E en 310E NERA (één artikel), dealerinstallatie; "4G alleen met Automower Connect Kit" (Modellen 308V/312V/R6V), bij 305E/310E "Connect Kit (mobiel)", geen 4G zonder kit; GPS-tracking bij alle vijf 0. Referentiestation 309. Husqvarna 305: Connect Kit 329 euro. Find My Landroid 149; Mova Link-module 249 (800/1200), ViAX alleen met Link-module (geen prijs); i105E Access+ 99,99 (nodig voor alarm, GPS, geofence); Dreame 69 of 99,99; Eufy C15 99 (Anywhere Connect); Roborock en Ecovacs losse 4G-module; Eufy E15/E18 4G met betaalde data na proefdata; sense gratis sim; 430V/450V 10 jaar gratis onder voorwaarden (KA-01298: "mits Automower Connect de mobielenetwerktechnologie … gedurende de volledige periode ondersteunt en mits een provider … in het gebied is"); iMOW 3 EVO eSIM volgens de handleiding; 310E-reviews: 4 van 20 gelezen, "satelliet-/verbindingsverlies of slechte GPS-dekking onder bomen" (blad Reviews), nu goed verwoord.
- **Gemeld, niet aangepast:**
  1. Husqvarna 305: "met de Connect Kit van 329 euro volgens de handleiding GPS-positie en alarm in de app". Bronnen (M021, GPS-tracking): GPS-positie en alarm in de app staan op de **Connect Kit-pagina**; de handleiding (4.1) noemt GeoFence op de kaart en (4.2.9.2) "levenslange service van Automower Connect" bij 2G/3G/4G. "Volgens de handleiding" past dus niet precies bij GPS-positie en alarm.
  2. Bij de 305E/310E staat "4G" niet letterlijk in Bronnen (wel "Connect Kit (mobiel)", hetzelfde artikel als bij de V-modellen, waar Modellen "4G alleen met Automower Connect Kit" zegt). Inhoudelijk in orde; ter info.
  3. Ter info: Stihl iMOW 3 EVO mobiele verbinding: Overzicht noemt het tegenstrijdig (handleiding eSIM, vergelijkingstabel Stihl NL "nee"); de md volgt de handleiding. Gardena free 1500, blad Bronnen kernvelden "vision … 58" tegen Modellen "RTK … 57" (niet op deze pagina; de pagina volgt Modellen). Eufy C15 Solo: Overzicht noemt bij de module alleen de geofence-melding, bij de C15 met garage ook GPS-volgen.

**"Stopt" bij signaalverlies (310E NERA), alleen gemeld, niets aangepast**
- **RTK-pagina #470** (gepubliceerd, gewijzigd 23-11 13:12): opgeslagen inhoud 0× "stopt"; live pagina (cache omzeild) wel 7× "stopt", maar alleen over het mes bij optillen in kaartteksten (i210 LiDAR Pro, Q105, Eufy C15), niet over de 310E. Daar staat: "In de reviews op de site van Husqvarna (vertaald uit andere landen, dus niet in onze score) noemen vier van de twintig gelezen reviews bij de 310E NERA problemen door satelliet- of verbindingsverlies." en in de FAQ "zoals de reviews bij de Husqvarna 310E NERA laten zien".
- **Grote-tuinpagina #15** (gepubliceerd, gewijzigd 23-11 13:15): **de zin staat er nog, 1× in de opgeslagen inhoud en live**, in de alinea "Wifi of satelliet": "Wifi of satelliet: de Husqvarna 310E NERA en de Gardena Free 1500 hebben wifi of een gateway op je router nodig; bij de Husqvarna 310E NERA werd in reviews (vertaald, niet in onze score) genoemd dat de maaier stopt als het satellietsignaal wegvalt."
- Alle 32 gepubliceerde pagina's doorzocht (opgeslagen inhoud): alleen #15. Minpunt M022 in de modelgegevens is al goed ("worden problemen door satelliet- of verbindingsverlies genoemd").

### Nog te doen
- [ ] Mandy: beslissen over melding 1 (305, "volgens de handleiding") en de zin op #15.
- [ ] Mandy: de GPS-pagina nalezen en publiceren; daarna Claude: `scripts/ronde109_links.py` (proef), `--schrijf`, controleren, cache legen.

## Ronde 110 (24 november 2026): GPS-concept en grote-tuinpagina MET DE HAND gewijzigd (zonder thema-zip)

**Let op: /robotmaaier-gps/ (#559, concept) en /robotmaaier-grote-tuin/ (#15) zijn met de hand gewijzigd.** #559 wijkt nu af van `scripts/ronde109/gps.json`: opnieuw bouwen uit `pagina-robotmaaier-gps_1.md` draait de twee zinnen hieronder terug, tenzij de md eerst wordt aangepast. #15 niet opnieuw bouwen. Uitgevoerd met `scripts/ronde110.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen, daarna `--schrijf`; elke zoektekst precies 1×. Kopieën vooraf (niet in git): `backups/ronde88-r110-pagina559-voor-20261124-135817.json`, `backups/ronde88-r110-pagina15-voor-20261124-135819.json`. **Niets gepubliceerd.**

- **Vooraf:** #15 had status publish en dezelfde wijzigingsdatum als bij de controle in ronde 109 (2026-11-23T13:15:12): niet aangepast. #559 had status concept. Het script stopt als een van beide anders is.
1. **#559 (blijft concept):**
   - "komen met de Connect Kit van 329 euro volgens de handleiding GPS-positie en alarm in de app erbij" → "komen met de Connect Kit van 329 euro volgens de Connect Kit-pagina van Husqvarna GPS-positie en alarm in de app erbij".
   - "De Stihl iMOW 3 EVO heeft volgens de handleiding een mobiele verbinding (eSIM), maar werkt met begrenzingsdraad" → "De Stihl iMOW 3 EVO heeft volgens de handleiding een mobiele verbinding (eSIM); de vergelijkingstabel van Stihl zegt dat niet. Hij werkt met begrenzingsdraad".
2. **#15 (blijft gepubliceerd), alinea "Wifi of satelliet":** "bij de Husqvarna 310E NERA werd in reviews (vertaald, niet in onze score) genoemd dat de maaier stopt als het satellietsignaal wegvalt" → "bij de Husqvarna 310E NERA werd in vier gelezen reviews (vertaald, niet in onze score) satelliet- of verbindingsverlies of slechte GPS-dekking onder bomen genoemd".

### Controles
- Vergelijking met de kopieën: alleen deze drie zinsdelen gewijzigd; status gelijk gebleven (draft, publish).
- Live #15 (cache omzeild): HTTP 200, de nieuwe zin 1×, "stopt als het satellietsignaal" 0×. Op alle 32 gepubliceerde pagina's staat geen "stopt … satelliet" meer.
- LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en de editortab van #15 sluiten of herladen vóór opnieuw opslaan.

### Nog te doen
- [ ] Mandy: CDN legen.
- [ ] Mandy: de GPS-pagina nalezen en publiceren; daarna Claude: `scripts/ronde109_links.py` (proef), `--schrijf`, controleren, cache legen.

## Ronde 111 (24 november 2026): links naar /robotmaaier-gps/ gezet; thema 1.3.15 (niet geüpload)

Mandy: /robotmaaier-gps/ (#559) is gepubliceerd (24-11 17:37). Vooraf alleen gemeld (geen wijzigingen): Amazon-knoppen op /robotmaaier-gps/ (1: M059) en /segway-navimow-robotmaaier/ (2: M016, M018), elk exact `https://www.amazon.nl/dp/<ASIN>?tag=robotmaaier-21`, geen andere tag of id; geen foto bij Amazon is een keuze van thema 1.3.13. Daarna onderzocht waarom de Coolblue-regel bij M008, M058 en M053 geen foto heeft (zie 2).

### 1. `scripts/ronde109_links.py`
- Proefdraai zonder meldingen, daarna `--schrijf`. Kopie: `backups/ronde109-links-voor-20261124-165218.json` (niet in git). Alle 8 pagina's status publish gebleven; LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- **Controle, opgeslagen inhoud én live (cache omzeild, HTTP 200):** de zin "Wil je weten welke maaier GPS heeft? Zie Robotmaaier met GPS: welke modellen hebben het echt?" en de link naar /robotmaaier-gps/ staan **precies 1×** op RTK #470, diefstal #489, Husqvarna #20, Navimow #264, Gardena #21, Worx #24 en Mova/Dreame #351 (laatste regel van "Meer lezen") en op /robotmaaier-zonder-draad/ #11 (alinea na de hellingregel). Verschil met de kopie per pagina: alleen deze ene regel.

### 2. Coolblue-foto bij M008, M058, M053 (alleen onderzocht)
- Het afbeeldingsadres staat niet in de modelgegevens (daar alleen merchant_product_id en productpagina), maar in de opgeslagen feed (optie `rmk_coolblue_feed`, veld `afbeelding` = merchant_image_url, ongewijzigd). De beheerroute toonde het niet.
- Thema-regel: Coolblue-foto alleen bij precies `https` + host `coolblue.bynder.com`. Blad Coolblue (voorbeeldfeed 24-10): alle 14 modellen `https://coolblue.bynder.com/transform/…`.
- Alle 33 gepubliceerde pagina's (111 kaarten): **0 Coolblue-foto's**; alleen M008, M058, M053 hebben een Coolblue-regel zonder Bol-foto. In ronde 80 (1-11) laadde de live HTML nog wel een bynder-foto bij M058: het feedadres is sindsdien veranderd (vermoeden; te bevestigen met 3).
- Nabootsing (lokaal, thema 1.3.14): met het bynder-adres een foto; met http, Awin-beeldserver, ander domein of leeg veld geen foto, wel de Coolblue-regel. Lijst van toegestane domeinen niet aangepast.

### 3. Thema 1.3.15 (niet geüpload; niets gepubliceerd)
- **Alleen** `inc/coolblue.php`: nieuwe functie `rmk_coolblue_afbeelding_herkomst()`; `rmk_coolblue_status()` (beheerroute `GET /rmk/v1/coolblue-status`, alleen beheerders, en `wp rmk coolblue-status`) geeft per model ook `afbeelding_host` (kleine letters) en `afbeelding_schema` (`http`, `https`, ander schema of `onbekend`). Nooit de URL, pad, query, poort, gebruikersnaam, fragment of feedsleutel. Leeg veld of niet in de feed: beide null.
- `style.css` Version 1.3.15; `RMK_VER` blijft 1.3.12 (rmk.js en CSS ongewijzigd; opmerking in `robotmaaierkompas-setup.php`). README bijgewerkt. Foto-regel, Coolblue-regel, ronde, publieke routes en alle andere bestanden ongewijzigd.
- **Tests:** nieuw `tests/coolblue-status-test.php`: **16 OK** (bynder/https, http, Awin-beeldserver met hoofdletters, leeg, geen URL, gebruiker+poort+fragment, niet in de feed; geen URL/pad/query/sleutel in de uitvoer; velden en bovenste niveau verder gelijk; foto-regel ongewijzigd; route GET en alleen beheerders; 0 HTTP-verzoeken). Bestaand: score, bol, status, bewaking, prijs-modellen (live modelgegevens) OK; amazon-test aan/uit/zonder/tagfout OK. (`prijs-test` vraagt een WordPress-testsite, `redactie-test` een export, `coolblue-test` het voorbeeldbestand: niet aanwezig, net als bij 1.3.14.)
- **Hele pagina's** (`tests/thema-paginas.php`, live inhoud van alle 33 gepubliceerde pagina's, live modelgegevens, Bol- en Coolblue-status): 1.3.15 tegen 1.3.14, zonder constanten én zoals live (43 Coolblue-, 31 Amazon-, 37 Bol-regels): **alle 33 pagina's byte voor byte gelijk**, 0 HTTP-verzoeken.
- **Zip:** `robotmaaierkompas-child.zip` (niet in git), 116 bestanden, SHA-256 `292f5fb58aedc219733c3f67a95aa0a60733bf9ee61bff2f0fc7741a55ab7cae`.

### Nog te doen
- [ ] Mandy: CDN legen (links ronde 109).
- [ ] Mandy: akkoord en 1.3.15 uploaden (Weergave > Thema's > Nieuw thema > Thema uploaden > "Vervang huidige met geüploade"; wp-config ongewijzigd). Daarna Claude: actief thema controleren, `coolblue-status` lezen en host/schema van M008, M058, M053 melden.

## Ronde 112 (25 november 2026): 1.3.15 live, Coolblue-afbeeldingsdomein vastgesteld (alleen gelezen)

Mandy: thema 1.3.15 geüpload, LiteSpeed en CDN geleegd. **Niets aangepast.**

### Controle 1.3.15
- Actief thema `robotmaaierkompas-child` **1.3.15**; pagina's laden `rmk.js?ver=1.3.12` (zoals bedoeld).
- Alle 33 gepubliceerde pagina's: HTTP 200, geen PHP-meldingen. Per pagina zijn de 111 kaarten met winkelregels, winkel-links en foto's live gelijk aan de lokale weergave van 1.3.15 (`tests/thema-paginas.php`, invoer van 25-11): 37 Bol-, 43 Coolblue-, 31 Amazon-regels, 37 Bol-foto's, 0 Coolblue-foto's (zelfde aantallen als 24-11).
- Lokaal met de invoer van 25-11: 1.3.15 tegen 1.3.14, zonder constanten en zoals live, **alle 33 pagina's byte voor byte gelijk**, 0 HTTP-verzoeken.

### `GET /rmk/v1/coolblue-status` (feed 25-11 04:30, 5.066 rijen, 13 gevonden, M018 niet in de feed)
- **M008 Dreame A1 Pro, M058 Ecovacs GOAT A3000 LiDAR Pro, M053 Eufy C15 Solo: `afbeelding_host` = `image.coolblue.nl`, `afbeelding_schema` = `https`**; alle drie in de feed, op voorraad, Coolblue-regel op de site.
- Alle 13 modellen in de feed gebruiken nu `image.coolblue.nl` (https). M018: host en schema leeg (niet in de feed).

### Waarom de foto ontbreekt
- `rmk_coolblue_afbeelding_ok()` accepteert alleen `https` + host `coolblue.bynder.com` (de voorbeeldfeed van 24-10; live gezien op 1-11 bij M058). Coolblue levert de afbeeldingen nu via `image.coolblue.nl`, dus `rmk_coolblue_foto()` geeft niets. De Coolblue-regel zelf is in orde.
- M008, M058 en M053 zijn de enige kaarten met een Coolblue-regel en zonder geldig Bol-aanbod; daar valt het fotovak weg (de kaart toont alleen de kenmerken, zoals bedoeld zonder foto).
- `coolblue.bynder.com` staat alleen in `inc/coolblue.php` (r. 167); geen andere hostlijst; de CSP is alleen `upgrade-insecure-requests`. De affiliatepagina (#81) zegt al: "Prijzen, beschikbaarheid en afbeeldingen van Coolblue tonen we uit hun productfeed, met bronvermelding."

### Gekozen oplossing (besluit Mandy, 25-11)
- Thema 1.3.16: `rmk_coolblue_afbeelding_ok()` accepteert **alleen** `https://image.coolblue.nl` naast `https://coolblue.bynder.com`. Geen jokertekens, geen http, geen andere subdomeinen van coolblue.nl. Originele feed-URL, niets lokaal gekopieerd, bijschrift "Foto: Coolblue". Testen zoals bij 1.3.15; niet uploaden zonder akkoord.

## Ronde 113 (25 november 2026): thema 1.3.16, Coolblue-foto ook van image.coolblue.nl (niet geüpload)

**Niets gepubliceerd; het thema is niet geüpload.** Live draait 1.3.15.

### Wijziging (alleen `inc/coolblue.php`)
- Nieuwe functie `rmk_coolblue_afbeelding_hosts()` = `coolblue.bynder.com`, `image.coolblue.nl`. `rmk_coolblue_afbeelding_ok()` accepteert alleen `https` + precies een van die twee hosts (via de bestaande `rmk_coolblue_url_ok()`; schema exact `https`, host zonder hoofdlettergevoeligheid zoals voorheen). Geen jokertekens, geen http, geen andere subdomeinen.
- Extra (strenger, ook voor bynder): een adres met poort, gebruikersnaam of wachtwoord wordt geweigerd.
- Ongewijzigd: de Coolblue-regel, de volgorde (geldige Bol-foto eerst), de ronde, de routes, rmk.js en de CSS. `style.css` 1.3.16; `RMK_VER` blijft 1.3.12 (opmerking in `robotmaaierkompas-setup.php`); README bijgewerkt.
- De foto blijft het ongewijzigde feedadres (merchant_image_url), nooit lokaal gekopieerd; bijschrift "Foto: Coolblue", alt "<model>, productfoto", `data-rmk-foto-bron="coolblue"` (rmk.js haalt hem weg als Coolblue niet meer geldig is of het beeld niet laadt). CSS: vak 4:3 met `object-fit: contain`.

### Tests
- Nieuw `tests/coolblue-foto-test.php`: **36 OK**. Toegestaan: `https://image.coolblue.nl/…` (ook met hoofdletters in de host) en bynder. Geweigerd: http, zonder schema, schema in hoofdletters, images./cdn.image./www./kale coolblue.nl, coolblue.be, `image.coolblue.nl.evil.example`, `evilimage.coolblue.nl`, punt achter de host, poort, gebruikersnaam(+wachtwoord), alleen in de query, Awin-beeldserver, jokerteken, bynder met poort of http, leeg, geen URL. Kaart M008: foto met ongewijzigd adres, "Foto: Coolblue", één `<img>` lazy/async; zonder geldig adres geen fotovak maar wel de Coolblue-regel; volgorde Bol-foto eerst ongewijzigd; 0 HTTP-verzoeken.
- Bestaand: coolblue-status (1.3.15), score, bol, status, bewaking, prijs-modellen, amazon aan/uit/zonder/tagfout: alles OK.
- `tests/thema-paginas.php` uitgebreid: met `afbeelding_host`/`afbeelding_schema` uit coolblue-status (1.3.15+) krijgt elk product een testadres `schema://host/rmk-test/<nummer>.jpg` (het echte pad is niet nodig); zonder die velden leeg zoals voorheen.
- **Hele pagina's** (live inhoud van de 33 pagina's, modelgegevens, Bol- en Coolblue-status van 25-11), 1.3.15 tegen 1.3.16: zonder constanten **33 byte voor byte gelijk**; zoals live **24 byte voor byte gelijk, 9 alleen met een Coolblue-foto erbij** (na terugdraaien van precies dat fotovak byte voor byte gelijk). Coolblue-foto's: **Dreame A1 Pro 4×** (beste, Mova/Dreame, grote tuin, zonder draad), **Ecovacs GOAT A3000 LiDAR Pro 6×** (beste, egels, grote tuin, helling, RTK, zonder draad), **Eufy C15 Solo 3×** (Eufy, kleine tuin, RTK); nergens anders. 0 HTTP-verzoeken.
- **Browser** (Chromium, hub-omhulling met de 1.3.16-inhoud van beste, Mova/Dreame en Eufy; verzoeken naar image.coolblue.nl afgevangen met een effen testbeeld, niets van Coolblue opgehaald; winkels geblokkeerd), 390 en 1440 px: geen horizontale scroll, 0 JavaScript-fouten, foto's zichtbaar (`contain`) met "Foto: Coolblue", ook na rmk.js (live prijsroute).
- **Zip:** `robotmaaierkompas-child.zip` (niet in git), 116 bestanden, SHA-256 `6993343c5c5cd1ad068b4809dbec34ebd2ba7375043f7b444c960c3ba8dc788e`.

### Nog te doen
- [ ] Mandy: akkoord en 1.3.16 uploaden (Weergave > Thema's > Nieuw thema > Thema uploaden > "Vervang huidige met geüploade"; wp-config ongewijzigd), daarna LiteSpeed en CDN legen. Daarna Claude: actief thema, de 33 pagina's en de foto's van M008, M058 en M053 live controleren (laadt het echte beeld niet, dan haalt rmk.js het fotovak weg).

## Ronde 113 vervolg (25 november 2026): 1.3.16 live gecontroleerd

Mandy: 1.3.16 geüpload, caches geleegd. Actief thema **1.3.16** (`rmk.js?ver=1.3.12`). Alle 33 pagina's HTTP 200, geen PHP-meldingen; per pagina live gelijk aan de lokale 1.3.16-weergave (winkelregels, links, foto-schema en -domein, alt, bijschrift). Lokaal 1.3.15 tegen 1.3.16 (invoer van 25-11): zonder constanten 33 gelijk; zoals live 24 byte voor byte gelijk en 9 alleen met een Coolblue-foto erbij. Live **13 Coolblue-foto's, alle `https://image.coolblue.nl`, "Foto: Coolblue"**: Dreame A1 Pro 4×, Ecovacs GOAT A3000 LiDAR Pro 6×, Eufy C15 Solo 3×, op precies die 9 pagina's. De echte foto kon hier niet getoond worden: de netwerkregels van de cloudomgeving weigeren image.coolblue.nl; in die omgeving haalt rmk.js het fotovak weg (zoals bedoeld). Mandy kijkt zelf in de browser.
- **Niet gepusht** (GitHub 503, "credential service temporarily unavailable"): commits ronde 112 en 113; geplande taak probeert elk uur opnieuw.

## Ronde 114 (25 november 2026): 43 lege conceptsjablonen naar de prullenbak

Opdracht Mandy. Uitgevoerd met `scripts/ronde114.py` (proefdraai zonder meldingen, daarna `--schrijf`). **Niet definitief verwijderd; niets gepubliceerd.**
- **Overzicht (CSV):** `conceptpaginas-43.csv` (naar Mandy gestuurd, niet in git): ID, titel, slug, ouder, type, groep, woorden, productkaarten, inhoud, plaatshouders, datums, inkomende links. Alle 43 waren lege sjablonen uit de eerste opzet (6-10-2026, daarna niet gewijzigd), vijf sjablonen: kopersgids (27, onder #27), hulp (9, onder #65), toplijst (#14, #64), merk (#23), sectie-overzicht (#19, #25, #27, #65). Groep b (klaar om te publiceren): geen. Bij geen van de 43 een md van Mandy (alle md's in dit logboek horen bij gepubliceerde pagina's).
- **Controles vooraf:** precies deze 43 concepten, alle gewijzigd op 2026-10-06; geen gepubliceerde pagina met een van de 43 als ouder; geen link (slug, `?page_id=`, `?p=`, navigatie-item) in de inhoud of de live HTML (menu, voettekst, kruimelpad) van de 33 gepubliceerde pagina's, in navigatie, sjabloondelen, sjablonen of herbruikbare blokken (50 bronnen), geen klassieke menu-items. Alleen de 9 hulp-concepten linkten (kruimelpad) naar concept #65.
- **Kopie vooraf** (niet in git): `backups/ronde114-concepten-voor-20261125-162329.json` (alle 43 volledig, context=edit) en `backups/ronde114-gepubliceerd-voor-20261125-162329.json` (momentopname).
- **Naar de prullenbak (43):** 14, 19, 23, 25, 27, 28, 29, 30, 31, 32, 33, 34, 39, 40, 41, 42, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 60, 62, 63, 64, 65, 67, 68, 69, 70, 71, 72, 73, 74, 75 (DELETE zonder force; status trash gecontroleerd; terug te zetten via Pagina's > Prullenbak). Er zijn geen concepten meer.
- **Gepubliceerde pagina's ongewijzigd:** voor en na (na het legen van LiteSpeed) gelijk voor alle 33: status, slug, ouder, wijzigingsdatum, inhoud (SHA-256), HTTP 200 en de live `<main>`-HTML.

## Ronde 115 (25 november 2026): conceptpagina stilste-robotmaaier, linkscript klaargezet (zonder thema-zip)

Aangeleverd: `pagina-robotmaaier-stil.md` en het nieuwste `robotmaaierkompas_modeldata_v1.xlsx` (alleen gelezen, **niet in de repository**). **Niets gepubliceerd.**

### 1. Conceptpagina stilste-robotmaaier (#574, concept)
- Nieuw concept, geen bovenliggende pagina (slug niet in gebruik, ook niet in de prullenbak). Gebouwd met `scripts/ronde115_bouw.py` (van `ronde106_bouw.py`), inhoud `scripts/ronde115/stilste.json`, gezet met `scripts/ronde115_pagina.py --schrijf`.
- Opmaak als de grote-tuinpagina: pagina-merk, bovenschrift "Kopersgids", kruimelpad en Yoast-kruimeltitel "Stilste robotmaaier", eerlijkheidsblok, FAQ (6), auteursblok; metabeschrijving uit de md.
- **Kaarten M069, M071, M059, M004, M047, M015 in die volgorde** (instructie, kop en tekst gelijk). Thema vult kaarten en prijsblok; geen winkelnamen of winkellinks in de inhoud.
- Tekstlinks: Hoe we beoordelen, hellingpagina, kopen-pagina, mailto. "Meer lezen": beste, zonder draad, kleine en grote tuin, GPS, RTK, kosten, de zeven merkpagina's. Alle 17 interne links uit de md staan erop, alle HTTP 200.
- **Bronnen uit het blad Bronnen** (velden geluid, oppervlak, navigatie, helling, verbinding/4G, kernvelden; filterregels als ronde 97/106) voor de 6 kaarten en 35 andere genoemde modellen (tabel, X420, Mova AWD, Cramer RM1000-RM2700, Sileno max 1200, iMOW 3 EVO, Worx Landroid S en L). `cramertools.com` toegevoegd als fabrikantdomein (Cramer); winkelbronnen blijven eruit.
- Controle (`scripts/ronde97_controle.js`, 390 en 1440 px): geen horizontale scroll (tabellen schuiven op 390 px binnen hun vak), geen "[", "]", "{", "}", geen invulvelden, ankers in orde, geen winkelverzoeken; enige "fout" googletagmanager.com. Alle tekst uit de md staat op de pagina. Kaarten 96,4 · 78,6 · 87,3 · 80,5 · 72,3 · 96,4.

### 2. Controle van de md (gemeld, niet aangepast)
- **Klopt (Modellen en Scores):** alle 23 rijen van de geluidstabel (geluid, oppervlak, navigatie, functiescore; alle "nieuw"); korte antwoord en FAQ (55: 430V, sense 400/600; groep 57; luidste Mova AWD 66, Eufy E15/E18 66,3, X420 68); Mova LiDAX Ultra 800 LWA 57 en LpA 49; scoredrempels (Instellingen: 50 → 10 … boven 65 → 2); M004 45% en M015 55% helling, 4G bij M059 en M015, sense 400 gratis sim; Cramer RM1000-RM2700 57 zonder score; Sileno max 1200 57; iMOW 3 EVO 58 (Excel; de live modelgegevens zeggen 56, zie ronde 106); "niet gevonden" bij WR342E en Cramer AiConic.
1. **"Bij Husqvarna is het een gemeten geluidsvermogen; bij andere merken noemt de fabrikant een gegarandeerde waarde"** (onder de tabel en in "Wat we nog niet weten") **klopt niet.** Volgens Modellen/Bronnen is ook bij Gardena (sense 400/600, free 1500, max 1200), Roborock (Q105/Q110), Ecovacs (A3000) en Eufy (E18, C15) de gebruikte waarde een **gemeten** LWA (geen gegarandeerde waarde genoemd). **Gegarandeerd** is het bij Worx Vision Cloud (57, gemeten 55,0), Stihl (iMOW 3/3 EVO 58, gemeten 56; 4/4 EVO) en Gardena city. Bij Mova en Navimow staat "geluidsvermogen LWA" zonder gemeten/gegarandeerd. Bij Cramer RM en Gardena free 800 anders (zie 2).
2. **"Worx Landroid S en L 67 dB(A)"**: Excel (M050, M051) zegt 67 dB, maar "'Geluidsniveau', soort niet vermeld" (productpagina, handleiding niet gelezen; niveau basis). Of het een LWA is, staat er niet. Hetzelfde voor Cramer RM (57/58: "'Measured Noise Level', soort geluidsniveau niet vermeld"). Dus "In deze vergelijking staat overal het geluidsvermogen" geldt niet zeker voor deze met-draadmodellen; de vergelijking in "Met draad is niet per se stiller" en de FAQ kan scheef zijn.
3. "Grote maaiers zijn niet per se luider: de Husqvarna 430V … 55 dB(A), het laagste getal in ons overzicht" en "Waarom deze" 430V "het laagste geluid in ons overzicht": gedeeld met de Gardena sense 400 en 600 (ook 55).
4. Tabel "De modellen zonder draad met een score" mist twee uitlopende modellen met score: Navimow i105E (58 dB(A), 500 m², 75,9) en Husqvarna 410VE NERA (60, 1.500 m², 87,3). (Uitverkocht, niet in de tabel: i210 LiDAR 59/92,7, Ecovacs O1200 61/75,9.)
5. "Stil per tuingrootte", tot 500 m²: de Eufy C15 en C15 Solo (58,2) en de Navimow i205 AWD (59, even stil als de genoemde Q105) staan er niet bij.
6. Ter info: WR342E: Excel vult geen geluid in omdat de conformiteitsverklaring 57/58 gegarandeerd noemt zonder duidelijke koppeling per type ("niet gevonden" is dus net te sterk). E18 en C15 zijn "gemeten" volgens de handleiding; voor E15 staat alleen "LWA".

### 3. Links: klaargezet, niet gedraaid (`scripts/ronde115_links.py`)
- "Meer lezen", laatste regel, op kleine tuin #16, grote tuin #15, helling #531, GPS #559, Husqvarna #20, Gardena #21, Navimow #264, Worx #24, Mova/Dreame #351 en Eufy #366: "Zoek je een stille maaier? Zie Stilste robotmaaier: welke maait het zachtst?"
- Pagina 1 #11 heeft geen blok "Meer lezen": daar dezelfde zin als alinea direct na de GPS-regel (ronde 109).
- Weigert zolang #574 geen status publish heeft. Ankers los (alleen lezen) gecontroleerd: elk blok "Meer lezen" 1×, GPS-regel op #11 1×, nergens al een link naar /stilste-robotmaaier/.

### Nog te doen
- [ ] Mandy: beslissen over de meldingen bij 2 (vooral 1 en 2); de pagina nalezen en publiceren; daarna Claude: `scripts/ronde115_links.py` (proef), `--schrijf`, controleren, cache legen.

### 4. Tweede bouw (25 november, na Mandy's bericht): md versie 2 en Excel-bestand
Aangeleverd: `pagina-robotmaaier-stil_1.md`; Excel-bestand gelijk aan dat van de eerste bouw (zelfde SHA-256, niet in de repository). **Niets gepubliceerd.**
- #574 was nog concept en precies gelijk aan de eerste bouw (geen handwerk); kopie vooraf `backups/ronde115-pagina574-voor-20261125-163359.json` (niet in git). Opnieuw gebouwd met `scripts/ronde115_bouw.py` en gezet met `scripts/ronde115_pagina.py --schrijf`: status draft, kaarten M069, M071, M059, M004, M047, M015, meta en inhoud zoals bedoeld.
- Script: bronnen nu ook voor Navimow i105E (M001), Husqvarna 410VE NERA (M010) en Cramer RM800 (M041) (44 modellen, blad Bronnen).
- Controle (390 en 1440 px) als de eerste bouw; alle tekst uit md versie 2 staat op de pagina; alle 17 interne links aanwezig; geen winkellinks in de inhoud.
- **Wijzigingen in de md, gecontroleerd en in orde:** rij Navimow i105E (uitlopend; 58 dB(A), 500 m², RTK met camera, 75,9) en rij Husqvarna 410VE NERA (uitlopend; 60, 1.500 m², RTK met camera, 87,3); "bij vrijwel alle modellen het geluidsvermogen"; de zin "gemeten / gegarandeerd / alleen LWA" (past bij Modellen: gemeten bij o.a. Husqvarna, Gardena, Roborock, Ecovacs, Eufy E18/C15; gegarandeerd bij Worx Vision Cloud, Stihl, Gardena city; alleen LWA bij Mova en Navimow); tuingrootte tot 500 m² met Eufy C15 (58,2) en Navimow i205 AWD (59); "Met draad" Sileno max 1200 57 en iMOW 3 EVO 58 (Excel); 430V "samen met de Gardena sense" het laagste; Worx Landroid S en L 67 met "soort niet vermeld"; "Wat we nog niet weten" met "bij sommige merken gemeten, bij andere gegarandeerd".
- **Gemeld, niet aangepast:**
  1. "De Cramer RM-modellen noemen 57" (tabel "Stil per tuingrootte", rij Met draad; opsomming "Met draad kan ook stil zijn"; FAQ "Is een robotmaaier met draad stiller?"): de **RM800 noemt 58**, de RM1000, RM1500, RM2000 en RM2700 57 (Modellen; bij alle vijf "'Measured Noise Level', soort niet vermeld").
  2. Ter info (ongewijzigd uit de eerste controle): iMOW 3 EVO is 58 in het Excel-bestand maar 56 in de live modelgegevens (zie ronde 106); bij de WR342E noemt het Excel-bestand 57/58 gegarandeerd zonder koppeling per type, de md zegt "niet gevonden".

## Ronde 116 (25 november 2026): stilste-robotmaaier MET DE HAND gewijzigd (zonder thema-zip)

Mandy: /stilste-robotmaaier/ (#574) is gepubliceerd (25-11 17:59). **Let op: #574 is nu met de hand gewijzigd en mag niet opnieuw uit de md of met `ronde115_bouw.py` gebouwd worden** (wijkt af van `scripts/ronde115/stilste.json`). Bij het publiceren heeft de editor het auteursblok van patroonverwijzing omgezet naar losse HTML (normaal gedrag van WordPress); verder was de inhoud gelijk aan de tweede bouw.

Uitgevoerd met `scripts/ronde116.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen, daarna `--schrijf`; elke zoektekst precies 1×; status publish gebleven. Kopie vooraf (niet in git): `backups/ronde88-r116-pagina574-voor-20261125-170101.json`. **Niets gepubliceerd.**
1. Stil per tuingrootte, rij Met draad: "de Cramer RM-modellen noemen 57 zonder te zeggen …" → "de Cramer RM1000 tot en met RM2700 noemen 57 zonder te zeggen om welk soort geluidsniveau het gaat".
2. Waarom sommige modellen luider zijn: "Bij de Cramer RM-modellen (57) en de Worx Landroid S en L (67, zonder score) noemt" → "Bij de Cramer RM1000 tot en met RM2700 (57) en …".
3. FAQ "Is een robotmaaier met draad stiller?": "Bij de Cramer RM-modellen (57) en de Worx Landroid S en L (67) is niet vermeld" → "Bij de Cramer RM1000 tot en met RM2700 (57) en …".
4. Wat we nog niet weten: "Het geluid van de Worx Landroid 4WD WR342E en de Cramer AiConic-modellen: dat hebben we niet gevonden." → "Het geluid per type bij de Worx Landroid 4WD WR342E (57 of 58 dB(A), niet per type vermeld) en bij de Cramer AiConic-modellen (niet gevonden)."

### Controles
- Opgeslagen inhoud: elke nieuwe zin precies 1×, elke oude zin 0×; vergelijking met de kopie: geen wijziging buiten deze vier zinnen.
- Live (cache omzeild, HTTP 200): de vier nieuwe zinnen elk 1×, "Cramer RM-modellen" 0×.
- LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd). **Mandy: CDN-cache legen** (hPanel > Prestaties > CDN) en de editortab van #574 sluiten of herladen vóór opnieuw opslaan.

### Nog te doen
- [ ] Mandy: CDN legen; akkoord geven voor de links (`scripts/ronde115_links.py`, klaargezet in ronde 115).

## Ronde 116 vervolg (25 november 2026): links naar /stilste-robotmaaier/ gezet

`scripts/ronde115_links.py`, opdracht Mandy.
- **Proefdraai** (zonder `--schrijf`): precies de 11 verwachte pagina's, geen meldingen: "Meer lezen" (laatste regel) op kleine tuin #16, grote tuin #15, helling #531, GPS #559, Husqvarna #20, Gardena #21, Navimow #264, Worx #24, Mova/Dreame #351 en Eufy #366; alinea na de GPS-regel op /robotmaaier-zonder-draad/ #11.
- **`--schrijf`:** kopie vooraf van alle 11 (`backups/ronde115-links-voor-20261125-171327.json`, niet in git); alle 11 opgeslagen, status publish gebleven, inhoud zoals bedoeld; LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- **Controle opgeslagen inhoud (alle 11):** de regel "Zoek je een stille maaier? Zie Stilste robotmaaier: welke maait het zachtst?" precies 1×, link naar `/stilste-robotmaaier/` precies 1×, als laatste regel van "Meer lezen" (op #11 als alinea); de inhoud zonder deze regel is exact gelijk aan de kopie (verder niets gewijzigd).
- **Controle live** (cache omzeild): /robotmaaier-kleine-tuin/ en /robotmaaier-zonder-draad/ HTTP 200, de regel precies 1× en de link naar `/stilste-robotmaaier/` (HTTP 200).
- [ ] Mandy: CDN legen; editortabs van #11, #15, #16, #20, #21, #24, #264, #351, #366, #531, #559 sluiten of herladen vóór opnieuw opslaan.

## Ronde 119 (1 december 2026): conceptpagina robotmaaier-in-de-regen, linkscript klaargezet (zonder thema-zip)

Aangeleverd: `pagina-robotmaaier-regen.md` en `robotmaaierkompas_modeldata_v2.xlsx` (SHA-256 `9b7b940b…f87a5`, alleen gelezen, **niet in de repository**). **Niets gepubliceerd.** (Het nummer 119 komt uit de opdracht; de nummers 117 en 118 zijn niet gebruikt, zie "Ronde 119 vervolg".)

### 1. Conceptpagina robotmaaier-in-de-regen (#590, concept)
- Nieuw concept, geen bovenliggende pagina (slug niet in gebruik, ook niet in de prullenbak). Gebouwd met `scripts/ronde119_bouw.py` (van `ronde115_bouw.py`), gezet met `scripts/ronde119_pagina.py --schrijf`. **Kopie van de md:** `scripts/ronde119/pagina-robotmaaier-regen.md` (SHA-256 `7cedcfe4…f5a0`); **bouw:** `scripts/ronde119/regen.json`.
- Opmaak als /stilste-robotmaaier/: pagina-merk, bovenschrift "Kopersgids", kruimelpad en Yoast-kruimeltitel "Robotmaaier in de regen", eerlijkheidsblok, FAQ (7), auteursblok; metabeschrijving uit de md. Publiek: HTTP 404 (concept).
- **Kaarten M059, M057, M058, M018, M069, M026 in die volgorde** (instructie, kop en tekst gelijk); alle zes hebben teksten in de live modelgegevens. Thema vult kaarten en prijsblok; geen winkelnamen of winkellinks in de inhoud. Andere modellen alleen in de tabellen.
- Tekstlinks: diefstal en verzekering ("Meer daarover op …"), mailto; Hoe we beoordelen via het eerlijkheidsblok. "Meer lezen": beste, zonder draad, kleine en grote tuin, helling, GPS, stilste, mesjes, kopen, de zeven merkpagina's. Alle 18 interne links uit de md staan erop (alle gepubliceerd).
- **Bronnen uit het blad Bronnen, alleen de regenronde (vanaf rij 1269: "Regen: …" en "IP-klasse")**, filterregels als ronde 115. Modellen met precies dezelfde bronnenlijst onder één kop (37 koppen, 60 modellen). Nieuw herkend: Navimow-pdf (ninebot.com), Worx-pdf (hubspotusercontent), Bosch-pdf (blob.core.windows.net), Mammotion-handleiding "kopie op bygghemma.se" (pdf-adres met spatie → %20). Geen bronnenlijst voor Cramer AiConic 1-12 en RM800-RM2700 en Zoef Teun (alleen "niet gevonden" of winkelclaim); AiConic 2 alleen de IP-klasse (fabrikantclaim). Navimow i105E staat niet op de pagina.
- Controle (`scripts/ronde97_controle.js`, 390 en 1440 px): geen horizontale scroll (tabellen schuiven op 390 px binnen hun vak), geen "[", "]", "{", "}", geen invulvelden, ankers in orde, geen winkelverzoeken; enige "fout" een geweigerde externe tunnel (googletagmanager). Alle tekst uit de md staat op de pagina. Kaarten 87,3 · 84,1 · 79,5 · – (X420, nog geen score) · 96,4 · 50,5.
- LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).

### 2. Controle van de md tegen Modellen AJ-AS en Bronnen vanaf rij 1269 (gemeld, niet aangepast)
- **Klopt:** tellingen regensensor 32 ja / 28 niet vermeld / 12 niet gevonden; gedrag 19 terug naar station / 2 pauzeren / 17 instelbaar; standaard wachttijd 180 min alleen bij Worx WR303E, WR165E, WR147E.1 en Roborock Q105/Q110 (67 van 72 geen); alle IP-waarden per onderdeel in de tabel; dak "ja" bij 10 (Stihl iMOW 3-7 incl. EVO en Mammotion); Gardena sense "kan" tegen "plaats"; Roborock-lader 30 cm; Navimow Garage; schoonspuiten per merk (incl. Roborock 12,0 MPa, Husqvarna 105 geen stromend water, Worx WR165E spuitfles/productpagina); citaten Stihl "bij regen", plassen (Husqvarna/Gardena p. 5), Dreame stilstaand water; Ecovacs IPX6 alleen productpagina; Cramer AiConic 2 IPX5 fabrikantopgave; Eufy-accuveiligheidstekst.
1. **Navimow i105E (M001) ontbreekt in alle tabellen**, terwijl de tellingen (72 modellen) hem meetellen. Excel: regensensor niet vermeld; gedrag niet gevonden (EN-handleiding: geen weerfunctie, wel "DO NOT mow in bad weather, such as heavy rain"); IP66 / IP66 / **IP66 voor de voeding** (niet IP67 zoals de i2-modellen en de X420).
2. **Kop "De modellen met een regensensor en instelbare wachttijd" en "Deze modellen noemen een regensensor en wat de maaier daarna doet"** kloppen niet voor drie van de zes kaarten: Husqvarna 430V (geen regensensor; keuze bij laag camerazicht), Navimow X420 (regensensor ja, wachttijd niet gevonden; wel weer-instelling in de app), Stihl iMOW 3 (regensensor ja, wachttijd niet genoemd, instelbaar in de app niet gevonden). Alleen Mova LiDAX Ultra 1600, Roborock Q110 en Ecovacs A3000 passen.
3. Laadstation-tabel, Husqvarna "(de Automower 105: onder een dak)": de zin "Plaats de voeding in een gebied met een dak …" staat volgens Bronnen ook bij de 305, 305E en 310E; bij de 105 en 305 staat alleen die zin (niet "moet … met goede luchtstroming").
4. Verzekering ("in de voorwaarden die we lazen van ANWB, Nationale-Nederlanden en Univé"): bron is het blad Diefstal en verzekering (buiten de opgegeven kolommen). Bij Univé zijn alleen FAQ-pagina's gelezen, niet de polisvoorwaarden; Univé dekt stormschade aan tuingereedschap wel met de aanvullende Buitenshuisdekking. ANWB en NN kloppen.
5. Worx Vision Cloud WR365E: IP-klasse in Excel "niet vastgesteld" (tegenstrijdig: de WR303E-handleiding zegt IPX5, de WR365E heeft geen eigen bron); de md zegt "Niet gevonden".
6. Tabel "Welk regenvoorkeur past bij jou?": "Worx Landroid (180 minuten standaard)" geldt alleen voor WR303E, WR165E en WR147E.1 (bij WR365E, WR312E, WR342E geen gedrag of wachttijd); de Dreame A1 Pro heeft geen regensensor (wel regenbescherming) en de ViAX 250/300 werken op de weersvoorspelling. Taal: "Welk regenvoorkeur" → "Welke regenvoorkeur" (kop staat zo op de pagina).
7. FAQ "bij 17 kun je instellen wat hij doet": de 17 zijn Stihl (9; welke keuzes staat niet in de handleiding), Navimow i (5; weersinformatie) en Husqvarna 410VE/430V/450V (laag camerazicht, niet specifiek regen). Getal klopt; inhoud ruimer dan "bij regen".
8. Onvolledig, niet onjuist: IP-uitleg noemt bij IPX6 Ecovacs niet en bij IPX5 alleen Husqvarna en Gardena (ook Worx WR303E, Bosch, Cramer AiConic 2); schoonspuittabel zonder Mammotion (geen hogedrukreiniger of oplosmiddelen, waterslang voor de wielen) en zonder Worx WR365E/WR312E/WR342E (productpagina: maaidek afwasbaar met waterslang).
9. Ter info: Ecovacs GOAT O1200 (M009) staat niet in de live modelgegevens (71 modellen); alleen in de tabellen, dus geen gevolg.

### 3. Links: klaargezet, niet gedraaid (`scripts/ronde119_links.py`)
- "Meer lezen", laatste regel, op kleine tuin #16, grote tuin #15, GPS #559, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366, Navimow #264 en diefstal-verzekering #489: "Wil je weten wat je maaier in de regen doet? Zie Robotmaaier in de regen." (link naar /robotmaaier-in-de-regen/).
- Weigert zolang #590 geen status publish heeft (zonder vlag en met `--schrijf` getest: "Niets gewijzigd"). Ankers los gecontroleerd met `--proef-concept` (alleen lezen): elk blok "Meer lezen" 1×, nergens al een link naar de regenpagina, geen meldingen. Niet met de hand geplaatst.

### Nog te doen
- [ ] Mandy: beslissen over de meldingen bij 2 (vooral 1, 2 en 3); de pagina nalezen en publiceren; daarna Claude: `scripts/ronde119_links.py` (proef), `--schrijf`, controleren, cache legen.

## Ronde 119 vervolg (1 december 2026): herbouw niet uitgevoerd, logboek nagekeken

**Niets gewijzigd op de site; niets gepubliceerd.**
- **Herbouw #590 niet uitgevoerd:** de als "bijgewerkt" aangeleverde `pagina-robotmaaier-regen.md` is byte voor byte gelijk aan de md van de eerste bouw (SHA-256 `7cedcfe4…f5a0`, gelijk aan `scripts/ronde119/pagina-robotmaaier-regen.md`); het Excel-bestand is ook ongewijzigd (`9b7b940b…f87a5`). Een herbouw zou dezelfde pagina geven, dus de controle en de meldingen van ronde 119 gelden onveranderd. #590 is nog concept en precies gelijk aan `scripts/ronde119/regen.json` (inhoud en meta). Wacht op de echte bijgewerkte md.
- **"Ronde 117" (vier zinnen op /stilste-robotmaaier/) en "ronde 118" (links uit `ronde115_links.py`) staan al in dit logboek**, onder andere nummers: als "Ronde 116" (25 november, `scripts/ronde116.py`, commit 9b13d0b) en "Ronde 116 vervolg" (25 november, commit 7201538). De nummers 117 en 118 zijn nooit gebruikt; er is niets toegevoegd. De opmerking in ronde 119 ("Rondes 117 en 118 staan niet in dit logboek") is vervangen door een verwijzing hierheen.
- Nagekeken op de site (alleen lezen): #574 bevat de nieuwe zinnen uit ronde 116 ("Cramer RM-modellen" 0×); de link naar /stilste-robotmaaier/ staat precies 1× op #16, #15, #531, #559, #20, #21, #264, #24, #351, #366 en #11. De kopieën in `backups/` (`ronde88-r116-pagina574-voor-20261125-170101.json`, `ronde115-links-voor-20261125-171327.json`) staan niet in git en niet in deze cloudomgeving; niet geopend.

## Ronde 119, tweede bouw (1 december 2026): robotmaaier-in-de-regen opnieuw gebouwd uit md versie 2

Aangeleverd: `pagina-robotmaaier-regen_1.md` (SHA-256 `c9dcd0a0…6ec9`) en `robotmaaierkompas_modeldata_v2.xlsx` (gelijk aan de eerste bouw, `9b7b940b…f87a5`, niet in de repository). **Niets gepubliceerd.**
- **Md versie 2 verschilt van de eerste** (27 regels anders): kop "Welke regenvoorkeur past bij jou?" (oude kop "Welk regenvoorkeur" 0×), Navimow i105E in de regentabel en de IP-tabel, kop "Zes modellen met verschillend regengedrag" met nieuwe inleiding, Husqvarna-dakregel, verzekeringszin, Mammotion en Worx WR365E/WR312E/WR342E in de schoonspuittabel, IPX5/IPX6-uitleg, WR365E "niet vastgesteld", FAQ-zin over Husqvarna-camerazicht, "Wat we nog niet weten" (WR365E).
- #590 was nog concept en precies gelijk aan de eerste bouw (geen handwerk). **Kopie vooraf:** `backups/ronde119-pagina590-voor-20261201-172913.json` (niet in git; de eerste bouw staat ook in git, commit 0b66bc2). Opnieuw gebouwd met `scripts/ronde119_bouw.py` (nu ook bronnen voor M001; 38 bronkoppen) en gezet met `scripts/ronde119_pagina.py --schrijf`: status draft, kaarten M059, M057, M058, M018, M069, M026, meta en kruimeltitel gezet, inhoud gelijk aan `scripts/ronde119/regen.json`. Kopie van de md: `scripts/ronde119/pagina-robotmaaier-regen_1.md`.
- Controle (390 en 1440 px) als de eerste bouw: geen horizontale scroll, geen "[", "]", "{", "}", geen invulvelden, ankers in orde, geen winkelverzoeken; enige "fout" een geweigerde externe tunnel. Alle tekst uit md versie 2 staat op de pagina; alle 18 interne links aanwezig. Publiek HTTP 404 (concept). LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- **Meldingen 1-8 van de eerste bouw zijn verwerkt en kloppen nu met het Excel-bestand:** i105E (niet vermeld / niet gevonden / niet gevonden / niet gevonden; IP66, IP66, IP66), kop en inleiding bij de zes kaarten, Husqvarna-dakregel (105, 305, 305E, 310E "in een gebied met een dak"), verzekering (ANWB, NN, Univé; Univé Buitenshuisdekking en alleen FAQ gelezen), WR365E "niet vastgesteld", Worx 180 min alleen WR303E/WR165E/WR147E.1, Dreame regenbeschermingstijd zonder sensor, FAQ camerazicht, IPX5/IPX6-uitleg, Mammotion en WR365E/312E/342E schoonspuiten.
- **Nog gemeld, niet aangepast:**
  1. **"Niet gevonden" waar de handleiding wel gelezen is.** In de Excel staat bij deze cellen de status "niet gevonden", maar de opmerking in Bronnen zegt dat de handleiding gelezen is en het onderwerp niet noemt (dus volgens de instructie eigenlijk "niet vermeld"): Navimow i105E, gedrag ("Geen regengedrag of weerfunctie in deze (EN) handleiding") en instelbaar in de app ("Geen regeninstelling in de handleiding"); Eufy C15 en C15 Solo, gedrag ("Regensensor wel getekend, gedrag bij regen niet beschreven") en app ("Niet beschreven"). De md volgt de Excel-status; bij Husqvarna en Gardena schrijft de md wel "Geen regengedrag in de handleiding". Te beslissen, ook in het Excel-bestand.
  2. FAQ "Wat doet een robotmaaier als het gaat regenen?": "Bij de rest staat het niet in de handleiding". Bij die rest horen ook Cramer, Zoef Teun en Worx WR365E/WR312E/WR342E, waarvan geen handleiding gevonden is (niet gevonden, niet "niet vermeld").
  3. "Wat we nog niet weten", WR365E "(IPX5 tegenover mogelijk IPX6)": "mogelijk IPX6" staat alleen in een oude Bronnen-regel (rij 700: "gescrapete tabel kopie onduidelijk (mogelijk IPX6)"), niet in de regenronde vanaf rij 1269; daar staat alleen dat de WR303E-handleiding IPX5 zegt en dat de WR365E geen eigen bron heeft (rij 1700, 1933). De IPX5 is van een ander model.
  4. Husqvarna-dakregel: de zin "moet … met goede luchtstroming" staat bij 105 en 305 niet (daar alleen de dak-zin); bij 305E en 310E staan beide. Klein.
  5. "Welke regenvoorkeur", rij 1, "Mova … (instelbaar)": bij de ViAX 250 en 300 werkt de regenbescherming op de weersvoorspelling, niet op een sensor (staan ook in rij 2).

## Ronde 120 (2 december 2026): robotmaaier-in-de-regen (#590, concept) zes gerichte vervangingen

Opdracht Mandy. Uitgevoerd met `scripts/ronde120.py` (via `scripts/ronde88_lib.py`): proefdraai zonder meldingen (1 december), daarna `--schrijf` (2 december); elke zoektekst precies 1×; status draft gebleven. **Niets gepubliceerd** (publiek HTTP 404). Kopie vooraf (niet in git): `backups/ronde88-r120-pagina590-voor-20261202-115539.json`. **Let op: #590 wijkt nu af van `scripts/ronde119/regen.json` en van md versie 2; niet opnieuw bouwen zonder deze zes wijzigingen in de md.**
1. Regentabel, rij Navimow i105E: "Niet vermeld | Niet gevonden | Niet gevonden | Niet gevonden" → "Niet vermeld | Niet vermeld | Niet genoemd | Niet vermeld".
2. Regentabel, rij Eufy C15 en C15 Solo: "Ja | Niet gevonden | Niet gevonden | Niet gevonden" → "Ja | Niet vermeld | Niet genoemd | Niet vermeld".
3. FAQ "Wat doet een robotmaaier als het gaat regenen?": "Bij de rest staat het niet in de handleiding." → "Bij de rest noemt de handleiding het niet, of hebben we geen handleiding gevonden (Cramer, Zoef Teun en de Worx WR365E, WR312E en WR342E)."
4. Wat we nog niet weten, WR365E: "… spreken de bronnen elkaar tegen (IPX5 tegenover mogelijk IPX6) …" → "Voor de Worx WR365E hebben we geen eigen bron met een IP-klasse (de handleiding van de WR303E noemt IPX5), dus daar noemen we geen klasse."; IP-tabel WR365E: "Niet vastgesteld: de bronnen spreken elkaar tegen" → "Niet vastgesteld: geen eigen bron voor dit model".
5. Laadstation, rij Husqvarna: "… en goede luchtstroming; bij de Automower 105, 305, 305E en 310E staat het als …" → "… zon en regen staan; bij de Automower 105 en 305 staat het als "in een gebied met een dak"".
6. Welke regenvoorkeur, eerste rij: "Mova en Ecovacs (instelbaar). De Dreame" → "Mova LiDAX Ultra en ViAX 500 en Ecovacs (instelbaar). De Dreame".

### Controles
- Opgeslagen inhoud: elke nieuwe tekst precies 1×, elke oude 0×; na terugdraaien van precies deze zes is de inhoud gelijk aan de kopie (verder niets gewijzigd); titel en metabeschrijving ongewijzigd.
- LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- Ter info: de vervangingen 1-5 lossen de meldingen 1-5 van de tweede bouw op; in het Excel-bestand staan bij i105E en Eufy C15 nog de statussen "niet gevonden" (daar niet aangepast).

### Nog te doen
- [ ] Mandy: pagina nalezen en publiceren; daarna Claude: `scripts/ronde119_links.py` (proef), `--schrijf`, controleren, cache legen.

## Ronde 120 vervolg (2 december 2026): links naar /robotmaaier-in-de-regen/ gezet

Mandy: /robotmaaier-in-de-regen/ (#590) is gepubliceerd (status publish, HTTP 200). `scripts/ronde119_links.py`, opdracht Mandy.
- **Proefdraai** (zonder `--schrijf`): precies de 11 verwachte pagina's, geen meldingen.
- **`--schrijf`:** kopie vooraf van alle 11 (`backups/ronde119-links-voor-20261202-120455.json`, niet in git); alle 11 opgeslagen, status publish gebleven, inhoud zoals bedoeld; LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- **Controle opgeslagen inhoud (alle 11):** kleine tuin #16, grote tuin #15, GPS #559, Husqvarna #20, Gardena #21, Stihl #22, Worx #24, Mova/Dreame #351, Eufy #366, Navimow #264, diefstal-verzekering #489: de regel "Wil je weten wat je maaier in de regen doet? Zie Robotmaaier in de regen." precies 1×, link naar `/robotmaaier-in-de-regen/` precies 1×, als laatste regel van "Meer lezen"; de inhoud zonder deze regel is exact gelijk aan de kopie (verder niets gewijzigd).
- **Controle live** (cache omzeild): /robotmaaier-in-de-regen/, /robotmaaier-kleine-tuin/ en /robotmaaier-diefstal-verzekering/ HTTP 200; de regel staat live op de twee linkpagina's (1×).
- [ ] Mandy: CDN legen (hPanel > Prestaties > CDN); editortabs van #15, #16, #20, #21, #22, #24, #264, #351, #366, #489, #559 sluiten of herladen vóór opnieuw opslaan.

## Ronde 121 (2 december 2026): Google-tag van Site Kit uit; klikmeting partnerknoppen (thema 1.3.17, niet geüpload)

Opdracht Mandy (na de controle van 2 december: de Site Kit-tag GT-T5MMRGD2 laadde vóór toestemming).

### 1. Google-tag uit (live)
- **Kopie vooraf** (niet in git): `backups/ronde121-sitekit-voor-20261202-121819.json` (Site Kit: Analytics-, Search Console-, Tag Manager- en consent-mode-instellingen).
- Via de Site Kit-route `modules/analytics-4/data/settings`: **alleen `useSnippet` true → false**. Gecontroleerd: verder niets veranderd (account 414754228, property 562366998, meetings-ID G-MFZENV5XZS, Google-tag GT-T5MMRGD2 blijven gekoppeld). Search Console ongewijzigd (`sc-domain:robotmaaierkompas.nl`). Consent mode van Site Kit stond en staat uit. Terugdraaien: `useSnippet` weer op true (niet doen zolang de tag niet aan de banner hangt).
- LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- **Browser** (Chromium, iPhone 13, nieuwe sessie per pagina; home, beste, Stihl, mesjes, Husqvarna): HTML zonder `gtag/js`, `GT-T5MMRGD2` of Site Kit-gebeurtenisscript; **0 verzoeken naar googletagmanager.com / google-analytics.com vóór de keuze**, en **0 na "Alles weigeren" en herladen**. Daarna staat alleen `rmk_consent` (cookie, waarde `-`, 1 jaar, robotmaaierkompas.nl) en in de lokale opslag `rmk_consent={"stats":false,"aff":false}`. Geen andere cookies.
- Gevolg: er wordt nu niets meer gemeten in GA4 (ook niet na "Alles accepteren"; `RMK_GA4_ID` staat niet in wp-config). Koppelen aan de eigen banner kan later met `define( 'RMK_GA4_ID', 'G-MFZENV5XZS' );` in wp-config.php: `inc/techniek.php` laadt de tag dan pas na toestemming voor statistieken (niet gedaan).
- Privacyverklaring (#82) en cookieverklaring (#83) **niet gewijzigd**: ze zeggen al "Statistieken: … Op dit moment gebruiken we er geen" (klopt nu weer) en beschrijven de klikregistratie al als "tijdstip, winkel, model en de pagina … geen IP-adres, geen browsergegevens en geen cookie" (klopt met de nieuwe klikmeting).

### 2. Klikmeting (thema 1.3.17, **niet geüpload**)
- Nieuw `inc/klikmeting.php` en `klik.js` (los van rmk.js, dat ongewijzigd blijft; `RMK_VER` blijft 1.3.12; klik.js met eigen versie 1.3.17, defer). `functions.php` laadt `inc/klikmeting.php`; `style.css` 1.3.17; README bijgewerkt.
- **klik.js:** bij een klik (ook middelste knop) op een link met `rel` "sponsored" binnen een Bol-, Coolblue- of Amazon-regel stuurt `navigator.sendBeacon` (text/plain) `{"w": winkel, "m": model-id, "p": location.pathname}` naar `POST /wp-json/rmk/v1/klik`. Link en klik worden niet aangepast of vertraagd; geen cookie, geen lokale opslag. Knoppen "Bekijk de actuele prijs" (fabrikant) tellen niet.
- **Route:** openbaar; telt alleen winkel bol/coolblue/amazon, een bestaand model (M###), een pad van een gepubliceerde pagina (of /); geen bots (user-agent alleen gelezen, niet bewaard); max. 5.000 rijen per dag. Opslag in de bestaande tabel `rmk_clicks` (tijd UTC, winkel, model, pagina). Antwoord alleen `{"ok": …}`; LiteSpeed: niet cachen.
- **Beheer:** Extra > Partnerklikken: laatste 30 dagen, totaal en per winkel, tabel per pagina (bol.com, Coolblue, Amazon, totaal; oude /ga/-klikken zonder pagina als "(onbekend)"). Beheerroute `GET /rmk/v1/klikken?dagen=30` (overzicht + laatste 10 rijen).
- **Tests:** nieuw `tests/klikmeting-test.php` **38 OK** (geldige klikken per winkel, rij precies tijd/winkel/model/pagina, geen IP of user-agent opgeslagen, 10 soorten ongeldige berichten + geen JSON + bot + lege user-agent geweigerd, dagmaximum, overzicht 30 dagen, beheerweergave, script en menu). Bestaand: bol, score, amazon, status, bewaking OK (coolblue-test vraagt een feedbestand, prijs-test draait alleen met `wp eval-file`; niet gedraaid).
- **Browser** (Chromium, iPhone 13, live inhoud van /beste-robotmaaier/ met klik.js erin gezet, winkels afgevangen): klik op "Bekijk bij bol.com" → één beacon `{"w":"bol","m":"M002","p":"/beste-robotmaaier/"}`; Coolblue → `{"w":"coolblue","m":"M058",…}`; Amazon → `{"w":"amazon","m":"M005",…}`; telkens navigatie naar precies de ongewijzigde href (bol s=1549381, Awin 85161/3126598, tag robotmaaier-21), `rel="sponsored nofollow"`. Klik op "Bekijk de actuele prijs": geen beacon.
- **Zip:** `robotmaaierkompas-child.zip` (niet in git), 118 items, SHA-256 `5e148ca68a19fe96686df03452b29cd76d6c8908d73706eec69527cec8540aa3`. Live draait 1.3.16 (staat in git, commit vóór deze ronde): dat is de kopie vooraf.

### Nog te doen
- [ ] Mandy: 1.3.17 uploaden (Weergave > Thema's > Nieuw thema > Thema uploaden > "Vervang huidige met geüploade"; wp-config ongewijzigd), daarna LiteSpeed en CDN legen. Daarna Claude: live op /beste-robotmaaier/ een partnerknop klikken en de rij in `rmk_clicks` controleren via `/rmk/v1/klikken` (de testklik daarna vermelden), Extra > Partnerklikken bekijken, 33+ pagina's ongewijzigd.
- [ ] Mandy: beslissen of GA4 terug moet, gekoppeld aan de banner (`RMK_GA4_ID`).

## Ronde 121 vervolg (2 december 2026): 1.3.17 live, klikmeting geweigerd door de REST-toegangsregel; 1.3.18 (niet geüpload)

Mandy: 1.3.17 geüpload. Gecontroleerd: actief thema **1.3.17**; alle 35 gepubliceerde pagina's HTTP 200, geen PHP-meldingen, geen Google-tag, `klik.js?ver=1.3.17` en `window.rmkKlik` aanwezig. Tabel `rmk_clicks` vooraf leeg (`/rmk/v1/klikken`: 0).
- **Live test op /beste-robotmaaier/** (Chromium, iPhone 13, "Alles weigeren", navigatie naar partner.bol.com afgevangen zodat er bij Bol geen testklik binnenkomt): klik op "Bekijk bij bol.com" (M002) → beacon `{"w":"bol","m":"M002","p":"/beste-robotmaaier/"}` verstuurd, link en navigatie ongewijzigd, `rel="sponsored nofollow"`, 0 Google-verzoeken, alleen cookie `rmk_consent`. **Maar geen rij in de tabel.**
- **Oorzaak (fout van ronde 121):** de bestaande toegangsregel in `inc/techniek.php` (`rest_pre_dispatch`, 1.3.6/1.3.7) laat alleen `GET /rmk/v1/bol-prijs` zonder inloggen toe; elke andere rmk-route geeft 401 "Alleen voor beheerders." Rechtstreeks nagebootst (POST, gewone user-agent): 401. De tests van ronde 121 laadden techniek.php niet en zagen dit niet. Gevolg live: geen; links werken, klikken worden alleen niet geteld (er is ook niets opgeslagen).
- **1.3.18:** in `inc/techniek.php` een tweede uitzondering: **alleen `POST /rmk/v1/klik`**. GET op /klik, en /klikken, /status, /modellen enz. blijven alleen voor beheerders. `style.css` 1.3.18; commentaar in `inc/klikmeting.php`. Verder niets veranderd.
- **Tests:** nieuw `tests/klik-toegang-test.php` met de echte techniek.php: **9 OK** (bezoeker POST /klik en /klik/ door; bezoeker GET /klik, /klikken GET en POST, /status, POST /modellen geweigerd; /bol-prijs ongewijzigd; beheerder /klikken door). Met de techniek.php van 1.3.17: 2 FOUT (precies de live fout). klikmeting 38, bol, score, amazon, status, bewaking: OK.
- **Zip:** `robotmaaierkompas-child.zip` (niet in git), 118 items, SHA-256 `6f69647d3853e18f1c984421f304f7624a84d2d1e5cd2f5915379b6f5032cf48`.

### Nog te doen
- [ ] Mandy: 1.3.18 uploaden (zoals 1.3.17; wp-config ongewijzigd), LiteSpeed en CDN legen. Daarna Claude: dezelfde live klik op /beste-robotmaaier/ en de rij in `rmk_clicks` controleren via `/rmk/v1/klikken`; de testklik hier vermelden.

## Ronde 121, slot (2 december 2026): 1.3.18 live, klikmeting werkt

Mandy: 1.3.18 geüpload. Actief thema **1.3.18** (`klik.js?ver=1.3.17`: het script zelf is niet veranderd). Tabel `rmk_clicks` vooraf leeg.
- **Live test op /beste-robotmaaier/** (zoals in het vervolg hierboven; navigatie naar partner.bol.com afgevangen, dus geen testklik bij Bol): klik op "Bekijk bij bol.com" (M002) → beacon `{"w":"bol","m":"M002","p":"/beste-robotmaaier/"}` → **rij in `rmk_clicks`: `2026-12-02 12:31:16` (UTC), bol, M002, /beste-robotmaaier/**. Overzicht 30 dagen: totaal 1, bol 1. Link en navigatie ongewijzigd, `rel="sponsored nofollow"`, 0 Google-verzoeken, alleen cookie `rmk_consent`.
- **Let op: deze ene rij is een testklik van Claude**, geen bezoeker (2-12-2026 13:31 Nederlandse tijd). Niet verwijderd (geen schrijfroute om te verwijderen).
- Zonder inloggen: GET /rmk/v1/klikken, GET /rmk/v1/klik, GET /rmk/v1/status, POST /rmk/v1/modellen → 401. POST /rmk/v1/klik met Googlebot-user-agent of met onbekend model (M999) → `{"ok":false}`, geen rij (tabel bleef op 1).
- Alle 35 gepubliceerde pagina's HTTP 200, geen PHP-meldingen, geen Google-tag, klik.js aanwezig. LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- Extra > Partnerklikken zelf kon Claude niet openen (wp-admin werkt niet met een applicatiewachtwoord); de weergave gebruikt dezelfde gegevens als `/rmk/v1/klikken` (getest in `tests/klikmeting-test.php`). Mandy: even kijken of daar de rij /beste-robotmaaier/ met bol.com 1 staat.
- [ ] Mandy: CDN legen; Extra > Partnerklikken bekijken; beslissen over GA4 via de banner (`RMK_GA4_ID`).
- Mandy (2 december): Extra > Partnerklikken toont "Totaal: 1 · bol.com: 1 · Coolblue: 0 · Amazon: 0" en de rij /beste-robotmaaier/ 1 · 0 · 0 · 1 (vanaf 2-11-2026 13:33). Gelijk aan `/rmk/v1/klikken`; dit is de testklik van Claude.

## Ronde 122 (2 december 2026): blok "Snel naar ons koopadvies" op /robotmaaier-test-consumentenbond/ (#13): klaargezet, NIET geschreven

Opdracht Mandy: één blok invoegen na "Het korte antwoord", vóór "Welke robotmaaier tests bestaan er?". **Live pagina niet gewijzigd** (#13 nog `modified` 2026-10-20T15:37:55).
- **Kaarten gekozen** (blad Scores, beschikbaarheid "nieuw", minstens één winkelknop): **M015 Segway Navimow i210 LiDAR Pro (96,4; Bol-knop op /beste-robotmaaier/, Bol-status ok)** en **M002 Segway Navimow i206 AWD (92,7; Bol-knop)**. Overgeslagen: M069 Husqvarna 430V (96,4) en M070 450V (94,5): geen Bol-, Coolblue- of Amazon-gegevens. M016 Navimow i205 AWD staat precies gelijk met M002 (zelfde deelscores, 92,7; Amazon-knop, Bol geen aanbod); M002 gekozen omdat hij een knop op /beste-robotmaaier/ heeft en als kandidaat genoemd was.
- `scripts/ronde122.py`: proefdraai via `ronde88_lib.pas_toe` zonder meldingen (anker precies 1×; kopie `backups/ronde88-r122-pagina13-voor-20261202-123831.json`, niet in git). `--proef-concept`: de nieuwe inhoud in een tijdelijk concept (#607) gezet, de weergave opgehaald (`scripts/ronde122/proef.json`) en #607 definitief verwijderd (niets gepubliceerd, geen concept over).
- **Weergave (Chromium, in de live pagina-omhulling, geen klikken):** tabel met zes rijen en de juiste links; twee kaarten met score, specificaties en een Bol-knop (`rel="sponsored nofollow"`); de regel "Advertentie: …" komt automatisch boven de eerste kaart; geen horizontale scroll; 0 winkel- en 0 klikmeetverzoeken.
- **Eis "titel, korte antwoord, blok en eerste knop binnen ongeveer twee schermen" (telefoon, 664 px) wordt niet gehaald:** titel 105–469, eerlijkheidsblok 485–671, inhoudsopgave "In deze gids" 687–977, korte antwoord 1017–1289 (al vóór het blok 1,9 schermen), blokkop 1337, tabel 1463–1972, kaart 1 2117–3745 (kop met specificaties 406 px, analyse 353 px, plus- en minpunten 539 px, prijsblok 228 px), **eerste winkelknop op 3.643 px = 5,5 schermen**. Op 1440 px: 1,96 schermen. Daarom niet geschreven; voorgelegd aan Mandy.
- [ ] Mandy: kiezen hoe (zie bericht van 2 december); daarna `scripts/ronde122.py` aanpassen en `--schrijf`.

## Ronde 123 (2 december 2026): thema 1.3.19, snelkeuze en inklapbare inhoudsopgave (niet geüpload); invoeging klaargezet

Opdracht Mandy (opties 3 en 4 uit ronde 122). **Live niets gewijzigd.** Versienummer **1.3.19** (de opdracht noemde 1.3.18, maar 1.3.18 draait al live met de herstelde klikmeting).
- **Eerdere versie vastgelegd:** 1.3.18 = git-commit 4da5ba7; kopie `backups/robotmaaierkompas-child-1.3.18-4da5ba7.zip` (niet in git), SHA-256 `2e88b8b4289e06bb9ec5a585d0d9ca9fabaa05b9b3362ca42b5b1677f16e07f7`.
- **Nieuw `inc/snelkeuze.php`:** shortcode `[rmk_snelkeuze model="M015,M002"]` (md: `{{snelkeuze model=M015,M002}}`). Per model een rij met naam, functiescore (zelfde scorecel als de scoretabel), één kenmerk uit `rmk_card_specs()` ("navigatie · tot max. tuingrootte"), en precies dezelfde Bol-, Coolblue- en Amazon-regels als de productbox (rel="sponsored nofollow", prijs via rmk.js, klikmeting via klik.js). Geen analyse, geen plus- en minpunten, geen specificatiekaart. Zonder winkelregel geen knoppenvak (en CSS verbergt een vak waarvan rmk.js de Bol-regel weghaalt). Onbekend model overgeslagen. Eén noot "Functiescore: wat deze maaier kan. Hoe we scoren" onder het blok.
- **`inc/bol.php`:** de bestaande advertentieregel (één keer per pagina boven de eerste winkelknop) komt boven het hele snelkeuzeblok als de eerste knop daarin staat, niet per rij.
- **Inhoudsopgave "In deze gids"** (alleen #13 consumentenbond, #17 zonder-grensdraad, #236 mesjes): wordt `<details>` met de kop als knop ("Openen"/"Sluiten"), standaard open; een klein script direct erachter klapt hem dicht op schermen smaller dan 600 px. Zonder JavaScript open zoals voorheen. "Op deze pagina" (#76) en de juridische menu's ongewijzigd.
- `css/rmk-snelkeuze.css` (ook in de inline-CSS), `functions.php`, `robotmaaierkompas-setup.php`, `style.css` 1.3.19, README. `RMK_VER` en rmk.js ongewijzigd.
- **Tests:** nieuw `tests/snelkeuze-test.py` (echte themacode via `tests/thema-paginas.php`, live stand van Bol/Coolblue/modellen, geen netwerk): **31 OK**. `tests/thema-paginas.php` kent nu ook `inc/snelkeuze.php` en `[rmk_snelkeuze]`. **Alle 35 gepubliceerde pagina's, 1.3.18 tegen 1.3.19, zonder en met schakelaars: 32 byte voor byte gelijk; #13, #17 en #236 alleen met de ingeklapte inhoudsopgave (na terugdraaien van precies die omzetting byte voor byte gelijk);** 0 HTTP-verzoeken. Bestaande tests bol, score, amazon, status, bewaking, klikmeting, klik-toegang: OK.
- **Meting (Chromium, consumentenbond-pagina met het geplande blok, weergegeven door 1.3.19, in de live omhulling met de nieuwe CSS; winkels afgevangen, niets geklikt), iPhone 13 (664 px per scherm):** inhoudsopgave dicht (62 px; was 290 px), korte antwoord 789, blok 1109, advertentieregel 1798 (1×), rij M015 1844, **eerste winkelknop "Bekijk bij bol.com" 1963–2007 px = begint op 2,96 schermen, helemaal in beeld op 3,02** (was 5,5). Na tik op "In deze gids": open, 5 links. Op 1440 px: inhoudsopgave open zoals voorheen, eerste knop op 1,62 schermen. Geen horizontale scroll, 0 JavaScript-fouten. De rest tot de knop is vooral de tabel met zes rijen (ongeveer 520 px).
- Kenmerken: M015 "LiDAR · tot 1.000 m²", M002 "RTK + camera · tot 600 m²" (modelgegevens). De prijsregel zegt zoals overal "Prijs bij bol.com …" (bronvermelding van de bestaande Bol-regel; niet veranderd).
- **Zip:** `robotmaaierkompas-child.zip` (niet in git), 120 items, SHA-256 `6aaeb0cef504b62cfc8d33a287edabe25d598d45fc099c81c9e7c53195c6f6b9`.
- **Invoeging klaargezet:** `scripts/ronde123.py` (blok met `[rmk_snelkeuze model="M015,M002"]`; weigert zolang het actieve thema ouder is dan 1.3.19; getest: "Actief thema 1.3.18 … Niets gewijzigd").

### Nog te doen
- [ ] Mandy: 1.3.19 uploaden (wp-config ongewijzigd), LiteSpeed en CDN legen, seintje geven. Daarna Claude: `scripts/ronde123.py --proef-concept` (tijdelijk concept, meten op 664 px, verwijderen), proefdraai, `--schrijf`, live controleren, LiteSpeed legen.

## Ronde 123 vervolg (2 december 2026): 1.3.19 live; blok "Snel naar ons koopadvies" geplaatst op /robotmaaier-test-consumentenbond/ (#13)

Mandy: 1.3.19 geüpload. Actief thema **1.3.19**; de ingeklapte inhoudsopgave en de snelkeuze-CSS staan live.
- **Proef:** `scripts/ronde123.py --proef-concept`: tijdelijk concept #609 (nooit gepubliceerd), weergave opgehaald (`scripts/ronde123/proef.json`: 1 snelkeuze, 2 rijen, 1 advertentieregel, 2 knoppen `rel="sponsored nofollow"`, geen `[rmk_` meer), #609 definitief verwijderd; geen concept over.
- **Geplaatst:** proefdraai zonder meldingen, daarna `--schrijf` via `ronde88_lib.pas_toe`. Kopie vooraf (niet in git): `backups/ronde88-r123-pagina13-voor-20261202-174851.json`. Status publish gebleven; blok en anker elk 1×; **na weghalen van precies het blok is de inhoud gelijk aan de kopie**; titel en meta ongewijzigd. LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd). Klikmeting nog op 1 (de testklik van ronde 121): niets aangeklikt.
- **Live gemeten** (Chromium, iPhone 13, 664 px per scherm, cookiekeuze vooraf gezet, winkels afgevangen, niets geklikt): inhoudsopgave dicht; korte antwoord 1.019 px, blok 1.339, advertentieregel 2.027 (1×), rijen M015 2.111 en M002 2.331; **eerste winkelknop "Bekijk bij bol.com" 2.230–2.274 px: begint op 3,36 schermen, helemaal in beeld op 3,42** (was vóór 1.3.19 en het blok ongeveer 5,9). 1440 px: inhoudsopgave open, eerste knop op 2,08 schermen. Geen horizontale scroll, 0 JavaScript-fouten.
- **Correctie op de metingen van ronde 122 en 123:** die zetten de weergave van een (tijdelijk) concept in de live omhulling. Daarin ontbrak de kopafbeelding van de pagina (`rmk-pagehead__media`, 197 px hoog op een telefoon, al eerder aanwezig) en de live advertentietekst (met de Amazon-zin, 3 regels). Daardoor waren 5,5 schermen (ronde 122) en 2,96/3,02 (ronde 123) ongeveer 230 px te gunstig. Het streefdoel "binnen 3 schermen" wordt live **niet** gehaald.
- [ ] Mandy: beslissen of het moet: de kopafbeelding op telefoons op deze pagina weglaten of kleiner (scheelt ongeveer 200 px), of de tabel compacter; CDN legen.

## Ronde 124 (2 december 2026): /robotmaaier-test-consumentenbond/ (#13) volgorde aangepast (alleen verplaatst)

Opdracht Mandy. `scripts/ronde124.py` via `ronde88_lib.pas_toe`; kopie vooraf (niet in git): `backups/ronde88-r124-pagina13-voor-20261202-175453.json`. Status publish gebleven. Niets geklikt.
- **Nieuwe volgorde:** titel, auteursregel en kopafbeelding (ongewijzigd) → inhoudsopgave (ingeklapt op telefoon, plek ongewijzigd) → "Het korte antwoord" → "Twee draadloze modellen met een hoge score in ons eigen model:" met `[rmk_snelkeuze model="M015,M002"]` (advertentieregel 1× erboven, via het thema) → eerlijkheidsblok → "Snel naar ons koopadvies" met de tabel van zes rijen → rest ongewijzigd.
- Het eerlijkheidsblok is hetzelfde `<aside class="rmk-honesty">` (tekst en links ongewijzigd), nu in het hoofdartikel; alleen de omhullende wp:group-opmaak op de oude plek is weg. Controle tegen de kopie: geen woord erbij of weg buiten die opmaak; titel en meta gelijk; elk blok precies 1× en in de gevraagde volgorde.
- **Proef vooraf:** tijdelijk concept #611 (met dezelfde uitgelichte afbeelding; weergave opgehaald, daarna definitief verwijderd). De kopafbeelding zet het thema alleen op de gepubliceerde pagina; voor de meting is de echte `<figure class="rmk-pagehead__media">` uit de live pagina op dezelfde plek gezet. Ter controle gaf dezelfde meetopstelling op de pagina vóór de wijziging 3,36/3,42 (gelijk aan de live meting van ronde 123).
- **Live gemeten** (iPhone 13, 664 px per scherm, vanaf de bovenkant van de pagina inclusief kopafbeelding; cookiekeuze vooraf gezet, winkels afgevangen): korte antwoord 801 px, advertentieregel 1.127, rij M015 1.211, **eerste winkelknop "Bekijk bij bol.com" 1.330–1.374 px: begint op 2,00 schermen, helemaal in beeld op 2,07** (doel 2,5 gehaald; was 3,36/3,42). Eerlijkheidsblok daarna, kopje koopadvies op 1.919. 1440 px: 1,38 schermen. Geen horizontale scroll, 0 JavaScript-fouten. Klikmeting nog op 1.
- LiteSpeed geleegd via de dataroute (71 modellen, ongewijzigd).
- [ ] Mandy: CDN legen.

## Ronde 125 (2 december 2026): /robotmaaier-test-consumentenbond/ (#13): "Kort: …" en snelkeuze bovenaan

Opdracht Mandy. Gerichte wijziging via `scripts/ronde125.py` (`ronde88_lib.pas_toe`); kopie vooraf (niet in git): `backups/ronde88-r125-pagina13-voor-20261202-175934.json`. Status publish gebleven. Niets geklikt (klikmeting nog op 1).
1. Direct onder titel, auteursregel en kopafbeelding een nieuw blok: de vette alinea "Kort: de Consumentenbond testte bij onze controle op 5 oktober 2026 alleen gewone grasmaaiers, geen robotmaaiers. Test-Aankoop en Stiftung Warentest wel. Hieronder twee modellen met een hoge score in ons eigen model; daaronder de uitleg." (letterlijk van Mandy) en `[rmk_snelkeuze model="M015,M002"]`; de advertentieregel zet het thema er één keer boven.
2. Uit het hoofdartikel weg: de regel "Twee draadloze modellen met een hoge score in ons eigen model:" en de snelkeuze. Daarna ongewijzigd: inhoudsopgave, "Het korte antwoord", eerlijkheidsblok, "Snel naar ons koopadvies" met tabel, rest.
- Proef vooraf in tijdelijk concept #613 (met uitgelichte afbeelding; weergave opgehaald, daarna definitief verwijderd). Na `--schrijf`: na terugdraaien van precies deze twee stappen gelijk aan de kopie; titel en meta gelijk; "Kort" 1×, snelkeuze 1×, advertentieregel 1×, "Twee draadloze" 0×.
- **Vet:** `<strong>` werd sitebreed niet vet getoond: body heeft `font-weight: 300` (hoofdthema), `strong` ("bolder") wordt dan 400 (ook "Het korte antwoord." en andere `<strong>` in lopende tekst). Alleen voor de nieuwe alinea `style="font-weight: 700"` gezet (`scripts/ronde125_vet.py`, kopie `backups/ronde88-r125vet-pagina13-voor-20261202-180046.json`); gecontroleerd: gewicht 700. Sitebreed niet aangepast.
- **Live gemeten** (iPhone 13, 664 px per scherm, vanaf de bovenkant inclusief kopafbeelding, winkels afgevangen): alinea "Kort" na de kopafbeelding, advertentieregel 905 px, rij M015 989, **eerste winkelknop "Bekijk bij bol.com" 1.108–1.152 px: begint op 1,67 schermen, helemaal in beeld op 1,73** (was 2,00/2,07). Inhoudsopgave dicht; korte antwoord 1.565. 1440 px: 1,30 schermen. Geen horizontale scroll, 0 JavaScript-fouten. LiteSpeed geleegd (71 modellen, ongewijzigd).
- Ter info (niet aangepast): de pagina zelf zegt in de tabel "zagen we op hun website alleen tests van gewone grasmaaiers"; de nieuwe alinea zegt "testte … alleen gewone grasmaaiers, geen robotmaaiers" (iets stelliger).
- [ ] Mandy: CDN legen; beslissen of `<strong>` sitebreed vet moet (thema-aanpassing).

## Ronde 126 (2 december 2026): /robotmaaier-test-consumentenbond/ (#13), vette alinea "Kort: …" vervangen

Opdracht Mandy. `scripts/ronde126.py` via `ronde88_lib.pas_toe`; kopie vooraf (niet in git): `backups/ronde88-r126-pagina13-voor-20261202-180636.json`. Status publish gebleven; niets geklikt (klikmeting nog op 1).
- "Kort: de Consumentenbond testte bij onze controle op 5 oktober 2026 alleen gewone grasmaaiers, geen robotmaaiers. Test-Aankoop en Stiftung Warentest wel. Hieronder …" → "Kort: op de Consumentenbond-pagina's over robotgrasmaaiers zagen wij bij onze controle op 2 december 2026 geen openbare lijst met geteste robotmaaiers; de testresultaten staan bij hen achter lidmaatschap. Test-Aankoop en Stiftung Warentest tonen wel openbare informatie over robotmaaiers. Hieronder twee modellen met een hoge score in ons eigen model; daaronder de uitleg." (tekst van Mandy, letterlijk; de controle van 2 december is door Mandy gedaan, niet door Claude). Vette opmaak ongewijzigd.
- Controle: opgeslagen inhoud nieuwe zin 1×, oude 0×, nog in de vette alinea; verder gelijk aan de kopie; titel en meta gelijk. Live (cache omzeild): nieuwe zin 1×, oude 0×. LiteSpeed geleegd (71 modellen, ongewijzigd).
- Ter info (niet aangepast): eerlijkheidsblok en tabel noemen nog de controle van 5 oktober 2026 ("zagen we op hun website alleen tests van gewone grasmaaiers").
- [ ] Mandy: CDN legen.

## Ronde 127 (2 december 2026): winkelgegevens M067/M068 (Excel v3); consumentenbond-pagina; snelkeuze op Stihl en Husqvarna

Aangeleverd: `robotmaaierkompas_modeldata_v3.xlsx` (SHA-256 `f63fdf38…8c38`, niet in de repository). Niets geklikt (klikmeting nog op 1).

### 1. Winkelgegevens M067 en M068 (live modelgegevens)
- `scripts/ronde127_winkels.py` (zelfde omzetting als `excel_naar_json.py`: `bol_velden`, `amazon_velden`). **Bol-titels bevatten het modelnummer:** M067 "Husqvarna Automower® 312V" (312V), M068 "HUSQVARNA Automower® Aspire R6V – …" (Aspire R6V).
- M067: `ean` 7333377776029, `bol` {product_url …/husqvarna-automower-312v/9300000331636553/, afbeelding 550x506}. Geen Amazon (blad: niet op Amazon.nl), geen Coolblue.
- M068: `ean` 7333377783669, `bol` {product_url …/9300000265648048/, afbeelding 550x552}, `amazon` {asin B0GMGZT5Q4, **knop true**}. Het blad Amazon zegt "Knop: nog niet beslist (Mandy kiest)"; Mandy koos in de opdracht "Bol en Amazon". Let op: de standaardaanbieding op Amazon is van een partner (avantrado.shop), niet van Amazon zelf (bij M050 was dat de reden voor géén knop, `AMAZON_UITGESLOTEN`).
- Alleen ean/bol/amazon van M067 en M068 veranderd (gecontroleerd), kopie vooraf `backups/modellen-voor-ronde127-20261202-182217.json` (niet in git); live na opslaan gelijk aan bedoeld (71 modellen). Bol-ronde direct gestart: M067 ok (1.350 euro, partner Mestenmaker), M068 ok (1.099 euro, partner avantrado.shop). Live op /husqvarna-robotmaaier/: 312V Bol-knop; Aspire R6V Bol- en Amazon-knop; rel="sponsored nofollow"; advertentieregel 1×.

### 2. /robotmaaier-test-consumentenbond/ (#13): `scripts/ronde127_cb.py`, kopie `backups/ronde88-r127-pagina13-voor-20261202-182248.json`
- Vette alinea, eerste zin → "Kort: op de Consumentenbond-pagina over robotgrasmaaiers stonden bij onze controle op 2 december 2026 alleen gewone grasmaaiers, geen robotmaaiers." (rest gelijk). Tabelrij Consumentenbond → "Bij onze controle op 5 oktober en 2 december 2026 zagen we op hun website alleen tests van gewone grasmaaiers". Beide: nieuw 1×, oud 0×.
- **Niet gedaan (voorgelegd):** een kopje "Wat vonden we bij de Consumentenbond?" bestaat niet op de pagina. "5 oktober 2026" bij de Consumentenbond staat in: kopje "Wat is de beste robotmaaier volgens de Consumentenbond?" ("Op 5 oktober 2026 konden we op consumentenbond.nl geen robotmaaiertest vinden, …"), FAQ "Heeft de Consumentenbond een robotmaaier test?" ("Wij konden bij onze controle op 5 oktober 2026 …") en de bronnenlijst (Consumentenbond: grasmaaiers, "bekeken op 5 oktober 2026"). Het eerlijkheidsblok zegt "Gebaseerd op openbare pagina's van de genoemde organisaties, bekeken op 5 oktober 2026." (alle drie organisaties, niet alleen de Consumentenbond). Ook de auteursregel heeft "bijgewerkt op 5 oktober 2026" in de inhoud (het thema toont de wijzigingsdatum).

### 3. Snelkeuze op /stihl-robotmaaier/ (#22) en /husqvarna-robotmaaier/ (#20): `scripts/ronde127_merk.py`
- Direct onder de eerste alinea ("Het korte antwoord"): "Een alternatief dat je direct kunt bestellen:" en `[rmk_snelkeuze model="M015,M002"]`. Proef in tijdelijke concepten #618 en #619 (daarna definitief verwijderd). Kopieën: `backups/ronde88-r127-stihl-robotmaaier-pagina22-voor-20261202-182331.json`, `backups/ronde88-r127-husqvarna-robotmaaier-pagina20-voor-20261202-182337.json`. Zonder de regel gelijk aan de kopie; titel en meta gelijk; status publish.
- **Live gemeten** (iPhone 13, 664 px per scherm, vanaf de bovenkant; deze twee pagina's hebben geen kopafbeelding; niets geklikt): **Stihl: eerste winkelknop (Bol, M015) begint op 1,73, helemaal in beeld op 1,80 schermen. Husqvarna: 2,10 / 2,17.** 1440 px: Stihl 0,96, Husqvarna 1,05. Advertentieregel 1× per pagina, boven de snelkeuze. Consumentenbond na de wijziging van vandaag: 1,75 / 1,82. Geen horizontale scroll, 0 JavaScript-fouten.
- LiteSpeed geleegd via de dataroute (71 modellen).
- [ ] Mandy: beslissen over punt 2 (welke plekken "en opnieuw op 2 december 2026" krijgen); CDN legen.

## Ronde 128 (2 december 2026): consumentenbond-pagina tweede controle vermeld; Amazon-knop M068 uit

Opdracht Mandy. Niets geklikt (klikmeting nog op 1).
### 1. /robotmaaier-test-consumentenbond/ (#13): `scripts/ronde128_cb.py`, kopie `backups/ronde88-r128-pagina13-voor-20261202-183319.json`
- (a) "Wat is de beste robotmaaier volgens de Consumentenbond?": "Op 5 oktober 2026 konden we …" → "Op 5 oktober en opnieuw op 2 december 2026 konden we …".
- (b) FAQ "Heeft de Consumentenbond een robotmaaier test?": "… op 5 oktober 2026 alleen tests …" → "… op 5 oktober en opnieuw op 2 december 2026 alleen tests …".
- (c) Bronregel "Consumentenbond: grasmaaiers": "bekeken op 5 oktober 2026" → "bekeken op 5 oktober en 2 december 2026".
- (d) Eerlijkheidsblok: "bekeken op 5 oktober 2026." → "bekeken op 5 oktober 2026 (de Consumentenbond ook op 2 december 2026)."
- Opgeslagen en live (cache omzeild): elke nieuwe zin 1×, elke oude 0×; status publish.
### 2. Amazon-knop M068 (Husqvarna Automower Aspire R6V) uit: `scripts/ronde128_amazon.py`
- Alleen `amazon.knop` true → false (ASIN B0GMGZT5Q4 blijft, zoals bij M050); Bol-gegevens van M067 en M068 ongewijzigd. Gecontroleerd: enige verschil M068.amazon. Kopie `backups/modellen-voor-ronde128-20261202-183335.json` (niet in git); live gelijk aan bedoeld; LiteSpeed geleegd via de dataroute (71 modellen).
- Live /husqvarna-robotmaaier/: Aspire R6V en 312V elk alleen de Bol-knop, geen Amazon-link meer op de pagina; advertentieregel 1×.
- `scripts/excel_naar_json.py`: M068 toegevoegd aan `AMAZON_UITGESLOTEN` (reden: partner avantrado.shop, besluit Mandy 2-12-2026), zodat een volgende import de knop niet terugzet. In het thema (`rmk_amazon_uitgesloten()` in `inc/amazon.php`) staat alleen M050; M068 toevoegen vraagt een nieuwe thema-zip (niet gedaan).
- [ ] Mandy: CDN legen.

## Ronde 129 (2 december 2026): thema 1.3.20, patroon mesjesknop (niet geüpload); blok mesjes klaargezet

Opdracht Mandy. Aangeleverd: `mesjes-koopblok.md` (kopie `scripts/ronde129/mesjes-koopblok.md`) en `robotmaaierkompas_modeldata_v4.xlsx` (SHA-256 `75e01c11…3ed0`, niet in de repository). **Live niets gewijzigd.**
- **Eerdere versie vastgelegd:** 1.3.19 = git-commit 4684ada; kopie `backups/robotmaaierkompas-child-1.3.19-4684ada.zip` (niet in git), SHA-256 `732a03887ff3f9e492a09d6916285e5fd0fded200c5ad7bd67a18333c67ff601`.
- **Product-ID's tegen het blad Mesjes** (v3 én v4, beide 297 rijen; de opdracht noemde v3, aangeleverd was v4): alle 9 gevonden, winkel en aantal kloppen met de md: Bol 9300000129723346 (9, bol zelf), Bol 9300000030166017 (6, partner), Amazon B0C8G2THPV (6, partner K6 Marketplace), B0BVBY8TXY (45, partner avantrado.shop), B06WP6YRKS (12, Amazon zelf), B0DW9FV7HV (12, Amazon zelf), B0HCNML85S (12, partner), B0DTY9CBKN (27, partner), Bol 9300000284868542 (12, partner Mow-robotics). Alle "origineel"; geen afwijkingen. Ter info: vijf Amazon-sets en twee Bol-sets worden door een partner verkocht (bij de modelknoppen M050 en M068 was dat reden voor géén Amazon-knop; hier niet toegepast, de md vraagt de knoppen).
- **Nieuw `inc/mesjesknop.php`:** shortcode `[rmk_mesjesknop winkel="bol|amazon" id="…"]` (md: `{{mesjesknop …}}`): één knop "Bekijk bij bol.com" of "Bekijk bij Amazon", zonder prijs of afbeelding, rel="sponsored nofollow". Bol via `rmk_bol_link()` (s=1549381, f=api, subid = paginanaam; productpagina uit het register `rmk_mesjes_register()`, overgenomen uit het blad Mesjes), Amazon `https://www.amazon.nl/dp/<ASIN>?tag=robotmaaier-21`. Alleen producten uit het register (de 9 uit de md) en alleen met de bestaande schakelaars. Advertentieregel één keer per blok (tabel of alinea met mesjesknoppen, the_content 26); de algemene regel voor modelknoppen (inc/bol.php) ongewijzigd.
- **Klikmeting:** `klik.js` (versie 1.3.20) stuurt bij een mesjesknop `{"w": winkel, "m": product-ID, "p": pad}`; `inc/klikmeting.php` accepteert naast bestaande modellen ook producten uit het register bij precies die winkel (product-ID in de kolom model); dagmaximum 5.000 ongewijzigd. Toegangsregel (alleen POST /klik open) ongewijzigd.
- `functions.php`, `css/rmk-snelkeuze.css` (knopjes in de tabelcel), `style.css` 1.3.20, README. rmk.js en `RMK_VER` ongewijzigd.
- **Tests:** nieuw `tests/mesjesknop-test.py` (echte themacode via `tests/thema-paginas.php`, nu ook met `inc/mesjesknop.php`): **21 OK** (9 knoppen in volgorde, elke Bol-link met site-ID, subid en juiste productpagina, elke Amazon-link met tag, geen prijs of afbeelding, advertentieregel 1× direct boven de tabel, per blok één regel, ook na een productkaart, onbekend product/verkeerde winkel/Coolblue geen knop, zonder schakelaars niets). `tests/klikmeting-test.php` uitgebreid (+12: mesjes geteld met product-ID als sleutel, verkeerde winkel/onbekend/model-ASIN geweigerd, dagmaximum ook voor mesjes): alles OK. **Alle 35 gepubliceerde pagina's, 1.3.19 tegen 1.3.20, zonder en met schakelaars: 35 van 35 byte voor byte gelijk**, 0 HTTP-verzoeken. snelkeuze, bol, score, amazon, status, bewaking, klik-toegang: OK.
- **Browser** (lokaal: /robotmaaier-mesjes/ met het blok, weergegeven door 1.3.20, in de live omhulling met de nieuwe CSS en klik.js; winkels afgevangen, niets bij een winkel aangekomen): 9 knoppen; testklik op een Bol- en een Amazon-mesjesknop geeft `{"w":"bol","m":"9300000129723346",…}` en `{"w":"amazon","m":"B0C8G2THPV",…}`, navigatie naar precies de ongewijzigde link. iPhone 13: eerste knop verticaal op 2,33 schermen (helemaal 2,39), **maar horizontaal buiten beeld**: de tabel is 894 px breed in een vak van 349 px, de kolom "Kopen" staat rechts (x 728–894) en is pas te zien na opzij schuiven. 1440 px: 1,15 schermen, geheel zichtbaar. Geen horizontale scroll van de pagina, 0 JavaScript-fouten.
- **Zip:** `robotmaaierkompas-child.zip` (niet in git), 121 items, SHA-256 `ff83fb4637eecb6424027d10de17160fae452a3ad30df911e8032e84576e87f8`.
- **Klaargezet:** `scripts/ronde129_mesjes.py` (md → HTML, blok onder "Het korte antwoord" op #236; weigert zolang het thema ouder is dan 1.3.20; getest).
- [ ] Mandy: 1.3.20 uploaden, caches legen, seintje. Beslissen over de tabel op telefoons (knoppen buiten beeld).

## Ronde 129 vervolg (2 december 2026): 1.3.20 live; blok "Originele mesjes kopen" op /robotmaaier-mesjes/ (#236)

Mandy: 1.3.20 geüpload. Actief thema **1.3.20**, `klik.js?ver=1.3.20`. Niets geklikt (klikmeting nog op 1).
- Proef in tijdelijk concept #624 (9 knoppen, advertentieregel 1×; daarna definitief verwijderd; in het concept was de Bol-subid "onbekend" omdat een tijdelijk concept geen paginanaam heeft, live wel goed).
- **Geplaatst** met `scripts/ronde129_mesjes.py --schrijf` (`ronde88_lib.pas_toe`), direct onder "Het korte antwoord". Kopie vooraf (niet in git): `backups/ronde88-r129-pagina236-voor-20261202-185410.json`. Zonder het blok gelijk aan de kopie; titel en meta gelijk; status publish. Tekst van het blok letterlijk uit de md.
- **Live** (cache omzeild): 9 knoppen in de volgorde van de md, alle `rel="sponsored nofollow"`; Bol (3×) partnerlink s=1549381, f=api, **subid=robotmaaier-mesjes**; Amazon (6×) `amazon.nl/dp/<ASIN>?tag=robotmaaier-21`; advertentieregel 1×, boven de tabel; geen shortcode zichtbaar.
- **Live gemeten** (iPhone 13, 390×664, vanaf de bovenkant; deze pagina heeft geen kopafbeelding): eerste knop "Bekijk bij bol.com" verticaal op **2,38 schermen (helemaal 2,45)**, maar **horizontaal buiten beeld** (x 728–894 in een tabel van 894 px in een vak van 349 px; pas zichtbaar na opzij schuiven van de tabel). 1440 px: 1,17 schermen, in beeld. Geen horizontale scroll van de pagina, 0 JavaScript-fouten. LiteSpeed geleegd (71 modellen, ongewijzigd).
- [ ] Mandy: beslissen over de tabel op telefoons (kaartweergave of kolom "Kopen" naar voren); CDN legen.

## Ronde 130 (2 december 2026): /robotmaaier-mesjes/ (#236), blok "Originele mesjes kopen" vervangen door versie 1

Opdracht Mandy; `mesjes-koopblok_1.md` (kopie `scripts/ronde129/mesjes-koopblok_1.md`). `scripts/ronde130_mesjes.py` via `ronde88_lib.pas_toe`; kopie vooraf (niet in git): `backups/ronde88-r130-pagina236-voor-20261202-185844.json`. Niets geklikt (klikmeting nog op 1).
- Alleen twee delen vervangen (zelfde omzetting als ronde 129): de uitlegalinea (extra zin "De meeste sets worden verkocht door een partnerwinkel van Bol of Amazon, niet door het platform zelf.") en de tabel (vier kolommen: Merk en set, Kopen, Aantal, Geschikt voor volgens de winkel). Kop en slotalinea gecontroleerd gelijk. Vooraf gecontroleerd: dezelfde 9 productnummers in dezelfde volgorde.
- Controle: nieuw 1×, oud 0×; na terugdraaien van precies deze twee delen gelijk aan de kopie; titel en meta gelijk; status publish. Live: 9 knoppen in dezelfde volgorde (bol 9300000129723346, bol 9300000030166017, amazon B0C8G2THPV, B0BVBY8TXY, B06WP6YRKS, B0DW9FV7HV, B0HCNML85S, B0DTY9CBKN, bol 9300000284868542), advertentieregel 1× direct boven de tabel, Bol-subid robotmaaier-mesjes, nieuwe zin 1×.
- **Live gemeten** (390 × 664 px, vanaf de bovenkant; geen kopafbeelding): eerste knop "Bekijk bij bol.com" begint op **2,51 schermen (helemaal 2,57)**; horizontaal x 237–403: **grotendeels zichtbaar en aan te tikken zonder opzij te schuiven, maar de rechterkant valt ongeveer 33 px buiten het tabelvak** ("Bekijk bij bol.co…"); tabel 797 px breed in een vak van 349 px. (Vorige versie: x 728–894, volledig buiten beeld.) 1440 px: 1,20 schermen, volledig zichtbaar. Geen horizontale scroll van de pagina, 0 JavaScript-fouten. LiteSpeed geleegd (71 modellen).
- [ ] Mandy: CDN legen; beslissen of de knop helemaal in beeld moet (bijvoorbeeld smallere eerste kolom of kaartweergave op telefoons).

## Ronde 131 (2 december 2026): /robotmaaier-mesjes/ (#236), tabel "Originele mesjes kopen" vervangen (versie 2)

Opdracht Mandy; `mesjes-koopblok_2.md` (kopie `scripts/ronde129/mesjes-koopblok_2.md`). `scripts/ronde131_mesjes.py` via `ronde88_lib.pas_toe`; kopie vooraf (niet in git): `backups/ronde88-r131-pagina236-voor-20261202-191705.json`. Niets geklikt (klikmeting nog op 1).
- Alleen de tabel vervangen: kolommen Merk (korte naam), Kopen, Aantal, "Set en geschikt voor volgens de winkel". Vooraf gecontroleerd: kop, uitlegalinea en "Wat we niet hebben opgenomen" in versie 2 gelijk aan wat live stond (versie 1); dezelfde 9 productnummers in dezelfde volgorde.
- Controle: tabel nieuw 1×, oud 0×; kop, uitleg, slotalinea elk 1×; na terugdraaien van precies de tabel gelijk aan de kopie; titel en meta gelijk; status publish. Live: 9 knoppen in dezelfde volgorde en met dezelfde productnummers; advertentieregel 1× direct boven de tabel; Bol-subid robotmaaier-mesjes.
- **Live gemeten** (390 × 664 px, vanaf de bovenkant, geen kopafbeelding): eerste knop "Bekijk bij bol.com" begint op **2,49 schermen (helemaal 2,55)**. **Alle 9 knoppen ("Bekijk bij bol.com" en "Bekijk bij Amazon") helemaal zichtbaar zonder opzij te schuiven**: x 148–315 in een tabelvak tot 371 px. De kolommen Aantal en "Set en geschikt voor" vallen rechts buiten beeld (tabel 762 px in 349 px; opzij schuiven nodig om die te lezen). 1440 px: 1,19 schermen, alles zichtbaar. Geen horizontale scroll van de pagina, 0 JavaScript-fouten. LiteSpeed geleegd (71 modellen).
- [ ] Mandy: CDN legen.

## Ronde 132 (3 december 2026): maandcontrole december, deel 1 (zonder thema-zip)

Opdracht Mandy. Geen scores, rangposities of app-ratings gewijzigd. Niets geklikt. **Excel v5 niet aangeleverd** (niet in de omgeving; op Google Drive alleen `robotmaaierkompas_modeldata_v1` van 5 oktober).

### 1. Amazon-knop weg bij M004, M005, M007, M059, M048, M050 (`scripts/ronde132_amazon.py`)
- De knop komt uit `amazon.knop` in de modelgegevens (kaarten én snelkeuze), dus één wijziging voor alle pagina's. Alleen `knop` true → false bij M004, M005, M007, M048, M059; M050 stond al op false (ronde 74). ASIN's, Bol, Coolblue en al het andere ongewijzigd (gecontroleerd). Kopie `backups/modellen-voor-ronde132-20261203-114742.json` (niet in git); live gelijk aan bedoeld; LiteSpeed geleegd.
- `scripts/excel_naar_json.py`: de vijf toegevoegd aan `AMAZON_UITGESLOTEN`, zodat een volgende import de knop niet terugzet. In het thema (`rmk_amazon_uitgesloten()`) staat alleen M050 (nieuwe zip nodig, niet gedaan).
- Live weg (cache omzeild): beste-robotmaaier M005; zonder-draad M059, M005, M004; grote tuin M059; Mova/Dreame M059, M004, M005; Eufy M007; RTK M059; diefstal M059; GPS M059; stilste M059, M004; regen M059. M048 had nergens een kaart. Bol- en Coolblue-regels per pagina gelijk aan vooraf; advertentieregel 1× per pagina. Kaart M059 heeft nu overal alleen "Bekijk de actuele prijs" (fabrikant).
- Snelkeuze: alleen op #13, #20, #22, alle drie `M015,M002`; geen van de zes modellen erin, dus niets opnieuw samengesteld.

### 2 en 3. /stihl-robotmaaier/ (#22): `scripts/ronde132_stihl.py`, kopie `backups/ronde88-r132-stihl-pagina22-voor-20261203-114902.json`
- Tabel iMOW 3 EVO: "56 gemeten (58 gegarandeerd)" → "58 gegarandeerd (56 gemeten)". **iMOW 4 en 4 EVO niet gewijzigd** ("56 gemeten"): Excel v5 ontbreekt. iMOW 3 (rij erboven) staat nog als "56 gemeten (58 gegarandeerd)" (niet gevraagd).
- Na "Waarom deze" van de iMOW 3 (M026): "Beschikbaarheid: Stihl toont de iMOW 3 niet meer in zijn assortiment. Of je hem nog kunt kopen, verschilt per dealer." Productbox blijft. (stihl.nl hier niet bereikbaar; constatering van Mandy.)
- Na terugdraaien gelijk aan de kopie; titel, meta, status gelijk; live elk 1×.

### 4. Inventaris (alleen gelezen): zie bericht aan Mandy van 3 december.

### Meting (Chromium, iPhone 13, 390 × 664 px, vanaf de bovenkant, winkels afgevangen)
- /mova-dreame-robotmaaier/: geen snelkeuze; eerste winkelknop was Amazon M059 op 10,38 schermen, nu Bol M004 op **15,04 (helemaal 15,10)**.
- /robotmaaier-zonder-draad/: geen snelkeuze; eerste winkelknop Bol M015 op **21,92 (21,98)**, ongewijzigd.
- /stihl-robotmaaier/: snelkeuze, eerste knop 1,73 (1,80), ongewijzigd. Geen horizontale scroll, 0 JavaScript-fouten.
- [ ] Mandy: CDN legen; Excel v5 aanleveren voor iMOW 4/4 EVO; beslissen over snelkeuze op Mova/Dreame en zonder draad.

## Ronde 133 (3 december 2026): maandcontrole december, deel 2 (scores, app-ratings, M015, kleine tuin, Stihl, snelkeuze)

Bron voor alle getallen: `robotmaaierkompas_modeldata_v6.xlsx` (SHA-256 `ce4e3618…f2d7`, niet in de repository), omgezet met `python3 scripts/excel_naar_json.py v6.xlsx --uit <omzetting.json>`. Elk script: proefdraai zonder `--schrijf`, kopie vooraf in `backups/` (niet in git), elke zoektekst precies 1×, pagina sinds het lezen ongewijzigd, na opslaan nagelezen (status, titel, meta gelijk). Gedeelde hulp: `scripts/ronde133_lib.py` (score zoals `inc/score.php`; Python- en PHP-score gecontroleerd: 0 verschillen, live en v6). Niets geklikt.

### 1. Scores en rangposities: `scripts/ronde133_scores.py --v6 <omzetting.json>` + `scripts/ronde133_scores_modelteksten.py`
- Modelgegevens: alleen `specs.app_rating` en `scores.app` (44 velden; gecontroleerd dat alleen het app-onderdeel verschilt). Scores die veranderen: M001 75,9→74,1; M002 92,7→90,9; M006/M007 63,2→61,4; M008 78,6→82,3; M015 96,4→94,5; M016 92,7→90,9; M052/M053 62,3→60,5; M056/M057 84,1→85,9. M069 (430V) blijft 96,4, M070 (450V) 94,5.
- Pagina's (getal alleen vervangen als het bij de oude waarde van dát model hoort; rij- of zinscontext): #10 (3), #11 (kaartvolgorde), #12 (tabelvolgorde), #15 (12, waaronder de zin "De hoogste functiescore heeft de Husqvarna Automower 430V NERA (96,4), gevolgd door de Husqvarna 450V NERA en de Navimow i210 LiDAR Pro (beide 94,5)", tabel- en kaartvolgorde), #16 (9, Q105 85,9 nu boven R6V 84,5), #264 (4), #351 (3, Dreame boven Mova 800/1200 in tabel en kaarten), #366 (6), #470 ("een van de hoogste functiescores (94,5)"), #489 (idem), #531 (8), #559 (1), #574 (8). Tabellen alleen opnieuw gesorteerd als ze vóór v6 aflopend op score stonden.
- Laten staan: #461 "96,4 tegenover 78,6 voor de beste Gardena" (430V en Gardena sense: beide nog juist).
- Aanvulling: in de analyse (productbox) stond de eigen score nog oud: M002 (92,7→90,9), M056 en M057 (84,1→85,9); ook in `scripts/modellen_analyse.json`.

### 2. App-ratings in de tekst: `scripts/ronde133_apps.py`
- v6 Bronnen "App-rating (ververst)" 03-12 (per app, laagste winkel met ≥ 50 beoordelingen): Navimow 4,46; MOVAhome 3,21 (Google Play; App Store 7 beoordelingen telt niet); Anker eufy 3,96; Dreamehome 4,70 (beide winkels); ECOVACS 4,31; Automower Connect 4,42; GARDENA smart system 4,49; GARDENA Bluetooth 4,37; MY iMOW 2,42 (Google Play; App Store NL 4,49); Worx Landroid 2,63; Roborock 4,65.
- Pagina's: #10 Dreame 3,87→4,70; #16 Worx 2,64→2,63; #22 "2,5 in Google Play (4,49 in de App Store)" → 2,42 / 4,49 (MY iMOW, v6); #24 2,64→2,63 (de afgeronde "2,6 van de 5" blijft: klopt nog); #351 "MOVAhome 2,9, Dreamehome 3,9" → 3,21 / 4,70 (beide Google Play, v6); #366 "ongeveer 4,1" → 3,96; #461 Automower Connect 4,39→4,42; #508 rij "Hoe goed is de app?" nu oplopend met datum: Stihl iMOW 2,42, Worx 2,63, Mova 3,21, Eufy 3,96, Gardena Bluetooth 4,37, Husqvarna 4,42, Navimow 4,46, Gardena sense en free 4,49, Roborock 4,65, Dreame 4,70 (Roborock apart van Gardena: 4,65); bronnenkop "App-ratings (ververst op 3 december 2026)", 19 brondata → 3 december 2026, plus twee bronnen GARDENA Bluetooth-app (App Store id1532203338, Google Play).
- Modelteksten (19 velden, ook `modellen_teksten.json`/`modellen_analyse.json`): M004/M005/M059/M060/M064 2,9→3,21 (M004/M005 "uit ruim 1.100" → "ruim 1.300 beoordelingen", v6: 1.362); M008 minpunt "App-rating 3,87 (…)" → "De app (4,70) dient ook voor andere Dreame-apparaten", analyse 3,87→4,70; M026/M027 2,5→2,42; M046/M047 2,64→2,63; M056 4,47→4,65; M058 analyse (4,33)→(4,31). M055/M071/M072 (4,49) ongewijzigd.

### 3. M015 uitlopend: `scripts/ronde133_m015.py`
- Modelgegevens M015: `bol` null (EAN blijft), `coolblue` weg, `beschikbaarheid` "uitlopend"; analyse begint met "Uitlopend: nog bij enkele winkels te koop, Coolblue levert hem niet meer. De opvolger, de H5 Pro, wordt begin 2027 verwacht." en "staat dit model bovenaan" → "hoort dit model bij de hoogste" (430V 96,4 is hoger).
- `scripts/excel_naar_json.py`: `BOL_UITGESLOTEN`, `COOLBLUE_UITGESLOTEN` en `BESCHIKBAARHEID_BESLUIT` voor M015 (getest op v6: bol null, geen coolblue, uitlopend).
- Snelkeuze #13, #20, #22: `model="M015,M002"` → `model="M002"` (M003 uitverkocht; M002 Bol, verkoper bol.com, 899). #13: "Hieronder twee modellen" → "Hieronder een model".
- #10: zin bij M015 "de hoogste functiescore in onze selectie" → "een van de hoogste functiescores"; keuzetabel weer aflopend: 430V 96,4 > i210 LiDAR Pro 94,5 > i206 90,9 > Mova 1000 AWD 87,3 > Dreame 82,3 > Mova 1200 80,5 > Ecovacs 79,5 > Gardena 60,9.
- **Niet gedaan (voorgelegd):** "Onze keuze" voor de tuin tot 1.000 m² met veel obstakels (#10) en de tekst op #264. Volgens v6 heeft geen LiDAR-model tot 1.000 m² een leverbare Bol- of Coolblue-knop: M004 Mova 800 (v6: Bol niet leverbaar, Coolblue uitverkocht; de Bol-ronde van de site vond op 3-12 wel een partneraanbod), M060 Mova 1000 AWD (geen winkel), M064 ViAX 500 (alleen Amazon). M005 (1.200 m²) en M008 (2.000 m²) staan al als keuze op #10. M015 blijft in tabellen en vergelijkingen.

### 4. Kleine tuin (#16) zonder M026: `scripts/ronde133_kleine_tuin.py`
- Weg: tabelrij Stihl iMOW 3, bronnenblok iMOW 3 (16 bronnen). Tekst: vijftien → veertien modellen, vier → drie met draad, "Stihl iMOW 3 of Worx" → "Stihl iMOW 3 EVO of Worx", installatiekit bij de iMOW 3 EVO (87 euro), FAQ draad, "Niet opgenomen" noemt de iMOW 3. Titel, H1 en metabeschrijving: 15 → 14 modellen. Kopie `backups/ronde133-kleinetuin-pagina16-voor-20261203-121640.json`.
- Volgorde modeltabel klopt met v6: i205 90,9 = i206 90,9 > Q105 85,9 > R6V 84,5 > sense 600/400 78,6 > ViAX 500 75,9 > WR303E 72,3 > ViAX 250 68,6 > C15 60,5 > iMOW 3 EVO 55,0 > 305 52,7 > WR165E (niet beoordeeld).

### 5. Stihl (#22): `scripts/ronde133_stihl.py`
- v6: gegarandeerd 58 dB(A), gemeten 56, voor M026 (handleiding iMOW 3.0/4.0, 0458-074, par. 23.8), M028 iMOW 4 (zelfde handleiding) en M029 iMOW 4 EVO (handleiding 3.0 EVO/4.0 EVO, 0458-075, par. 23.8, zelfde bron als de iMOW 3 EVO). iMOW 3, iMOW 4 en iMOW 4 EVO → "58 gegarandeerd (56 gemeten)".
- Niet toegepast: v6 `geluid_dba` 58 (was 56) voor M026–M029 in de modelgegevens; dat verandert het geluidsonderdeel van de score en viel buiten de opdracht.

### 6. Snelkeuze bovenaan: `scripts/ronde133_snelkeuze.py` (proef in tijdelijke concepten #656/#657, verwijderd)
- Opbouw zoals de Stihl-pagina, bovenaan de inhoud: "Het korte antwoord." + één antwoordzin, dan `[rmk_snelkeuze]`, dan de bestaande uitleg (zonder label).
- #351: `model="M008,M004"` (Dreame A1 Pro: Coolblue op voorraad + Amazon; Mova LiDAX Ultra 800: Bol, partner VERKTER, volgens de Bol-ronde van de site op 3-12 08:15; v6 zegt "niet leverbaar"). Volgorde op score.
- #11: `model="M002,M056"`: M069, M015, M070, M010, M059, M060 hebben geen Bol/Coolblue-knop, M016 alleen Amazon. M002 (Bol, bol.com) en M056 Roborock Q105 (Coolblue op voorraad, Bol partner).
- Gerenderd gecontroleerd: elke snelkeuzerij heeft een knop; advertentieregel 1× boven het blok.

### 7. Controle
- Gemeten (iPhone 13, 390 × 664, niets geklikt, 0 winkelverzoeken, 0 JavaScript-fouten, geen horizontale scroll): /mova-dreame-robotmaaier/ eerste knop (Coolblue, M008) 1,56 / helemaal in beeld 1,63 schermen (was 15,04); /robotmaaier-zonder-draad/ eerste knop (Bol, M002) 2,10 / 2,16 (was 21,92); /beste-robotmaaier/ eerste knop (Bol, M002) 5,50 / 5,56 (geen snelkeuze, niet gevraagd).
- "3,87" en "92,7": nergens meer op de 35 gepubliceerde pagina's of in de modelgegevens. "96,4": alleen nog bij de Husqvarna Automower 430V NERA (#10, #15, #20, #461, #470, #508, #531, #559, #574; modeltekst M069): klopt.
- LiteSpeed geleegd via de dataroute. [ ] Mandy: CDN legen (hPanel > Prestaties > CDN); beslissen over de vervanger van M015 als "Onze keuze" op #10 en in de tekst van #264.

## Ronde 134 (3 december 2026): maandcontrole december, deel 3

Bron: `robotmaaierkompas_modeldata_v7.xlsx` (SHA-256 `f377a0b4…46d5`, niet in de repository), omgezet met `excel_naar_json.py`. Zelfde werkwijze als ronde 133 (proefdraai, kopie vooraf in `backups/`, zoektekst precies 1×, nalezen). Niets geklikt.

1. **"Onze keuze" tuin tot 1.000 m² met veel obstakels (#10): `scripts/ronde134_beste_keuze.py`.** M005 eerst in de rij: Bol-knop echt (v7 Maandcontrole: op voorraad, partner quadcopter-shop, 949; Bol-ronde site "ok"). Kop → "Tuin tot 1.000 m² met veel obstakels: Mova LiDAX Ultra 1200"; tabelrij → Mova LiDAX Ultra 1200, 80,5 (tabel weer aflopend); kaart M015 → kaart M005 (id `p-mova-lidax-ultra-1200-tot-1000`, Bol-knop gecontroleerd in de live HTML); nieuwe "Waarom deze" (tot 1.200 m² en 45%, link-module voor GPS, de i210 LiDAR Pro loopt uit). Intro "acht modellen" → "zeven modellen voor acht situaties" (M005 staat nu twee keer). Bronnenblok i210 LiDAR Pro weg (5 bronnen).
2. **/segway-navimow-robotmaaier/ (#264): `scripts/ronde134_navimow.py`.** v7: i206 AWD tot 600 m², dus niet geschikt voor 1.000 m². Best geschikt Navimow-model met knop: i220 LiDAR Pro (LiDAR, tot 2.000 m², Bol, verkoper bol.com, 2.119). Zin: "Voor een tuin van 1.000 m² met veel obstakels is de i220 LiDAR Pro (tot 2.000 m²) nu het passende model, want de i210 LiDAR Pro loopt uit." Keuzetabel en kaart van de i210 Pro op #264 ongewijzigd.
3. **Productbox M015: `scripts/ronde134_m015_tekst.py`.** "De opvolger, de H5 Pro, …" → "Het eerstvolgende nieuwe Navimow-model, de H5 Pro, wordt begin 2027 verwacht." (ook `modellen_analyse.json`). "H5" als opvolger: nergens meer (modelgegevens en 35 pagina's).
4. **Geluid iMOW 3/4/4 EVO: `scripts/ronde134_stihl_geluid.py`.** `specs.geluid_dba` M026, M028, M029 56 → 58 (v7, met bron en datum). Geluidsscore: v7-klassen (tot 55 = 8, tot 60 = 6): 56 en 58 beide 6; opgeslagen geluidsscore gelijk aan v7; eindscore M026 50,5 blijft, M028/M029 hebben geen score. Toegepast. Niet gevraagd en niet gedaan: M027 (iMOW 3 EVO) staat live nog op 56, v7 zegt 58.
5. **/robotmaaier-zonder-draad/ (#11): `scripts/ronde134_zonder_draad.py`.** H1 → "Robotmaaier zonder draad (2026)" (paginatitel en meta-titel ongewijzigd); antwoordzin → "De twee best scorende modellen zonder draad die je bij bol.com of Coolblue kunt bestellen:". Vooraf gesimuleerd in de live pagina. Eerste knop 2,10 → 1,85.
6. **Snelkeuze /beste-robotmaaier/ (#10): `scripts/ronde134_beste_snelkeuze.py`.** Automatisch gekozen op score met echte knop (Bol-ronde/Coolblue-feed van de site), bij voorkeur twee merken: M002 Navimow i206 AWD (90,9, Bol) en M056 Roborock RockNeo Q105 (85,9, Coolblue en Bol). Hoger maar zonder knop: M069, M015, M070, M016, M010, M059, M060.
7. **Overzicht** (iPhone 13, 390 × 664, alle 35 gepubliceerde pagina's, 0 winkelverzoeken, 0 JavaScript-fouten, geen horizontale scroll): zie het rapport aan Mandy; geen knop op /robotmaaier-kopen-waar-op-letten/, /robotmaaier-test-vergelijking/, /robotmaaier-zonder-grensdraad/, /robotmaaier-kosten/, de homepage en de 9 vaste pagina's. Partnerklikken laatste 3 dagen (`/rmk/v1/klikken?dagen=3`): 1 klik (bol.com, M002, /beste-robotmaaier/, 2-12 12:31, de testklik); de klikmeting telt klikken, geen sessies.
- Schermen: /beste-robotmaaier/ 1,43 (1,50); /robotmaaier-zonder-draad/ 1,85 (1,91); /mova-dreame-robotmaaier/ 1,56 (1,63).
- LiteSpeed geleegd. [ ] Mandy: CDN legen.

## Ronde 135 (3 december 2026): snelkeuze bovenaan op de pagina's zonder knop binnen 2 schermen

Werkwijze als ronde 133/134 (proefdraai, kopie vooraf in `backups/`, zoektekst precies 1×, nalezen). Niets geklikt.

1. **Snelkeuze: `scripts/ronde135_snelkeuze.py`.** Opbouw als /stihl-robotmaaier/: "Het korte antwoord." + eigen antwoordzin per pagina, `[rmk_snelkeuze]`, dan de bestaande alinea als uitleg. Op #12 (geen "Het korte antwoord") komt het blok vóór "Zoek je een robotmaaier test?". Knop gecontroleerd bij het draaien (Bol-ronde "ok" en op de site, of Coolblue op voorraad en op de site); nooit uitlopend.
   - #15 grote tuin M057, M008 · #559 GPS M002, M056 · #590 regen M057, M058 · #531 helling M058, M057 · #574 stilste M004, M005 · #489 diefstal M002, M056 · #470 RTK/LiDAR/camera M056, M053 · #21 Gardena M055, M011 · #461 Husqvarna of Gardena M068, M055 (één per merk) · #490 egels M058, M052 · #16 kleine tuin M002, M056 · #24 Worx M051, M050 (met draad; Vision Cloud alleen Amazon) · #264 Navimow M002, M017 · #366 Eufy M006, M007 · #17 zonder grensdraad M002, M056 · #12 test-vergelijking M002, M056.
   - Niet gedaan: /robotmaaier-mesjes/ (#236). De snelkeuze toont maaiers, geen mesjes; de eerste mesjesknop (2,49) staat in de eerste tabelrij en komt alleen binnen 2 schermen door de tabel te verplaatsen of in te korten.
2. **M027 geluid: `scripts/ronde135_m027_geluid.py`.** `specs.geluid_dba` 56 → 58 (v7, met bron en datum). Geluidsscore 6 blijft 6, eindscore 55,0 blijft 55,0.
3. **Controle** (iPhone 13, 390 × 664, 0 winkelverzoeken, 0 JavaScript-fouten, scrollbreedte 390 op alle 17 pagina's; advertentieregel 1× per pagina; elke snelkeuzerij met knop). Eerste knop (begin) voor → na: grote tuin 25,29 → 1,49; GPS 24,17 → 1,53; regen 23,91 → 1,62; helling 21,19 → 1,51; stilste 19,68 → 1,42; diefstal 19,15 → 1,64; RTK/LiDAR/camera 16,11 → 1,60; Gardena 14,62 → 1,49; Husqvarna of Gardena 13,36 → 1,56; egels 10,74 → 1,49; kleine tuin 10,21 → 1,49; Worx 9,01 → 1,54; Navimow 8,59 → 1,49; Eufy 8,04 → 1,40; zonder grensdraad geen → 1,94 (helemaal in beeld 2,01); test-vergelijking geen → 1,97 (2,04); mesjes 2,49 (ongewijzigd). /robotmaaier-kleine-tuin/ noemt de iMOW 3 alleen nog in de zin "die Stihl niet meer in zijn assortiment toont"; geen rij, kaart of knop.
- LiteSpeed geleegd. [ ] Mandy: CDN legen.
