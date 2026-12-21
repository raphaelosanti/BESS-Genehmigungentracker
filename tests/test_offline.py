"""Offline-Test ohne Netz: Erkennung, Typ, Kennzahlen, Projektzuordnung, Excel, GeoJSON, STAND.md.
Aufruf:  python tests/test_offline.py"""
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import bess_beschluesse as b  # noqa: E402

q = b.Quelle("Gemeinde Brunn", "Mecklenburgische Seenplatte", "html", "https://example.invalid", "Mecklenburg-Vorpommern")

FAELLE = [
    # (Titel, Text, erwarteter Typ, MW, MWh, privilegiert, Konzept)
    ("Vorhabenbezogener Bebauungsplan Nr. 11 „Batteriespeicher Rossower Weg“ – Aufstellungsbeschluss gemäß § 2 Abs. 1 BauGB",
     "Die Gemeindevertretung der Gemeinde Brunn beschließt die Aufstellung. Vorhabenträger ist die Muster Storage GmbH. "
     "Geplant ist ein Batteriespeicher mit 100 MW und 200 MWh auf 2,5 ha, Anschluss am Umspannwerk.",
     "Aufstellungsbeschluss", 100.0, 200.0, "", "Netzanschluss Umspannwerk"),
    ("Bauantrag Errichtung Batteriegroßspeicher – gemeindliches Einvernehmen nach § 36 BauGB",
     "Der Bauausschuss erteilt das Einvernehmen. Das Vorhaben ist nach § 35 Abs. 1 Nr. 12 BauGB privilegiert. 1,2 GWh, 300 MW.",
     "Bauantrag/Einvernehmen", 300.0, 1200.0, "§ 35 Abs. 1 Nr. 11/12 BauGB", "Großspeicher (Stand-alone)"),
    ("Öffentliche Bekanntmachung: Genehmigungsbescheid für die Errichtung eines Batteriespeichers",
     "Die immissionsschutzrechtliche Genehmigung wurde erteilt.", "Baugenehmigung erteilt", None, None, "", ""),
    ("Bebauungsplan „Solarpark Nord mit Batteriespeicher“ – Satzungsbeschluss",
     "Der Gemeinderat fasst den Satzungsbeschluss gemäß § 10 Abs. 1 BauGB für den Solarpark mit Batteriespeicher.",
     "Satzungsbeschluss", None, None, "", "Co-Location PV"),
]
NEGATIV = ["Anschaffung eines E-Fahrzeugs mit Batterie für das Ordnungsamt", "Satzung über die Abfallbeseitigung: Entsorgung von Altbatterien", "Wärmespeicher Nahwärmenetz Neubaugebiet", "Regenwasserspeicher Grundschule", "Pumpspeicherkraftwerk Planung"]


def main() -> int:
    fehler = 0
    for t in NEGATIV:
        if b.BESS_RE.search(t):
            print("FALSCH POSITIV:", t)
            fehler += 1
    res = []
    for i, (titel, text, typ, mw, mwh, priv, konz) in enumerate(FAELLE):
        roh = {"titel": titel, "datum": f"2025-0{i + 1}-15", "text": titel + "\n" + text, "link": f"https://example.invalid/{i}"}
        if not b.BESS_RE.search(titel):
            print("NICHT ERKANNT:", titel)
            fehler += 1
            continue
        e = b.extrahiere_heuristisch(roh, q)
        for name, ist, soll in [("Typ", e.beschlusstyp, typ), ("MW", e.leistung_mw, mw), ("MWh", e.kapazitaet_mwh, mwh),
                                ("privilegiert", e.privilegiert, priv), ("Konzept", e.konzept, konz)]:
            if ist != soll:
                print(f"FALSCH [{titel[:45]}…] {name}: ist {ist!r}, soll {soll!r}")
                fehler += 1
        res.append(e)
    # Projektzuordnung: Fall 1 und eine zweite Vorlage zum selben Plan -> eine ID
    zweite = b.extrahiere_heuristisch({"titel": "Vorhabenbezogener Bebauungsplan Nr. 11 „Batteriespeicher Rossower Weg“ – Entwurfs- und Auslegungsbeschluss",
                                       "datum": "2025-09-01", "text": "Auslegungsbeschluss Gemeinde Brunn Nr. 11 „Batteriespeicher Rossower Weg“", "link": "https://example.invalid/z"}, q)
    res.append(zweite)
    b.ordne_projekte_zu(res, "MV")
    if res[0].projekt_id != zweite.projekt_id or not res[0].projekt_id.startswith("BESS-MV-"):
        print("PROJEKT-ID:", res[0].projekt_id, zweite.projekt_id)
        fehler += 1
    ph = b.phase_fuer([res[1]])
    if ph != "Bauantrag/Einvernehmen":
        print("PHASE:", ph)
        fehler += 1
    with tempfile.TemporaryDirectory() as tmp:
        x = os.path.join(tmp, "t.xlsx")
        b.schreibe_excel(res, [q], x, [("Gemeinde Brunn", "ok", len(res))])
        g = os.path.join(tmp, "t.geojson")
        # Koordinaten für den Export-Test setzen
        import openpyxl
        wb = openpyxl.load_workbook(x)
        ws = wb["Projekte"]
        kopf = [c.value for c in ws[1]]
        for r in range(2, ws.max_row + 1):
            ws.cell(r, kopf.index("Breitengrad (lat)") + 1).value = 53.5
            ws.cell(r, kopf.index("Längengrad (lon)") + 1).value = 13.2
        wb.save(x)
        subprocess.run([sys.executable, os.path.join(ROOT, "src", "ausgabe.py"), "geojson", x, g], check=True)
        import json
        feats = json.load(open(g, encoding="utf-8"))["features"]
        if not feats or feats[0]["properties"]["Element"] != "Battery Storage":
            print("GEOJSON leer/falsch")
            fehler += 1
        print("Projekte im GeoJSON:", len(feats), "| Beispiel:", {k: feats[0]["properties"][k] for k in ("Name", "Phase", "Power_MW", "Capacity_MWh", "Privileged_35_BauGB")})
    print("OK" if not fehler else f"{fehler} Fehler")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
