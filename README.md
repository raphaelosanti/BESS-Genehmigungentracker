# BESS-Genehmigungstracker

Sammelt automatisch, wo in Deutschland Batteriespeicher (BESS) geplant und genehmigt werden. Das Projekt liest die öffentlichen
Ratsinformationssysteme, Amtsblätter und Gemeinde-Homepages (rund 16.000 Quellen, übernommen aus dem PV-Beschlussregister) und
erzeugt daraus eine Excel-Tabelle und GeoJSON-Dateien für die Karte.

## Was wird gefunden – und was nicht

Baugenehmigungen selbst sind **nicht öffentlich** (sie gehen nur an Antragsteller und Nachbarn). Erfasst wird, was öffentlich auftaucht:

| Stufe | Typ im Register | Quelle |
|---|---|---|
| Bebauungsplan (Aufstellung bis Satzung) | Aufstellungsbeschluss … Inkrafttreten/Bekanntmachung | Ratsinfo, Amtsblatt |
| Bauantrag / gemeindliches Einvernehmen (§ 36 BauGB) | Bauantrag/Einvernehmen | Bau-/Gemeinderatssitzungen |
| Öffentlich bekanntgemachte Genehmigung (z. B. BImSchG) | Baugenehmigung erteilt | Amtsblatt, Bekanntmachungen |

**Lücke:** Seit der BauGB-Änderung Ende 2025 sind Batteriespeicher im Außenbereich unter bestimmten Voraussetzungen privilegiert
(§ 35 Abs. 1 Nr. 11 und 12 BauGB, höchstens 50.000 m² und 0,5 % der Gemeindefläche). Solche Vorhaben brauchen **keinen Bebauungsplan**
und tauchen darum nur über Bauanträge in öffentlichen Sitzungen auf. Im Excel steht dafür die Spalte *Privilegiert*, wenn der Text es nennt.

## Ergebnis (`ausgabe/`)

- `BESS_Genehmigungen_Gesamt.xlsx`: Tabellen Projekte, Beschluesse, Quellen, Legende (inkl. Leistung in MW und Kapazität in MWh)
- `BESS_Projekte.geojson`: alle Vorhaben mit Koordinate
- `BESS_Fruehphase.geojson`: nur Vorhaben mit Aufstellungsbeschluss
- `STAND.md`: Kennzahlen, Neues seit dem letzten Lauf, Projekte je Land und Phase

## Läuft so

Die GitHub-Action **BESS-Genehmigungstracker** startet nur von Hand (*Actions → Run workflow*), es gibt bewusst keinen Zeitplan.
Gedacht ist ein Lauf etwa alle drei Monate. Sie sammelt je Bundesland, committet den Bestand nach `daten/` und führt am Ende alles in
Excel, GeoJSON und `STAND.md` zusammen. Optional: Secret `GEMINI_API_KEY` setzen, dann klärt Gemini unklare Einträge und verwirft
Treffer, die kein Batteriespeicher sind. Die Repo-Variable `BESS_KONTAKT` (E-Mail) gehört in den User-Agent.

Lokal:

```bash
pip install -r requirements.txt
python src/bess_beschluesse.py --land Brandenburg --seit 2023-01-01
python src/ausgabe.py stand
python tests/test_offline.py     # Erkennung ohne Netz prüfen
```

## Aufbau

- `src/bess_beschluesse.py`: Kern (Suchbegriffe `BESS_RE`, Beschlusstypen, Extraktion, Excel)
- `src/adapter.py`: Amtsblätter, Homepages, Landesportale, Tagesordnungen
- `src/bess_hilfen.py`: Koordinaten, Zustand, Nachklären
- `src/ausgabe.py`: GeoJSON und `STAND.md`
- `quellen/`: Quellenlisten (Ratsinfo-Systeme, Amtsblätter, Homepages), `daten/`: Bestand und Gemeindetabellen

Wärme-, Wasser-, Gas- und Pumpspeicher werden über eine Ausschlussliste in `BESS_RE` aussortiert. Datum = Datum der Vorlage, nicht
immer das der Sitzung. Die Skripte beachten robots.txt und warten eine Sekunde pro Server.

## Noch offen

- Abgleich mit dem Marktstammdatenregister (Großspeicher je Gemeinde) als Trefferquote
- Genehmigungsportale der Länder und UVP-Portale als weitere Quellen
- Quellensuche und Auswertung aus dem PV-Repo übernehmen, falls gewünscht
