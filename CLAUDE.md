# DreamVale

Browser-Spiel (three.js r160), komplett in `index.html`. Zwei Freundinnen bauen daran, jede mit ihrem eigenen Claude.
Schwerpunkt in diesem Repo waren bisher die **Tiere**. Sprache: Deutsch, locker, kurz, ehrlich.

**Name (20.12.):** Das Spiel heißt jetzt **DreamVale** (vorher "Eierklau 3D"). Geändert nur, was man sieht: Tab-Titel und Startseite (`index.html`), App-Name (`manifest.json`), README, Kopf von `tools/ek.py`. **Bewusst unverändert:** das Repo heißt weiter `Eierklau` (und damit der Live-Link unten), und der Spielstand-Schlüssel bleibt `eierklau3d_v1` (`KEY`). Den Schlüssel nie umbenennen, sonst sind alle Spielstände weg (auch Steffis alter Stand). Die internen Kürzel `ek_...`, `EK` und `ek.py` bleiben ebenfalls. Auf der Startseite steht `Dream<span>Vale</span>` (Vale in Orange), das "3D" ist bewusst weg. Wenn du "Eierklau" im Code, im Repo-Namen oder im Live-Link siehst, ist das gewollt und kein vergessener Rest. Das Eierklauen selbst bleibt das Spielprinzip (`sfx` `klau`, Texte auf der Startseite). Falls das Repo doch mal umbenannt wird: Der Pages-Link ändert sich und der alte wird nicht weitergeleitet, Steffi braucht `git remote set-url`, der Live-Link unten muss angepasst werden, und die Homescreen-Icons am Handy müssen neu hinzugefügt werden (vorher den Spielstand sichern).

## Das Wichtigste (zuerst lesen)
1. **Nichts überschreiben.** Erst `git pull`, nur auf dem aktuellen `main` bauen. Nie eine alte oder fremde `index.html` drüberkopieren, sondern nur die einzelnen Neuerungen übertragen.
2. **Ohne ihr OK nichts committen oder pushen.** Nie `push --force`.
3. **Steffi baut direkt in diesem Repo mit**, mit ihrem eigenen Claude. `git pull` vor jeder Arbeit und direkt vor jedem Push. Bei Konflikten beide Änderungen behalten, im Zweifel fragen. Was die andere gebaut hat, nur nach Absprache ändern.
   - "Ihr OK" heißt: das OK der Person, mit der du gerade chattest. In den Notizen unten ist mit "sie" die Besitzerin des Repos gemeint, nicht Steffi.
4. **Sparsam arbeiten** (Pro-Limit): `index.html` nie ganz lesen (rund 500.000 Zeichen), mit grep suchen, gezielt Ausschnitte lesen.

## Stand 14.12.2026, vormittags (Übergabe)
- **Alle 86 Tiere sind neu gebaut** und gepusht. Die Maus ist jetzt ein Vierbeiner mit kurzen Beinchen (eigener Zweig `sp.n==='Maus'`).
- Neu und abgenommen: Blumen laufen am hinteren Zaun durch; Brunnenwasser und Elfen aus Steffis Spiel (`stFountain`, `stFairies`, `fairyFx`), Elfen kleiner und niedlicher.
- Erledigt: Die Robbe rutscht an Land am Boden statt zu schweben (`userData.rutsch`; `glide` bleibt für Tempo und Wasser).
- Die neuen Tiere sind abgenommen (16-35k Dreiecke, beim Handy-Test mit prüfen).
- Alle 9 Wächter sind abgenommen. Nicht ohne Wunsch anfassen.
- Das Spiel ist bewusst Single Player: `BOTDEF` ist leer, es gibt keine Computer-Nachbarn.
- Ihr Gehege: Haus und Schild "Dein Gehege" sind raus (`ohneHaus` in `Base`), der Zaun läuft hinten durch. Kein "Du" mehr über der Figur.
- Außerdem neu: Schlafpose (`einkuscheln`, `SCHLAF`), Welt ist fest (`festBei`; mit `WEICH` gebaut = durchlaufbar), Wegfindung der Tiere, Trampolin begehbar.
- Schlafen bei neuen Tieren: Augen (`eyeM` auf `PG.s`) schließen automatisch; Beine bei `SCHLAF` in `SCHLAF.beine` eintragen statt bauen.
- Handy-Test 14.12.: nichts ruckelt. Rückmeldung steht noch aus: bleibt jemand hängen, kommt das Einhorn über den Fluss?
- Noch nicht entschieden: Augen sehen von der Seite dick aus (sie bespricht das mit Steffi). Nixe Variante B ist vorläufig.

## Steffis Änderungen (14.12., mittags)
- Spielfigur: Arme mit runder Schulter fest am Körper. Haare komplett neu als eine Form aus einem Guss (`hairForm`/`hairMesh`, Surface Nets wie `netz`), flache Ponysträhnen (`hBand`/`hZugB`), Farbverlauf + Glanzring (`hairShade`). 15 Frisuren, neu: Halb hoch, Pixie, Pferdeschwanz, Seitenzopf, Puffs.
- Trails: funkelnde Glitzersternchen statt Würfel (`trailGeo`).
- Elfen: dezente leuchtende Glitzerpunkte (`fDot`, `fGlint`).
- Avatar-Größe Klein/Mittel/Groß/Riesig (`GRO`, `avatar` skaliert `avatar0`, Skin-Menü "Größe").
- Sattel neu, 4 Stile im Shop unter Reittier (`SATTEL`, `sattel()`, `S.sattel`): Schale am Rücken statt Klumpen, Decke mit Rand, Zaumzeug + Zügel (`ZAUM`). Reiterin sitzt weiter vorne (0.9 statt 1.4).
- Reiten: Reiterin sitzt im Sattel (-0.22), Beine gespreizt und beim Reiten verlängert (`legLang`), Füße in den Steigbügeln.
- Wächter laufen schneller heim (`spd*1.15` im Zustand home).
- Geräusche unabhängig von der Musik (`sfx`: klau, schlupf, huf). `tick` spielt Musik nur bei `mOn`.
- Spielfigur blinzelt (`head.userData.eyes`), wippt und winkt im Stehen (`c.idle` in `animChar`).
- Tiere benennen (`p.name`, `petN(p)`, Knopf "✏️ Name" im Gehege) und ein Begleiter-Tier (`p.folgt`, nur eins, `folge()` in `petsUpdate`): läuft schräg hinter ihr her, springt nach, wenn es zu weit weg ist, verdient weiter Geld.

## Zaumzeug umgebaut (14.12., mittags, auf ihren Wunsch, abgenommen)
- Nasenriemen sitzt schräg und eng um die Schnauze (`ZAUM.nase`). Oben nicht weiter zurücksetzen, sonst verschwindet er im Kopf.
- Zügel fast waagrecht, unter der Mähne durch, dahinter in die Hände (`sd.userData.zuegel`, `haende`), passt sich Figur und Größe an. Beim Eiertragen enden sie in der Mähne.
- Der Riemen hoch zu den Ohren ist weg.

