"""Ausgabe des BESS-Genehmigungstrackers: GeoJSON für die Karte und STAND.md (Kennzahlen, Verlauf, Ereignisse).

  python src/ausgabe.py geojson ausgabe/BESS_Genehmigungen_Gesamt.xlsx ausgabe/BESS_Projekte.geojson
  python src/ausgabe.py geojson ausgabe/BESS_Genehmigungen_Gesamt.xlsx ausgabe/BESS_Fruehphase.geojson --nur-aufstellung
  python src/ausgabe.py stand
"""
from __future__ import annotations

import csv
import datetime as dt
import glob
import json
import os
import sys
from collections import Counter, defaultdict

import openpyxl

# ---------------------------------------------------------------- GeoJSON
_DOC_geojson = """GeoJSON-Export des BESS-Genehmigungstrackers (Blatt "Projekte" der Gesamt-Excel).

Ein Feature je Vorhaben, Geometrie = Point [lon, lat] (WGS84). Die Properties lehnen sich an das PV-Beschlussregister an
(Name, Operator, Element, Type, Status, Phase, ...), damit beide Dateien in derselben Auswertung (GDI-Karte) nebeneinander
verwendet werden können.

Aufruf:
    python src/ausgabe.py geojson ausgabe/BESS_Genehmigungen_Gesamt.xlsx ausgabe/BESS_Projekte.geojson
    python src/ausgabe.py geojson ausgabe/BESS_Genehmigungen_Gesamt.xlsx ausgabe/BESS_Fruehphase.geojson --nur-aufstellung
"""


def num(v):
    try:
        return float(v) if v not in (None, "") else None
    except (TypeError, ValueError):
        return None


def baue(xlsx: str, nur_aufstellung: bool = False) -> dict:
    ws = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)["Projekte"]
    zeilen = ws.iter_rows(values_only=True)
    kopf = [str(k) for k in next(zeilen)]
    features, ohne_koord = [], 0
    for z in zeilen:
        r = dict(zip(kopf, z))
        lat, lon = num(r.get("Breitengrad (lat)")), num(r.get("Längengrad (lon)"))
        if lat is None or lon is None:
            ohne_koord += 1
            continue
        auf = r.get("Aufstellungsbeschluss (Datum)") or ""
        if nur_aufstellung and not auf:
            continue
        mw, mwh = num(r.get("Leistung (MW)")), num(r.get("Kapazität (MWh)"))
        features.append({
            "type": "Feature",
            "properties": {
                "Name": r.get("Planname") or r.get("Projekt-ID"),
                "Project_ID": r.get("Projekt-ID"),
                "Operator": r.get("Projektentwickler") or "N/A",
                "Element": "Battery Storage",
                "Type": r.get("Aufstellungskonzept") or "N/A",
                "Status": r.get("Status"),
                "Aufstellungsbeschluss": bool(auf),
                "Aufstellungsbeschluss_Date": auf if str(auf)[:2] == "20" else None,
                "Phase": r.get("Phase"),
                "Privileged_35_BauGB": bool(r.get("Privilegiert (§ 35 BauGB)")),
                "Evidence": r.get("Relevanz") or "unsicher",
                "MaStR": r.get("MaStR-Abgleich") or None,
                "Last_Decision": r.get("Letzter Beschluss"),
                "Last_Decision_Date": r.get("Datum letzter Beschluss"),
                "First_Decision_Date": r.get("Erster Beschluss (Datum)"),
                "Municipality": r.get("Gemeinde"),
                "District": r.get("Landkreis"),
                "State": r.get("Bundesland"),
                "Area_ha": num(r.get("Fläche (ha)")),
                "Power_MW": mw,
                "Capacity_MWh": mwh,
                "Added Capacity": f"{mw:g} MVA" if mw else "N/A MVA",
                "Location_Accuracy": r.get("Koordinaten-Genauigkeit"),
                "Source_Links": [l for l in (r.get("Links") or "").split("\n") if l],
            },
            "geometry": {"type": "Point", "coordinates": [lon, lat]},
        })
    print(f"{len(features)} Projekte exportiert, {ohne_koord} ohne Koordinaten übersprungen")
    return {"type": "FeatureCollection", "features": features}


def main_geojson() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(_DOC_geojson + "\n  Option --nur-aufstellung: nur Projekte mit Aufstellungsbeschluss")
    with open(args[1], "w", encoding="utf-8") as f:
        json.dump(baue(args[0], "--nur-aufstellung" in sys.argv), f, ensure_ascii=False, indent=1)
    return 0


