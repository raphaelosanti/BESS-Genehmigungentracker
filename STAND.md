# Stand des BESS-Genehmigungstrackers (26.12.2026)

Diese Datei wird nach jedem Lauf automatisch erzeugt (`src/ausgabe.py stand`). Verlauf: `daten/verlauf.csv`, Protokoll: `daten/ereignisse.csv`.

## Kennzahlen

- **Projekte:** 275 (+14 seit 2026-12-25)
- **davon mit Aufstellungsbeschluss (Bebauungsplan):** 70 (+2 seit 2026-12-25)
- **davon mit Bauantrag/Einvernehmen oder Genehmigung:** 58 (+2 seit 2026-12-25)
- **davon als privilegiert (§ 35 Abs. 1 Nr. 11/12 BauGB) genannt:** 12 (unverändert seit 2026-12-25)
- **Phase noch unklar:** 98 Projekte (+6 seit 2026-12-25); 163 Beschlüsse mit unklarem Typ
- **Belegt als Batteriespeicher (sicher/wahrscheinlich):** 266 Projekte; **noch ohne Beleg (unsicher, wird nachgeprüft):** 9
- **Beschlüsse insgesamt:** 552 (+131 seit 2026-12-25)
- **Quellen nach Art:** homepage 10167, amtsblatt 4742, sessionnet 630, auto 333, oparl 161, html 28, ihk 19, portal 10, bremen 1
- **MaStR-Abgleich:** 1 von 171 Projekten mit passendem Eintrag im Marktstammdatenregister; 1436 MaStR-Großspeicher liegen in Gemeinden ohne Projekt (`daten/mastr_luecken.csv`)
- **Quellen:** 16091 angebunden, davon 14550 schon abgefragt; letzter Abruf 2026-12-26

## Projekte je Bundesland und Phase

| Land | Projekte | mit Aufstellungsbeschluss | mit Bauantrag/Genehmigung | Frühphase | Auslegung/Abwägung | Satzung/rechtskräftig | Bauantrag/Einvernehmen | Baugenehmigung erteilt | Unklar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baden-Württemberg | 72 | 14 | 14 | 15 | 9 | 7 | 14 | 0 | 27 |
| Brandenburg | 25 | 8 | 5 | 9 | 4 | 2 | 5 | 0 | 5 |
| Hessen | 17 | 5 | 0 | 5 | 2 | 0 | 0 | 0 | 10 |
| Mecklenburg-Vorpommern | 12 | 10 | 0 | 8 | 2 | 1 | 0 | 0 | 1 |
| Niedersachsen | 21 | 12 | 2 | 12 | 1 | 0 | 2 | 0 | 6 |
| Nordrhein-Westfalen | 21 | 3 | 0 | 4 | 0 | 3 | 0 | 0 | 14 |
| Rheinland-Pfalz | 35 | 1 | 16 | 1 | 4 | 0 | 16 | 0 | 14 |
| Sachsen | 35 | 5 | 15 | 9 | 1 | 3 | 15 | 0 | 7 |
| Sachsen-Anhalt | 6 | 3 | 0 | 3 | 2 | 1 | 0 | 0 | 0 |
| Schleswig-Holstein | 14 | 5 | 1 | 5 | 1 | 0 | 1 | 0 | 7 |
| Thüringen | 17 | 4 | 5 | 4 | 0 | 1 | 5 | 0 | 7 |

## Neu seit dem letzten Lauf

- neues Projekt: Wittenberge (Brandenburg) – Wittenberge (Phase: Frühphase)
- neues Projekt: Lübben (Brandenburg) – Lübben (Phase: Frühphase)
- neues Projekt: Adelsheim (Baden-Württemberg) – Stadtkern II (Phase: Bauantrag/Einvernehmen)
- neues Projekt: Kressbronn am Bodensee (Baden-Württemberg) – Patienten-Navi (Phase: Satzung/rechtskräftig)
- neues Projekt: Volkertshausen (Baden-Württemberg) – Teilete (Phase: Bauantrag/Einvernehmen)
- neues Projekt: Bad Boll (Baden-Württemberg) – Solarstrom heute und morgen: Gut informiert ent-
scheiden (Phase: Unklar)
- neues Projekt: Aichstetten (Baden-Württemberg) – Agri-
Photovoltaikanlage Stockbauren Aichstetten (Phase: Frühphase)
- neues Projekt: Unterwachingen (Baden-Württemberg) – Unterwachingen (Phase: Unklar)
- neues Projekt: Biederbach (Baden-Württemberg) – Biederbach (Phase: Unklar)
- neues Projekt: Berghaupten (Baden-Württemberg) – https://www.berghaupten.de/bauen--umwelt/be-
bauungsplaene (Phase: Auslegung/Abwägung)
- neues Projekt: Herbrechtingen (Baden-Württemberg) – Herbrechtingen (Phase: Unklar)
- neues Projekt: Sonnenbühl (Baden-Württemberg) – Filz-Erweiterung Teil I und II, Neufas-
sung 2026 (Phase: Auslegung/Abwägung)
- neues Projekt: Waldstetten (Baden-Württemberg) – Fach-
warte für Obst- und Gartenbau (Phase: Unklar)
- neues Projekt: Morschen (Hessen) – Morschen (Phase: Unklar)

## Grenzen

- Baugenehmigungen selbst sind nicht öffentlich. Erfasst werden Bebauungspläne (Aufstellung bis Satzung), Bauanträge/Einvernehmensbeschlüsse aus öffentlichen Sitzungen und öffentlich bekanntgemachte Genehmigungen.
- Privilegierte Speicher (§ 35 Abs. 1 Nr. 11/12 BauGB) brauchen keinen Bebauungsplan und sind nur über Bauanträge sichtbar.
- Das Datum ist das Datum der Vorlage, nicht immer das der Sitzung.
