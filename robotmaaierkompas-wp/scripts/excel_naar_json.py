#!/usr/bin/env python3
"""
robotmaaierkompas.nl: modeldata (Excel) -> data/modellen.json

Gebruik:
    python3 scripts/excel_naar_json.py pad/naar/robotmaaierkompas_modeldata_v1.xlsx \
        [--uit wp-content/themes/robotmaaierkompas-child/robotmaaierkompas/data/modellen.json] \
        [--upload https://robotmaaierkompas.nl --gebruiker <naam>]   # wachtwoord: RMK_WP_APP_PASSWORD

Leest de bladen Modellen, Bronnen, Prijzen en Reviews en schrijft modellen.json in het
formaat van data/modellen.voorbeeld.json (algemeen + modellen[].kosten), aangevuld met
specs, scores-onderdelen, prijzen en reviews voor de server-side score.

Regels (BLAUWDRUK hoofdstuk 8, 23 t/m 34 en de bouwopdracht):
- Een veld uit Modellen wordt alleen overgenomen als er in Bronnen een regel voor is met
  een bron (URL of omschrijving) en een geldige datum.
- Status "niet gevonden" of "niet geopend": waarde null.
- Status "tegenstrijdig" zonder gekozen waarde: null. Met een gekozen waarde in Modellen
  (bijvoorbeeld "tegenstrijdig, laagste waarde gebruikt"): die waarde, status tegenstrijdig.
- Meerdere bronregels voor hetzelfde veld: gecontroleerd > fabrikantclaim > winkelclaim.
- Modellen die als "niet leverbaar" zijn gemarkeerd worden overgeslagen.
- Er wordt niets geschat of aangevuld. Alles wat ontbreekt blijft null.
- Modellen met beschikbaarheid "uitverkocht" of "niet leverbaar" worden overgeslagen.
- Voorlopig geen Bol-gegevens: bronregels en reviews van bol.com worden overgeslagen.
- Bol (ronde 30, thema 1.3.6): uit het blad "Bol" per model alleen de EAN ("ean"), de bol-product-URL en de
  afbeeldings-URL van 550 px ("bol": {product_url, afbeelding: {url, breedte, hoogte}}). Geen prijzen, geen
  verkoper en geen beoordelingen: prijzen haalt de site zelf op (inc/bol.php), beoordelingen tonen we niet.
- Coolblue (ronde 55, thema 1.3.10): uit het blad "Coolblue" per model alleen merchant_product_id en de productpagina
  ("coolblue": {merchant_product_id, product_url}); alleen bij modellen in dat blad (anders geen sleutel "coolblue").
  Geen prijzen, voorraad of afbeeldingen: die haalt de nachtelijke feedtaak van de site zelf op (inc/coolblue.php).
- Amazon (ronde 74, thema 1.3.13): uit het blad "Amazon" per model alleen de ASIN en of er een knop mag komen
  ("amazon": {asin, knop}); knop is true alleen bij "Knop: ja" in de kolom "Knop (ja/nee) en reden". Geen ASIN = geen
  sleutel "amazon". Geen titels, verkopers, prijzen, beoordelingen of afbeeldingen van Amazon.
  Uitgesloten (AMAZON_UITGESLOTEN): M050, M068 en (ronde 132) M004, M005, M007, M048, M059 krijgen knop false, ook met "Knop: ja" (standaardaanbieding bij een partner).
  Uitgesloten (ronde 133, BOL_UITGESLOTEN en COOLBLUE_UITGESLOTEN): M015 krijgt geen blok "bol" (wel de EAN) en geen
  blok "coolblue", ook als de bladen Bol en Coolblue een koppeling hebben (uitlopend; besluit Mandy 3-12-2026).
  M015 krijgt ook beschikbaarheid "uitlopend" (BESCHIKBAARHEID_BESLUIT), ook als v6 nog "nieuw" zegt.
- Fabrikantpagina (ronde 30): uit de kolom "Fabrikantpagina (URL)" in Modellen; is die leeg, dan zoals voorheen
  uit een prijsregel van de fabrikant of de bronregel "Beschikbaarheid fabrikant".
- Prijzen (besluit 6 oktober 2026): per model alleen de laagste geldige prijs ("prijs": bedrag in hele euro's,
  winkel, datum, product-URL), uit het blad Prijzen: op voorraad (= nieuw), winkel of fabrikant, geen Bol en geen
  marketplace, niet ouder dan 14 dagen. De site toont hem niet meer na 14 dagen. Aanschaf in de kosten blijft null.
- Verbinding (chip in de specificatiekaart en vergelijkingstabel): uit scripts/verbinding_toewijzing.json, met een
  bronregel in Bronnen. Ronde 44: M020 en M022 "Wifi" (extra wifi), M021 "Bluetooth" (extra bluetooth).
  Ronde 52: M023 en M024 "Bluetooth" (extra bluetooth, bronveld "App: iOS/Android, …"); M025 bewust zonder regel
  (geen chip).
- Teksten voor de productbox (beste_voor, pluspunten, minpunten) komen uit scripts/modellen_teksten.json,
  de analyse per model uit scripts/modellen_analyse.json.
  Opmerkingen uit Bronnen gaan ook niet mee (die kunnen prijzen en interne notities bevatten).
"""
import argparse
import datetime as dt
import json
import re
import sys
import unicodedata

try:
    import openpyxl
except ImportError:  # pragma: no cover
    sys.exit("openpyxl ontbreekt: pip install openpyxl")

SCOREMODEL_VERSIE = "v1.0 (concept tot bevriezing)"
PRIJS_MAX_DAGEN = 14

