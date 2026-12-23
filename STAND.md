# Stand des BESS-Genehmigungstrackers (23.12.2026)

Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, Protokoll: `daten/ereignisse.csv`.

## Kennzahlen

- **Projekte:** 234 (+8 seit 2026-12-22)
- **davon mit Aufstellungsbeschluss (Bebauungsplan):** 68 (+1 seit 2026-12-22)
- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** 52 (+1 seit 2026-12-22)
- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** 11 (+1 seit 2026-12-22)
- **Phase noch unklar:** 78 Projekte (-1 seit 2026-12-22); 95 Beschlüsse mit unklarem Typ
- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** 210 Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** 24
- **Beschlüsse insgesamt:** 387 (+9 seit 2026-12-22)
- **Quellen nach Art:** homepage 10167, amtsblatt 4742, sessionnet 630, auto 333, oparl 161, html 28, ihk 19, portal 10, bremen 1
- **MaStR-Abgleich:** 1 von 171 Projekten mit passendem Eintrag im Marktstammdatenregister; 1436 MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)
- **Quellen:** 16091 angebunden, davon 13386 schon abgefragt; letzter Abruf 2026-12-23

## Projekte je Bundesland und Phase

| Land | Projekte | mit Aufstellungsbeschluss | mit Bauantrag/Genehmigung | Frühphase | Auslegung/Abwägung | Satzung/rechtskräftig | Bauantrag/Einvernehmen | Baugenehmigung erteilt | Unklar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baden-Württemberg | 51 | 13 | 10 | 13 | 6 | 3 | 10 | 0 | 19 |
| Brandenburg | 22 | 7 | 5 | 7 | 3 | 2 | 5 | 0 | 5 |
| Hessen | 10 | 5 | 0 | 5 | 2 | 0 | 0 | 0 | 3 |
| Mecklenburg-Vorpommern | 13 | 10 | 0 | 8 | 2 | 1 | 0 | 0 | 2 |
| Niedersachsen | 19 | 12 | 2 | 12 | 1 | 0 | 2 | 0 | 4 |
| Nordrhein-Westfalen | 19 | 3 | 0 | 3 | 0 | 2 | 0 | 0 | 14 |
| Rheinland-Pfalz | 34 | 1 | 16 | 1 | 4 | 0 | 16 | 0 | 13 |
| Sachsen | 32 | 5 | 14 | 9 | 1 | 2 | 14 | 0 | 6 |
| Sachsen-Anhalt | 6 | 3 | 0 | 3 | 2 | 1 | 0 | 0 | 0 |
| Schleswig-Holstein | 14 | 5 | 1 | 5 | 1 | 0 | 1 | 0 | 7 |
| Thüringen | 14 | 4 | 4 | 4 | 0 | 1 | 4 | 0 | 5 |

## Neu seit dem letzten Lauf

- Phase geändert: Landkreis Barnim (Brandenburg) – Abfälle: Unklar → Satzung/rechtskräftig
- neues Projekt: Uckerland (Brandenburg) – Energie in Uckerland (Phase: Unklar)
- neues Projekt: Ueckermünde (Mecklenburg-Vorpommern) – Ueckermünde (Phase: Unklar)
- Phase geändert: Brome (Niedersachsen) – Photovoltaik-Freiflächenanlage Zicherie – westlich B244: Frühphase → Auslegung/Abwägung
- Phase geändert: Stadland (Niedersachsen) – Stadland: Unklar → Bauantrag/Einvernehmen
- neues Projekt: Schöppenstedt (Niedersachsen) – Batteriespeicher Schöppenstedt (Phase: Frühphase)
- neues Projekt: Böhme (Niedersachsen) – Böhme (Phase: Frühphase)
- Phase geändert: Ahlen (Nordrhein-Westfalen) – Pankratiusstraße: Unklar → Satzung/rechtskräftig
- neues Projekt: Dorsten (Nordrhein-Westfalen) – Dorsten (Phase: Unklar)
- Phase geändert: Bad Dürkheim (Rheinland-Pfalz) – Dürkheim in der Franzosenzeit: Unklar → Auslegung/Abwägung
- neues Projekt: Kaiserslautern (Rheinland-Pfalz) – Zum Tierpark (Phase: Unklar)
- Phase geändert: Landkreis Nordsachsen (Sachsen) – ersetzt. 
9.2   In § 12 Abs. 3 Satz 1 werden die Worte „i.S. des § 3 Abs. 11 
VerpackG: Unklar → Frühphase
- neues Projekt: Landkreis Nordsachsen (Sachsen) – § 13a Rückgabe von Altbatterien (Phase: Frühphase)
- neues Projekt: Bad Düben (Sachsen) – Wassersensible Stadt – Dommitzscher Platz (Phase: Satzung/rechtskräftig)
- neues Projekt: Scheibenberg (Sachsen) – Unterwegs in 
der Montanregion Erzgebirge (Phase: Unklar)
- neues Projekt: Landkreis Hildburghausen (Thüringen) – Landkreis Hildburghausen (Phase: Unklar)

## Grenzen

- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.
- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.
- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung.
