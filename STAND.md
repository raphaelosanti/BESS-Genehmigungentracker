# Stand des BESS-Genehmigungstrackers (24.12.2026)

Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, Protokoll: `daten/ereignisse.csv`.

## Kennzahlen

- **Projekte:** 242 (+8 seit 2026-12-23)
- **davon mit Aufstellungsbeschluss (Bebauungsplan):** 67 (-1 seit 2026-12-23)
- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** 53 (+1 seit 2026-12-23)
- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** 12 (+1 seit 2026-12-23)
- **Phase noch unklar:** 79 Projekte (+1 seit 2026-12-23); 105 Beschlüsse mit unklarem Typ
- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** 227 Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** 15
- **Beschlüsse insgesamt:** 406 (+19 seit 2026-12-23)
- **Quellen nach Art:** homepage 10167, amtsblatt 4742, sessionnet 630, auto 333, oparl 161, html 28, ihk 19, portal 10, bremen 1
- **MaStR-Abgleich:** 1 von 171 Projekten mit passendem Eintrag im Marktstammdatenregister; 1436 MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)
- **Quellen:** 16091 angebunden, davon 13388 schon abgefragt; letzter Abruf 2026-12-24

## Projekte je Bundesland und Phase

| Land | Projekte | mit Aufstellungsbeschluss | mit Bauantrag/Genehmigung | Frühphase | Auslegung/Abwägung | Satzung/rechtskräftig | Bauantrag/Einvernehmen | Baugenehmigung erteilt | Unklar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baden-Württemberg | 51 | 12 | 10 | 13 | 7 | 5 | 10 | 0 | 16 |
| Brandenburg | 23 | 7 | 5 | 7 | 4 | 2 | 5 | 0 | 5 |
| Hessen | 13 | 5 | 0 | 5 | 2 | 0 | 0 | 0 | 6 |
| Mecklenburg-Vorpommern | 12 | 10 | 0 | 8 | 2 | 1 | 0 | 0 | 1 |
| Niedersachsen | 20 | 12 | 2 | 12 | 1 | 0 | 2 | 0 | 5 |
| Nordrhein-Westfalen | 20 | 3 | 0 | 4 | 0 | 2 | 0 | 0 | 14 |
| Rheinland-Pfalz | 34 | 1 | 16 | 1 | 4 | 0 | 16 | 0 | 13 |
| Sachsen | 34 | 5 | 14 | 9 | 1 | 3 | 14 | 0 | 7 |
| Sachsen-Anhalt | 6 | 3 | 0 | 3 | 2 | 1 | 0 | 0 | 0 |
| Schleswig-Holstein | 14 | 5 | 1 | 5 | 1 | 0 | 1 | 0 | 7 |
| Thüringen | 15 | 4 | 5 | 4 | 0 | 1 | 5 | 0 | 5 |

## Neu seit dem letzten Lauf

- Phase geändert: Uckerland (Brandenburg) – Energie in Uckerland: Unklar → Auslegung/Abwägung
- neues Projekt: Lübben (Brandenburg) – Lübben (Phase: Unklar)
- Phase geändert: Wehr (Baden-Württemberg) – Bündtenfeld 
III: Unklar → Auslegung/Abwägung
- Phase geändert: Stühlingen (Baden-Württemberg) – Volksbund 
Deutsche Kriegsgräberfürsorge e.V.: Unklar → Auslegung/Abwägung
- Phase geändert: Wört (Baden-Württemberg) – Auchtfeld III: Auslegung/Abwägung → Satzung/rechtskräftig
- Phase geändert: Heilbronn (Baden-Württemberg) – Wirtschaftswoche: Unklar → Satzung/rechtskräftig
- neues Projekt: Horb am Neckar (Baden-Württemberg) – Horb am Neckar (Phase: Unklar)
- neues Projekt: Rot an der Rot (Baden-Württemberg) – Rot an der Rot (Phase: Unklar)
- neues Projekt: Bensheim (Hessen) – Planung, Bau und Betrieb von Anlagen zur Versickerung von Nie-
derschlagswasser (Phase: Unklar)
- neues Projekt: Waldkappel (Hessen) – Solarpark Eltmannsee (Phase: Unklar)
- neues Projekt: Bad Soden am Taunus (Hessen) – Bad Soden am Taunus (Phase: Unklar)
- neues Projekt: Cremlingen (Niedersachsen) – Cremlingen (Phase: Unklar)
- Phase geändert: Stadtlohn (Nordrhein-Westfalen) – Stadtlohn: Unklar → Frühphase
- neues Projekt: Herne (Nordrhein-Westfalen) – Wanne-Eickel Hauptbahnhof und Umgebung (Phase: Unklar)
- neues Projekt: Doberschütz (Sachsen) – Photovoltaikanlage Doberschütz Süd II (Phase: Satzung/rechtskräftig)
- neues Projekt: Jahnsdorf/Erzgeb. (Sachsen) – Agri-PV Am Hang (Phase: Unklar)
- neues Projekt: Niederorschel (Thüringen) – Eichsfelder Kessel Nachrichten (Phase: Bauantrag/Einvernehmen)

## Grenzen

- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.
- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.
- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung.
