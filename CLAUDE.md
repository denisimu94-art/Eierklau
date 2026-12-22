# DreamVale

Browser-Spiel (three.js r160), komplett in `index.html`. Zwei Freundinnen bauen daran (Nisi, Besitzerin des Repos, und Steffi), jede mit ihrem eigenen Claude. Sprache: Deutsch, locker, kurz, ehrlich.
Live: https://denisimu94-art.github.io/Eierklau/

## Was in diese Datei gehört (vor jedem Eintrag lesen)
Diese Datei wird bei **jedem Start** mitgeladen und kostet Limit. Sie soll unter **15.000 Zeichen** bleiben.
- **Hierher:** nur was man wissen muss, bevor man irgendetwas anfasst: Regeln, Wünsche zum Stil, "nicht wieder einbauen", Karte der Gebiete, Stolperfallen, offene Punkte. Ein bis zwei Zeilen pro Punkt.
- **Ins Archiv** (`docs/ARCHIV.md`, unten anhängen, mit `## Titel (Datum)`): alles, was erzählt, was passiert ist. Protokolle, Maße, Koordinaten im Detail, Runden und Varianten, Testergebnisse, Dreieckszahlen.
- Nach einem fertigen Feature: Protokoll ins Archiv. Hier nur ergänzen, wenn eine neue Regel, Entscheidung, Stolperfalle oder ein offener Punkt dazukommt.
- Überholtes hier **löschen oder ersetzen**, nicht mit "ÜBERHOLT" stehen lassen. Erledigte offene Punkte streichen.
- Details zu einem Gebiet findest du mit `grep -n "^#" docs/ARCHIV.md`. Dort gilt bei Widersprüchen der jüngere Eintrag.

## Das Wichtigste (zuerst lesen)
1. **Nichts überschreiben.** Erst `git pull`, nur auf dem aktuellen `main` bauen. Nie eine alte oder fremde `index.html` drüberkopieren, sondern nur die einzelnen Neuerungen übertragen.
2. **IMMER erst Bilder, dann fragen, dann erst pushen** (ganz wichtig): Nichts committen oder pushen, bevor die Person, mit der du gerade chattest, Bilder davon gesehen und **danach** ihr OK gegeben hat. Ein früheres OK gilt nicht für Neues. Nie `push --force`.
3. **Beide bauen direkt in diesem Repo.** `git pull` vor jeder Arbeit und direkt vor jedem Push. Bei Konflikten beide Änderungen behalten, im Zweifel fragen. Was die andere gebaut hat, nur nach Absprache ändern.
4. **Sparsam arbeiten** (Pro-Limit): `index.html` nie ganz lesen (ca. 1,5 Mio. Zeichen, 11.500 Zeilen), mit grep suchen, gezielt Ausschnitte lesen.
5. **Name:** Das Spiel heißt DreamVale. Repo, Live-Link, `tools/ek.py`, `ek_...`/`EK` und der Spielstand-Schlüssel `eierklau3d_v1` (`KEY`) heißen bewusst weiter so. **Den Schlüssel nie umbenennen**, sonst sind alle Spielstände weg.

## Stil
- Cute bleibt: rund, weich, fein. Details ins Gesicht, Hände und Füße simpel. Ein bisschen frech ja, griesgrämig nein.
- Keine "Bubbles" (Kugelketten, Scheibenstapel), nichts Schwebendes, keine sichtbaren Bein-Oberkanten, keine komischen Knicke, keine Leuchtblasen um Figuren (Schimmern mit Funkelsternchen).
- Zähne nie über der Mundlinie, kein Fell im offenen Maul, keine "Schwimmhäute" in den Mundwinkeln. Heller Bauch trifft die Mundlinie. Mund berührt weder Augen noch Tentakel.
- **Klare Formen, nicht zusammenmorphen (22.12., Nisi):** Kopf, Beine, Rumpf, Schwanz mit sichtbarer Falte (je eigenes `netz`), nichts wie Knete verschmolzen. Stehend Beine oben weich ansetzen.
- **Alles hängt zusammen:** Teile berühren sich und das, worauf sie stehen. Nichts schaut durch etwas anderes durch.
- **Nie über einen Zaun bauen.** Zäune: links x -122, rechts x 122 (`PEN_HW`), oben an der Mauer z 2.5, unten ca. z 106.
- Mit Zielbild von ihnen kommt man viel schneller ans Ziel. Danach genau an das Bild halten.

