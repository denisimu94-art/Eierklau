# DreamVale

Browser-Spiel (three.js r160), komplett in `index.html`. Zwei Freundinnen bauen daran, jede mit ihrem eigenen Claude.
Schwerpunkt in diesem Repo waren bisher die **Tiere**. Sprache: Deutsch, locker, kurz, ehrlich.

**Name (20.12.):** Das Spiel heißt jetzt **DreamVale** (vorher "Eierklau 3D"). Geändert nur, was man sieht: Tab-Titel und Startseite (`index.html`), App-Name (`manifest.json`), README, Kopf von `tools/ek.py`. **Bewusst unverändert:** das Repo heißt weiter `Eierklau` (und damit der Live-Link unten), und der Spielstand-Schlüssel bleibt `eierklau3d_v1` (`KEY`). Den Schlüssel nie umbenennen, sonst sind alle Spielstände weg (auch Steffis alter Stand). Die internen Kürzel `ek_...`, `EK` und `ek.py` bleiben ebenfalls. Auf der Startseite steht `Dream<span>Vale</span>` (Vale in Orange), das "3D" ist bewusst weg. Wenn du "Eierklau" im Code, im Repo-Namen oder im Live-Link siehst, ist das gewollt und kein vergessener Rest. Das Eierklauen selbst bleibt das Spielprinzip (`sfx` `klau`, Texte auf der Startseite). Falls das Repo doch mal umbenannt wird: Der Pages-Link ändert sich und der alte wird nicht weitergeleitet, Steffi braucht `git remote set-url`, der Live-Link unten muss angepasst werden, und die Homescreen-Icons am Handy müssen neu hinzugefügt werden (vorher den Spielstand sichern).

Die ausführliche Entwicklungsgeschichte (Änderungsprotokolle 14.-20.12., Bau-Details der Gebiete, entfernte Dinge) steht unverändert in `docs/ARCHIV.md`. Dort per `grep -n "^## " docs/ARCHIV.md` nachschlagen, wenn du an einem Gebiet oder Feature arbeitest. Entscheidungen wie "nicht wieder einbauen" stehen zusätzlich hier unten.

## Das Wichtigste (zuerst lesen)
1. **Nichts überschreiben.** Erst `git pull`, nur auf dem aktuellen `main` bauen. Nie eine alte oder fremde `index.html` drüberkopieren, sondern nur die einzelnen Neuerungen übertragen.
2. **Ohne ihr OK nichts committen oder pushen.** Nie `push --force`.
3. **Steffi baut direkt in diesem Repo mit**, mit ihrem eigenen Claude. `git pull` vor jeder Arbeit und direkt vor jedem Push. Bei Konflikten beide Änderungen behalten, im Zweifel fragen. Was die andere gebaut hat, nur nach Absprache ändern.
   - "Ihr OK" heißt: das OK der Person, mit der du gerade chattest. In den Notizen unten ist mit "sie" die Besitzerin des Repos gemeint, nicht Steffi.
4. **Sparsam arbeiten** (Pro-Limit): `index.html` nie ganz lesen (rund 500.000 Zeichen), mit grep suchen, gezielt Ausschnitte lesen.

## Stil (Wünsche aus dem bisherigen Feedback)
- Cute bleibt. Details ins Gesicht, Hände und Füße simpel.
- Keine "Bubbles" (Kugelketten, Scheibenstapel), nichts Schwebendes, keine sichtbaren Bein-Oberkanten, keine komischen Knicke.
- Keine Leuchtblasen um Figuren. Schimmern lieber mit Funkelsternchen.
- Zähne nie über der Mundlinie, kein Fell im offenen Maul, keine "Schwimmhäute" in den Mundwinkeln.
- Heller Bauch trifft die Mundlinie. Mund darf Augen oder Tentakel nicht berühren. Gliedmaßen anatomisch sinnvoll ansetzen.
- Ein bisschen frech ist gut, griesgrämig nicht.
- **Alles hängt zusammen** (gilt immer): Leitern, Rutschen, Podeste usw. berühren sich und das, worauf sie stehen. Nichts schaut durch etwas anderes durch. Vor dem Zeigen aus mehreren Winkeln rendern.

## Arbeitsweise
- Vor dem Zeigen selbst rendern (`tools/ek.py`), Gesichter auch in Nahansicht prüfen.
- Formen-Helfer: `wKit(g,k)` (Ellipsoide, Flächen, Röhren, Büschel), Beispiele in den Wächter-Funktionen.
- In `makePet`: `schale` (Fläche mit Farbfeldern), `netz` + `smin`/`ell`/`kegel` (Teile verschmelzen zu einer Form, siehe Robbe, Seestern und Maus).
- Nach Änderungen `python3 tools/ek.py pruefen`.

## Praktisches
- Spielstand sichern/laden ist drin (`bSave`, unten im Index-Menü). Die Freundin braucht für ihren alten Stand (`localStorage` `eierklau3d_v1`) noch einen Export in ihrer alten Version.
- Handy-Leistung prüfen. Vierbeiner vielleicht noch detaillierter (ihr Wunsch, nicht dringend).
- Live: https://denisimu94-art.github.io/Eierklau/

## Dauerhafte Entscheidungen (nicht wieder einbauen, bewusst so)
Kurzfassung aus den alten Abschnitten (Wortlaut unverändert, Quelle in Klammern). Vor dem Wiedereinbauen immer erst Nisi fragen.
- Alle 9 Wächter sind abgenommen. Nicht ohne Wunsch anfassen. _(Übergabe 14.12.)_
- Das Spiel ist bewusst Single Player: `BOTDEF` ist leer, es gibt keine Computer-Nachbarn. _(Übergabe 14.12.)_
- Gebietsgrenzen und Wege: **Nisi kümmert sich um die Wege**, Steffis Claude baut daran nichts. (Verworfen: Abgrenzungen A/B/C, "wie im Zoo".) _(Steffi 14.12.)_
- Wege: Trampelpfad-Ideen gefallen Nisi nicht, **Wege lassen wir weg**. _(Steffi 14.12.)_
- Seifenblasen und Verstecken sind ganz raus (ihr Wunsch, nicht wieder einbauen). Der Schaum beim Baden bleibt. Der 🎈-Knopf ist weg. _(Steffi 14.12.)_
- Fotomodus (📷, `foto`) ist ganz raus (ihr Wunsch, nicht wieder einbauen). _(Steffi 14.12.)_
- Sattel dicker, liegt sichtbar auf der Decke. Steigbügel und Riemen sind raus (ihr Wunsch, nicht wieder einbauen). _(Reiten)_
- Bauch, Schulterschrägen und beim Kleid auch der Rock sind eine Form (`rumpf`, `schultern`, Surface Nets über `hairMesh`). Die runden Schulterkugeln sind raus, nicht wieder einbauen. _(Schultern)_
- Ihre Wünsche: Pony lang genug, Augen frei; nichts Strähniges oder "im Wind"; keine Würste; Zöpfe und Gummis immer am Kopf. _(Haare)_
- Füttern ist jetzt Werfen und Fangen (ihr Wunsch, kurz: 2.3 s): Figur wirft von unten, Tier hüpft und schnappt. Arm wird nur gedreht (`armDreh`), **nie strecken**. Kein Hinlegen/Bücken beim Füttern. _(Füttern)_
- `#pbar` sitzt fest unten über Joystick und Sprung (3x2, `pbtn`), nicht mehr am Tier (ihr Wunsch: nicht wieder mitwandern lassen). Neue Knöpfe dort ins Raster. _(Tier-Menü)_
- Vulkan-Umbau (größer, Schmiede, Geysire, Edelsteine) wurde ausprobiert und von ihr **verworfen** ("lassen wir erst mal"). Nicht wieder einbauen, bevor sie fragt. _(Vulkan-Umbau)_
- Das flimmernde Schloss in der Oase samt Belohnung (`fataStart`, `fataEnde`, `WC.fata`, `WUE.fata*`) ist komplett raus. Nichts anderes hing daran: Laternen, Flöte, Wunderlampe und Sphinx laufen unverändert. _(Fata Morgana, ihr Wunsch, nicht wieder einbauen)_

