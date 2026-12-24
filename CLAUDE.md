# DreamVale

Browser-Spiel (three.js r160), komplett in `index.html`. Zwei Freundinnen bauen daran (Nisi, Besitzerin des Repos, und Steffi), jede mit ihrem eigenen Claude. Sprache: Deutsch, locker, kurz, ehrlich.
Live: https://denisimu94-art.github.io/Eierklau/

## Was hier rein gehört
Wird bei **jedem Start** mitgeladen und kostet Limit: unter **20.000 Zeichen** bleiben (Nisi, 22.12.). Nicht abwägen: Regel oder Stolperfalle kurz rein, Erzählung ins Archiv.
- **Hierher:** was man vor jedem Anfassen wissen muss: Regeln, Wünsche zum Stil, "nicht wieder einbauen", Karte der Gebiete, Stolperfallen, offene Punkte. 1–2 Zeilen pro Punkt.
- **Ins Archiv** (`docs/ARCHIV.md`, unten anhängen, mit `## Titel (Datum)`): alles Erzählende: Protokolle, Maße, genaue Koordinaten, Varianten, Testergebnisse, Dreieckszahlen.
- Nach einem Feature: Protokoll ins Archiv. Hier nur neue Regeln, Entscheidungen, Stolperfallen, offene Punkte.
- Überholtes **löschen oder ersetzen**, Erledigtes streichen.
- Details: `grep -n "^#" docs/ARCHIV.md` (der jüngere Eintrag gilt).

## Das Wichtigste (zuerst lesen)
1. **Nichts überschreiben.** Erst `git pull`, nur auf dem aktuellen `main` bauen. Nie eine alte oder fremde `index.html` drüberkopieren, sondern nur die einzelnen Neuerungen übertragen.
2. **IMMER erst Bilder, dann fragen, dann erst pushen**: Nichts committen oder pushen, bevor die Person, mit der du gerade chattest, Bilder davon gesehen und **danach** ihr OK gegeben hat. Ein früheres OK gilt nicht für Neues. Nie `push --force`.
3. **Beide bauen direkt in diesem Repo.** `git pull` vor jeder Arbeit und direkt vor jedem Push. Bei Konflikten beide Änderungen behalten, im Zweifel fragen. Was die andere gebaut hat, nur nach Absprache ändern.
4. **Sparsam arbeiten** (Pro-Limit): `index.html` nie ganz lesen, greppen, Ausschnitte lesen.
5. **Name:** Das Spiel heißt DreamVale. Repo, Live-Link, `tools/ek.py`, `ek_...`/`EK` und der Spielstand-Schlüssel `eierklau3d_v1` (`KEY`) heißen bewusst weiter so. **Den Schlüssel nie umbenennen**, sonst sind alle Spielstände weg.

## Stil
- Cute bleibt: rund, weich, fein. Details ins Gesicht, Hände und Füße simpel. Ein bisschen frech ja, griesgrämig nein.
- Keine "Bubbles" (Kugelketten, Scheibenstapel), nichts Schwebendes, keine sichtbaren Bein-Oberkanten, keine komischen Knicke, keine Leuchtblasen um Figuren (Schimmern mit Funkelsternchen).
- Zähne nie über der Mundlinie, kein Fell im offenen Maul, keine "Schwimmhäute" in den Mundwinkeln. Heller Bauch trifft die Mundlinie. Mund berührt weder Augen noch Tentakel.
- **Klare Formen, nicht zusammenmorphen (22.12., Nisi):** Kopf, Beine, Rumpf, Schwanz mit sichtbarer Falte (je eigenes `netz`), nichts wie Knete verschmolzen. Stehend Beine oben weich ansetzen.
- **Alles hängt zusammen:** Teile berühren sich und das, worauf sie stehen. Nichts schaut durch etwas anderes durch.
- **Nie über einen Zaun bauen.** Zäune: links x -122, rechts x 122 (`PEN_HW`), oben an der Mauer z 2.5, unten ca. z 106.
- **Kopfbedeckungen (Nisi):** sitzen am Kopf, nichts steht ab. Kappe: Zöpfe wachsen raus, nicht verkleinern. Blumenkranz: Haare nie stauchen. Hörnchen bei allen Frisuren gleich.
- Zielbild genau einhalten.