## Arbeitsweise und Testen
- Vor dem Zeigen selbst rendern, aus mehreren Winkeln, Gesichter auch nah, Tiere wach und schlafend.
- `python3 tools/ek.py pruefen` nach Änderungen, muss `'fehler': []` melden. Einmalig einrichten: `cd tools && npm i`, `pip install playwright pillow`, `playwright install chromium`. (`Page.goto: Timeout` heißt meist: `tools/node_modules` fehlt.) `node_modules` nicht committen.
- Weitere Befehle stehen oben in `tools/ek.py` (`tier`, `schlaf`, `liegt`, `waechter`, `spiel`).
- Nach Umbauten im Gehege: Zäune, Laufen/Springen gegen Hindernisse und ein Tier-Lauf (alle Arten, Tag und Nacht, kein Fehler/NaN). Handy kann Claude nicht testen, das sagen.

## Nicht wieder einbauen / bewusst so
Vor dem Wiedereinbauen immer fragen.
- **Grundsätzlich:** Single Player (`BOTDEF` leer). Wege sind okay (21.12., Steffi: Nisi hat grundsätzlich nichts gegen Wege; die Trittsteine im Japan-Garten bleiben). Die ersten 9 Wächter sind abgenommen, nicht ohne Wunsch anfassen.
- **Raus:** Seifenblasen, Verstecken, 🎈-Knopf (Badeschaum bleibt), Fotomodus, Einkaufsstraße, Glücksrad, Brutkasten, Fata-Morgana-Schloss, Sphinx mit Rätseln, Dschinn/Wunderlampe, Laternensteigen in der Wüste (auf der Asien-Terrasse gibt es seit 21.12. wieder Himmelslaternen, Steffis Wunsch), T-Rex als Haustier (jetzt Brachiosaurus). Tier-Avatare (Katze bis Frosch) und die Outfits Klassik, Dino-Fan, Galaxie, Kätzchen (22.12., Nisi).
- **Figur:** keine Steigbügel/Riemen am Sattel, keine runden Schulterkugeln. Pony lang genug, Augen frei, nichts Strähniges oder "im Wind", keine Würste, Zöpfe und Gummis am Kopf.
- **Reiten/Boot:** Beine gestreckt, keine geknickten Knie (Nisi, 22.12.).
- **Füttern** ist Werfen und Fangen: Arm nur drehen (`armDreh`), nie strecken, kein Bücken. **Tier-Menü** `#pbar` sitzt fest unten, neue Knöpfe ins Raster.
- **Tiere:** kein Buckel beim Braunbär, keine Hufe/zu detaillierten Beine, kein Kinnzacken. Nisis eigenen Hermelin-Entwurf nicht hochladen.
- **Greif:** Kopf (mit Kinn), Augen, Schnabel und Halskrause sind abgenommen (22.12.). Kein runder Klumpenschnabel: hoher Nasenrücken, Haken, kleiner Unterschnabel. Halskrause aus einem Guss und fließend ins Kinn, keine einzeln aufgelegten Federn (sah aus wie Schuppen).
- **Regenbogenschlange:** Aussehen und Losschlängeln sind abgenommen (22.12., Steffi „perfekt“), nicht ohne Wunsch ändern. Ihr Fels läuft nie mit (`userData.fest`); Sockel-Änderungen auch in `schlangeWeg` (`boden`, `nadel`).
- **Elefant** (nach Zielbild, abgenommen): Mund klein, nur zwischen den Stoßzähnen: kein breites Grinsen, kein offenes Staunemaul.
- **Neu nach Zielbild oder Rundum-Blatt, von Steffi freigegeben (22.12.), nicht auf alte Versionen (`_sitz`, `_wicht`) zurückbauen:** Tiger, Schimpanse (strubbelig), Panda, Roter Panda, Binturong, Borken-Kerl, Blüten-Spross, Zapfen-Wesen, Moos-Kerlchen, Pilz-Knirps, Herbst-Späher, Eichel-Wächter, Ranken-Zwerg, Zauber-Spross und Wurzel-Knirps (Eichel in der Schale; alle samt Schlafpose), Manul (ruhige Mandelaugen, feiner Kajal), Schönlori (nie schielen).
- **Sichuan-Takin:** neu nach Zielbild, von Steffi freigegeben (22.12.), mit kleinen runden Klauen wie im Bild. Kinnbart voll, haarig, in Fellfarbe: keine Löcher zwischen den Strähnen, kein glatter „Kragen“, nicht heller als das Fell drumherum.
- **Nashorn** (Baby nach Zielbild, abgenommen): Panzerfalten ja, aber keine losen Striche an Stirn, Schnute, Brust oder Knien (wirkten zufällig und alt).
- **Indischer Riesenflughund** (Baby nach Zielbild, abgenommen): Schlafend in die Flügel gewickelt. Er wird am Ende um 0.16 nach hinten geschoben, damit die Füße beim Kopfüberhängen am Ast bleiben.
- **Tiere bewegen sich passend** (Steffi, 22.12., gilt für jedes neue): Asien-Tiere laufen auf vier Beinen statt zu hüpfen, Vögel tippeln und schlagen beim Fliegen mit den Flügeln, der Flughund flattert.
- **Mondwölfchen:** Augen klein und dunkel (beim Freuen ^^). Abgelehnt: große goldene Kulleraugen, Strich unter den Augen.
- **Berg und See:** keine Spitzen auf den Gipfeln, kein kantiges flach schattiertes Design, keine Uferdeko-Steine und keine Steg-Leiter bei den Seerosen.
- **Kosmos:** kein Platz mit goldenem Stern in der Mitte.
- **Vulkan:** Die alten Versionen wurden als zu roh abgelehnt, nicht aus der Git-Geschichte zurückholen. Die neue (21.12.) gefällt Nisi sehr: keine Eier in der Höhle, keine Wiese auf der Platte, Rauch nie als Bubbles, Kante als durchgehende Felswand (keine losen Steine drüber, keine glatten Schrägen), Felsen kantig mit Struktur (nicht weich oder aufgeklebt; alle über `vuMat`), Kante zur Wiese klar statt verschwommen (`vuZG`/`vuXO`), Geysire aus demselben Stein wie die Quelle (keine bunten Sinterteller, Kompromiss Nisi/Steffi) mit Abstand zur Leiter. Quellenablauf ist ein kurzer Fall von Becken zu Becken, kein langes Band übers Wasser.
- **Urzeit:** Langhals steht oben, der Schwanz ist die Rutsche nach unten; Nest unten; Baby ohne abstehende Augen; Flugsaurier-Fels in der unteren Ecke rechts am Zaun (nicht vor die Treppe); kein dunkler Rand am Boden (sah wie extra erhöht aus).
- **Wüste:** eine Pyramide, keine Blumen/Büsche, keine Steintürme, kein roter Ball.
- **Outback:** kein Bumerang, keine blauen Kristalle, keine Felsmalereien; naturell, nicht mehr Blumen.
- **Zauberbaum:** geschlossene Augen, keine Zähne, keine Rune, keine Eule, keine Laternen am Boden. Laternen, Kissen, Schaukel sind abgenommen.
- **Moor:** nur zwei knochige Bäume (keine weiteren), keine runden Bäume am Südrand.