# ---------------------------------------------------------------- STAND.md
_DOC_stand = """STAND.md automatisch erzeugen: was ist bisher passiert, was ist neu.

Liest nur Dateien des Repos (daten/, quellen/) und schreibt

  STAND.md                 Kennzahlen, Verlauf, Ereignisse, Projekte je Land und Phase
  daten/verlauf.csv        eine Zeile pro Lauf (Kennzahlen), wird fortgeschrieben
  daten/ereignisse.csv     Protokoll: neue Projekte, erkannte Aufstellungsbeschlüsse, Phasenwechsel
  daten/projektstand.json  letzter bekannter Stand je Projekt (Vergleichsbasis für die Ereignisse)

Aufruf (am Ende jedes Laufs):  python src/ausgabe.py stand
Beim ersten Aufruf werden vorhandene Projekte nur als Ausgangsstand übernommen, nicht als Ereignis gemeldet.
"""

LAENDER = ["Baden-Württemberg", "Bayern", "Berlin", "Brandenburg", "Bremen", "Hamburg", "Hessen",
           "Mecklenburg-Vorpommern", "Niedersachsen", "Nordrhein-Westfalen", "Rheinland-Pfalz", "Saarland",
           "Sachsen", "Sachsen-Anhalt", "Schleswig-Holstein", "Thüringen"]
VERLAUF_FELDER = ["datum", "projekte", "aufstellung", "bauantrag_oder_genehmigung", "privilegiert", "unklar_projekte",
                  "beschluesse", "unklar_beschluesse", "quellen", "quellen_geprueft", "gemeinden_geprueft", "gemeinden_ris",
                  "gemeinden_kein_ris", "gemeinden_ungeprueft"]
PHASEN = ["Frühphase", "Auslegung/Abwägung", "Satzung/rechtskräftig", "Bauantrag/Einvernehmen", "Baugenehmigung erteilt", "Unklar"]


def phase_fuer(typen: set[str]) -> str:
    if "Baugenehmigung erteilt" in typen:
        return "Baugenehmigung erteilt"
    if "Bauantrag/Einvernehmen" in typen:
        return "Bauantrag/Einvernehmen"
    if typen & {"Satzungsbeschluss", "Inkrafttreten/Bekanntmachung"}:
        return "Satzung/rechtskräftig"
    if typen & {"Entwurfs-/Auslegungsbeschluss", "Abwägungsbeschluss"}:
        return "Auslegung/Abwägung"
    if typen & {"Aufstellungsbeschluss", "Frühzeitige Beteiligung"}:
        return "Frühphase"
    return "Unklar"


def lade_beschluesse(daten: str) -> list[dict]:
    out = []
    for f in sorted(glob.glob(os.path.join(daten, "beschluesse", "*.jsonl"))):
        with open(f, encoding="utf-8") as fh:
            for zeile in fh:
                zeile = zeile.strip()
                if zeile:
                    out.append(json.loads(zeile))
    return out


