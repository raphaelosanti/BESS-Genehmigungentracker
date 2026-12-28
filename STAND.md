# Stand des BESS-Genehmigungstrackers (28.12.2026)

Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, Protokoll: `daten/ereignisse.csv`.

## Kennzahlen

- **Projekte:** 284 (+2 seit 2026-12-27)
- **davon mit Aufstellungsbeschluss (Bebauungsplan):** 72 (unverändert seit 2026-12-27)
- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** 60 (-1 seit 2026-12-27)
- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** 12 (unverändert seit 2026-12-27)
- **Phase noch unklar:** 101 Projekte (+2 seit 2026-12-27); 170 Beschlüsse mit unklarem Typ
- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** 275 Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** 9
- **Beschlüsse insgesamt:** 571 (+2 seit 2026-12-27)
- **Quellen nach Art:** homepage 10167, amtsblatt 4742, sessionnet 630, auto 333, oparl 161, html 28, ihk 19, portal 10, bremen 1
- **MaStR-Abgleich:** 1 von 171 Projekten mit passendem Eintrag im Marktstammdatenregister; 1436 MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)
- **Quellen:** 16091 angebunden, davon 14551 schon abgefragt; letzter Abruf 2026-12-28

## Projekte je Bundesland und Phase

| Land | Projekte | mit Aufstellungsbeschluss | mit Bauantrag/Genehmigung | Frühphase | Auslegung/Abwägung | Satzung/rechtskräftig | Bauantrag/Einvernehmen | Baugenehmigung erteilt | Unklar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baden-Württemberg | 72 | 14 | 14 | 15 | 10 | 7 | 14 | 0 | 26 |
| Brandenburg | 25 | 8 | 5 | 9 | 4 | 2 | 5 | 0 | 5 |
| Hessen | 17 | 6 | 0 | 6 | 2 | 0 | 0 | 0 | 9 |
| Mecklenburg-Vorpommern | 13 | 11 | 0 | 9 | 2 | 1 | 0 | 0 | 1 |
| Niedersachsen | 22 | 12 | 2 | 12 | 2 | 0 | 2 | 0 | 6 |
| Nordrhein-Westfalen | 23 | 3 | 0 | 4 | 0 | 3 | 0 | 0 | 16 |
| Rheinland-Pfalz | 36 | 1 | 16 | 1 | 4 | 0 | 16 | 0 | 15 |
| Sachsen | 38 | 5 | 17 | 9 | 1 | 3 | 17 | 0 | 8 |
| Sachsen-Anhalt | 6 | 3 | 0 | 3 | 2 | 1 | 0 | 0 | 0 |
| Schleswig-Holstein | 14 | 5 | 1 | 5 | 1 | 0 | 1 | 0 | 7 |
| Thüringen | 18 | 4 | 5 | 4 | 0 | 1 | 5 | 0 | 8 |

## Neu seit dem letzten Lauf

- neues Projekt: Landkreis Lüchow-Dannenberg (Niedersachsen) – Landkreis Lüchow-Dannenberg (Phase: Auslegung/Abwägung)
- neues Projekt: Zülpich (Nordrhein-Westfalen) – verstecken (Phase: Unklar)
- neues Projekt: Zülpich (Nordrhein-Westfalen) – Zülpich (Phase: Unklar)

## Grenzen

- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.
- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.
- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung.