# Kolomkop in blad Modellen -> interne sleutel
KOLOMMEN = {
    "ID": "id", "Merk": "merk", "Model": "model", "Generatie of jaar": "generatie",
    "Kandidaat voor pagina": "kandidaat_paginas",
    "Navigatie (draad / GNSS / RTK / vision / RTK+vision / LiDAR)": "navigatie",
    "Zones of passages (ja/nee)": "zones", "Obstakelontwijking (ja/nee)": "obstakelontwijking",
    "Begrenzingsdraad nodig (ja/nee)": "begrenzingsdraad", "Max. tuingrootte (m²)": "max_tuingrootte_m2",
    "Max. helling (%)": "max_helling_pct", "Vierwielaandrijving (ja/nee)": "vierwielaandrijving",
    "Geluid dB(A)": "geluid_dba", "IP-klasse": "ip_klasse", "Maaibreedte (cm)": "maaibreedte_cm",
    "Maaihoogte (mm)": "maaihoogte_mm", "Pincode (1/0)": "pincode", "Alarm (1/0)": "alarm",
    "GPS-tracking (1/0)": "gps_tracking", "Mes-stop bij optillen/kantelen (1/0)": "mes_stop",
    "Obstakel-/personendetectie (1/0)": "obstakeldetectie", "Geofence-melding (1/0)": "geofence",
    "App iOS én Android (1/0)": "app_ios_android", "App kaart, zones, no-go (1/0)": "app_kaart",
    "Schema (1/0)": "app_schema", "Slimme-thuiskoppeling (1/0)": "app_smarthome",
    "Bediening zonder app (1/0)": "bediening_zonder_app", "Updates over de lucht (1/0)": "ota_updates",
    "App-rating (0-5)": "app_rating", "Garantie": "garantie",
    "Extra installatiekosten (euro, eenmalig)": "extra_installatiekosten", "Opmerking": "opmerking",
    "Mes-stop bij optillen/kantelen (1/0) - alleen informatie": "mes_stop",
    "Beschikbaarheid (nieuw / uitlopend / uitverkocht)": "beschikbaarheid",
    "Fabrikantpagina (URL)": "fabrikant_pagina",
}
NIET_SPEC = {"id", "merk", "model", "generatie", "kandidaat_paginas", "opmerking", "beschikbaarheid", "fabrikant_pagina"}
NIET_LEVERBAAR = ("niet leverbaar", "uitverkocht")

# Veldnaam in blad Bronnen (genormaliseerd, kleine letters) -> interne sleutel
BRONVELDEN = {
    "navigatie": "navigatie", "zones": "zones", "zones of passages": "zones",
    "obstakelontwijking": "obstakelontwijking", "begrenzingsdraad nodig": "begrenzingsdraad",
    "max. tuingrootte": "max_tuingrootte_m2", "max tuingrootte": "max_tuingrootte_m2",
    "max. helling": "max_helling_pct", "helling": "max_helling_pct",
    "vierwielaandrijving": "vierwielaandrijving", "aandrijving": "vierwielaandrijving",
    "geluid": "geluid_dba", "ip-klasse": "ip_klasse", "maaibreedte": "maaibreedte_cm",
    "maaihoogte": "maaihoogte_mm", "pincode": "pincode", "alarm": "alarm",
    "gps-tracking": "gps_tracking", "mes-stop bij optillen": "mes_stop", "optilsensor": "mes_stop",
    "mes-stop bij optillen/kantelen": "mes_stop",
    "obstakel-/personendetectie": "obstakeldetectie", "geofence-melding": "geofence",
    "app ios én android": "app_ios_android", "app: kaart, zones, no-go": "app_kaart",
    "app: schema": "app_schema", "app: slimme-thuiskoppeling": "app_smarthome",
    "bediening zonder app": "bediening_zonder_app", "updates over de lucht": "ota_updates",
    "app-rating": "app_rating", "garantie": "garantie",
    "extra installatiekosten": "extra_installatiekosten",
    "zones en passages": "zones", "passages": "zones", "obstakels": "obstakelontwijking", "detectie": "obstakeldetectie",
    "draad": "begrenzingsdraad", "ota": "ota_updates", "geofence": "geofence",
    # Ronde 60: "IP / maaibreedte / maaihoogte", "Kernvelden: navigatie / draad / oppervlak / …" en
    # "Veiligheid (pincode, alarm, GPS, geofence, mes-stop, detectie)"
    "ip": "ip_klasse", "oppervlak": "max_tuingrootte_m2", "gps": "gps_tracking", "mes-stop": "mes_stop",
    # Ronde 67: "Navigatie / draad / zones / no-go / schema" en "Zones / no-go / schema" (no-go en schema zijn app-velden)
    "no-go": "app_kaart", "schema": "app_schema", "slimme-thuiskoppeling": "app_smarthome",
}
# Delen na een veldnaam die met "App" begint, gaan over de app (bijv. "App: kaart, zones, schema")
APP_DELEN = {
    "kaart": "app_kaart", "zones": "app_kaart", "no-go": "app_kaart", "kaart/no-go": "app_kaart",
    "schema": "app_schema", "ota": "ota_updates", "knoppen": "bediening_zonder_app",
    "bediening zonder app": "bediening_zonder_app", "slimme-thuiskoppeling": "app_smarthome",
    # Schrijfwijze sinds M003 (ronde 28): "App: iOS/Android, kaart/no-go, schema, smart home, knoppen, OTA"
    "app: ios/android": "app_ios_android", "ios/android": "app_ios_android", "smart home": "app_smarthome",
    # Schrijfwijze bij M020 (ronde 43): "App: kaart/no-go, schema, smart home, bediening zonder app, OTA"
    "app: kaart/no-go": "app_kaart", "app: kaart": "app_kaart",
    # Ronde 67: "App iOS/Android / bediening zonder app / OTA …" en "App / knoppen / OTA / smart home" (M007, M052-M058);
    # "App" als eerste deel = de kolom "App iOS én Android"
    "app ios/android": "app_ios_android", "app": "app_ios_android",
}
STATUS_RANG = {"gecontroleerd": 3, "fabrikantclaim": 2, "winkelclaim": 1}
STATUS_LEEG = ("niet gevonden", "niet geopend")