## Steffis Änderungen (14.12., nachmittags)
- (Überholt, siehe "Haare im Stil der Mähne") Haare neu (Hybrid, `hairOn`/`HSTIL`): glatte Kappe mit 1024er Canvas-Textur (Pony, Strähnen, gezacktes Glanzlicht), nur Zöpfe, Dutts, lange Hinterhaare als 3D (`hLocke`, `hVorhang`, `hKnoten`). `hairForm` ist raus.
- Großer See (`ZB.teich`, `stSee`, `seeFx`, `wasserPet`): viel größer, Insel, Wasserfall, Steg, Boot. Wassertiere schwimmen eingetaucht, Delfine/Wal/Fische springen, Wal bläst, 2 wilde Delfine.
- Einhorn-Wiese größer (Skala 1.55, `hc=24`), große rosa Bäume, breiterer Fluss mit Blüten und hüpfenden Fischlein.
- Spielgeräte (`stSpiel`, `spielPose`): Brettschaukeln (Dschungel), Wippe (Waldlichtung), Ball zu zweit (Oase, Schneeland).
- Vulkan neu (`ZB.lava`, `vkBerg`, `stLava`, `lavaFx`): Berg mit Krater, fließende Lava, Becken, Funken mit Ausbrüchen.
- Waldlichtung (`WL`, `stWald`, `waldFx`): Lagerfeuer (nachts schlafen die Waldtiere drumrum), Ameisenhaufen (`act:'ameise'`), Futterhaus mit Vögelchen.
- Einhorn-Wiese: flauschige Blütenbäume (`zbluete`, `bluetenKrone`) statt Trauerweiden und Kugelbäumen.
- Hinsetzen auf Bänke und Picknickdecke (`SITZ`, `sitzplatz`, `sitzUpdate`; Decke ist neue Deko, Tiere kommen kuscheln `kuscheln`).
- Bootfahren auf dem See (`zboot`, `BOOT`, `bootFahr`, `bootFx`), Delfine begleiten. Fotomodus (📷, `foto`).
- Schwebendes repariert: Zelt, Schneestriche am Iglu, Sterne am Mond-Trampolin, Rückgrat im Urzeitgebiet, alte Schaukel.
- Dschungel um 180° gedreht (`r`/`dr` in `stBuild`, `st.r`), Vorderseite mit Schaukeln zeigt zum Weg.
- Waldlichtung größer (17x17), zwei Baumstämme am Feuer zum Hinsetzen.
- Vögel fliegen (`FLUGV`, `flugAuf`, `flugStart`, `act.ph==='flug'`): Flügel breiten sich aus, Runden im Gebiet, Landung im Nest. Pinguin, Dodo, Ente, Flamingo bleiben am Boden.
- Urzeit größer: Langhals mit Rutsche (`zlanghals`, `RUT`, `rutschOrt`, Tiere `act:'rutsch'`, Spielfigur `Pl.rut`), Dino-Babys in den Eiern (`stDino`, `dinoFx`). Glatte Deko-Röhren: `zschlauch`.
- Oase größer: 1001-Nacht-Zelt (`znachtzelt`) mit Sitzkissen statt altem Zelt.
- Gehege tiefer (`PEN_Z1` 96). See neu in Uferform (`SEEFORM`, `seeFlaeche`, `seeIn`): Buchten, Wasserfall hinten (vom Weg aus von vorne zu sehen), Steg und Boot vorne.
- Boot: Innenboden über der Wasserlinie (`ringe(0.12,0.37)`), sonst steht Wasser im Rumpf.
- Schlafposen: Kopf wird weich abgelegt (`schlafKopf`, `KOPFAB`), Huftiere mit Hals, Liegetiere (`LIEGER`), Sitztiere nicken ein (`SITZER`). Prüfen mit `ek.py schlaf` / `ek.py liegt "Name"`.
- Beim Laden starten die Tiere in ihrem Gebiet (`heimbringen`), am Boden bleiben sie meist dort (`u.heim`, `st.hw`/`st.hh`).
- Vögel fliegen öfter und weiter (`flugStart`: eigenes Gebiet, Adlerberg oder große Tour, Kurve `act.cv`).
- Langhals: Rutsche liegt auf dem Rücken auf, Podest mit Satteldecke verbindet Leiter und Rutsche.
- Bank: eigene Sitzbeine (`sitzBeine`), knicken über die Kante und baumeln. Weg, Laternen (x ±3.6), Bänke (±7.4) und Brunnenplatz breiter.
- Schneeland neu und größer (20x19, zum Tor gedreht): Rutschhügel mit Treppe und Eisrinne (`eisBerg`, `EIS`, `eisOrt`, Spielfigur und Tiere rutschen), Eisfläche, Angelloch (`stEis`/`eisFx`: Pinguine angeln und fressen den Fisch, `act:'angeln'`, Spots mit `nur:`), Nordlichter (nachts kräftig).
- Spielfigur kann die Dschungel-Schaukeln benutzen (`schaukeln`, `schaukelUpdate`).
- Oase neu (Wunsch abgestimmt): Dünen (`sandHoehe`, `zsand`), Teich in Uferform, gefiederte Palmen, blühende Kakteen, Hängematte (`zmatte`, `art:'matte'`, Spielfigur und kleine Tiere, `klein:1`).

## Steffis Änderungen (14.12., spät nachmittags, zum Ansehen hochgeladen, noch nicht abgenommen)
- Natur weich statt eckig: `zkr` (knubbelige Kronen), `zstamm`, `zpine`, `zfrond` (gebogene Blätter), `zpalm`, `zfels`/`zrock`. Neue Bäume/Felsen bitte damit bauen, nicht mit `ico`/`dod`.
- Vorderseite zum Tor: Dschungel, Schneeland, Vogelbaum, Oase, Vulkan, Adlerberg.
- Vulkanland voller: Basaltsäulen, verkohlte Bäume, Thermalquelle zum Baden, Drachenei-Nest, Rauch. Adlerberg ist ein Berg aus einem Guss (`zgipfel`).
- See größer (`br` 74), dafür Gehege tiefer (`PEN_Z1` 106).
- Ball werfen: Tier holt ihn zurück (`werfen`, `holLauf`, `holUpdate`), Knopf am Tier und beim Begleiter.
- Hängematte: erst vorne auf der Kante sitzen (Beine baumeln davor), Knopf "Hinlegen" legt die Figur längs rein (`matteUpdate`, `zmatteForm` lässt die Ränder nachgeben, Rückenteil `ruecken` ist im Liegen aus).
- Gebietsgrenzen und Wege: **Nisi kümmert sich um die Wege**, Steffis Claude baut daran nichts. (Verworfen: Abgrenzungen A/B/C, "wie im Zoo".)

## Steffis Änderungen (14.12., abends, zum Testen hochgeladen, noch nicht abgenommen)
- See vorne mit großer Bucht bis zum Adlerberg (`SEEBUCHT`, Teil von `SEEFORM`). Wiesendeko bleibt draußen (`imSee` in `stBuild`).
- Große weiche Trauerweide in der linken Gehege-Ecke (`zweide`).
- Schaukelbaum mit Korbschaukel zwischen Dschungel und Oase (`zschaukelbaum`, `zkorb`, `KORBST`, Spots `ger:'korb'`).
- Mitspielen (`GAST`, `gastHolen`): Korbschaukel und Wippe zu zweit, auf der Dschungelschaukel schaukelt der Begleiter nebenan.
- Block "Spiel & Spaß": Baden/Bürsten (Knöpfe am Tier, `pflege`), 🎈-Knopf mit Seifenblasen und Verstecken (`seifeStart`, `verstStart`), Marshmallows am Lagerfeuer (`rosten`), Tiere spielen untereinander (`TREFF`: fangen, Ball, begrüßen, Reihe).

## Steffis Änderungen (14.12., spät abends, hochgeladen; Golem-Funken abgenommen, neues Drachenfeuer zum Testen, Kuppel evtl. zu klein)
- Vordere Gebiete (Oase, Vulkan, Schneeland, Adlerberg usw.) schauen jetzt nach hinten: nur `jungle`/`nest` sind gedreht (`r=-1`).
- Oase und Vulkanland reichen bis zum vorderen Zaun (`ez` = Versatz der Grundfläche). Zelt steht seitlich mit Fackeln (`zfackel`, `st.fackeln`).
- Baden in der heißen Quelle und Schlammbad bei den Dinos (`SITZ` mit `bad`, `mitbaden`, `zschlamm`, Blasen über `st.blubb`).
- Torbogen viel größer (Blumenranke, Lücke cx±7). Vogeltränke im Vogelbaum-Gebiet (`act:'trink'`).
- Geschlüpfte Tiere schlüpfen am Ei und laufen zu ihrem Gebiet (`heimweg`), statt sofort dort zu sein.
- Wächter (Aussehen unverändert): Gorilla trommelt (zweites Armpaar `tl`/`tr`, nur dabei sichtbar), Golem spuckt Funken wie der Vulkan (`wFunken`), Drache speit weiche Glut mit Funken (`wGlut`), beides über `u.show`.
- Schwerelos-Kuppel hinten zwischen Einhorn-Wiese und Weltraumgebiet (`zkuppel`, `KUP`, `schwebStart`/`schwebUpdate`, `act:'schweb'`).
- Wege: Trampelpfad-Ideen gefallen Nisi nicht, **Wege lassen wir weg**.

## Steffis Änderungen (14.12., gegen 18:45, hochgeladen)
- Beide Gebietsreihen stehen mit dem Rücken zum Zaun, aber mit Abstand (vorne 4.5, hinten 4; Block nach den `put(...)` in `stLayout`). Einhorn-Wiese vorgerückt (`z=PEN_Z1-20`), Brücke und Regenbogen frei vom Zaun. Weg und Blumenstreifen enden relativ zur Einhorn-Wiese. See unverändert (gefällt ihr).
- Weltraum-Land komplett neu und viel größer (`ZB.kosmos`, x 37, z `PEN_Z1-31`, 20x30): Mondboden, Krater, Trampolin mit Polsterrand, Rakete mit Treppe (`zrakete`), UFO mit Rampe (`zufo`), Fernrohr-Hügel, Mondrover, Ringplanet, Kissenkrater zum Schlafen, größere Schwerelos-Kuppel (`KUP`).

- Seifenblasen und Verstecken sind ganz raus (ihr Wunsch, nicht wieder einbauen). Der Schaum beim Baden bleibt. Der 🎈-Knopf ist weg.
- Bugfix `H.sol`: der Radius-Parameter hieß `r` und verdeckte die Gebiets-Drehung `r`, dadurch standen alle Hindernisse (`PSOL`) falsch (man kam in den Adlerberg). Geprüft: alle Plätze und Geräte sind erreichbar.
- Aktions-Knopf: lange Wörter werden kleiner geschrieben und bleiben mittig (`actText`).

## Steffis Änderungen (14.12., gegen 19:00, hochgeladen)
- Oase: 1001-Nacht-Zelt und Fackeln sind raus (ihr Wunsch). Dafür eine Pyramide (`zpyramide`, Eingang mit Säulen, zwei Sitzkissen) weiter links, Sand dort breiter.