## Arbeitsweise und Testen
- Vor dem Zeigen rendern: mehrere Winkel, Gesichter nah, Tiere wach und schlafend.
- `python3 tools/ek.py pruefen` nach Änderungen, muss `'fehler': []` melden. Einmalig: `cd tools && npm i`, `pip install playwright pillow`, `playwright install chromium`. (Timeout: `tools/node_modules` fehlt.) `node_modules` nicht committen.
- Weitere Befehle: oben in `tools/ek.py`.
- **Schlank bauen (Nisi, 24.12.):** neue Gebiete, Avatare und Tiere immer in der schlanksten Version, die **genauso aussieht** (Netze nicht feiner als sichtbar, `diBall` statt `zbBall`, große feste Netze vor `kacheln`). Optik geht vor.
- Nach Umbauten im Gehege: Zäune, Laufen/Springen gegen Hindernisse und ein Tier-Lauf (alle Arten, Tag und Nacht, kein Fehler/NaN). Handy kann Claude nicht testen, das sagen.

## Nicht wieder einbauen / bewusst so
Wiedereinbau erst nach Rückfrage.
- **Grundsätzlich:** Single Player (`BOTDEF` leer). Wege sind okay (auch die Trittsteine im Japan-Garten). Abgenommene Wächter (erste 9, neue nach Steffis Blättern) nicht ohne Wunsch anfassen.
- **Raus:** Seifenblasen, Verstecken, 🎈-Knopf (Badeschaum bleibt), Fotomodus, Einkaufsstraße, Glücksrad, Brutkasten, Fata-Morgana-Schloss, Sphinx mit Rätseln, Dschinn/Wunderlampe, Laternensteigen in der Wüste (Himmelslaternen der Asien-Terrasse bleiben, Steffi), T-Rex als Haustier (jetzt Brachiosaurus), Galaxiedrache als Haustier (jetzt Galaxie-Alien, Steffi 22.12.; Wächter Sternendrache bleibt), Äffchen (jetzt Mandrill, 23.12.). Tier-Avatare (Katze bis Frosch) und die Outfits Klassik, Dino-Fan, Galaxie, Kätzchen, Astronaut, Partygast (22.12., Nisi); Hacker und Pirat (Kleidung und Hut), Astronautenhelm, Katzenohren, Rucksack, Jetpack, Prinzessin-Look (23.12., Nisi; die Flaschen am Astronauten-Axolotl bleiben).
- **Pony (Nisi, 23.12.):** alte Frisuren so lassen, länger nur bei neuen. Alle Feen haben spitze Ohren, sonst kleine echte (`rundOhren`).
- **Gesicht** (Nisi, alle Figuren): Maß ist ihr Entdeckerin-Entwurf. Stirn niedrig, Kinn kurz, Stupsnase, Augen nie hohl, Kiefer schmal, nicht birnig. Ohren auf Augenhöhe.
- **Figur:** keine Steigbügel/Riemen am Sattel, keine runden Schulterkugeln. Pony lang genug, Augen frei, nichts Strähniges oder "im Wind", keine Würste, Zöpfe und Gummis am Kopf.
- **Reiten/Boot/Sitzen:** Beine gestreckt, keine geknickten Knie (Nisi, 22.12.).
- **Füttern** ist Werfen und Fangen: Arm nur drehen (`armDreh`), nie strecken, kein Bücken. **Tier-Menü** `#pbar` sitzt fest unten, neue Knöpfe ins Raster.
- **Tiere:** kein Buckel beim Braunbär, keine Hufe/zu detaillierten Beine, kein Kinnzacken. Nisis eigenen Hermelin-Entwurf nicht hochladen.
- **Greif:** Schnabel mit hohem Nasenrücken, Haken, kleinem Unterschnabel, kein Klumpen. Halskrause aus einem Guss, fließend ins Kinn, keine Einzelfedern.
- **Regenbogenschlange:** Fels läuft nie mit (`userData.fest`); Sockel-Änderungen auch in `schlangeWeg` (`boden`, `nadel`).
- **Engel, Teufel, Ninja, Gärtnerin, Entdeckerin** (von Nisi freigegeben). **Flügel** hängen bei allen am Körper. Der Engelsring schwebt absichtlich.
- **Elefant** (abgenommen): Mund klein, nur zwischen den Stoßzähnen: kein breites Grinsen, kein offenes Staunemaul.
- **Von Steffi freigegeben (neu nach Bild, 22.12.), nicht auf `_sitz`/`_wicht` zurückbauen:** Tiger, Schimpanse (strubbelig), Panda, Roter Panda, Binturong, alle 12 Zauberwald-Wesen samt Schlafpose (Wurzel-Knirps: Eichel in der Schale; Zweig-Hüpfer 23.12.), Manul (ruhige Mandelaugen, feiner Kajal), Schönlori (nie schielen), Ameisenigel (rundes Kinn, Kopf geht weich in den Rumpf: Ausnahme zu „Klare Formen“), Emu, Känguru, Koala (ohne Zeichenstriche), Dornteufel und Vogelspinne (Stacheln/Zangen wachsen raus, nie draufgeklebt), Zebrafink (Pausbäckchen, Augen flach im Gesicht und nah am Schnabel, Kopf federig statt glatt), Waran (Sattelbänder, runde Tupfen, gegabelte Zunge, Schüppchen), Bilby (23.12.: breiter Nasenrücken, keine Schattenrinnen neben der Nase, runde Augen), Kragenechse (23.12.: Kragen steht immer offen, Augen auf eigener Kugelwölbung in `kopfF`, von vorn und von der Seite rund), Storch (23.12.).
- **Mandrill, Kapuziner, Stinktier** (Steffi, 23.12. abgenommen): Mandrill-Bart hellbraun mit Strähnen, Backenfell fein; Stinktier schlanke Fransenbacken, keine Kugelnase.
- **Sichuan-Takin** (von Steffi freigegeben): kleine runde Klauen. Kinnbart voll, haarig, in Fellfarbe: keine Löcher zwischen den Strähnen, kein glatter „Kragen“, nicht heller als das Fell drumherum.
- **Nashorn** (Baby, abgenommen): Panzerfalten ja, aber keine losen Striche an Stirn, Schnute, Brust oder Knien.
- **Indischer Riesenflughund** (Baby, abgenommen): Schlafend in die Flügel gewickelt.
- **Jedes neue Tier** (Steffi, 22.12.) bewegt sich passend (Vögel tippeln/flattern, Vierbeiner laufen, kein Hüpfen) und bekommt 1–2 arttypische Beschäftigungen (Vorbild `OU_ACT`).
- **Mondwölfchen:** Augen klein und dunkel (beim Freuen ^^). Abgelehnt: große goldene Kulleraugen, Strich unter den Augen.
- **Berg und See:** keine Spitzen auf den Gipfeln, kein kantiges flach schattiertes Design, keine Uferdeko-Steine und keine Steg-Leiter bei den Seerosen.
- **Kosmos** (Nisi, 23.12.): kein Sternplatz in der Mitte, keine Trittsteine, ein Kuschelkissen; Pflanzen in Moosinseln (`KOMOOS`), nicht nur Rand. Neue Sterne: `koSternMat`+`koLicht`.
- **Vulkan** (gefällt Nisi sehr, alte Versionen nicht zurück): keine Eier in der Höhle, keine Wiese auf der Platte, Rauch nie als Bubbles, Kante als durchgehende Felswand (keine losen Steine drüber, keine glatten Schrägen), Felsen kantig mit Struktur (nicht weich oder aufgeklebt; alle über `vuMat`), Kante zur Wiese klar statt verschwommen (`vuZG`/`vuXO`), Geysire aus demselben Stein wie die Quelle (keine bunten Sinterteller, Kompromiss Nisi/Steffi) mit Abstand zur Leiter. Quellenablauf ist ein kurzer Fall von Becken zu Becken, kein langes Band übers Wasser.
- **Urzeit:** Langhals steht oben, der Schwanz ist die Rutsche nach unten; Nest unten; Baby ohne abstehende Augen; Flugsaurier-Fels in der unteren Ecke rechts am Zaun (nicht vor die Treppe); kein dunkler Rand am Boden.
- **Schneeland** (Nisi, 23.12. freigegeben): kein gefrorener Wasserfall, See mit Buchten, Rodelhügel (`ROD`; Tiere auf dem Bauch, Spielerin auf dem Po), Schlitten nur Deko, keine Bude, nur eine Bank.
- **Moor-Wasserfälle** (Nisi, 23.12.): waren schon schön, nur Fehler richten. Keine Steinstufen.
- **Wüste:** eine Pyramide mit Steinspitze (nichts Goldenes) und nur einer kleinen ausgebrochenen Öffnung, kein großer Eingang (Steffi, 23.12.), keine Blumen/Büsche, keine Steintürme, kein roter Ball, keine Sternschnuppen (nur Kosmos, Nisi). Pyramidensteine: Mittelding aus glatt (Nisi) und rau (Steffi), `WU_PYR_MIX`.
- **Känguru:** keine Seitenlage beim Kuscheln.
- **Outback:** kein Bumerang, keine blauen Kristalle, keine Felsmalereien; naturell, nicht mehr Blumen.
- **Outback-Bäume** (Steffi, 22.12.): Flussbaum niedrig und natürlich, keine Stelzenwurzeln, keine aufgeklebten Rindenstriche. Rinde immer detailliert (`ouHolz`).
- **Zauberbaum:** geschlossene Augen, keine Zähne, keine Rune, keine Eule, keine Laternen am Boden. Laternen, Kissen, Schaukel sind abgenommen.
- **Moor:** nur zwei knochige Bäume (keine weiteren), keine runden Bäume am Südrand.
- **Galaxie-Alien** (Steffis Bild, 22.12., „perfekt“): Augen flach, alle drei gleich, blass mit rosa Leuchtbogen (gewölbt wirkt von schräg schielig). Nicht ohne Wunsch ändern.
- **Kosmischer Hirsch** (Reittier), **Yeti** und **Dschungel** (`DJ`, ohne Rutsche), Steffi 23.12.: nicht ohne Wunsch ändern.
- **Lavagolem** (Steffi, 23.12.): Fugen weich, keine dunklen Umrisse. Form `golemNetze`, Feuer/Asche `golemWaechter`.
- **T-Rex** (Steffi, 23.12.): Spielstil wie die anderen Wächter, nicht realistisch (keine Sprenkelhaut). `trexNetze`; `trexWaechter` biegt Beine, Hals und Schwanz pro Bild (Schwanz nie als eigenes Glied: Lücke).
- **Eier** (Steffis Bild, 22.12.): Farbe = Seltenheit, nicht Biom. Ändern nur in `eiNetze`.
- **Tierschilder** (Nisi, 23.12.): nur über dem angetippten Tier.
- **Rosa Kakadu** (Steffi, 23.12.): Haube gehört zum Kopfnetz (`kopfH`), nie aufsetzen; Schnabel schlank; Flügel flach.
- **Einhörner** (Steffi, 23.12.): dicke Locken (Nisi), feine Hufe, Fesselbehang (Ausnahme zu „Füße simpel“), Sattel je Einhorn. Wald: Haselnussaugen (Nisi). Sternenglanz bleibt weiß; Nordlicht: Aurora nur als Schimmern im Haar (Schleier „zu krass“). Nicht ohne Wunsch ändern.