## Gebiete im Gehege
Draufsicht: rechts = +x, oben = Mauer (kleines z).
| Id | Gebiet | Lage / Konstanten | Builder |
|---|---|---|---|
| `jungle`, `nest`, `wald`, `einhorn` | Dschungel, Vogeldorf, Waldlichtung, Einhorn-Wiese | `L.zones` | `ZB.<id>` |
| `zauberbaum` | Zauberbaum mit Korbschaukel; hinten daneben der Moosgolem **Claude** (Name von Steffi und Nisi, nicht der Wächter-Golem) | `ZBM` (-107.5, 60), `GOLEM` (-113.8, 41.4) | `zauberbaum`, `golemBauen` |
| `moor` | Moor mit Plateau | `UVO` (-88, 26), `UV`, `uvH` | `ZB.moor` |
| (`moor`) | Vulkangebiet auf dem Moor-Plateau: Vulkane, Höhle, Leiter-Plattform, heiße Quelle, Geysire | x -122..-77, z 3..35, Höhe 3, `VU`, Station `lava` | `vuBau`, `vuFxBau`/`vuFx` in `ZB.moor` |
| `urzeit` | Urzeit-Land (Dinos) rechts vom Vulkan, zwei Ebenen: Langhals mit Rutschschwanz, Rippenhöhle, Nest mit Baby, Flugsaurier-Fels, Seilrutsche | x -76..-26, z 3..23, `DI`, `SEIL` | `ZB.urzeit`, `di…` |
| `outback` | Rote Schlucht, Bach, Riff im See | x 28..55, z 3..31, `ouD`, `ouNatur` | `ZB.outback` |
| `oase` | Wüste | `WWZ` (24, 44), `WUD` | `ZB.oase` |
| `teich`, `berg` | Bergsee mit Seearm | `BS` (82, 28), `BSI` Insel | `ZB.teich`, `ZB.berg` |
| `berg` (Ostseite) | Asien-Berg (Tempel, Treppen) und Japan-Garten (Koi-Teich, Mondbrücke, Kirschen, Wunschbaum) | `ASD`, `GA` | `asBau`, `gaBau` in `ZB.berg` |
| `schnee` | Schneeland | `SN` (47, 85) | `ZB.schnee` |
| `kosmos` | Kosmos | `KO` (105, 90), um 180° gedreht, `koW` | `ZB.kosmos` |