## Steffis Änderungen (14.12., gegen 19:15, hochgeladen)
- Weg: Baum an der Dschungel-Schaukel, Wiesenbaum vor dem Dschungel und der zwischen See und Urzeit (`WEGBAUM`). See: statt der kleinen Weide eine weiche große wie in der Ecke (`zweide`).
- Kuppel: Flackern behoben (Boden lag genau auf dem Mondboden). Figur bleibt beim Schweben unter dem Glas (`SCHWEB.rmax/ymax`), nur kleine Tiere schweben.

## Steffis Änderungen (14.12., gegen 19:45, hochgeladen)
- Fotomodus (📷, `foto`) ist ganz raus (ihr Wunsch, nicht wieder einbauen).
- Tiere werden nirgends mehr hingezaubert: `besuchStart`/`besuchUpdate` (Baden, Schlamm, Decke, Feuer, Wippe, Korbschaukel, Kuppel) holt sie nach und nach aus der Nähe zu Fuß, mal mehr, mal weniger. Merker am Besuch: `act.besuch` (nicht am Spot).
- Marshmallows: Stock sitzt in der Hand, Tiere setzen sich ums Feuer (`petPose(s,2)`: Beine eingeklappt, wach, Augen offen). `ROSTSOL` hält Laufende vom Stock fern.

## Steffis Änderungen (14.12., gegen 20:00, hochgeladen)
- Glücksrad ist fest (`radBlock`, Kasten um Scheibe und Sockel, beim Reiten etwas größer).
- Start: "Los geht's" geht erst auf, wenn die Welt einmal gezeichnet ist (`warm`, `bereit`), damit man nicht kurz im Leeren hängt. `dt` kann nicht mehr negativ werden. Ursache ist vermutet, am Handy noch prüfen.

## Steffis Änderungen (14.12., gegen 20:00, Nordlichter, hochgeladen)
- Nordlichter hängen jetzt über dem Schneeland (vorher zu weit zur Mitte). Design unverändert, gefällt ihr so.

## Steffis Änderungen (14.12., gegen 20:10, Ruckeln und Wald, hochgeladen)
- Tiere ruckelten beim Spielen untereinander (`TREFF`): `petSteer` würfelt die Ausweichseite nur noch bei großem Zielsprung neu, `hin` hat eine Ruhe-Schwelle (`u.steht`), und wer spielt, dreht sich nicht gleichzeitig zur Figur.
- Ameisen klein mit kurzen Beinen; Futterhaus größer und auf eigenem Pfosten, Vögel sitzen unter dem Dach.
- **Waldlichtung neu gebaut** (Variante C, mit ihr abgestimmt, noch nicht abgenommen): größer, unregelmäßig, 10 nach rechts. Tunnelhügel mit hohlem Stamm, Höhle unter feiner Trauerweide, große Eiche mit Ast (die Futterhaus-Vögelchen pendeln, mind. 3 bleiben oben), Moosnest, drei Stümpfe, Wippe und Feuer bleiben. Neue Tier-Aktion `act:'bahn'` (`bahnPose`: durch den Stamm tappeln, über die Stümpfe hüpfen). Wiesendeko wird wie beim alten Platz gewürfelt und im Wald nicht gezeichnet (`imWald`), damit nichts verrutscht.

## Steffis Änderungen (14.12., gegen 21:30, Nest-Eiche, hochgeladen)
- Waldlichtung: statt des runden Baums vorne eine zweite Eiche mit geflochtenem Nest auf einer Astgabel (`nesteiche`), hinten neben der großen Eiche ein weicher Busch (`laubbusch`). Krone und Busch kommen aus `krone` (eine Form mit Blättchen).
- Alle Flugvögel (`fw`, bis Größe 1.35, also ohne Greif) fliegen aus jedem Gebiet ins Nest und schlafen dort (Spots `vogel:1`, `flugStart(s,st,bett)`): nachts fast immer, tags ab und zu, max. 3.
- Nest-Ast geht unterm Nest durch und endet seitlich und vorne mit Blätterbüschel.
- Trauerweide: Knubbel hinten weg (Strähnen rundherum statt bei z=-11.2 abgeschnitten, hinter dem Zaun erst ab Höhe 2.6).
- Futterhaus hat eine Schale mit Körnern. Laubhaufen in der Höhle (`laubhaufen`), dort kuscheln nur Igel (`nur:'Igel'`).

## Steffis Änderungen (14.12., gegen 21:20, Deko umstellen, hochgeladen)
- Aufgestellte Deko ließ sich oft nicht mehr einpacken, weil "Hinsetzen", "Rösten" usw. den Aktions-Knopf belegten. Jetzt eigener Knopf "📦 Umstellen" (`bPack`, `umstellen`): packt ein und startet gleich das Platzieren, "Fertig" lässt es im Rucksack. "Einpacken" auf dem Aktions-Knopf ist raus.

## Steffis Änderungen (14.12., gegen 21:40, Kosmos, hochgeladen)
- Mondboden hat vorne rechts eine Ausbuchtung nach ihrer Zeichnung (`KBEULE`, `zmondboden(g,rx,rz,B)`), Wiesendeko bleibt dort weg (`inBeule`, wird nur gewürfelt).
- Mondrover steht jetzt in der Ausbuchtung (stand vor der Kuppel im Weg).
- Kuppel hat keine Wand mehr: man kommt von überall zwischen den Streben hinein (Nisis Wunsch), unterer Ring ist flach und durchlaufbar.

## Steffis Änderungen (14.12., gegen 22:00, Bäume, hochgeladen)
- Alle Bäume im Gehege **außer Dschungel** haben das Blätterlaub der Waldlichtung: `laubGe` (aus dem Wald herausgezogen), `zlaub` (Kronen gecacht, auch `ztree` nutzt es), `zlaubGross` (Vogelbaum, Schaukelbaum), Tannen mit Nadelzweigen (`tannGe`), rosa Bäume als Laubkronen mit Blüten (`bluetenKrone` ist raus). Neue Bäume bitte damit bauen.
- Der Dschungel nutzt vorerst `ztreeRund` (alter Stil), den will Steffi extra bearbeiten.

## Steffis Änderungen (14.12., gegen 23:45, Dschungel neu, hochgeladen)
- Fläche nach ihrer Zeichnung vorne ums Eck Richtung Korbschaukel erweitert. Dort großer Affenbaum mit Deck, offener Schlafhütte, 3 Affenbettchen, Leiter und Hängebrücke zum mittleren Baum, 2 Lianenschaukeln (`sw3`,`sw4`).
- Schaukeln hängen an gewachsenen Ästen, die durch beide Seile laufen (keine Querstange mehr, `yaw` pro Schaukel).
- Alle Dschungelbäume im Waldstil (`dBaum`, `dStamm`), Baumhaus und Brücken feiner (`dDeck`, `dGelaender`, `dBruecke`, `dLeiter`, `dDach`, `dWand`, `dBett`). `ztreeRund` ist raus.

## Reiten umgebaut (14.12., nachmittags, auf ihren Wunsch, abgenommen)
- Mähne beim Reittier hinten an den Hals gestrichen (`reit` in `lockHair`), Reiterin etwas weiter hinten (1.08).
- Sattel dicker, liegt sichtbar auf der Decke. Steigbügel und Riemen sind raus (ihr Wunsch, nicht wieder einbauen).
- Sitzpose `sitzen()` statt `legLang`: Beine gespreizt nach vorn, Saum-Ring beim Reiten aus, Sitzhöhe aus der Körper-Unterkante (`unten()`). Um den Bauch reichen die Chibi-Beine nicht, gestreckt oder gebogen sah furchtbar aus.

## Schultern aus einem Guss (14.12., nachmittags, auf ihren Wunsch, abgenommen)
- Bauch, Schulterschrägen und beim Kleid auch der Rock sind eine Form (`rumpf`, `schultern`, Surface Nets über `hairMesh`). Die runden Schulterkugeln sind raus, nicht wieder einbauen.
- Die Arme (`armForm`) drehen sich um die Schultermitte und sind dort so rund wie die Schulter (0.008 kleiner, sonst flimmert es). Radius immer an beiden Stellen ändern.
- Latzhose (`latzhose`, Träger kreuzen am Rücken) und Hoodie-Tasche (`bauchtasche`) schmiegen sich über `aufRumpf` an den Rumpf. Ohne Rock ist der Po weich gerundet (`hWeich`), damit keine Bein-Oberkanten rausschauen.