def lade_csv(pfad: str) -> list[dict]:
    if not os.path.exists(pfad):
        return []
    with open(pfad, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def projekte_aus(beschluesse: list[dict]) -> dict[str, dict]:
    pro: dict[str, list[dict]] = defaultdict(list)
    for b in beschluesse:
        if b.get("projekt_id"):
            pro[b["projekt_id"]].append(b)
    res = {}
    for pid, ev in pro.items():
        echt = [e for e in ev if not e.get("negativ")]
        typen = {e["beschlusstyp"] for e in echt}
        aufst = sorted(e["datum"] for e in echt if e["beschlusstyp"] == "Aufstellungsbeschluss" and e.get("datum"))
        res[pid] = {"gemeinde": ev[0].get("gemeinde", ""), "land": ev[0].get("bundesland", ""),
                    "planname": next((e.get("planname") for e in ev if e.get("planname")), ""),
                    "phase": phase_fuer(typen), "aufstellung": "Aufstellungsbeschluss" in typen,
                    "bau": bool(typen & {"Bauantrag/Einvernehmen", "Baugenehmigung erteilt"}),
                    "privilegiert": any(e.get("privilegiert") for e in ev),
                    "relevanz": max((e.get("relevanz") or "unsicher" for e in ev),
                                    key=lambda r: {"sicher": 3, "wahrscheinlich": 2}.get(r, 1)),
                    "aufstellung_datum": aufst[0] if aufst else "", "beschluesse": len(ev)}
    return res


def ereignisse_bestimmen(proj: dict[str, dict], alt: dict, heute: str) -> list[dict]:
    if not alt:
        return []                                   # erster Lauf: nur Ausgangsstand
    ev = []
    for pid, p in sorted(proj.items()):
        a = alt.get(pid)
        name = p["planname"] or p["gemeinde"]
        if a is None:
            ev.append({"datum": heute, "art": "neues Projekt", "projekt_id": pid, "gemeinde": p["gemeinde"],
                       "land": p["land"], "text": f"{name} (Phase: {p['phase']})"})
            continue
        if p["aufstellung"] and not a.get("aufstellung"):
            ev.append({"datum": heute, "art": "Aufstellungsbeschluss erkannt", "projekt_id": pid,
                       "gemeinde": p["gemeinde"], "land": p["land"],
                       "text": f"{name}, Beschluss vom {p['aufstellung_datum'] or 'unbekanntem Datum'}"})
        if p["phase"] != a.get("phase"):
            ev.append({"datum": heute, "art": "Phase geändert", "projekt_id": pid, "gemeinde": p["gemeinde"],
                       "land": p["land"], "text": f"{name}: {a.get('phase')} → {p['phase']}"})
    return ev


def md_tabelle(kopf: list[str], zeilen: list[list], rechts_ab: int = 1) -> list[str]:
    out = ["| " + " | ".join(kopf) + " |",
           "|" + "|".join("---" if i < rechts_ab else "---:" for i in range(len(kopf))) + "|"]
    out += ["| " + " | ".join(str(c) for c in z) + " |" for z in zeilen]
    return out


def mastr_zeilen(daten: str) -> list[str]:
    pfad = os.path.join(daten, "mastr_abgleich.json")
    if not os.path.exists(pfad):
        return ["- **MaStR-Abgleich:** noch nicht gelaufen (Workflow `MaStR-Abgleich`)"]
    with open(pfad, encoding="utf-8") as f:
        erg = json.load(f)
    treffer = sum(1 for t in erg.values() if t.startswith("Treffer"))
    luecken = len(lade_csv(os.path.join(daten, "mastr_luecken.csv"))) if os.path.exists(os.path.join(daten, "mastr_luecken.csv")) else 0
    return [f"- **MaStR-Abgleich:** {treffer} von {len(erg)} Projekten mit passendem Eintrag im Marktstammdatenregister; "
            f"{luecken} MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)"]


def main_stand() -> int:
    import argparse
    ap = argparse.ArgumentParser(description=_DOC_stand, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--daten", default="daten")
    ap.add_argument("--out", default="STAND.md")
    a = ap.parse_args()
    heute = dt.date.today().isoformat()

    beschluesse = lade_beschluesse(a.daten)
    proj = projekte_aus(beschluesse)
    gem = lade_csv(os.path.join(a.daten, "gemeinden.csv"))
    quellen = []
    for f in sorted(glob.glob("quellen/*.csv")):
        quellen += [q for q in lade_csv(f) if not (q.get("name") or "").startswith("#")]
    nach_typ = Counter((q.get("typ") or "?") for q in quellen)

    zuletzt: dict[tuple[str, str], str] = {}
    for f in glob.glob(os.path.join(a.daten, "marken", "*.json")):
        try:
            with open(f, encoding="utf-8") as fh:
                m = json.load(fh)
        except (OSError, ValueError):
            continue
        for name, v in m.items():
            if isinstance(v, dict) and v.get("zuletzt"):
                zuletzt[(name, os.path.basename(f))] = v["zuletzt"]
    letzter_lauf = max(zuletzt.values(), default="–")
    gz = Counter(g["ris_status"] or "ungeprüft" for g in gem)

    pl = defaultdict(Counter)
    for p in proj.values():
        pl[p["land"]]["projekte"] += 1
        pl[p["land"]]["aufst"] += p["aufstellung"]
        pl[p["land"]]["bau"] += p["bau"]
        pl[p["land"]][p["phase"]] += 1
    unklar_b = sum(1 for b in beschluesse if b["beschlusstyp"] == "Unklar")

    zeile = {"datum": heute, "projekte": len(proj), "aufstellung": sum(p["aufstellung"] for p in proj.values()),
             "bauantrag_oder_genehmigung": sum(p["bau"] for p in proj.values()),
             "privilegiert": sum(p["privilegiert"] for p in proj.values()),
             "unklar_projekte": sum(1 for p in proj.values() if p["phase"] == "Unklar"),
             "beschluesse": len(beschluesse), "unklar_beschluesse": unklar_b,
             "quellen": len(quellen), "quellen_geprueft": len(zuletzt),
             "gemeinden_geprueft": len(gem) - gz["ungeprüft"], "gemeinden_ris": gz["gefunden"],
             "gemeinden_kein_ris": gz["kein_ris"], "gemeinden_ungeprueft": gz["ungeprüft"]}
    vpfad = os.path.join(a.daten, "verlauf.csv")
    verlauf = [r for r in lade_csv(vpfad) if r["datum"] != heute]
    vorher = verlauf[-1] if verlauf else None
    verlauf.append({k: str(v) for k, v in zeile.items()})
    with open(vpfad, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, VERLAUF_FELDER, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(verlauf)

    spfad = os.path.join(a.daten, "projektstand.json")
    alt = {}
    if os.path.exists(spfad):
        with open(spfad, encoding="utf-8") as f:
            alt = json.load(f)
    neu_ev = ereignisse_bestimmen(proj, alt, heute)
    epfad = os.path.join(a.daten, "ereignisse.csv")
    ereignisse = lade_csv(epfad)
    bekannt = {(e["datum"], e["art"], e["projekt_id"], e["text"]) for e in ereignisse}
    ereignisse += [e for e in neu_ev if (e["datum"], e["art"], e["projekt_id"], e["text"]) not in bekannt]
    with open(epfad, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["datum", "art", "projekt_id", "gemeinde", "land", "text"])
        w.writeheader()
        w.writerows(ereignisse)
    with open(spfad, "w", encoding="utf-8") as f:
        json.dump({k: {"phase": v["phase"], "aufstellung": v["aufstellung"]} for k, v in proj.items()}, f,
                  ensure_ascii=False, indent=0, sort_keys=True)

    def delta(key: str) -> str:
        if not vorher:
            return ""
        d = int(zeile[key]) - int(vorher.get(key) or 0)
        return f" ({d:+d} seit {vorher['datum']})" if d else f" (unverändert seit {vorher['datum']})"

    md = [f"# Stand des BESS-Genehmigungstrackers ({dt.date.today().strftime('%d.%m.%Y')})", "",
          "Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, "
          "Protokoll: `daten/ereignisse.csv`.", "",
          "## Kennzahlen", "",
          f"- **Projekte:** {zeile['projekte']}{delta('projekte')}",
          f"- **davon mit Aufstellungsbeschluss (Bebauungsplan):** {zeile['aufstellung']}{delta('aufstellung')}",
          f"- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** {zeile['bauantrag_oder_genehmigung']}{delta('bauantrag_oder_genehmigung')}",
          f"- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** {zeile['privilegiert']}{delta('privilegiert')}",
          f"- **Phase noch unklar:** {zeile['unklar_projekte']} Projekte{delta('unklar_projekte')}; {unklar_b} Beschlüsse mit unklarem Typ",
          f"- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** {sum(1 for p in proj.values() if p['relevanz'] != 'unsicher')} "
          f"Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** {sum(1 for p in proj.values() if p['relevanz'] == 'unsicher')}",
          f"- **Beschlüsse insgesamt:** {zeile['beschluesse']}{delta('beschluesse')}",
          f"- **Quellen nach Art:** " + (", ".join(f"{t} {n}" for t, n in nach_typ.most_common()) or "–"),
          *mastr_zeilen(a.daten),
          f"- **Quellen:** {zeile['quellen']} angebunden, davon {len(zuletzt)} schon abgefragt; letzter Abruf {letzter_lauf}", ""]

    md += ["## Projekte je Bundesland und Phase", ""]
    zl = [[l, pl[l]["projekte"], pl[l]["aufst"], pl[l]["bau"], *[pl[l][ph] for ph in PHASEN]] for l in LAENDER if pl[l]["projekte"]]
    md += md_tabelle(["Land", "Projekte", "mit Aufstellungsbeschluss", "mit Bauantrag/Genehmigung", *PHASEN], zl) if zl else ["Noch keine Projekte."]
    md += ["", "## Neu seit dem letzten Lauf", ""]
    heute_ev = [e for e in ereignisse if e["datum"] == heute]
    md += [f"- {e['art']}: {e['gemeinde']} ({e['land']}) – {e['text'].strip()}" for e in heute_ev[:60]] or ["Nichts Neues (oder erster Lauf)."]
    md += ["", "## Grenzen", "",
           "- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), "
           "Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.",
           "- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.",
           "- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung."]
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(f"{a.out} geschrieben; Ereignisse neu: {len(neu_ev)}", file=sys.stderr)
    return 0


BEFEHLE = {"geojson": main_geojson, "stand": main_stand}


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] not in BEFEHLE:
        print("Aufruf: python src/ausgabe.py <befehl> [Optionen]\nBefehle: " + ", ".join(BEFEHLE))
        return 2
    befehl = sys.argv[1]
    sys.argv = ["python src/ausgabe.py " + befehl] + sys.argv[2:]
    return BEFEHLE[befehl]() or 0


if __name__ == "__main__":
    sys.exit(main())