# Kostenvelden zoals in modellen.voorbeeld.json
KOSTEN = ["aanschaf", "installatie", "antidiefstal", "antenne_gateway", "messen_per_jaar", "accu_prijs",
          "accu_levensduur_jaren", "stroom_kwh_per_seizoen", "verbinding_per_jaar",
          "gratis_periode_jaren", "onderhoud_per_jaar"]
# Bronnen-veldnamen die direct een kostenveld vullen, alleen als de waarde een los getal is
KOSTEN_BRONVELDEN = {
    "kosten: antidiefstal": "antidiefstal", "antidiefstalmodule": "antidiefstal",
    "kosten: antenne": "antenne_gateway", "antenne of gateway": "antenne_gateway",
    "kosten: messen per jaar": "messen_per_jaar", "accu prijs": "accu_prijs",
    "accu levensduur (jaren)": "accu_levensduur_jaren", "stroomverbruik (kwh per seizoen)": "stroom_kwh_per_seizoen",
    "verbinding per jaar": "verbinding_per_jaar", "gratis periode (jaren)": "gratis_periode_jaren",
    "onderhoud per jaar": "onderhoud_per_jaar",
}


# App Store (ronde 29): de bronnenlijsten linken naar de leesbare App Store-pagina, niet naar itunes.apple.com/lookup
# of /search. Naam in het pad alleen waar die bevestigd is (Bronnen); anders apps.apple.com/nl/app/id<nummer>.
APPSTORE_NAAM = {"1602205067": "navimow", "6499421624": "movahome"}


def app_store(tekst):
    """Vervangt elk itunes.apple.com-adres (met een eventuele toelichting "(id 123)" erachter) door apps.apple.com."""
    def vervang(m):
        nr = re.search(r"[?&]id=(\d+)", m.group(0)) or re.search(r"\bid (\d+)\b", m.group(1) or "")
        if not nr:
            return m.group(0)
        naam = APPSTORE_NAAM.get(nr.group(1))
        return f"https://apps.apple.com/nl/app/{naam + '/' if naam else ''}id{nr.group(1)}"
    return re.sub(r"https?://itunes\.apple\.com/(?:&amp;|[^\s;()\"<])*(?:\s*\(([^()]*)\))?", vervang, str(tekst or ""))


def norm(s):
    return re.sub(r"\s+", " ", str(s or "").strip().lower())


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def datum(v):
    """Geeft ISO-datum terug of None als er geen geldige datum is."""
    if isinstance(v, (dt.datetime, dt.date)):
        return v.strftime("%Y-%m-%d")
    t = str(v or "").strip()
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        try:
            dt.date(int(m[1]), int(m[2]), int(m[3]))
            return m.group(0)
        except ValueError:
            return None
    m = re.match(r"^(\d{1,2})-(\d{1,2})-(\d{4})$", t)
    if m:
        try:
            return dt.date(int(m[3]), int(m[2]), int(m[1])).strftime("%Y-%m-%d")
        except ValueError:
            return None
    return None


def getal(v):
    if v is None or isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return v
    t = str(v).strip().replace("€", "").replace(" ", "")
    if not re.fullmatch(r"-?\d+([.,]\d+)?", t):
        return None
    return float(t.replace(",", "."))


def leeg(v):
    return v is None or (isinstance(v, str) and v.strip() == "")


def blad(wb, naam):
    if naam not in wb.sheetnames:
        sys.exit(f"Blad '{naam}' ontbreekt in het Excel-bestand.")
    ws = wb[naam]
    rijen = list(ws.iter_rows(values_only=True))
    kop = [str(c).strip() if c is not None else "" for c in rijen[0]]
    uit = []
    for r in rijen[1:]:
        if all(leeg(c) for c in r):
            continue
        uit.append({kop[i]: r[i] for i in range(len(kop)) if kop[i]})
    return uit


def kolom(rij, *namen):
    """Waarde uit de eerste kolom waarvan de kop met een van de namen begint."""
    for k, v in rij.items():
        for n in namen:
            if norm(k).startswith(norm(n)):
                return v
    return None


def bron_velden(veld):
    """'Max. tuingrootte, helling, aandrijving' -> sleutels. Toelichting tussen haakjes telt niet mee,
    behalve bij "Veiligheid (pincode, alarm, …)": daar staan de velden tussen de haakjes (ronde 60)."""
    m = re.fullmatch(r"\s*veiligheid\s*\((.*)\)\s*", str(veld or ""), re.I)
    v = norm(m.group(1) if m else re.sub(r"\(.*?\)", "", str(veld or "")))
    v = re.sub(r"^kernvelden:\s*", "", v)
    if v in BRONVELDEN or v in KOSTEN_BRONVELDEN:
        return [BRONVELDEN.get(v) or KOSTEN_BRONVELDEN.get(v)]
    delen = [norm(d) for d in re.split(r",| en | / ", v) if norm(d)]
    uit, app = [], bool(delen) and delen[0].startswith("app")
    for d in delen:
        key = (APP_DELEN.get(d) if app else None) or BRONVELDEN.get(d) or KOSTEN_BRONVELDEN.get(d)
        if key:
            uit.append(key)
    return uit


