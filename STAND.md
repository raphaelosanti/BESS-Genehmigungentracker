# Stand des BESS-Genehmigungstrackers (01.01.2027)

Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, Protokoll: `daten/ereignisse.csv`.

## Kennzahlen

- **Projekte:** 539 (+5 seit 2026-12-31)
- **davon mit Aufstellungsbeschluss (Bebauungsplan):** 170 (+1 seit 2026-12-31)
- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** 96 (+1 seit 2026-12-31)
- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** 26 (unverändert seit 2026-12-31)
- **Phase noch unklar:** 184 Projekte (+2 seit 2026-12-31); 193 Beschlüsse mit unklarem Typ
- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** 462 Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** 77
- **Beschlüsse insgesamt:** 658 (+6 seit 2026-12-31)
- **Quellen nach Art:** homepage 10167, amtsblatt 4742, sessionnet 630, auto 333, oparl 161, html 28, ihk 19, portal 10, bremen 1
- **MaStR-Abgleich:** 1 von 171 Projekten mit passendem Eintrag im Marktstammdatenregister; 1436 MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)
- **Quellen:** 16091 angebunden, davon 15409 schon abgefragt; letzter Abruf 2027-01-01

## Projekte je Bundesland und Phase

| Land | Projekte | mit Aufstellungsbeschluss | mit Bauantrag/Genehmigung | Frühphase | Auslegung/Abwägung | Satzung/rechtskräftig | Bauantrag/Einvernehmen | Baugenehmigung erteilt | Unklar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baden-Württemberg | 90 | 18 | 16 | 19 | 10 | 8 | 16 | 0 | 37 |
| Bayern | 234 | 92 | 33 | 97 | 19 | 12 | 31 | 2 | 73 |
| Brandenburg | 25 | 8 | 5 | 9 | 4 | 2 | 5 | 0 | 5 |
| Hessen | 17 | 6 | 0 | 6 | 2 | 0 | 0 | 0 | 9 |
| Mecklenburg-Vorpommern | 13 | 11 | 0 | 9 | 2 | 1 | 0 | 0 | 1 |
| Niedersachsen | 23 | 13 | 2 | 13 | 2 | 0 | 2 | 0 | 6 |
| Nordrhein-Westfalen | 21 | 3 | 0 | 4 | 0 | 3 | 0 | 0 | 14 |
| Rheinland-Pfalz | 37 | 2 | 16 | 2 | 4 | 0 | 16 | 0 | 15 |
| Sachsen | 40 | 5 | 18 | 9 | 1 | 3 | 18 | 0 | 9 |
| Sachsen-Anhalt | 6 | 3 | 0 | 3 | 2 | 1 | 0 | 0 | 0 |
| Schleswig-Holstein | 14 | 5 | 1 | 5 | 1 | 0 | 1 | 0 | 7 |
| Thüringen | 19 | 4 | 5 | 4 | 0 | 2 | 5 | 0 | 8 |

## Neu seit dem letzten Lauf

- neues Projekt: Krautheim (Baden-Württemberg) – Neben 
dem sportlich herausfordernden Highlight (Phase: Unklar)
- neues Projekt: Hallbergmoos (Bayern) – Hallbergmoos (Phase: Unklar)
- neues Projekt: Hallbergmoos (Bayern) – Umspannwerk mit Batteriespeicher für Photovoltaikanlagen bei der BR-Senderanlage (Phase: Frühphase)
- neues Projekt: Titting (Bayern) – Titting (Phase: Bauantrag/Einvernehmen)
- neues Projekt: Schönberg (Bayern) – Solarpark
Fuchshub (Phase: Frühphase)
- neues Projekt: Wasserburg am Inn (Bayern) – Schlacht
am Magdalenenberg (Phase: Unklar)
- neues Projekt: Bleicherode (Thüringen) – SB-Markt Karl-Liebknecht-
Straße (Phase: Satzung/rechtskräftig)

## Grenzen

- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.
- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.
- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung.