## Bau-Regeln und Stolperfallen (technisch)
Auch hier Wortlaut unverändert aus den alten Abschnitten.
- Außerdem neu: Schlafpose (`einkuscheln`, `SCHLAF`), Welt ist fest (`festBei`; mit `WEICH` gebaut = durchlaufbar), Wegfindung der Tiere, Trampolin begehbar.
- Natur weich statt eckig: `zkr` (knubbelige Kronen), `zstamm`, `zpine`, `zfrond` (gebogene Blätter), `zpalm`, `zfels`/`zrock`. Neue Bäume/Felsen bitte damit bauen, nicht mit `ico`/`dod`.
- Alle Bäume im Gehege **außer Dschungel** haben das Blätterlaub der Waldlichtung: `laubGe` (aus dem Wald herausgezogen), `zlaub` (Kronen gecacht, auch `ztree` nutzt es), `zlaubGross` (Vogelbaum, Schaukelbaum), Tannen mit Nadelzweigen (`tannGe`), rosa Bäume als Laubkronen mit Blüten (`bluetenKrone` ist raus). Neue Bäume bitte damit bauen.
- Die Arme (`armForm`) drehen sich um die Schultermitte und sind dort so rund wie die Schulter (0.008 kleiner, sonst flimmert es). Radius immer an beiden Stellen ändern.
- Unter Hüten legen sich die Haare an (`hDruck`, Maße passen zu `hatOn`: bei Hut-Änderungen mitziehen).
- Kletterpark begehbar: gegen eine Leiter laufen = hochklettern (`KL`, `klAuf`, Flächen in `st.klettern` in `ZB.jungle`; bei Umbauten mitziehen). Dach, Kronen, Stämme und obere Äste werden durchsichtig, wenn sie die Figur verdecken (`st.anim` art `laub`, `laubFx`).
- Das Band erst nach `mergeGroup` anhängen (sonst fehlen die UVs, Muster unsichtbar).
- Schwungbereich der Schaukeln freihalten: Bananenbaum (jetzt x -13) und Pflanzen weggerückt. Bei neuer Deko dort den Schwung mitdenken.
- Für Steffis Claude: Gebiete draußen (`DECOR`) entstehen beim Laden **vor** den Wasser-Bausteinen. Neues Wasser dort erst danach bauen (Muster: `bioWasser`), sonst lädt das Spiel nicht. Der Oase-Teich bekommt sein Wasser jetzt über `st.wasser` in `ZB.oase`. Bei Konflikten beides behalten.
- Sphinx-Rätsel (`RAETSEL`, `S.sph`, ein Rätsel pro Spieltag): 1. Treffer goldenes Sphinx-Kätzchen, 2. Pharaonen-Look (Hut `pharao`, erst dann in den Skins), danach Geld. Rätsel zum Spiel mitpflegen, wenn sich dort etwas ändert.
- Fehler gefunden (15.12., mittags): Schweben, Segeln und Hängematte setzen `Pl.g.rotation.order` auf 'XYZ' zurück. Dann kippte die Schwimmneigung je nach Blickrichtung zur Seite oder nach hinten ("dreht sich komisch"). `schwimmUpdate` setzt die Reihenfolge jetzt selbst auf 'YXZ'. Für eigene Neigungen an `Pl.g` gilt dasselbe.
- Bauweise: Surface Nets (`netz`) mit Farbfeldern. Aufpassen: In `feld` nie `wert*(bedingung?1:-1)` schreiben (kippt das Vorzeichen), sondern `bedingung?wert:-1`. Schlaf: Beine über `bein()`/`SCHLAF.beine`, `NEU._tief` setzt das Tier tiefer.
- Jetzt: Timer heißt `WUE.still`, `WUE.ruhe` bleibt die Schlange. Beim Erweitern von `WUE` neue Felder vorher mit grep auf Namensgleichheit prüfen.

## Aktuelle Arbeit (20.12.): die 18 neuen Tiere überarbeiten
**Warum:** Die 18 Tiere, die Steffis Claude am 15.12. von Hand gebaut hat (`NEU`, Abschnitt "18 neue Tiere" weiter unten), sahen neben den 86 alten nicht hübsch aus (Nisi). Steffi sitzt neben Nisi und ist einverstanden, damit ist die Regel "Was die andere gebaut hat, nur nach Absprache ändern" erfüllt.

**Vorgehen:** Nach Körperbau in Gruppen, dann ein Tier nach dem anderen mit Nisi durchgehen. Jedes Tier näher an das echte Tier bringen (Gesicht, Körperbau, Zeichnung, Schwanz), der süße Stil bleibt. Vor dem Zeigen wach und schlafend aus mehreren Winkeln rendern. Eine Referenzabbildung von Nisi spart viele Runden (beim Braunbär hat ihre Vorlage die Richtung gebracht).

**Gruppen:** 1 Vierbeiner (Stinktier, Braunbär, Kojote, Capybara, Schneeleopard) · 2 Sitzende (Kapuzineräffchen, Hermelin) · 3 Krabbler/Insekten (Krabbe, Pfauenspinne, Meganeura, Galaxie-Schmetterling) · 4 Vogel (Schwan) · 5 Dino/Echse (Glühgecko, T-Rex) · 6 Blobs (Rußmännchen, Roboter) · 7 Fische (Kugelfisch, Rochen).