# Modellen zonder Bol- en Coolblue-knop, ook met een koppeling in de bladen Bol en Coolblue (ronde 133).
UITLOPEND_M015 = "uitlopend: Bol alleen via een retourenverkoper, Coolblue nooit meer leverbaar (besluit Mandy 3-12-2026)"
BOL_UITGESLOTEN = {"M015": UITLOPEND_M015}
COOLBLUE_UITGESLOTEN = {"M015": UITLOPEND_M015}
BESCHIKBAARHEID_BESLUIT = {"M015": "uitlopend"}


def bol_velden(r, rapport, mid):
    """EAN en het blok "bol" uit een rij van het blad Bol; geen prijzen, verkoper of beoordelingen."""
    leeg_ = {"ean": None, "bol": None}
    if not r:
        return leeg_
    if mid in BOL_UITGESLOTEN:
        rapport.setdefault("bol_uitgesloten", []).append(f"{mid}: {BOL_UITGESLOTEN[mid]}")
        ean = re.sub(r"\D", "", str(kolom(r, "EAN") or ""))
        return {"ean": ean or None, "bol": None}
    ean = re.sub(r"\D", "", str(kolom(r, "EAN") or ""))
    url = str(kolom(r, "Bol-product-URL") or "").strip()
    img = str(kolom(r, "Afbeeldings-URL (550") or "").strip()
    if not ean:
        rapport.setdefault("bol_niet_gekoppeld", []).append(mid)
        return leeg_
    if not (8 <= len(ean) <= 14) or not re.match(r"https://www\.bol\.com/", url):
        rapport.setdefault("bol_ongeldig", []).append(mid)
        return leeg_
    afb = None
    m = re.match(r"https://media\.s-bol\.com/.+/(\d+)x(\d+)\.(?:jpg|jpeg|png|webp)$", img)
    if m:
        afb = {"url": img, "breedte": int(m.group(1)), "hoogte": int(m.group(2))}
    elif img:
        rapport.setdefault("bol_afbeelding_ongeldig", []).append(mid)
    rapport.setdefault("bol_gekoppeld", []).append(mid)
    return {"ean": ean, "bol": {"product_url": url, "afbeelding": afb}}


def coolblue_velden(r, rapport, mid):
    """Het blok "coolblue" uit een rij van het blad Coolblue: merchant_product_id en productpagina; leeg = geen sleutel."""
    if not r:
        return {}
    if mid in COOLBLUE_UITGESLOTEN:
        rapport.setdefault("coolblue_uitgesloten", []).append(f"{mid}: {COOLBLUE_UITGESLOTEN[mid]}")
        return {}
    pid = str(kolom(r, "merchant_product_id") or "").strip()
    pid = pid[:-2] if re.fullmatch(r"\d+\.0", pid) else pid  # Excel kan het als getal opslaan
    url = str(kolom(r, "merchant_deep_link") or "").strip()
    if not re.fullmatch(r"\d{1,12}", pid) or not re.match(r"https://www\.coolblue\.nl/", url):
        rapport.setdefault("coolblue_ongeldig", []).append(mid)
        return {}
    rapport.setdefault("coolblue_gekoppeld", []).append(mid)
    return {"coolblue": {"merchant_product_id": pid, "product_url": url}}


# Modellen zonder Amazon-knop, ook met "Knop: ja" in het blad Amazon (zelfde lijst als rmk_amazon_uitgesloten() in
# inc/amazon.php). M050 (Worx WR165E): bij de hercontrole van 31-10-2026 verkocht een partner (Nesk®) de
# standaardaanbieding in plaats van Amazon zelf.
AMAZON_UITGESLOTEN = {"M050": "standaardaanbieding bij een partner (Nesk®) in plaats van Amazon zelf (hercontrole 31-10-2026)",
                      "M068": "standaardaanbieding bij een partner (avantrado.shop) in plaats van Amazon zelf (besluit Mandy 2-12-2026)",
                      **{m: "Amazon-knop weg (maandcontrole december, besluit Mandy 3-12-2026)"
                         for m in ("M004", "M005", "M007", "M048", "M059")}}


def amazon_velden(r, rapport, mid):
    """Het blok "amazon" uit een rij van het blad Amazon: ASIN en knop (true/false); geen ASIN = geen sleutel."""
    if not r:
        return {}
    asin = str(kolom(r, "ASIN") or "").strip()
    if not asin:
        return {}
    if not re.fullmatch(r"[A-Z0-9]{10}", asin):
        rapport.setdefault("amazon_ongeldig", []).append(mid)
        return {}
    knop = bool(re.match(r"\s*knop\s*:\s*ja\b", str(kolom(r, "Knop") or ""), re.I))
    if knop and mid in AMAZON_UITGESLOTEN:
        rapport.setdefault("amazon_uitgesloten", []).append(f"{mid}: {AMAZON_UITGESLOTEN[mid]}")
        knop = False
    rapport.setdefault("amazon_knop" if knop else "amazon_zonder_knop", []).append(mid)
    return {"amazon": {"asin": asin, "knop": knop}}


def niet_leverbaar(*teksten):
    return any(re.search(r"niet\s+leverbaar", str(t or ""), re.I) for t in teksten)


# ---------------------------------------------------------------- scoreonderdelen
# Zelfde regels als blad Instellingen/Scores (v1.0), met de besluiten uit hoofdstuk 26 en 28:
# veiligheid zonder mes-stop (8 punten -> 0..10), app-rating niet afronden.
NAV = {"draad": 3, "gnss": 4, "rtk": 6, "vision": 6, "rtk+vision": 8, "lidar": 8}