## Haare im Stil der Mähne (14.12., nachmittags, auf ihren Wunsch, abgenommen)
- Ersetzt die Canvas-Haare komplett. Alle 15 Frisuren: breite, flache Glanzsträhnen (`hStraehne`) plus Kappe, pro Frisur und Farbe EIN Netz (`haarBau`, `haarNetz`, `hairMat`).
- Straff gebundene Frisuren: Rillen direkt in der Kappe (`hKappe` mit `HTIE`), keine aufgeklebten Strähnen (gab Blätter und Risse).
- Gummis folgen der Kopfform (`hGummiKopf`), Schleifen liegen an. Schwänze (`HSCHWANZ`) starten am Kopf und fallen an ihm entlang.
- Flechtzöpfe (`hFlecht`, `HZOPF`) und Seitenzopf (`hSchweif`) sind je EINE Form. Puffs sind Wolken (`hWolke`).
- Unter Hüten legen sich die Haare an (`hDruck`, Maße passen zu `hatOn`: bei Hut-Änderungen mitziehen).
- Ihre Wünsche: Pony lang genug, Augen frei; nichts Strähniges oder "im Wind"; keine Würste; Zöpfe und Gummis immer am Kopf.

## Wunschliste (14.12.)
- Neu machen: Spielfigur, Fluss (durchlaufbar ist er schon), Palmen, Sattel.
- Wächter sollen schneller zurücklaufen (Wunsch betrifft nur das Zurücklaufen, nicht ihr Aussehen).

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

## Schlafposen überarbeitet (14.12., nachmittags, auf ihren Wunsch, hochgeladen)
- Vierbeiner und Nixe legen den Kopf ab (`schlafKopf`, `KOPFAB`; Kopf starr, Mähne folgt dem Hals). `userData`: `hals` (+`ab`, wird durch gebogenen Hals ersetzt), `maehne`, `fest` (nie mitbewegen), `glas`.
- Schwänze fallen locker (`schwanzTeil`, `schwanzAb`). Wimpern liegen am geschlossenen Auge an (`SCHLAF.wimpern`).
- Stehende Flügel liegen beim Schlafen an (`falt`, Drachen über `C.schlaf`).
- Dino-/Echsen-Vorderbeine (`vorn`) kommen aus einem Stück aus dem Körper: keine Schulterkugeln, nicht dünn-dick-dünn.
- Kamel: Körper und Höcker sind eine Form (ihre Wahl: Variante B).
- Liegende Füße: statt Kugeln `fussGeo` (Pfote mit Zehen, Huftiere mit Huf). Abgenommen.
- Der Wunsch "Streicheln, Füttern, Spielen" ist gebaut, siehe nächster Abschnitt.

## Schmusen, Füttern, Zuspielen, Nester (14.12., abends, auf ihren Wunsch, hochgeladen, noch nicht abgenommen)
- Kuscheln und Füttern für Landtiere: `schmusStart`/`schmusFx`/`schmusEnde` (`petA.schmus`). Figur und Tier stehen sich frontal gegenüber, Kamera seitlich. Joystick bricht ab.
- Snacks sind kleine Modelle (`snack`, `SNACKS`) und liegen oben auf der Hand (`userData.sitz`).
- Füttern ist jetzt Werfen und Fangen (ihr Wunsch, kurz: 2.3 s): Figur wirft von unten, Tier hüpft und schnappt. Arm wird nur gedreht (`armDreh`), **nie strecken**. Kein Hinlegen/Bücken beim Füttern.
- "🤗 Kuscheln" (intern weiter `'pet'`): das Tier hüpft an die Figur ran und reibt den Kopf an ihr, so hoch wie es eben ist (`beruehrung`). Sie neigt den Kopf, Augen zu. Ihr Wunsch: kein gestreckter Arm, kein Bücken, kein Hinlegen, einfach halten.
- "⚽ Zuspielen" (`ballFx`, `BREMS`, `ZUG`, eigener Fußball `fussball()`, Rückpass flott und bis zu ihr): kein Schieß-Knopf, die Figur läuft gegen den Ball (ihr Wunsch). Steffis "🎾 Ball werfen" ist unverändert daneben.
- Treffer auf der Tier-Oberfläche: `trifft()` statt three-`Raycaster` (stürzte bei manchen Tiernetzen ab).
- Wassertiere im See (`nass` in `schmusStart`): die Figur geht an die Wasserkante (`uferPlatz`, durch Wasser kann sie laufen, nur Steine zählen), das Tier schwimmt her (`A.vor`, taucht unter der Insel durch), beim Kuscheln streckt es sich heraus, beim Füttern springt es aus dem Wasser. Ball zuspielen geht nur an Land. An Land sind Wassertiere wie Landtiere. Die alte Emoji-Version ist raus.
- Nester sind für Tiere ein Hindernis (`H.sol(...,{tier:1})`, Flag 4 in `pushOut`), die Spielfigur kann durch.

## Tier-Menü an festem Platz (14.12., abends, auf ihren Wunsch)
- `#pbar` sitzt fest unten über Joystick und Sprung (3x2, `pbtn`), nicht mehr am Tier (ihr Wunsch: nicht wieder mitwandern lassen). Neue Knöpfe dort ins Raster.
- Solange offen: Tier bleibt stehen und schaut zur Figur, `#zoom` ist ausgeblendet. Zu über ✕, Tippen daneben oder Weglaufen.

## Einhorn-Wiese neu (14.12., abends, auf ihren Wunsch, hochgeladen, gefällt ihr; am Handy noch testen)
- Größere, unregelmäßige Wiese in Pastellrosa (`EWB`, `EWFARBE`: rosa/flieder/mint). Wiesendeko bleibt draußen (`imWiese`, wird nur gewürfelt).
- Quellfelsen aus Steinstufen mit Regenbogen-Wasserfall (`zquellfels`, `felsF`), Fluss als Kurve (`EWF`, `zRivT`) mit Sandufer, Zauberteich, begehbare Brücke, Kristallgruppen verteilt (`zkristall`).
- Wolkenschaukel am Regenbogen (`art:'wolke'`, `zwolkenschaukel`), vier Hüpfpilze als Treppe (`zpilzGross`, `PILZE`), geflochtene Nester (`zkuschelnest`).
- Rosa Weide ist die feine aus der Waldlichtung, die dafür eine eigene Funktion wurde (`zfeinweide`, Wald sieht aus wie vorher).
- Fluss lebendig (Runde 2): ein Wassernetz mit Strömungs-Shader (`wasserForm`, `wasserAb`, `wasserMat`, `FALL_VS/FS`), runde Ufer (`zufer`), Steine im Fluss, Gischt und Dunst in `riverFx`, Wasserfall kommt aus einer Grotte (`felsBogen`).
- Nachts leuchten Pilzpunkte (`ZGLPUNKT`), Kristalle (`ZKM`) mit Lichtschein am Boden und sanft der Regenbogen (`ZBOGM`, `bogenSchein`, ein paar Sternchen).
- Pilz-Melodie (`pilzHopp`, `pilzTon`): vier Töne passend zur Musik, **nur wenn die Spielfigur** landet, nie bei Tieren. Selbes Weiterfedern bleibt still, erst neuer Pilz oder Sprung-Taste klingt.
- Hüpfhilfe (ihr Wunsch, war zu fummelig): Stick Richtung Nachbarpilz oder Sprung-Taste = sicherer Bogen drauf (`pilzZiel`, `pilzFlug`, `pilzSprung`), vom Boden per Sprung auf den ersten. Über dem Pilz läuft sie langsamer. Blütenbäume größer.
- Steffis Wunsch (über Nisi): großer Blütenbaum hinter dem Wasserfall (`zgrossbaum`, `ZBB`), rosa Boden mit Zipfel darunter.

## Offen (14.12., von ihr gemeldet, noch nicht angefangen)
- Erledigt: Rehkitz-Hufe bleiben beim Liegen dunkel. Ursache: die Standard-Beine blieben in `SCHLAF.beine` liegen, wenn `CUTE` das Tier neu baut.
- Erledigt (Steffi): der Torbogen ist größer.
- Oase (Steffis Bau): die Tiere sind quasi eingesperrt und kommen schlecht raus. Wege/Ausgang prüfen, mit Steffi absprechen.

## Abgehakt (14.12., spätabends)
- Laut Nisi erledigt: Oase-Ausgang für die Tiere und die ausstehenden Handy-Tests/Abnahmen (u. a. Einhorn-Wiese).

## Weg und Brunnenplatz neu (14.12., spätabends, auf Nisis Wunsch)
- Weg aus abgerundeten Natursteinen (`zsteinweg`, `steinForm`), gerade, **kein Sand/Erdbett darunter** (ihr Wunsch).
- Brunnen ist ein kleiner Felsenbrunnen in der Natur (`zbrunnen`, `BRUNNEN`, `stFountain`): Wasser fließt durch Kerben über den Rand. Kein Regenbogen, nichts Protziges (kein Schlossgarten). Ersetzt das alte Plätscher-Wasser.
- Bänke am Weg mit Holzbeinen (`zbankNatur`, keine Steinfüße), neue Laternen (`zlaterne`). Bänke und Übergangs-Laternen stehen symmetrisch zum Brunnen.
- Der alte Plattenweg wird noch mitgewürfelt, damit die Wiese nicht verrutscht.

