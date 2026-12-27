# Stand des BESS-Genehmigungstrackers (27.12.2026)

Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, Protokoll: `daten/ereignisse.csv`.

## Kennzahlen

- **Projekte:** 282 (+7 seit 2026-12-26)
- **davon mit Aufstellungsbeschluss (Bebauungsplan):** 72 (+2 seit 2026-12-26)
- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** 61 (+3 seit 2026-12-26)
- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** 12 (unverändert seit 2026-12-26)
- **Phase noch unklar:** 99 Projekte (+1 seit 2026-12-26); 168 Beschlüsse mit unklarem Typ
- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** 275 Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** 7
- **Beschlüsse insgesamt:** 569 (+17 seit 2026-12-26)
- **Quellen nach Art:** homepage 10167, amtsblatt 4742, sessionnet 630, auto 333, oparl 161, html 28, ihk 19, portal 10, bremen 1
- **MaStR-Abgleich:** 1 von 171 Projekten mit passendem Eintrag im Marktstammdatenregister; 1436 MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)
- **Quellen:** 16091 angebunden, davon 14550 schon abgefragt; letzter Abruf 2026-12-27

## Projekte je Bundesland und Phase

| Land | Projekte | mit Aufstellungsbeschluss | mit Bauantrag/Genehmigung | Frühphase | Auslegung/Abwägung | Satzung/rechtskräftig | Bauantrag/Einvernehmen | Baugenehmigung erteilt | Unklar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baden-Württemberg | 72 | 14 | 14 | 15 | 10 | 7 | 14 | 0 | 26 |
| Brandenburg | 25 | 8 | 5 | 9 | 4 | 2 | 5 | 0 | 5 |
| Hessen | 17 | 6 | 0 | 6 | 2 | 0 | 0 | 0 | 9 |
| Mecklenburg-Vorpommern | 13 | 11 | 0 | 9 | 2 | 1 | 0 | 0 | 1 |
| Niedersachsen | 21 | 12 | 2 | 12 | 1 | 0 | 2 | 0 | 6 |
| Nordrhein-Westfalen | 21 | 3 | 0 | 4 | 0 | 3 | 0 | 0 | 14 |
| Rheinland-Pfalz | 36 | 1 | 16 | 1 | 4 | 0 | 16 | 0 | 15 |
| Sachsen | 39 | 5 | 18 | 9 | 1 | 3 | 18 | 0 | 8 |
| Sachsen-Anhalt | 6 | 3 | 0 | 3 | 2 | 1 | 0 | 0 | 0 |
| Schleswig-Holstein | 14 | 5 | 1 | 5 | 1 | 0 | 1 | 0 | 7 |
| Thüringen | 18 | 4 | 5 | 4 | 0 | 1 | 5 | 0 | 8 |

## Neu seit dem letzten Lauf

- Phase geändert: Biederbach (Baden-Württemberg) – Heizzentrale Prechtal: Unklar → Auslegung/Abwägung
- Aufstellungsbeschluss erkannt: Morschen (Hessen) – Sonderbaufläche Landwirtschaft und Erneuerbare Energien Lindenhof, Beschluss vom unbekanntem Datum
- Phase geändert: Morschen (Hessen) – Sonderbaufläche Landwirtschaft und Erneuerbare Energien Lindenhof: Unklar → Frühphase
- neues Projekt: Pasewalk (Mecklenburg-Vorpommern) – Batteriespeicheranlage Nord/Ost (Phase: Frühphase)
- neues Projekt: Landkreis Germersheim (Rheinland-Pfalz) – klimagerechte Bauleitplanung (Phase: Unklar)
- neues Projekt: Bad Düben (Sachsen) – Digitalpakt Schule (Phase: Bauantrag/Einvernehmen)
- neues Projekt: Bad Düben (Sachsen) – Ausbau und 
Gestaltung KurStadtWeg Bad Düben (Phase: Bauantrag/Einvernehmen)
- neues Projekt: Bad Düben (Sachsen) – Barrierefreie Erschließung und Anpassung der 
Ausstellungsbereiche im Amtshaus der Burg Düben (Phase: Bauantrag/Einvernehmen)
- neues Projekt: Landkreis Nordsachsen (Sachsen) – Landkreis Nordsachsen (Phase: Unklar)
- neues Projekt: Weißensee (Thüringen) – Weißensee (Phase: Unklar)

## Grenzen

- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.
- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.
- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung.