Außerdem: Laufwelt mit 13 Biomen (`BIOMES`, `DECOR`, `GUARD`, `PETS`).

## Stolperfallen
- **Neues Gebiet:** in `L.neu` mit eigenem Seed (`SEEDNEU`), damit die gewürfelte Wiesendeko gleich bleibt (dort nur würfeln, nicht pflanzen: `imBS`). Geister-Zonen in `L.zones` (`weg`, `SRSKIP`, `GEISTSOL`) nicht anfassen. Einzelne Wiesenbäume entfernt man über `WEGBAUM`.
- **Fest/Kollision:** `festBei`, Raster-Füller in `festMerger` (`bergFuell`, `uvFuell`, `stegFuell`, `zbFuell`). `WEICH`/`weich` = durchlaufbar. Nach Änderungen an Wänden testen, ob man mit Sprung hineinkommt.
- **Wasser** nie vor `DECOR` bauen. Mulden brauchen eine Stencil-Maske (`BODENMAT`).
- **Natur** mit den weichen Bausteinen (`zkr`, `zstamm`, `zpine`, `zfrond`, `zpalm`, `zfels`, `laubGe`/`zlaub`), nicht `ico`/`dod`. `zlaub` färbt Grüntöne um. `zkr`/`wm` drehen zufällig (lange Teile: `ry=0`).
- `mergeGroup` verliert UVs und `weich` und kann keine Material-Arrays.
- `lookAt` rechnet in Weltkoordinaten. Für Neigungen an `Pl.g` gilt Rotationsreihenfolge 'YXZ'.
- Neue hohe Bauten: Höhen der Rundflug-Route (`rundStart`) anpassen.
- Was zusammen geändert werden muss: `bsSteg` + `stegFuell`, Vogelbaum-Treppe + Laufstreifen + Geländer, `armForm`-Radius an beiden Stellen, Hüte + `hDruck`.
- `userData.fw` ist das Flugobjekt der Vögel, nie als Zähler oder Schalter überschreiben.
- Seltenheit 6 „Magisch“ (`p:0`, `MAGIE_P` in `resetEggs`) ist nur fürs Mondwölfchen und zählt nicht zum Biom-Bonus (`biomVoll`).
- **Tiere:** neue Art braucht `VIS_STD` (bestimmt allein die Größe). `netz`-Farbfunktion liefert genau `cols.length-1` Werte, frühere Farben gewinnen. In `feld` nie `wert*(bedingung?1:-1)`. Vogel ohne eigenen Zweig wird zum Kometenvogel. Unter Helligkeit 0.12 werden Schlaf-Lidbögen weiß. Große `netz`-Körper brauchen `userData.fest=1` gegen Kopfknicken.
- Kleine Kugeln: nicht `zbBall` (über 900 Dreiecke), sondern `diBall` (Auflösung nach Größe).
- **Figur (Latzhose):** `form()` (R0 0.2405), `chLatzbein`, `latzKante` und die Drehpunkte in `hoseBiegt` gehören zusammen, sonst sieht man Beinansätze. Ziel: Nisis Rundumsicht.
- **Schuhe:** Deko = Kind des Oberschuhs; Beinteile brauchen `userData.stiefel` und Bein-Koordinaten (`chKnie`).
- **Figur (Bewegung):** `lebendig` hält sich beim Sitzen, Reiten, Schwimmen usw. raus; neue Aktivitäten dort als „nicht frei“ eintragen. Umhang: `chUmhang` (kurz bei Tieren mit Schwanz). Neue Röcke/Rückenteile brauchen `a.ferse` (Laufschritt), sonst piekt der Schuh durch.
- **Tiere (Laufen):** `GANG` (Beinlage je Art) muss zur Form passen; sitzende Arten haben ein Steh-Modell (`LAUF`, Lage 3 in `petPose`).
- Die Seilrutsche startet auf der Vulkan-Aussichtsplattform, die gehört zur Zone `moor` (nicht `lava`).
- Greif: `greifNetze` läuft auch allein im Worker, dort nichts von außen benutzen (ca. 50.000 Dreiecke, für alle Greife geteilt).