**Stand 20.12., nachmittags (Gruppe 1 fertig, committet und hochgeladen; als Nächstes Gruppe 2):**
- Stinktier und Braunbär: von Nisi abgenommen.
- Kojote: nach Gemini-Referenz von Nisi überarbeitet (große Ohren, helle Augenbrauenpunkte, Backenfell, Brustlatz über `latz()` (gemeinsamer Baustein, auch Braunbär) mit kurzer zweiter Fellreihe unten, Sattel als zweitönige Fläche mit Fellzacken auf dem Rücken, Stirnfleck, cremefarbene Pfoten, schlankere Beine (`bein`-Breite 0.88), Schwanz wieder die Fuchs-Form nach oben (`case'fox':...:case'coyote'`, Schlafpfad `SW.fox`; ein nach unten hängender Schwanz wirkte immer unnatürlich, Nisi: "wieder nach oben, wie vorher"), Ohrfell über `ohren(...,fell:[[t0,Versatz,Winkel,Länge,Breite,Relief,Farbe],...])` = 3 kleine Zipfel im unteren Ohrdrittel, flach an beiden Enden wie die Latz-Zipfel (größere/mehr Zipfel ragten als "Krone" über den Ohrrand, eine Fellfläche mit Wellenrand fand Nisi furchtbar). Latz: genau die 5 Zipfel wie beim Bär in kleiner, so lang, dass sie unters Kinn reichen, KEINE Extra-Teile (äußere Zipfel und zweite Reihe fand Nisi falsch). Latz und Ohrfell sind von Nisi abgenommen ("jetzt hübsch").). Referenz von Nisi: Gemini-Bild (Chibi-Kojote, Ohrbüschel, flauschiger Brustlatz, schlanke Beine). Schlafpose: Nisi fragte, ob die Beine wie auf ihrem Bild gehen (Oberschenkel-Wulst, Vorderpfote unterm Kinn, Schwanz um den Körper), erst nach den wachen Tieren entscheiden.
- Kojote: wach von Nisi abgenommen (Schwanz wieder Fuchs-Form nach oben).
- Capybara: nach Nisis GPT-Zielbild (Turnaround-Blatt: runder Kopf, kleine dunkle Rundbox-Schnauze mit "Y", kleine runde Ohren, kurze Beine mit dunkelbraunen "Stiefeln", winziger Schwanz, "minimal details") neu gebaut, wach von Nisi abgenommen (v6). Verworfen (Nisi): v1 mit eckiger Schnauze ("furchtbar"), v2 mit weicher Schnauze und Orange ("zu breit, Vorderbeine komisch, die komische Orange weg"). Maße (Stand v5, 20.12. nachmittags, nach Nisis "Körper plattgedrückt und zu breit, Beine dünner und kleiner, etwas Brustfell"): Körper `A('s',c1,0,0.95,-0.4,1.43,1.46,2.0)` (schmal und hoch, Breite 1.3 war Nisi dann wieder zu schmal, 1.56 zu breit, mit `userData.fest=1`, sonst knickt `schlafKopf` ihn beim Schlafen), Kopf `hy 1.6`/`hz 0.5`, `HR [0.78,0.72,0.74]` (fast Kugel, `pausbacke(0.05)`), Beine `bein(...,0.68,0.62,0.2)` (Breite, `top`, neuer Parameter `gr` = Höhe der Farbgrenze Stiefel/Bein, Standard 0.28) bei x ±0.35, z 0/-0.85 (die Vorderbeine müssen UNTER dem Körper stehen, weiter vorn schauen ihre Oberkanten aus der verjüngten Brust). Schnauze = `stueck` als abgerundeter Quader (Superellipse `pw` 2.4, dunkel `0x8c644b`) mit "Y" aus drei Röhren, die über `sz(x,y)` auf der Oberfläche liegen. Kleine Augen (`es 0.8`), Wangen von Hand, Ohren `typ:'rund'` braun mit dunklem Innenohr, kleine Schwanzkugel (auch beim Schlafen, dort tiefer: y 0.62, z -1.36; Nisi vermisste sie). Brustfell: nur 3 kleine Zipfel über `latz` (`ex` 0.715, Länge 0.62 bis 0.72, Relief 0.055 bis 0.07, Breite 0.3, nur wach, `!SCHLAF`), reichen bis unters Kinn (kürzere Zipfel sahen oben abgeschnitten aus); fünf größere Zipfel sahen wie eine Schürze aus. Die Orange mit Blatt ist ganz raus. Das innere `bel`-Ellipsoid ist klein und liegt im Körper (sonst schaut es vorn als Naht heraus). Schlafpose sieht brauchbar aus (Kopf abgelegt, kleine Beine), aber nicht mit Nisi besprochen.
- Schneeleopard (20.12. nachmittags, nach Nisis GPT-Zielbild: flauschiger, detailliertere Fellzeichnung, Schwanz nach oben wie beim Fuchs), wach von Nisi abgenommen (v4): Farben `c:[0xc6bfb4,0x5c5b61]` (warmes Graubeige, dunkle Flecken), `bel` 0xf2e8d4 (creme). Kopf im Fuchs-Zweig (`buesche`, Backenfell mit 0.72 der Fuchs-Höhe, Wangen und Schnauze cremefarben), Ohren `typ:'blatt'` mit dunkler Rückseite (`col:c2`), cremefarbenem Innenohr und 3 Fellzipfeln (`typ:'spitz'` sah wie ein Wolf aus, `rund` wie ein Bär), Kopfflecken über `fleck(...)`. Brustlatz: 5 Zipfel in `bel` genau wie beim Kojoten (`latz` unverändert). Ein Versuch mit tieferem Start, längeren und früh runden Zipfeln (neuer Wert `rp`) wirkte "klobiger statt flauschiger" und ist wieder raus. Körperflecken (v3, Nisi: gewölbte Flecken sahen wie "Pickel" aus): eigener Helfer `fl(winkel,z,ra,rb,drehung,farbe,ring)` im Block `if(n==='Schneeleopard')`, jeder Fleck ist eine **flache, aufgemalte Fläche** genau auf dem Körper (Abstand 0.009, Normalen vom Körper), Form ein runder Punkt (Nisi wollte die runden Punkte von v2 behalten, nur ohne Hügel; unregelmäßige Ränder und größere Flecken fand sie "neu designt"), `ring=true` = Punkt mit hellem Kern (Ring mit freier Mitte, ohne zweites Teil darüber, sonst z-Flimmern). Im Helfer keine zusätzlichen `rnd()`-Aufrufe, sonst verschieben sich die Stellen. Sechs Reihen mit Zufallsversatz (feste Zufallsfolge), 22 kleine Füllflecken, je 3 dünne Scheiben (Höhe 0.02) an jedem Bein, Schwanzflecken flach (0.04). Gewölbte Kugel-Flecken (`PG.s`, Durchmesser 1) nicht wieder nehmen. Schwanz: Fuchs-Form (`case'leo'` hängt im `fox`-Zweig, Schlafpfad `SW.fox`), dunkle Spitze (`c2`), 14 Schwanzflecken entlang der Kurve (nur wach, `!SCHLAF`, beim Schlafen fehlen sie noch). Pfoten cremefarben (`bein` mit `gr` 0.19). Schlafpose rendert ordentlich (Kopf abgelegt, Schwanz fällt), aber nicht mit Nisi besprochen.
- Gruppen 2 bis 7 sind nicht angefangen. Bekannte Schwächen laut Einschätzung vom 20.12.: Glühgecko fast durchsichtig, Rußmännchen ein Stachelball, Meganeura mit Flügellinien, Schneeleopard flacher Rattenkopf, T-Rex ein Klumpen (Schwanz kaum sichtbar), Schwan mit zu kurzem Hals (wirkt wie Gans), Krabbe mit Stäbchenaugen und -beinen. Am stärksten schon: Roboter, Kapuzineräffchen.
- Handy-Test (Ruckeln, Dreiecke) steht aus. Der Braunbär hat jetzt mehr Dreiecke als vorher (Latz aus Flächen), nicht gemessen.
- Die toten `NEU`-Funktionen der fertigen Tiere (Stinktier, Braunbär, Kojote, Capybara, Schneeleopard) sind gelöscht. Die `NEU`-Hilfen `_tief/_nase/_fuss` brauchen die übrigen 13 noch.