def ja(v):
    return norm(v) in ("ja", "1", "true")


def s_navigatie(f):
    nav, zo, ob = f.get("navigatie"), f.get("zones"), f.get("obstakelontwijking")
    if leeg(nav) or leeg(zo) or leeg(ob) or norm(nav) not in NAV:
        return None
    return min(10, NAV[norm(nav)] + (1 if ja(zo) else 0) + (1 if ja(ob) else 0))


def s_hellingen(f):
    h = getal(f.get("max_helling_pct"))
    if h is None:
        return None
    basis = 10 if h >= 50 else 8 if h >= 40 else 6 if h >= 30 else 4 if h >= 20 else 2
    return min(10, basis + (1 if ja(f.get("vierwielaandrijving")) else 0))


def s_geluid(f):
    d = getal(f.get("geluid_dba"))
    if d is None:
        return None
    return 10 if d <= 50 else 8 if d <= 55 else 6 if d <= 60 else 4 if d <= 65 else 2


def s_app(f):
    keys = ["app_ios_android", "app_kaart", "app_schema", "app_smarthome", "bediening_zonder_app", "ota_updates"]
    vals = [getal(f.get(k)) for k in keys]
    r = getal(f.get("app_rating"))
    if any(v is None for v in vals) or r is None:
        return None
    pts = 2 * vals[0] + 2 * vals[1] + vals[2] + vals[3] + vals[4] + vals[5]
    pts += 2 if r >= 4.5 else 1 if r >= 4.0 else 0
    return min(10, pts)


def s_veiligheid(f):
    keys = ["pincode", "alarm", "gps_tracking", "obstakeldetectie", "geofence"]
    vals = [getal(f.get(k)) for k in keys]
    if any(v is None for v in vals):
        return None
    pts = 2 * vals[0] + 2 * vals[1] + 2 * vals[2] + vals[3] + vals[4]
    return round(pts / 8 * 10, 4)


