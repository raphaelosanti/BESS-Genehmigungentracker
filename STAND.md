# Stand des BESS-Genehmigungstrackers (22.12.2026)

Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, Protokoll: `daten/ereignisse.csv`.

## Kennzahlen

- **Projekte:** 171 (unverändert seit 2026-12-21)
- **davon mit Aufstellungsbeschluss (Bebauungsplan):** 60 (unverändert seit 2026-12-21)
- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** 45 (unverändert seit 2026-12-21)
- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** 10 (unverändert seit 2026-12-21)
- **Phase noch unklar:** 52 Projekte (unverändert seit 2026-12-21); 73 Beschlüsse mit unklarem Typ
- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** 136 Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** 35
- **Beschlüsse insgesamt:** 332 (unverändert seit 2026-12-21)
- **Quellen nach Art:** homepage 10167, amtsblatt 4742, sessionnet 630, auto 333, oparl 161, html 28, ihk 19, portal 10, bremen 1
- **MaStR-Abgleich:** 1 von 171 Projekten mit passendem Eintrag im Marktstammdatenregister; 1436 MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)
- **Quellen:** 16091 angebunden, davon 12295 schon abgefragt; letzter Abruf 2026-12-21

## Projekte je Bundesland und Phase

| Land | Projekte | mit Aufstellungsbeschluss | mit Bauantrag/Genehmigung | Frühphase | Auslegung/Abwägung | Satzung/rechtskräftig | Bauantrag/Einvernehmen | Baugenehmigung erteilt | Unklar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baden-Württemberg | 14 | 5 | 5 | 5 | 1 | 0 | 5 | 0 | 3 |
| Brandenburg | 19 | 7 | 5 | 7 | 2 | 0 | 5 | 0 | 5 |
| Hessen | 11 | 5 | 0 | 5 | 2 | 0 | 0 | 0 | 4 |
| Mecklenburg-Vorpommern | 12 | 10 | 0 | 8 | 2 | 1 | 0 | 0 | 1 |
| Niedersachsen | 10 | 9 | 1 | 9 | 0 | 0 | 1 | 0 | 0 |
| Nordrhein-Westfalen | 15 | 3 | 0 | 3 | 0 | 1 | 0 | 0 | 11 |
| Rheinland-Pfalz | 31 | 0 | 16 | 0 | 3 | 0 | 16 | 0 | 12 |
| Sachsen | 25 | 6 | 13 | 7 | 0 | 1 | 13 | 0 | 4 |
| Sachsen-Anhalt | 6 | 4 | 0 | 4 | 1 | 0 | 0 | 0 | 1 |
| Schleswig-Holstein | 15 | 6 | 1 | 6 | 1 | 0 | 1 | 0 | 7 |
| Thüringen | 13 | 5 | 4 | 5 | 0 | 0 | 4 | 0 | 4 |

## Neu seit dem letzten Lauf

Nichts Neues (oder erster Lauf).

## Grenzen

- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.
- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.
- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung.