## Offen
- Wonyoung-Schleifen (22.12.): hochgeladen, laut Nisi noch nicht perfekt; Feinschliff offen.
- Laufen auf vier Beinen und Schönlori-Tippeln/Flügelschlag (22.12.): Test im Spiel und am Handy offen (Ruckeln beim ersten Loslaufen). Mondwölfchen hüpft noch.
- Golem Claude (22.12.): bisher nur „Hallo sagen“. Rätsel/Aufgaben mit Kleidung als Belohnung besprechen Steffi und Nisi erst, noch nicht bauen.
- Beschleunigung (22.12., `kacheln(world,32)` ganz am Ende): große Welt-Netze werden beim Start in Kacheln geteilt. Neue große statische Netze davor anlegen; wer ein so großes Netz später ändern will, muss die Kind-Netze mitdenken. `setTread` kachelt neu; Tier-Anstoß nutzt `nahBei` (Zellenliste) statt aller `PSOL`.
- Asien-Garten (Steffi): Feigenbaum mit Seil, Bambus, Tierbereich (11 Asien-Tiere), Brücke, Laternenplatz hochgeladen. Bei Ruckeln Blumen/Bäume schlanker. Danach auch See-Insel und Kletterbaum hochgeladen. Wasserfall-Terrassen am Adlerberg (`wfTerrassen`, abgespeckt) hochgeladen; Grundriss in `wfBecken`/`wfDrin` (Wassertiere außen herum) mitpflegen.
- Urzeit (22.12., Nisi): hochgeladen; bei Ruckeln weiter abspecken.
- Noch nicht abgenommen: die Tiere, Wächter und Biome ab Outback und vieles vom 21.12. (siehe Archiv).
- Regenbogenschlange schlängelt beim Eierklau los (22.12., hochgeladen): bei Ruckeln Schuppen gröber.
- Zauberwald-Wesen (Steffi): 10 von 11 neu (`wichtNetze`, durchsichtige Flügel: Netz `glas`); bei Ruckeln Dreiecke gröber. Lage 2 (wach sitzend) zeigt noch die Stehfigur.
- Outback-Tierverhalten (22.12., Steffi): nach Bildern hochgeladen (Archiv).
- **Handy-Test** steht fast überall aus (Ruckeln, Ladezeit).
- Idee, nicht gebaut: Tierwünsche (tägliche Wünsche, Herzen als Belohnung). Vorher mit beiden absprechen.
- Steffi braucht für ihren alten Spielstand evtl. noch einen Export aus ihrer alten Version.