**Technik der Vierbeiner (generischer Zweig `else if(ty==='mam')` in `makePet`):**
- Die fünf Vierbeiner laufen jetzt über den normalen Vierbeiner-Zweig, ihre `PETS`-Einträge haben kein `neu:1` mehr (z. B. `f:'ears:round tail:skunk'`). Sonderfälle im Körper-/Beine-Block über `cap` (Capybara), `sk` (Stinktier), `br` (Braunbär), Kopfmaße `hy`/`hz`/`HR` pro Tier.
- Schlafen: Die Namen stehen in `LIEGER` (Kopf wird abgelegt). Große verschmolzene `netz`-Körper, die die Kopfmitte enthalten, brauchen `userData.fest=1`, sonst knickt `schlafKopf` sie.
- Wangen: `pausbacke` (rund), `buesche` (spitzes Backenfell wie beim Fuchs). Beim Braunbär eine eigene weiche Variante (Sinus-Hülle `sin(PI*u)^1.3`), `buesche` gab von der Seite Falten.
- Kinn-Spitze (Polartefakt der Schnauzenstreckung) vermeiden: Streckung nach unten ausblenden, `(1-sm(-50,-88,el))` bei Stinktier und Braunbär. Nisi will das so.
- Braunbär: Körper ist ein einfaches Ellipsoid (kein Buckel, Nisi findet ihn "furchtbar"), Beine eng unter dem Körper (x ±0.42/0.44, z 0.34/-0.78, Breite 1.16), Pfoten in Beinfarbe (keine dunklen "Hufe"). Heller Brustlatz = 5 Fellzipfel als Flächen, die der Körperwölbung folgen (`bz(x,y)`, Versatz entlang der Normale), mittleres Stück am höchsten, nicht beim Schlafen (`!SCHLAF`). Starre Kegel/Tropfen gingen nicht: die Brust wölbt nach vorn, das mittlere Stück verschwand im Körper und der Latz hatte vorn ein Loch.
- Stinktier: Schwanz und Schlaf-Vorderbeine bleiben in der ersten Version (Nisi fand die "fließende" Variante schlechter, `S_.fliess` ist wieder raus).
- Kojote hängt im Fuchs-Zweig (`buesche`, `tail:coyote`), Schneeleopard hat 14 dunkle Rosetten (`spot`) und `tail:leo`, Capybara siehe oben (Schnauze und Nase über `stueck`, keine Frucht mehr).
- Three.js-Drehung: Euler `XYZ` wirkt als Rx·Ry·Rz, also erst Rz, dann Ry, dann Rx. Beim Neigen eines nach unten gedrehten Teils (`rz=π-s`) zeigt die Spitze mit `rx>0` nach hinten.

**Wünsche von Nisi an die Tiere (20.12.):** Kein Buckel beim Bär. Keine Hufe, Beine nicht zu detailliert. Backenfell und rosa Bäckchen wie auf ihrer Vorlage (Fuchs als Muster). Helle Brust ("Halskrause") muss vorn geschlossen sein. Kein Zacken am Kinn. Schlafpose: Kopf absenken wie bei den alten Tieren, Vorderbeine nicht wie angeklebt.

**Testen:** `python3 tools/ek.py tier "Name"` (vier Winkel), `schlaf`, `liegt "Name"`, `pruefen` (muss `'fehler': []` melden).

## Schlafposen überarbeitet (14.12., nachmittags, auf ihren Wunsch, hochgeladen)
- Vierbeiner und Nixe legen den Kopf ab (`schlafKopf`, `KOPFAB`; Kopf starr, Mähne folgt dem Hals). `userData`: `hals` (+`ab`, wird durch gebogenen Hals ersetzt), `maehne`, `fest` (nie mitbewegen), `glas`.
- Schwänze fallen locker (`schwanzTeil`, `schwanzAb`). Wimpern liegen am geschlossenen Auge an (`SCHLAF.wimpern`).
- Stehende Flügel liegen beim Schlafen an (`falt`, Drachen über `C.schlaf`).
- Dino-/Echsen-Vorderbeine (`vorn`) kommen aus einem Stück aus dem Körper: keine Schulterkugeln, nicht dünn-dick-dünn.
- Kamel: Körper und Höcker sind eine Form (ihre Wahl: Variante B).
- Liegende Füße: statt Kugeln `fussGeo` (Pfote mit Zehen, Huftiere mit Huf). Abgenommen.
- Der Wunsch "Streicheln, Füttern, Spielen" ist gebaut, siehe nächster Abschnitt.

## Steffis Änderungen (15.12., nachmittags, 18 neue Tiere, Gehege-Limit, Fusion, hochgeladen)
- Gehege-Limit: 5 weitere Ausbaustufen (`PENCOST`/`PEN_CAP`, jetzt bis 168 Plätze), `Base` legt 170 Plätze an. Menü folgt `PEN_MAX` automatisch.
- Fusion (Mutation): Tiere behalten ihre normale Farbe (`mu` ist in `makePet` null), stattdessen Glitzer um sich: Gold goldgelb, Diamant blau, Mond lila. Tiere, die schon glitzern (`p.u` oder Rarität ≥4), und Regenbogen/Glitzer bekommen bunten Glitzer.
- 18 neue Tiere (je Biom ein gewöhnliches `r:0`, ein geheimes `r:5`), von Hand gebaut in `NEU` (vor `makePet`, Einträge in `PETS` mit `neu:1`): Stinktier/Braunbär (Wald), Krabbe/Schwan (See, Schwan in `WATERN`), Kojote/Pfauenspinne (Wüste), Kapuzineräffchen/Capybara (Dschungel), Hermelin/Schneeleopard (Schnee), Glühgecko/Rußmännchen (Vulkan), Kugelfisch/Rochen (Tiefsee), Meganeura/T-Rex (Urzeit), Galaxie-Schmetterling/Roboter (Kosmos). Größen über `BIG`/`MID`/`TINY`.
- Bauweise: Surface Nets (`netz`) mit Farbfeldern. Aufpassen: In `feld` nie `wert*(bedingung?1:-1)` schreiben (kippt das Vorzeichen), sondern `bedingung?wert:-1`. Schlaf: Beine über `bein()`/`SCHLAF.beine`, `NEU._tief` setzt das Tier tiefer.
- Noch nicht abgenommen: Rußmännchen (eher knubbelig als haarig), Meganeura-Flügel sehr zart. Am Handy testen.