## Später
- Spielstand sichern/laden ist drin (`bSave`, unten im Index-Menü). Die Freundin braucht für ihren alten Stand (`localStorage` `eierklau3d_v1`) noch einen Export in ihrer alten Version.
- Handy-Leistung prüfen. Vierbeiner vielleicht noch detaillierter (ihr Wunsch, nicht dringend).
- Live: https://denisimu94-art.github.io/Eierklau/
- Großer Affenbaum: rundes, rustikales Baumhaus aus dunklem Holz mit zweistöckigem Strohdach (`dStroh`, nach ihrem Foto; ein großes eckiges Haus war ihr zu groß), 4 Affenbettchen drin. Lianenschaukeln hängen an Ästen unterm Deck.
- Kletterpark begehbar: gegen eine Leiter laufen = hochklettern (`KL`, `klAuf`, Flächen in `st.klettern` in `ZB.jungle`; bei Umbauten mitziehen). Dach, Kronen, Stämme und obere Äste werden durchsichtig, wenn sie die Figur verdecken (`st.anim` art `laub`, `laubFx`).
- Baumhaus sitzt am Stamm auf dicken Ästen, Strohnester (`dNest`) statt Betten, Bananenkorb.
- Bananenbaum statt Palme vorne links (`zbanane`, `act:'banane'`). Rustikale Brettschaukeln, `sw3`/`sw4` sind Lianen zum Dranhängen (`art:'liane'`, auch für die Spielfigur, Knopf "Schwingen").
- Affen halten sich fest: Arme/Hände bleiben eigene Meshes (`userData.keep`), `affeGreif`.
- Teich neu im Stil von Wiese und Wald (`JT`, `zjteich`, `jtWasser`: Uferwall, lebendiges Wasser, Seerosen, Schilf, Quelle aus bemoostem Felsen), ersetzt das flache Wasserloch.
- Fleischfressende Pflanze hinten neben dem großen Baumhaus (`FR`, `zfresserFuss`, `frKlappe`, `stFresser`, `fresserFx`): 5 Fliegen schwirren, ab und zu schnappt sie eine. Knopf "Füttern" (`fressStart`/`fressUpdate`): Figur wirft, Pflanze schnappt und kaut.
- Trommelkreis vorne in der Mitte (`TRO`, `TRD`, `trDjembe`, `ztrommelErde`, `stTrommeln`, `trommelUpdate`): 3 Djemben auf einem Erdfleck (kein Teppich, ihr Wunsch), Knopf "Trommeln", dann "Bumm!" = ein Schlag (Hände abwechselnd, jeder 8. ist ein Klatscher). Die Äffchen kommen zu Fuß, spielen den Rhythmus nach und sonst ihren eigenen Takt (`TRG`), andere Tiere tanzen. Loslaufen beendet. Klänge `trTon` (tiefer Bumm, offener Ton, Klatscher), leiser mit Abstand. Handarme nur drehen, nie strecken.
- Dschungelpflanzen (`zgruen`, `zblatt`, `zstaude`): Calatheas mit 8 Mustern (`BLATT`, ihre Wunschsorten Triostar, Roseopicta, White Star, White Fusion in `CALA`/`zsorte`), Fensterblatt, Elefantenohr, Helikonien, Bromelien, Orchideen am Stamm. Alles durchlaufbar (`WEICH`).

## Laufband neu (14.12., spätabends, auf Nisis Wunsch, noch nicht abgenommen)
- Steht auf dem Vorplatz zwischen Verkaufen und Brutkasten (`cx+22`, z 11.6), nicht mehr im Gehege. Links (`cx-22`) ging nicht: dort hängt die Weide vor der Kamera.
- Die Wiese würfelt weiter mit dem alten Platz (`cx-12.5`), die Lücke dort hat feste Blumen.
- Stufen = 9 Biome + Regenbogen (`TTIER`, Kosten und Speed unverändert). Bau in `zlauf`, Bandmuster `laufTex`. Ab Tiefsee steht ein Bogen vorne (`vorne`), damit er die Figur nicht verdeckt.
- Das Band erst nach `mergeGroup` anhängen (sonst fehlen die UVs, Muster unsichtbar).

## Steffis Änderungen (15.12., nachts, Schaukel und Waldhügel, hochgeladen)
- Schwungbereich der Schaukeln freihalten: Bananenbaum (jetzt x -13) und Pflanzen weggerückt. Bei neuer Deko dort den Schwung mitdenken.
- Tunnelhügel im Wald neu (`ztunnelhuegel`, eine Form über `hairMesh`, Durchgang endet in der Stammwand): Gras, Blümchen, Fliegenpilze, Beerenbusch obendrauf (stand vorher mitten im Tunnel), Ranken über den Eingängen.

## Steffis Änderungen (15.12., nachts, Brücken und Liane, hochgeladen)
- Linker Dschungelbaum: das kleine Häuschen ist raus (ihr Wunsch, Steg war zu eng). Mittleres Deck größer und höher (`MY`, `MR`, `MZ`).
- Hängebrücken neu: gehen gerade vom Rand ab und schwingen als weicher Bogen (`brEnde`, `brPfad`, `dBruecke(g,pfad,br)`), Geländer schließt an die Brückenpfosten an (`dGelaender(g,x,y,z,rx,rz,luecken)`). Lauffläche `t:'b'` in `st.klettern`, Plattformen (`t:'e'`) gehen vor.
- Schaukel-Äste an `sw1`/`sw2` wachsen unter den Plattformen heraus (`knie`), nichts quer über die Stege.
- Liane: Figur steht auf dem Knoten, hält mit beiden Händen und lehnt sich nach hinten (`lianePose`), Affen hängen mit beiden Händen und schwingen nach.
- Kronen werden auf Schaukel und Liane danach durchsichtig, wo die Figur gerade schwingt (`laubFx` nimmt `Pl.g.position`).

## Steffis Änderungen (15.12., nachts, Trommeln und Astrutsche, hochgeladen)
- Trommelkreis: Beim Trommeln keine Kollision (`!TRO.on` in `moveChar`), sonst läuft die Figur auf der Stelle. Affen halten den Takt durch (`TRO.naechst`, `TRS`), ihr Wunsch: gemeinsam ein Beat. Das Nachspielen (Echo) und die Pause sind raus. Tipps rasten auf Sechzehntel ein.
- Schräger Stamm zum mittleren Deck ist jetzt eine Astrutsche (`zastrutsche`, Kurve `RU`, klettern `t:'b'` mit `leiter:1`). Hochlaufen geht, rutschen noch nicht.
- Dafür Schaukel `sw1` nach links (`tx-1.8`) und Teich nach rechts (`JT.x` 11), damit der Schwung frei bleibt.

## Vogeldorf statt Vogelbaum (15.12., auf Nisis Wunsch, noch nicht abgenommen)
- Ersetzt den alten Vogelbaum komplett (`ZB.nest`, `VD`, Helfer `v...`): knorriger Baum mit Häuschen und Hängenestern, Treppe zum Aussichtsnest (`st.klettern`, `treppe:1`), Laternen. Größer (24x24, s 1.4, `stLayout`). Für die Wiesenwürfel zählt weiter der alte Platz (`q.alt`, `GEIST`, `imNest`).
- Steffis Vogeltränke ist im neuen Stil neu gebaut (`act:'trink'` bleibt): Steinschale mit zwei Kerben, fließendes Wasser wie beim Brunnen (`vTraenke`, `vWasser`, `vWasserFx`).
- Küken füttern (`wurmStart`), Pfeifen (`pfiffStart`, `PFZIEL`: Vögel auf Kopf und Händen), Rundflug im Korb (`rundStart`, `rundTick`, `VOG.flug`, Knopf "Landen"). Die Route in `rundStart` geht über die Gebiets-IDs: bei hohen Neubauten die Flughöhe prüfen.
- Flugvögel schlafen in der Waldlichtung UND im Vogeldorf, wie sie wollen (`actPlan`).
- Der Stamm wird durchsichtig, wenn er die Figur verdeckt (`vStammTeil`, laub `vstamm`).

## Steffis Änderungen (15.12., nachts, Märchenbogen, hochgeladen)
- Der Blumenbogen am Eingang ist neu (`zmaerchenbogen`, ihr Wunsch: märchenhaft, sah wie ein Dornenbogen aus): zwei verschlungene Stämme, Rosen (`torRose`), Blauregen (`torTraube`), rosa Blütenwolken, Laternen, Funkelsternchen (`torFx`). Stämme bei cx±7.4, fest; Zaun endet dort.

## Steffis Änderungen (15.12., nachts, Baumhaus, Rutsche, Melodien, hochgeladen)
- Von der Brücke kam man nicht ins große Baumhaus: `klAuf` gibt jetzt auch runden Böden (`t:'k'`) Vorrang vor dem Brückenzug.
- Astrutsche wird gerutscht, nicht mehr geklettert (`jRutschAuf`/`jungleOrt`/`JRUT`, läuft über `Pl.rut`). Zum Mitteldeck kommt man über die Brücken (keine eigene Leiter, ihr Wunsch).
- Fünf Melodien zum Wählen über 🎵 (`MELODIEN`, `musSchritt`, `#musMenu`, `ek_melodie`). Neue Melodien in C halten, damit die Pilz-Töne passen.