## Gebiete im Gehege
Draufsicht: rechts = +x, oben = Mauer (kleines z).
| Id | Gebiet | Lage / Konstanten | Builder |
|---|---|---|---|
| `jungle`, `nest`, `wald`, `einhorn` | Dschungel, Vogeldorf, Waldlichtung, Einhorn-Wiese | `L.zones` | `ZB.<id>` |
| `zauberbaum` | Zauberbaum mit Korbschaukel; hinten daneben der Moosgolem **Claude** (Name von Steffi und Nisi, nicht der Wächter-Golem) | `ZBM` (-107.5, 60), `GOLEM` (-113.8, 41.4) | `zauberbaum`, `golemBauen` |
| `moor` | Moor mit Plateau | `UVO` (-88, 26), `UV`, `uvH` | `ZB.moor` |
| (`moor`) | Vulkangebiet auf dem Moor-Plateau: Vulkane, Höhle, Leiter-Plattform, heiße Quelle, Geysire | x -122..-77, z 3..35, Höhe 3, `VU`, Station `lava` | `vuBau`, `vuFxBau`/`vuFx` in `ZB.moor` |
| `urzeit` | Urzeit-Land (Dinos) rechts vom Vulkan, zwei Ebenen, Seilrutsche | x -76..-26, z 3..23, `DI`, `SEIL` | `ZB.urzeit`, `di…` |
| `outback` | Rote Schlucht, Bach, Riff im See | x 28..55, z 3..31, `ouD`, `ouNatur` | `ZB.outback` |
| `oase` | Wüste | `WWZ` (24, 44), `WUD` | `wuBau` in `ZB.oase` |
| `teich`, `berg` | Bergsee mit Seearm | `BS` (82, 28), `BSI` Insel | `ZB.teich`, `ZB.berg` |
| `berg` (Ostseite) | Asien-Berg (Tempel, Treppen) und Japan-Garten (Koi-Teich, Mondbrücke, Kirschen, Wunschbaum) | `ASD`, `GA` | `asBau`, `gaBau` in `ZB.berg` |
| `schnee` | Schneeland | `SN` (47, 85) | `ZB.schnee` |
| `kosmos` | Kosmos | `KO` (105, 90), um 180° gedreht, `koW` | `ZB.kosmos` |

