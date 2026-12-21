"""Abgleich der gefundenen Vorhaben mit dem Marktstammdatenregister (MaStR).

Zweck: Zeigen, ob ein Vorhaben aus dem Tracker schon im MaStR steht (geplant, in Betrieb) und wie viele Großspeicher
es in derselben Gemeinde schon gibt. Das ist ein Plausibilitätscheck und zugleich ein Hinweis auf Gemeinden, in denen
Speicher gemeldet sind, der Tracker aber nichts gefunden hat (Lücken in der Abdeckung).

Zwei Schritte, getrennt, weil der erste groß ist (Gesamtdatenexport, mehrere GB) und nur in GitHub Actions läuft:

  python src/mastr_abgleich.py laden  [--zip DATEI]   Gesamtdatenexport laden (oder lokale ZIP), Stromspeicher >= 1 MW
                                                      streamend auslesen -> daten/mastr_speicher.csv (klein, wird committet)
  python src/mastr_abgleich.py abgleich               daten/beschluesse/*.jsonl gegen daten/mastr_speicher.csv abgleichen
                                                      -> daten/mastr_abgleich.json (Projekt-ID -> Text) und
                                                         daten/mastr_luecken.csv (Gemeinden mit MaStR-Speichern, aber ohne Projekt)

Datenquelle: Marktstammdatenregister der Bundesnetzagentur, Datenlizenz Deutschland – Namensnennung 2.0.
Die Feldnamen der XML-Dateien (EinheitenStromSpeicher_*.xml) werden tolerant gelesen, weil die Revision des Exports sie
ändern kann; fehlt ein erwartetes Feld, bricht `laden` mit einer klaren Meldung ab statt leere Daten zu schreiben.
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import re
import sys
import tempfile
import zipfile
from collections import defaultdict
from xml.etree import ElementTree as ET

MIN_KW = 1000.0                 # Großspeicher: Bruttoleistung > 999 kW (so definiert auch die Bundesnetzagentur)
DOWNLOAD_SEITE = "https://www.marktstammdatenregister.de/MaStR/Datendownload"
EXPORT_RE = re.compile(r"https://download\.marktstammdatenregister\.de/Gesamtdatenexport_\d{8}[^\"'<> ]*\.zip")
SPALTEN = ["mastr_nr", "gemeinde", "plz", "ort", "landkreis", "bundesland_code", "leistung_kw", "kapazitaet_kwh",
           "status_code", "inbetriebnahme", "technologie_code", "name"]

# mögliche Feldnamen je Spalte (Kleinbuchstaben, ohne Sonderzeichen); der erste vorhandene gewinnt
FELDER = {
    "mastr_nr": ["einheitmastrnummer", "mastrnummer"],
    "gemeinde": ["gemeinde"],
    "plz": ["postleitzahl", "plz"],
    "ort": ["ort"],
    "landkreis": ["landkreis"],
    "bundesland_code": ["bundesland"],
    "leistung_kw": ["bruttoleistung", "nettonennleistung"],
    "kapazitaet_kwh": ["nutzbarespeicherkapazitaet", "speicherkapazitaet"],
    "status_code": ["einheitbetriebsstatus", "betriebsstatus"],
    "inbetriebnahme": ["inbetriebnahmedatum"],
    "technologie_code": ["speichertechnologie", "technologie", "batterietechnologie"],
    "name": ["nameStromerzeugungseinheit".lower(), "einheitname", "anzeigename"],
}
# Katalogwerte laut Gesamtdatenexport-Dokumentation (Betriebsstatus); unbekannte Codes bleiben als Zahl stehen
PUMPSPEICHER = {"1537"}          # Katalogwert Speichertechnologie "Pumpspeicher" (Batterie = 524); Pumpspeicher sind keine BESS
# Bundesland-Codes des MaStR (Katalog der Gesamtdatenexport-Dateien), empirisch gegen die Gemeindenamen der Quellenlisten geprüft
BUNDESLAND = {"1400": "Brandenburg", "1401": "Berlin", "1402": "Baden-Württemberg", "1403": "Bayern", "1404": "Bremen",
              "1405": "Hessen", "1406": "Hamburg", "1407": "Mecklenburg-Vorpommern", "1408": "Niedersachsen",
              "1409": "Nordrhein-Westfalen", "1410": "Rheinland-Pfalz", "1411": "Schleswig-Holstein", "1412": "Saarland",
              "1413": "Sachsen", "1414": "Sachsen-Anhalt", "1415": "Thüringen"}
STATUS = {"31": "in Planung", "35": "in Betrieb", "37": "vorübergehend stillgelegt", "38": "endgültig stillgelegt"}


def _k(tag: str) -> str:
    return re.sub(r"[^a-z]", "", tag.split("}")[-1].lower())


def _zahl(s) -> float | None:
    try:
        return float(str(s).replace(",", ".")) if s not in (None, "") else None
    except ValueError:
        return None


def lese_einheiten(xml_stream):
    """Streamend: je Speichereinheit ein dict mit den Spalten aus SPALTEN (leere Felder = '')."""
    for _, el in ET.iterparse(xml_stream, events=("end",)):
        t = _k(el.tag)
        if t.startswith("einheitstromspeicher") and len(el):
            kinder = {_k(c.tag): (c.text or "").strip() for c in el}
            zeile = {s: next((kinder[f] for f in FELDER[s] if kinder.get(f)), "") for s in SPALTEN}
            yield zeile
            el.clear()


def laden(zip_pfad: str, ziel: str) -> int:
    n_gesamt = n_gross = 0
    zeilen = []
    with zipfile.ZipFile(zip_pfad) as z:
        namen = [n for n in z.namelist() if re.search(r"EinheitenStromSpeicher.*\.xml$", n, re.I)]
        if not namen:
            sys.exit("Im Gesamtdatenexport keine Datei EinheitenStromSpeicher_*.xml gefunden – Revision des Exports geändert?")
        for n in sorted(namen):
            with z.open(n) as f:
                for r in lese_einheiten(f):
                    n_gesamt += 1
                    kw = _zahl(r["leistung_kw"])
                    if kw is None or kw < MIN_KW or r["technologie_code"] in PUMPSPEICHER:
                        continue
                    n_gross += 1
                    zeilen.append(r)
    if n_gesamt == 0 or n_gross == 0:
        sys.exit(f"{n_gesamt} Speichereinheiten gelesen, davon {n_gross} >= 1 MW: Feldnamen passen nicht zum Export. "
                 f"Abbruch, damit keine leere Datei committet wird.")
    os.makedirs(os.path.dirname(ziel) or ".", exist_ok=True)
    with open(ziel, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, SPALTEN)
        w.writeheader()
        w.writerows(sorted(zeilen, key=lambda r: (r["gemeinde"], r["mastr_nr"])))
    print(f"{n_gesamt} Stromspeicher im Export, {n_gross} mit >= 1 MW -> {ziel}")
    return 0


def herunterladen(ziel_dir: str) -> str:
    import requests
    s = requests.Session()
    s.headers["User-Agent"] = "BESS-Genehmigungstracker/0.1 (MaStR-Abgleich)"
    seite = s.get(DOWNLOAD_SEITE, timeout=60)
    seite.raise_for_status()
    links = EXPORT_RE.findall(seite.text)
    if not links:
        sys.exit("Auf der MaStR-Downloadseite wurde kein Link auf den Gesamtdatenexport gefunden (Seite geändert?). "
                 "Alternative: ZIP von Hand laden und mit --zip übergeben.")
    url = sorted(set(links))[-1]
    pfad = os.path.join(ziel_dir, "mastr_gesamtexport.zip")
    print("Lade", url, flush=True)
    with s.get(url, stream=True, timeout=120) as r:
        r.raise_for_status()
        with open(pfad, "wb") as f:
            for block in r.iter_content(1 << 20):
                f.write(block)
    return pfad


# ------------------------------------------------------------------ Abgleich
def norm_gemeinde(s: str) -> str:
    s = (s or "").lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r",.*$", "", s)
    s = re.sub(r"\b(stadt|gemeinde|markt|ortsgemeinde|hansestadt|universitätsstadt|kreisstadt|landeshauptstadt)\b", " ", s)
    s = s.replace("ß", "ss").replace("-", " ")
    return re.sub(r"\s+", " ", s).strip()


def lade_mastr(pfad: str) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    with open(pfad, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["technologie_code"] in PUMPSPEICHER or (not r["gemeinde"] and not r["ort"]):
                continue          # Pumpspeicher (auch aus dem Ausland) und Einheiten ohne Ortsangabe taugen nicht zum Gemeindeabgleich
            for key in {norm_gemeinde(r["gemeinde"]), norm_gemeinde(r["ort"])} - {""}:
                out[key].append(r)
    return out


def text_einheit(r: dict) -> str:
    kw = _zahl(r["leistung_kw"]) or 0
    kwh = _zahl(r["kapazitaet_kwh"])
    st = STATUS.get(r["status_code"], f"Status {r['status_code']}" if r["status_code"] else "Status unbekannt")
    teile = [r["mastr_nr"], f"{kw / 1000:g} MW"]
    if kwh:
        teile.append(f"{kwh / 1000:g} MWh")
    teile.append(st)
    if r["inbetriebnahme"]:
        teile.append(r["inbetriebnahme"][:10])
    return ", ".join(teile)


def bewerte(projekt_mw: float | None, einheiten: list[dict]) -> str:
    if not einheiten:
        return "kein Großspeicher (≥ 1 MW) im MaStR in dieser Gemeinde"
    if projekt_mw:
        passend = [e for e in einheiten if 0.7 <= (_zahl(e["leistung_kw"]) or 0) / 1000 / projekt_mw <= 1.4]
        if passend:
            return "Treffer (Leistung ±30 %): " + "; ".join(text_einheit(e) for e in passend[:3])
        return (f"{len(einheiten)} Großspeicher in der Gemeinde im MaStR, keiner mit passender Leistung "
                f"({projekt_mw:g} MW): " + "; ".join(text_einheit(e) for e in einheiten[:3]))
    return f"{len(einheiten)} Großspeicher in der Gemeinde im MaStR (Leistung des Vorhabens unbekannt): " + \
        "; ".join(text_einheit(e) for e in einheiten[:3])


def abgleich(daten: str) -> int:
    pfad = os.path.join(daten, "mastr_speicher.csv")
    if not os.path.exists(pfad):
        sys.exit(f"{pfad} fehlt – zuerst `laden` ausführen (Workflow mastr.yml).")
    mastr = lade_mastr(pfad)
    projekte: dict[str, dict] = {}
    for p in sorted(glob.glob(os.path.join(daten, "beschluesse", "*.jsonl"))):
        with open(p, encoding="utf-8") as f:
            for zeile in f:
                if not zeile.strip():
                    continue
                d = json.loads(zeile)
                pid = d.get("projekt_id")
                if not pid:
                    continue
                pr = projekte.setdefault(pid, {"gemeinde": d.get("gemeinde", ""), "mw": None})
                if d.get("leistung_mw"):
                    pr["mw"] = d["leistung_mw"]
    ergebnis = {pid: bewerte(pr["mw"], mastr.get(norm_gemeinde(pr["gemeinde"]), [])) for pid, pr in projekte.items()}
    mit = {norm_gemeinde(pr["gemeinde"]) for pr in projekte.values()}
    luecken = []
    for key, einheiten in mastr.items():
        if key in mit:
            continue
        for e in einheiten:
            if norm_gemeinde(e["gemeinde"]) == key and e["bundesland_code"]:
                luecken.append(e)
    with open(os.path.join(daten, "mastr_abgleich.json"), "w", encoding="utf-8") as f:
        json.dump(ergebnis, f, ensure_ascii=False, indent=1, sort_keys=True)
    with open(os.path.join(daten, "mastr_luecken.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, SPALTEN)
        w.writeheader()
        w.writerows(sorted(luecken, key=lambda r: (r["bundesland_code"], r["gemeinde"])))
    # Lückengemeinden ohne jede Quelle in quellen/*.csv: dort kann der Tracker nichts finden, solange keine Quelle ergänzt wird
    quellnamen = set()
    for qf in glob.glob(os.path.join(os.path.dirname(os.path.abspath(daten)) or ".", "quellen", "*.csv")):
        with open(qf, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r.get("name") and not r["name"].startswith("#"):
                    quellnamen.add((r.get("bundesland") or "Brandenburg", norm_gemeinde(r["name"])))
    ohne = defaultdict(lambda: {"n": 0, "mw": 0.0, "landkreis": ""})
    for e in luecken:
        k = (BUNDESLAND.get(e["bundesland_code"], e["bundesland_code"]), norm_gemeinde(e["gemeinde"]))
        if quellnamen and k not in quellnamen:
            o = ohne[(k[0], e["gemeinde"])]
            o["n"] += 1
            o["mw"] += (_zahl(e["leistung_kw"]) or 0) / 1000
            o["landkreis"] = o["landkreis"] or e["landkreis"]
    if quellnamen:
        with open(os.path.join(daten, "mastr_luecken_ohne_quelle.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["bundesland", "gemeinde", "landkreis", "anzahl_speicher", "summe_mw"])
            for (bl, g), o in sorted(ohne.items(), key=lambda kv: -kv[1]["mw"]):
                w.writerow([bl, g, o["landkreis"], o["n"], f"{o['mw']:.1f}"])
        print(f"{len(ohne)} Lückengemeinden haben keine Quelle in quellen/*.csv (daten/mastr_luecken_ohne_quelle.csv)")
    treffer = sum(1 for t in ergebnis.values() if t.startswith("Treffer"))
    print(f"{len(ergebnis)} Projekte abgeglichen, {treffer} mit passendem MaStR-Eintrag; "
          f"{len(luecken)} MaStR-Großspeicher in Gemeinden ohne Projekt (daten/mastr_luecken.csv)")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modus", choices=["laden", "abgleich"])
    ap.add_argument("--zip", help="lokaler Gesamtdatenexport statt Download")
    ap.add_argument("--daten", default="daten")
    a = ap.parse_args(argv)
    if a.modus == "abgleich":
        return abgleich(a.daten)
    with tempfile.TemporaryDirectory() as tmp:
        zip_pfad = a.zip or herunterladen(tmp)
        return laden(zip_pfad, os.path.join(a.daten, "mastr_speicher.csv"))


if __name__ == "__main__":
    sys.exit(main())