## Steffis Änderungen (15.12., nachts, Einkaufsstraße, hochgeladen)
- Alle Stände stehen jetzt als kleine Märchenstraße an der Mauer entlang Richtung -x (`STR`, `STAND`, `strasseBauen`): Pilzhaus = Shop (`zpilzshop`), Marktwagen = Verkaufen (`zmarktwagen`), Zauberblüte im Teich = Fusion (`zzauberbluete`), ganz hinten das Glücksrad im Blütenbogen (`zradbogen`, Rad schaut jetzt nach +x). Kopfsteinweg, Bäumchen und Pflanzen (`zstrassenweg`, `zstrassengruen`).
- Brutkasten ist ein Schwanennest (`zschwan`, `INC`): Ei im Nest, Laterne leuchtet ab Kauf, Stein in der Krone wird beim Turbo rosa. Das Laufband ist unverändert.
- Eigene leichte Blüten/Blätter (`sBluete`, `sHalm`) und `sFaerben` (einfarbige Teile auf Eckfarben) halten die Zeichenaufrufe fürs Handy klein. Am Handy noch testen.
- Deko, die in der Straße stand, wandert beim Laden in den Rucksack (`dekoAusDerStrasse`).

## Vogelfüße, Sitzast-Bewohner, Vogelfutterplatz, Treppe (15.12., auf Nisis Wunsch)
- Riesenvogel: im Flug greifende Füße um den Henkel (`greif`/`steh` in `vReisevogel`, `vHenkelY`), Vogel und Korb neigen sich gleich. Angelegte Flügel liegen außen auf dem Körper (`auflegen`), nichts verschwindet darin.
- Großer Ast in der Waldlichtung: Eule, Elster (ohne Ei im Schnabel, sah komisch aus; Augen flach, nicht starr), Eichhörnchen nebeneinander, **im schlichten Stil der Vögelchen** (ihr Wunsch, keine Tiermodelle) und in dieser Größenfolge (`astTier`, `vEule`, `vElster`, `vHorn`, `astBewohner`, `bewohnerFx`). Sie sitzen quer zum Ast und schauen nach vorn, zum Spieler hin (ihr Wunsch, nicht schräg). `AST` ist die Astform aus `eiche`: bei Ast-Änderungen mitziehen.
- **Vogelfüße** (ihr Wunsch, gilt für alle sitzenden Vögel): keine Stöckchen-Beine. Bauch liegt auf, nur kurze Zehen greifen vorne um Ast oder Pfosten (`voegelchen`, `vSingvogel`, `astBewohner`).
- Die vier Vögelchen wohnen jetzt im Vogeldorf (`VOG.vplatz`: zwei am Aussichtsnest, zwei an der Treppe) und kommen nur zum Fressen ans Futterhaus (ihr Wunsch, ersetzt "mind. 3 bleiben oben"). Tags ist fast immer mindestens einer dort, nachts alle daheim.
- Vogeldorf-Treppe: man fällt nicht mehr durch die Stufen (`klTreppe`): betretbar von überall, auf Kopfhöhe wie eine Wand, mit Ei oder Reittier nicht hinauf.

## Steffis Änderungen (15.12., nachts, fünf weitere Melodien, hochgeladen)
- Im 🎵-Menü gibt es jetzt zehn Melodien: die alten fünf unverändert (Nisi mag sie) und fünf neue mit ✨ (`NM_LIEDER`, `nmSchritt`, eigene Klänge mit Hall in `nmTon`/`nmHall`). Alle in C. Das Menü scrollt, wenn der Bildschirm zu niedrig ist.

## Wasser überall im neuen Stil, "Fertig"-Knopf (15.12., auf Nisis Wunsch, noch nicht abgenommen)
- Gemeinsame Bausteine für stehendes Wasser: `wasserNetz` (`fleck`, `fluss`, `mesh`), `WU` (Zeit und Nacht für alle), `WFARBE`, `zwall` (weiches Ufer), `zseerose`, `zhalm`. `uRuhe` beruhigt das Muster auf großen Flächen. Gebiete melden ihre Fläche über `st.wasser` (`stWasser`).
- Umgestellt: Großer See samt Wasserfall, Ufer, Insel, Seerosen, Schilf (Steffis Bau), Oasen-Teich, heiße Quelle, Angelloch, Blütenteich der Fusion (Steffis Bau), Gebiet "See" draußen (`bioWasser`: Teiche ohne Überschneidung, Fluss quer durch unter der Brücke).
- "Fertig" beim Zuspielen liegt auf dem Aktions-Knopf neben Sprung (`ballende`), die eigene Leiste (`SBAR`) ist raus.
- Für Steffis Claude: Gebiete draußen (`DECOR`) entstehen beim Laden **vor** den Wasser-Bausteinen. Neues Wasser dort erst danach bauen (Muster: `bioWasser`), sonst lädt das Spiel nicht. Der Oase-Teich bekommt sein Wasser jetzt über `st.wasser` in `ZB.oase`. Bei Konflikten beides behalten.

## Steffis Änderungen (15.12., nachts, längere Nacht, hochgeladen)
- Nacht dauert jetzt 1 Minute statt 10 Sekunden (mit Nisi abgesprochen): `CYC=225`, `NIGHT=60`, der Tag bleibt gleich lang. Regeln sonst unverändert (Biome nachts zu, Gehege-Eier 6× schneller, neue Eier bei Tagesanbruch).

## Steffis Änderungen (15.12., nachts, Oase neu, hochgeladen)
- Oase komplett neu (`ZB.oase`, `WC`, Anordnung "Geheimes Tor", von Steffi abgenommen, am Handy noch testen): Canyon mit Felsentor, Katzen-Sphinx, Pyramide mit Tür zum Teich, Hängematte, Schlangenkorb, Wunderlampe, Laternenplatz auf der Wiese. Kein Wasserfall.
- Gehege hinter dem Glücksrad größer: `WUZ` (x<-85 bis z 2.5) und `penZ0(x)`. Neue Grenzen für Tiere/Deko immer über `penZ0` rechnen.
- Sphinx-Rätsel (`RAETSEL`, `S.sph`, ein Rätsel pro Spieltag): 1. Treffer goldenes Sphinx-Kätzchen, 2. Pharaonen-Look (Hut `pharao`, erst dann in den Skins), danach Geld. Rätsel zum Spiel mitpflegen, wenn sich dort etwas ändert.
- Laternen (`latStart`), Flöte (`floetStart`), (Fata Morgana ist raus, siehe unten), alles in `wueUpdate`. Palmenkronen werden durchsichtig (`laub`).
- Die Bau-Helfer der Einkaufsstraße (`sDreh`, `sKugel`, `sHalm` usw.) stehen jetzt vor den Gebieten (`ZB`).

## ÜBERHOLT (Berg, See, Segeln seit 20.12. entfernt): Adlerberg neu, See etwas kleiner, Greif (15.12., auf Nisis Wunsch)
- Adlerberg (`ZB.berg`, Maße in `AB`, Helfer `ab...`): echter Felsberg mit Wendelweg zum Gipfel (`st.klettern`, `treppe:1`), Hängebrücke zur Nebensäule, Nester auf Felsnasen (`abSims` wächst aus der Wand), Gipfelspitze mit Horst. `st.hw/hh=18`: Tiere wohnen rund um den Berg.
- Wasserfall kommt aus einer kleinen Grotte am Gipfel, fällt über zwei Stufen und fließt als Bach in den Großen See (`stBergWasser`, `st.bergfall`, `wasserNetz().band`).
- **Großer See** (Steffis Bau) ist auf der Bergseite etwas schmaler (`SEEFORM` / `SEEFORM_ALT`: die Wiese würfelt weiter mit der alten Form). Der See-Wasserfall kommt jetzt auch aus einer Felsgrotte (`seeGrotteGe`).
- Gleitschirm: am Gipfel Knopf "Segeln!", **selbst lenken** (`segeln`, `segelUpdate`, läuft über `Pl.rut` mit `frei:true`): Stick links/rechts lenkt, vor = schneller, "Landen" sinkt. Fliegt, bis sie irgendwo auf freiem Boden aufsetzt. Höhenkarte `segelKarte`/`segelHoch` (beim ersten Start, `SEGEL.H`) hebt sie über Bäume, Dächer und Felsen; neue hohe Sachen zählen automatisch, außer durchsichtige oder Instanzen.
- Greif: Kopf 15 % kleiner.
- Fels aus Gesteinsblöcken (`abZelle`), Efeu, Grasbüschel und Ranken (`abZierde`) stecken im Bergnetz und werden mit dem Berg durchsichtig. Nester am Fels so hoch, dass man drunter durchpasst (`ABN`).
- Bach in den See (`bachLauf`): die Uferwälle von See und Tümpel sind dort offen (`zwall(...,offen)`), Sandufer enden an den Kanten. Wasser ist durchsichtig ohne Tiefenschreiben: Flächen nicht überlappen (`klemme`), Farbe angleichen (`tief`).
- Als Nächstes (wir, nicht Steffi): Schneeland mit weichen Schneehügeln, begehbarem Iglu, Schlittschuhlaufen, Schlittenfahren, Schneemann/Schneeballschlacht. Rutschhügel, Angelloch und Nordlichter bleiben.