def s_betrouwbaarheid(gelezen, storingen, minimum=50):
    if gelezen is None or gelezen < minimum or storingen is None:
        return None
    a = storingen / gelezen
    return 10 if a <= 0.03 else 8 if a <= 0.06 else 6 if a <= 0.10 else 4 if a <= 0.15 else 2 if a <= 0.25 else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xlsx")
    ap.add_argument("--uit", default="wp-content/themes/robotmaaierkompas-child/robotmaaierkompas/data/modellen.json")
    ap.add_argument("--upload", metavar="SITE", help="ook opslaan via de beheerroute, bijv. https://robotmaaierkompas.nl")
    ap.add_argument("--gebruiker", help="WordPress-gebruiker voor --upload (wachtwoord via RMK_WP_APP_PASSWORD)")
    ap.add_argument("--vandaag", help="datum voor de 14-dagengrens van prijzen (JJJJ-MM-DD, standaard vandaag; voor tests)")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(args.xlsx, data_only=True)
    modellen, bronnen, prijzen, reviews = (blad(wb, n) for n in ("Modellen", "Bronnen", "Prijzen", "Reviews"))
    bol_blad = {}
    if "Bol" in wb.sheetnames:
        for r in blad(wb, "Bol"):
            mid = str(kolom(r, "Model-ID") or "").strip()
            if re.fullmatch(r"M\d+", mid):
                bol_blad[mid] = r
    coolblue_blad = {}
    if "Coolblue" in wb.sheetnames:
        for r in blad(wb, "Coolblue"):
            mid = str(kolom(r, "Model-ID") or "").strip()
            if re.fullmatch(r"M\d+", mid):
                coolblue_blad[mid] = r
    amazon_blad = {}
    if "Amazon" in wb.sheetnames:
        for r in blad(wb, "Amazon"):
            mid = str(kolom(r, "Model-ID") or "").strip()
            if re.fullmatch(r"M\d+", mid):
                amazon_blad[mid] = r
    minimum = 50
    if "Instellingen" in wb.sheetnames:
        for r in wb["Instellingen"].iter_rows(values_only=True):
            if r and r[0] and str(r[0]).startswith("Minimum aantal gelezen reviews") and getal(r[1]):
                minimum = int(getal(r[1]))

    pad_t = __import__("os").path.join(__import__("os").path.dirname(__file__), "kosten_toewijzing.json")
    _tw = json.load(open(pad_t, encoding="utf-8")) if __import__("os").path.exists(pad_t) else {}
    toewijzing, besluiten = _tw.get("toewijzingen", []), _tw.get("besluiten", [])
    pad_v = __import__("os").path.join(__import__("os").path.dirname(__file__), "verbinding_toewijzing.json")
    verbinding_tw = json.load(open(pad_v, encoding="utf-8"))["toewijzingen"] if __import__("os").path.exists(pad_v) else []
    pad_tk = __import__("os").path.join(__import__("os").path.dirname(__file__), "modellen_teksten.json")
    teksten = json.load(open(pad_tk, encoding="utf-8")) if __import__("os").path.exists(pad_tk) else {}
    pad_an = __import__("os").path.join(__import__("os").path.dirname(__file__), "modellen_analyse.json")
    analyse = json.load(open(pad_an, encoding="utf-8")) if __import__("os").path.exists(pad_an) else {}
    rapport = {"kosten_niet_gebruikt": [], "overgeslagen_niet_leverbaar": [], "velden_zonder_bron": {}, "velden_null_door_status": {},
               "bol_bronnen_overgeslagen": 0, "bol_reviews_overgeslagen": 0, "beschikbaarheid_onbekend": [], "prijzen_verlopen": []}
    uit_modellen, prijsdatums = [], []
    vandaag = dt.date.fromisoformat(args.vandaag) if args.vandaag else dt.date.today()

    for m in modellen:
        rij = {KOLOMMEN.get(k.strip(), None): v for k, v in m.items()}
        rij.pop(None, None)
        mid = str(rij.get("id") or "").strip()
        if not mid:
            continue
        mbron = [b for b in bronnen if str(kolom(b, "Model-ID") or "").strip() == mid]
        mprijs = [p for p in prijzen if str(kolom(p, "Model-ID") or "").strip() == mid]
        mrev = [r for r in reviews if str(kolom(r, "Model-ID") or "").strip() == mid]

        # Alleen de kolom Beschikbaarheid of een bronstatus "niet leverbaar"; vrije tekst in Opmerking telt niet
        # (die kan bijvoorbeeld "niet leverbaar bij de fabrikant, wel bij een winkel" zeggen).
        if norm(rij.get("beschikbaarheid")) in NIET_LEVERBAAR or any(norm(kolom(b, "Status")) in NIET_LEVERBAAR for b in mbron):
            rapport["overgeslagen_niet_leverbaar"].append(mid)
            continue

        # Beste bronregel per veld
        beste = {}
        for b in mbron:
            status = norm(kolom(b, "Status"))
            regel = {"bron": app_store(kolom(b, "Bron")).strip(), "datum": datum(kolom(b, "Datum")),
                     "status": status, "bronwaarde": None if leeg(kolom(b, "Waarde")) else str(kolom(b, "Waarde")),
                     "opmerking": None if leeg(kolom(b, "Opmerking")) else str(kolom(b, "Opmerking"))}
            if "bol.com" in norm(regel["bron"]) or "bol.com" in norm(kolom(b, "Veld")):
                rapport["bol_bronnen_overgeslagen"] += 1  # voorlopig geen Bol-gegevens
                continue
            for key in bron_velden(kolom(b, "Veld")):
                oud = beste.get(key)
                rang = STATUS_RANG.get(status.split(",")[0].strip(), 0)
                if oud is None or rang > STATUS_RANG.get(oud["status"].split(",")[0].strip(), 0):
                    beste[key] = regel

        specs, velden = {}, {}
        zonder, door_status = [], []
        for key, waarde in rij.items():
            if key in NIET_SPEC or leeg(waarde):
                continue
            b = beste.get(key)
            if not b or not b["bron"] or not b["datum"]:
                zonder.append(key)
                continue
            if b["status"].startswith(STATUS_LEEG):
                door_status.append(key)
                continue
            # tegenstrijdig: alleen met gekozen waarde in Modellen (die er hier is, want waarde niet leeg)
            velden[key] = waarde
            specs[key] = {"waarde": waarde, "status": b["status"], "bron": b["bron"], "datum": b["datum"]}
        # Bronregels met status "niet gevonden" of tegenstrijdig zonder waarde: wel tonen, waarde null
        for key, b in beste.items():
            if key in specs or key in KOSTEN:
                continue
            if b["bron"] and b["datum"] and (b["status"].startswith(STATUS_LEEG) or b["status"].startswith("tegenstrijdig")):
                specs[key] = {"waarde": None, "status": b["status"], "bron": b["bron"], "datum": b["datum"]}
                if key not in door_status:
                    door_status.append(key)
        if zonder:
            rapport["velden_zonder_bron"][mid] = sorted(zonder)
        if door_status:
            rapport["velden_null_door_status"][mid] = sorted(door_status)

        # Prijzen (besluit 6 oktober 2026): per model alleen de laagste geldige prijs, met winkel, datum en URL.
        # Geldig: prijs, datum en product-URL ingevuld; "Op voorraad" = ja (in het Excel-bestand betekent dat ook:
        # nieuw exemplaar, zie Leesmij); type winkel of fabrikant (geen marketplace); geen Bol; niet ouder dan
        # PRIJS_MAX_DAGEN. Bedragen worden afgerond op hele euro's. Opmerkingen en de overige regels gaan niet mee.
        geldig, fabrikant_url = [], None
        for p in mprijs:
            prijs, d = getal(kolom(p, "Prijs")), datum(kolom(p, "Datum"))
            bron = str(kolom(p, "Bron") or "")
            url = (re.findall(r"https?://[^\s;()]+", bron) or [None])[0]
            winkel = str(kolom(p, "Winkel") or "").strip()
            verkoper = str(kolom(p, "Verkoper") or "").strip()
            soort = norm(kolom(p, "Type"))
            if "bol" in norm(winkel + " " + verkoper + " " + bron):
                continue  # geen Bol-gegevens
            if soort == "fabrikant" and url and not fabrikant_url:
                fabrikant_url = url
            if prijs is None or prijs <= 0 or not d or not url or soort not in ("winkel", "fabrikant"):
                continue
            if norm(kolom(p, "Op voorraad")) != "ja":
                continue
            if (vandaag - dt.date.fromisoformat(d)).days > PRIJS_MAX_DAGEN:
                rapport["prijzen_verlopen"].append(f"{mid} {winkel} {d}")
                continue
            naam_winkel = verkoper or re.sub(r"\s*\(.*?\)", "", winkel).strip()
            geldig.append({"bedrag": int(round(prijs)), "winkel": naam_winkel, "datum": d, "url": url, "type": soort})
        laagste = min(geldig, key=lambda p: p["bedrag"]) if geldig else None
        # Geen prijsregel van de fabrikant: de productpagina uit de bronregel "Beschikbaarheid fabrikant" (ronde 28)
        eigen = str(rij.get("fabrikant_pagina") or "").strip()
        if eigen:
            if re.match(r"https://", eigen) and "bol.com" not in eigen.lower():
                fabrikant_url = eigen  # kolom "Fabrikantpagina (URL)" gaat voor
            else:
                rapport.setdefault("fabrikantpagina_ongeldig", []).append(mid)
        if not fabrikant_url:
            for b in mbron:
                if norm(kolom(b, "Veld")) == "beschikbaarheid fabrikant" and norm(kolom(b, "Status")) == "gecontroleerd":
                    fabrikant_url = (re.findall(r"https?://[^\s;()]+", str(kolom(b, "Bron") or "")) or [None])[0]
                    break
        prijsdatums.extend(datum(kolom(p, "Datum")) for p in mprijs if datum(kolom(p, "Datum")))

        # Reviews: alleen regels met bron en peildatum
        r_uit, gelezen, storingen = [], 0, 0
        for r in mrev:
            bron, d = app_store(kolom(r, "Bron")).strip(), datum(kolom(r, "Peildatum"))
            if not bron or not d:
                continue
            if "bol" in norm(bron):
                rapport["bol_reviews_overgeslagen"] += 1  # voorlopig geen Bol-gegevens
                continue
            if norm(kolom(r, "Niet-onafhankelijk")) == "ja":
                continue  # fabrikant of ander land: telt niet als onafhankelijk
            e = {"bron": bron, "peildatum": d,
                 "aantal_totaal": getal(kolom(r, "Aantal reviews totaal")),
                 "gemiddelde": getal(kolom(r, "Gemiddelde")),
                 "aantal_gelezen": getal(kolom(r, "Aantal gelezen")),
                 "structurele_storingen": getal(kolom(r, "Structurele storingen")),
                 "installatie_of_gebruiksfouten": getal(kolom(r, "Installatie")),
                 "gepoold": None if leeg(kolom(r, "Gepoold")) else norm(kolom(r, "Gepoold")),
                 "opmerking": None if leeg(kolom(r, "Opmerking")) else str(kolom(r, "Opmerking"))}
            r_uit.append(e)
            if e["aantal_gelezen"]:
                gelezen += e["aantal_gelezen"]
                storingen += e["structurele_storingen"] or 0

        f = velden
        scores = {
            "betrouwbaarheid": s_betrouwbaarheid(gelezen, storingen, minimum),
            "navigatie": s_navigatie(f),
            "prijskwaliteit": None,  # mediaanprijs per klasse is nog niet ingevuld (blad Instellingen)
            "hellingen": s_hellingen(f),
            "app": s_app(f),
            "veiligheid": s_veiligheid(f),
            "geluid": s_geluid(f),
        }
        # Niveau basis (Opmerking begint met "NIVEAU BASIS"): alleen kernvelden, geen Scores-rij, dus geen score
        basis = norm(rij.get("opmerking")).startswith("niveau basis")
        if basis:
            scores = {k: None for k in scores}

        naam = f"{rij.get('merk') or ''} {rij.get('model') or ''}".strip()
        kosten = {k: {"waarde": None, "bron": None, "datum": None} for k in KOSTEN}
        # Geen winkelprijzen in de zichtbare weergave (besluit 5 oktober 2026): aanschaf blijft leeg.
        if "extra_installatiekosten" in specs and getal(specs["extra_installatiekosten"]["waarde"]) is not None:
            s = specs["extra_installatiekosten"]
            kosten["installatie"] = {"waarde": getal(s["waarde"]), "bron": s["bron"].split(" ; ")[0], "datum": s["datum"]}
        for key, b in beste.items():
            if key in KOSTEN and key not in ("aanschaf", "installatie") and b["bron"] and b["datum"] \
                    and not b["status"].startswith(STATUS_LEEG) and getal(b["bronwaarde"]) is not None:
                kosten[key] = {"waarde": getal(b["bronwaarde"]), "bron": b["bron"], "datum": b["datum"]}

        verbinding = None
        for t in verbinding_tw:
            if t["model"] != mid:
                continue
            rij_b = next((b for b in mbron if norm(kolom(b, "Veld")) == norm(t["bronveld"])), None)
            st = norm(kolom(rij_b, "Status")) if rij_b else ""
            if not rij_b or not datum(kolom(rij_b, "Datum")) or st.startswith(STATUS_LEEG) or st.startswith("winkelclaim"):
                rapport["kosten_niet_gebruikt"].append(f"{mid} verbinding: bronregel ontbreekt of status {st or '-'}")
                continue
            verbinding = {"tekst": t["tekst"], "extra": t["extra"], "status": st, "datum": datum(kolom(rij_b, "Datum")),
                          "bron": app_store(kolom(rij_b, "Bron")).split(" ; ")[0].strip()}
        if leeg(rij.get("beschikbaarheid")):
            rapport["beschikbaarheid_onbekend"].append(mid)
        # Kostenvelden uit de vaste toewijzing (scripts/kosten_toewijzing.json)
        for t in toewijzing:
            if t["model"] != mid:
                continue
            rij_b = next((b for b in mbron if norm(kolom(b, "Veld")) == norm(t["bronveld"])), None)
            st = norm(kolom(rij_b, "Status")) if rij_b else ""
            bron_t, datum_t = (app_store(kolom(rij_b, "Bron")).strip(), datum(kolom(rij_b, "Datum"))) if rij_b else ("", None)
            if not rij_b or not bron_t or not datum_t or st.startswith(STATUS_LEEG) or st.startswith("tegenstrijdig") \
                    or st.startswith("winkelclaim") or "bol.com" in norm(bron_t):
                rapport["kosten_niet_gebruikt"].append(f"{mid} {t['veld']}: bronregel ontbreekt of status {st or '-'}")
                continue
            waarde_t = str(kolom(rij_b, "Waarde") or "")
            if t.get("vast") == "geen":
                w = 0 if re.match(r"^\s*geen\b", waarde_t, re.I) else None
            else:
                m_ = re.search(t["regex"], waarde_t)
                w = getal(m_.group(1)) if m_ else None
            if w is None:
                rapport["kosten_niet_gebruikt"].append(f"{mid} {t['veld']}: bedrag niet gevonden in '{waarde_t[:60]}'")
                continue
            kosten[t["veld"]] = {"waarde": w, "bron": bron_t.split(" ; ")[0], "datum": datum_t, "status": st}
        # Besluiten van Mandy (vaste bedragen), met de datum en de URL van de genoemde bronregel
        for t in besluiten:
            if t["model"] != mid:
                continue
            rij_b = next((b for b in mbron if norm(kolom(b, "Veld")) == norm(t["bronveld"])), None)
            if not rij_b or not datum(kolom(rij_b, "Datum")):
                rapport["kosten_niet_gebruikt"].append(f"{mid} {t['veld']}: bronregel '{t['bronveld']}' ontbreekt")
                continue
            url_b = app_store(kolom(rij_b, "Bron")).split(" ; ")[0].strip()
            kosten[t["veld"]] = {"waarde": t["waarde"], "bron": t.get("bron") or url_b, "datum": datum(kolom(rij_b, "Datum")), "bron_url": url_b}
            if t.get("toelichting"):
                kosten[t["veld"]]["toelichting"] = t["toelichting"]
        uit_modellen.append({
            "id": mid, "slug": slugify(naam), "naam": naam, "merk": rij.get("merk"), "model": rij.get("model"),
            "kosten": kosten,
            "specs": specs,
            "scores": scores,
            "reviews_gelezen": gelezen,
            "beschikbaarheid": BESCHIKBAARHEID_BESLUIT.get(mid) or (None if leeg(rij.get("beschikbaarheid")) else norm(rij.get("beschikbaarheid"))),
            **({"niveau": "basis"} if basis else {}),
            "verbinding": verbinding,
            "reviews": r_uit,
            **bol_velden(bol_blad.get(mid), rapport, mid),
            **coolblue_velden(coolblue_blad.get(mid), rapport, mid),
            **amazon_velden(amazon_blad.get(mid), rapport, mid),
            "prijs": laagste,
            "fabrikant_url": fabrikant_url,
            # Teksten voor de productbox (scripts/modellen_teksten.json, aangeleverd door Mandy, 6 oktober 2026)
            "beste_voor": teksten.get(mid, {}).get("beste_voor"),
            "pluspunten": teksten.get(mid, {}).get("pluspunten") or [],
            "minpunten": teksten.get(mid, {}).get("minpunten") or [],
            # Analyse per model (scripts/modellen_analyse.json, aangeleverd door Mandy, 7 oktober 2026)
            "analyse": analyse.get(mid, {}).get("analyse"),
        })

    bekend = {m["id"] for m in uit_modellen}
    rapport["teksten_zonder_model"] = sorted(k for k in teksten if k not in bekend)
    rapport["teksten_toegevoegd"] = sorted(k for k in teksten if k in bekend)
    rapport["analyse_toegevoegd"] = sorted(k for k in analyse if k in bekend)
    rapport["analyse_zonder_model"] = sorted(k for k in analyse if k not in bekend)
    data = {
        "_uitleg": "Gegenereerd uit het modelbestand door scripts/excel_naar_json.py. Niet met de hand bewerken: "
                   "pas het Excel-bestand aan en draai het script opnieuw. Waarde null = geen bron, niet gevonden, "
                   "niet geopend of tegenstrijdig zonder gekozen waarde.",
        "gegenereerd": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "bronbestand": args.xlsx.split("/")[-1],
        "scoremodel": SCOREMODEL_VERSIE,
        "algemeen": {"stroomprijs_per_kwh": {"waarde": None, "bron": None, "datum": None},
                     "prijzen_gecontroleerd_op": max(prijsdatums) if prijsdatums else None,
                     "prijs_max_dagen": PRIJS_MAX_DAGEN},
        "modellen": uit_modellen,
    }
    with open(args.uit, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(json.dumps({"geschreven": args.uit, "modellen": len(uit_modellen), **rapport}, ensure_ascii=False, indent=2))
    if args.upload:
        upload(args.upload, args.gebruiker, data)


def upload(site, gebruiker, data):
    """POST naar /wp-json/rmk/v1/modellen. Het toepassingswachtwoord komt uit de omgevingsvariabele
    RMK_WP_APP_PASSWORD (nooit als argument, nooit in een bestand in de repository)."""
    import base64, os, urllib.request, urllib.error
    pw = os.environ.get("RMK_WP_APP_PASSWORD")
    if not gebruiker or not pw:
        sys.exit("Upload: geef --gebruiker en zet RMK_WP_APP_PASSWORD in de omgeving.")
    req = urllib.request.Request(site.rstrip("/") + "/wp-json/rmk/v1/modellen", method="POST",
                                 data=json.dumps(data, ensure_ascii=False).encode("utf-8"),
                                 headers={"Content-Type": "application/json",
                                          "Authorization": "Basic " + base64.b64encode(f"{gebruiker}:{pw}".encode()).decode()})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            print("Upload gelukt:", r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"Upload geweigerd (HTTP {e.code}): {e.read().decode()[:500]}")


if __name__ == "__main__":
    main()
