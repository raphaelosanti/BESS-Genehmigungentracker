"""Offline-Test: Relevanz-Bewertung, Zweitdurchlauf (Bekanntmachungen), MaStR-Abgleich mit synthetischem Export.
Aufruf:  python tests/test_relevanz_mastr.py"""
import json
import os
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import bess_beschluesse as b  # noqa: E402
import bess_hilfen as h  # noqa: E402
import mastr_abgleich as m  # noqa: E402

fehler = 0


def pruefe(name, ist, soll):
    global fehler
    if ist != soll:
        print(f"FALSCH {name}: ist {ist!r}, soll {soll!r}")
        fehler += 1


# 1 Relevanz
pruefe("sicher", b.bewerte_relevanz({"titel": "B-Plan „Batteriespeicher Zeven-Nord“"}), "sicher")
pruefe("Link", b.bewerte_relevanz({"titel": "Lollar: Bekanntmachung", "link": "https://x.de/bebauungsplan-batteriespeicher-auf-dem-russland.pdf"}), "wahrscheinlich")
pruefe("Foerder", b.bewerte_relevanz({"titel": "Bönen: Bekanntmachung", "link": "https://x.de/Foerderrichtlinie_Speicher2026.pdf"}), "nein")
pruefe("Abfall", b.bewerte_relevanz({"titel": "Satzung über die Abfallbeseitigung in der Gemeinde X"}), "nein")
pruefe("ohne Beleg", b.bewerte_relevanz({"titel": "Brome: Bekanntmachung", "konzept": "Netzanschluss Umspannwerk"}), "unsicher")
fs = "Aufstellungsbeschluss für den Bebauungsplan Nr. 5 Batteriespeicher im Gewerbegebiet"
pruefe("Fundstelle", b.bewerte_relevanz({"titel": "Gemeinde X: Bekanntmachung", "fundstelle": fs}), "wahrscheinlich")
pruefe("unplausibel alt", h.unplausibel({"extraktion": "heuristik", "titel": "Zimmerei mit Wohngebäude", "konzept": "", "fundstelle": ""}), True)
pruefe("unsicher mit Konzept bleibt", h.unplausibel({"extraktion": "heuristik", "titel": "Kaaks: Bekanntmachung", "konzept": "Netzanschluss Umspannwerk"}), False)

# 2 Zweitdurchlauf: Amtsblatt mit vielen Themen, nur eines ist ein Speicher
q = b.Quelle("Gemeinde Brome", "Gifhorn", "html", "https://example.invalid", "Niedersachsen")
def eintrag(titel, link="https://example.invalid/a.pdf"):
    roh = {"titel": titel, "datum": "2026-05-01", "text": "Bekanntmachung der Gemeinde. Batterie", "link": link}
    e = b.extrahiere_heuristisch(roh, q)
    e.beschlusstyp = "Unklar"
    return e

amtsblatt = ("Hundesteuersatzung der Gemeinde. Haushaltssatzung 2026. " * 20 +
             "Bekanntmachung Der Rat der Gemeinde Brome hat in seiner Sitzung den Aufstellungsbeschluss für den "
             "vorhabenbezogenen Bebauungsplan Nr. 7 „Batteriespeicher Brome-Süd“ gefasst. Vorhabenträger ist die Muster Storage GmbH. "
             "Geplant sind 80 MW und 160 MWh auf 2,0 ha. " + "Friedhofsgebührensatzung. " * 20)
e = eintrag("Brome: Bekanntmachung")
pruefe("Titel generisch", h.titel_generisch(e.titel), True)
pruefe("Zweitdurchlauf", h.praezisiere_aus_text(b, e, amtsblatt), "ok")
pruefe("Typ", e.beschlusstyp, "Aufstellungsbeschluss")
pruefe("MW", e.leistung_mw, 80.0)
pruefe("Relevanz nach Zweitdurchlauf", e.relevanz in ("sicher", "wahrscheinlich"), True)
pruefe("Titel mit Speicher", "Batteriespeicher" in e.titel and "Hundesteuer" not in e.titel, True)
print("neuer Titel:", e.titel[:120])
e2 = eintrag("Bönen: Bekanntmachung")
pruefe("kein Speicher im Dokument", h.praezisiere_aus_text(b, e2, "Satzung über die Hundesteuer. Haushaltssatzung 2026. " * 50), "nein")

# 3 MaStR mit synthetischem Export
xml = """<?xml version="1.0" encoding="utf-8"?><EinheitenStromSpeicher>
<EinheitStromSpeicher><EinheitMastrNummer>SEE900000000001</EinheitMastrNummer><Gemeinde>Brome</Gemeinde><Postleitzahl>38465</Postleitzahl>
<Bruttoleistung>82000</Bruttoleistung><NutzbareSpeicherkapazitaet>160000</NutzbareSpeicherkapazitaet><EinheitBetriebsstatus>31</EinheitBetriebsstatus>
<Inbetriebnahmedatum>2027-06-01</Inbetriebnahmedatum></EinheitStromSpeicher>
<EinheitStromSpeicher><EinheitMastrNummer>SEE900000000002</EinheitMastrNummer><Gemeinde>Heimspeicherdorf</Gemeinde>
<Bruttoleistung>8</Bruttoleistung></EinheitStromSpeicher>
<EinheitStromSpeicher><EinheitMastrNummer>SEE900000000003</EinheitMastrNummer><Gemeinde>Luecke</Gemeinde><Bundesland>1403</Bundesland>
<Bruttoleistung>20000</Bruttoleistung><EinheitBetriebsstatus>35</EinheitBetriebsstatus></EinheitStromSpeicher>
</EinheitenStromSpeicher>"""
with tempfile.TemporaryDirectory() as tmp:
    zp = os.path.join(tmp, "export.zip")
    with zipfile.ZipFile(zp, "w") as z:
        z.writestr("EinheitenStromSpeicher_1.xml", xml)
    d = os.path.join(tmp, "daten")
    os.makedirs(os.path.join(d, "beschluesse"))
    m.laden(zp, os.path.join(d, "mastr_speicher.csv"))
    with open(os.path.join(d, "beschluesse", "niedersachsen.jsonl"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"projekt_id": "BESS-NI-0001", "gemeinde": "Brome", "leistung_mw": 80.0}) + "\n")
        f.write(json.dumps({"projekt_id": "BESS-NI-0002", "gemeinde": "Anderswo", "leistung_mw": None}) + "\n")
    m.abgleich(d)
    erg = json.load(open(os.path.join(d, "mastr_abgleich.json"), encoding="utf-8"))
    pruefe("MaStR Treffer", erg["BESS-NI-0001"].startswith("Treffer") and "SEE900000000001" in erg["BESS-NI-0001"], True)
    pruefe("MaStR kein Eintrag", erg["BESS-NI-0002"].startswith("kein Großspeicher"), True)
    luecken = open(os.path.join(d, "mastr_luecken.csv"), encoding="utf-8").read()
    pruefe("Lücke gemeldet", "SEE900000000003" in luecken and "SEE900000000002" not in luecken, True)
    print("MaStR:", erg["BESS-NI-0001"])

print("OK" if not fehler else f"{fehler} Fehler")
sys.exit(1 if fehler else 0)