## ÜBERHOLT (seit 20.12. entfernt): Adlerpost (15.12., auf Nisis Wunsch)
- Ein Päckchen pro echtem Tag (Datum am Handy, `S.post.tag`; pro Spieltag war ihr zu schnell voll) oben am Adlerberg ("Post fliegen"): hinsegeln, auf dem Landefeld aufsetzen. Mitte = 2 Stempel, Feld = 1, daneben = Päckchen wartet wieder oben.
- 6 Stempel = neuer Schirm (`SCHIRME`, gemalte Muster, nicht kaufbar). Stempelheft: Briefkasten unten am Berg. Stand in `S.post`.
- Empfänger in `POST.ZIELE` über die Gebiets-IDs. Das Landefeld sucht sich selbst eine freie Stelle beim Gebiet (`postPlatz`), bei Umbauten also nichts nachzuziehen.
- Beim Segeln schaltet der Aktions-Knopf jetzt zwischen "Landen" und "Schweben" um.

## Idee für später: Tierwünsche (15.12., Nisi gefällt sie, noch nicht gebaut)
- Warum: Die vielen Spielsachen machen kurz Spaß, aber nichts trägt das Spiel länger, und Geld ist kein Ziel mehr, wenn man alles kaufen kann.
- Jeden Tag wollen ein paar Tiere was (Pinguin will rutschen, Eule mit auf den Gipfel, Äffchen trommeln).
- Dafür gibt es Herzen, die man nicht kaufen kann. Damit wächst die Freundschaft: Kunststücke, Mützchen/Schleifchen, ein Ei, das es nur so gibt.
- Passt zum täglichen Sphinx-Rätsel. Vor dem Bauen mit Nisi und Steffi absprechen.

## Schwimmen für die Spielfigur (15.12.) – ÜBERHOLT, seit 20.12. entfernt (nur der Einhorn-Wiesen-Absatz gilt weiter)
- Im Wasser taucht die Figur ein, legt sich nach vorn (`SCHW.neig`), paddelt mit Armen und Beinen, Kopf schaut nach vorn, Platsch und Wellen, im Wasser langsamer (`SCHW.tempo`). Code: `schwimmBei(x,z)`, `schwimmUpdate` (Aufruf am Ende der Positions-Zeilen in `animChar`), Tempo in `moveChar`. Alles zum Feintunen steht in `SCHW` (`neig`, `hub` = wie tief sie einsinkt).
- Schwimmen NUR im Großen See (`seeIn`, ohne Insel; Nisi: 15.12.). Oase-Teich, Dschungel-Teich, Teiche draußen und Einhorn-Fluss sind bewusst ausgenommen. Weitere Gewässer später in `schwimmBei` ergänzen. Nicht beim Reiten, Klettern, Bootfahren, Sitzen, Schaukeln, Rutschen, auf dem Steg.
- Einhorn-Wiese: Der feste Kreis mitten im Zauberteich (`H.sol(tx,tz,2.5)`) ist raus (Nisi: im Fluss und Teich soll man überall laufen können). Fluss, Ufer und Steine im Wasser sind durchlaufbar. Gemessen mit einer Kollisionskarte im Headless-Browser (`pushOut` + `weiche`).
- Fehler gefunden (15.12., mittags): Schweben, Segeln und Hängematte setzen `Pl.g.rotation.order` auf 'XYZ' zurück. Dann kippte die Schwimmneigung je nach Blickrichtung zur Seite oder nach hinten ("dreht sich komisch"). `schwimmUpdate` setzt die Reihenfolge jetzt selbst auf 'YXZ'. Für eigene Neigungen an `Pl.g` gilt dasselbe.
- Pose bisher nur per Zahlen geprüft (Neigung 63° genau nach vorn bei jeder Richtung), nicht per Bild: am Handy ansehen.


## Steffis Änderungen (15.12., vormittags, Wüste Feinschliff, hochgeladen)
- Geheime Eier gibt es in jedem Biom (je Runde ca. 9 %, `resetEggs`), vorher nur im Kosmos. `S.tage` zählt die Spieltage.
- Oase: Teichrand wird in `sandHoehe` freigehalten (Düne verschwindet nicht mehr im Teich). Schlangenkorb höher, Schlange kommt nur beim Flötespielen heraus (`WUE.sn`).
- Flöte (`wFloete`, `floetStart`, `floetPose`, `armZiel`): Blockflöte, kommt vom Mund aus schräg nach vorn, beide Hände greifen vorn. `armZiel` richtet einen Arm auf einen Weltpunkt aus (nur drehen, nie strecken). `animChar` überspringt die Arme, solange die Flöte spielt. Ihr Wunsch: nicht seitlich (wie eine Querflöte), nicht zu dünn ("Zigarette") und nicht zu dick ("Zigarre").
- Wunderlampe: kein Fata-Morgana-Auslöser mehr, stattdessen kleiner Dschinn (`wDschinn`, `dschStart`, `WUENSCH`), 2 Wünsche pro Spielwoche (`S.lampe`).
- Hängematte: Liegepose in `matteUpdate` mittig auf dem Rücken, Arme gefaltet.
- Tier-Ideen (nur Vorschläge, nichts gebaut): sie möchte echte Tiere, die es noch nicht gibt (Fledermaus, Roter Panda, Kapuzineräffchen), von Hand im bisherigen Stil, nicht aus dem Baukasten. Liste folgt von ihr.

## Steffis Änderungen (15.12., nachmittags, Gehege rechts größer, Gebiete getauscht, hochgeladen)
- Zaun rechts wie bei der Wüste versetzt: `WUZR={x:33,z:2.5}`, `penZ0(x)` kennt jetzt beide Seiten, `buildFence` zieht den Zaun rechts nach hinten. Für Tier-/Deko-Grenzen immer `penZ0` benutzen.
- Schneeland (`iglu`) steht jetzt ganz hinten am Zaun im neuen Teil rechts (`stLayout`: x = alter Berg-x minus 4, z=`WUZR.z+1.5+9.6*s`). Sein alter Platz (x≈71) hat jetzt der Adlerberg.
- Adlerberg steht auf dem alten Schneeland-Platz (x≈71, z 43; davor bleibt Platz für ein neues Biom), also etwas näher zur Mitte, weil Steffi und Nisi ihn vergrößern wollen. **Nisis Claude:** der Berg darf wachsen, rechts davon ist viel freie Wiese. `AB.lage` folgt der Zone automatisch, der Bach zum See ebenso.
- Vulkanland (`lava`, jetzt s 1.2 wegen Kosmos davor) und Urzeit (`urzeit`) haben die Plätze getauscht: Urzeit links neben der Oase (x≈-71), Vulkan rechts vom Tor (x≈40). Rundflug-Route in `rundStart` ist angepasst.
- Vulkan-Umbau (größer, Schmiede, Geysire, Edelsteine) wurde ausprobiert und von ihr **verworfen** ("lassen wir erst mal"). Nicht wieder einbauen, bevor sie fragt.

## Schlangenkorb: Boden und eingerollte Schlange (15.12., auf Nisis Wunsch, noch nicht abgenommen)
- Der Korbboden lag unter dem Sand (Sandfläche liegt bei 0.04 + Düne, der alte Boden bei 0 bis 0.045). Jetzt `wKorbBoden`: Bodenscheibe mit geflochtenen Ringen, Höhe aus `korbBoden()` (über dem Sand, aus `sandHoehe`). Wandprofil steht in `KORBR`/`korbWand`, falls der Korb umgebaut wird.
- Die Schlange liegt immer eingerollt im Korb (`wSchlangeRuhe`: Spirale mit Rückenflecken, Kopf obenauf). Beim Flötespielen (`WUE.sn`) schrumpft der ruhende Kopf weg und die stehende Schlange kommt heraus. Der Kopf der stehenden Schlange ist jetzt eine eigene Funktion (`wSchlangeKopf`), beide benutzen sie.
- Mit eigenem Renderer in drei Ansichten angeschaut (von oben, von der Seite, stehend), noch nicht im Spiel am Handy.


## Steffis Änderungen (15.12., nachmittags, Layout korrigiert, hochgeladen)
- Zaun rechts jetzt bis hinter das Laufband (`WUZR={x:33,z:2.5}`), der ganze Streifen dahinter ist Gehege. Eisgebiet ganz hinten am Zaun (`z=WUZR.z+1.5+9.6*s`), rechts neben dem Berg. Adlerberg auf dem alten Schneeland-Platz (z 43), davor soll später ein neues Biom hin.
- **Plan (noch nicht gebaut, von Steffi und Nisi):** Berg nach hinten und rechts vergrößern. Großer See wird größer, ein Fluss führt durch einen Bergtunnel (mit dem Boot befahrbar) in eine Höhle mit Hippogreif-Nestern (fliegen hinein). Wasserfall nach vorne vor die Höhle, ein schmaler Weg mit Seil führt in die Höhle. Der Bergsteig wandert auf die andere Bergseite.