## Idee für später: Tierwünsche (15.12., Nisi gefällt sie, noch nicht gebaut)
- Warum: Die vielen Spielsachen machen kurz Spaß, aber nichts trägt das Spiel länger, und Geld ist kein Ziel mehr, wenn man alles kaufen kann.
- Jeden Tag wollen ein paar Tiere was (Pinguin will rutschen, Eule mit auf den Gipfel, Äffchen trommeln).
- Dafür gibt es Herzen, die man nicht kaufen kann. Damit wächst die Freundschaft: Kunststücke, Mützchen/Schleifchen, ein Ei, das es nur so gibt.
- Passt zum täglichen Sphinx-Rätsel. Vor dem Bauen mit Nisi und Steffi absprechen.

## Einkaufsstraße, Glücksrad und Brutkasten weg, Gehege am beigen Boden (20.12., auf Nisis Wunsch, noch nicht abgenommen)
- Raus: Kopfsteinweg, Bäume und Pflanzen der Straße, Pilzhaus (Shop), Marktwagen (Verkaufen), Zauberblüte (Fusion), Schwanennest (Brutkasten), Glücksrad samt Blütenbogen und alle Schilder. Shop, Verkaufen und Fusion gibt es nur noch über die Menüs, Glücksrad und Brutkasten gar nicht mehr (nie benutzt, ihre Entscheidung).
- Auch aus dem Code: `STR`, `STAND`, `STATIONS`, `strasseBauen`, `inStrasse`, `dekoAusDerStrasse` (sonst wäre Deko im neuen Gehegeteil bei jedem Laden im Rucksack gelandet), `INC`/`INC_*`, `incuSync`/`incuLabel`/`incuHatch`, `WHEEL`, `PRIZES`, `spinWheel`/`wheelPrize`, `radBlock`, `sFaerben`, die Brutkasten-Zeile im Shop (Tab Upgrades) und der Brutkasten-Knopf im Lager. Die Spielstand-Felder `incuLvl`, `incu`, `wheelAt` fehlen jetzt in den Standardwerten (alte Spielstände mit einem Ei im Brutkasten verlieren es). `reachB` und `giveEgg` bleiben, die Wunderlampe nutzt sie.
- Zwei Sphinx-Rätsel über Straße, Glücksrad und Brutkasten sind raus. `sphHtml` fängt einen gespeicherten Rätsel-Index ab, der nach dem Kürzen von `RAETSEL` nicht mehr existiert.
- Gehege: Die vorderen Seitenzäune stehen jetzt am Rand des beigen Vorplatz-Bodens, `WUZ.x` -26.3 und `WUZR.x` 26.3 (Platte ±26, Laufband endet in allen Stufen bei höchstens x 25.9). Links läuft der Zaun wie rechts bei z 2.5 an der Mauer entlang. Für Grenzen weiter `penZ0(x)` benutzen. Der neue Teil links (x -85 bis -26.3, z 2.5 bis 21) ist leer und frei begehbar (Kollisionsgitter geprüft).

## Rechte Gehegeseite aufgeräumt (20.12., auf Nisis Wunsch, noch nicht abgenommen)
- Komplett raus (sie baut sie neu): Schnee (`iglu`), See (`teich`), Adlerberg (`berg`), Kosmos (`kosmos`, mit Schwerelos-Kuppel), Vulkan (`lava`). Gebaut wird in der Draufsicht rechts im Gehege nur dort neu. Links und Mitte sind pixelgleich (Draufsicht alt/neu verglichen), Wald, Urzeit, Oase, Dschungel, Vogeldorf (`nest`) und Einhorn-Wiese sind unberührt. Biome hinter der Mauer (`BIOMES`, `DECOR`) und die Laufwelt sind nicht angefasst.
- Mit den Gebieten sind ihre Spielereien weg: Schlittschuhlaufen, Schneeballschlacht, Rutschhügel und Eisrinne, Angeln der Pinguine, Bootfahren, Schwimmen, Gleitschirm (Segeln) samt Adlerpost und Stempelheft, Kuppel/Schweben, Vulkan-Baden. Auch die zugehörigen Haken in `moveChar`, `animChar`, `findAct`, `doAction`, `update`, `petsUpdate`, Rundflug-Route (`rundStart`) und die Spielstand-Felder (`post`) sind raus. Das Schneeland-Sphinx-Rätsel (Pinguine) ist raus.
- **Update 20.12.:** See und Berg sind als Bergsee neu gebaut, siehe "Bergsee neu" unten. Die Geister `teich` und `berg` bleiben trotzdem in `L.zones`.
- **Wichtig fürs Neubauen: Die Zonen stehen noch als Geister in `L.zones`** (`weg:1`, gesetzt am Ende von `stLayout`). Sie werden in `stBuild` nicht gebaut, würfeln aber ihre alten Zufallszahlen weiter (`SRSKIP`: teich 1425, lava 400, berg 6, kosmos 28), und sechs Hindernisse der alten Zonen stehen als `GEISTSOL` in `GEIST` (beeinflusst `treeFree`). Nur dadurch bleibt die gewürfelte Wiesendeko überall identisch (per Trace geprüft: gleiche Zufallsfolge, gleiche Reihenfolge in `PSOL`). Dafür bleiben als Umriss-Zahlen stehen: `AB`, `SCH`, `BERG_DX`, `KBEULE`, `SEEBUCHT`, `SEEFORM`/`SEEFORM_ALT`, `schRb`/`imSchnee`, `imBerg`, `imSee`, `inBeule`. Nicht löschen, solange die Wiese dort gleich bleiben soll.
- Wenn ein neues Gebiet entsteht: bei dessen id das `weg` und den `SRSKIP`-Eintrag entfernen, den Builder `ZB.<id>` wieder anlegen. Er würfelt dann seine eigenen `sr()`-Zahlen, dadurch verschiebt sich die Wiesendeko danach (auch links!). Das vorher mit Nisi absprechen, im Zweifel die neue Zone mit eigener Würfelfolge (eigener Seed) bauen, die die globale Folge nicht verändert, und bei den Geistern die Verbrauchszahl lassen.
- Tiere dieser Gebiete (Schnee, See, Berg-Vögel, Kosmos, Vulkan) haben keine Heimat-Zone mehr (`stOf` liefert nichts, `actPlan` und `heimbringen` überspringen sie) und laufen frei im Gehege. Das ist Absicht. Wassertiere und Berg-Vögel (`WATERN`, `BERGV`) laufen an Land wie alle anderen. Die Wasserlogik der Tiere (`SEE`, `seeIn`, `wasserPet`, `uferPlatz`, Kuscheln mit `nass`) bleibt ruhend im Code, springt nur an, wenn es wieder eine Zone `teich` mit `SEE.d` gibt. Neue Gebiete bekommen ihre Tiere wieder über `stOf`.
- Draufsicht und Kollisionskarte: alle Zellen außer denen der alten fünf Gebiete sind gleich (x ≤ 22: 0 Unterschiede), keine Zelle ist neu fest geworden. Alle 99 Tierarten laufen im Test 3000 Bilder bei Tag und Nacht ohne Fehler und ohne NaN, `ek.py pruefen` ist sauber.
- Beim Ausbau sind nur noch Menü-Texte und Biom-Daten übrig, die nach Gebiets-Namen heißen (z. B. `BIOMES` mit Schnee/Vulkan/Kosmos für die Laufwelt, Eier und Wächter). Die sind unverändert.