Außerdem: Laufwelt mit 13 Biomen (`BIOMES`, `DECOR`, `GUARD`, `PETS`).

## Stolperfallen
- **Neues Gebiet:** in `L.neu` mit eigenem Seed (`SEEDNEU`), damit die Wiesendeko gleich bleibt (dort nur würfeln, nicht pflanzen: `imBS`). Geister-Zonen in `L.zones` (`weg`, `SRSKIP`, `GEISTSOL`) nicht anfassen. Einzelne Wiesenbäume: `WEGBAUM`.
- **Fest/Kollision:** `festBei`, Raster-Füller in `festMerger` (`bergFuell`, `uvFuell`, `stegFuell`, `zbFuell`). `WEICH`/`weich` = durchlaufbar. Nach Änderungen an Wänden testen, ob man mit Sprung hineinkommt.
- **Wasser** nie vor `DECOR` bauen. Mulden brauchen eine Stencil-Maske (`BODENMAT`).
- **Natur** mit den weichen Bausteinen (`zkr`, `zstamm`, `zpine`, `zfrond`, `zpalm`, `zfels`, `laubGe`/`zlaub`), nicht `ico`/`dod`. `zlaub` färbt Grüntöne um. `zkr`/`wm` drehen zufällig (lange Teile: `ry=0`).
- `mergeGroup` verliert UVs und `weich` und kann keine Material-Arrays.
- Canvas-Texturen: `colorSpace=SRGBColorSpace`, sonst blass.
- `lookAt` rechnet in Weltkoordinaten. Für Neigungen an `Pl.g` gilt Rotationsreihenfolge 'YXZ'.
- Neue hohe Bauten: Höhen der Rundflug-Route (`rundStart`) anpassen.
- Bewegliches in einer Zone (z. B. Ameisen) in einem `st.anim`-Bau erzeugen (`art`): `stSpiel()` leert `OUF`, was im Zonen-Builder dort landet, ist weg.
- Gehört zusammen: `bsSteg` + `stegFuell`, Vogelbaum-Treppe + Laufstreifen + Geländer, `armForm`-Radius an beiden Stellen, Hüte + `hDruck`, Wonyoung-Schleife auf dem Gummi (abgenommen): `HTIE.wony`, Zopfpunkte, `ort`.
- Dschungelwege sind EIN `b`-Pfad.
- `userData.fw` ist das Flugobjekt der Vögel, nie als Zähler oder Schalter überschreiben.
- Seltenheit 6 „Magisch“ (`p:0`, `MAGIE_P`/`EINH_MAGIE_P` in `resetEggs`): nur Mondwölfchen (Asien), Sternenkeim (Zauberwald, `wichtNetze` 11; Art 10 = Zweig-Hüpfer), Kosmischer Hirsch (Kosmos), Sternenglanz-Einhorn (in allen drei, Ei über `uniEi`). Zählt nicht zum Biom-Bonus (`biomVoll`).
- **Tiere:** neue Art braucht `VIS_STD` (bestimmt allein die Größe). `netz`-Farbfunktion liefert genau `cols.length-1` Werte, frühere Farben gewinnen. In `feld` nie `wert*(bedingung?1:-1)`. Vogel ohne eigenen Zweig wird zum Kometenvogel. Unter Helligkeit 0.12 werden Schlaf-Lidbögen weiß. Große `netz`-Körper brauchen `userData.fest=1` gegen Kopfknicken.
- Kleine Kugeln: nicht `zbBall` (über 900 Dreiecke), sondern `diBall` (Auflösung nach Größe).
- **Lockenfee-Haare** (`vierlocken`): modellierte Netze (`hForm`, Daten `VL_*`), das Pony wächst aus `vlGrund()`, Geometrie gemerkt in `SKULPT`. Zöpfe unter Hutkrempen weich drücken (harte Grenze = Zackenrand). Schleifen sitzen immer AN den Haargummis (Nisi; Platz aus `VL_OBEN`/`VL_UNTEN`). Strähnchen nur über `aH.z` unter -1, sonst ändern sich die alten Frisuren.
- **Figur (Latzhose):** `form()` (R0 0.2405), `chLatzbein`, `latzKante` und die Drehpunkte in `hoseBiegt` gehören zusammen (Rumpf: `CHP`, `CH_S`, `natKante`; Entdeckerin-Latzseite gerade: `natZ`), sonst sieht man Beinansätze. Ziel: Nisis Rundumsicht.
- **Arme:** Arm und Hand aus einem Profil (`chArmHaut`, Nisi: nie „draufgesteckt“). Hand = `handMesh(a,arm)`, nicht das letzte Netz. Ellenbogen: `ARMRUHE`, `ebAus`.
- **Schuhe:** Deko = Kind des Oberschuhs; Beinteile brauchen `userData.stiefel` und Bein-Koordinaten (`chKnie`).
- **Kopf:** Umriss `KUM`, nie strecken. Unter y -0.3 `kinnZu`; Gesicht+Ohren: `GHUB`. `kopfWarp` passt Haare/Hüte an (nicht `userData.sitzt`/`ohr`).
- **Figur (Bewegung):** `lebendig` hält sich beim Sitzen, Reiten, Schwimmen usw. raus; neue Aktivitäten dort als „nicht frei“ eintragen. Umhang: `chUmhang` (kurz bei Tieren mit Schwanz). Neue Röcke/Rückenteile brauchen `a.ferse` (Laufschritt), sonst piekt der Schuh durch. `userData.rock`-Teile nie mit geteilter Form (Sitzen verbiegt sie).
- **Tiere (Laufen):** `GANG` (Beinlage je Art) muss zur Form passen; sitzende Arten haben ein Steh-Modell (`LAUF`, Lage 3 in `petPose`).
- Der Seilrutschen-Start (Vulkan-Plattform) zählt zur Zone `moor`, nicht `lava`.
- `greifNetze`, `drachenNetze`, `golemNetze`, `trexNetze`, `yetiNetze`, `ehKern` laufen allein im Worker, nichts von außen benutzen.
- `kacheln(world,32)` (ganz am Ende) teilt große Welt-Netze beim Start in Kacheln: neue große statische Netze davor anlegen, spätere Änderungen müssen die Kind-Netze mitdenken. Bei diesen Netzen sind `color`/`normal` danach 16 Bit (`schmal`): nur über `getX`/`setXYZ` lesen/schreiben, nie über `.array`. `setTread` kachelt neu; Tier-Anstoß nutzt `nahBei` statt aller `PSOL`.
- Wüste: Dünenhöhe aus `wuBoden` (Plätze und Posen mitrechnen). Korbprofil `KORBR` gilt auch für Korbboden und Schlange. Quellfall: `WUD.becken` steuert die Schalen im Fels (`wuFels`) und die Wasserbahnen (`wuFxBau`) zugleich.
- Wasserfall-Terrassen (`wfTerrassen`): Grundriss in `wfBecken`/`wfDrin` mitpflegen (Wassertiere außen herum).
- Zweibeiner (`GANG` `zweibein`, `zweiGang`/`huepferGang`): bewegliche Teile brauchen `userData.alien` und liegen unter Drehpunkten.
- Gelenke an Vierbeinern (Waran `ouMann`): Gruppe bleibt im Ursprung, Drehpunkt in `userData.dreh` (`waranUm`), sonst rechnet der Gang falsch.
- Bewegung Outback: Känguru hüpft über `kaengHupf` (Gelenke `ouHupf`), Zebrafink fliegt über `zfFlug` (`u.zfL`, `u.flh`; bei `zwei`-Gang zieht `uGang.z` die Füße an), beim Klettern laufen die Beine über `u.klettert` (Tier braucht einen `GANG`-Eintrag).
- Frisur `abenteuer`: Flechtkranz und Stirnlocken stehen bewusst nicht in `B.frei`, sonst verschwinden Kappe und Blumenkranz im Haar. Pony, Kranzzopf und `kranzRadius` passen zusammen.
- Code ans Ende eines `ZB.<id>` nach dessen echter Klammer setzen (dazwischen fremde Funktionen, sonst Startabsturz).
- Schmale Grate im Gesicht (Nasenrücken) werfen von vorne dunkle Rinnen: nur die Normalen glätten, die Form bleibt (Vorbild Ende von `'Bilby'(H)`).
- Reiten: Sitzhöhe = Po (`PO_Y`) auf gemessener Sattelfläche, nie nach `unten(a)` (Röcke schweben sonst). Zügel neuer Einhörner: `zuegelNeu`. Testbilder zweimal rendern (`rockFaellt` erst im 2. Bild).
- Einhörner: Netze in IndexedDB `dreamvale-netze`. Nie das alte als Platzhalter (Nisi).
- **Schatten** (Nisi): nur Figur, Tiere, Wächter, Bäume (Tempo), `schattenSparen` schaltet den Rest ab. Neuer Baum-Baustein → `alsBaum`/`baumAb`, neues Wesen → `alsTier`.
- **Bündeln** (`buTakt`, `BUENDEL_AN`): kleine Teile werden zusammen gezeichnet, Originale liegen auf Ebene 1 (neue Kameras/Strahlen beachten).
- Gebiete baut beim Start nur `featuresLoad()`; kein zweites `stBuild()` (Ladezeit).

## Offen
- Gärtnerin vorn noch birnig.
- Handy: fast alles seit 22.12. ungetestet, auch Schatten/Bündeln. Ca. 900 MB.
- Lange Haare + alte Flügel (Engel, Teufel, Feen): Ansätze verdeckt, erst mit Nisi (vgl. `FL_HAAR`).
- Hüte noch aufzuhübschen: Krone, Kopfhörer, Pharao.
- Mondwölfchen hüpft noch.
- Golem Claude: nur „Hallo sagen“. Rätsel mit Kleidung als Belohnung erst mit beiden besprechen.
- Ruckelt's, abspecken: Asien-Garten (Blumen/Bäume), Urzeit, Regenbogenschlange (Schuppen), Zauberwald-Wesen.
- Nicht abgenommen: vieles vom 21.12. ab Outback (Archiv), die neue Wüste.
- Zauberwald-Wesen: Lage 2 zeigt noch die Stehfigur.
- Idee: tägliche Tierwünsche (Herzen als Lohn), erst mit beiden absprechen.
- Steffi: evtl. Export des Spielstands aus ihrer alten Version.