## ÜBERHOLT (seit 20.12. entfernt): Adlerberg nach rechts (15.12.)
- Der ganze Berg steht 20 weiter rechts (`BERG_DX` vor `stLayout`, x≈91, z 43 bleibt). Grund: Der Bach sollte dort in den See münden, wo Nisis Figur am Ufer stand (x≈87.5). Er mündet jetzt bei x≈87.8, der Steg bleibt links bei x≈67. Der Wert wurde aus ihrem Screenshot zurückgerechnet (Kamera fov 62, Abstand ca. 16.5, Neigung 0.4) und im Headless-Browser mit gleicher Kamera nachgestellt: passt.
- Schneeland unverändert (`b.alt.x-4`, hängt nicht am Berg-x). Berg-Rückseite und Schneefläche berühren sich fast (Bäume am Rand): wenn der Berg nach hinten wächst, `iglu` oder Berg-z mitdenken. Rechts bleibt Platz bis zum Zaun (Berg endet bei x≈110, Zaun 122).
- Wiesendeko spart das Bachbett aus (`imBerg`, Streifen unter der Mündung). Alter Berg-Platz (x≈71) ist jetzt Wiese.

## Steffis Änderungen (15.12., nachmittags, 18 neue Tiere, Gehege-Limit, Fusion, hochgeladen)
- Gehege-Limit: 5 weitere Ausbaustufen (`PENCOST`/`PEN_CAP`, jetzt bis 168 Plätze), `Base` legt 170 Plätze an. Menü folgt `PEN_MAX` automatisch.
- Fusion (Mutation): Tiere behalten ihre normale Farbe (`mu` ist in `makePet` null), stattdessen Glitzer um sich: Gold goldgelb, Diamant blau, Mond lila. Tiere, die schon glitzern (`p.u` oder Rarität ≥4), und Regenbogen/Glitzer bekommen bunten Glitzer.
- 18 neue Tiere (je Biom ein gewöhnliches `r:0`, ein geheimes `r:5`), von Hand gebaut in `NEU` (vor `makePet`, Einträge in `PETS` mit `neu:1`): Stinktier/Braunbär (Wald), Krabbe/Schwan (See, Schwan in `WATERN`), Kojote/Pfauenspinne (Wüste), Kapuzineräffchen/Capybara (Dschungel), Hermelin/Schneeleopard (Schnee), Glühgecko/Rußmännchen (Vulkan), Kugelfisch/Rochen (Tiefsee), Meganeura/T-Rex (Urzeit), Galaxie-Schmetterling/Roboter (Kosmos). Größen über `BIG`/`MID`/`TINY`.
- Bauweise: Surface Nets (`netz`) mit Farbfeldern. Aufpassen: In `feld` nie `wert*(bedingung?1:-1)` schreiben (kippt das Vorzeichen), sondern `bedingung?wert:-1`. Schlaf: Beine über `bein()`/`SCHLAF.beine`, `NEU._tief` setzt das Tier tiefer.
- Noch nicht abgenommen: Rußmännchen (eher knubbelig als haarig), Meganeura-Flügel sehr zart. Am Handy testen.

## ÜBERHOLT (seit 20.12. entfernt): Schneeland komplett neu (15.12., abends, auf Steffis Wunsch)
- Neuer Platz (Steffis Korrektur 15.12., 17:00): breiter, flacher Streifen hinten am Zaun (nicht Richtung Adlerberg gequetscht), Zone x 85 / z 17.6, s 1.2, 55x27 (`SCH` in `ZB.iglu`). Weltgrenzen ca. x 52-118, z 4.5-30. Der alte Platz (`q.alt`) zählt nur noch für die Wiesendeko-Würfel (`imSchnee`), damit die Wiese nicht verrutscht. Links Rutschhügel (`EIS` = `EIS0` + `EO`) und See, in der Mitte das Iglu (`SCH.ig`), rechts die Arena (`SCH.ar`). Die Schneefläche ist eine verbundene Doppelscholle (`schRb`), Gelände-Gitter in `schGelaende` mitziehen, wenn die Form wächst.
- Gebaut im Stil der fertigen Gebiete: weiches Schneegelände mit Uferwall (`schGelaende`, `schH`), großer zugefrorener See (`schEis`, `ICE`, Textur `schEisTex`, ca. 2.5x so groß), handplatzierte Tannen/Frostbäume, Schneehügel, Kristalle, Angelloch, Schneemänner, Schlittschuh-Gestell, Schlitten, Startplattform am Hügel.
- Iglu: groß und begehbar (`schIglu`, Eisblock-Kuppel mit Tunnel, wird wie Baumkronen durchsichtig, wenn es die Figur verdeckt, `art:'laub'`). Innen (`schIgluInnen`): Holzboden, runder Teppich, Eisblock-Sitzbank mit Kissen (5 Sitzplätze über `SITZ`), Baumstumpf-Tisch, Lichterkette, Laterne. Kollision über `H.sol`-Ring mit Türlücke.
- Schlittschuhlaufen (`f_skate`-Teil: `skateOn`, `skateStep`, `skateUpdate`, `SKT`): auf dem Eis (`eisBei`) gleitet die Figur mit Schwung (`c.ev`, Beschleunigung/Reibung), bekommt Kufen an den Füßen (`schKufe`), Schrittpose und Kurvenlage, zieht Spuren ins Eis (`ICE.cv`, verblassen langsam, `eisTexUpdate`). Aktions-Knopf "Pirouette". Der Rutschhügel endet auf dem Eis, man gleitet weiter. Haken: `moveChar` (Zweig vor dem normalen Laufen), `animChar` (Hook bei `schwimmUpdate`), `findAct`/`doAction`.
- Schneefall: 160 Punkte nur in der Nähe (`schSchnee`).
- Schneeballschlacht mit den Tieren (`SB`, `sbStart`, `sbLauf`, `sbWurf`, `sbPose`, `sbUpdate`): Arena (`schArena`, `SCH.ar`) mit Spielfeld, zwei Schneeburgen aus EINER Form (`schBurgGe`), Schneeball-Haufen, Fähnchen. Knopf "Schneeballschlacht" in der Arena (nicht nachts), bis zu 4 Tiere kommen zu Fuß (nichts wird gebeamt, Tiere werden aus ihrer Beschäftigung geholt: `sbRuf`), werfen mit Bogenflug und halten den Ball vor dem Wurf über dem Kopf. Spielerin wirft über den Aktions-Knopf ("Werfen 3:2"), zielt automatisch aufs nächste Tier vor ihr. 50 s Kampfzeit, Ende bei Zeit, Weglaufen (17 Einheiten), Nacht oder Aufsteigen. Tiermodus `u.sb` ist in `petsUpdate` hinter `u.treff` eingehängt (`landFrei`/`besuchFrei` kennen ihn).
- Nordlichter tagsüber deutlich schwächer (Opacity `lerp(0.13,0.7,nightK)`).
- Noch offen: Handy-Test (Ruckeln, Schlachtgefühl, Schlittschuh-Tempo `SKT`/`ms()*0.72`), Sound beim Treffer, evtl. Belohnung für die Schlacht (bisher nur Ergebnis-Text und Herzchen).
- Schlitten steht frei auf offenem Schnee links vom Hügel (`schSchlitten(g,-24.2,3.0,..)`, nichts verdeckt ihn, Steffi hatte ihn vorher im Hügel gesehen). Schneehügel-Würfel halten dort Abstand.
- Arena-Navigation für Tiere: Fähnchen-Stangen sind `WEICH` (sonst bilden sie für Tiere eine Mauer), Schneehaufen stehen bei `ax±1.85` (Mitte bleibt frei, `sbPunkt` kennt die Positionen), große Schneehügel und Bäume halten 8+ Einheiten Abstand zur Arena (sonst hängen Tiere im Nordosten fest).
## Bugfix Laternen (15.12., abends, Spiel hing beim Laternen-Steigenlassen)
- Ursache: `WUE.ruhe` war doppelt belegt. Die Laternen nutzten es als Leerlauf-Timer, der Schlangenkorb (`wSchlangeRuhe`) als Gruppe der eingerollten Schlange. Sobald Laternen starteten, wurde die Schlange durch eine Zahl ersetzt und `wueUpdate` warf jeden Frame einen Fehler (`WUE.ruhe.scale.y`).
- Jetzt: Timer heißt `WUE.still`, `WUE.ruhe` bleibt die Schlange. Beim Erweitern von `WUE` neue Felder vorher mit grep auf Namensgleichheit prüfen.

## Fata Morgana entfernt (15.12., abends, ihr Wunsch, nicht wieder einbauen)
- Das flimmernde Schloss in der Oase samt Belohnung (`fataStart`, `fataEnde`, `WC.fata`, `WUE.fata*`) ist komplett raus. Nichts anderes hing daran: Laternen, Flöte, Wunderlampe und Sphinx laufen unverändert.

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