## Bergsee neu: See + Berg als ein Gebiet (20.12., auf Nisis Wunsch, hochgeladen, Rohbau, im Spiel noch nicht abgenommen)
**Für den nächsten Claude (Sonnet macht die Details):** Erst diesen Abschnitt ganz lesen. Von Grund auf neu gebaut, nichts vom alten See/Adlerberg übernommen. Lage, Form und Felsoptik hat Nisi auf Bildern abgenommen. Ihre Vorlage: See mit Sandufer, Seerosen und Schilf, Holzsteg, Trauerweide, dahinter ein Felsberg mit zwei Wasserfallstufen, Leitern, Hängebrücken, Nestern auf Felsterrassen mit Gras, Tannen am Fuß. Weg brauchen wir nicht.

### Regeln (von Nisi, gelten für alles im Gehege)
- **NIE über den Zaun bauen.** Zäune rechts bei `x=PEN_HW` (122), oben an der Mauer bei `z=WUZR.z` (2.5). Der Berg wird im Distanzfeld fest `BS.ZR` (1.3) vor beiden Zäunen abgeschnitten (`Math.max(d,BS.ZR-u,BS.ZR-v)` in `bergGrob`/`bergUVF`). Neues am Berg oder Ufer immer gegen die Zäune prüfen (siehe Tests unten). Beim ersten Versuch ragte der gedrehte Berg oben drüber, sie war zu Recht sauer.
- Nicht "viereckig": Felsen als runde, unregelmäßige Säulen (`felsSaeule`), keine Kästen, die man von oben als Quadrate sieht.
- Bäume und Felsen weiter mit den weichen Bausteinen. Alles hängt zusammen, nichts schwebt.

### Aufbau
- Draufsicht-Orientierung (wie im Spiel bei Standardkamera, die steht auf +z und schaut zur Mauer): rechts = +x, oben = Mauer (kleines z), unten = Richtung Einhorn-Wiese (großes z).
- Zwei Zonen in **`L.neu`** (neues Feld in `stLayout`, NICHT in `L.zones`): `teich` (Wasser, Heimat der Wassertiere, setzt `SEE.d`) und `berg` (Fels, Heimat der Berg-Vögel `BERGV`). Gebaut in `stBuild` über `zoneBau(Zn)` (der alte Schleifenkörper als Funktion) mit eigenem Seed (`SEEDNEU`, `_sd` wird danach zurückgesetzt). Ihre `PSOL`-Einträge bekommen `neu:1`, das ignoriert `treeFree`. Die Geister `teich`/`berg` in `L.zones` (mit `weg`, `SRSKIP`, `GEISTSOL`) bleiben unverändert stehen, nicht anfassen.
- Wiese: `imBS(x,z)` = im Bergsee-Bereich. Dort wird die Wiesendeko in beiden Würfel-Schleifen (Haine `grove` und verstreute Deko) nur noch gewürfelt, nicht gepflanzt (`ziel0`/`neuW`). Bäume, die vorher sichtbar waren, zählen dafür als `GEIST` weiter für `treeFree`. Geprüft: Würfelstand nach der Wiese gleich, Draufsicht links und in der Mitte pixelgleich, nur der Bergsee-Bereich (x 47 bis 121, z 3.8 bis 57) ist anders.
- **Muster für die restlichen Gebiete (Schnee, Kosmos, Vulkan):** genauso in `L.neu` mit eigenem Seed, eigenes `imXY` für die Deko, Geister in `L.zones` stehen lassen.
- Namen/Daten: `ZNAME.berg='Bergsee'` (nur der Berg bekommt ein Schild, Zonen ohne `ZNAME` bekommen keins), `ZTOP` teich 1 / berg 15.6, `ZMETA.teich={bio:[1,6]}` (See und Tiefsee).

### See (`ZB.teich`)
- Maße in `BS` (x 82, z 28, Halbachsen a 32 / b 22), Uferform `bsF(t)`, Uferpunkt `bsRand(t,d)` (d = Abstand nach außen, negativ = ins Wasser), ungefährer Uferabstand `bsAb(x,z)` (unter 0 = im See). Sandrand reicht bis d 3.6.
- Echte Seemulde, bis 1.75 tief (`bsMulde`, Ringe `BSMU`/`BSMI`). Damit man hineinsieht, spart der Wiesenboden sie per **Stencil** aus: `BODENMAT` (Gehegeboden und großer Außenboden, Stencil ≠ 1) und die Maske `bsLoch` (renderOrder -10, schreibt Stencil 1, wird über `st.anim` art `bergsee` in `stSpiel` angelegt). Wer neue Böden über den See legt: daran denken.
- Wasserfläche über `st.wasser` (y 0.18, `ruhe:0.65`, sonst zu unruhig auf der großen Fläche). Sandufer `zwall`.
- `SEE.d` hat jetzt `form:bsF` (`seeIn` benutzt `d.form`), die "Insel" ist der Berg: Kreis um die Ecke (`ix=PEN_HW`, `iz=WUZR.z`, `ir=25`).
- Steg `bsSteg` (schlicht: Bretter, Längsbalken, Pfosten) am unteren Ufer bei `bsRand(BS.steg)`, Landseite +z. Trauerweide `zweide` rechts daneben. Beides noch Rohbau.

### Berg (`ZB.berg`) – Werte seit 20.12. siehe "Berg A" ganz unten (`BVAR.A`, Gipfelspitze `BGSP` ist leer)
- Gruppe sitzt in der Zaun-Ecke. Koordinaten **u = Abstand vom rechten Zaun, v = Abstand vom oberen Zaun**, `bsWelt(u,y,v)` rechnet in Welt um. Im Netz ist x = -u, z = v.
- Distanzfeld: `bergGrob` (Grobform: Sockel `bgSockel` als Viertelscheibe um die Ecke, Säulen `BGS` mit `felsSaeule`, Gipfelspitze `BGSP`, Absatz zwischen den Wasserfällen, Kerbe oben, Bucht vorne, Zaun-Schnitt) und `bergUVF` (dazu Gesteinsblöcke mit Fugen aus `bgZelle`). `bergGe` baut das Netz einmal (Surface Nets, Raster 0.3, ca. 60.000 Dreiecke, ca. 0.7 s beim Laden im Test) und färbt: Grau je Block, oben heller, Fugen und Nischen dunkel, Gras als Flecken auf flachen Stellen, Sand auf der Terrasse unten rechts, etwas Moos. Wenn es am Handy hakt: Raster gröber (0.36).
- Säulen (u, v, Oberkante ca., die genaue Höhe mit `bergOben(u,v,ab)` holen, Rauschen verschiebt sie etwas): Gipfel (7.5, 7.5) 12.6 mit Spitze bis 16.8 · Säule am oberen Zaun (17.8, 4.8) 9.3 · Säule am rechten Zaun (4.8, 17.6) 9.8 · mittlere Säule (11.2, 16.2) 10.8 · Terrasse unten rechts mit Sand (6.4, 22.6) 5.4 · Terrasse oben links (22.8, 5.6) 5.0. Die Gipfel und Terrassen sind als Plätze für Nester, Leitern und Brücken gedacht.
- Wasserfall: läuft vom Gipfel Richtung Seemitte (`GP` Start, `GD` Richtung, `bgLang(u,v)` = Strecke s / seitlich w entlang des Falls). Kerbe bei s 6 (y ca. 10.3), Absatz bei s 6 bis 11.5 (y 5), Bucht ab s 11.4, dort fällt er in den See. `bsFallWeg` tastet die Felsoberfläche ab (wie `felsWasser` beim Quellfelsen), `bsFall` baut das Band mit dem Fall-Shader und Schaum unten an jeder Stufe. Wer Säulen verschiebt: der Weg passt sich an, die Säulen müssen aber seitlich Platz lassen (Linie s/w, |w| < 2).

### Nebenbei repariert
- `wasserMat` gibt jetzt immer `uRuhe` mit (Standard 0). Vorher erbten Wasser ohne `uRuhe` den Wert vom zuvor gezeichneten Wasser (gleiches Shader-Programm). Der ruhige See hätte sonst den Einhorn-Fluss und die Brunnen verändert, und deren Glitzern hing vorher von der Zeichenreihenfolge ab.

### Tiere (geprüft)
- `stOf` gibt wieder ein Zuhause: 27 Arten im See (alle See- und Tiefsee-Tiere plus Robbe, Lavakröte, Astro-Axolotl, Saturnschildkröte, Sternenwal), sie schwimmen eingetaucht (`wasserPet` läuft wieder). 6 Berg-Vögel (Eule, Greif, Geier, Schneeeule, Phönix, Flugsaurier) fliegen um den Berg. Ohne Zuhause sind nur noch Schnee, Vulkan und Kosmos (26 Arten).
- Lauftest: alle 99 Arten 3000 Bilder bei Tag und Nacht, keine Fehler, kein NaN. `ek.py pruefen` sauber.

### Offen (Reihenfolge mit Nisi absprechen, nichts auf Verdacht bauen)
- **Nester** auf Gipfel/Säulen/Terrassen für die Berg-Vögel: Spots mit `act:'nest'`, `vogel:1`, `lift` (Muster: `ZB.nest`/Vogeldorf). `ZB.berg` hat noch keine Spots.
- **Landeplatz der Berg-Vögel:** `flugStart` landet bei `st.id==='berg'` "vor dem Berg" (`st.z+12.5..17`). Das liegt jetzt im See, anpassen (z. B. Terrassen oder Nester).
- **Leitern, Hängebrücken, Klettern:** Nisi will den Berg **ganz begehbar** wie Dschungel und Vogeldorf (`st.klettern` mit `t:'s'` Strecken, `leiter`/`treppe`, `t:'k'` runde Böden, `t:'b'` Brücken; `KL`/`klAuf`; Muster in `ZB.jungle` und `ZB.nest`). Der Berg ist für Figur und Tiere fest (über `festGruppe`, alles über 0.6), Kletterflächen müssen das überstimmen.
- **Schwimmen und Boot fahren** sollen wiederkommen (Nisis Wahl), neu bauen. Die anderen alten Spielereien (Schlittschuh, Gleitschirm, Adlerpost, Kuppel usw.) nicht. Spritzer und Wellen (`tropfen`/`welle`) tun noch nichts: `SEE.tr`/`SEE.rg` sind leer und brauchen Teilchen und ein Update.
- Deko: Tannen und Büsche am Bergfuß und in den Ecken, Seerosen (`zseerose`), Schilf (`zhalm`), Steine am Ufer (`zfels`), Grasbüschel auf den Terrassen, schönerer Steg (Pfosten oben, Leiter ins Wasser wie in ihrer Vorlage).
- Prüfen: liegen Gehege-Eier im See? `pickSee` sucht etwas schief (alter Bereich `-2.3b..1.2b`). Rundflug (`rundStart`) kennt den Bergsee noch nicht. Handy: Ladezeit des Bergs, Stencil-Loch.

### Tests (Skripte liegen nicht im Repo, so nachbauen, Seite laden wie in `tools/ek.py`)
- Draufsicht: OrthographicCamera von oben (`up=(0,0,-1)`, dann ist rechts +x und oben die Mauer), `scene.fog` aus, Himmelskugel (Bounding-Radius > 400) ausblenden.
- Wiese: Spielschleife anhalten (Init-Skript `window.requestAnimationFrame=()=>0`), Sonde `window.__SDEND=_sd` vor `DYN.set('gebiete',...)` einsetzen, alten Stand (`git show HEAD:index.html`) und neuen laden. Würfelstand, `PSOL` (ohne `neu`) und Draufsicht ohne Tiere vergleichen. Links von x 40 muss alles gleich sein.
- Zaun: alle Netze durchgehen (auch die großen zusammengeführten), Punkte über y 0.05 im Streifen x > 121.4 bzw. z < 3.1 sammeln, mit dem alten Stand vergleichen. Neu dazu = Verstoß. Gegenprobe mit `BS.ZR` negativ schlägt an.
- Tiere: alle Arten in `pBase.slots` setzen (`s.c={k:'pet',p:{b,s,r,size:1,kg:0,mut:null}}`, `slotSync`), `EK.update(1/30)` ein paar tausend Mal, Tag und Nacht.
- Top-Level-Konstanten (`BS`, `bergGe` ...) sind aus `page.evaluate` nicht sichtbar: im Test vor `window.EK={` eine Sonde wie `window.__BS=()=>({...})` einsetzen, nicht in die Datei.

## Berg A mit Wiesengipfeln, Wasserfall-Gischt (20.12., auf Nisis Wunsch, hochgeladen, am Handy noch testen)
- Nisi hat aus den Beispielbögen **Variante A (Bergkamm)** gewählt: alle Gipfel hängen über Grate zusammen (`BVAR.A`: Säulen `S`, Grate `G` mit `felsGrat`, `cy` = Höhe der Quellhöhle). B und C sind raus. Die Spitzen auf den Gipfeln (`BGSP`, "Kackhaufen", ihr Wort) sind **weg und kommen nicht wieder**. Stattdessen sind die Gipfel gerundete Wiesenkuppen (Säulen mit großer Rundung `rund` und `oben schmaler`). Berg bleibt weich und gerundet, Fels aus Blöcken (`bgZelle`).
- Wiese oben: `bergGe` färbt alle flacheren Stellen über y 4.2 und den Rand (ny ab 0.55) grün. `bergDeko` (steht vor `ZB.teich`, nach den Bau-Helfern) setzt im Wald-Stil Büsche (`zlaub`), Bäumchen (`zlaub` auf Stamm, nur auf Gipfeln), Blümchen (`zgrueppchen`), Grasbüschel (`zbueschel`), drei Strohnester (`dNest`, nur Optik, `act:'nest'` fehlt noch), Tannen und Steine auf den unteren Absätzen. Der Streifen um den Wasserlauf bleibt frei (`wasserNah`). Würfel mit eigenem Seed 9300 (`_sd` gesichert), Wiesenwürfel und `PSOL` unverändert.
- Wasserfall (Form unverändert) mit Dunst, Spritzern und Wellenringen wie am Einhorn-Wasserfall: `bsGischt` baut Sprites, Punkte und Ringe am Fuß jeder Fallstufe (aus `bsFallWeg`), `bsFx(dt)` läuft in `stFx` nach `riverFx`. Runde Steine mit Moos im Becken (am Ende von `bergDeko`). Nicht gebaut: Grotte mit Felsbogen und Regenbogenfarben (die gehören nur zur Einhorn-Wiese).
- Deko am See wie gewählt (Seeds 9100/9200/9400/9500, `bsWeide`, `bsInsel`, `bsSeeDeko`, `bsBaeume`, `bsBoot`): feine Weide am Steg und eine neben dem Berg (90.6/6.7), Sandinsel I1 mit einer Palme, Kuschelnest, Stein und Holz, üppige Seerosen und Schilf **ohne Steine und ohne Steg-Leiter** (ihr Wunsch), Segelfloß (nur Deko), Waldbäume am Ostufer (Positionen so gewählt, dass nichts über den Zaun ragt, bei Änderungen mit dem Zaun-Test prüfen).
- **Verworfen (nicht wieder einbauen):** das kantige Zielbild-Design (flach schattierter Berg, Graskappen mit Überhang, Holzzäune, Treppe mit Laterne, gestufte Tannen, Sandbank mit Steinen, Hügel/Fernberge/Wolken als Hintergrund). Nisi: "gefällt uns überhaupt nicht". Ebenso der Versuch mit flach schattiertem Berg A und Nadelgipfeln. Ihre Wünsche zum Berg: Gipfel fließend, nicht "dick zu plötzlich dünn", nicht aufgesetzt; Wiese statt Haufen oben, im Stil von Wald und Dschungel.
- Geprüft (alter Stand gegen neuen): Würfelstand und `PSOL` gleich, nichts über den Zäunen (0 Punkte), alle 99 Arten 3000 Bilder Tag und Nacht ohne Fehler, `ek.py pruefen` sauber, Berg hat etwa so viele Dreiecke wie vorher.
- Noch offen: Handy-Test. Nester brauchen Spots (`act:'nest'`, `vogel:1`, `lift`) und `flugStart` landet der Berg-Vögel noch "vor dem Berg" (liegt im See). Berg ist solide (kein Klettern). Insel und Floß nur Optik (keine Liegeplätze, kein Fahren), Schwimmen fehlt.

## Fehlerliste vom 20.12. (abends, auf Nisis Wunsch, noch nicht abgenommen)
- **Tempo:** Im Gehege und auf dem Vorplatz (z > 0) läuft die Figur fest mit `PEN_MS` (7,5), unabhängig vom Speed-Wert. In den Biomen gilt weiter `moveSpeed`. `Pl.ms(true)` liefert immer das Biom-Tempo (für die HUD-Anzeige).
- **Vogelbaum:** Das Antrittsbrett vor der Wurzeltreppe ist weg (`VD.EIN` jetzt kurz vor der ersten Stufe). Oben gibt es ein Seil-Geländer am Treppenende bis zum Nestkranz (Block in `vTreppe`, Maße in Steg-Koordinaten).
- **Verkaufen (Pets, Tab Gehege):** Doppelte Arten (gleiche `pkey`, Mutation egal) stehen oben alphabetisch mit "×N", darunter "Alle anderen" wie bisher.
- **Gehege-Ausbau neu:** 28 Stufen (`PEN_CAP` 8 bis 168, `PENCOST` 150 bis 1,2e13 (12 T), Preis steigt ca. x3 am Anfang, ab Stufe 19 konstant x2,6, vorher x8; letzte Stufe auf Nisis Wunsch teurer gemacht). Ab Stufe 19 (104 Plätze) passt jede Art einmal hinein. Spielstand-Version `penV` 3: alte Stände (`penV` 2, Tabelle `PEN_CAP_V2`) bekommen die kleinste neue Stufe mit mindestens so vielen Plätzen. Die Preise sind über ein grobes Einkommensmodell geschätzt, bitte beim Spielen prüfen und in `PENCOST` nachziehen.
- **Feste Tiergrößen:** `visScale(p)` (Tabelle `VIS_STD`, sonst Klasse BIG 1,4 / MID 1,15 / TINY 0,7 / Standard 0,92, Einhörner 1,3) bestimmt allein, wie groß ein Tier gebaut wird. `p.size` und `p.kg` (Zufallsgewicht, Fusion) ändern nur Text und Einkommen, nie das Aussehen. `petSize` bleibt die grobe Klasse für Plätze/Spots (`max`, `klein`). Neue Tiere brauchen einen Eintrag in `VIS_STD`, sonst gilt die Klassengröße.
- **Offen:** "Unsichtbare Wand" vor den Biomen konnte nicht nachgestellt werden (Kollisionsgitter und Laufen im Test sauber; nachts sperrt `isNight` bewusst bei z < 0).

## Archiv (`docs/ARCHIV.md`): was dort steht
Wortlaut unverändert, nichts gelöscht. Alle Abschnitte mit `grep -n "^## " docs/ARCHIV.md`.
- Übergabe-Stand vom 14.12. und alle "Steffis Änderungen" vom 14. und 15.12. (nach Uhrzeit).
- Spielfigur: Zaumzeug, Reiten, Schultern, Haare im Mähnen-Stil, Sattel, Größen, Trails, Elfen und Brunnenwasser.
- Tier-Interaktionen: Schmusen, Füttern, Zuspielen, Spielen untereinander, Baden, Marshmallows, Tier-Menü.
- Gebiete (Bauweise und Details): Einhorn-Wiese, Waldlichtung, Dschungel, Oase, Vogeldorf, Urzeit, Wasser-Bausteine, Weg und Brunnenplatz, Laufband, Märchenbogen, Melodien, Nachtlänge.
- Entfernte Dinge als Vorlage, falls sie wiederkommen sollen (ÜBERHOLT): Adlerberg alt, Adlerpost, Gleitschirm, Schwimmen für die Figur, Schneeland komplett, Fata Morgana. Dazu der Laternen-Bugfix.
- Alte Wunschliste, "Offen" und "Abgehakt" vom 14.12.
