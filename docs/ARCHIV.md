# DreamVale: Archiv der Entwicklungsnotizen

Hier steht alles, was früher in der `CLAUDE.md` stand und nicht mehr bei jedem Start gebraucht wird: Änderungsprotokolle nach Datum (ab 14.12.), Bau-Details einzelner Gebiete und Features und Abschnitte zu entfernten Dingen (ÜBERHOLT). **Nichts davon ist gelöscht, es wurde nur verschoben, der Wortlaut ist unverändert.**

- Zum Nachschlagen: `grep -n "^## " docs/ARCHIV.md` zeigt alle Abschnitte.
- Wichtige Entscheidungen ("nicht wieder einbauen", "bewusst so") stehen zusätzlich in der `CLAUDE.md`. Einige Zeilen kommen deshalb an beiden Stellen vor.
- ÜBERHOLT heißt: aus dem Spiel entfernt. Die Beschreibung der alten Bauweise bleibt hier als Vorlage, falls Nisi das später wieder haben möchte.
- Zahlen wie Zeilen, Dreiecke und Zeitangaben sind Stand der jeweiligen Notiz.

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

---

# Komplette CLAUDE.md vor dem Aufräumen (21.12. abends)

Ab hier steht die alte `CLAUDE.md` unverändert (Stand Commit 45199e9). Neue Protokolle kommen unten ans Ende dieser Datei.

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
- (Oase gibt es seit 20.12. abends nicht mehr, siehe "Wüste neu".) Das flimmernde Schloss in der Oase samt Belohnung (`fataStart`, `fataEnde`, `WC.fata`, `WUE.fata*`) ist komplett raus. Nichts anderes hing daran: Laternen, Flöte, Wunderlampe und Sphinx laufen unverändert. _(Fata Morgana, ihr Wunsch, nicht wieder einbauen)_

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
- **ÜBERHOLT (20.12. abends): Sphinx, Rätsel, Dschinn, Wunderlampe und Laternen sind raus, siehe Abschnitt "Wüste neu".** Alter Text: Sphinx-Rätsel (`RAETSEL`, `S.sph`, ein Rätsel pro Spieltag): 1. Treffer goldenes Sphinx-Kätzchen, 2. Pharaonen-Look (Hut `pharao`, erst dann in den Skins), danach Geld. Rätsel zum Spiel mitpflegen, wenn sich dort etwas ändert.
- Fehler gefunden (15.12., mittags): Schweben, Segeln und Hängematte setzen `Pl.g.rotation.order` auf 'XYZ' zurück. Dann kippte die Schwimmneigung je nach Blickrichtung zur Seite oder nach hinten ("dreht sich komisch"). `schwimmUpdate` setzt die Reihenfolge jetzt selbst auf 'YXZ'. Für eigene Neigungen an `Pl.g` gilt dasselbe.
- Bauweise: Surface Nets (`netz`) mit Farbfeldern. Aufpassen: In `feld` nie `wert*(bedingung?1:-1)` schreiben (kippt das Vorzeichen), sondern `bedingung?wert:-1`. Schlaf: Beine über `bein()`/`SCHLAF.beine`, `NEU._tief` setzt das Tier tiefer.
- Jetzt: Timer heißt `WUE.still`, `WUE.ruhe` bleibt die Schlange. Beim Erweitern von `WUE` neue Felder vorher mit grep auf Namensgleichheit prüfen.

## Aktuelle Arbeit (20.12.): die 18 neuen Tiere überarbeiten
**Warum:** Die 18 Tiere, die Steffis Claude am 15.12. von Hand gebaut hat (`NEU`, Abschnitt "18 neue Tiere" weiter unten), sahen neben den 86 alten nicht hübsch aus (Nisi). Steffi sitzt neben Nisi und ist einverstanden, damit ist die Regel "Was die andere gebaut hat, nur nach Absprache ändern" erfüllt.

**Vorgehen:** Nach Körperbau in Gruppen, dann ein Tier nach dem anderen mit Nisi durchgehen. Jedes Tier näher an das echte Tier bringen (Gesicht, Körperbau, Zeichnung, Schwanz), der süße Stil bleibt. Vor dem Zeigen wach und schlafend aus mehreren Winkeln rendern. Eine Referenzabbildung von Nisi spart viele Runden (beim Braunbär hat ihre Vorlage die Richtung gebracht).

**Gruppen (1, 2, 5 und Rußmännchen aus 6 fertig, Krabbe und Pfauenspinne aus 3 fertig; Kapuzineräffchen am 20.12. 23:15 nochmal neu):** 1 Vierbeiner (Stinktier, Braunbär, Kojote, Capybara, Schneeleopard) · 2 Sitzende (Kapuzineräffchen, Hermelin) · 3 Krabbler/Insekten (Krabbe, Pfauenspinne, Meganeura, Galaxie-Schmetterling) · 4 Vogel (Schwan) · 5 Dino/Echse (Glühgecko, Brachiosaurus statt T-Rex) · 6 Blobs (Rußmännchen, Roboter) · 7 Fische (Kugelfisch, Rochen).

**Stand 20.12., nachmittags (Gruppe 1 fertig, committet und hochgeladen; als Nächstes Gruppe 2):**
- Stinktier und Braunbär: von Nisi abgenommen.
- Kojote: nach Gemini-Referenz von Nisi überarbeitet (große Ohren, helle Augenbrauenpunkte, Backenfell, Brustlatz über `latz()` (gemeinsamer Baustein, auch Braunbär) mit kurzer zweiter Fellreihe unten, Sattel als zweitönige Fläche mit Fellzacken auf dem Rücken, Stirnfleck, cremefarbene Pfoten, schlankere Beine (`bein`-Breite 0.88), Schwanz wieder die Fuchs-Form nach oben (`case'fox':...:case'coyote'`, Schlafpfad `SW.fox`; ein nach unten hängender Schwanz wirkte immer unnatürlich, Nisi: "wieder nach oben, wie vorher"), Ohrfell über `ohren(...,fell:[[t0,Versatz,Winkel,Länge,Breite,Relief,Farbe],...])` = 3 kleine Zipfel im unteren Ohrdrittel, flach an beiden Enden wie die Latz-Zipfel (größere/mehr Zipfel ragten als "Krone" über den Ohrrand, eine Fellfläche mit Wellenrand fand Nisi furchtbar). Latz: genau die 5 Zipfel wie beim Bär in kleiner, so lang, dass sie unters Kinn reichen, KEINE Extra-Teile (äußere Zipfel und zweite Reihe fand Nisi falsch). Latz und Ohrfell sind von Nisi abgenommen ("jetzt hübsch").). Referenz von Nisi: Gemini-Bild (Chibi-Kojote, Ohrbüschel, flauschiger Brustlatz, schlanke Beine). Schlafpose: Nisi fragte, ob die Beine wie auf ihrem Bild gehen (Oberschenkel-Wulst, Vorderpfote unterm Kinn, Schwanz um den Körper), erst nach den wachen Tieren entscheiden.
- Kojote: wach von Nisi abgenommen (Schwanz wieder Fuchs-Form nach oben).
- Capybara: nach Nisis GPT-Zielbild (Turnaround-Blatt: runder Kopf, kleine dunkle Rundbox-Schnauze mit "Y", kleine runde Ohren, kurze Beine mit dunkelbraunen "Stiefeln", winziger Schwanz, "minimal details") neu gebaut, wach von Nisi abgenommen (v6). Verworfen (Nisi): v1 mit eckiger Schnauze ("furchtbar"), v2 mit weicher Schnauze und Orange ("zu breit, Vorderbeine komisch, die komische Orange weg"). Maße (Stand v5, 20.12. nachmittags, nach Nisis "Körper plattgedrückt und zu breit, Beine dünner und kleiner, etwas Brustfell"): Körper `A('s',c1,0,0.95,-0.4,1.43,1.46,2.0)` (schmal und hoch, Breite 1.3 war Nisi dann wieder zu schmal, 1.56 zu breit, mit `userData.fest=1`, sonst knickt `schlafKopf` ihn beim Schlafen), Kopf `hy 1.6`/`hz 0.5`, `HR [0.78,0.72,0.74]` (fast Kugel, `pausbacke(0.05)`), Beine `bein(...,0.68,0.62,0.2)` (Breite, `top`, neuer Parameter `gr` = Höhe der Farbgrenze Stiefel/Bein, Standard 0.28) bei x ±0.35, z 0/-0.85 (die Vorderbeine müssen UNTER dem Körper stehen, weiter vorn schauen ihre Oberkanten aus der verjüngten Brust). Schnauze = `stueck` als abgerundeter Quader (Superellipse `pw` 2.4, dunkel `0x8c644b`) mit "Y" aus drei Röhren, die über `sz(x,y)` auf der Oberfläche liegen. Kleine Augen (`es 0.8`), Wangen von Hand, Ohren `typ:'rund'` braun mit dunklem Innenohr, kleine Schwanzkugel (auch beim Schlafen, dort tiefer: y 0.62, z -1.36; Nisi vermisste sie). Brustfell: nur 3 kleine Zipfel über `latz` (`ex` 0.715, Länge 0.62 bis 0.72, Relief 0.055 bis 0.07, Breite 0.3, nur wach, `!SCHLAF`), reichen bis unters Kinn (kürzere Zipfel sahen oben abgeschnitten aus); fünf größere Zipfel sahen wie eine Schürze aus. Die Orange mit Blatt ist ganz raus. Das innere `bel`-Ellipsoid ist klein und liegt im Körper (sonst schaut es vorn als Naht heraus). Schlafpose sieht brauchbar aus (Kopf abgelegt, kleine Beine), aber nicht mit Nisi besprochen.
- Schneeleopard (20.12. nachmittags, nach Nisis GPT-Zielbild: flauschiger, detailliertere Fellzeichnung, Schwanz nach oben wie beim Fuchs), wach von Nisi abgenommen (v4): Farben `c:[0xc6bfb4,0x5c5b61]` (warmes Graubeige, dunkle Flecken), `bel` 0xf2e8d4 (creme). Kopf im Fuchs-Zweig (`buesche`, Backenfell mit 0.72 der Fuchs-Höhe, Wangen und Schnauze cremefarben), Ohren `typ:'blatt'` mit dunkler Rückseite (`col:c2`), cremefarbenem Innenohr und 3 Fellzipfeln (`typ:'spitz'` sah wie ein Wolf aus, `rund` wie ein Bär), Kopfflecken über `fleck(...)`. Brustlatz: 5 Zipfel in `bel` genau wie beim Kojoten (`latz` unverändert). Ein Versuch mit tieferem Start, längeren und früh runden Zipfeln (neuer Wert `rp`) wirkte "klobiger statt flauschiger" und ist wieder raus. Körperflecken (v3, Nisi: gewölbte Flecken sahen wie "Pickel" aus): eigener Helfer `fl(winkel,z,ra,rb,drehung,farbe,ring)` im Block `if(n==='Schneeleopard')`, jeder Fleck ist eine **flache, aufgemalte Fläche** genau auf dem Körper (Abstand 0.009, Normalen vom Körper), Form ein runder Punkt (Nisi wollte die runden Punkte von v2 behalten, nur ohne Hügel; unregelmäßige Ränder und größere Flecken fand sie "neu designt"), `ring=true` = Punkt mit hellem Kern (Ring mit freier Mitte, ohne zweites Teil darüber, sonst z-Flimmern). Im Helfer keine zusätzlichen `rnd()`-Aufrufe, sonst verschieben sich die Stellen. Sechs Reihen mit Zufallsversatz (feste Zufallsfolge), 22 kleine Füllflecken, je 3 dünne Scheiben (Höhe 0.02) an jedem Bein, Schwanzflecken flach (0.04). Gewölbte Kugel-Flecken (`PG.s`, Durchmesser 1) nicht wieder nehmen. Schwanz: Fuchs-Form (`case'leo'` hängt im `fox`-Zweig, Schlafpfad `SW.fox`), dunkle Spitze (`c2`), 14 Schwanzflecken entlang der Kurve (nur wach, `!SCHLAF`, beim Schlafen fehlen sie noch). Pfoten cremefarben (`bein` mit `gr` 0.19). Schlafpose rendert ordentlich (Kopf abgelegt, Schwanz fällt), aber nicht mit Nisi besprochen.
- Rußmännchen (Gruppe 6, 20.12. abends, v3, von Nisi mit "Sweeeet" angenommen; Füße von ihr abgenommen. v3-Fell nach ihrer Rückansicht des Zielbilds: "kleine weiche Zacken, die spitz zulaufen": Zipfel kürzer (0.42 bis 0.52), spitzes Blatt mit Bauch bei etwa 30 Prozent und geraden Seiten zur Spitze, Spitze hebt sich deutlich ab (Hh 0.095 bis 0.17), dicker (0.07), Raster 6x3, ca. 22.000 Dreiecke. Die flachen, rundlichen Zipfel aus v2 waren ihr noch zu glatt; Nisi: "schon sehr süß". v3b: kleines Pony aus 3 Fellzipfeln über den Augen (Mitte länger, Spitzen von `T` aus entlang des Großkreises zurückgerechnet, `blatt` mit neuem Parameter `ex` = Extra-Abstand gegen z-Flimmern) und statt der einen Tolle ein kleiner Springbrunnen: 1 Zipfel in der Mitte + 6 rundherum, jeder steigt steil auf und biegt sich als Kreisbogen nach außen (`bogen`, Startneigung `a0`, Gesamtdrehung `turn`). Versuche mit geraden `lock`-Zipfeln sahen wie eine Ananas- oder Erdbeerkrone aus, zu flache Bögen wie ein Deckel. v3c: Fellreihe schon bei th 0.2 (Reihe r=-1, Index `((r+q)%3+3)%3`), damit zwischen Tolle und Fell keine kahle Kappe bleibt; Hände neu: Fäustling (`klein`) an jeder Seite des Sterns, Daumen und ein Finger als kurze Röhren mit Rundkuppe greifen vorn über den Stern (vorher zwei lose Ovale auf dem Stern, "wirr"), Stern-Spitzen kürzer (Apex 1.6). v3d (Nisi: Finger werden "nichts"): Hände = nur runde Bälle (`klein`, 0.16) an den Seiten des Sterns, wie bei der Spielfigur, keine Finger mehr. Tolle flacher (Start 0.12 tiefer, L 0.44, a0 0.35, turn 2.2), damit keine dunkle Lücke zwischen Zipfelspitzen und Fell bleibt. Noch nicht abgenommen, ca. 22.500 Dreiecke): nach ihrem Zielbild (Fellball mit großen Augen, Stern in den Händen) komplett neu, eigener Bau in `NEU['Rußmännchen']`. Glatte Kugel (`Rr` 0.9, `cy` 1.38), darüber 11 Reihen breiter Fellzipfel wie Dachschindeln (`blatt`: geschlossene flache Linse, Oberseite und Unterseite, Raster 5x3, folgt der Kugel, Spitze hebt sich nur 0.05 bis 0.15 ab, 3 fast gleiche Farbtöne, je Farbe EIN Netz). Alle Zipfel zeigen nach unten (v1 mit Zufallsrichtungen, flachen Blättern und starken Farbunterschieden war Nisi "unruhig und zackig"), das Gesicht bleibt glatt (Ellipse in `face()`), Zipfel am Gesichtsrand kürzen sich selbst, damit sie nicht ins Gesicht ragen (Pony ergibt sich daraus). Oben statt Sträußchen (verworfen: strahlenförmig abstehende Blätter, später auch ein flacher Zipfelkranz, der wie eine Hutkrempe aussah) eine Tolle: 4 kurze dicke Zipfel in einer Reihe von vorn nach hinten, alle zur selben Seite geschwungen (`lock`, geschlossener Linsen-Querschnitt; flache Blätter sehen von der Seite wie Drähte aus). Augen flach auf der Kugel (`E`/`at`/`put`: Stellen auf der Kugeloberfläche, Neigung `rx=-atan2(ny,nz)`, `ry=asin(nx)`), Sklera, Iris, brauner Glanz, 2 Lichter, Bäckchen mit eigenem Material `NEU._bl`; beim Schlafen Lidbögen. Stern = Dodekaeder mit Fünfeck-Pyramiden (Vertexfarben rosa zu gelb, `emissive`), 5 Funkelsternchen aus zwei Oktaedern. Dünne Arme/Beine. Füße (`fuss`): drei runde Zehen als Röhren, die am Knöchel zusammenlaufen (vorher lose Ovale, Nisi: "nicht ordentlich"). Farbe `0x3a3032`, `VIS_STD` 0.6. Schlafen: Kugel liegt am Boden (`SCHLAF.tief` 0.44), keine Beine, nur Füßchen vorn. Dreiecke ca. 20.500 (Fuchs 23.500, Braunbär 18.500; kleine Teile nutzen die grobe Kugel `NEU._lo`, große A('s') haben je 640 Dreiecke!). Die Fellzipfel nutzen eine eigene Hash-Funktion `hs`, keine `rnd()`-Aufrufe.
- Gruppe 5 (20.12. abends, Nisi: "die kriegen wir schnell hin"; Runde 2 nach ihren Gemini-Vorlagen, noch nicht von ihr abgenommen): **Glühgecko und Brachiosaurus laufen über den Dino-Zweig** (`else if(n==='Glühgecko')` nach dem Vorbild Echse, `else if(n==='Brachiosaurus')`, beide vor dem `else` des Knochenkönigs), die alten `NEU`-Funktionen und `neu:1` sind weg.
  - **Brachiosaurus ersetzt den T-Rex als Haustier** (20.12. abends, Nisi: "Der T Rex ist furchtbar", er passte auch nicht zum Wächter `trexWaechter`, den es weiter gibt und der nicht angefasst wird). Nach ihrem Gemini-Vorbild (4 Ansichten): Mint/Teal `0x6dbfa8`, Creme `0xe9dcb2`, `r:5`, `VIS_STD` 1.25, steht in `BIG`. Eigener Zweig `else if(n==='Brachiosaurus')` im Dino-Zweig nach dem Stegosaurus-Muster: Eikörper (`rumpfFest`, heller Bauch), sehr langer schlanker Hals als `zug` (`userData.hals=1`, `ab`) mit heller Front als aufgemalter `haut`-Fläche (Radius über `rd(RT,t)` = Hermite-Kurve wie in `sweep`, x1.016), kleiner runder Kopf (`kopfS`, kurze Schnauze, große Augen `es 1.22`, Bäckchen, Nasenlöcher, Lächeln), vier Säulenbeine mit je 3 cremefarbenen Zehen (grobe Kugel `NEU._lo`, `fest`), langer spitzer Schwanz mit heller Unterseite (`schwanzTeil`), 30 dunklere ovale Flecken (`bfleck`, flach, Raster `FLN`/`FLM` 4/18) auf Rücken, Schultern und Flanken, große an den Schultern, nach hinten kleiner (wie auf Nisis Vorlage). **Runde 2 (Nisi: Augen kleiner, Lichter schielen, Hals steht ab, helle Front bricht):** Augen `es 0.9`. Neue Option `hw` in `kopfS`-`augen`: legt den Lichtpunkt in Kopfachsen statt im nach außen gedrehten Augensystem (ohne `hw` bleibt alles wie vorher, die alten Dinos sind unberührt); `hw:-0.045` setzt beide Lichter gleich. Hals beginnt tief im Körper (`NK[0]` z -0.15) und wächst als S-Kurve aus der Rückenkuppel; sonst stand er mit sichtbarer Naht vor der Brust. **Helle Front durchgehend:** Halsstreifen hat feste Breite (`hw` 0.27 an den Enden, 0.2 in der Mitte, Winkel `asin(hw/R)`, oben bis 1.45 rad), das helle Feld am Körper hat dieselbe Breite an der Brust (0.27, nach unten bis 0.62) und endet oben bei el 38 (sonst bleibt ein heller Fleck hinter dem Hals), der Streifen geht oben in die Kinnfläche über. Streifen-Raster 6x44 wie die Röhre, Abstand 1.024 und oben bis 1.06 (`sm(0.65,0.95,tt)`), sonst stechen grüne Striche durch. Ca. 34.800 Dreiecke. **Runde 3 (Nisi, 20.12. 18:50: Beine knubbelig, Kante der hellen Front gerader, Schlafhals tiefer):** Beine sind gerade Säulen mit fast gleichem Radius (0.2 bis 0.235, vorher dick-dünn-dick mit Knubbel an der Schulter), Oberende tief im Körper. Die helle Front ist unten fast die ganze Halsvorderseite (1.45 rad, passt zum Körperfeld `wx` 0.46) und wird gleichmäßig schmaler bis 0.85 rad bei tt 0.75, am Kopf wieder breit (Kinn): so läuft die Kante gerade vom Kinn bis zum Vorderbein-Ansatz. **Schlafen:** Brachiosaurus steht NICHT mehr in `artVon` (art null). Der Hals liegt als eigene `zug`-Röhre flach am Boden (`tief+0.3`, leicht seitlich), der Kopf ruht davor (`kopfS` mit Mitte `[0.3,tief+0.52,2.22]`), ohne `hals`/`ab`. `tief` steht jetzt vor dem Hals im Zweig. Wer die Schlafpose ändert: beides (Halsröhre und Kopfmitte) zusammen anfassen. `PETS`-Eintrag heißt jetzt `Brachiosaurus`, Spielstände speichern Indizes, nichts geht verloren. Die Wächter-Zeilen mit T-Rex (`gd:'trex'`) sind unverändert. **Runde 4 (Nisi 20.12. 19:01, nach Gemini-Screenshots: Stehform perfekt, nur das Helle ändern; Schlafen: Rücken grün mit Punkten, Schwanz knickt):** Helles stehend = ein durchgehender Latz: Halsstreifen und Körperfeld sind an der Naht gleich breit (halbe Breite 0.33, Streifen `hw=0.33-0.13*sm(0.15,0.65,tt)` über `asin(hw/R0)`, am Kinn auf 1.5 rad aufgeweitet `kf`), das Körperfeld wird nach unten fließend breiter (`wx=0.33+0.3*sm(28,-30,el)`). Vorher stand der Streifen (±0.357) gegen das Körperfeld (0.46) = Stufe (Achtung: in der `haut`-Zeile gibt es schon ein `f`, neue Namen vergeben!). Schlafen: Körperfeld nur auf der Unterseite (`SCHLAF`: Obergrenze el -25, `wx` 0.5), der liegende Hals bekommt ein schmales helles Unterband (`haut` entlang `NS`, ±0.95 rad, zum Kinn breiter), der Schwanz wird beim Schlafen als eigene glatte `zug`-Röhre auf dem Boden gebaut (`SCHLAF`-Zweig vor `schwanzTeil`) statt über `schwanzAb` verbogen (das knickte die Röhre und zerschnitt den hellen Streifen); wer die Schwanzform ändert, passt beide Pfade (`SW` stehend, Punkteliste im `SCHLAF`-Zweig) an. Boden beim Schlafen -0.029, ca. 34.850 Dreiecke.
  - **Glühgecko (Runde 2):** soll "von innen brennen". Haut dunkelbraun `0x8c5639` (nicht dunkler: unter Helligkeit 0.12 zeichnet `einkuscheln` die Schlaf-Lidbögen weiß!), Bauch/Kinn warm leuchtend (`hell`, Emissive 0.55). Jeder Glutfleck besteht aus vier flachen Schichten übereinander: Lichthof (durchsichtig, `halo`), Ring, Mitte, gelbweißer Kern (Helfer `bsp(az,el,ra,re)`, Lift 0.010/0.014/0.018/0.022). 12 große Flecken auf Rücken und Flanken, 5 kleine Kerne, an den Flanken ein Lichthof-Band, der Bauch schimmert durch, 3 Flecken je Kopfseite, 6 Flecken auf dem Schwanz als **aufgemalte Flächen direkt auf der Röhre** (`tspot`, Polarraster 6x18, Radius der Röhre über `rad(t)` = gleiche Hermite-Kurve wie `sweep`, damit nichts in der Röhre versinkt; flache Kugeln waren zur Seite hin im Schwanz verschluckt). Die Schwanzwurzel liegt tief und hinten (`T` ab y 0.55, z -0.78), sonst lag sie auf dem Rücken und deckte die hinteren Flecken zu. Kein Leuchten um die Figur herum (Nisi mag keine Leuchtblasen). **Dreiecke:** `fleck` hat jetzt einstellbare Auflösung (`FLN`/`FLM`, Standard 8/36 = 576 Dreiecke pro Fleck); der Gecko nutzt 4/14, sonst waren es über 90.000. Schwanzflecken und Zehenpolster nutzen die grobe Kugel `NEU._lo`. Ca. 40.400 Dreiecke.
  - **Funken (nur Gecko):** 12 kleine Funkelsternchen (Sprites aus dem Glitzer-System `glintMat`, `g.userData.spark`) in Orange, Gelb und Weiß steigen über dem Rücken auf und blinken auf; Block vor `einkuscheln` in `makePet`. Neu im Update (`petsUpdate`): `d.up` = Auftrieb pro Sekunde, `d.pos` = eigene Startposition (sonst `glintPos`). Bei einer Mutation teilen sie sich die Gruppe mit dem Fusion-Glitzer. Im Test (`ek.py`, ohne Spielschleife) sind sie unsichtbar (Skalierung 0.001), zum Ansehen `/home/claude/work/ek3.py nah` (setzt sie mitten ins Blinken; Skript liegt nicht im Repo).
  - **Schlafen:** Der Kopf senkt sich nur, wenn der Name in `artVon` bei `'dino'` steht (Echse, Feuersalamander, Glühgecko, ...). Neue Dino-Tiere dort eintragen, sonst bleibt der Kopf oben (wie beim ersten Gecko). Zehenpolster brauchen `userData.fest=1`, sonst bleiben sie beim Kopfsenken am Boden zurück.
  - Handy nicht getestet. Bei Ruckeln: beim Brachiosaurus die `zug`-Raster (Hals 20x40, Schwanz 18x44) verkleinern, beim Gecko Lichthöfe (`halo`) weglassen.
- **Kapuzineräffchen** (20.12. 23:15, Steffis Claude, **genau nach Nisis Zielbild** (KI-Bild schräg + seitlich), von Steffi/Nisi abgenommen: "perfekt"): komplett neu in `NEU['Kapuzineräffchen']`, `PETS`-Farben `[0x47312a,0xf3e5c8]`, `t:'sit'`/`neu:1`, nicht in `SITZER`. Vierbeiner, schokobraun (`braun`), Rumpf lang und flach (Ellipsoid + Brust + Hinterteil), Beine als `kegel` (`LEG`), alles ein `netz` (Raster 0.042). Kopf: Kugel `HR [0.7,0.68,0.66]` mit Pausbacken (`ell` an den Wangen) und vorstehender Schnauze. **Gesicht zweifarbig** (Felder in Kopfkoordinaten u/v/w): Creme-Maske (Ellipse, oben `kante` mit brauner Spitze zwischen den Augen, hinten bis vor das Ohr mit Fellzacken unten, `tri`), darin Pfirsich (`sch`) = Augenflecken + Schnauze + Brücke. Augen von Hand: große **ovale** `eyeM`-Ellipsoide (0.3 x 0.37, Drehung `'YXZ'` nach der Kopfnormale `kopfN`), Lichtpunkte auf der Augenoberfläche (`hl`). Beim Schlafen macht `einkuscheln` daraus Lidbögen. Nase von Hand (rosabraun, heller Glanz statt `hiM`), breiter ω-Mund (`linie`), große Bäckchen. Ohren `rund` (b seitlich mittig `[0.6,Hy-0.3,Hz-0.26]`, `dreh` 0.35, sonst wirkt das hintere Ohr in Schrägansicht wie ein Katzenohr). Heller Kehl-/Brustlatz (`latz`, zackig) und Bauchstreifen. Hände/Füße: eigenes `netz` je Pfote (`pfote`, Raster 0.03), flach mit 4 Fingern + Daumen, dunkle Fellmanschette mit Zackenrand (Farbfeld). Schwanz `zug`: nach hinten, hoch, oben Haken nach hinten. Schlafen: Bauch am Boden, Kinn auf den Händen, Schwanz im Bogen ums Tier, `SCHLAF.tief` 0. Ca. 40.600 Dreiecke. Verworfen (Steffi/Nisi): die fast schwarze Version mit Kapuze und Schulter-Latz (nach Steffis erstem Bild) und alle Vorgänger (Backenfell-Flügel, Krause).
- **Schwan** (20.12. 23:35, Steffis Claude, **genau nach Steffis Zielbild** (4 Ansichten), Runde 2 von Steffi abgenommen: "mach hoch"): komplett neu in `NEU['Schwan']` (`t:'bird'`, `neu:1`, steht in `WATERN`). Körper, S-Hals (Catmull-Rom `NP`, 12 `kegel`, unten dick 0.34), Kopf und Flügel-Grundform (`fl`) sind ein `netz` (Raster 0.04, weiß `0xffffff`). Kopf in eigenem Rahmen (`Hc`, `F`, `U`, `Rt`, `HL`/`HW`), damit dieselben Teile stehend (Blick nach vorn) und schlafend (Kopf rückwärts auf dem Rücken) passen. Schwarzer Zügel vom Schnabelansatz zum Auge als Farbfeld (`zuegel`, nur oben/seitlich, `(b+0.075)`) plus kleiner schwarzer Höcker (`hoeck`). **Schnabel:** eigenes `netz` (Raster 0.014), flacher spitzer Keil (`schn`: Breite/Höhe laufen mit `pow(1-q,0.75/0.6)` zu, leichter Bogen nach unten), Ansatz `B0` tief im Kopf (sonst Ring/"Klopapierrolle", Steffi), Nasenlöcher als Farbfeld, dunkle Spitze. Augen von Hand (`kp` auf dem Kopf-Ellipsoid 0.29/0.31/0.35, `'YXZ'`), schlafend eigene Lidbögen. **Federkleid:** pro Flügel drei Reihen flacher Federblätter (`ROWS`: Deckfedern, Armschwingen, Handschwingen), jede Feder ein eigenes Gitter (9x6, oben gewölbt, unten flach), liegt auf dem Höhenfeld `WX(y,z)` der Flügelform, Ansatz 0.012 versenkt, Spitze hebt sich (`lift`), alle Federn einer Seite in einer Geometrie. Verworfen: Federn als SDF-Schindeln im `netz` (sahen wie Kissen/Kugeln aus, dünne Ansätze gaben Löcher und Splitter). Schwanz: 3 flache Federspitzen. Beine `zug` grau, Schwimmfüße eigenes `netz` (3 Zehen + Haut mit Wellenrand). Schlafen: sitzt am Boden, Hals im Bogen, Kopf rückwärts auf dem Rücken, Füßchen vorn, `SCHLAF.tief` 0. Ca. 41.000 Dreiecke.
- **Pfauenspinne** (20.12. 22:50, Steffis Claude, **genau nach Steffis Zielbild** (KI-Bild, 4 Ansichten), von Steffi abgenommen: "das absolut perfekteste"): komplett neu in `NEU['Pfauenspinne']`, `PETS`-Farben jetzt `[0x3aa9a2,0x8a6fe0]`. Kopf, braune Kieferchen und cremefarbene Taster mit Fäustlingen sind ein `netz` (Raster 0.043, Felder: Taster creme, Kiefer braun, orange Kappe mit türkisem Mittelstreifen). Augen von Hand (`auge`, Stelle über `aufK` auf dem Kopf-Ellipsoid, Drehung mit Reihenfolge `'YXZ'`, sonst stehen die seitlichen Augen als schwarze Nadel ab): zwei große (0.35, braunem Ring, zwei Lichter), zwei kleine (0.14, grobe Kugel `NEU._lo`). Beim Schlafen gibt es keine großen Augen, sondern eigene Lidbögen (`zug` auf dem Kopf); einkuscheln würde aus 0.35er Augen einen breiten "Schnurrbart" machen. Die kleinen bleiben offen (wie im Zielbild), ihre Lichter sind `0xfefefe` statt `hiM`, sonst entfernt einkuscheln sie. Blütenkranz: eigenes `netz` (Raster 0.018) aus Gänseblümchen (5 flache Blätter, Dicke mind. 0.019, dünner gibt schwarze Splitter), Beeren und Blättchen, Farben über "welches Teil ist am nächsten". Hinterleib = ein `A('s')`. Fächer: 11 pralle Federn, eigener Röhrenbau ohne Naht (Gitter 26x22, Normalen über `computeVertexNormals` mit geschlossenem Ring, alle Federn in EINEM `faerben`-Aufruf; `schale` gab an der Naht dunkle Linien). Feder-Muster: Rand türkis, Kern lila, heller Mittelstrich, Pfauenauge Gold/Türkis/Blau/Dunkelblau. Beine: `sweep` mit Farbringen (`cut`/`cc`: Ansatz türkis, dann creme-braun, Spitze braun), vorderes Paar hoch. Schlafen: Kopf tief, Fächer nach hinten gelegt (`be` 1.02, Drehpunkt höher, sonst steckt er im Hinterleib), Beine flach, `SCHLAF.tief` 0. Ca. 50.000 Dreiecke (Fächer ca. 20.000). Handy nicht getestet; wenn es ruckelt: Feder-Gitter auf 22x18. Verworfen (Steffi): die Variante nach dem echten Foto (braun, Fellsträhnen, blauer Fächer mit Flausche-Rand) und davor die Regenbogen/Pfauenfedern/Sonne-Platten.
- **Krabbe** (20.12. 22:10, Steffis Claude, von Steffi/Nisi abgenommen, Zangen-Variante 1 "zackig" gewählt): komplett neu in `NEU['Krabbe']`, Variante B (Kulleraugen auf Stielen, Variante A mit Augen im Panzer ist raus). Panzer als `ell`, bauchhell (`creme`), helle Punkte (`punkt`), drei Beine je Seite und schlanke Arme als `kegel`-Kette in einem `netz` (Raster 0.05), Zangen als eigenes feineres `netz` je Seite (Raster 0.034, Funktion `zange`): runde Hand, oberer und unterer Finger mit Spalt, 4 kleine Zähnchen, helle Spitzen. Schlafen: Körper tief, Augen als Lidbögen, Scheren vorn abgelegt. Ca. 31.800 Dreiecke, `VIS_STD` 0.65. Verworfen: Variante "wie echt" (flache Hand, dunkle Spitzen, eine Schere größer: Zähne wirkten unruhig) und "Kuschel-Fäustlinge" (sehen nicht nach Zange aus); dicke Arme/Hände waren Nisi zu globig. Handy nicht getestet.
- **Hermelin** (20.12. 21:10, Steffis Claude, Form nach Nisis nicht hochgeladenem Entwurf, von Steffi abgenommen: "süß"): komplett neu in `NEU['Hermelin']`, steht **nicht mehr in `SITZER`** (Schlafpose selbst gebaut, art null), `t:'sit'`/`neu:1` bleiben. Ein `netz` (Raster 0.05, ca. 25.700 Dreiecke): aufrecht, Hüfte, Brust, Hals, Kopf mit runden Pausbacken (`ell` an der Wange) und je einem weichen Fellzipfel (`TUF`/`ruffD`, ein Flügel; drei Fuchs-Flügel sahen am schmalen Kopf wie Kiemen aus), Schnauze, Oberschenkel, Hinterfüße. Schwanz im Netz als Kegelkette entlang `TS` (Catmull-Rom), buschig zur Spitze, schwarz ab t 0.72 (stetiges t aus der Projektion, sonst Treppenkante). Heller Latz (`creme` 0xfff4e6) in einem Stück vom Mund bis zum Bauch. Ärmchen sind eigene `zug`-Röhren aus der Schulter mit Pfötchen vor der Brust (Steffi: vorher angewachsen). Gesicht: `augen` es 0.95, Nase `NEU._nase`, Mund als kleines w aus drei `linie`, Schnurrhaar-Pünktchen, Ohren `rund` weiß mit rosa Innenseite. **Schlafen:** eingerollt, Rumpf als Kegelbogen um (0,-0.3), Kopf vorn (`Hy` 0.48, `Hz` 0.42), Kinn auf der schwarzen Schwanzspitze, zwei Vorderpfötchen vorn, `SCHLAF.tief` 0. Verworfen: Haarbüschel oben (wirkte wie Krönchen). Nisis eigener Hermelin-Entwurf soll nicht mehr hochgeladen werden (sonst Überschreiben).
- Gruppe 7 ist nicht angefangen, aus Gruppe 3 fehlen Meganeura und Galaxie-Schmetterling. Steffi wünscht sich alle übrigen im Stil der Pfauenspinne (nach Zielbild, 20.12. 22:54); Kapuzineräffchen und Schwan sind neu gemacht (Gruppe 4 fertig). Übrig: Meganeura, Galaxie-Schmetterling, Roboter, Kugelfisch, Rochen. Bekannte Schwächen laut Einschätzung vom 20.12. (Glühgecko, Brachiosaurus und Rußmännchen sind inzwischen überarbeitet): Meganeura mit Flügellinien, Schneeleopard flacher Rattenkopf, Schwan mit zu kurzem Hals (wirkt wie Gans), Krabbe mit Stäbchenaugen und -beinen. Am stärksten schon: Roboter (Kapuzineräffchen ist jetzt neu gebaut).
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

**Boden-Messung beim Schlafen:** `g.userData.tief` ist der Betrag, um den das Spiel das ganze Tier absenkt. Der tiefste Punkt liegt in der Schlafpose bei `miny - tief` (das muss etwa 0 sein, nicht `miny` allein; die Zahl +0.118 beim Gecko war ohne diesen Abzug gemessen und falsch gedeutet, richtig ist -0.002).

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
- **Tempo:** Im Gehege und auf dem Vorplatz (z > 0) läuft die Figur fest mit `PEN_MS` (seit 20.12. abends 18; 7,5 und 11 waren ihr viel zu langsam, vorher ohne Festwert war es ihr zu schnell; Biom-Basis `moveSpeed` ist 12), unabhängig vom Speed-Wert. In den Biomen gilt weiter `moveSpeed`. `Pl.ms(true)` liefert immer das Biom-Tempo (für die HUD-Anzeige).
- **Vogelbaum:** Das Antrittsbrett vor der Wurzeltreppe ist weg (`VD.EIN` jetzt kurz vor der ersten Stufe). Das Geländer oben am Treppenende (Block in `vTreppe`) wurde am 21.12. auf Steffis Wunsch neu gesetzt (siehe Abschnitt "Kleine Änderungen 21.12."); die alte Form (Stand e9279c7, von Nisi abgenommen) steht nur noch in der Git-Geschichte, Nisi sollte sich die neue ansehen. **Laufstreifen der Treppe** (`st.klettern` in `ZB.nest`) läuft über `vTw(t)` (Radius 3.0 statt 3.25) mit `br` 1.45 (Einstieg 1.6): begehbar Radius ca. 2.2 bis 3.7, die Seilpfosten stehen bei 4.07, man läuft nicht mehr durchs Geländer. Bei Änderungen an Treppe oder Geländer beides mitziehen (Test: `klAuf` entlang der Treppe radial abtasten).
- **Verkaufen (Pets, Tab Gehege):** Doppelte Arten (gleiche `pkey`, Mutation egal) stehen oben alphabetisch mit "×N", darunter "Alle anderen" wie bisher.
- **Gehege-Ausbau neu:** 28 Stufen (`PEN_CAP` 8 bis 168, `PENCOST` 150 bis 1,2e13 (12 T), Preis steigt ca. x3 am Anfang, ab Stufe 19 konstant x2,6, vorher x8; letzte Stufe auf Nisis Wunsch teurer gemacht). Ab Stufe 19 (104 Plätze) passt jede Art einmal hinein. Spielstand-Version `penV` 3: alte Stände (`penV` 2, Tabelle `PEN_CAP_V2`) bekommen die kleinste neue Stufe mit mindestens so vielen Plätzen. Die Preise sind über ein grobes Einkommensmodell geschätzt, bitte beim Spielen prüfen und in `PENCOST` nachziehen.
- **Feste Tiergrößen:** `visScale(p)` (Tabelle `VIS_STD`, sonst Klasse BIG 1,4 / MID 1,15 / TINY 0,7 / Standard 0,92, Einhörner 1,3) bestimmt allein, wie groß ein Tier gebaut wird. `p.size` und `p.kg` (Zufallsgewicht, Fusion) ändern nur Text und Einkommen, nie das Aussehen. `petSize` bleibt die grobe Klasse für Plätze/Spots (`max`, `klein`). Neue Tiere brauchen einen Eintrag in `VIS_STD`, sonst gilt die Klassengröße.
- **Erledigt:** "Unsichtbare Wand" vor den Biomen: im Test nie nachstellbar, nach dem Gehege-Umbau laut Nisi (20.12.) nicht mehr da. Nachts sperrt `isNight` bewusst bei z < 0 (lila Fläche). Falls sie wiederkommt: Position der Figur und Tageszeit erfragen.

## Wüste neu (20.12. abends, auf Steffis Wunsch, Handy-Test offen)
**Was:** Die alte Wüste hinten links (Sphinx, Pyramiden, Canyon, Dschinn, Wunderlampe, Laternen, Oase) ist komplett raus. An ihrer Stelle liegt eine kleine neue Wüste **neben dem Bergsee, links davon** (Mitte x 40, z 18, Zone-Id weiter `oase`, Name im Spiel "Wüste"). Steffis Wünsche: nur **eine** Pyramide, nicht groß; Sand geht **ohne Gras** bis zum Sand des Sees; Korb mit Schlange (Flöte spielen) neben der Pyramide; 2 Palmen mit Hängematte und eine kleine Oase (nicht direkt am See); weich, fein und detailliert wie Dschungel, Vogelbaum und Wald. Das kantige, pixelige erste Design ist verworfen (nicht wieder einbauen).
- **Zone:** `WWZ={x:40,z:18,s:1.4,dw:21,dh:20}`, steht in `L.neu` (eigener Seed `SEEDNEU.oase` 2024, wie Bergsee). Die alte `oase` ist in `L.zones` ein Geist (`weg:1`, `SRSKIP.oase:0`, die 41 alten Feststoffe stehen in `GEISTSOL`). Dort (x -118..-75, z 7..73) ist jetzt einfach Wiese ohne Deko. `imWue(x,z)` ist in `imBS` eingehängt: die Wiesendeko wird dort nur gewürfelt, nicht gepflanzt (Würfelstand bleibt gleich). `ZMETA.oase={bio:[2]}` (Tiere der Wüsten-Biome, Heimat `oase`), `ZTOP.oase` 6.4.
- **Daten:** `WUD` (Pyramide `pyr`, Oase `oase`, Korb `korb`, Hängematte `hm` mit zwei Palmen A/B, kleine Palmen `palmen`, Dünen, Kakteen, Felsen). Koordinaten in `WUD` sind **Weltkoordinaten**, die Teile im Zonen-Baum sind zonen-lokal (Welt = Zone + lokal*1.4). `wuBau` baut eine Gruppe `W` (Position `-ox/S`, Skala `1/S`), in der Weltkoordinaten direkt gehen.
- **Sand:** `wuSand` (Netz 0.4 m, **`weich`**), Strandfarbe `WU_SAND.strand` läuft Richtung See; die Seekante (`zwall` in `ZB.teich`, neuer 6. Parameter `post`) wird über `wuStrand` ebenfalls sandfarben, damit kein Grasstreifen zwischen Wüste und See bleibt. **Dünen höchstens ca. 0.3 m**, sonst macht `fest()` sie zur Wand.
- **Pyramide:** `wuPyr`, weiche Form aus `hairMesh` (SDF), goldene Spitze, Türnische, flache Stufenplatten, Geröll. Feststoff über `Hw.sol`. Keine Tür-Portale und keine Sphinx (Nisi/Steffi: "protzig").
- **Oase/Hängematte:** Teich über `zteich` (mit kurz gesetztem `OASE.teich`) und `st.wasser`, Seerosen, Schilf, Steine. Hängematte wie früher (`st.anim` art `matte`, Spot `hm`, Sitzen und Hinlegen getestet). Palmen: Stämme aus `palme()` fest, **Kronen als `st.anim` art `laub`** (durchsichtig, wenn sie die Figur verdecken) mit neuem Schalter `merge:1` (die Krone wird beim Anlegen per `mergeGroup` zusammengefasst, sonst sind es ca. 1700 Einzelteile = 1700 Draw-Calls; für andere `laub`-Einträge unverändert).
- **Korb und Flöte:** `WC.schl` (Lage im Zonen-Raum), `WUE` ist auf Schlange und Flöte geschrumpft (`stWueste`, `wueAct` nur Flöte in 3.6 m Umkreis, `wueUpdate`). Teppich und Töpfe stehen davor. Getestet: Flöte spielen, Schlange kommt heraus, Aufhören.
- **Pflanzen:** `wuAgave`, `wuAloe`, `wuOpuntia`, `wuSukkulente`, `wuStrauch` (olivfarbene `zlaub`-Büsche, klein), `wuGras`, `wuTopf`, `wuTeppich`, `wuTotholz`, `wuFels` (Sandstein in Schichten), Saguaros (`zsaguaro`), Kugelkakteen. Streudeko mit eigenem Zufall `wuRnd(515)` (`n<96`). Bei Handy-Rucklern zuerst `n` und die Kiesel senken.
- **Raus (nicht wieder einbauen):** Sphinx (`wSphinx`), Rätsel (`RAETSEL`, `sphHtml`, `S.sph`-Rätsel), Dschinn und Wunderlampe (`wDschinn`, `WUENSCH`, `dsch*`), Laternen (`wueLaterne`, `latStart`), Canyon, `reachB`, `giveEgg`. `S.sph` und `S.lampe` bleiben nur für alte Spielstände im Spielstand. **Folge:** Der Pharaonen-Look (`S.sph.look`) und das goldene Sphinx-Kätzchen lassen sich nicht mehr freischalten (alte Stände behalten den Hut). Die Korbschaukel-Spots (`KB`) gibt es nur noch im Dschungel.
- **Tests:** Zaun (Geometrie nur in x 27.5..55.2, z ab 4.2, Kronen ab x 25.3 und z ab 21.2, also nicht über Zaun und Laufband), `ek.py pruefen` sauber, alle Arten 1500 Bilder Tag und Nacht (siehe unten), Hängematte, Flöte.
- **Nebenbei (20.12. abends, ?v=29 plus danach):** Schaukel im See: Tiere sitzen auf dem Brett (nicht mit dem Kopf durch), andere Schwimmer halten 2.4 m Abstand (`wasserPet`: `gera`, Sperre `SPIEL.dev.sw_see`). Insel: Pilze (`aufTramp`) federn, sonst fest (`fest:1`-Scheiben), die Figur hüpft nicht mehr dauernd. Seekante im Westen um 4 m nach innen (`bsF0`/`bsF`, roter Strich von Steffi), dort wächst die Wüste an.

- **Runde 2 (20.12. 22:30, Steffis Liste nach dem ersten Test, noch nicht abgenommen):** Neues Layout (Weltkoordinaten in `WUD`): Pyramide größer (`b` 10.4, `h` 6.8) in der Nordwest-Ecke bei (35.6, 10.8) mit Abstand zu Zaun und Laufband, Korb mit Schlange östlich davon (44.8, 11.2), Hängematte **östlich** (Palmen (47.4,18.2) und (48.0,27.2), jetzt ca. 9 m auseinander: bei 6,6 m war das Tuch zu kurz und die Figur lag nicht richtig), Oase **westlich/südlich** (34.4, 23.8) mit nur einer kleinen Palme (38.8, 21.2). Insgesamt nur 3 Palmen. **Raus (nicht wieder einbauen):** Blumen und Büsche (`wuStrauch`, Blumenzweig im Streuer, Aloe-Blüten), Steintürme/Sandsteinfelsen (`wuFels`, `WUD.felsen`), die alten Palmen/Kakteen `wPalme`, `zsaguaro`, `zkugel`, `zrippe`. **Neu:** `wuPalme(g,x,z,h,lean,teil)` ('stamm' geringelter Stamm mit Narben und Krone-Schaft, 'krone' = 4 Etagen `zfrond` wie die Dschungel-Palmen, plus Datteln), `wuRohr` (gerippte Kaktusröhre mit Stachelbüscheln), `wuSaguaro`, `wuKugel` (Kugelkaktus mit Blüten und Ablegern). Kakteenblüten und Opuntienfrüchte bleiben, Seerosen und Schilf im Teich auch. Palmenkronen sind `st.anim` art `laub` mit neuem Schalter `merge:1` (Krone wird per `mergeGroup` zusammengefasst: 1702 auf 73 Netze im Gebiet). `rundStart`: `oase` kommt in der Route nach `wald` (liegt jetzt bei x 40). Geprüft: `ek.py pruefen` sauber, 99 Arten 1500 Bilder Tag und Nacht ohne Fehler/NaN, Hängematte (sitzen/liegen/aufstehen), Flöte, Gebietsgeometrie bleibt vor Zaun und Laufband. **Roter Ball (Spielspot `bo`, `art:'ball'`) und seine zwei `play`-Spots sind raus** (Steffi 22:35, nicht wieder einbauen). **Hochgeladen als ?v=30 (20.12. abends, Steffi: "lad alles hoch").** Handy-Test offen (Wüste hat ca. 200.000 Dreiecke, Streudeko `n<88`, bei Rucklern zuerst senken).

## Schneeland neu (20.12. abends, auf Nisis Wunsch, von ihr abgenommen, Handy-Test offen)
- Neues Gebiet `schnee` in `L.neu` (eigener Seed `SEEDNEU.schnee` 5309), Builder `ZB.schnee`, neben der Einhornwiese rechts im Gehege. Konstanten `SN` (Lage x 47, z 85.3) und `SNP` (Umriss `rb` mit zwei Eck-Blobs `e`, Gitter `snGelaende` asymmetrisch `X0/Z0`, Loch `loch`, Iglu `ig`, Bänke, Schneemänner, Laternen). Zonen-Koordinaten lokal, Welt = (SN.x+x, SN.z+z). Deko der Wiese dort nur gewürfelt (`imSN`). Die Geister-Zone `iglu` in `L.zones` bleibt stehen. Varianten B/C sind raus.
- Eisfläche zum Schlittschuhlaufen (`SKT`/`ICE`/`SNFX`), Loch am Ostufer (altes Aussehen, 1.25 mal größer), Pinguine angeln dort (nur Pinguine aus den Eiern). Gehegetempo `PEN_MS` 18.
- Iglu: Kuppel R 6.0 aus Kissen-Blöcken (`schBlock`, mit "Fugenboden", der die Spalten schließt), Türausschnitt als Ellipse (`schIgluGe`), Tunnel beginnt bei `igFE-4.8` (sonst Loch oben), `igFE=R*0.74+3.6`. Mittelpunkt ist so verschoben, dass der Eingang an der alten Stelle bleibt. Schalen aus `st.anim` sind nicht fest, darum `H.sol`-Ringe. Innen Sitzecke und Schlafplätze.
- Schneemänner (`schMann`) schauen per `atan2` zum See, Schlittschuhe (`schSchuh`) aus `zkr`, Bänke mit Schneekappe, hintere Bank mit Kissen (`schKissen`, Polster mit Keder, Knopf, Quasten). **Stolperfalle:** `zkr`/`wm` drehen Formen zufällig um die Hochachse. Lange, schmale Teile (Schnee auf der Lehne) deshalb mit `wm(...,ry=0)` bauen.
- Bäume: Tannen (`tannGe`) und lila Frostbäume gemischt, Abstand zum hinteren Zaun beachten. Neue Bäume nie vor Bank, Schneemänner oder Tür.
- Tests: Zaun-Test `back2` ist 262 (alt 252) wegen eines kleinen Netzes vor dem Zaun (maxz unverändert 106.25). `ek.py pruefen` sauber.

## Archiv (`docs/ARCHIV.md`): was dort steht
Wortlaut unverändert, nichts gelöscht. Alle Abschnitte mit `grep -n "^## " docs/ARCHIV.md`.
- Übergabe-Stand vom 14.12. und alle "Steffis Änderungen" vom 14. und 15.12. (nach Uhrzeit).
- Spielfigur: Zaumzeug, Reiten, Schultern, Haare im Mähnen-Stil, Sattel, Größen, Trails, Elfen und Brunnenwasser.
- Tier-Interaktionen: Schmusen, Füttern, Zuspielen, Spielen untereinander, Baden, Marshmallows, Tier-Menü.
- Gebiete (Bauweise und Details): Einhorn-Wiese, Waldlichtung, Dschungel, Oase, Vogeldorf, Urzeit, Wasser-Bausteine, Weg und Brunnenplatz, Laufband, Märchenbogen, Melodien, Nachtlänge.
- Entfernte Dinge als Vorlage, falls sie wiederkommen sollen (ÜBERHOLT): Adlerberg alt, Adlerpost, Gleitschirm, Schwimmen für die Figur, Schneeland komplett, Fata Morgana. Dazu der Laternen-Bugfix.
- Alte Wunschliste, "Offen" und "Abgehakt" vom 14.12.

## Ranken, Teich, Quellhöhle und Vogelnester am Berg (20.12., auf Steffis Wunsch nach ihrem Bild, hochgeladen, von Steffi abgenommen: "mehr als glücklich", Handy-Test offen)
- **Efeu-Ranken** (`bergRanken(G_,nester)`, `RANKV`): hängen vom Wiesenrand (Wiesenschulter, Punkte mit Grünanteil über grauem Fels) über die Felswand, nicht aus der Wand. Ein Netz aus winzigen Blättern, 1-Dreieck-Stielen und kleinen Blüten in Wiesenfarben (`gruen`), ca. 103.000 Dreiecke (Stand 18:15, vorher 87.000), Bauzeit ca. 0,2 bis 0,3 s. Folgen der Felsfläche über eine Ebene aus den Netzpunkten (Raumraster `GR`, `fit`), kein `bergFin`. An hohen Wänden (Kante über y 8.5, `tall`) breiter, dichter und bis 2-mal länger (ihr Wunsch: lange Wand vorne). Abstand zu den Zäunen: Abbruch bei u oder v unter 1.6. Wasserfall-Streifen und Teich sind ausgespart (`sperr`). Wenn es am Handy hakt: `dicht` hoch, `hoch`/`nied` (Anzahl Vorhänge) runter. Zaun-Test (alle Netze im Streifen x größer 121.4 oder z kleiner 3.1, verglichen mit dem alten Stand): keine neuen Verstöße.
- **Büsche am Rand** (`zlaub`, in `bergRanken`): nur noch auf jeder dritten Vorhang-Mitte ein Busch (Steffi: "bisschen too much", 20.12. 18:15). Nicht in der Nähe der Nester (Radius Nest + 1.9).
- **Rankenfarbe und Ansatz (20.12. 18:15):** Palette `gruen` an die Bergwiese angeglichen (Wiesen-Vertexfarbe ca. linear 0.19/0.53/0.08, die Ranken waren vorher olivfarben und dunkler), die ersten 9 Punkte jeder Ranke bekommen zusätzliche größere Blätter in Wiesenfarben (`capCol`, eigener Zufall `zc`, dadurch bleiben die übrigen Ranken unverändert), damit der Ansatz oben buschiger wirkt und in die Wiese übergeht. `RANKV.schritt` 0.14 (war 0.125, spart Dreiecke). Hohe Wände: Länge `(1+1.0*tall)`.
- **Zusatz-Vorhang** (Block "Zusatz-Vorhang" nach der Vorhang-Schleife): linke Hälfte der langen Wand vorne bei (u 14.8, v 14.9), eigene Kandidatenmenge mit engerer Wasserfall-Sperre (`sperr2`, |w| 2.75 statt 3.2), keine Doppelung mit schon gesetzten Ansätzen (`ALL`), Länge bis fast zum Fuß. Ranken insgesamt jetzt ca. 103.000 Dreiecke (Handy-Test offen). Wenn es hakt: `dicht` hoch, `schritt` hoch, Zusatz-Vorhang weglassen.
- **Quellhöhle dunkler** (in `bergGe`, Farbe wird nach hinten bis 72 % dunkler, Maße wie in `bergFin`: `FB.cs`, `FB.cy`, Ellipsoid 1.5/0.95/1.15) und **kleine Ranken** an der Höhlendecke (Liste mit [w, Versatz s, Länge] am Ende von `bergRanken`; `ranke(...,pre,dunkel)` nimmt einen vorgegebenen Weg, dunkle Farbe, kleinere Blätter).
- **Teich** auf dem mittleren Absatz (`bergTeich`, `BTP`): Wasser über `st.wasser`, Uferwall als Ringnetz (nasse Erde, Erde, Sand, Gras, teils Fels), der **am Rand des Absatzes endet** (`dmax`; nichts ragt über die Kante), Zulauf und Ablauf offen (`btWin`). Steine wie am Einhorn-Fluss: Gruppen aus großem, mittlerem und kleinem Stein, halb eingegraben (`setz`), dazu Kiesel, Moos, Gras, Blümchen, Farn, Schilf, Seerosen. Alles nur dort, wo wirklich Boden ist (`fest`). Das Wasserband (`bsFall`) hört im Teich auf und beginnt hinter dem Teich wieder (`imTeich`), läuft über die Kante des Absatzes.
- **Quellhöhle:** Das Wasserband beginnt jetzt in der Mitte des Lochs (`bsFallWeg`, vorangestellte Punkte `FB.cs`/`FB.cy`) und schwingt aus der Höhle nach unten; oben am Band etwas breiter.
- **Nester als Landeplätze:** `bergDeko` setzt auf dem höchsten Plateau ein großes Nest (Radius 1.4, drei Eier) und bis zu drei kleine (0.95) und gibt sie als `out.nest` zurück. `ZB.berg` legt für jedes ein Spot an (`act:'nest'`, `vogel:1`, `lift:2`, `max:1.35`). `flugStart` lässt Berg-Vögel (`BERGV`) immer in einem Nest landen (zur Not in einem schon besetzten). Test: sechs Berg-Vögel, 9000 Bilder, sie sitzen in den Nestern.

## Bergsee: Berg fest, Höhlen-Ranken, Boot, Schwimmen, Gischt, Insel mit Schaukel (20.12. abends, auf Steffis Wunsch, hochgeladen als ?v=28, Handy-Test offen)
- **Berg ist fest:** `festMerger` nimmt jetzt auch Funktionen als Eintrag. `bergFuell(raster)` (vor `bergGe`) rastert die Berg-Netzpunkte ab y 0.55 in 0.5er-Zellen, füllt die Innenzellen auf (Höhe `min(y,12)*10`) und ist über `festGruppe` registriert. Test: Lücken 0, Flood-Fill von außen erreicht innen nichts, Laufen und Springen (Sprunghöhe 2,5) dringt nicht ein. Wer den Berg umbaut: `s_fest`-Test wiederholen (Lückenkarte plus Flood-Fill).
- **Höhle:** zusätzlich zur Innen-Girlande hängt über dem Loch ein dichter Ranken-Vorhang (12 Ranken, `w` von -1.25 bis 1.25, mittig, nicht an den Seiten; Block "Höhle: ein dichter Ranken-Vorhang" in `bergRanken`). Startpunkt oberhalb des Lochs auf der Fläche mit Grünanteil, Länge bis ans Loch, jede dritte mit Busch am Ansatz. Steffi: 4 Ranken wirkten "platziert", sie wollte es dicht wie bei den anderen.
- **Insel neu** (`BSI`, `bsInsel`, Seed 9200; die alte Ring-Insel und das Segelfloß `bsBoot`/`zbootFloss` sind raus): kleine Wiesenkuppe (`BSI` rx 3.9, rz 3.35, Steffi wollte Platz für 2 rastende Tiere) im Stil des Bergs, Felsrand, Moos, Steine, Blümchen, **schiefe Akazie** (`bsBaum`, Steffis Wahl unter Eiche/Kirschblüte/Akazie; Schirmkrone aus flachen `zlaub`-Polstern (neuer Parameter `flach`), Äste per `zschlauch`, dazu ein tiefer Ast nach Westen/Süden auf Steffis Strich; Trauerweide war ihr zu dicht, man sah Insel und Schaukel nicht; Gruppe um `BSI.lean` gekippt), 3 Schlafplätze (`act:'sleep'`, mind. 2 Tiere gleichzeitig, getestet mit Eichhörnchen) und eine **rustikale Schaukel** (`st.anim` art `schaukel`, key `sw_see`, Brett wie im Dschungel, Seillänge 3.9, 5.2 m vom Stamm, Ast `zschlauch` aus dem Stamm). Sitzhöhe so, dass die Füße ins Wasser schleifen (`seeFx` macht dann Wellenringe und Tropfen). Auf die Insel kommt man per Sprung aus dem Wasser (`H.sol` Radius 3.0 mit `top`). `seeIn` schließt Insel (`d.ins`) und Berg (`d.aus`, `bsImBerg`) aus. Maße und Schwung (Richtung SW-NE, Ausschlag ca. 5 m) mitdenken, wenn dort etwas Neues hinkommt.
- **Ruderboot** (`BOOT`, `zboot`, `bootBau`, `einsteigen`/`aussteigen`/`bootFahr`/`bootFx`): der alte Rumpf aus der letzten Voll-Version (320f2c1), innen geschlossen (kein Wasser im Boot), liegt neben dem Steg (`bsRand(BS.steg,0)` + (4.2, -5.6)). Knopf "Bootfahren" in `findAct` in 8.5 m Nähe, Fahrtempo 7.5, hält Abstand zu Ufer, Berg und Insel (`bootFrei`). Bremst ca. 2 m vor dem Ufer.
- **Schwimmen** (`SCHW`, `schwimmUpdate`, `schwimmBei`): im See (`seeIn`) geht die Figur ins Wasser, Schwimmpose, langsamer (`SCHW.tempo`). `Pl.g.rotation.order` ist dann 'YXZ' (siehe alter Stolperstein). Spritzer und Ringe kommen über `seeTeile()`/`seeFx(dt)` (360 Tropfen als InstancedMesh, 28 Ringe).
- **Gischt** (`bsSchaum`, `bsSchaumMat`, `bsSchaumStreifen`): zarter, weißer, animierter Schaumstreifen an der Wasserlinie des Bergs (Schnitt von `bergGe` mit y 0.18, Überhang des Felsfußes beachtet, Streifen beginnt am Rand des Überhangs) und rund um die Insel. Nur x ≤ 120.2 und z ≥ 4.4, also nie an den Zäunen. Wenn der Berg verändert wird, entsteht die Gischt von selbst neu.
- Geprüft: `ek.py pruefen` sauber, Zaun-Test (Stichprobe schwankt je Lauf um ca. 600 wegen zufälliger Außendeko, ein Lauf war exakt gleich wie der alte Stand), 99 Arten 1500 Bilder Tag und Nacht ohne Fehler/NaN, Vögel landen in den 4 Nestern, Seitenfehler leer.
- Noch offen: Handy-Test (Dreiecke: Ranken ca. 103.000, dazu Gischt, Boot, Weide). Wassertiere schwimmen weiter im See, Tiere benutzen die Insel-Schlafplätze (`sleep`). Boot nur Optik für die Tiere (keine Mitfahrer).
- **Nachtrag (20.12. 19:50, Steffi, hochgeladen als ?v=29, Handy-Test offen):** (1) Steg begehbar: `stegFuell(raster)` (vor `bsSteg`, wie `bergFuell` in `festGruppe` registriert) schreibt Rasterzellen der Höhe 0.6 auf die Fläche des Stegs (x ±1.3, z von `bsRand(BS.steg,0)[1]-8.5` bis +2.0). Figur steigt vom Ufer auf (floorAt 0.6, `c.floor>=0.2` = kein Schwimmen auf dem Steg), am Ende springt man ins Wasser. Das Boot hält Abstand (`festBei`). Wer den Steg verschiebt: `bsSteg` und `stegFuell` zusammen anpassen (Maße L 10.5, B 2.6, y 0.55 stehen in beiden). (2) Gischt viel zarter, wie der Schaum am Ufer: Streifenbreite Berg 0.6, Insel 0.42, im Shader `edge*edge*0.5` plus schwache Bänder (vorher 1.25/0.8 und fast deckend). (3) Insel nochmal größer: `BSI` rx 4.6, rz 4.0, Mittelpunkt 0.9 nach Westen verschoben; Baum, Schlafplätze und Schaukel liegen über `top()` relativ zum alten Mittelpunkt (`BSI.ax` 0.9), bleiben also an ihrer Weltposition. Sprungfläche `H.sol` Radius 3.6.
- **Nachtrag 2 (20.12. 20:30, Steffi nach dem Test von ?v=28, hochgeladen als ?v=29, Handy-Test offen):** (1) Schwimm-Zittern: `schwimmUpdate` nutzt jetzt eine aufsummierte Phase `c.swPh` statt `t*(5+6*moving)`; vorher sprang die Phase bei jeder kleinen Änderung von `c.moving` (t ist groß). (2) Berg ist am Wasserspiegel dicht: `bergFuell` nimmt Netzpunkte ab y 0.1 und setzt jede Fels-Zelle auf mindestens 7 m (`Math.max(70,...)`), sonst schwamm man unter dem Überhang ein Stück in den Berg oder hüpfte von den Ufersteinen (Zellen 1.6 bis 2.5 m, Sprung + 0.75) auf niedrige Felsränder und kletterte hoch. Test (Skripte nicht im Repo): aus dem Wasser Richtung Berg schwimmen, mit und ohne Sprung alle 25 Bilder, aus 100 Startpunkten, Netzhöhe per Raycast prüfen; nur Starts, die schon unter 0.2 m an einer Zelle liegen, kommen durch (alte Regel in `weiche`: wer schon drinsteckt, darf raus; die Regel enger zu machen ließ Sprung-Klettern zu, deshalb unverändert gelassen). (3) Schaukel auf der Insel: Ast-Achse liegt genau durch die Ringmitte (Versatz 0.3 wie die Seile, y = ly+0.06, gleichmäßig dick 0.165 bis 0.175), Ringe enger (`ring:0.56` in `st.anim`, Standard 0.62/0.7 bei den anderen Schaukeln). (4) Schaum wie am Seeufer: `bsSchaumMat` nutzt dieselbe Formel wie der Wasser-Shader (`e=vM-0.09-0.06*sin(...)-(k-0.5)*0.2`, zweite welligere Linie, `GLSL_RAUSCH`/`nz`) plus 40 % Türkis (`uFl` = `WFARBE.blau[1]`), das über die Streifenbreite ausläuft (Berg 1.0, Insel 0.9). Neues Attribut `aM` = Meter ab der Wasserlinie; unter dem Überhang (inneres Stück der Ketten mit `ex`) wird er ausgeblendet (M von -1 bis 0). (5) Ranken am Wasserfall-Loch: nur noch 7 Ranken im Vorhang (bewusst unterschiedlich lang, `fk`-Faktoren, Büsche bei 2 davon) und 8 kleine in der Höhle statt 15 (Nisi: zu viele).

## Kosmos neu + Nordlichter + Tempo (21.12., auf Nisis Wunsch, im Spiel noch nicht abgenommen, Handy-Test offen)
- **Gebiet `kosmos`** in `L.neu` (Seed `SEEDNEU.kosmos` 7777), hinten rechts in der Ecke neben dem Schneeland. `KO` = Lage und Form: Ursprung (105, 89.9), Skala `s` 0.8, gedreht um 180° (`r` -1, `'kosmos'` steht in der Drehliste von `zoneBau`, wie Dschungel und Vogelbaum). `koW(lx,lz)` rechnet lokal in Welt um, **für jede Weltposition im Kosmos benutzen**. Boden = abgerundetes Langoval (`koRho`, Superellipse, Mitte `ex/ez`, Halbachsen `ax/az`), ca. 42 x 34 m, reicht bis ca. 2 m vor die Schneebäume. Wiesendeko dort nur gewürfelt (`imKO` über `koRho`), die Trauerweide der Wiese (`WEIDE`) wird nicht gepflanzt (Würfel bleiben über `GEIST`). Eine noch größere Version (bis z 63) hat Nisi verworfen: "wie vorher".
- **Aufbau (`ZB.kosmos`, Koordinaten lokal):** `KOP` hat Plattform `pl` (Treppe, Bogen mit Sichel, Decke mit Sternkissen, Teleskop, über `st.klettern` begehbar), Nebel-Krater `neb`, Tor `gate`, Mondschaukel `swing`, Krater. Die Plattform steht in der Ecke (Nisis Wunsch: Kuschelecke oben links). Bäume mit leuchtenden Sternen (`koBaum`), Büsche, Pilze, Kristalle. Eigene Laub-Bausteine `koLaub`/`koFarben`, **nicht** `zlaub` (das färbt Grüntöne um). Der Platz mit dem goldenen Stern in der Mitte ist raus (nicht wieder einbauen).
- **Stolperfallen:** `Object3D.lookAt` rechnet in Weltkoordinaten, in Zonen-Gruppen stattdessen `quaternion.setFromUnitVectors`. `-(a)**2` ist ein Syntaxfehler, `-((a)**2)` schreiben. Das Tor ist in Weltgröße gebaut (Untergruppe `gg` mit Skala `1/s`), sonst hängen die Klangstäbe der Figur im Gesicht. Die Klangstäbe selbst baut `stKosmos` in einer Gruppe `gk` am Tor.
- **Spielereien** (Zustand `KOS`, `koAct` liefert die Knöpfe, `koUpdate` läuft am Ende von `spassUpdate`): Sterne gucken (`sterne`: liegt auf der Decke, Kopf zum Bogen, Sternschnuppen häufiger), Sternschnuppen (`koFx`, `koKomet`), Schweben im Nebel-Krater (`schwebStart`, wie früher in der Kuppel, Tiere schweben mit), Mondschaukel (`st.anim` art `schaukel` mit `mond:1`, auch für Tiere), Glockenspiel (`glocken`: Figur steht hinter 8 Klangstäben, schlägt mit der Hand an, kleine Melodie `KOGL.mel`, Glocke aus Sinus-Obertönen in `koGlocke`).
- **Nordlichter** über dem Schneeland: `SNFX.nord` (3 Vorhänge mit Verlaufstextur) in `stSchnee`, Bewegung in `snFx`. **Schlittschuhtempo:** `skateStep` mit `c.ms()*0.85`, `SKT.acc` 2.4.
- **Gehegetempo:** `PEN_MS` 26 (war 22, davor 18).
- **Getestet:** `ek.py pruefen` sauber, alle Kosmos-Tiere ohne Fehler (3600 Bilder), Zaun-Test (nichts über den Zäunen), Wiese und Würfel unverändert (nur das Kosmos-Gebiet unterscheidet sich), Treppe, Sterne gucken, Glockenspiel, Schweben, Mondschaukel mit Test-Skripten durchgespielt (liegen nicht im Repo). Dreiecke: ca. +200.000 gegenüber vorher, Handy nicht getestet. Bei Rucklern zuerst die Sternenbäume und Büsche (`baeume`, Büsche-Liste) abspecken.

## Zauberbaum mit Höhle und Korbschaukel (21.12., auf Steffis Wunsch nach ihrem Zielbild, von Steffi abgenommen ("perfekt", Brauen und Bart Variante A), Handy-Test offen)
- Ersetzt den alten Schaukelbaum zwischen Dschungel und linkem Zaun (`zschaukelbaum` ist gelöscht, `KB` bleibt nur für die gewürfelte Wiese (`beiWeide`), nicht löschen). `ZBM={x:-107.5,z:60,phi:0.35,hang:[10.8,10.0,0.4],len:8.5}`. Das Gesicht schaut nach `phi` (Ost-Südost), `zbLW(lx,lz)` rechnet lokal in Welt um (lokal +z = Gesicht, lokal +x = Schaukel-Ast, lokal -z = Rückseite). Alles steckt direkt in `index.html` (`grep -n "function zauberbaum"`, die Bau-Skizzen lagen in Steffis Arbeitsordner und sind nicht im Repo).
- **Stamm und Gesicht:** `zauberbaum(g)`. Stamm, 7 Wurzeln, 6 Äste, Rindenrippen, Gesicht (Nase, Apfelwangen, Brauenwülste), Höhle (`hoehle`, Bogen 1.2 breit) und der Moos-Unterbau (dicke Stränge `MS` für Brauen, Schnurrbart, Koteletten, Kinn) sind EIN `hairMesh` (Raster 0.16) mit Vertexfarben, die Höhle leuchtet innen warm und ist hinten dunkler. Das Netz wird im Gesicht mit `zbGlaett` (Taubin, 5 Durchläufe, Gesichtsmaske) geglättet: schmale SDF-Rillen unter dem Raster sahen zerknittert aus (Augenlider). Das Moos ist mit `zbBlaetter` aus kleinen Blattkarten beschuppt (Dichte `dens` 170, ein Netz, `weich`). **Augen:** geschlossene lächelnde Bögen als dunkle `zschlauch`-Röhren plus 2 Wimpern, kein Augapfel. **Mund:** dunkel, ohne Zähne. In `f()` wird erst der Mund geschnitten und danach das Moos dazugenommen, damit der Schnurrbart den oberen Mundrand überdeckt (Steffis Beispielbild). Wangen folgen der Oberfläche über `zs(x,y)` je Punkt (sonst ragen sie aus der Silhouette). Nase schlicht, ohne Nasenlöcher ("mehr Baum, weniger Mensch").
- **Verworfen (nicht wieder einbauen):** offene Augen (Variante A mit Augapfel), die goldene Rune zwischen den Brauen, die Eule, Laternen am Boden, Zähne, Brauen/Bart aus feinen Strähnen (`zbHaar`) oder als Mischung, das erste kantige Baumdesign.
- **Fest:** Das Stamm-Netz ist `weich`, fest wird es über `zbFuell` (in der `festGruppe`-Liste wie `bergFuell`): Zellen, in denen das SDF bei y 0.75/1.3/1.9 Holz ist (in Höhlennähe erst ab -0.2, damit die Höhle für Figur r 0.6 und Tiere r 0.55 begehbar bleibt). Kein PSOL-Kreis am Stamm. Alles Deko am Baum (Moos, Ranken, Laternen, Pflanzen, Büsche) ist `weich`. **Stolperfalle:** `mergeGroup` verliert `weich`, danach `userData.weich=1` setzen.
- **Krone:** `zbKroneBau` mit Klumpenliste `ZKR()`, `st.anim` art `laub` mit `merge:1` (wird durchsichtig, wenn sie die Figur verdeckt), Ranken `zbRanken` (Krone und Äste, Höhle klein und dunkel), Nester `zbNest`.
- **Laternen:** 7 am Baum (4 am Ast, 3 in der Krone, verschieden lang), 2 in der Höhle, keine am Boden. Steffi: Laternen, Kissen und Schaukel sind "perfekt", nicht ohne Wunsch ändern.
- **Korbschaukel:** `KORBST` mit art `korb` am Ast (Aufhängung `ZBM.hang`, `len` 8.2, Parameter `yaw` in der korb-Anim), `zkorb` mit gesteppter Matte, `zbKissen` (zwei große Rückenkissen am Rand, zwei kleine, gestreifte Decke). Zwei Spielplätze (`paar:'korb'`) und drei Schlafplätze im Blätterbett der Höhle (`act:'sleep'`) hängen an der Zone `jungle`.
- **Glühwürmchen:** 43 Stück, art `gluehw`, `zbGluehBau`/`zbGlueh(dt)` (läuft in `spielFx`, Liste `SPIEL.gw`).
- **Magische Pflanzen** (Steffis Ideenbild, unserem Stil angepasst): `zbMagie(g)` setzt Leuchtpilze, Laternenblumen, Sternenfarne, Mondkelche und Feen-Pusteblumen (je 2 bis 3 Tausend Dreiecke), dazu Blumen (`zbBlumen3`/`zbBlume`), Gräser, Steine und Büsche. **Vor der Schaukel stehen bewusst wenige** (Steffi: "zu viele"), mehr hinter dem Baum, dort auch Büsche (`zlaub`) und kleine Bäume (`ztree`). Hinter dem Baum auf den Zaun achten: Welt-x = -107.5 + lz*0.9394 + lx*0.3429 muss mit Krone und Büschen größer als -121.4 bleiben (Zaun bei -122).
- Wiese: `imBS` enthält einen Kreis (r 17) um den Baum, dort wird die Deko nur gewürfelt (Würfelstand bleibt gleich).
- **Zahlen:** Baum ca. 244.700 Dreiecke (Stamm-Netz ca. 79.000), Krone 131.740, Bauzeit ca. 0,9 s plus 0,45 s im Test. Wenn es am Handy ruckelt: zuerst Pflanzen und Büsche hinter dem Baum und `dens` der Blätter senken, dann das Raster 0.16 gröber.
- **Getestet:** `ek.py pruefen` sauber, Zaun-Test (nur die zwei alten Funde bei z 78 und 92, nichts vom Baum), Hineinlaufen in die Höhle (Tunnel frei, 3 Schlafplätze frei, Stamm fest), Schaukeln (Ausschlag 0.22), alle 99 Arten 1200 Bilder ohne Fehler und NaN.

## Kleine Änderungen und Fehler (21.12. morgens, auf Steffis Wunsch, noch nicht abgenommen, Handy-Test offen)
- **Fliegenfalle in die Ecke:** `FR` steht jetzt bei x 21.43, z -6.43, yaw -0.75 (Zonen-Koordinaten Dschungel, Welt ca. -117 | 101, ganz hinten links am Zaun). Blätter bleiben im Zaun (Spitzen ca. -120.85 und 105.05). Der neue Feststoff ist `neu:1`, der alte Platz (Zone x 13.6, z -4.6, Welt -106.04 | 98.64, r 1.61) steht als Geist in `GEISTSOL`, damit die Wiesendeko gleich bleibt (Würfelstand und `PSOL` ohne `neu` gegen HEAD geprüft, nur der verschobene Feststoff fehlt). **Füttern:** `fressStart` stellt die Figur nicht mehr 6.4 m weit weg (das hat die Kamera schwenken lassen und sie "wo anders hingesetzt"). Sie bleibt, wo sie steht, nur bei Abstand unter 5.2 m tritt sie bis auf 5.2 m zurück. Getestet mit vier Startpunkten.
- **Vogelbaum, Geländer-Enden (21.12. 06:30, Steffis Zeichnung, noch nicht abgenommen):** Der Pfosten mitten auf dem Steg (`pt(0.5,0.66)`) ist weg. Das innere Seil läuft jetzt von Pfosten 2 (`pl(2.9,0.1)`) schräg zum Ende des Kranzes (Pfosten im Deck bei Winkel `auf-0.55`, Abstand 2.3 von der Deckmitte, Position (-1.71, 0.70)). Das äußere Geländer endet mit dem letzten Pfosten bei t 0.855 (vorher 0.93, der stand im Deck und ragte durchs Holz): `t=0.03+i/8*0.825`, Abstand zum Kranz ca. 0.24. Laufstreifen unverändert. Test: Draufsicht ohne Krone (Meshes mit min-y über 9.6 in der Gegend ausblenden), `ek.py pruefen` sauber.
- **Vogelbaum, Treppenende:** Pfosten stehen jetzt alle auf Holz: zwei an der Außenkante der letzten Stufen (`pl(1.95,0.1)`, `pl(2.9,0.1)`), einer am Steg (`pt(0.5,0.66)`, ÜBERHOLT, seit 21.12. 06:30 steht dort der Pfosten am Kranzende, siehe oben), Seil dazwischen, am Stamm festgeknotet (Block "oben: Geländer an der Innenseite des Treppenendes"). Vorher standen vier Pfosten frei in der Luft (zwei bei Abstand 0 zum Holz, Zickzack-Seil). Laufstreifen zum Nest: `{t:'s',a:vTr(1)+0.25,b:PL,br:1.7}`, also genau so breit wie der Steg (vorher 2.2 ab Radius 3.0, das ragte 0.25 bis 0.5 m in die Luft, daher "man läuft aus dem Seil raus"). Prüfung: Raster-Vergleich Laufflächen gegen Holz (Fläche ohne Holz am Steg von 0.59 auf 0.32 m², der Rest sind die Lücken zwischen den Treppenbrettern), `klAuf`-Karte oben (Kreis r 2.25 plus Steg, nichts darüber hinaus).
- **Wald-Initialen:** das Herz an der großen Eiche trägt jetzt "D & S" (Buchstaben als weiche Röhren, `bu(...)` im Block "Initialen D & S" in `ZB.wald`, links D, Mitte kleines &, rechts S). Ohne Zufallszahlen gebaut. Vorher "N · S" (blockige Balken).
- **Melodien neu (Knopf 🎵):** alle alten (10 Stück, doppelte Namen mit ✨) sind weg, samt `CHO`, `MUS_*`, `note()`, `musSchritt`-Zweigen. Es gibt acht neue in `NM_LIEDER` (Reihenfolge = Menü): **Feenstaub, Mondscheinwiege, Zauberwald, Schlossgarten, Sternschnuppe, Kristallquelle, Kleiner Drache, Gute-Nacht-Märchen**. Alle in C-Dur oder a-Moll, 16 Takte, damit die Pilz-Töne (C E G A) immer passen. Neuer Klang `klavier` in `NM_KLANG`, Lautstärke je Lied über `lau` (Standard 1, Zauberwald 0.7). `melNr` ist jetzt direkt der Index, gespeicherter Index (`ek_melodie`) wird geklemmt. `pilzTon` hat keinen Tonart-Versatz mehr. Neue Melodie: `nmLied({bar,dt,mel,akk,stimme,begleit})`, Takte mit `|`, "E5:2" = Note:Achtel, Akkorde aus `NM_AKK` (ein Akkord oder zwei pro Takt). Test: alle acht parsen und rendern in `OfflineAudioContext` (Lautstärke RMS 8 bis 12,6 vor dem Angleichen).
- **Tiere trommeln allein:** `trAuto(dt)` (aus `trommelUpdate`, wenn die Figur nicht trommelt): alle 80 bis 150 s (erstes Mal nach 20 bis 45 s) kommen zwei freie Äffchen oder Dschungeltiere zu den Djemben (nur tagsüber, Figur höchstens 60 m weg), spielen 28 bis 42 s (`TRO.autoBis`: dann 44 statt 24 von 64 Schritten aktiv) und gehen wieder; mit 60 % tanzt ein drittes dazu. Trommelt die Figur selbst, nimmt `trRufen` die Tiere am Platz einfach mit (wie vorher). Test: 2 Trommler plus 1 Tänzer, 149 Schläge in 45 s.
- **Tiere auf den Pilzen (Einhorn-Wiese):** (1) der alte `bounce`-Spot auf dem ersten Pilz macht bei jeder Landung einen Ton (Folge `[0,2,1,3,2,0]`). (2) neuer Spot `pilzlauf` (`pilzLauf`, `PILZ_MOT`): das Tier hüpft eine kleine Melodie die vier Pilze hinauf und hinunter (jede Landung `pilzTier`), endet immer auf dem ersten Pilz, wartet 3 bis 7 s, nächste Melodie, bis `dur` um ist (nie mitten im Lauf weg: `a.lauf`). Tiere kommen über die normale Spot-Wahl, also nur ab und zu (Einhorn-Wiese hat etwa 13 Spots, nur `p.u`-Tiere wohnen dort). `pilzTier` ist leiser als der Ton der Figur und hängt vom Abstand ab. Test: Einhorn, 28 s, 29 Töne, Positionen auf allen vier Pilzen.

## Urzeit-Gehege raus, Tiere im See verteilen (21.12., auf Steffis Wunsch, noch nicht abgenommen)
- **Urzeit-Spielplatz (Zone `urzeit`, links im gehege bei x ca. -70, z ca. 35) ist weg**, weil sie und Nisi das Gebiet im großen Projekt komplett neu planen. **Nicht angefasst:** die Urzeit-Tiere (Bio 7 in `BIOMES`), das Biom zum Eierklauen, `ZNAME.urzeit`/`ZTOP.urzeit`/`ZMETA.urzeit` (bleiben als Reste stehen) und `RUT`/`rutschOrt`/`rutschPlatz`/der Tier-Akt 'rutsch' (gemeinsam mit der Dschungel-Rutsche).
- Raus: `ZB.urzeit`, `zschlamm`, `zlanghals`, die Dino-Eier (`DINO`, `DNEST`, `stDino`, `dinoFx`, Aufrufe in `stBuild`-Zeile und `stFx`).
- **Geister-Muster (wie beim Bergsee/Schnee/Oase):** `urzeit` steht in der `weg`-Liste, `SRSKIP.urzeit:3` (so viele `sr()`-Zahlen hat die Zone verbraucht, per Probe gemessen), und ihre 8 Feststoffe stehen als `GEISTSOL` (Kommentar "alter Urzeit-Spielplatz"). Dadurch bleibt die gewürfelte Wiesendeko überall gleich, nur im alten Kreis ist jetzt leere Wiese. Draufsicht alt/neu verglichen: nur dieser Kreis ist anders.
- **Neues Gebiet dort bauen:** bei der id das `weg` und den `SRSKIP`-Eintrag entfernen, `ZB.<id>` wieder anlegen, die 8 `GEISTSOL`-Einträge dann stehen lassen oder durch eigene Feststoffe ersetzen. Neue Gebiete besser mit eigenem Seed in `L.neu` (siehe Bergsee) bauen, sonst verschiebt sich die Wiesendeko dahinter.
- Urzeit-Tiere haben kein Zuhause mehr (`stOf` liefert nichts) und laufen frei im Gehege, wie die Schnee-/Vulkan-/Kosmos-Tiere.
- **See, Verteilung der Tiere:** früher drängten sich fast alle in der Mitte (Zufallsziele über den ganzen See: jeder Weg zwischen zwei Zufallspunkten führt durch die Mitte). `pickSee(self)` wählt jetzt 10 Kandidaten **6 bis 17 m von der eigenen Position** (Zufallsgang, bleibt im See) und nimmt den mit dem größten Abstand zu allen anderen Schwimmern und deren Zielen (`min(Abstand,18)` + etwas Zufall). Ohne eigene Position (Erstplatzierung) wie vorher über den ganzen See. Test (alle 99 Arten gesetzt, ca. 27 Schwimmer, 2400 Bilder, Stichprobe alle 2 s): Anteil im inneren Kreis (normierter Radius unter 0.4) 49 % auf 21 %, mittlerer normierter Radius 0.42 auf 0.61. Draufsicht-Vergleich `see_vergleich.jpg` zeigt die Tiere über den ganzen See verteilt, vorher ein Haufen an der Insel. Schwimmen der Figur, Boot, Insel, Schaukel unverändert.
- Geprüft: `ek.py pruefen` sauber, 99 Arten 1200 Bilder ohne Fehler und NaN. Handy-Test offen.

## Vulkan + Urzeit + Moor: das große Projekt (21.12., auf Steffis Wunsch, Rohbau, Feinarbeit 1 und Umbau nach ihrer Zeichnung, NICHT hochgeladen, noch nicht abgenommen, Handy-Test offen)
**ÜBERHOLT (21.12. 16:05): Vulkane, Geysire und heiße Quelle sind komplett raus, siehe Abschnitt "Vulkane, Geysire und Quelle entfernt" ganz unten. Der Text hier steht nur noch als Geschichte da, nichts davon im Code.**
**Wo:** Die leere Wiese oben links im Gehege (Welt x -122..-50, z 2.5..58). Eine Zone `moor` in `L.neu` (Ursprung `UVO` -88|26, Seed `SEEDNEU.moor` 9901, `ZMETA.moor={}` = keine Tier-Heimat, damit niemand dorthin heimgebracht wird). Wiesendeko dort nur gewürfelt (`imUV` in `imBS`). Alles Neue steht vor `function stBuild(){`, Block "Vulkan/Urzeit/Moor". **Wege:** Rampe (`UV.RP`) und Bohlenweg (`UV.BW`) hat Steffi ausdrücklich gewünscht, das ist kein Verstoß gegen "Wege lassen wir weg".
**Aufbau:** Höhenfunktion `uvH(x,z)` (Platte `UV.H1` 3 m, Rampe, zwei Vulkane `UV.V1` groß hinten links und `UV.V2` klein (-89.5|10.5), Quelle `UV.HS` (-97|19.5) auf einer flachen Terrasse (h 0.4) **ohne Steintreppe** (Steffi 21.12. 07:46: Vulkan und Quelle tauschen, Quelle ist oben, Treppe nicht mehr nötig; der Vulkankegel wird an der Quelle flachgedrückt), Teich `UV.TE`, Bach `UV.BACH`, Moor mit Tümpeln `UV.POOLS`, 4. Tümpel = Matschmulde). **Moor** nach Steffis rotem Kreis (`UV.MOOR`, Ellipse mit oben links schräg abgeschnittener Ecke, `uvMoorR`/`uvMoorM`), **Bohlenweg** `UV.BW` als Bogen auf ihrer braunen Linie (Schüssel, die nach Süden hängt, das Wasser liegt innen/nördlich), **Bach** `UV.BACH` von der Südseite des Teichs gerade nach unten (x ca. -71..-68, 3.4 m breit) zum Wasserfall an der Plattenkante und weiter ins Moor (`UV.MB`, Ablauf nach Westen `UV.MB2`, beide über `uvMD` abgefragt). Das Geländegitter reicht bis x -43.5, z 62 (sonst Naht an der Moor-Maske). `uvFarbe` = Vertexfarben, `uvTerrain` baut das Netz (Raster 0.3, `weich`), `uvFuell` schreibt das Höhenraster (Teil von `festMerger`, wie `bergFuell`).
**Fest und Zäune (wichtig):** Die Platte ist 3 m hoch, die Zäune im Raster nur 1.3 m. Darum: in `uvFuell` sind alle Zellen mit cx < -121.5 oder cz < 3.0 eine Wand (255), dazu die letzten 2.5 m der Platte vor den Zäunen (wer von der Ebene herunterspringt, flog sonst mit 26 m/s über den Zaun). Zusätzlich in `moveChar`: wird der Schritt durch `weiche` gebremst, zählt `floorAt` am alten Platz (sonst fiel die Figur an einer Wand durch den Boden). Ab `UV.WALK` (6.2 m) ist alles eine Wand (Vulkankegel). Bohlenweg-Zellen sind mindestens 0.3 m hoch. Test: `E.Pl.pos.set(...)`, Taste 'w', Blickrichtung über `E.setCam(yaw,0.3)`; Zäune links und hinten halten, Rampe und Steintreppe sind begehbar, Bohlenweg läuft man bis zum Ende.
**Gebaut (Feinarbeit 1):** `uvBohlen` (Bohlen, Seile, Laternen, Pfosten im Wasser), `uvStamm` (hohler moosiger Stamm, SDF), `uvQuelle` (Steinring mit Lücke zur Rampe und 4 Findlinge um die heiße Quelle; die alte `uvTreppe` ist raus), `uvToter` (tote Bäume), `uvMatsch` (Suhle), `stUV()` (Wasser, Wasserfall am Bach, Lavabänder, Dampf, Asche-Fünkchen, Glühwürmchen, Matschblasen, `uvFx(dt)` läuft in `stFx`).
**Noch offen:** Urzeit-Grotte mit Nist-/Aussichtsplattform für Flugsaurier, Langhals-Dino mit natürlicher Schwanzrutsche (alter Code: `git show c676a3a:index.html`, `RUT`/`rutschOrt` brauchen einen Höhenversatz für die Platte), Dino-Skelett, Klippenrand (leichte Sägezähne in den Vertexfarben), Tier-Plätze auf der Platte (Tiere laufen noch nicht hinauf: `solidAt` nutzt `festBei(...,0.6,...)`), Zonen-Namen (`ZNAME`/`ZTOP`), Rundflug, Handy-Leistung. Wer das Gebiet in mehrere Zonen (`lava`/`urzeit`/`moor`) teilt: `ZMETA` mit `bio` bringt die Tiere dorthin zurück, das erst mit Tier-Unterstützung auf der Platte.
**Vulkane, Feinarbeit (21.12.):** Form: Rippen und Rinnen in `uvVolc` (Winkel-Sinus, nur an den Flanken). Farbe in `uvFarbe`: Basaltplatten über Voronoi-Zellen (`uvZell`, dunkle Fugen), Braun am Fuß, helle Asche oben, Rotglut an den Lavarinnen. Lava (`stUV`): Bänder mit unregelmäßiger Breite und dunkler Kruste, Lavasee in **beiden** Kratern (Ringe mit Kruste, `disc`). Rauch: 8 graue Sprites pro Krater (`UVFX.smoke`, treiben nach Osten, `uvFx`). Felsbrocken (`zfels`, Block "Vulkane: Felsbrocken" in `ZB.moor` mit eigenem Zufall 7117): Kraterrand, Flanken und Fuß (die am Fuß sind fest, `sol`). Nicht wieder einbauen: Nadelspitzen auf den Gipfeln (siehe Berg A).
**Wände im Raster (21.12.):** Vulkanhänge sind schon ab 1.6 m über der Platte Wand (255, `uvFuell`), nicht erst ab `UV.WALK`; zusätzlich kehrt `moveChar` den Schritt der Figur um, wenn sie in eine 255-Zelle laufen würde (vorher rutschte man an der steilen Flanke in den Berg und dahinter durch den Zaun). Lauftests (Skripte nicht im Repo): Zäune links und hinten laufen/springen, Hang hinein, Rampe, Bohlenweg alle 9 Wegpunkte, alles ok. Auf die Platte kommt man auch per Sprung von unten (Klippe 3 m), das ist harmlos. Zaun-Test (Punkte über y 0.05 mit x < -121.4 oder z < 3.1): 0.
**Vulkangebiet, zweiter Umbau (21.12. 08:37, Steffis Kritik: "nicht wie das Bild, Vulkane zusammenhängend, Geysire schlecht angeordnet, zu roh, Leiter/Eimer/Bank/Bretterboden weg, Boden tot statt grün", noch nicht abgenommen, NICHT hochgeladen):** Der erste Umbau (runde Kissen-Kegel, Leiter, Eimer, Deck) ist komplett überholt. Steffi wünscht **ausdrücklich Geysire** (der alte Vulkan-Umbau mit Geysiren ist bei Nisi durchgefallen, darum Nisi bei der Vorstellung ehrlich darauf hinweisen). Zielbild: ein großes kantiges Massiv aus braun-mauven Felsplatten, Lavarinnen über Stufen in Lavabecken, kleiner zweiter Vulkan an der Flanke, Quelle im Fels.
- **Form:** `UV.V1` (-108.5|13.4, rb 10.6, h 14.5) und `UV.V2` (-97.2|9.8, rb 6.4, h 8.2) überlappen sich = ein Massiv. `uvRb` (gelappter Fuß), `uvCone` (glatter Kegel mit Strebepfeilern), `uvCellP` (polare Voronoi-Zellen: Id, Randabstand, Kippung), `uvRim` (eckige Kraterzähne), `uvVolc`: jede Zelle ist eine schräge Felsplatte (`top` ist auf `V.h*0.95` gedeckelt, sonst ragten Zellen als Nadeln über den Kraterrand), Lavarinne gestuft eingetieft (`uvLavD/uvLavL/uvLavM`, `UV.LAVA`). Kraterboden `V.h*0.78`.
- **Gelände aus zwei Netzen:** `uvTerrain` baut ein grobes Netz A (Raster 0.3, Material `BM`, lässt den Kasten `UVFB` aus) und ein feines Netz B (Raster 0.2 über `UVFB`, Material `uvDetailMat()` = Lambert, Vertexfarben, `flatShading`, Detailtextur `uvDetailTex()` triplanar per `onBeforeCompile`, auf Grün abgeschwächt). Zusammen ca. 55.000 Dreiecke fein. `uvGitter(X0,Z0,d,nx,nz,skip)` ist der Gitter-Helfer.
- **Toter Boden:** `uvTot(x,z)` (Abstand zu Vulkanen, Quelle, Geysirfeld) mischt in `uvFarbe` Asche, Rost, Risse; Farne, runde Felsen und Palmen sind dort weg. `ZB.moor` überspringt Pflanzen bei `uvTot>0.08`.
- **Quelle (`UV.HS` -95.6|20.4, `UV.HS2` -92.2|25.2):** Steinring aus kantigen Brocken (`uvBrocken`), Schwefelkristalle, Schild "Heiße Quelle" (`uvSchild`), zwei Laternenpfosten am Rand. **Leiter, Eimer, Bank, Bretterdeck, Farne sind raus (Steffi, nicht wieder einbauen).**
- **Geysirfeld (`UV.GF` -85.4|11.2, Sinterterrasse):** 3 Geysire (`UV.GEY`, `uvGeysir` = gestufter Travertinkegel) plus 5 Fumarolen (`UV.FUM`, nur Dampf), Schwefel und Rost ringsum. Feststoffe über `sol` (Geysire r*1.4, Fumarolen 0.4). Ausbruch: ruhen, 1.3 s brodeln, 2.2 bis 3 s Strahl (Säulenmesh mit `uvStrahlTex` plus 110 Tropfen), 2.5 s abklingen.
- **Dazu:** Basaltsäulen (`uvSaeulen`, sechseckig, 3 Gruppen), tote verkohlte Bäume (`uvTotbaum`, 8) und umgefallene Stämme (`uvStumpf`, 4), Obsidian-Splitter an den Lavabecken, Felsbrocken auf Kraterrand, Fuß und Aschegrund. Streudeko meidet die Lavarinnen (`uvLavD>2.2` in `frei`).
- **Lava/FX (`stUV`, `uvFx`):** Bänder mit gescrollter Canvas-Textur, Lavasee in jedem Krater, Lavabecken am Ende jedes Stroms (außerhalb des Stromendes, Radius je `P.k`), Rauch aus 12 Wölkchen-Sprites je Krater (`uvPuffTex`), 78 Glutfunken. Handy-Notbremse bei Rucklern: Rauch 12 auf 6, Funken 78 auf 40, feines Netz Raster 0.2 auf 0.25.
- **Tests:** `ek.py pruefen` sauber, Zaun-Test 0/0, Laufen/Springen an Zäunen und Vulkanflanken, Rampe, Bohlenweg (9 Punkte), Weg zum Teich, Geysire und Fumarolen fest, Rampe frei. Dreiecke gesamt ca. +260.000 gegenüber HEAD (Handy-Test offen).
- **Runde 3 (21.12. 09:14, Steffis Kritik: "runder, gemütlicher, echter wie Adlerberg/Dschungel/Wald; Vulkane oben 2D-Spitzen; Steine um den Teich wie Kinderzeichnung", noch nicht abgenommen, NICHT hochgeladen):** Überholt sind dadurch: eckige Kraterzähne, `uvBrocken` (Ikosaeder, nur noch als Code da, nicht mehr benutzt), `uvSaeulen` (Basaltsäulen, nicht mehr benutzt), `flatShading` auf dem feinen Netz.
  - **Vulkanform:** `uvVolc` ist jetzt ein Weichzeichner (5 Stichproben, Versatz 0.32) über `uvVolc0` (die alte Funktion): aus den Stufen zwischen den Felsblöcken werden runde Kanten. Die Platten-Zellen enden früher (`ba` bis t 0.74..0.93), der Kegelgipfel ist über `uvCone` abgerundet (letzte 32 Prozent der Höhe, `ue`), Höhenversatz und Kippung der Blöcke nehmen nach oben ab, `V.bo` kleiner (1.1/0.75), Kraterrand glatt (`uvRim` = Summe aus Sinuswellen, `rj` 0.55), Kraterwand weicher (`q=uvS(rc,rc*0.2,d)`), Strebepfeiler oben schwächer. V1 und V2 werden in `uvH` mit der 3er-Norm vereint (`cbrt(a³+b³)`), kein Grat an der Naht. **Stolperfalle:** `uvVolc` kostet jetzt das 5-fache, alles Neue möglichst über `uvH`/Raster abfragen, nicht in Schleifen.
  - **Aussehen:** Feines Netz glatt schattiert (kein `flatShading`), Fugenlinien zwischen den Blöcken heller und breiter (`0.3`), Detailtextur schwächer (Risse 0.5, 44 statt 26 Zellen, auf ebenen Flächen und insgesamt abgeschwächt im Shader).
  - **Steine:** `uvStein(W,L,seed)` baut aus derselben Liste wie früher `uvBrocken` weiche knubbelige Steine mit `zfels` (wie Wald und Bergteich), halb eingegraben (Mittel aus 5 Geländepunkten). `uvStrand(L,Q,winkel,f0,sc,rn,cols)` setzt Steingruppen (groß, mittel, klein, manchmal ein Kiesel) an unregelmäßigen Winkeln mit Lücken statt eines Rings: 9 Gruppen an `HS`, 4 an `HS2`, dazu Kiesel und ein paar trockene Grasbüschel (`zbueschel`). Farben warm: Grau-Braun und Sinter-Creme. Geysire: je 4 weiche Steine, Schwefel als flache gelbe Klümpchen. Kraterrand-Felsen sind raus, Streuung im Aschegrund in Gruppen (16 Gruppen statt 70 Einzelsteine), nicht an steilen Hängen (Gefälle über 0.75 wird übersprungen, sonst schweben die Steine). Obsidian jetzt runde dunkle Steine. Die drei Basaltsäulen-Gruppen sind `uvFelsgruppe` (ein hoher runder Stein plus kleinere). Zweite Laterne an der Quelle bei Winkel 3.55 (stand am Lavabecken).
  - **Getestet:** `ek.py pruefen` sauber, Zaun-Test 0/0, Laufen (Zäune, Flanken, Rampe, Bohlenweg, Quelle, Geysire fest), 99 Arten ohne Fehler und NaN. Handy-Test offen.
## Übergänge Einhorn ↔ Schnee ↔ Kosmos (21.12., auf Nisis Wunsch, im Spiel noch nicht abgenommen)
- **Idee:** Der Boden der drei Gebiete fließt ineinander (rosa → weiß → lila), die grünen Lücken sind zu, ein paar Bäume stehen dazwischen. Gebaut ohne neue Flächen: das **Schnee-Netz** (`snGelaende`) wächst in die Lücken und mischt seine Farbe, das **Kosmos-Netz** (`koBoden`) mischt zum Schnee hin dieselbe Farbe, die Einhorn-Polygone bleiben unverändert.
- **Felder** (Block "Übergänge" vor `snH`, alles in Welt-Koordinaten): `EWUM` = Einhorn-Umriss (aus `ZB.einhorn` herausgezogen, dort `const UM=EWUM`), `uebSdE/uebSdS/uebSdK` = Abstand in Metern zum Rand von Einhorn, Schnee, Kosmos (negativ = drin), `uebX(x,z)` = Abstand zum erweiterten Schnee-Boden (negativ = Boden, Brücken in den Lücken, nie tief in Einhorn `UEB.TE` oder Kosmos `UEB.TK`, nie hinter `UEB.ZMAX` 104.8). Weite der Brücken `UEB.W1/W2`, Farbmischung `UEB.D1` (Rosa im Schnee) und `UEB.B2` (Schnee↔Kosmos).
- **Netze:** `snH(x,z,rbx)` und `snGelaende` nehmen `min(snRb, 1+uebX/28)` als Rand (Schnee-Netz jetzt X0 -37 bis +46, Z0 -27, 52 m tief). Farben als Funktionen: `snFarbe`, `koFarbe`/`koFarbeW`, Mischung `uebFarbeS`/`uebFarbeK` (`uebA2` = Anteil Kosmos). Wer eine der Farben im Schnee oder Kosmos ändert, ändert sie dort, das Gegenstück zieht von selbst mit.
- **Wiesendeko:** `imSN` enthält auch `uebX<2.5` (dort nur gewürfelt, Würfelstand und PSOL unverändert, per Test geprüft). Umrisse `SNP.rb`, `koRho`, `KO` ändern sich dadurch nicht.
- **Bäume** (`UEBB`, `uebBaeume`, am Ende von `ZB.schnee`, Welt-Koordinaten, ohne `rnd`): 2 rosa Blütenbäume (`zlaub` mit Blüten) und 2 Tannen zum Einhorn, 1 Sternenbaum (`koBaum`) und 1 Frostbaum zum Kosmos. Der Frostbaum bei (79.6, 101.0) hatte erst z 102.6 und ragte 0.2 m über den hinteren Zaun: bei neuen Bäumen hinten nach `z+1.34*cr` prüfen (Grenze 105.75).
- **Tests:** `ek.py pruefen` sauber, Zaun-Test (alle Netze, keine neuen Punkte über dem Zaun), Wiese gleich (PSOL ohne `neu` 81 = 81, Draufsicht nur im Übergangsbereich anders), Tiere 3600 Bilder ohne Fehler, Laufen quer durch die Übergänge wie vorher (neue Bäume sind Hindernisse, es bleiben Lücken).

## Eis-Trauerweiden und neue Sternschnuppen (21.12., auf Nisis Wunsch nach ihrem Zielbild, im Spiel noch nicht abgenommen, Handy-Test offen)
- **Zwei Eis-Trauerweiden** (`snWeide(g,H,st,x,z,sd)`, Koordinaten Schnee-lokal, Welt = SN + lokal): **A hinter dem Iglu** (Welt 19.6 | 97.6, ersetzt den rosa Baum und die Tanne von `UEBB`, `UEBB.weide`; z 97.6 statt 99, weil der Vorhang nach Süden (+z) bis ca. 7.5 m ausbaucht und sonst den hinteren Zaun bei 105.75 schneidet), **B oben rechts am Schneerand** (lokal 29.4 | -9.4, ersetzt den Frostbaum `[29.2,-9.4,3.4,2.5]` aus der Frostbaum-Liste in `ZB.schnee`; `nah.push` bleibt, damit die Nachbarn gleich bleiben).
- **Bau:** Nisi fand die erste Version (dicke Eiskuppeln, `weidePlan`/`weideKuppel`/`weideKetten`) zu knubbelig und wollte die Form der vorhandenen Trauerweiden. Jetzt ist die Krone `zfeinweide` (derselbe Baustein wie die grüne und rosa Weide) mit eigener Palette `WEIDE_EIS` (Eisblau, mit Material `WEM`: Lambert, Vertexfarben, beidseitig, leichtes blaues Eigenlicht `emissive 0x2f6f98`, sonst werden Unterseiten wegen der grünen Hemisphärenfarbe grau-grün), h 9.5, br 5.0, N 620, `dick` 1.9. `zfeinweide` hat dafür einen neuen letzten Parameter `frei(px,py,pz)`: Ketten-Punkte, für die er wahr liefert, werden übersprungen (Lücken im Vorhang um die Laternen, Radius 0.9, y 2.0 bis 4.2). Ohne `frei` ändert sich nichts. Krone und Stamm sind ein `st.anim` art `laub` mit `merge:1` (wird durchsichtig, wenn sie die Figur verdeckt), Zufall mit eigenem Seed (`_sd` gesichert und zurückgesetzt). **Fest ist nur der Stamm** (`H.sol(x,z,1.3)`), alles andere `WEICH`: man geht unter der Krone durch.
- **Laternen** (`weideLaterne(g,x,ya,z,len)`): 5 pro Baum, jede hängt an einem eigenen dünnen Ast (`zschlauch`, aus dem Stamm bei y 3.0, schwingt nach außen bis r 3.0 bis 3.4, Spitze bei y 3.6), an der Astspitze ein Goldring, Seil (Länge 0.95/1.1), Knoten, Knauf, sechseckiges Dach mit Schneekappe und Goldband, sechs Goldstreben, durchscheinendes leuchtendes Glas mit hellem Kern, Bodenschale, Kugel, kleiner Stern (`koStarGe`) als Anhänger. Dazu 3 Kristalle (`zkristall`), 7 Wurzeln und Schneehügel am Fuß. **Stolperfalle:** `Object3D.position` ist schreibgeschützt, `Object.assign(mesh,{position:...})` wirft; `.position.set` benutzen.
- Maße: Krone ca. 10 m breit. Bei neuen Positionen Zaun-Test wiederholen (`maxz` muss 105.75 bleiben).
- **Sternschnuppen** (`koKomet`, `koFx`, Erzeugung am Ende von `stKosmos`): Flugbahn flach quer über das Gebiet statt steil nach unten: Mittelpunkt wird aus einem Strahl durch den oberen Bildbereich der Spielkamera gewählt (muss höchstens `KO.R+12` von der Zonenmitte liegen), Höhe 12 bis 26, Sinkflug nur 6 bis 14 Prozent, Tempo 15 bis 21, Dauer 2.4 bis 3.2 s. Gemessen über 60 Flüge: tiefster Punkt 7.9 m. Aussehen: heller Stern (`koStarGe`) mit zwei gegeneinander gedrehten Funkel-Sprites (additiv, `fog:false`), schimmerndes Band (zwei gekreuzte Streifen, Vertexfarben gelb, rosa, lila, schwarz, additiv) und 18 Funkelsternchen je Komet in fünf Farben. Neue Felder je Komet: `h1`, `h2`, `sp`, `ei`, `em`. Standard-Kamera sieht sie nur im oberen Bilddrittel.
- Getestet: `ek.py pruefen` sauber, Zaun-Test (`maxz` 105.75, `maxx` 121.39, keine neuen Punkte über 105.7), Wiese gleich (PSOL 81 = 81), Kosmos-Tiere 3600 Bilder ohne Fehler/NaN, Laufen unter beiden Weiden (Stamm fest, unter der Krone frei). Nachts sind die Sternschnuppen nicht angesehen.

## Kosmos-Finetuning: Mondboden, Plateau, Bäume (21.12., auf Nisis Wunsch nach ihren Bildern, im Spiel noch nicht abgenommen, Handy-Test offen)
- **Mondboden:** `koBoden` (Raster 0.3, Höhe `koH`, Schattierung ins Netz gebacken) mit Kraterfeld `koKrater()` (11 benannte aus `KOP.krater` plus bis zu 92 zufällige, eigener Seed), Kratern mit Rand und Auswurfstrahlen, dazu `koKiesel` (bis 300 flache Steine in EINEM Netz). Grundhöhe 0.13, Kraterböden nie unter 0.02, sonst scheint die grüne Wiese durch. `koFrei(x,z,r)` sagt, wo nichts stehen darf (Plattform, Treppe, Nebel-Krater, Tor, Schaukel, Bäume, Büsche, Pilze, `KOSONST`).
- **Listen oben (vor `koFrei`):** `KOBAUM`, `KOBUSCH`, `KOPILZ`, `KOSONST` sind die einzige Quelle für Bäume, Büsche, Pilze, Bank/Hocker/Flagge. Neue Dinge dort eintragen, nicht im Builder.
- **Plateau:** `KOP.pl` r 6.2, y 1.5, `u` = Richtung Treppe (0.6, 0.8). `koPlattform` (Felssockel: Top, Lippe, Terrasse mit Moos, zweite Wand, wackelnder Rand über `koPR(a)`), `koObenBau(g,H,st)` baut alles Weitere. **Rahmen A:** `koAZ(u,v)` rechnet vom Plateau-Rahmen (u = rechts, v = Richtung Treppe, y über der Plattform) in Zonen-Koordinaten. Alles Zierwerk ist weich (WEICH), kein PSOL (auf Klettern-Flächen wirkt PSOL nicht).
- **Begehbar** (`st.klettern`, das erste Element MUSS die Treppe mit `treppe:1` sein): Treppe (9 Stufen, `br` 2.8 = volle Breite), flaches Stück bis in den Kreis, Kreis `koPK` (ca. 4.9, bleibt innerhalb des Zauns), **Löcher** (`loch`) für Bogenbeine, Teleskop-Dreibein, Baumstumpf und das Bett. Auf dem Bett läuft man über einen eigenen Kreis (y 1.92, r 2.15), nicht über PSOL. Neue feste Dinge auf dem Plateau = neues `loch`, getestet mit Laufen gegen jedes Hindernis (Mindestabstand ca. 0.7 Welt-Meter).
- **Bogen:** Doppelring (innen/außen, `zschlauch` entlang der Mittellinie `at(s)`, Versatz +-0.3), Rautengitter aus `koBar`, Sichelmond oben (`koMondGe`), zwei Sterne auf Stielen an den Schultern, 14 hängende Schnüre mit Stern/Mond/Perle, Ranken als Wendel um beide Ringe (Stiel, Blättchen, leuchtende Knospen, Blüten). Steffis Zaun-Regel: nichts über den Zaun.
- **Bett:** `koQuilt` (Rautensteppung: f = sin*sin, Vorzeichen = Farbe, Betrag = Wölbung), `koOvalRing` (Biesen), 2 Sternkissen, 2 runde Kissen, 2 Decken. Teleskop zeigt zur Mitte des Gebiets (`tgt` in Zonen-Koordinaten), Stumpf mit Laterne und Tasse, Kristalle, Pilze, Zaun hinten herum folgt dem Plattformrand (zur Treppe offen).
- **Schlafen im Bett:** drei Spots (`act:'sleep'`, `lift:3`, Anlaufpunkt am Treppenfuß), im Test schlafen dort mehrere Arten. `st.stern` liegt auf dem Bett (y +0.38), "Sterne gucken" legt die Figur aufs Bett.
- **Bäume neu (`koBaum`, `koBusch`, `koKuppel`):** gedrehter Stamm (Silber mit hellen Wulsten oder Holz mit leuchtender Cyan-Wendelader, `koWendel`), Wurzeln, drei facettierte Kuppeln auf Ästen (Ikosaeder Detail 2/1, Farbverlauf oben hell/unten kräftig über `KOPAL`, `KOKR`-Material mit leichtem Eigenlicht), goldene Sterne auf Ecken (Mindestabstand), vierzackige Funkelsterne (`koFunkel`), hängende Sternlaternen und Cyan-Ringe, Kristalle am Fuß. Mondschaukel-Baum hat `ang` 3.14, damit keine Krone in den Schaukelast ragt. `koBaum` wird auch von den Sternbäumen im Übergang (`UEBB`) benutzt.
- **Verworfen/ersetzt:** alte Flauschkronen (`koLaub`, `koFarben`) sind raus, ebenso der alte Bogen/Bett/Teleskop-Block und die kleinen Stielkugeln am Bogen.
- **Geprüft:** `ek.py pruefen` sauber, Zaun (maxx 121.39, maxz 105.75, keine neuen Punkte), Wiese und Würfel unverändert (PSOL 81 = 81, Draufsicht nur im Kosmos anders), Kosmos-Tiere 3600 Bilder ohne Fehler, Lauf Treppe/Plattform/Bett/gegen Hindernisse, Dreiecke gesamt +47.000 (6,09 auf 6,13 Mio.). Handy nicht getestet.

## Kosmos Runde 2: echte Krater, Ecke, Rosenbogen, Bett-Details, Sterne gucken (21.12. vormittags, auf Nisis Wunsch, im Spiel noch nicht abgenommen, Handy-Test offen)
- **Echte Vertiefungen:** `koH` hat Grundhöhe 0.14, sanfte Hügel/Mulden (Rauschen) und 7 große Krater (`KOP.krater`, Flag `gross:1`, Tiefe `0.3+0.25*r`, Rand `0.06+0.03*r`), dazu nur noch ca. 30 kleine flache. Damit der grüne Wiesenboden nicht durch die Mulden scheint, schneidet eine **Stencil-Maske** (wie `bsLoch` beim Bergsee, Fächer-Polygone pro großem Krater und für den Nebel-Krater in `stKosmos`, `renderOrder -10`) ihn aus (`BODENMAT` Stencil ≠ 1). **Neue Krater = Eintrag in `KOP.krater` mit `gross:1`, dann entsteht die Maske von selbst.** Die Figur folgt dem Boden: `koBodenW(x,z)` (Weltkoordinaten, 0 außerhalb) steckt in `floorAt` und in `moveChar` (Bergab-Snap). Tiere sinken ebenfalls ein (`petsUpdate`: `Q.y+=koBodenW(...)`, nicht bei Fliegern `u.fw`; Acts mit eigener Höhe setzen `Q.y` danach selbst). Test: Figur steht in der Kratermitte auf y -0.58 und läuft in alle Richtungen heraus.
- **Ecke aufgefüllt:** `koRho` = altes Oval (`koRho0`) vereinigt mit einer gerundeten Box hinter dem Plateau (Mitte -12.9|-12.6, Halbachsen 6.6/6.4, Radius 3.0), Bodenrand ca. x -19.5, z -19.0 lokal. Wiesendeko dort nur gewürfelt (`imKO` folgt `koRho`). Großer Eckbaum in `KOBAUM` bei (-17.0,-15.0), Krone längs z (`ang:-1.57`, `cr:3.0`), damit sie im Zaun bleibt und nicht direkt hinter dem Bogen steht. Die Bank ist raus (Nisi überlegt sich dort etwas); `KOSONST` hält den Platz noch frei.
- **Nebel-Krater (Schwerelos) am grünen Kreuz:** `KOP.neb` x 15.9, z 9.8, r 5.4, tiefe Schüssel (`-0.55*bo`), Randsteine (`zfels`), Moos, 7 Kristallgruppen, 12 leuchtende Steinchen an der Wand, 6 schwebende Mini-Planeten (`KOFX.orb`, Animation in `koFx`). Scheibe ist jetzt eine **Spiralgalaxie** (`koNebelTex`: 3 Arme abwechselnd rosa/türkis, dunkle Staubbahnen, heller Kern, Sternchen). `koNeb()` liefert `y` aus `koH`.
- **Glockenspiel am roten Strich** (`KOP.gate` x -13.1, z 3.1): steht an der **rechten Zaunseite**, Stäbe laufen entlang Welt-z, die Figur steht bei `KOG.x-1.5` und schaut nach +x. Dafür `gk.rotation.y=-π/2`, `gg.rotation.y=π/2`, `H.sol`-Kreise, `koAct`-Abstandsprüfung, `gloStart`/`koUpdate` (`S.tx=KOG.z+(idx-3.5)*0.62`, `Pl.yaw=π/2`) angepasst. Wer das Tor verschiebt: alle diese Stellen mit ändern.
- **Rosenbogen** (statt Doppelring, `koObenBau`): zwei runde Rahmen (vorn/hinten, `Z2` 0.5), Dachlatten, Rautengitter an den Seiten, Fußplatten, Mondsichel, hängende Schnüre, Ranken und 5-blättrige Rosen (`rose()`). Man steht darunter (`loch` an den Beinen: (±2.3,-3.7,1.05), Mitte frei). Pilz verschoben auf (3.8,-2.4).
- **Bett-Details:** 2 gesteppte Rückenkissen mit Knöpfen, Mondkissen, 3 Sternkissen, Quasten an den großen Sternkissen, Bommel-Volant (44 Kugeln, 4 Pastellfarben) und Lichterkette am Rand.
- **Sterne an den Bäumen** (`koKuppel`): geordnet statt zufällig: ein großer Stern oben, ein Ring gleichmäßiger Sterne in ca. 0.55 rad Höhe (Größen abwechselnd 1.0/0.8), vierzackige Funkelsterne dazwischen; jeweils auf den nächsten Kuppel-Eckpunkt gesetzt (`usedV`).
- **Sternschnuppen nur nachts** (`koFx`: `isNight||nightK>0.5`).
- **Sterne gucken:** Kamera (`KOS.kam`, nach `camera.lookAt(camT)`) blendet in eine Ansicht über dem Kopf der liegenden Figur (Auge `S.y+0.2+0.84*sc+0.95*sc`, 0.55 vom Bett-Mittelpunkt Richtung Kopf), Blick 1.1 rad nach oben **weg vom Bogen** (`-cos(1.1)*dz`; Richtung Bogen verdeckte Figur-Haare und Bogendach). `camera.near` 0.12. Namensschilder der Tiere (`s.lab`) sind dabei aus.
- **Menü im Querformat** (`@media (max-height:560px)` bei `#zoom`): Plus/Minus/Reittier/Musik als schmale Spalte ganz rechts unter dem oberen Menü (Top 54px, rechts 10px). Im Test (844x390) geprüft.
- **Getestet:** `ek.py pruefen` sauber, Zaun (keine Objekte mit Schwerpunkt im Zaun, die darüber ragen, maxx 121.39, maxz 105.75), Wiese gleich (PSOL 81 = 81), Tiere (3600 Bilder, keine Fehler/NaN, keine Tiere unter dem Boden), Lauf: Treppe, Bett, Bogenbeine/Teleskop/Stumpf blockieren, unter dem Bogen durchlaufbar, Krater begehbar, Glockenspiel und Schweben spielbar. Dreiecke gesamt 6,087 auf 6,208 Mio. (+120.000 gegenüber dem hochgeladenen Stand). Nachts keine Sternschnuppen-Aufnahme gemacht.

## Kosmos Runde 3: Glockenspiel, Randbäume, Kuscheldecke (21.12. vormittags, auf Nisis Wunsch, noch nicht abgenommen, Handy-Test offen)
- **Glockenspiel weiter vorn:** `KOP.gate` jetzt `{x:-11,z:6.2}` (rote Markierung in ihrem Screenshot). Der Busch `[-8.0,4.2]` ist weg, der Pilz `[-10.2,10.4]` steht jetzt bei `[-14.2,13.0]` (lag in den Stäben).
- **Arme beim Spielen (Fehler "keine Arme"):** Von der Spielkamera (hinter der Figur) verdeckte das lange Haar die Arme, egal wie sie standen (Armlänge ca. 0.55, Haar ca. 1.0 breit). Jetzt steht die Figur **hinter den Stäben** (`KOG.x+1.5`, `Pl.yaw=-π/2`, schaut zur Kamera-Seite) und hat die Arme vorn, sichtbar. Der Schlagarm wird nach Seite des Stabs gewählt (`dzz`, `rs`: Stab bei größerem z = linker Arm der Figur) und per `armZiel` nur gedreht (nie gestreckt), nach vorn und etwas hoch; der andere Arm hängt locker vorn. `koAct` löst jetzt von beiden Seiten aus (Abstand zum Tor unter 5 m), `gloStart` setzt die Figur auf die Gegenseite. Wer das Tor verschiebt: nur `KOP.gate` ändern (alles hängt an `KOG`).
- **Mehr Bäume und Büsche am Rand:** 14 neue Einträge in `KOBAUM`, 24 in `KOBUSCH` (Ränder oben, unten, links, rechts), je Eintrag geprüft mit Zaun-Test (nichts über dem Zaun). Ein Busch `[31,3]` ist wegen der Decke raus.
- **Kuscheldecke** (`KODECKE` x 27.8, z 2.6, a 2.35, b 1.85, am grünen Kreuz; `koDecke(g,H)` vor `ZB.kosmos`, Aufruf nach der Flagge): ovale Steppdecke (`koQuilt` Mint/Flieder), Goldrand, Bommelrand mit Lichterkette, 2 gesteppte Rückenkissen, 3 Sternkissen, Mondkissen, 2 runde Kissen, kleine Zierdecke, 3 Kristalle und ein Laternchen. Alles weich (WEICH), man läuft darüber. 4 Schlafplätze (`act:'sleep'`, `lift:1`, `max:1.35`): im Test kuscheln Tiere dort (Höhe 0.43 gegen Spot 0.46). `KOSONST` hält den Platz frei, Gras und Sterne werden dort nicht gesetzt. Umringt von T `[29,-3.5]`, `[26.5,9.5]`, `[32.8,-0.4]`, `[32.6,7.2]` und Büschen/Kristallen/Pilz.
- Getestet: `ek.py pruefen` sauber, Zaun-Test sauber, Wiese gleich (PSOL 81=81), 22 Tiere ohne Fehler/NaN. Test-Skripte (nicht im Repo): `kt3s.py` (Glockenspiel-Pose), `kpets3.py` (Tiere auf der Decke), `kmap.py` (Draufsicht mit lokalen Koordinaten).

## Adlerberg-Fehler: Durchfliegen und Nester (21.12., auf Nisis Wunsch, noch nicht abgenommen)
- **Ein Vogel pro Nest:** `flugStart` nahm für den Berg notfalls ein schon besetztes Nest. Jetzt nur noch freie (`spotFree`); gibt es keins, landet der Berg-Vogel im Wald (`ST.find(q=>q.id==='wald')`), nicht mehr "vor dem Berg" (da ist der See). Test: 6 Berg-Vögel, 12.000 Bilder, Mehrfachbelegung vorher 3219 Stichproben, jetzt 0.
- **Berg-Abstand im Flug:** `bergHoehe(x,z)` (vor `flugStart`, einmalig aus den Netzpunkten von `bergGe()` in 1.5-m-Zellen) liefert die Berghöhe; die Flugbahn (`ph==='flug'`) hebt sich mit 6 m Vorausblick sanft auf Berghöhe + 3.2 (`a.lft`), kurz vor dem Nest (unter 1.5 bis 4.5 m) darf sie wieder hinunter. Test (ohne 4 m um Start und Nest): Treffer im Berg 113 auf 0, kleinster Abstand zur Oberkante +2.9 m. Wer den Berg umbaut: `BERGHG` baut sich von selbst neu (einmal beim ersten Flug).

## Kosmos Runde 4: zweite Decke, größerer Schaukelbaum, freier Vorderrand (21.12. vormittags, auf Nisis Wunsch, noch nicht abgenommen, Handy-Test offen)
- **Zweite Kuscheldecke** (`KODECKE2` x 23.6, z -4.4, a 2.0, b 1.7, `yaw` 0.45; `koDecke2(g,H)` nach `koDecke`): da, wo Nisi im Screenshot stand (links vom großen blauen Baum am Schnee, rechts der Fahne). Bewusst anders als die erste: rechteckig mit runden Ecken und schräg gedreht, Rosa/Creme-Raute mit Indigo-Rand, Goldkante mit Lichtern, vier Quasten an den Ecken, Nackenrolle (Bolster) mit Goldbändern, Wolkenkissen, Mond- und Sternkissen (rosa, mint), Zierdecke, Puff (Hocker) daneben, 3 Kristalle. Kleine Offsets laufen über `W(dx,dz)` (Decken-Raum zu Zonen-Raum, gleiche Drehung wie `koQuilt`). 4 Schlafplätze (`act:'sleep'`, `lift:1`); der alte Schlafplatz bei (24.0,-5.4) und der Busch bei (22.4,-3.0) sind weg. `KOSONST` hält den Platz frei, Gras und Sterne werden dort nicht gesetzt. Test: Tiere kuscheln auf beiden Decken (254 Stichproben, Höhe 0.51/0.46 gegen Spot, keine Fehler).
- **Schaukelbaum größer** (Nisi: Haare der sitzenden Figur steckten im Ast): Baum `[15.6,-8.2]` jetzt h 11.4 (vorher 8.6), Krone `cr` 4.3 (3.4); Schaukel `swing` `ly` 7.8, `len` 6.6 (vorher 5.4/4.2, der Sitz bleibt bei y 1.2); Ast als `zschlauch` bei `by=ly+0.06`, steigt vom Stamm (15.4, 5.2) auf, Radien 0.44 bis 0.12. Der Mondsitz selbst ist unverändert groß (die Figur sitzt passend darin).
- **Vorderrand zur Wiese frei:** `koVorn(b)` (lokal z ab 15, x -14 bis 27) filtert Bäume und Büsche heraus: `KOBAUM_ALL`/`KOBUSCH_ALL` sind die vollen Listen, `KOBAUM`/`KOBUSCH` die sichtbaren. **`koFrei` nimmt weiter die vollen Listen** (sonst würden die zufälligen kleinen Krater anders fallen), Büsche behalten ihre alten Seeds (`KOBUSCH_ALL.indexOf(b)+3`). Die Eckbäume ganz links (x unter -14) und rechts zum Schnee (x ab 27) stehen weiter. Neue Bäume/Büsche am Rand: in die `_ALL`-Listen eintragen.
- Getestet: `ek.py pruefen` sauber, Zaun-Test sauber, Wiese gleich (PSOL 81 = 81, Draufsicht nur im Kosmos anders), Tiere (9000 Bilder, keine Fehler/NaN).

## Moor (21.12., Steffis Claude, auf Steffis Wunsch, Runden 1-7, von Steffi abgenommen, Handy-Test offen)
- Zone `moor` in `L.neu` (Ursprung `UVO` -88|26, Seed `SEEDNEU.moor` 9901, `ZMETA.moor={}`), Builder `ZB.moor`, Block "Vulkan/Urzeit/Moor" vor `stBuild`. Höhenfunktion `uvH(x,z)` (Platte `uvPl`, `UV.H1` 3.0, Rampe `UV.RP`, Teich, Bach, Wasserfälle), Farben `uvFarbe`, Feststoffe über `uvFuell`/`sol`. Schlamm/Matsch (Feld `MTB`), Bohlenweg, hohler Stamm (`stammFuell`), Moorsee mit Tümpeln.
- Teich oben auf der Platte: Form `uvTF`, `uvTR(x,z)` (Teich + Zunge `uvTZ` + Keil `uvTZ2`, glatt verschmolzen), Wasserfläche über `W.raster(...)` (Gitter 0.2, keine Strahlenfächer mehr: die hatten Zacken), Bäche `BACH`/`BACH2` mit `band(...,{zw})` (Gewicht blendet Band im Teich aus, keine Nähte).
- Wasserfälle: `mkFall(zA,zB,xcF,hwF,K,zLip)`, Band beginnt 1.4 m vor der Kante, `zLip` legt die Zeilen an der Kante knapp über den Boden, Fuß-Schaum `FUSS_*`; Gelände an den Kanten wird in `uvH` leicht ausgehöhlt (`fz`-Blöcke), damit kein Boden durchschaut.
- Sumpfbaum nach Steffis Vorlage: `UVB2` (Stamm, Äste, 5 flache Laubkronen), `uvKrone2` (`laubGe` + `uvWeide` = Weidenvorhänge), `uvSumpfSchief` (Stamm, Äste, 11 Wurzeln am Gelände, Moospolster, Laternen). Krone ist `st.anim` art `laub` mit `merge:1` (wird durchsichtig). Fest nur der Stamm (`sol` r 1.0). Der erste tote Baum bei (-70.6|37.6) ist raus, nicht wieder einbauen.
- Zäune: links x -121.5 und hinten z 3.0 sind im Raster Wände (`uvFuell`). Tests: Zaun, Laufen (Rampe, Bohlenweg, Baum), Tiere, `ek.py pruefen` sauber.

## Fix: "Sterne gucken" auf dem Plateau erschien nie (21.12. mittags, Nisi, noch nicht hochgeladen)
- **Ursache:** `findAct` bricht ganz oben mit `null` ab, wenn `KL.an&&Pl.pos.y>1.2` (gedacht für Vogelbaum/Nester). Das Plateau liegt auf y 1.2 (1.5*0.8, Rundungsrest knapp darüber), also kam `koAct` auf dem Plateau nie dran, weder "Sterne gucken" noch "Aufstehen". Die alten Tests riefen `sterneStart()` direkt auf und haben das nicht gesehen.
- **Fix:** Die Abbruchzeile nimmt den Kosmos aus (`KL.st.id!=='kosmos'`). Gilt nur für das Bett (`st.stern`), nicht für die Decken.
- **Test (so ablaufen lassen, nicht nur `sterneStart()` aufrufen):** zu Fuß zur Treppe und hoch, `act.t` muss `sterne` sein, `doAction()` legt die Figur hin, danach `act.t` `sterneEnde` ("Aufstehen"), `doAction()` steht wieder auf. Alter Stand: `act` null.

## Schwerelos mit Tieren: höchstens 2, eins läuft immer hin (21.12. mittags, auf Nisis Wunsch, noch nicht hochgeladen)
- **Feste Plätze statt Besuch-System:** `ZB.kosmos` legt direkt nach `koBoden(g);koKiesel(g);koPlattform(g);` genau **2 Spots** im Schwerelos-Krater an (`act:'schweb'`, `lift:1`, `max:1.35`, Weltkoordinaten aus `koNeb()`, Offsets (-1.5, y 1.6, -0.9) und (1.5, y 2.4, -1.0)). Die Zahl der Spots ist die Obergrenze: mehr als 2 Tiere gleichzeitig geht nicht (`spotFree`). Große Tiere (BIG 1.7, Einhörner) schweben nicht.
- **Allein:** Tiere mit Zuhause `kosmos` nehmen die Spots über die normale Wahl in `actPlan` (`spiel` ist ein Getter mit 12 % Chance, sonst wäre der Krater fast immer besetzt, `actGeh` gibt 16 bis 28 s Schwebezeit).
- **Wenn die Figur schwebt:** `schwebGast(dt)` (aus `schwebUpdate`) holt alle 1,5 bis 3 s ein Tier, wenn weniger als 1 schwebt: das **nächste freie Tier** (Entfernung zum Krater, wer schon beschäftigt ist, +20 m; Begleiter `folgt` zuerst; nicht `besuchFrei` = nicht dabei), es läuft wirklich los (`actGeh`, Phase `go`, `besuch=1` = doppeltes Tempo und folgt nicht der Figur) und schwebt dann (`dur` 1e9). Ein zweites kommt ab 8 s mit 20 % Chance pro Versuch dazu, nie mehr als 2 im Ganzen (auch mit den Alleinschwebern). Klappt der Weg nicht (Zeitüberschreitung), landet das Tier in `SCHWEB.nein` und wird nicht nochmal geholt.
- **Landen:** `schwebEnde` lässt Gäste, die schon schweben, nach 1,5 bis 4 s von selbst herunterschweben (`dur`), wer noch läuft, bricht ab. Kein Hinsetzen am Boden, keine Sprünge.
- Das alte `besuchStart` mit den 3 Ad-hoc-Plätzen (`platz`, `SCHWEB.p`) ist raus. `BESUCH` und `besuchFrei` bleiben für Schaukeln und Trommeln.
- **Test:** alle 4 Kosmos-Tiere und 12 gemischte Tiere: Figur schwebt, nach ca. 15 s sind 2 Tiere gelaufen und schweben (nie 3), größter Schritt beim Laufen 0.15 m pro Bild (kein Teleportieren), beim Landen sind beide Spots nach ca. 10 s frei. Allein über 10 Minuten: höchstens 2, Kosmos-Tiere schweben zeitweise (Test mit nur Kosmos-Tieren: 60 bis 80 % der Zeit, im echten Spiel deutlich weniger, weil nur Kosmos-Tiere die Spots wählen). `ek.py pruefen` sauber, `kpets3b`-Lauf ohne Fehler.

## Outback-Biom hinter Kosmos und Regenbogenschlange (21.12., auf Steffis Wunsch, hochgeladen, Handy-Test offen)
- **Biom 10 (`BIOMES[9]`, `Outback`)**: `req` 5e7, `inc`/`kg` 520000, rote Erde (`g1` 0xc86a3c), warmer Himmel, Wächter `gd:'rainbow'` ("Die Regenbogenschlange"). `GF` hat einen 10. Eintrag. `DECOR[9]` (Laufwelt): rote Dünen, zwei Uluru-artige Felsen, Flaschenbäume (`boab`), Geistereukalyptus (`gumtree`), Termitenhügel (`termit`), Spinifex (`spinifex`), Windräder (`windrad`) und ein Regenbogen aus sechs Bändern am östlichen Rand (`gl.add('box',...)`, untere Hälfte im Boden). Staubflimmern über `particles(9,...)`. Die Schlussmauer "Ende der Welt – vorerst!" sitzt jetzt am Ende des Outbacks und nimmt die Schienenfarbe des Bioms (`B.rail`). Laufband-Stufen (`TTIER`/`TREAD`) bewusst NICHT erweitert (neun Stufen plus Regenbogen bleiben, Limit 9 steht an vielen Stellen).
- **Wächter `regenWaechter()`** (`GUARD.rainbow`): Schlange aus 24 Pastell-Farbbändern in einer Spirale (Kopf hoch aus der Mitte), rosa Kopf mit Hörnern, Kamm, Backenfächern (`wingL/wingR` schlagen beim Jagen), Perlenkette mit Anhänger, Unterkiefer (`jaw`), Zunge (`zunge`, nur bei `show`). `r` 4.6, `h` 11.6. Keine Felsen unter ihr (Wächter bewegt sich). Test: `python3 tools/ek.py waechter rainbow`, `ek.py spiel 9`.
- **Die 11 Tiere (`PETS[9]`)**: Känguru, Koala, Vogelspinne, Ameisenigel, Dornteufel, Emu, Zebrafink, Waran, Bilby, Kragenechse, Rosakakadu. Aktuell nur Platzhalter aus dem normalen Baukasten (`sit`, `bug`, `igel`, `dino`, `bird`). Größen stehen schon in `VIS_STD`, `MID` (Emu, Känguru), `TINY`. Seltenheit folgt den Plätzen (0 bis 7 laut `SPT`, Bilby r1, Kragenechse r0, Rosakakadu r5). Tiere ohne Heimat-Zone laufen frei im Gehege (Outback-Gehege ist geparkt). **Nächster Schritt:** jedes Tier nach Steffis Bildvorlage von Hand bauen (`NEU`-Muster wie Pfauenspinne/Kapuzineräffchen, `neu:1`), Gruppe für Gruppe, Vorlagen von Steffi anfordern. Danach `ek.py pruefen` (jetzt `tiere 115`, `waechter 10`).
- **Nicht Teil davon:** Das Outback-**Gehege** (Gebiet im Gehege) baut Nisi, nicht Steffis Claude. Die Regenbogenschlange und das Biom hinter Kosmos sind abgesprochen und drin.

## Outback, Seichter Seearm, Wüste größer (21.12., auf Nisis Wunsch nach ihrer Zeichnung, noch nicht abgenommen, Handy-Test offen)
- **Seearm:** Der Bergsee ist nach Westen verlängert (`BA`-Rechteck, `bsAb` = Minimum aus altem Abstand `bsAb0` und `baSd`; Umriss über `bsKont()`/`bsK(t,d)`). Die neue Bucht ist seicht: `bsExt(x,z)` (1 = Flachwasser, fällt am alten See in 1.8 m auf 0), helles Türkis über `o.innen` in `st.wasser`, Boden flach und sandig (`bsMulde`). `SEE.d.flach` + `seeIn`: dort kein Schwimmen und kein Abtauchen, die Figur und Tiere waten (Wellenringe über `welle`). `pickFlach`/`WATFL`: Flamingos (97 % ihrer Ziele) und andere Wassertiere (35 %) laufen im Seichten, Flamingos nehmen dort kaum Spielplätze an (`petsUpdate`, Wartezeit-Block). `bsRand(t,d)` (polar) bleibt für Steg, Weide, Insel unverändert. Schilf, Seerosen, Steine im Seichten: `ouSeicht` (in `ZB.outback`).
- **Wüste:** `WWZ` {x 35, z 19, dw 34}, neue Oase bei (18.7|26.2) mit einer Palme, zwei zusätzliche Dünen, Sandzunge unter dem Vorplatz-Zaun nach Westen (`WLP`, `wuLap`, Teil von `wuD`).
- **Outback** (Zone `outback` in `L.neu`, Seed `SEEDNEU.outback` 8817, `ZMETA.outback={bio:[9]}` = Heimat der Outback-Tiere von Steffi, Wiesendeko dort nur gewürfelt über `imOB`): Block "Outback" vor `ZB.moor`. `OU` = Lagepunkte (Bogen, Turm, Feuer, Windmühle, Trog), `ouD` = Umriss, `ouSand` roter Boden. **Sandsteinbogen** + Fels-Turm als EIN weiches Netz (`ouBogen`, hairMesh, Farbbänder), drei Schlafplätze darunter, Feststoffe als Kreisreihen (Durchgang x 17.5..19.9). **Feuerstelle** (`ouFeuerBau`, Flammen/Funken in `ouFx`, Steinring, 4 Baumstammbänke, Teppich, Sitzsack); `feuerOrt()` liefert jetzt das nächste Feuer (Wald oder Outback), Marshmallows rösten klappt dort. **Windmühle** mit Pumpe (`ouMuehleBau`, Rad dreht sich wirklich, Pumpenstange wippt, Wasserstrahl pulsiert) und Steintrog mit 3 Trink-Plätzen. Pflanzen: Geistereukalyptus, Flaschenbaum, Bottlebrush, Akazie, Spinifex, Termitenhügel (eigene Laubfarben `OU_PAL` über `ouLaub`, weil `zlaub` Grüntöne umfärbt). Animiertes liegt in `st.anim` art `outback` (in `stSpiel` angelegt, `OUF` wird bei jedem Neubau geleert, `ouFx(dt)` läuft in `spielFx`).
- **Bewusst nicht gebaut:** Bumerang, blaue Kristalle, Felsmalereien, Wege (Nisi: "Bumerang ist dumm", Wege lassen wir weg). Das Outback-Gehege baut Nisi, die Tiere dafür Steffi.
- Getestet: Syntax, 110 Arten 2400 Bilder ohne Fehler/NaN, Outback-Tiere wohnen dort (Echse schläft unterm Bogen), Marshmallows, Figur watet/schwimmt, Wiesen-Feststoffe unverändert (außer zwei Büsche in den neuen Gebieten), Dreiecke +161.000 gesamt (Wüste, Arm, Outback). Nicht getestet: Handy, `tools/ek.py pruefen` (lief in dieser Umgebung nicht).

### Nachtrag Übergänge Wüste ↔ Outback ↔ Seearm (21.12. nachmittags, auf Nisis Wunsch, noch nicht abgenommen)
- **Boden:** `ouD` hat zwei "Hälse" (`ouE`-Ellipsen): nach Norden bis in die Wüste (Mitte 26|32.4, rx 15.2, rz 2.4) und nach Osten bis an den Strand des Seearms (34|40.8, rx 4.8, rz 7.6). Der Rand bleibt 2.2 m vom Wasser (`2.2-bsAb`), dazwischen liegt der Strandsand des Sees. `ouSand` läuft jetzt auf dem globalen Wüstengitter (x0 8.5, z0 28.4, Schritt 0.4), Indizes `gi/gj` = Gitterindizes von `wuSand` (x0 8.5, z0 3.2).
- **Gemeinsame Farbe:** `ouUeb(x,z,gi,gj,c)` (mit `ouRot` = roter Boden, `wuSandFarbe` = Wüstensand ohne Grasrand, `ouWs` = Sandanteil über `wuD` plus Rauschen, unregelmäßige Grenze) rechnen **beide** Meshes im Überlappungsbereich gleich. In `wuSand` (Steffis Wüste) ist dafür nur eine Stelle geändert: der Grasrand/Trockenrand wird mit `(1-oi)` abgeschwächt (`oi` = Nähe zum Outback-Netz) und im Outback-Bereich mit `ouUeb` überblendet. Ohne Outback-Nähe ist die Wüste unverändert. Wer eine der beiden Farben ändert: `wuSandFarbe` bzw. `ouRot` anpassen, dann stimmt es überall.
- **Höhe:** `ouH` blendet im Wüstenbereich auf `wuH` über (Mesh-y = 0.05 + `ouH`, Wüste 0.035 + `wuH`).
- **Deko im Übergang** (eigener Zufall `wuRnd(8821)`, Streuung oben bleibt unverändert): Spinifex, Sandgräser und rote Kiesel im Hals, rote Kiesel im Wüstensand, Steine, Gras und ein Treibholz am Strand. Neue Dinge im Hals mit `frei()` prüfen.
- **Geprüft:** Syntax, Wiese gleich (PSOL ohne `neu` 78 → 76, wie vorher nur die zwei Büsche in Outback und Seearm), 110 Arten 2400 Bilder ohne Fehler, Outback-Tiere 2700 Bilder ohne Fehler/NaN, Laufen durch den Hals (x 13, 27, 33, 37) und von West nach Ost durch das Outback bis ins Seichte. Bogen und Feuerstelle bleiben fest. Nicht getestet: Handy, Nacht, `tools/ek.py pruefen` (läuft hier nicht).

### Nachtrag 2: grüne Reste weg, Südkante zu, Seearm natürlicher (21.12. nachmittags, auf Nisis Wunsch, noch nicht abgenommen)
- **Seearm organisch:** `baSd` ist kein Rechteck mehr, sondern eine Vereinigung aus vier Ellipsen (`baE`, `baMn` = weiche Vereinigung) mit Wellenverzerrung der Koordinaten. `BA` bleibt nur noch als grober Rahmen (Zufallswahl in `pickFlach` etc.). Die Formel ist **kein echter Abstand**. Darum gibt es zwei Funktionen: `bsAbR` (rohe Formel, nur für das Vorzeichen, benutzt von `bsKont` und `bsExtGrid`) und `bsAb` (auf der Landseite im Westteil x 24.5 bis 63 der **echte Abstand** zur Uferlinie `bsKont`, Gitter `BSDG`/`BSDM` 0,5 m, ab x 57 Überblendung auf die Formel). Damit stimmen Schnitt des Outback-Bodens (`2.2-bsAb`), Strandtönung und Strandring (`zwall`, Profil bis d 3.6) wieder überein. Vorher blitzten grüne Treppen-Streifen zwischen Boden und Strandring durch. Wer die Seeform nochmal ändert: Grünstreifen-Probe in der Draufsicht (`top.py`) machen.
- **Strandring:** `wuStrand` färbt den Ring jetzt überall sandig, wo Wüste (`wuD`) oder Outback (`ouD`) höchstens 2 bis 5 m entfernt sind (vorher nur außerhalb der Wüste), und blendet am Outback zur gemeinsamen Farbe `ouUeb` über (`k2`). `wuSand` zieht am See etwas stärker zur Strandfarbe (`ab_`), `ouSand` lässt den Grasrand am See erst ab bsAb 3.4 bis 6.2 zu.
- **Südkante:** `ouD` hat einen weiteren geschwungenen Zipfel (Ellipse 33.6|49.6, 9.8 x 3.5, weich vereinigt), der an den Strand des Sees anschließt. Gitter von `ouSand` reicht jetzt bis z 56 (vorher 52.8, Zipfel wurde abgeschnitten).
- **Folge:** Weil Deko im Outback-Hals über `bsAb` geprüft wird, stehen einzelne Steine und Büsche dort anders als vorher (Zufallsfolge `wuRnd(8821)` gleich, aber Annahme/Ablehnung anders). Wiese und `PSOL` (ohne `neu`) unverändert (76 gegen 78 wie vorher, nur die zwei Büsche in den neuen Gebieten fehlen).
- Getestet: Syntax, 110 Arten 2400 Bilder ohne Fehler/NaN (Flamingo 77 Stichproben im Seichten), Outback-Tiere 2700 Bilder ohne Fehler, Laufen und Schwimmen quer durch den Seearm (z 36 bis 47) bis zum Ostufer. Nicht getestet: Handy, Nacht, `ek.py pruefen` (läuft hier nicht), ausdrücklicher Zaun-Test (neue Geometrie liegt bei x 9 bis 75, z 28 bis 56, weit von den Zäunen).

### Nachtrag 3: Outback nach Süden vergrößert (21.12. 15:40, Nisis rote Linie auf dem Schrägbild, noch nicht abgenommen)
- Die Linie wurde per Strahl-Boden-Schnitt aus dem Screenshot in Weltkoordinaten gerechnet (Kamera 52|24|62 auf 40|0|41, fov 50) und liegt als Punktliste `OUP0` vor `ouD`: geschlossene, mit Chaikin gerundete Kurve (`ouPoly`, Abstand mit Vorzeichen, Bounding-Box-Abkürzung), in `ouD` per `ouSmn` mit leichtem Rauschen zum alten Umriss vereint. Südkante jetzt bei etwa z 57 (West x 12.6 bis Ost x 43 am Strand). `ouSand`-Gitter reicht bis x 44.5, z 59.6.
- Deko in der Erweiterung (eigener Zufall `wuRnd(8831)`, Block vor `ouSeicht`): ein Geistereukalyptus, zwei Bottlebrush, eine Akazie, ein Termitenhügel, ein Baumstamm, 34 Spinifex/Steine/Grasbüschel (nur wo `ouPoly` tief genug innen ist). Wiesendeko dort nur gewürfelt (`imOB` folgt `ouD`), `PSOL` ohne `neu` unverändert (76).
- Getestet: Syntax, 110 Arten (2400 Bilder) und Outback-Tiere (2700 Bilder) ohne Fehler/NaN, Laufen von Norden nach Süden durch die Erweiterung. Nicht getestet: Handy, Nacht, `ek.py pruefen`.

## Regenbogenschlange neu nach Steffis Bild (21.12., Steffis Claude, noch nicht abgenommen, nicht hochgeladen, Handy-Test offen)
- `regenWaechter()` komplett neu (alter rosa Kopf mit Bändern ist raus), plus `regenTex()` (Schuppen-Textur) direkt davor. Nach dem Bild: cremeweißer Kopf mit fliederfarbener Kappe, bernsteinfarbene Augen, zwei helle Hörner, Kamm und je vier Pastell-Blattflossen an den Kopfseiten (`wingL/wingR`, flattern beim Jagen), Halskette mit zwei Schnüren und Türkis-Anhänger, Körper in Pastell-Regenbogen (Rücken lila, Flanke blau/grün/gelb, Bauch creme), eingerollt auf rotem Felssockel mit Stufen und Felsen hinter dem Hals.
- **Körper = EIN Schlauch mit Textur** (Kurve `cu`, Schlauch mit eigenen Normalen und UVs, `regenTex` malt Rautenschuppen und Bauchplatten). Er hängt direkt an `g` (Skala 3), NICHT in den `teile`, weil `mergeGroup` UVs verliert. Bauchrichtung ist unten (Windung) und vorn (Hals), gemischt über die Höhe. Neue Teile am Körper nur über `cu` und `radF(s)` anhängen.
- Sockel (`box` = runde Quader aus Superellipsoiden) wandert mit der Schlange, wenn der Wächter sich bewegt (er läuft dem Spieler nach). Wer ihn fest haben will: Sockel in `DECOR[9]` bauen und hier weglassen (Block "Felssockel"). `u.r` 5.4, `u.h` 13.6.
- Ca. 17.000 Dreiecke Schlauch plus Teile. Bei Rucklern am Handy: `NS` 420 auf 300 und `M` 40 auf 28 im Schlauch.
- Test: `python3 tools/ek.py waechter rainbow`, `ek.py spiel 9`, `ek.py pruefen`.

## Moor-Fixes: Bäume, Ranken, Plateau, Brücke (21.12. nachmittags, Steffis Claude, auf Steffis Wunsch, noch nicht hochgeladen, Handy-Test offen)
- **Runde Bäume am Südrand des Moors sind raus** (die sechs `ztree` in `ZB.moor`, Kommentar steht dort). Nicht wieder einbauen.
- **Sumpfbaum-Ranken** (`uvWeide`): heller und frischer (`F` 0x7fb23f...), feiner (Stiel 0.03, Blätter 0.46), weniger (Faktor 21 statt 29), gleichmäßiger über die Krone verteilt (`pow(rn,0.38)` statt `sqrt`) und höchstens bis 0.9 m über den Boden (`L=min(L0,yy-0.9)`), damit sie nicht wie dunkle Haarvorhänge bis in die Büsche hängen.
- **Brücke (Bohlenweg):** `uvDistSeite` (nur Abstand zu den Seiten, nicht zu den Enden), in `uvFuell` sind Zellen 1.45 bis 2.4 m neben dem Steg eine Wand (255), Steg selbst bleibt begehbar (Spieler kommt bis ca. 0.7 bis 0.85 m von der Mitte, Geländer bei 1.07). Test: seitlich laufen/springen an vier Stellen (maxD höchstens 0.84), `walk.js` über alle 46 Punkte, 0 stecken geblieben.
- **Plateau (Loch in der Klippe):** Ursache war `weiche`: wer schon näher als 0.6 an einer hohen Zelle stand, bekam einen Schritt mit Radius 0.2 und kam so bei Schrittweite ca. 0.87 m in die Wand hinein, danach blieb die Figur auf Boden 0 *im* Plateau (`floorAt` greift erst ab `y >= h-0.75`). Neu in `moveChar` (nach der 255-Regel): die Mitte darf nie in eine Zelle treten, die höher als `y0+0.8` ist, wenn sie vorher nicht schon drin stand. Test: 269 Startpunkte rund um das Plateau, 8 Richtungen, mit und ohne Sprung, 0 von 560 Läufen kommen hinein (vorher 34 Fälle). Rampe, Bohlenweg und Zäune (links x -121.5, hinten z 3.0) geprüft. Wer `weiche` oder die Zell-Höhen ändert: den Ringtest wiederholen (Skripte liegen nicht im Repo: Start knapp am Plateau, Taste w, `camYaw` in 8 Richtungen, prüfen ob `Pl.g.position.y < uvH - 0.35`).

## Vulkan nach Steffis Zielbild: kantige Felsflächen (21.12. nachmittags, Steffis Claude, Version 1, noch nicht abgenommen, nicht hochgeladen)
**ÜBERHOLT (21.12. 16:05): Vulkane, Geysire und heiße Quelle sind komplett raus, siehe Abschnitt "Vulkane, Geysire und Quelle entfernt" ganz unten. Der Text hier steht nur noch als Geschichte da, nichts davon im Code.**
- **Zielbild von Steffi** (Gemini, isoliert): ein hohes Massiv aus dunklen, violett-grauen, kantigen Felsplatten, zwei Lavaströme links, einer am kleinen Vulkan rechts, Lavabecken am Fuß, Rauch, Ring aus Steinplatten. Der alte Look (braune, weiche, fein gerissene Hänge) ist ersetzt.
- **Felsnetz** (`uvFacetten`, `uvFelsNetz`, vor `uvTerrain`): grobes, verwackeltes Dreiecksnetz (Gitterabstand `UVFS` 1.5, Versatz ±0.52, `UVFNX`/`UVFNZ` 21x17 ab `UVFX0`/`UVFZ0`), Höhen aus `uvH` plus Zufallsversatz bis ±0.4 an steilen Stellen, flach schattiert (`MeshLambertMaterial` mit `flatShading`), jede Fläche eigene Farbe (`UVROCK`, helle Flächen oben, Staub am Fuß, rötlich an der Lava). Nur Quads mit mindestens einer Ecke über `uvVolcSum` 0.08. **`uvFh(x,z)`** liefert die Höhe dieses Netzes (Fallback `uvH+0.04`): Lavabänder, Lavabecken benutzen sie, damit sie auf dem Netz liegen. Wer etwas auf den Vulkan setzt: `uvFh`, nicht `uvH`.
- **Gelände darunter:** `uvGitter` senkt das feine Gelände im Vulkanbereich (`x -121..-89`, `z < 26.5`) um bis zu 3 m (`uvVolcSum`), sonst schaut es durch die Facetten (bunte braune Flecken). Kollision bleibt über `uvFuell`/`uvH` (Hänge sind Wand ab `uvVolcSum` 1.6).
- **Form:** `bo` (Blockversatz) V1 1.9, V2 1.3, Weichzeichner-Versatz in `uvVolc` 0.2 (vorher 0.32/0.75/1.1).
- **Lava:** Bänder 18 Prozent schmaler. Der **Kraterlavasee ist raus** (das grobe Netz rundet den Krater ab, der See schaute durch die Flanke). Becken am Fuß wie vorher (auf `uvFh`).
- **Neu am Fuß:** Ring aus flachen Steinplatten (`uvBrocken`, Seed 9292, 72 Winkel, zwei Reihen, die größeren der ersten Reihe fest über `sol`), nicht in Lavabecken, Quelle, Geysirfeld, vor Zäunen und nicht auf der Platte-Kante. Wenige Felsbrocken am Hangfuß (Seed 9494, `uvVolcSum` 0.5 bis 3.2).
- **Getestet:** `ek.py pruefen` sauber, Ringtest (0 von 560 kommen ins Plateau), Rampe/Platte, Zaun links/hinten wie vorher (Punkte jenseits x -121.4 im Bereich z 3.1 bis 30: 108 wie vorher). Handy nicht getestet (Felsnetz ca. 1.100 Dreiecke, kaum Mehrkosten).
- **Offen/Ideen:** größere "gestapelte" Blöcke wie im Zielbild, dunkelrote Brocken in der Lava, Treppe aus Steinplatten am Fuß (Zielbild vorn rechts), Glut am Kraterrand.

## Neue heiße Quelle nach Steffis Bild (21.12. nachmittags, Steffis Claude, Version 1, noch nicht abgenommen, nicht hochgeladen)
**ÜBERHOLT (21.12. 16:05): Vulkane, Geysire und heiße Quelle sind komplett raus, siehe Abschnitt "Vulkane, Geysire und Quelle entfernt" ganz unten. Der Text hier steht nur noch als Geschichte da, nichts davon im Code.**
- **Ersetzt die alte Sinterterrasse mit Steinring, Schild und Laternen** (alles Alte an `HS`/`HS2` ist raus, nicht wieder einbauen). Lage jetzt `UV.HS` (-94.2|20.4, rx 4.0, rz 3.2, h 0.62) = großes oberes Becken und `UV.HS2` (-97.0|25.6, rx 2.2, rz 1.8, h 0.14) = kleines unteres Becken vorn links (die Namen blieben). Wasserhöhe `H1+h-0.23`, Becken sind etwas weiter als vorher (`uvSpr`: Wand zwischen r 0.64 und 0.8, Wasser bei r 0.75). Die Figur kann im Becken schwimmen (wie in den Moorbecken).
- **Überlauf** (`UVSP`, `uvSpY`, `uvSpill` vor `uvH`): eine Rinne in der Terrasse vom Rand des oberen Beckens zum unteren Becken. `uvH` schneidet sie mit `uvSpill` aus (Boden 0.12 unter der Wasserlinie `uvSpY(t)`). Wasserband: `uvQuellFall(add)` (Shader wie die großen Moor-Wasserfälle, `FALL2_VS/FS`), Aufruf direkt nach den beiden Becken im Wasserblock von `stUV`. Wer die Becken verschiebt, ändert nur `UV.HS/HS2`: Rinne und Band rechnen sich aus.
- **`uvQuelleNeu(W,sol)`** (vor `uvQuelle`, Aufruf nach `uvQuelle` in `ZB.moor`, eigener Seed 9407/9408): Felsring (weiche Steine über `uvStein`, hinten große hohe Brocken mit Feststoff `sol`, vorn kleine), Brocken links und rechts der Rinne, Kranz kleiner Steine ums untere Becken, **Steintreppe vorn rechts** (8 breite flache Platten, folgen dem Hang, nicht fest: man läuft über das Gelände), große flache Platte mit gefaltetem Handtuch, loser Trittstein, Moospolster, Farne (`uvFarn`), Grasbüschel, ein Blümchen, **Schild links** (Brett mit Dampf-Zeichen, Textur `uvQuellSchildTex`) und **Laternenpfosten rechts** (`uvLaterne`). Dampf (`stUV`) steigt über der Rückseite des oberen Beckens auf.
- **`uvQuelle` ist jetzt nur noch Geysirfeld** (Schlackenbrocken, Schwefel, Geysire, Fumarolen). Die Farbe um die Becken (`uvFarbe`) ist Moos und dunkle Erde statt Sinter, `uvTot` kennt die Quelle nicht mehr (Gras wächst ringsum). Die zwei toten Bäume neben der alten Quelle (`[-102.4,24.2]`, `[-91.0,17.6]`) sind raus.
- **Stolperfalle:** `mergeGroup` kann Meshes mit Material-**Array** (Schild mit Textur auf einer Seite) nicht zusammenfassen, das Brett verschwindet. Lösung: das Brett in eine Gruppe mit `userData.keep=1` legen (`kg` im Schild-Block). Vermutlich hat der Schlammbad-Schild (`uvSchild('Schlamm-|bad',...)` in `uvSchlamm`) das gleiche Problem und ist unsichtbar, nicht geprüft.
- Geprüft: `ek.py pruefen` sauber, Ringtest (0 von 560 kommen ins Plateau), Rampe/Platte/Zäune wie vorher, Zaun-Test `fence4` L=108 wie vorher, Treppe hoch zum Rand, Rinne, Schild erreichbar. Handy nicht getestet. Offen: Felsen sind weich und rund (ihr Bild hat kantige Brocken, `uvBrocken` wäre die kantige Variante), Wasserfall nur 0.48 m hoch.

## Vulkane, Geysire und Quelle entfernt (21.12. 16:05, auf Steffis Wunsch: "Das ist alles einfach schlecht", noch nicht hochgeladen)
- **Raus (nicht wieder einbauen, bevor sie fragt):** beide Vulkane samt Lava (Bänder, Becken, Funken), Rauch, Felsnetz (`uvFacetten`, `uvFelsNetz`, `uvFh`), Steinring und Felsbrocken am Fuß, Geysirfeld mit 3 Geysiren und 5 Fumarolen, die heiße Quelle (zwei Becken, Überlauf, Treppe, Schild, Laterne, Handtuch), die verkohlten Bäume und Stümpfe auf dem Plateau (`uvTotbaum`, `uvStumpf`), Basaltsäulen/Felsgruppen und der "tote Boden" (`uvTot`, Asche-Farben). Gelöscht sind auch die Helfer nur dafür: `uvBrocken`, `uvStrand`, `uvGeysir`, `uvQuellFall`, `uvQuelle`, `uvQuelleNeu`, `uvLavaTex`, `uvStrahlTex`, `uvDetailTex`/`uvDetailMat`.
- **Geblieben:** `UV` ohne `V1`, `V2`, `HS`, `HS2`, `GF`, `GEY`, `FUM`, `LAVA`. Gelände `uvH` ohne Vulkan/Quelle/Überlauf, damit ist der Bereich links hinten auf dem Plateau eine ebene Wiese (Höhe `UV.H1` 3.0). `uvTerrain` baut nur noch das grobe Netz (Raster 0.3, das feine Netz über dem Vulkanbereich ist weg). Kollisionsraster `uvFuell` ohne Vulkanwand. `uvPuffTex` und der Dampf an den beiden Wasserfällen, Glühwürmchen und Matschblasen bleiben (`stUV`, `uvFx`). `uvStein`, `uvFarn`, `uvLaterne`, `uvToter` (die drei toten Bäume im Moor) bleiben.
- **Zufall:** Die Farn-/Felsschleifen auf der oberen Ebene in `ZB.moor` und `uvPlatDeko` haben ihre Vulkan-/Quellen-Bedingungen verloren, dadurch entstehen dort jetzt zusätzliche Farne, Felsen und Blümchen auf der freien Fläche (die Würfelfolge selbst ist gleich lang, nur mehr Treffer). Moor unten, Bohlenweg, Sumpfbäume, Teich und Wasserfälle sind unverändert.
- **Wenn dort etwas Neues entsteht:** Fläche ist x -121.5 bis ca. -92, z 3 bis ca. 29 (Plateau, Zäune links x -122 und hinten z 2.5), nichts über die Zäune, Wände in den letzten 2.5 m vor den Zäunen sind schon in `uvFuell`.
- **Geprüft:** Seite lädt ohne JS-Fehler, `ek.py pruefen` sauber, Ringtest (0 von 560 kommen ins Plateau), Plateau/Rampe/Zäune, Zaun-Test (L 108 wie vorher), Bohlenweg alle 46 Punkte, Tiere im Moor ohne Fehler. Handy nicht getestet (wird eher leichter: Lava, Rauch, Funken, Felsnetz und das feine Gelände sind weg).

## Vogel-Rundflug über das ganze Gehege (21.12. 16:50, auf Nisis Wunsch, noch nicht abgenommen)
- Route in `rundStart` (`const weg=[...]`) neu: große Runde im Uhrzeigersinn über **alle** Gebiete: Vogelnest, Dschungel, Moor/Vulkan, Wald, Outback, Wüste, Bergsee, Berg, Kosmos, Schnee, Einhorn-Wiese, zurück. Vorher nur Dschungel, Wald, Wüste, Einhorn (und das gelöschte `urzeit`). Gebiete über `zo(id,y,dx,dz)` (liefert nichts, wenn die Zone fehlt), dazu freie Zwischenpunkte `V(x,y,z)` in Weltkoordinaten.
- Höhen: Korb-Ursprung ist der Henkel, also Boden = y minus `VKH*gr` (5,7). Aktuell Henkel 23 bis 36 über dem Boden der Route. Vulkan (ca. 17 m) und Berg (ca. 13 m) bleiben frei. Wer ein neues hohes Gebiet baut: Punkt dort anheben.
- Gemessen (Test mit `rundStart` und `EK.update`): Länge ca. 599 m, Dauer ca. 49 s bei Tempo 15, Bahn bleibt in x -108 bis 115 und z 17.8 bis 92.9 (innerhalb der Zäune), keine Fehler. `rundLanden` (vorzeitiges Landen) unverändert.

## Moor-Tiere schwimmen im Moorsee (21.12. 18:00, auf Nisis Wunsch, noch nicht abgenommen)
- **Wer schwimmt:** Tiere mit Heimat `moor` (`ZMETA.moor.names`: Capybara, Feuersalamander, Lavaschnecke, Glutkäfer, Glühgecko, Rußmännchen) bekommen `u.mw=1` (gesetzt dort, wo `u.aq` gesetzt wird, beim Neubau mit `aq` zurückgesetzt). Die Wassertiere vom Bergsee (`u.aq`) sind unverändert. Wenn weitere Arten ins Moor ziehen, schwimmen sie automatisch.
- **Wasser:** `moorIn(x,z,f)` = im Moorsee (`uvSee` negativ mit Rand, ohne Schlammstellen `uvSchl>0.45`). `seeIn` ist jetzt Bergsee **oder** Moorsee, `seeInB` nur der Bergsee. **Figur (`schwimmBei`) und Boot (`bootFrei`) bleiben absichtlich beim Bergsee** (Moorsee ist nur ca. 0.2 m tief, Oberfläche y 0.09, Boden ca. -0.1, die Figur watet dort wie vorher).
- **Schwimmhöhe:** `wasserPet` nimmt im Moor Wasserlinie 0.09, 55 % der Eintauchtiefe, weniger Auf-und-ab, keine Sprünge (`wm`). Ringe (`welle`) liegen dort auf y 0.1.
- **Zielwahl:** `pickMoor(self)` (vor `tropfen`): im See 5 bis 13 m weiter weg von den anderen Moor-Schwimmern, an Land die nächste freie Stelle im See. Im Wander-Block der Tiere (`petsUpdate`) mit 70 % (im Wasser 85 %), sonst wie vorher (Spielplätze, Heimat). Gemessen: 3 Minuten, 6 Moor-Tiere, 5 bis 15 % der Zeit im Wasser (der Rest sind Spielplätze), keine Fehler/NaN; alle 110 Arten ohne Fehler.

## Pirouette dauerhaft (21.12. 17:55, auf Nisis Wunsch, noch nicht abgenommen)
- Fehler: `SKT.pi` blieb nach der Drehung knapp unter 0 stehen, `findAct` prüfte `!SKT.pi` und blendete den Knopf dann nie wieder ein (und während der Drehung war er weg). Jetzt zeigt `findAct` "Pirouette" immer, solange `skateOn`. `skPiro` merkt sich einen Druck während der Drehung (`SKT.q`), am Ende der Drehung (in `skateStep`) startet sofort die nächste, `SKT.pi` wird auf 0 geklemmt. `q` wird beim Verlassen des Eises zurückgesetzt. Test: 12 s mit Druck alle 0,5 s = 8 Drehungen am Stück, danach Knopf wieder da.

## Moor-Biom hinter Outback + Moor-Bärenwächter (21.12. abends, Steffis Claude, auf Steffis Wunsch, noch nicht abgenommen, Handy-Test offen)
- **Biom 11 (`BIOMES[10]`, `Moor`)**: `req` 2.5e8, `inc`/`kg` 2100000, Moosgrün (`g1` 0x56743e, `g2` 0x4a6836), heller Grünhimmel, Schienen braun (`rail` 0x4e3a26, die Schlussmauer "Ende der Welt – vorerst!" nimmt diese Farbe), Wächter `gd:'moor'` ("Der Moorbär" = der vorhandene `moorWaechter()` mit Holzgeweih, Blattkragen und Blattumhang, unverändert). `GF` hat einen 11. Eintrag. Laufband-Stufen (`TTIER`/`TREAD`) wie beim Outback bewusst nicht erweitert.
- **`DECOR[10]`** (Laufwelt): dunkelgrüne Hügel und Bülten, 8 Tümpel (`moorTuempel`: Schlammring, Wasser in `wm`, Seerosen, rosa Blüte, je 4 Schilfbüschel), Sumpfbäume (`sumpfbaum`, Stützwurzeln, Moosbärte), tote Bäume (`totbaum`), Schilf mit Rohrkolben (`schilf`), Farne, Leuchtpilze (`lpilz`, Kappe in `gl`), normale Pilze, Moosfelsen. Alles `WEICH`. Irrlichter als `particles(10,200,0xd8ff8a,0.3,'ember')`.
- **`PETS[10]`: Steffis Tierliste (21.12. 18:09, Bild von ihr)**, Reihenfolge (Seltenheit: die ersten 8 nach `SPT`, ab Index 8 über `r`): Sumpfgrashüpfer, Wildschwein, Storch, Brüllaffe, Alligator, Reiher, Piranha, Flusspferd, Tapir (r:2), Ameisenbär (r:3), Sumatra-Orang-Utan (r:5). **Alle elf sind seit 21.12. abends von Hand in `NEU` gebaut (`neu:1`), im Stil der Pfauenspinne** (ein `netz` mit Farbfeldern, `smin`/`ell`/`kegel`, Auge/Backen/Linie über die `H`-Helfer; Schlafpose je Tier eigener `zf`-Zweig, `SCHLAF.tief=0`): Wildschwein (Borstenkamm, Rüsselscheibe, Hauer), Tapir (Schabracke), Ameisenbär (Schulterband, Ring an den Vorderbeinen, buschiger Schwanz), Flusspferd (sitzend, Augenhöcker, Zähne), Brüllaffe (Gesicht, Kinnbart, Spiralschwanz), Orang-Utan (Gesichtsmaske, kurze Fellzotteln, dunkle Hände), Alligator (Rückenzacken, Zähnchen), Piranha (Zähne, Flossen als flache Ellipsoide), Sumpfgrashüpfer (Hinterbeine, Fühler, Flügeldecken), Storch und Reiher über den gemeinsamen Baustein `NEU._storch(H,o)` (Optionen `o`: Farben, `schwarzfl`, `haube`, `augenband`, `kopfhell` ...). **Stolperfalle `netz`:** die Farbfelder-Funktion muss genau `cols.length-1` Werte liefern, und frühere Farben haben Vorrang (zuerst Schnauze/Schwarz, dann das breitere Creme). Nur nach Bild angenähert, nicht von Steffi abgenommen; die Platzhalter-Einträge für `BIG`/`MID`/`TINY`/`VIS_STD` blieben.
- **Keine Heimat-Zone:** `ZMETA.moor` ist unverändert (Nisis Moor-Tiere schwimmen im Moorsee). Die elf Tiere laufen frei im Gehege. Wer sie ins Moorgehege holen will: `ZMETA.moor` um `bio:[10]` erweitern (dann schwimmen sie über `u.mw`).
- Getestet: `ek.py pruefen` (`tiere` 126, `waechter` 11, `fehler` leer), `ek.py waechter moor`, `ek.py spiel 10`, Weitansichten des Biomen-Bodens, Tiere wach gerendert. `ek.py` kennt jetzt `moor` in der Wächterliste (Kopfzeile).

## Outback-Tiere nach Steffis Bild (21.12. abends, Steffis Claude, auf Steffis Wunsch, noch nicht abgenommen, Handy-Test offen)
- Bildvorlage von Steffi (11 Tiere, Chibi-Stil). Alle elf laufen weiter unter den Namen aus `PETS[9]`, aber jetzt mit eigenen Details. **Echsen** (`Dornteufel`, `Waran`, `Kragenechse`) laufen über den Echsen-Zweig (`n==='Echse'||...`, in `artVon` bei `'dino'`; vorher fielen sie in den Knochenkönig-Zweig mit Krone und Umhang). Dornteufel orange mit gelben Stacheln und zwei Hörnchen (Farben in `PETS` geändert), Waran olivgrün mit rosa Zunge (`zug`), Kragenechse mit Halskrause aus drei Scheiben hinter dem Kopf. **Sitzer-Zweig** (`ty==='sit'`, benannte Zweige vor `else arme()`): `Känguru` (spitze Ohren, dicker Schwanz, Beutel mit Joey, lange Hinterfüße über `lang` 1.5), `Koala` (große runde Ohren, große dunkle Nase), `Bilby` (lange Ohren mit rosa Innenseite, lange helle Schnauze, Schwanz mit weißer Spitze). **Vögel** (`ty==='bird'`, vor dem Kometenvogel-`else`, der sonst jeden unbenannten Vogel zum Sternenvogel macht): `Emu` (langer blaugrauer Hals, zottelige Federn als `blatt`), `Zebrafink` (orange Wangen, Bänder auf der Brust, orange Flanken), `Rosakakadu` (rosa, weiße Haube mit Schopf, graue Flügel). **Komplett eigener Bau über `CUTE`** (Tabelle vor `makePet`, `g.clear()` und Neuaufbau, auch beim Schlafen gleiche Form): `Vogelspinne` (8 kräftige Beine, große Augen, Taster) und `Ameisenigel` (230 Stachel-Kegel mit Zufallshash `hs`, lange Schnauze).
- **Achtung:** Jeder Vogel ohne eigenen Zweig wird zum Kometenvogel (Sternenflügel). Das trifft aktuell noch die Moor-Vögel `Storch` und `Reiher`. Erst nach Steffis Wunsch ändern (sie hat nur "alle vom Outback" gesagt).
- Nur nach Bild angenähert, nicht von ihr abgenommen. Als Nächstes jedes Tier mit ihr durchgehen (Details wie Gesichtszeichnung, Fellstruktur).

## Asien-Biom hinter Moor: Mondwolf und elf Tiere (21.12. abends, Steffis Claude, auf Steffis Wunsch nach ihren Bildern, noch nicht abgenommen, Handy-Test offen)
- **Biom 12 (`BIOMES[11]`, `Asien`)**: `req` 1.2e9, `inc`/`kg` 8.4e6, hellgrüner Boden (`g1` 0x7fb868), rosa Himmel (`sky` 0xffe2ec), Schienen lackrot (`rail` 0xa83a3a, auch die Schlussmauer "Ende der Welt – vorerst!"), Wächter `gd:'wolf'` ("Der Mondwolf"). `GF` hat einen 12. Eintrag, `particles(11,260,0xffc0d8,0.4,'snow')` = Kirschblütenblätter. Laufband-Stufen wie bei Outback und Moor bewusst nicht erweitert.
- **`DECOR[11]`** (Laufwelt): Hügel, graue Berge im Hintergrund, Kirschbäume (`kirsche`), Bambus (`bambus`), rote Torii (`torii`), Steinlaternen (`toro`, Fenster leuchtet über `gl`), Pagoden (`pagode`), Laternen auf Stangen (`lampion`), Teiche (die Moor-Teiche `moorTuempel`, wiederverwendet), Steine, Farne, rosa Büsche. Helfer stehen direkt vor `const DECOR=[`.
- **Wächter `wolfWaechter()`** (`GUARD.wolf`, `wKit`): sitzender weißer Wolf ohne Steinsockel, zwei hoch aufgerichtete Schweife (je `tube` mit Fellspitzen als `spike`, blau-weiß mit türkisen Enden), rote Zeichen auf Stirn und Nasenrücken, bernsteinfarbene Augen mit roter Umrandung, Wangenfell, Strohseil (zwei verdrillte Röhren) mit zwei roten Quasten und Jadering. `r` 3.6, `h` 13.2. Test: `python3 tools/ek.py waechter wolf`, `ek.py spiel 11`.
- **`PETS[11]` (11 Tiere aus Steffis Bildern, alle von Hand in `NEU`, `neu:1`)** in der Reihenfolge Schimpanse (r0), Indischer Riesenflughund, Manul, Schönlori, Panda (geheim), Binturong, Sichuan-Takin, Roter Panda, Elefant (r2), Nashorn (r3), Tiger (r5). Gemeinsamer Baustein **`NEU._sitz(H,P)`** für Manul, Tiger, Roter Panda, Binturong, Panda (ein `netz`, Zeichnung über Farbfelder `P.feld`, Optionen: Kopf, Ohren, Wangen, Schnauze, `schwanz` und `extra` als Funktionen) und **`NEU._ringe`** (Schwanz aus abwechselnd gefärbten Abschnitten). Einzelbauten: Schimpanse (wie Brüllaffe), Flughund (Flügel als beidseitige `haut`-Membran mit Zackenkante, Knochen als `zug`), Schönlori, Takin (Hörner als `zug`), Elefant (Ohren als flache Ellipsoide, gerollter Rüssel), Nashorn (zwei Hörner, Hautfalten als Farbfeld). Größen in `BIG` (Elefant, Nashorn), `MID` (Tiger, Takin, Panda), `TINY` (Schönlori) und `VIS_STD`. `hs` (Zufallshash) steht jetzt global vor `NEU`.
- **Keine Heimat-Zone** (laufen frei im Gehege). Nur nach Bild angenähert, nicht abgenommen.
- Getestet: `ek.py pruefen`, alle Tiere wach und schlafend gerendert, `ek.py waechter wolf`, `ek.py spiel 11`, Weitansichten der Landschaft.

## Zauberwald-Biom hinter Asien: Waldweiser und elf Baumwichtel (21.12. abends, Steffis Claude, auf Steffis Wunsch nach ihren Bildern, noch nicht abgenommen, Handy-Test offen)
- **Biom 13 (`BIOMES[12]`, `Zauberwald`)**: `req` 5e9, `inc`/`kg` 3.4e7, grüner Boden, fliederfarbener Himmel, Schienen lila (`rail` 0x6a4a9a, auch die Schlussmauer), Wächter `gd:'geist'` ("Der Waldweise"). `GF` hat 13 Einträge, `particles(12,...)` = Glühwürmchen. `DECOR[12]`: Zauberbäume (`zbaum`, gedrehter Stamm, leuchtende Kugeln), Leuchtpilze (`lpilz`), Kristalle (`zkrist`), Teiche mit Leuchtlotus (`zlotus`), Felsen, Farne, Büsche; Helfer stehen vor `const DECOR=[`.
- **Wächter `geistWaechter()`** (`GUARD.geist`, `wKit`): Geisterzauberer ohne Boden: Spiralkörper aus Nebel, Brustpanzer aus Holz mit Ranken, Rindengesicht mit leuchtenden Augen und Moosbrauen, großer blau-weißer Facettenbart, Geweihkrone mit Lotus, Stab mit Spiralhaken und Laterne, Leuchtpilze, Glühwürmchen. `u.r` 3.4, `u.h` 17.2. Test: `python3 tools/ek.py waechter geist`, `ek.py spiel 12`.
- **`PETS[12]` (11 Baumwichtel, alle in `NEU`, `neu:1`, `t:'sit'`)**: Borken-Kerl, Moos-Kerlchen, Blüten-Spross, Pilz-Knirps, Zauber-Spross, Wurzel-Knirps, Zapfen-Wesen, Zweig-Hüpfer, Eichel-Wächter, Herbst-Späher, Ranken-Zwerg. Gemeinsamer Baustein `NEU._wicht(H,P)` (Körper, Kopf, Arme, Füße, Gesicht; Callbacks `kopf`, `extra`, `koerper`, `feld`, Schlafwerte `sHy`/`sHz`) und `NEU._bl` (Blattform als flache Ellipse). Größen in `VIS_STD` (0.7 bis 0.85).
- **Zuhause:** eigene Zone `zauberbaum` (`ST`, wird direkt nach der Korbschaukel in `stBuild` angelegt, `bio:[12]`, Mitte `ZBM`). Sie teilt sich Korbschaukel (2 Plätze) und Höhlenbetten (3 Plätze) mit dem Dschungel (dieselben Spot-Objekte) und hat 4 eigene Sitzplätze vor dem Baum (`act:'sit'`, `zbLW`). `ZMETA.jungle` ist unverändert (`bio:[3]`). Test: alle elf in die Slots, 3 Minuten, in der zweiten Hälfte sind ca. 84 % der Stichproben im Umkreis von 14 m, Spots werden benutzt (spielen, schlafen, sitzen).
- Getestet: Syntax, `ek.py pruefen` (`tiere` 148, `waechter` 13, `fehler` leer), Tiere wach und schlafend, `ek.py spiel 12`. Nicht getestet: Handy, Verhalten der Wichtel am Zauberbaum im Dauerlauf.

## Zwei Bäume am Moor entfernt (21.12. 18:20, auf Nisis Wunsch, noch nicht abgenommen)
- **Knochiger Baum vor der Zauberbaum-Schaukel** (`uvToter`-Aufruf bei (-94.5|52.5) in `ZB.moor`) ist weg. Die anderen zwei knochigen Bäume (-54.8|48.6 und -77.2|53.2, Sumpf/Brücke) bleiben ausdrücklich stehen (Nisi: "sonst KEINEN knochigen Baum"), `uvToter` bleibt also als Funktion. Nicht wieder einbauen.
- **Normaler Baum am Brückeneingang** (Wiesenbaum aus der globalen Würfelfolge bei (-72.09|62.70), kommt vom Moor-Gebiet aus gesehen kurz vor dem Bohlenweg-Anfang bei (-73.6|61.4)): in `WEGBAUM` eingetragen. Das ist der bestehende Mechanismus (Würfelstand bleibt gleich, der Baum wird nur nicht gepflanzt, sein Feststoff-Kreis wird in der Zeile nach den Gebieten entfernt).
- Geprüft: Syntax, Seite lädt, 60 Bilder ohne Fehler, Vorher/Nachher-Bilder von beiden Stellen. Handy nicht getestet.

## Asien-Berg und Japan-Garten (21.12. abends, Steffis Claude, auf Steffis Wunsch nach ihrem Zielbild, Handy-Test offen)
- **Asien-Berg** östlich am Adlerberg (`ASD.A`, Variante A von Steffi gewählt, `asBau`): Nestfelsen, Tempelhügel mit Pagode, Deck, zweiläufige begehbare Holztreppe zum roten Torii, Kirschbäume, Bambus, Steinlaternen. Von der Terrasse Himmelslaternen über den See (`asAct`).
- **Japan-Garten** davor (`GA`, `gaBau`): Koi-Teich (füttern), rote Mondbrücke (begehbar), Trittsteine, Kirschblütenallee, goldener Wunschbaum (`S.wuensche`, max. 12).
- **Sakura** (`asKirsche`, `asSakuraNetz`, `asSakuraMat`): Büschel aus Einzelblüten an feinen Zweigen.
- `ASD.A.box` muss den ganzen Fels umfassen, sonst ist er an der Kante offen (Netz wird dort nicht geschlossen).
- Verworfen (Steffi): Picknickdecken, Teepavillon am Brückenende.
- Getestet: `ek.py pruefen` ohne Fehler, Treppe und Brücke ablaufen, Zaun, Wunschfenster, Koi-Füttern. Nicht getestet: Handy.

## Waldweiser neu nach Zielbild (21.12. spät, Steffis Claude, auf Steffis Wunsch, von Steffi abgenommen, Handy-Test offen)
- `geistWaechter()` komplett ersetzt: Netze kommen aus `geistNetze()` (Dreieckslisten, Koordinaten = Bild-Pixel des Zielbilds), Materialien aus `geistMats()`. Kantiger Kristall-Look, auch der Bart (weiche Bart-Variante wurde probiert und verworfen). Ohne Boden. Ca. 17.500 Dreiecke.
- Bewegt sich nur der linke Arm (`vl`). `u.r` 3.4, `u.h` 17.2 wie vorher.
- Getestet: Syntax, Aufbau aller 13 Wächter mit Ersatz-`THREE` (nur fehlende Bezeichner), Bild aus eigenem WebGL-Testrenderer. **`ek.py pruefen` und `ek.py spiel 12` nicht gelaufen** (three.js fehlte in der Umgebung).

## Moorbär neu nach Zielbild, sitzt und läuft (21.12. spät, Steffis Claude, auf Steffis Wunsch, von Steffi abgenommen, Handy-Test offen)
- `moorWaechter()` komplett ersetzt: Netze aus `moorNetze()` (Dreieckslisten), Materialien aus `moorMats()`. Rund und weich, Geweih und Blätter kantig, ohne Boden. Ca. 45.000 Dreiecke (Sitzen) plus die Laufhaltung.
- Zwei Haltungen: ruht er, sitzt er (wie im Bild). Läuft er, steht er auf allen vieren, Umhang als Decke über dem Rücken. Steffis Vorgabe: nicht sitzend über den Boden rutschen.
- Umschalten über `userData.gang(mv,ph,dt)`, neu in `Guardian.update` aufgerufen. Setzt sich erst nach 0.7 s Stehen wieder hin, sonst zappelt er.
- Getestet: Syntax, Aufbau aller 13 Wächter und `gang` mit Ersatz-`THREE`, Bilder und Lauf-GIF aus eigenem WebGL-Testrenderer. **`ek.py` nicht gelaufen** (three.js fehlte in der Umgebung).

## Japan-Garten: Teich am See, Torii, Ranken, Blumen (21.12. nachts, Steffis Claude, von Steffi freigegeben, Handy-Test offen)
- **Teich und Bergsee** sind eine Wasserform (`gwSd`, `GWL`, `gwBett`): kurzer Hals mit Trittsteinen, flache kantige Ufersteine (`gwStein`) nach Zielbild. Mondbrücke und Teich stehen mit Abstand zum Torii. Verworfen: Bachlauf, lange Bucht, runde Kiesel, dicke Findlinge/hohe Standsteine.
- **Torii** (`asTorii`) groß genug, dass die erste Treppe darunter durchgeht. Steg weiter Richtung Outback (`BS.stegX`), Trauerweide steht westlich vom Teich.
- **Bambus** (`asBambus`) und **Ranken** (`efeuWerk`, auch `bergRanken` am Adlerberg) neu.
- **Pflanzen** (`gaPflanzen`): Blauregen, zwei rote Ahorne, Azaleen, Hortensien, Schwertlilien, Lotus, Blütenpolster; alle Kirschbäume in Asien größer.
- Getestet: `ek.py pruefen` ohne Fehler, Brücke/Steg/Treppe ablaufen, Koi füttern, Wunschfenster. Nicht getestet: Handy. Dreiecke gesamt ca. 8,7 auf 9,7 Mio.

## Vulkangebiet auf dem Moor-Plateau (21.12. spät, Nisis Claude, nach Nisis Zielbild, von Nisi nach Bildern freigegeben, Handy-Test offen)
- **Code:** Block „Vulkangebiet“ direkt vor `ZB.moor`. `VU` hält alle Lagen (2 Vulkane `V`, Quelle `Q`/`Q2`, Lavaseen `SEEN`, warme Steine `STEIN`, Geysire `G`, Höhle `E`, Plattform `P`, Leiter `L`). `vuBau` (Boden, Berge, Deko), `vuFuell` (Kollision), `vuFxBau`/`vuFx` (Lava, Rauch, Dampf, Geysire, Funken).
- **Bauweise:** Berge als weiche SDF-Körper mit Felsnasen (`vuNasen`, keine regelmäßigen Schichten, die lasen sich als Scheibenstapel), Quell- und Lavasee-Ränder je eine zusammenhängende Form (`vuRingGe`, keine Kugelketten), Boden als Plattentextur mit glühenden Adern (`vuTex`, `vuBodenNetz`).
- **Spielen:** Baden in der Quelle (SITZ `bad:'quelle'`, Tiere kommen mit), Leiter auf die Plattform (`st.klettern`, Bodenhöhe `st.kl0`), Station `lava` mit Plätzen an Steinen, Quelle, Höhle und Geysiren. Die Vulkan-Tiere sind aus der Moor-Station hierher umgezogen, im Moor bleibt das Capybara. Zwei Dauerschläfer (Lavakröte, Feuersalamander) auf den warmen Steinen.
- **Verworfen:** Murmel-Steine, pfannkuchenflache Stufen, schwebende Kugeln am Höhleneingang, klobige Felsen an der Vorderkante, Perlenreihen aus kleinen Steinen, glatte Lehmwand. Geysire standen zuerst zu dicht an der Leiter.
- **Getestet:** `ek.py pruefen` ohne Fehler, Laufen/Springen gegen Berge, Zäune, Leiter hoch und runter, Deckkanten, Baden, Lauf aller Tierarten bei Tag und Nacht ohne NaN. Nicht getestet: Handy. Laden im Software-Renderer nicht messbar langsamer.
- Ein noch älterer Entwurf vom selben Abend wurde komplett verworfen (sah aus wie gestapelte Klötze).

## Vulkangebiet Feinschliff: Felskante, Rampe, Reinspringen, Geysire (21.12. nachts, Nisis Claude, von Nisi nach Bildern freigegeben, Handy-Test offen)
- **Felskante** (`vuKanteGe`): lose Randsteine ersetzt durch eine durchgehende Wand an West- und Vorderkante, ums Eck und ein Stück an der Rampe hinauf. Je Spalte ein Höhenprofil nach außen; Fußhöhe geglättet, sonst franst die Ecke aus.
- **Rampe** (`uvH`): links schmalerer Übergang und gerade Vorderkante an der Ecke (vorher breite glatte Schräge zur Wiese). Von der Rampe kommt man an der Kante noch zu Fuß hoch.
- **Quelle:** reinspringen (`vuSprung`), Sprungtaste oder Stick springt wieder raus (`badRaus`). Ränder mit Sprung überwindbar. Schild steht neben dem Überlauf.
- **Geysire** (Steffi fand sie komisch, Nisi mochte sie): Fontäne und türkises Wasser bleiben, Becken und Schlot aus dem Quellenstein (`vuRingGe`), bunte Teller und Kristallzähne raus.
- **Kleinkram:** Baumstumpf aus dem Laufweg nach vorne links, Zaunblumen neben dem Vulkan entfernt, V1 im Westen beschnitten.
- **Getestet:** `ek.py pruefen` ohne Fehler (mit längerem Ladezeitlimit, der Rechner war langsam), Reinspringen von allen Seiten, Rampe hoch, Westzaun. Nicht getestet: Handy, ob Tiere beim Reinspringen mitkommen.

## Vulkangebiet: Gesteinsstruktur, Wiesenkante, Geländer (22.12. kurz nach Mitternacht, Nisis Claude, von Nisi nach Bildern freigegeben, Handy-Test offen)
- **Felsen** (`vuMat`, `vuFelsTex`): kachelbare 512er-Textur (Blöcke, Ritzen, Farbton), dreiseitig aufgetragen, Relief über Normalen-Störung. Gilt für Berge, Ränder, Kante und Steine. Erste Fassung war zu knittrig. Ringsteine und Brocken kantiger, kleine Steine tiefer im Boden. Bei Ruckeln am Handy hier zuerst sparen (6 Texturzugriffe je Pixel).
- **Kante zur Wiese** an der Rampe: feste, leicht gewellte Linie `vuZG` (vorn) und `vuXO` (rechts), Bodenplatten werden genau darauf gezogen, dunkler Saum. Der Sand-Weg auf der Rampe in `uvFarbe` ist raus (verwischte die Kante).
- **Geländer:** Höhlenberg um die Plattform weiter und weich ausgeschnitten, Pfosten stecken nicht mehr im Fels.
- **Drei tote Bäume** zusätzlich (West-Rand, vorne, zwischen Vulkan 2 und Höhle).
- **Getestet:** `ek.py pruefen` ohne Fehler, Rampe und Kante ablaufen. Nicht getestet: Handy.

## Kugelfisch, Roboter, Rochen, Kapuzineräffchen neu (22.12., Nisis Claude, nach Nisis Zielbildern, von Nisi nach Bildern freigegeben, Handy-Test offen)
- **Code:** die vier Builder gleichen Namens neu, dazu Helfer in `NEU`: `_vm`, `_mal`, `_treff`, `_blick` (eingelassene Glanzaugen), `_zu` (Schlaflider), `_flosse`. `PETS`-Farben von Rochen und Äffchen angepasst. Alle vier mit eigener Schlafpose.
- **Kugelfisch:** Mund erst im zweiten Anlauf richtig (kleines Schnäuzchen mit Sichelmund, weißer Bauch darf nicht in die Sichel ragen).
- **Äffchen:** Fellkranz und Brustfell sind aus Kopf und Körper herausgewölbt (keine aufgesetzten Büschel: die sahen erst stachelig, dann nach Popcorn aus). Körper nach den Ansichten im Zielbild vermessen, Kopf wird als Gruppe leicht verkleinert (`vorKopf`). Vorher als „dürr“ und „breitbeinig“ (A-förmige Beine) abgelehnt.
- **Aufwand:** mehr Dreiecke als vorher (Äffchen ca. 41 auf 56 Tsd., Kugelfisch 27 auf 35, Rochen 19 auf 31, Roboter 26 auf 43), Bauzeit pro Tier länger. Bei Ruckeln hier zuerst gröber vernetzen.

## Asien: Feigenbaum, Tierbereich, Brücke, Laternenplatz (22.12., Steffis Claude, von Steffi nach Bildern freigegeben, Handy-Test offen)
- **Feigenbaum** mit Luftwurzeln und Seil: vom Land greifen, schwingen, mit Salto in den See. Bambus für die Koalas dazu.
- **Tierbereich** für die 11 Asien-Tiere (`asienBau`): Äste, Lianenschaukeln, Flughund kopfüber, Kletterfels, Sonnenstein, Elefanten-Dusche, Tiger schwimmt, Matschstellen im Moor.
- **Mondbrücke:** man läuft seitlich nicht mehr raus (`gaGelaender`).
- **Blauregen** jetzt ganz lila. **Laternenplatz** auf der Terrasse (`asLaternenplatz`).
- **Wasserspiel** oben am Wunschbaum ohne Steine, Trauerweide vor der Brücke entfernt.
- **Getestet:** `ek.py pruefen` ohne Fehler, Brücke/Steg/Treppe/Wege ablaufen, Seil und Sprung, Zaun unverändert. Nicht getestet: Handy.

## See-Insel und Kletterbaum (22.12., Steffis Claude, von Steffi nach Bildern freigegeben, Handy-Test offen)
- **Insel** nach hinten (`BSI`), Uferrand aus flachen Steinen, wenige Blütenkissen, Baum ganz grün, fünf Liegeplätze für die Seebewohner.
- **Fehler behoben:** Plätze ohne `lift` schiebt die Spot-Nacharbeit aus Hindernissen heraus, auf der Insel also an den Rand ins Wasser. Die Liegeplätze haben jetzt `lift:2`, die Tiere hüpfen hoch.
- **Kletterbaum** (`kbBau`, `KB` bei 79/55): Äste zum Dösen, Lianenschaukeln, Schattenplätze. Steg bleibt frei, Weg am Schneegebiet frei.
- **Getestet:** `ek.py pruefen` ohne Fehler, Steg/Brücke/Wege ablaufen, Tiere laufen vom Asien-Bereich zum Baum. Nicht getestet: Handy.

## Mondwolf neu nach Zielbild (22.12., Steffis Claude, von Steffi nach Bildern freigegeben, Handy-Test offen)
- **Code:** Block ab `/* Mondwolf: Netze als reine Dreieckslisten` in `index.html`: `wolfNetze()` (läuft im Worker), `WOLF_TEX` (Ausschnitte aus den Zielbildern für Gesicht und Monde), `wolfMats` (Shader-Zusatz), `wolfWaechter()`.
- **Fell:** runde Büschel mit Querschnitt (`locke`). Flache Haarblätter und aufgemaltes Kopffell sahen von schräg wie Scherben und Schmiere aus, nicht wieder so bauen.
- **Aufwand:** ca. 198.000 Dreiecke, Bau ca. 1,5 s am Rechner. Bei Ruckeln hier zuerst gröber.
- **Getestet:** Skripte parsen, `wolfNetze` einzeln ohne NaN, alle Wächter bauen im Stub. Nicht gelaufen: `ek.py pruefen`, Handy.

## Meganeura und Galaxie-Schmetterling neu, Flügelschlag (22.12., Nisi, nach Bildern und Film freigegeben, Handy-Test offen)
- **Vorlage:** zwei Gemini-Bilder, Körper auf Nisis Wunsch schlanker. Wach und schlafend. Helfer `_fluegel`, `_leib`, `_verlauf`, `_insbein`, `_eigenlicht`.
- **Flügel** liegen in eigenen Gruppen (`userData.fl`), Schlag in `schwirrFluegel`: im Flug schnell, im Sitzen klappt der Falter langsam, im Schlaf still.
- **Verhalten** (`schwirrStep`, `u.schwirr`): fliegen, landen und sitzen, schlafen (nachts öfter), Pirouette. Ruhende werden nicht zum Spielen abgeholt.
- **Fehler behoben:** `folge()` hat `u.fw` (das Flugobjekt) als Zeitzähler benutzt. Lieblingsvögel verloren das Fliegen, und jedes Lieblingstier über 22 m Abstand warf einen Fehler. Zähler heißt jetzt `u.nachz`.

## Beschleunigung: Welt in Kacheln (22.12., mit Steffi)
Auf dem Handy ruckelte es. Ursache: wenige riesige Netze (Radius bis ca. 130) wurden bei jedem Bild komplett gezeichnet, auch noch einmal für den Schatten. `kacheln(world,32)` teilt beim Start alle statischen, undurchsichtigen Netze mit mehr als 6000 Dreiecken und Radius über 20 in Kacheln (gemeinsame Punktdaten, nur eigene Index-Listen). Optik unverändert (Vergleich im selben Seitenaufruf, mit einer Vorversion der Grenzwerte: kein abweichender Bildpunkt). In der Messung ungefähr 50 bis 65 % weniger Dreiecke pro Bild inklusive Schatten, dafür etwa 15 bis 25 % mehr Zeichenaufrufe. Gilt für die ganze Welt, auch Nisis Bereiche. Auf dem Handy noch nicht getestet. Falls es nichts bringt oder etwas fehlt: diesen Commit zurücknehmen.

## Mondwölfchen und magisches Ei (22.12., Steffis Claude, von Steffi nach Bildern freigegeben, Handy-Test offen)
- 12. Tier in Asien (`PETS[11][11]`), neue Seltenheit `RAR[6]` „Magisch“ (Faktor 120, Brutfaktor 5, `p:0`). Das Ei erscheint nur über `resetEggs` mit `MAGIE_P=0.04` je Runde, immer in Asien. Der +10-%-Bonus für Asien braucht es nicht (`biomVoll`).
- Code im Mondwolf-Block: `wolfBaby` (der Wächter in Babymaßen, aus `wolfNetze(2)`), `babyAugen`, `wolfKind` (Netze einmal im Worker gebaut, alle Babys teilen sie), `wolfEi`/`magieEi`. Rund 74.000 Dreiecke je Baby.
- Augen: zwei eigene Paare, umgeschaltet in `onBeforeRender`: klein und dunkel, ^^ beim Kuscheln/Füttern/Spielen/Pflegen (`petA`) und sonst alle 7 s kurz. Schlafend geschlossene Bögen.
- Schläft auch unter dem Kletterbaum. Ei: Perlmutt, rote Zeichen des Wolfs, Strohseil, Jadering, Quasten, Funkelsterne.
- Geprüft: Skript parst, Worker-Code läuft allein ohne NaN, Ei/Tier/Schlafposen bauen im Stub ohne three.js. Nicht geprüft: im laufenden Spiel, `tools/ek.py`, Handy.

## Greif nach Steffis Zielbild (22.12., Steffis Claude, von Steffi nach Bildern freigegeben, Handy-Test offen)
- Ersetzt den alten Greif aus zwei Kugeln. Zielbild: weiches 3D-Spielzeug, dazu große Augen mit Wimpern aus ihrem zweiten Bild.
- `greifNetze(art)` baut eigene Netze (0 sitzt mit Flügeln, 1 schläft, 2 gekuschelt), `greifKind` hängt sie ein. Im Worker geformt, ohne Worker oder mit `SOFORT` direkt. Er ist darum beim allerersten Mal ein paar Sekunden unsichtbar.
- Flügel: zwei Gruppen mit Drehpunkt in `userData.fw.piv` (links, rechts). Kein allgemeines Einkuscheln, die Liegehaltungen sind eigene Netze.
- Dreiecke: sitzend ca. 50.000, liegend ca. 40.000.
- Schnabel: erst als runder Klumpen abgelehnt ("furchtbar"), jetzt aus Längsschnitten (Nasenrücken, Haken, Mundkante, Unterschnabel). Augen berühren den Schnabel nicht.
- Geprüft: Skript lädt, alle Posen im Ersatz-Test ohne Fehler, Worker-Code allein ohne NaN. Nicht geprüft: laufendes Spiel, `ek.py`, Handy. Bilder aus eigenem Zeichenprogramm, nicht aus three.js.

## Ruckeln: Tier-Anstoß und Laufband (22.12., mit Steffi)
- `nahNeu`/`nahBei`: Hindernisse in 4-m-Zellen, nur während `petsUpdate` im eigenen Gehege. Gleiches Ergebnis in 60.000 Stichproben; `update()` mit 150 Tieren auf dem Rechner 6,9 → 3,5 ms.
- `setTread` baute neue ungekachelte Netze, die Beschleunigung ging bis zum Neuladen verloren. Jetzt wird danach neu gekachelt.
- Offen: erstes Hinlegen/Kuscheln baut das Tiermodell neu (bis ca. 0,4 s auf dem Rechner). Handy-Test offen.

## Kletterbaum ohne Hügel (22.12., mit Steffi)
- Hügel und Randsteine entfernt, der Baum wurzelt direkt im Boden (Wurzeln, Farne, Schlafplätze abgesenkt). Von Steffi nach Bildern freigegeben. `ek.py pruefen` ohne Fehler, Handy-Test offen.

## Elefant neu nach Zielbild (22.12., mit Steffi)
- `NEU['Elefant']` neu: Rumpf, Kopf, Ohren als weiche Netze, Rüssel als glatte Kurve mit Falten, Nasenlöchern und rosa Spitze, Zehennägel, Schwanzquaste. PETS-Farben 0xa2a8b4/0xeeb4b6.
- Mund: aufgesetzte kleine Fläche nur zwischen den Stoßzähnen, Konstante `MUND` ('B' klein offen, gewählt; 'A' zu).
- Abgelehnt: braune Striche und huppeliger Rüssel; offener Mund mit Vertiefung (sah erstaunt/ängstlich aus); breites Grinsen ("Riesenmund").
- Dusche: `ruesselSpritz` an die neue Rüsselspitze angepasst.
- Netz-Dreiecke: wach ca. 42.000, schlafend ca. 40.000.
- Geprüft: `node --check`, wach und schlafend im Ersatz-Test ohne Fehler/NaN. Nicht geprüft: laufendes Spiel, `ek.py pruefen`, Dusche, Handy. Bilder aus eigenem Zeichenprogramm, nicht aus three.js.

## Urzeit-Land mit Seilrutsche (22.12., Nisi)
- Rechts vom Vulkan auf zwei Ebenen: glatter Langhals auf dem Plateau (Leiter, Schwanz als Rutsche), Rippenhöhle mit Schädel und Farnbetten, Nest mit Eiern und Baby unten, Felsen mit Nestern für Flugsaurier (nur fliegende Tiere) unten rechts in der Ecke, Stufen, Felswand an der Kante, Bernstein, Pflanzen, gemalter Boden.
- Seilrutsche von der Vulkan-Aussichtsplattform (Geländer dort nach Osten offen), Figur und Tiere. Flugsaurier sind vom Bergsee hierher umgezogen, die alte Moor-Plateau-Deko im Gebiet ist raus.
- Abspecken auf Nisis Sorge: Untergrund kostet wenig (Bild plus ca. 21.000 Dreiecke), teuer waren die kleinen Kugeln. Mit `diBall` kommen ca. 385.000 statt 620.000 Dreiecke dazu. Blick aufs Gebiet ca. 1,38 statt 1,03 Mio. Dreiecke pro Bild.
- `ek.py pruefen` ohne Fehler. Handy-Test offen.

## Greif: Kinn und Halskrause mit fließendem Übergang (22.12., Steffis Claude, von Steffi nach Bildern freigegeben, Handy-Test offen)
- Kinn: zusätzliche Ellipse in `kopf` (y 1.99, z 0.6).
- Halskrause neu als ein Höhenfeld um die Hochachse (216 x 36): zwei Reihen spitzer Federzungen (`OBEN`, `UNTEN`), Kerben, feine Strähnen (`STR`), leichter Schwung zur Mitte.
- Übergang: nah am Kopf übernimmt der Kragen Normale und Farbe des Kopfes (auch liegend, über `zuKopf`), dadurch keine sichtbare Naht.
- Büschel an Wangen, Ohren und Schopf als breit angewachsene Zacken (`zacke`), nach hinten geschwungen; Nacken weiß.
- Verworfen: einzeln aufgelegte Federn (Schuppen), dritte Federreihe (Tannenzapfen).
- Dreiecke: sitzend ca. 53.000, schlafend 45.000, gekuschelt 47.000.
- Geprüft: Skript-Check, Ersatz-Test `makePet` (alle 3 Posen, Mutation), Worker-Code allein ohne Fehler/NaN. Nicht geprüft: `ek.py pruefen`, laufendes Spiel, Handy. Bilder aus eigenem Zeichenprogramm, nicht aus three.js.

## Wasserfall-Terrassen (22.12., mit Steffi, hochgeladen)
- `wfTerrassen`: Sinterbecken im Bergsee vor dem Adlerberg-Fall, Felswand, zwei innere Fälle aus dem Teich. Abgespeckte Fassung: weniger, größere Blüten; Rankenblätter 16 Dreiecke; weniger Gischt; Pflanzen ohne Schatten.
- `wfBecken`/`wfDrin`: Wassertiere werden um die Becken herumgeführt (im Test 0 von 6000 Stichproben darin). Spielfiguren können durchschwimmen.
- Bei Ruckeln rückgängig: diesen einen Commit per `git revert` zurücknehmen. Handy-Test offen.

## Alligator und Flusspferd neu, eigener Entwurf (22.12., Nisi)
- Versuche 1:1 nach den Rundumbildern (Gemini, ChatGPT) gefielen Nisi nicht. Abgenommen ist der eigene Entwurf im Stil der alten Lieblinge; das Zielbild dient nur als Anregung.
- Bauweise (`NEU.Alligator`, `NEU.Flusspferd`): Körper, Kopf, Schnute und Beine als ein `netz`, keine sichtbaren Bein-Oberkanten. Große glänzende Augen mit weißem Rand und zwei Glanzpunkten, rosa Bäckchen, eine Mundlinie, Zähnchen darunter.
- Schlaf: flach auf dem Bauch, Kinn am Boden, Pfoten nach vorn, geschlossene Lidbögen, `userData.fest=1`.
- Neue Farben in `PETS`. Dreiecke: Alligator ca. 44.000, Flusspferd ca. 49.000. `pruefen` ohne Fehler, Handy-Test offen.
- Nächste Schritte: die übrigen Moor-Tiere nach demselben Rezept, immer ein paar auf einmal.

## Roter Panda neu nach Zielbild (22.12., mit Steffi)
- Nach Steffis 360°-Rundumbild (sitzendes, flauschiges Baby). Runde 1 wirkte ihr „verwaschen“, Runde 2 (schärfer, feiner) hat sie nach Bildern freigegeben.
- Bauweise (`NEU['Roter Panda']`, eigenständig, ohne `NEU._sitz`): Kopf und Körper als `netz`, an den Farbkanten verfeinert (`scharf`); Fellhärchen als einzelne Dreiecke (`haare`); Ohren aus eigenen Gittern; Bernstein-Iris vor den `eyeM`-Augen; eigener Ringelschwanz; schlafend eingerollt.
- Dreiecke ca. 62.000 wach, 49.000 schlafend. Bei Ruckeln zuerst die Dichte bei `haare` senken.
- Geprüft: Syntax, keine NaN, Normalen und Farben vorhanden. Nicht geprüft: im Spiel, `pruefen`, Handy (Bilder aus eigenem Zeichenprogramm).

## Regenbogenschlange nach Zielbild und Rundum-Ansicht (22.12., mit Steffi, freigegeben „perfekt“)
- `schlangeNetze()` (läuft im Worker, eigenständig) + `regenWaechter()`. Ersetzt den Schlauch mit Textur (`regenTex` ist raus).
- Drachenkopf (`netz`) mit ebenen Augenmulden, Bernsteinaugen, Stirnjuwel, Hörnern, Blattkamm, Seitenflossen; Schuppen als kleine Kissen im Rautengitter (Farbverlauf `VERLAUF` vom Rücken zum Bauch), Bauchplatten, Rückenflosse, zwei Ketten, roter Felssockel mit Treppe.
- Spiel: Kopf wiegt und züngelt ab und zu (`u.show`), Flossen als `u.wings`. Ca. 80.000 Dreiecke; bei Ruckeln zuerst Schuppen gröber (`NU`, `ds`, `FEIN`).
- Geprüft: Syntax, alle Wächter bauen im Ersatz-Test, Worker-Code ohne NaN. Nicht geprüft: im laufenden Spiel, `pruefen`, Handy (Bilder aus eigenem Zeichenprogramm).

## Phönix neu nach Zielbild (22.12., mit Steffi, hochgeladen)
- `phoenixNetze(art)` (0 steht, 1 schläft, 2 gekuschelt), wie beim Greif einmal im Worker geformt und geteilt; Material `phoenixGlut` leuchtet leicht. Ca. 47.000 Dreiecke stehend.
- `ek.py pruefen` ohne Fehler, Handy-Test offen.

## Hinlegen gestaffelt, Testversion (22.12., Steffi und Nisi)
- Gegen kurze Haker: `petPoseSpar` baut ein neues Liege-/Schlafmodell nur im Umkreis `POSE_NAH`=30 um den Spieler und höchstens alle `POSE_PAUSE`=600 ms; weiter weg bleibt das Tier stehen, fertige Modelle schalten wie bisher um.
- Abschalten: `POSE_SPAR=false`. Handy-Test offen.

## Sichuan-Takin neu nach Zielbild (22.12., mit Steffi, hochgeladen)
- `NEU['Sichuan-Takin']` komplett neu: Kopf, Hals, Rumpf, Beine und Schwanz als ein `netz`, eigene Fellsträhnen (`haare`, je ein Dreieck), Kuhohren, geriffelte Hörner, je Fuß zwei runde Klauen, stehend und liegend schlafend. Ca. 45.000 Dreiecke stehend, 40.000 schlafend.
- Kinnbart: `bartF` (voller Kern plus Zottelspitzen `ZOTTEL`, am Kopf angewachsen), zweite Fellschicht darauf. Farbe leicht Richtung `schatten`, nach unten zeigende Normalen vorn etwas angehoben (sonst dunkle Fleckchen).
- Runden: glatter Latz mit Bogenkante wirkte wie ein Kragen (abgelehnt). Gewollt war das haarige Kinn wie zuerst, nur ohne Löcher. Danach war der Bart zu hell, an die Fellfarbe angeglichen.
- Geprüft: Syntax, Netze ohne NaN (wach und schlafend). Nicht geprüft: im laufenden Spiel, `pruefen`, Handy (Bilder aus eigenem Zeichenprogramm).

## Moorbach und Quellenablauf (22.12., Nisi, hochgeladen)
- Schmaler Moorbach: vorher Teichwasser-Band plus separater Wasserfall (sah abgeschnitten aus). Jetzt ein durchgehendes Band vom Teich bis unten (`uvRinnePfad`, `uvRinne`), Uferkiesel und Gras in Grüppchen (`uvRinneUfer`, durchlaufbar).
- Ablauf der heißen Quelle: `VU.Q2` an die Quelle gerückt, Ränder berühren sich; kurzer Wasserfall mit Schaum von Becken zu Becken (`vuAblaufKurve`). Steinspitze im unteren Becken über `frei` in `vuRingGe` gekappt.
- Verworfen: Felsrinne unter dem alten Wasserband (aus der Spielkamera unsichtbar, Band lag weiter quer über dem Wasser).
- `ek.py pruefen` ohne Fehler, Handy-Test offen.

## Binturong neu nach Zielbild (22.12., mit Steffi, hochgeladen)
- `NEU['Binturong']` komplett neu, nutzt `_sitz` nicht mehr: sitzend, Kopf und Rumpf je ein `netz`, eigene Zotteln (`haare`, jede sechste Strähne hell), helle Brauen, runde Ohren mit cremefarbenen Büscheln, Bernsteinaugen, Schnurrhaare, Krallen, buschiger Schwanz. Schläft eingerollt, Schwanz um die Pfoten. Ca. 62.000 Dreiecke wach, 56.000 schlafend (etwa wie Roter Panda).
- Gegenüber dem Bild: Fell wirkt strähniger, Ohren von der Seite schmaler (Steffi so freigegeben).
- Geprüft: Syntax, Netze ohne NaN (wach und schlafend). Nicht geprüft: im laufenden Spiel, `pruefen`, Handy (Bilder aus eigenem Zeichenprogramm).

## Regenbogenschlange schlängelt sich vom Felsen los (22.12., mit Steffi, nach Testvideo freigegeben)
- Wunsch: beim Eierklau nicht mehr samt Stein hinterherlaufen, sondern sich losschlängeln.
- `userData.fest`: der Wächter bleibt daheim (kein Entgegenlaufen/Patrouillieren), schaut nur mit Kopf und Hals zum Spieler. Die Klasse setzt `userData.heim` und gibt `u.gang` den Zustand mit.
- `anker` hebt die Bewegung des Wächters auf: Fels und Windungen bleiben am Heimplatz. Leib = `SkinnedMesh` mit 78 Knochen entlang der Mittellinie (`knochen` und je Ecke `s` aus `schlangeNetze`).
- `schlangeWeg` (reine Rechnung): Ruhe = genau die modellierte Haltung; Jagd = der Leib folgt der Spur des Kopfs, Knochenabstand bleibt gleich; Heimkehr = er legt sich wieder in die Windungen. Boden-Höhe kennt Fels, Treppe und Felsnadel (`boden`, `nadel`): bei Änderungen am Sockel mitpflegen.
- Geprüft: Syntax, alle 13 Wächter im Ersatz-Test, Ablauf sitzen/jagen/heim/zweiter Klau/Zurücksetzen mit der echten `Guardian`-Klasse (Ersatz für three.js). Nicht geprüft: Handy, `pruefen`.

## Avatar neu nach Zielbildern (22.12., Nisi, nach Bildern freigegeben, Prüfung im Spiel und Handy offen)
- **Vorlage:** Nisis "code-freundliche" Rundumsicht (5 Ansichten). Zum Prüfen die Vorlage deckungsgleich darüberlegen, nicht nur daneben.
- **Gesicht/Kopf:** neue Kopfform (`kopfP`, `KINN`), Augen und Mund in `augeMat`/`mundMat`, ohne Nase und Brauen, Haut mit warmem Schatten (`hautMat`), flache Ohren (bei langen Frisuren weg), Haare mit Strähnenglanz.
- **Körper:** Birnenrumpf (`CHP`), Kugelhände, flache Schuhe. Latzhose als ein Stück (`latzKante`, `latzhose`), Beine biegen die Hose per Shader mit (`hoseBiegt`). Tierkostüme: schmalerer Fellarm (`chArmFell`).
- **Abgelehnt:** eckiger Kopf, Kinn nach hinten, runder Unterkörper ("Windel"), Bauch vorne statt Po hinten, Knick/Deckel am Beinansatz, Querwulst an der Taille (wirkt dick).
- **Bewusst anders als die Vorlage:** Bauch von der Seite flacher, Taille etwas schmaler, Haare hinten kürzer.
- **Offen:** restliche Kleidung aufhübschen.

## Nashorn neu nach Zielbild (22.12., mit Steffi, hochgeladen)
- `NEU['Nashorn']` komplett neu: Panzernashorn-Baby, Körper als ein `netz`, Panzerfalten als Rillen plus feine Linien (Tabellen `HALS`, `HALS2`, `SCHULTER`, `HUEFTE`, `PLATTE`, `AERMEL`, `HOSE`), zwei Hörner mit Hautwulst, Trichterohren mit Haarspitzen, Kulleraugen, rosige Backen, Lächeln als Linie auf der Haut, schräge Nasenlöcher, Zehennägel, Quastenschwanz, Schlafpose. Ca. 65.000 Dreiecke wach, 53.000 schlafend.
- Erste Fassung nicht abgenommen: Striche wirkten zufällig, er wirkte älter. Danach Gesicht neben dem Zielbild nachgezeichnet; die feinen Stirn- und Schnutenfalten aus dem Bild bewusst weggelassen.
- Geprüft: Syntax, Netze (wach und schlafend), Hauptnetz ohne offene Kanten. Nicht geprüft: im laufenden Spiel, `pruefen`, Handy (Bilder aus eigenem Zeichenprogramm).

## Indischer Riesenflughund neu nach Zielbild (22.12., mit Steffi, hochgeladen)
- `NEU['Indischer Riesenflughund']` komplett neu: Körper und Kragenwulst als ein `netz` (`grund`, `kragen`, `leib`), Flauschkragen aus Zotteln und Strähnen, Wangenzacken als flache Linsen mit Kopf-Normalen (im `netz` wären so feine Spitzen zerbröselt), Kulleraugen mit Iris, zwei Zähnchen, Spitzohren, Flügel als Umhang mit Fingerknochen und Daumenkrallen, Füße mit drei Zehen. Schlafpose: in die Flügel gewickelt, Daumen halten die „Decke“.
- Flügelhaut richtet sich nach `grund` (ohne Kragen), damit sie unter dem Kragen verschwindet statt durch ihn durchzustechen.
- Ca. 70.000 Dreiecke wach, 59.000 schlafend. Hängt an drei Stellen in `asienBau` (`act:'kopfueber'`): bei Ruckeln hier abspecken.
- Geprüft: Syntax, Netze (wach und schlafend). Nicht geprüft: im laufenden Spiel, Kopfüberhängen (Fußposition nur gerechnet), `pruefen`, Handy (Bilder aus eigenem Zeichenprogramm).

## Moosgolem Claude an der Schaukel (22.12., mit Steffi, hochgeladen)
- Neu nach Steffis Zielbild (`golemBauen`, `GOLEM`, `GOLEM_WORTE`, `golemInit`/`golemAct`/`golemHallo`/`golemUpdate`), hinten beim Zauberbaum neben dem Vulkanplateau. Den Namen haben Steffi und Nisi ausgesucht.
- Schläft als bemooster Fels mit Pilzen; „Hallo sagen“ weckt ihn, „Tschüss sagen“, Weggehen (> 20) oder 45 s schicken ihn schlafen. Rätsel und Belohnungen bewusst noch nicht.
- Gesicht: glatte runde Kugel, Fugen und Lächeln als Canvas-Textur nachgezeichnet, zwei dicke Brauensteine. Viele einzelne Gesichtssteine wurden abgelehnt (wirkten wie Kacheln).
- Ausdruck Variante B abgenommen: Brauen innen hoch (`BU`/`BO`), große Kulleraugen, kleines Lächeln, Kopf leicht schief. Steffi wollte „armer Kerl, helft mir“, nicht traurig.
- Ca. 89.000 Dreiecke wach, 102.000 schlafend. Bei Ruckeln hier abspecken (Moos, Steinplatten). `golemInit` läuft an einer Stelle, die mehrfach aufgerufen wird (Wächter `if(GOLEM.o)return`).
- Geprüft: `pruefen`, Aufwachen/Einschlafen und Kollision im laufenden Spiel. Nicht geprüft: Handy (Ruckeln, Ladezeit).

## Borken-Kerl neu nach Rundum-Blatt (22.12., mit Steffi, hochgeladen)
- Erster von 11 Zauberwald-Wesen, neu nach Steffis 360°-Blatt (dort „Baumgeist“): glatter Stamm mit Bauch, gemalte Maserung und Astringe, Lachmund, Astarme, Blätterkrone aus gelappten Blättern, Eichel.
- `wichtNetze(art,lage)` (läuft allein auch im Worker) + `wichtKind(art,lage)` wie beim Wolf: Netze einmal je Art und Lage, alle Borken-Kerle teilen sie. `art 0` = Borken-Kerl; weitere Wesen als eigene Zweige.
- Ca. 41.000 Dreiecke, Formen dauert im Test ca. 1,4 bis 3,5 s (im Worker, das Spiel läuft weiter).
- Schlaf- und Liegepose: noch nicht abgenommen, deshalb steht er vorerst in allen Lagen wie wach (`SCHLAF=null`). `lage 1/2` ist in `wichtNetze` schon angelegt.
- Geprüft: Syntax, Netze (kein NaN), Bau über `wichtKind` mit Attrappen statt three.js. Nicht geprüft: im laufenden Spiel, `pruefen`, Handy (Bilder aus eigenem Zeichenprogramm).

## Umhang, Bewegung und Knie (22.12., Nisi)
- Umhang der Chibi-Figur neu (`chUmhang`): Stoff mit Falten, rundem Saum, Kragen, goldener Schließe; weht beim Laufen, endet beim Sitzen an der Hüfte. Tiere mit Schwanz bekommen ihn kurz, der Fuchsschwanz hängt dann tiefer. Andere Figuren nutzen weiter `backOn`.
- Bewegung (`lebendig`): Arme hängen im Stehen und Laufen lockerer als in der Grundpose (`spreiz - locker`), Ellbogen leicht gebeugt (`chEllbogen`), atmen, umschauen, federn, in Kurven legen, beim Landen nachgeben.
- Knie (`chKnie`): verformt die Beinnetze je Figur und führt den Schuh mit; `sitzen` streckt sie vorher.
- Von Nisi als Video abgenommen („lad mal hoch“). Handy-Test offen.
- Noch offen aus dem Menü (Nisi findet sie nicht schön): Tier-Avatare, übrige Rücken-Sachen, Kleid, Tutu, Hoodie, Hüte (Katzenohren und Hörner verschwinden hinter Space Buns).

## Manul neu und Laufen auf vier Beinen (22.12.)
- Steffis Wunsch: Manul nach Zielbild (Gesichtszeichnung wie im Bild, Augen dezenter) und die zuletzt neu gebauten Tiere sollen auf allen Vieren laufen statt sitzend zu hüpfen. Von ihr freigegeben („kannst du alles hochladen“).
- Manul: eigene Methode (Netze + Fellhärchen), ca. 84.000 Netz-Dreiecke wach, 73.000 schlafend. Mandelaugen mit aufliegendem Oberlid, Kajalring, zwei Schnurrhaarpolster, Stirnflecken, Wangenstreifen, Ringelschwanz.
- Laufen: Beine schwingen im Vertex-Shader, diagonal versetzt (`GANG`, `gangAttr`, `gangMat`, `gangSchritt` vor dem Flugteil). Schatten der Beine bleibt ruhig.
  - Elefant, Sichuan-Takin, Nashorn stehen schon: nur Beinbewegung.
  - Manul, Roter Panda, Binturong: Steh-Modell beim Loslaufen (`p.lauf` → `LAUF`, Lage 3), im Stehen wieder die Sitzhaltung. Wird beim ersten Mal gebaut (auch weiter weg als `POSE_NAH`).
  - Indischer Riesenflughund: Flug-Modell mit ausgebreiteten Flügeln, schwebt ca. 0,65 hoch und schlägt (Drehgruppen an der Schulter, `userData.fluegel`).
- Geprüft: eigener Testzeichner (Gangbilder), `node --check`, Shader-Teil in Chromium übersetzt, Logik mit Attrappen; Sitzen/Schlafen von Panda, Binturong, Flughund pixelgleich. Nicht geprüft: im laufenden Spiel, `ek.py pruefen` (hier kein three.js), Handy.

## Blüten-Spross neu nach Rundum-Blatt, Schlafposen (22.12., mit Steffi, hochgeladen)
- `wichtNetze` `art 1`: runder Holzkopf, Lotusblüte als Hut, Blätterdach schräg über der Stirn, Blattkragen, Blattrock mit Ranke, Knospe an der Schulter. Vorderansicht passgenau neben die Zeichnung gelegt (Blütenhöhe, Stirnblätter, runde Augen).
- Blätter unter der Blüte werden per Höhenkarte heruntergedrückt, damit keins durchsticht (bei Änderungen an der Blüte mitrechnet).
- Schlafposen für Borken-Kerl und Blüten-Spross freigegeben (`lage 1`). Wach sitzend (`lage 2`) nicht gezeigt, darum Stehfigur.
- `wichtKind`: solange die Schlafhaltung geformt wird, bleibt die Stehfigur sichtbar.
- Ca. 65.000 Dreiecke (Borken-Kerl ca. 41.000).
- Geprüft: Syntax, Netze (kein NaN, auch wie im Worker), Bau mit Attrappen statt three.js. Nicht geprüft: im laufenden Spiel, `pruefen`, Handy.


## Tapir, Flusspferd, Alligator, Stinktier neu, klare Formen (22.12., Nisi, hochgeladen)
- Ersetzt „Alligator und Flusspferd neu, eigener Entwurf“: das weiche Verschmelzen (alles aus einem `netz`, „wie Knete“) gefiel Nisi nicht, ihr OK damals war vorschnell. Regel steht jetzt in CLAUDE.md unter Stil.
- Tapir, Flusspferd, Alligator: Kopf, Rumpf, liegend auch Beine (beim Alligator auch der eingerollte Schwanz) sind eigene `netz`-Teile. Stehend wachsen die Beine mit kleinem `smin` aus dem Rumpf, damit keine Bein-Oberkanten zu sehen sind.
- Alligator: runder Hinterkopf-Ellipsoid lässt die gelbe Backe rund enden; weichere Oberlippenkante (sonst gezackte Schatten); Zähne am Unterkiefer-Netz.
- Stinktier: neu mit Fell, Kopf und Schwanz waren schon getrennt. Neue Farben in `PETS` für alle vier.
- Geprüft: `pruefen` ohne Fehler, Tier-Lauf (alle Varianten und Lagen) ohne kaputte Zahlen, ca. 50.000 bis 84.000 Dreiecke je Tier. Handy-Test offen.

## Kleid, Tutu, Hoodie und Laufschritt (22.12., Nisi, hochgeladen)
- Kleid (`chKleid`): Faltenrock, Bubikragen, Schleife am Bund, Bündchen. Tutu (`chTutu`): drei Volants auf derselben Glockenform. Hoodie (`chKapuze`): Kapuze wächst aus dem Kragen und liegt unten am Rücken an (nur ohne Umhang/Rucksack/Jetpack), Kordeln, Bündchen. Farben weiter aus Oberteil/Hose.
- Nisi: „sieht aus, als würde sie Schlittschuh laufen“. Ursache: im Gehege Tempo 26, die Beine schafften nur ca. ein Fünftel davon. Jetzt ab Tempo ca. 7 ein Laufschritt mit Stütze (24 %) und Flugphase, Fersenschwung, schnellerer Schrittfolge, ohne Fußspreizen und Seitenschaukeln. Ein kleines Rutschen (ca. 1,5-fach) bleibt.
- Tempo bewusst nicht geändert (`PEN_MS` 26). Angeboten war „etwas langsamer“ (18), falls es noch zu flott wirkt.
- Fersenschwung flacher bei Kleid, Tutu, Umhang (`a.ferse`). Reiten behält die alte Schrittfolge.
- Geprüft: `pruefen` ohne Fehler, Posen mit allen Outfits, Rennen/Bank/Reiten im Spiel. Handy nicht.


## Bohlensteg im Moor breiter (22.12., Nisi, hochgeladen)
- Figur passte kaum drauf: Planken von ca. 2.1 auf 3.0, Geländer von ±1.12 auf ±1.6, Balken, Pfosten und Endsteine mitgewachsen.
- Zusammen ändern: `uvBohlen` (Maße), `uvFuell` (begehbar < 1.68, Geländer-Wand 1.93 bis 2.88), `uvH` (Matsch flach unter dem Steg), `uvAuf` (keine Deko näher als 2.05).
- Geprüft: quer über den Steg überall begehbar, Geländer beidseitig dicht, `pruefen` ohne Fehler. Handy-Test offen.

## Schlittschuhe und Breitbeinig-Fehler (22.12., Nisi, hochgeladen)
- Schlittschuhe (`schSkate`) hängen jetzt am Schuh selbst (gehen mit Knie und Fußwinkel mit); Fee/Klassisch behalten `schKufe`. Figur auf dem Eis um 0.18 angehoben, damit die Kufen auf dem Eis stehen.
- Nach dem Eis blieb sie breitbeinig: `skateUpdate` setzte `legL/R.rotation.z` und nie zurück. Jetzt wird beim Verlassen nur der eigene Wert zurückgenommen (`c.skZ`).
- Auf dem Eis läuft der Laufschritt nicht mehr darunter (`eis` in `lebendig`).
- Geprüft: `pruefen` ohne Fehler, im Spiel Eislauf, Pirouette, danach Stehen/Laufen. Handy nicht.

## Reiten: Zügel und Reitbeine (22.12., Nisi, hochgeladen)
- Zügel endeten an der Schulter, weil `haende` das letzte Netz im Arm nahm (seit den Ärmelbündchen). Chibi-Hand ist `arm.children[0].children[1]`.
- `reitBeine(a)` (nur Chibi): eigene Schläuche mit Knie über den Sattel, Füße seitlich; `sitzen()` räumt sie weg.
- `rockFaellt(a)`: Rockteile mit `userData.rock` legen sich beim Sitzen und Reiten über die Oberschenkel (`rbCap`/`sbCap`).
- Handy-Test offen.

## Boot: Ruder in den Händen, Sitzbeine (22.12., Nisi, hochgeladen)
- `ruderHand(a,ph,w)`: Ruder laufen von den Händen über die Dollen (`userData.dolle`) aufs Wasser; ohne Figur liegen sie in Ruhelage.
- `reitBeine(a,true)`: abgeknickte Beine mit Füßen im Boot, Rock über `rockFaellt`.
- Handy-Test offen.

## Gehen, Bank, gerade Beine, Zügel (22.12.)
- Schritttempo richtet sich nach dem wirklich zurückgelegten Weg (`c.vm`); auf Brücken, Plattformen und Treppen läuft die Geh-Animation (vorher nur Leitern ausnehmen).
- Kleine Stufen bergab zählen nicht als Sprung (`luft` erst ab `inLuft>0.2` oder `vy>0.5`), sonst blieben die Beine stehen.
- Geprüft: alle Kletter-/Brückenwege samt Sternenbett 0 Bilder ohne Schritt; Gehege-Raster von 4 % auf 0,4 % (Rest: Anstoßen und Stürze).
- Bank: Arme hängen wie im Stehen.
- `reitBeine` wieder entfernt (Nisi): Pferd und Boot wie früher mit gestreckten Beinen, Kleid fällt darüber.
- Zügel haben ein locker hängendes Stück von Hand zu Hand (nur wenn sie in den Händen liegen).

## Schönlori neu nach Zielbild, tippelt und fliegt (22.12., Steffi, hochgeladen)
- Neue `NEU['Schönlori']` nach Steffis Rundum-Bild (rund 80.000 Dreiecke).
- Schnabel: erster Entwurf war von der Seite viel zu klobig; Umriss danach 1:1 vom Seitenbild abgezeichnet (zwei Kurven je Schnabelhälfte), Mulde im Gesicht für den Mundwinkel.
- Augen: erster Entwurf schielte nach außen (Schichten entlang der Flächennormale gestapelt). Jetzt fast flache Scheiben, Iris und Pupille leicht nach innen versetzt, Lichtpunkte auf derselben Seite, kein Brauenstrich.
- Bewegung: in `FLUGV`, `GANG` mit `zwei:1,luft:1`; Tippeln mit eigener Shader-Variante (`tippel|`), Flügelschlag nur in der Luft (Lage 3).
- Geprüft: Syntax, Lauf-/Flug-Logik mit Testskript, Shader übersetzen ohne Fehler, Bilder wach, schlafend, tippelnd, fliegend. `pruefen`, laufendes Spiel und Handy nicht.

## Tiger neu nach Zielbild, läuft auf vier Beinen (22.12., Steffi, hochgeladen)
- Neue `NEU['Tiger']` nach Steffis Rundum-Bild (rund 110.000 Dreiecke), ersetzt die `_sitz`-Version.
- Streifen: Punkte aus Vorne-, Seiten- und Hintenbild abgezeichnet und auf die Oberfläche gehoben (`strich`/`sDist`). Schwanz liegt wie in der Vorderansicht (das Hintenbild widerspricht dort).
- Sitzend und schlafend Beine und Rumpf als eigene Netze mit Falte, zum Laufen Steh-Modell (Lage 3), `GANG` wie beim Manul.
- Geprüft: Syntax, Gang-Logik mit Testskript, Shader übersetzen, Bilder sitzend, schlafend, laufend. `pruefen`, laufendes Spiel und Handy nicht.

## Zapfen-Wesen neu nach Rundum-Blatt (22.12.)
Steffi: „Zapfengeist“, von ihr freigegeben („Richtig, richtig schön“). Art 2 in `wichtNetze`, Schlafpose wie bei Borken-Kerl und Blüten-Spross.
- Gesicht und Profil in der Seitenansicht deckungsgleich über die Zeichnung gelegt und nachgezeichnet. Ihr war wichtig: Mund steht nicht ab (flacher Strich auf der Haut, kein Schlauch), von vorne nichts verändern.
- Blattkragen an den Seiten als Girlande (untere Blätter hängen nach vorn, oben kleine nach hinten).
- Offen: von der Seite ist der Mundbogen etwas kürzer und die vorderen Blätter zackiger als gezeichnet. Ca. 110.000 Dreiecke, Handy-Test offen.

## Moos-Kerlchen neu als Buschgeist (22.12.)
Nach Steffis Rundum-Blatt „Buschgeist“, von ihr freigegeben („wunderschön“). `wichtNetze(3,lage)`: runder Körper mit glattem Gesicht, Blätter in zwölf Reihen wie Dachziegel, Keimling, kleine Triebe (je ein Blatt nach vorn, eins zur Seite, damit keines aus jeder Richtung nur als Kante zu sehen ist), Arme mit rosa Blütenstrauß, Schlafpose sitzend mit Füßen nach vorn. Der alte Builder (`NEU._wicht` mit Moosball und Beere) ist raus. Geprüft: Syntax, `wichtNetze` allein für alle vier Arten ohne NaN, Vorschaubilder aus eigenem Renderer. Nicht im Spiel und nicht am Handy getestet.

## Schimpanse neu nach Zielbild, strubbelig (22.12.)
Nach Steffis Rundum-Bild, von ihr freigegeben („Perfekt, lad ihn hoch“). Sitzend, schlafend (Kinn auf den Händen) und läuft auf vier Beinen (`GANG`-Eintrag). Seitenprofil per Übereinanderlegen abgezeichnet (Schnauze nur knapp vor der Stirn, Knopfnase). Zotteliges Fell: `buschel` macht kleine Zacken in Fellfarbe mit den Normalen der Haut (fallen nur am Umriss auf), der Schopf sind acht gebogene Kegel mit Härchen drauf, die unter der Haut anfangen (ein aufgesetzter Lockenschopf sah aufgeklebt aus). Haare werden weggelassen, wo die Wuchsrichtung fast senkrecht zur Haut steht (sonst Stern-Wirbel). Ca. 86.000 Dreiecke. Geprüft: Syntax, Lauf-Logik, Shader, Vorschaubilder aus eigenem Renderer. Nicht im Spiel und nicht am Handy getestet.

## Pilz-Knirps neu als Pilzgeist (22.12.)
Nach Steffis Rundum-Blatt „Pilzgeist“, von ihr freigegeben („Wunderschön, lad hoch“). `wichtNetze(4,lage)`: Fliegenpilzhut mit fünf Kerben und glatten Tupfen (Lagen aus den Ansichten der Zeichnung), Lamellen (an den Seiten tiefer, damit man sie von der Seite sieht), Kopf mit offenem Lachen, Blätterkragen mit Adern, Beine weich aus dem Bauch, Pilzchen in der Hand. Schläft im Sitzen mit dem Pilzchen. Ca. 113.000 Dreiecke. Nicht im Spiel und am Handy getestet.

## Eichel-Wächter neu als Eichelgeist (22.12.)
- Sechstes Zauberwald-Wesen nach Steffis 360°-Blatt (dort „Eichelgeist“), `wichtNetze` art 5: sitzt in seiner Eichelschale mit Zacken und Rissen, Schuppenhut mit krummem Stiel, Pfötchen überm Rand, Lachmund. Schlafend: Kopf schief, Augen zu. Von Steffi freigegeben („Super süß, lad hoch“).
- Helm, Speer und Blattschild des alten Wächters fallen weg. Ca. 115.000 Dreiecke; im Spiel und am Handy ungetestet.
- Offen: Der alte Wurzel-Knirps sitzt auch mit Eichelhut in einer Walnussschale; beim Neubau mit Steffi klären, wie er aussehen soll.

## Großer Panda neu nach Zielbild (22.12.)
Nach Steffis Rundum-Bild, von ihr freigegeben („Das ist perfekt“). Sitzt mit Bambus, schläft auf dem Bauch (Bambus daneben), läuft auf vier Beinen (Steh-Modell, `GANG`-Eintrag). Ersetzt die alte Version aus `NEU._sitz`.
- Seitenansicht in mehreren Runden nachgezogen. Ihr war wichtig: Nase klein und flach auf der Schnauzenspitze (dünne Schale auf der Kopfform, keine Kugel davor), Nasenrücken flach (kein weißer Huppel über der Nase), Nase nicht zu weit Richtung Augen.
- Offenes Maul liegt in einer flachen Mulde, die breite Schnauze verdeckt sie: von der Seite sieht man nur das Lächeln (vorher lief eine dunkle Linie übers Kinn).
- Ca. 91.000 Dreiecke. Geprüft: Syntax, Lauf-Logik, Shader, Vorschaubilder aus eigenem Renderer. `pruefen`, laufendes Spiel und Handy nicht.

## Outback neu: Rote Schlucht, Tausch mit der Wüste, Riff (22.12., Steffi, nach Bildern freigegeben, Handy-Test offen)
- **Tausch:** Wüste und Outback haben die Plätze gewechselt (Idee von Steffi und Nisi): Outback hinten an der Mauer, Wüste vorne. Flächen in `flNord`/`flSued`.
- **Seeufer West** nach Steffis roter Linie, natürlich aufgefüllt.
- **Outback-Gehege komplett neu** (`ouNatur`), ersetzt Nisis Gehege vom 21.12. (Steffi hat die Rückfrage, ob Nisi einverstanden ist, mit Ja beantwortet). Steffi wollte es naturell, ohne Menschengemachtes. Rote Schlucht mit Felsbogen (`ouSdf`, `ouSchluchtBau`), Wasserfall (`ouFallBau`), Felsbecken (`ouFelsbecken`, `ouKante`), fließender Bach (`ouFliessen`), rissiger Boden (`ouPlatten`), zwei große Eukalypten, Grasbäume, Felshöhlen, Termitenhügel, Riff als Ausläufer des Sees (`ouRiff`).
- **Raus:** Windmühle, Trog, Lagerfeuer (auch aus `feuerOrt`).
- **Aufwand:** ca. 134.000 Dreiecke mehr (gut 1 %). Bei Ruckeln zuerst die Schlucht (`hairMesh`-Schritt 0.21) und das Riff gröber.
- **Getestet:** `ek.py pruefen` ohne Fehler, 41 Tierplätze trocken und erreichbar. Nicht getestet: Handy, Nacht.
- **Offen, Tier-Verhalten (Steffi am 22.12. zugesagt, vor dem Hochladen zeigen):** Känguru lümmelt mit Joey im Beutel, zu zweit boxen; Koala klammert am Baum, pennt, knabbert; Emu brütet auf Nest; Rosakakadu duscht im Sprühnebel; Zebrafink plantscht; Kragenechse stellt den Kragen auf, wenn man nah kommt; Waran auf den Hinterbeinen; Dornteufel trinkt mit den Füßen in der Pfütze; Bilby buddelt, beim Schlafen nur Ohren zu sehen; Ameisenigel am Termitenhügel, rollt sich ein; Vogelspinne winkt.

## Herbst-Späher neu als Herbstgeist (22.12.)
Nach Steffis Rundum-Blatt, von ihr freigegeben („Perfekt nehmen wir so“). `wichtNetze` Art 6, ersetzt den alten Wichtel aus `NEU._wicht`. Ästchenhörner, Holzschild mit geschnitztem Blatt, Gabelstock, Blätterkragen, schläft mit geschlossenen Augen und geneigtem Kopf.
- Erste Blätterkrone wirkte ihr zu sehr wie eine Perücke (viele Blätter übereinander). Jetzt ist jedes Blatt einzeln aus Vorder-, Seiten- und Rückansicht abgepaust (Umriss, Adern, Farbe aus der Zeichnung, dunkler Rand) und als eigene dünne Fläche um den Kopf gelegt (`LAUB` im Code: je Blatt Lage, Ansatz, Umriss, Adern, zwei Farben).
- Licht: Die Blatt-Normalen sind nach oben geneigt, damit die Farben auch seitlich und hinten wie gemalt leuchten.
- Ca. 110.000 Dreiecke. Geprüft: Syntax, `wichtNetze` Art 0–6 ohne NaN, Vorschaubilder aus eigenem Renderer. Laufendes Spiel und Handy nicht.

## Wächter-Eichel neu, Schalen-Eichel auf den Wurzel-Knirps umgezogen (22.12.)
Nach Steffis Rundum-Blatt „Wächter-Eichel“, von ihr freigegeben („Der ist toll super ♡“).
- `Eichel-Wächter` ist jetzt `wichtNetze` Art 7: Eichelhut mit Schuppen (Fugen als feine Röhrchen wie gezeichnet), Blätterkragen und -umhang, Astgabel, Holzschild mit grünem Rand und geschnitztem Blatt, schläft mit geneigtem Kopf. Ca. 126.000 Dreiecke.
- Art 5 (Eichel in der Schale, vorher auf dem Eichel-Wächter) gehört jetzt zum `Wurzel-Knirps`: Der saß schon immer mit Eichelhut in einer Walnussschale, die Zuordnung davor war ein Fehler. Damit ist die offene Frage zum Wurzel-Knirps erledigt.
- Von der Seite verdeckt das Schild die Flanke (auf Steffis Seitenbild ist keins gezeichnet).
- Geprüft: Syntax, `wichtNetze` Art 0–7 ohne NaN, Vorschaubilder aus eigenem Renderer. Laufendes Spiel und Handy nicht.

## Flügel und Sonnenbrille (22.12.)
- `chFluegel`: „Flügel“ sind drei Lagen mit runden Federspitzen, „Feenflügel“ Farbverlauf mit Rand, Adern und Funkelsternchen. Beide wippen leicht, auf der Bank halten sie still.
- `fluegelAnlegen` setzt die Wurzel an den Rücken: schmaler Zopf fällt zwischen den Flügeln durch, lange Haare liegen darunter.
- `chBrille` (Gesicht `cool`: Hacker, Ninja, Galaxie): Gestell mit Bügeln, Verlaufsgläser, die Augen schimmern durch.
- Feenflügel (nach Nisis Rückmeldung): größer, höher, kräftiger; das untere Paar ist eigene Gruppe `feeUnten` und biegt sich hinten über den Rock, auf der Bank klappen sie flach nach vorn.
- Geprüft: `pruefen` ohne Fehler; Handy-Test offen.

## Avatare aussortiert (22.12., Nisi)
- Raus: Tier-Avatare Katze, Hase, Fuchs, Bär, Panda, Frosch (samt Auswahl „Tier-Avatar“) und die Outfits Klassik, Dino-Fan, Galaxie, Kätzchen.
- Alte Spielstände werden beim Laden auf Mensch / neue Figur gestellt. Der Zeichencode (Tierköpfe, klassische Figur) liegt noch ungenutzt in `index.html`.

## Ranken-Zwerg neu als Rankengeist (22.12.)
- Nach Steffis Rundum-Blatt: `wichtNetze` Art 8, Builder `'Ranken-Zwerg'` nutzt `wichtKind(8,l)`; der alte `_wicht`-Bau ist raus.
- Große Seitenblätter Punkt für Punkt aus der Vorderansicht übernommen (`gez`), Kringel schräg im Raum (von vorn und von der Seite offen, von schräg hinten schmal).
- Lichtknöspchen leuchtet mit Funkelsternchen und gemaltem Schein, keine Leuchtblase. Schlafpose mit geneigtem Kopf.
- Geprüft: Skripte und `wichtNetze` Art 0–8; Spiel- und Handy-Test offen.

## Outback-Tierverhalten (22.12., Steffi, nach Bildern freigegeben, Handy-Test offen)
Alle elf haben eine eigene Stelle und Haltung (`ouPose`, `ouTierFx`, `ouTierPlaetze`, Spots mit `eigen`): Känguru lümmelt/boxt, Koala klammert, Emu brütet (Nest mit Eiern), Rosakakadu duscht (Stein im Sprühnebel), Zebrafink plantscht, Waran macht Männchen, Dornteufel trinkt mit den Füßen, Bilby buddelt/schläft mit Ohren raus, Ameisenigel schleckt Termiten. Bei Nähe: Kragenechse klappt den Kragen auf, Vogelspinne winkt, Ameisenigel rollt sich ein (nicht beim Lieblingstier oder beim Streicheln). Dafür sind Arme (Känguru, Koala), vorderes Spinnenbeinpaar, Halskrause und Flügel (Fink, Kakadu) eigene Gelenke (`ouGelenk`), Aussehen unverändert. Nebenbei: Paar-Plätze holen nur noch passende Arten dazu.
Geprüft: `pruefen` ohne Fehler, 10 Spielminuten Simulation; nicht am Handy.

## Kletterbaum ans Ufer (22.12., Steffi, nach Bildern freigegeben, Handy-Test offen)
`KB` jetzt 76.5/50 (vorher 79/55): mehr Platz zur Brücke, die Wurzeln über dem See tauchen ein. Anlaufpunkte der Tiere werden an Land geschoben, ein Schattenplatz liegt jetzt östlich statt im Wasser.

## Zauber-Spross neu als Feengeist (22.12.)
wichtNetze art 9 nach Steffis Rundum-Blatt: Flieder, Geweih mit Kristallblättern, Lotus mit Blattkranz auf der Stirn, Sternkristall, vier durchsichtige Flügel, Schlafpose. Neu: dritter Netz-Puffer `glas` mit `wichtGlas()` (Lambert, doppelseitig, leicht selbstleuchtend, kein Schatten; `glasMat` gibt es schon woanders). Alter `_wicht`-Builder raus. Von Steffi freigegeben. Geprüft: Skripte und wichtNetze art 0–9; Test im Spiel und am Handy offen.

## Schleifen-Set „Wonyoung“ (22.12., Nisi, Wunsch von Noemi)
- Nach Model Sheet: Frisur `wony` (Zöpfe mit gedrehten Wellen, voller Pony, Stoffschleifen am Haargummi, zwei Spangen; `wonySchmuck`/`stoffBand`), Kleidung `wony` (`wonyKleid`, `wonyBein`: Jäckchen mit Bubikragen, Faltenrock mit Rüsche, Söckchen), Augenfarbe (`augen`: lila/braun), Outfit „Wonyoung“.
- Schleifen nach Nisis Rundum-Bild: zwei pralle Schlaufen mit innen liegender Stofflage (`stoffSchleife`), gewickelter Knoten **direkt am Haargummi**, **zwei** Bänder mit Zacke (`stoffBand`, Punkte per Raycast auf den Haaren). Die Schlaufen biegen sich nur so weit nach vorn, wie sie sonst im Zopf steckten. Spangen: zwei schmale helle Stäbchen, eins mit Herzchen (Nisi fand die schöner als runde rosa Stäbchen). Unter Kappe, Zylinder, Piratenhut, Pharao, Krone, Katzenohren, Hörnern keine großen Schleifen (stachen durch).
- Nisi: keine Perlen/Pünktchen in den Haaren, Locken fließend (keine Zickzack-Stützpunkte), Schleifen wie Stoff, Kragen liegt auf den Schultern auf.
- `chKnie` biegt jetzt alle Teile am Bein mit (Söckchen), die Bank zeichnet sie an den baumelnden Beinen nach, Schuh-Teile verschwinden unter Schlittschuhen.
- Körper und Proportionen bleiben die der Figur. Handy-Test offen.

## Schuhe (22.12., Nisi)
- Menü „Anpassen“: `schuh` (Passend zur Kleidung, Sneaker, Schick, Ballerinas, Stiefel, Fellboots) und `schuhC` (auto oder Farbe). `chSchuhe`/`chSchaft`, `chSohle`.
- „Passend“: Kleid und Schleifen-Set = Schick, Tutu = Ballerinas, sonst Sneaker (vorher ein dunkler runder Schuh ohne Sohle).
- Schick und Ballerinas haben dieselbe Sohle wie die Stiefel (Wunsch Nisi: ein zusammenhängender Schuh). Ballerinas nach Nisis Bild: flacher runder Schuh, Ausschnitt mit Paspel, Schleife vorn, gekreuzte Bänder um die Fessel (`chBaender`, Beinteile mit `userData.stiefel`, auch auf der Bank).
- Stiefel: Hose ohne Umschlag (`chHoseSt`, `chLatzSt`), damit sie drinsteckt; Schäfte auch auf der Bank. Ein Outfit-Wechsel stellt wieder auf „Passend“.

## Kopfbedeckungen, Engel und Teufel, Flügel (22.12., Nisi, nach Bildern freigegeben, Handy-Test offen)
- Partyhut, Zylinder, Kappe und Blumenkranz nach Zielbildern, Teufelshörnchen neu. Partyhut und Zylinder sind bei Space Buns, Puffs und Dutt kleiner (`HKLEIN`).
- Nisi: Alles sitzt ordentlich am Kopf, nichts steht ab oder schwebt. Kappe: Zöpfe „wachsen raus“, nicht verkleinern. Blumenkranz: weder Kranz noch Haare stauchen, er liegt nur drüber. Hörnchen bei allen Frisuren an derselben Stelle.
- Alter Heiligenschein bleibt. Neu dazu `engelsring` (schwebt absichtlich wie im Zielbild).
- Engel und Teufel komplett neu nach Rundum-Blättern: `engelKleid`, `teufelKleid` (mit Schwanz), `designAermel`, `designSchuh`, `DESIGN`. Schleifchen an den Schuhen liegen über `schmiegSchleife` flach an.
- Flügel hängen bei allen Figuren und Frisuren am Körper (`fluegelAnlegen`, `FLUEGEL`), Federflügel neu in Lagen.
- Offen: Lange Haare verdecken die Flügelansätze bzw. die Flügel gehen durch die Haare. Lösung erst mit Nisi besprechen.
- An Wonyoung angepasst: Haarspangen unter dem Blumenkranz ausgeblendet, Schleifenzöpfe liegen unter der Zylinderkrempe (`B.frei`).
- Bank: Der Rocksaum kerbt an den Beinen leicht ein, bei allen Röcken (auch beim normalen Kleid).
- Geprüft: Zusammenhang der Teile (lose nur der Engelsring), `pruefen` ohne Fehler.

## Aus CLAUDE.md ausgelagert, alter Wortlaut (22.12.)
Beim Aufräumen auf Nisis Wunsch gekürzt oder zusammengefasst. Die gültige, kurze Fassung steht in CLAUDE.md.
- **Grundsätzlich:** Single Player (`BOTDEF` leer). Wege sind okay (21.12., Steffi: Nisi hat grundsätzlich nichts gegen Wege; die Trittsteine im Japan-Garten bleiben). Die ersten 9 Wächter sind abgenommen, nicht ohne Wunsch anfassen.
- **Raus:** Seifenblasen, Verstecken, 🎈-Knopf (Badeschaum bleibt), Fotomodus, Einkaufsstraße, Glücksrad, Brutkasten, Fata-Morgana-Schloss, Sphinx mit Rätseln, Dschinn/Wunderlampe, Laternensteigen in der Wüste (auf der Asien-Terrasse gibt es seit 21.12. wieder Himmelslaternen, Steffis Wunsch), T-Rex als Haustier (jetzt Brachiosaurus). Tier-Avatare (Katze bis Frosch) und die Outfits Klassik, Dino-Fan, Galaxie, Kätzchen (22.12., Nisi).
- **Vulkan:** Die alten Versionen wurden als zu roh abgelehnt, nicht aus der Git-Geschichte zurückholen. Die neue (21.12.) gefällt Nisi sehr: keine Eier in der Höhle, keine Wiese auf der Platte, Rauch nie als Bubbles, Kante als durchgehende Felswand (keine losen Steine drüber, keine glatten Schrägen), Felsen kantig mit Struktur (nicht weich oder aufgeklebt; alle über `vuMat`), Kante zur Wiese klar statt verschwommen (`vuZG`/`vuXO`), Geysire aus demselben Stein wie die Quelle (keine bunten Sinterteller, Kompromiss Nisi/Steffi) mit Abstand zur Leiter. Quellenablauf ist ein kurzer Fall von Becken zu Becken, kein langes Band übers Wasser.
- **Indischer Riesenflughund** (Baby nach Zielbild, abgenommen): Schlafend in die Flügel gewickelt. Er wird am Ende um 0.16 nach hinten geschoben, damit die Füße beim Kopfüberhängen am Ast bleiben.
- | `urzeit` | Urzeit-Land (Dinos) rechts vom Vulkan, zwei Ebenen: Langhals mit Rutschschwanz, Rippenhöhle, Nest mit Baby, Flugsaurier-Fels, Seilrutsche | x -76..-26, z 3..23, `DI`, `SEIL` | `ZB.urzeit`, `di…` |
- Wonyoung-Schleifen (22.12.): hochgeladen, laut Nisi noch nicht perfekt; Feinschliff offen.
- Beschleunigung (22.12., `kacheln(world,32)` ganz am Ende): große Welt-Netze werden beim Start in Kacheln geteilt. Neue große statische Netze davor anlegen; wer ein so großes Netz später ändern will, muss die Kind-Netze mitdenken. `setTread` kachelt neu; Tier-Anstoß nutzt `nahBei` (Zellenliste) statt aller `PSOL`.
- Asien-Garten (Steffi): Feigenbaum mit Seil, Bambus, Tierbereich (11 Asien-Tiere), Brücke, Laternenplatz hochgeladen. Bei Ruckeln Blumen/Bäume schlanker. Danach auch See-Insel und Kletterbaum hochgeladen. Wasserfall-Terrassen am Adlerberg (`wfTerrassen`, abgespeckt) hochgeladen; Grundriss in `wfBecken`/`wfDrin` (Wassertiere außen herum) mitpflegen.
- Urzeit (22.12., Nisi): hochgeladen; bei Ruckeln weiter abspecken.
- Regenbogenschlange schlängelt beim Eierklau los (22.12., hochgeladen): bei Ruckeln Schuppen gröber.
- Zauberwald-Wesen (Steffi): 10 von 11 neu (`wichtNetze`, durchsichtige Flügel: Netz `glas`); bei Ruckeln Dreiecke gröber. Lage 2 (wach sitzend) zeigt noch die Stehfigur.
- Outback-Tierverhalten (22.12., Steffi): nach Bildern hochgeladen (Archiv).
- **Greif:** Kopf (mit Kinn), Augen, Schnabel und Halskrause sind abgenommen (22.12.). Kein runder Klumpenschnabel: hoher Nasenrücken, Haken, kleiner Unterschnabel. Halskrause aus einem Guss und fließend ins Kinn, keine einzeln aufgelegten Federn (sah aus wie Schuppen).
- **Nashorn** (Baby nach Zielbild, abgenommen): Panzerfalten ja, aber keine losen Striche an Stirn, Schnute, Brust oder Knien (wirkten zufällig und alt).
- **Urzeit:** Langhals steht oben, der Schwanz ist die Rutsche nach unten; Nest unten; Baby ohne abstehende Augen; Flugsaurier-Fels in der unteren Ecke rechts am Zaun (nicht vor die Treppe); kein dunkler Rand am Boden (sah wie extra erhöht aus).

## Sternenkeim, 12. Wichtel aus dem magischen Ei (22.12.)
- Eigener Entwurf von Steffis Claude, von Steffi nach Bildern freigegeben (Gesicht und Rundum). Nachtblaues Baby mit Herzmaske, Sternbild auf der Stirn, Keimling mit Knospe, perlfliederfarbene Halbschale mit goldenem Zackenrand.
- `wichtNetze` art 11 (10 bleibt für den Zweig-Hüpfer). Extra-Netze `aufS`/`aufG` (wach) und `frohS`/`frohG` (^^, lacht, Blüte offen), Umschalten in `wichtKind` wie beim Mondwölfchen. Rund 130.000 Dreiecke.
- Am Ende von `PETS[12]` angehängt (r:6). Magisches Ei taucht jetzt in Asien oder im Zauberwald auf (`resetEggs`), Gesamtchance weiter `MAGIE_P`. Ei-Muster ist für beide gleich (`magieEi`).
- Nicht im Spiel und am Handy getestet (nur Syntax und Netze).

## Wonyoung-Schleifen anliegend, 8 Augenfarben (22.12., Nisi)
- Nisi: Schleifen zu groß, standen zu sehr ab. Jetzt kleiner (`gr` 0.84) und an den Kopf geschmiegt (`haarRund`: wie weit die Haare je Richtung abstehen); wo eine Schlaufe ins Haar tauchte, biegt sie sich nach vorn.
- Nisi: Schleife muss AM Haargummi sitzen. Gelöst, indem Gummi und Zopfansatz nach vorn gewandert sind (`HTIE.wony`, az 83 statt 122, Gummi auf m 1.15), nicht die Schleife nach hinten. Der untere Zopf ist unverändert.
- Unter dem Astronautenhelm werden die Schleifen an das Glas angepasst. Spangen: Form gleich, etwas tiefer, damit die Schleife sie nicht verdeckt.
- Augenfarbe bei „Anpassen“: Lila, Braun, Blau, Grün, Türkis, Grau, Honig, Rosa (`AUGF`, `augeMat`).
- Von Nisi nach Bildern freigegeben. Handy-Test offen.


## Eier neu nach Steffis Bild (22.12., Steffis Claude, von Steffi nach Bildern freigegeben)
- Sieben Designs je Seltenheit plus Einhorn-Ei (`rar` 7, Farben aus `UNIV`). Ersetzt die Punkte-Eier, `uniEgg`, `magieEi` und das Mondwolf-Ei (`wolfEi`). `BIOMES[].egg/egg2` sind damit unbenutzt.
- `eiNetze` (ohne THREE): Bild 512×256 plus Zierrat als Geometrie, 7.000 bis 16.000 Dreiecke, rund 0,1 s je Sorte am Rechner. `eiSorte` cached Netze und Material (zwei Zeichenaufrufe je Ei), dazu Funkelsterne ab Selten.
- Der Bodenring ab Mythisch ist weg, jedes Ei hat Nest oder Sockel.
- Nicht im Spiel und am Handy getestet (nur Syntax, Netze, eigene Bilder).

## Lavagolem neu nach Steffis Rundum-Blatt (22.12., Steffis Claude, von Steffi nach Bildern freigegeben)
- Kantige Felsbrocken (`brocken`: Schnittkörper aus Ebenen), Lavaherz, Y-Riss auf dem Rücken, Knie-Sechsecke, Vulkankopf mit Flammen, Funken und Rauchschwaden (Sprites, keine Kugeln). Ersetzt den alten `golemWaechter`.
- `golemNetze`, `golemZunge`, `golemFlammen` ohne THREE; rund 27.000 Dreiecke. Teile: body, kiefer, al, ar, bl, br (Kiefer klappt beim Jagen auf, dahinter Glut). `u.h` 14.4.
- Erste Fassung hatte Steffi zu harte Linien: Fugen und Kantenrisse sind weicher gemacht.
- Nicht im Spiel und am Handy getestet (Syntax, Aufbau mit Attrappe, eigene Bilder).

## Känguru neu nach Zielbild (22.12., mit Steffi, nach Bildern freigegeben, hochgeladen)
- Nach Steffis 360°-Rundumbild. `NEU['Känguru']` (`neu:1` in `PETS`): Rumpf, Keulen, Füße, Arme, Kopf, Beutel und Baby je ein eigenes `netz`, lange gemuldete Ohren, eigene Augen mit Iris, Fellhärchen; Arme über `ouGelenk` (`ouArm`, fürs Boxen und Lümmeln). Schlafend/gekuschelt sinkt der Kopf zur Seite, Schwanz nach vorn. Ca. 73.000 Dreiecke.
- Bewegung unverändert (hüpft). Bei Ruckeln zuerst die Dichte bei `haare` senken.
- Geprüft: Syntax, keine NaN. Nicht geprüft: `pruefen` und echtes Spiel (three.js in der Umgebung nicht installierbar, Bilder aus eigenem Zeichenprogramm), Handy.

## Wüstentiere mit eigenem Verhalten (22.12., Steffi, nach Bildern freigegeben, Handy-Test offen)
Elf Arten: lauschen, Liegestütze, Kamel legt sich hin, Sphinxkatze putzt sich, Erdmännchen Wache/buddeln, Gürteltier kugelt, Basilisk, Karakal-Sprung, Kojote heult, Spinnentanz, Geier sonnt die Flügel (`WT_ACT`, `wtPose`, Plätze in `ZB.oase`).
Falle: `wuSand` baut den Sandboden. Eine zweite Funktion mit dem Namen überschreibt ihn still, `node --check` merkt das nicht.

## Koala neu nach Zielbild (22.12., mit Steffi, nach Bildern freigegeben, hochgeladen)
- `NEU['Koala']`, `neu:1`: sitzt mit den Sohlen nach vorn, Plüschohren, heller Latz, eigene Schlafpose. Läuft auf allen Vieren (neuer `GANG`-Eintrag, `steh:1`), hüpft nicht mehr.
- Arme und Pfoten in einem Stück: Umriss vom Zielbild abgezeichnet (`umriss` in Zehntel-Pixeln) und rund aufgepolstert. Kegel/Kugeln sahen Steffi zu knubbelig aus. Dunkle Konturlinien wie in der Zeichnung wollte sie nicht, Krallen bleiben.
- Ohren: wenige weiche Büschel am Rand, innen oben rosig, unten cremige gemalte Locken (keine aufgesetzten Zipfel, die sahen wie Zähne aus).
- `klammern`: Arme rechnen `userData.ruhe` (0.9) dazu, weil sie in Ruhe schon auf dem Bauch liegen.
- Geprüft nur mit eigener Vorschau (ca. 86.000 Dreiecke wach, kein NaN) und `node --check`. `ek.py pruefen`, echtes Spiel, Klammern am Baum, Laufen und Handy nicht getestet.

## Dornteufel neu nach Zielbild (22.12., mit Steffi, nach Bildern freigegeben, hochgeladen)
- `NEU['Dornteufel']`, PETS-Eintrag `neu:1`, `GANG` v[0.69,0.46] h[0.89,-0.53] hy 0.6 r 0.23 (stehend, läuft auf allen Vieren). Eigene Liege-/Schlafpose (`SCHLAF=null`).
- Runde 1: Stacheln als aufgesetzte Kegel, Steffi: „wie draufgeklebt“. Runde 2: `dorn()` mit Kragen, unten auf die Haut projiziert (Hautfarbe und Hautnormale), dazu dunkle Höfe (`hof`) und kleine Noppen (`noppen`).
- Kopf- und Rückenstacheln aus der Seitenansicht des Zielbilds abgenommen (`nachzeichnen`), Flanken in Reihen (Beine würden die unteren verdecken).
- Rund 125.000 Dreiecke (Koala 86.000). Vorhandene Beschäftigungen `trinkfuss`/`ameise` bleiben, mit neuer Form noch nicht angesehen.
- Offen: Test im Spiel und am Handy; gelbe Streifen etwas weicher als im Bild.

## Bergseetiere mit eigenen Momenten (22.12., Steffi)
Beim Schwimmen halten die Tiere kurz an (`seeKunst`, Dauer in `SEEKUNST`): Ente gründelt, Frosch hüpft, Biber trägt Ast und klatscht, Otter auf dem Rücken mit Muschel (gern zu zweit), Seeschlange taucht und zeigt den Kopf, Schildkröte sonnt sich, Kelpie galoppiert, Axolotl wackelt, Krabbe winkt, Schwäne bilden ein Herz. Flamingo döst im Flachen auf einem Bein (`flaRuhe`, Gelenke `flaSteht`/`flaKnick`); Steffi fand das Kopfüber-Fressen komisch.
Falle: Flamingos waten im Flachwasser und sind dort nie `nass`, deshalb läuft `flaRuhe` vor dem Abbruch in `wasserPet`.

## Vogelspinne neu nach Zielbild (22.12., mit Steffi, nach Bildern freigegeben, hochgeladen)
- `NEU['Vogelspinne']`, PETS-Eintrag `neu:1`, alte `CUTE['Vogelspinne']` entfernt. Fell aus einzelnen Strähnen, segmentierte Beine, eigene Liege-/Schlafpose.
- Zangen: erst als aufgesetzte Form (Steffi: „sehen aufgeklebt aus“). Jetzt Umriss vom Zielbild (`RAND`) und runde Tropfenkette, weich in den Kopf verschmolzen. Seitlich verschwinden sie etwas hinter der Backe.
- Laufen: eigener `GANG`-Eintrag mit `beine` (`gangBeine`), alle acht Beine abwechselnd, kein Watscheln, kein Hüpfen.
- Winken: nur ein Vorderbein hoch neben die Backe (Gelenk `ouBein`); beide seitlich sahen wie Ohren aus.
- Rund 170.000 Dreiecke (Dornteufel 125.000). Offen: Test im Spiel und am Handy, bei Ruckeln Fell ausdünnen.

## Flache Sohlen, Augen- und Haargummifarben, Ninja und Gärtnerin (22.12., Nisi)
- Engel- und Teufelschuhe: unten flach wie beim Wonyoung-Outfit (`chSchuhForm`, `chSohle`).
- 18 Augenfarben in `AUGEN` (ersetzt `AUGF`); die acht vorher abgenommenen sehen unverändert aus.
- Neu „Haargummi & Schleifen“ (`gummiC`, „Passend“ lässt alles wie bisher).
- Outfits Ninja und Gärtnerin neu nach Zielbild. Alle Teile einzeln unter „Anpassen“: Kleidung, Schuhe, Kopf, Hände (`hand`), Ninja-Tasche als Rücken.
- Gärtnerin: Taschen bleiben leer (Nisi: stört beim Reiten), nur das flache Täschchen an der Hüfte.
- Unter dem Strohhut: keine großen Schleifen, gebundene Haare sitzen tiefer, bei Dutts ein kleiner Hut. Unter dem Ninja-Band keine Spangen.
- Ninja-Band und Blumenkranz liegen außen auf den Haaren (`haarReif` misst die Frisur), die Haare werden nicht gestaucht (beim Band nur bei „Stachelig“ die weitesten Spitzen).
- Haargummis auch in hellem Rosa.
- Schürze (`userData.schuerze`) zählt beim Sitzen nicht als Unterkante und legt sich über die Beine.
- Handy-Test offen.

## Waldfee, Erdbeerfee und Mondfee neu nach Blättern (22.12., Nisi)
- Kleider `waldKleid`, `erdbeerKleid`, `mondKleid` (Ärmel `feeAermel`, Riemchenschuhe `feeSchuh`); alle Teile einzeln unter „Anpassen“: Kleidung, Schuhe, Kopf, Rücken, Frisur.
- Kopfschmuck: Waldfeenkranz, Erdbeerkranz, Mondkrone (mit Sternenring), Sternenring einzeln. Liegen wie der Blumenkranz außen auf den Haaren.
- Neue Frisur „Feenhaar“ (`fee`), dazu Haarfarben Silber und Rosenrosa.
- Neue Flügel Wald/Erdbeer/Mond (`feenBlatt`): liegen auch bei langen Haaren außen (`fluegelUeberHaar` neigt sie oder setzt sie mit kleinen Stielen zurück). Ein schmaler Pferdeschwanz fällt zwischen den Flügeln durch. Die alten Flügel sind unverändert.
- `SKIN0` (Startlook neuer Spielstände) ist die neue Waldfee; gespeicherte Looks bleiben.
- Wonyoung: Haarspangen entfernt. Outfits Astronaut und Partygast entfernt; Astronautenhelm, Jetpack, Partyhut bleiben einzeln.
- Fehler behoben: Beim Sitzen wurden geteilte Formen der Rock-Teile verbogen (`buendel` gießt Rock-Teile jetzt in eigene Netze).
- Handy-Test offen.

## Arme aus einem Guss, Wonyoung-Rock schmaler (22.12., Nisi)
- `chArmHaut`: Unterarm und Hand sind ein Profil mit weichem Handgelenk, gleiche Normalen und gleiches Hautmaterial (vorher war die Hand heller und eine aufgesetzte Kugel). Gilt für alle Kleider; unter Ärmeln schaut nur die Hand heraus. Mit Handschuhen bleibt die alte runde Hand darunter.
- Wonyoung-Rock (`wonyKleid`) rundum etwa 15 % schmaler, Umhang dazu näher am Rücken.
- Fehler behoben: Der Marshmallow-Stock begann bei vielen Kleidern an der Schulter statt in der Hand.

## Wüste neu (22.12., Nisi, nach Bildern hochgeladen zum Anschauen im Spiel)
- Aufbau (`WUD`, `wuBau`): Block-Pyramide mit goldener Spitze, Sandsteinfelsen mit Quelle und kleinem Wasserfall, Oasenteich mit eigenem Rand, begehbare Dünen mit Windrippeln (`wuH`, `wuMat`), Kakteen, Grün in Gruppen, Fackelschalen, Teppich, bemalte Tontöpfe (`wuTopf`, 3 Formen).
- Pyramide ohne Eingang (Wunsch Steffi). Nisi mochte die glatten Steine, Steffi die raue Textur mit bunten Lagen: eingebaut ist das Mittelding (`WU_PYR_MIX`=0.5; 0 glatt, 1 rau), nach Vergleichsbild A/B/C.
- Palmen: Stamm mit versetzten spitzen Schuppen (Netz läuft an den Kanten), gefiederte Wedel (`wuWedel`), zwei trockene Wedel, drei Datteltrauben.
- Hängematte samt ihren zwei Palmen näher an den See gerückt (x 40,6/40,8).
- Schlangenkorb (`wKorb`, vorher Steffis glatter Korb, auf Nisis Wunsch neu): geflochten, gemaltes Band wie bei den Töpfen, gedrehte Ränder, zwei Henkel. Flöte und Schlange unverändert.
- Keine Sternschnuppen (Nisi: nur Kosmos); neue Mitmach-Sachen bewusst weggelassen (Hängematte und Schlange gibt es schon).
- Fehler behoben: Tiere sanken bei Beschäftigungen in Dünen (Dünenhöhe in die Plätze), bei hohem Tempo lief man durch Dünen, grüner Streifen zwischen Wüstensand und Strand (`wuStrand`).
- Geprüft: `ek.py pruefen` ohne Fehler, Laufen/Springen, Tierlauf Tag und Nacht ohne NaN, Hängematte und Flöte; rund 12,2 Mio. Dreiecke in der Welt (vorher rund 12,0). Handy-Test offen.

## Ameisenigel und Emu neu (22.12., Steffi, freigegeben)
- Beide nach Rundum-Zielbild (`NEU`, `neu:1`), alte Builder entfernt.
- Ameisenigel: Kopf nach Tabelle `KP` (Vorderkante aus der Seitenansicht, Breite aus der Vorderansicht), Kinnlinie am Zielbild abgemessen. Steffi wünscht den weichen Übergang zum Rumpf mit rundem Kinn und kleiner Kehle. Zwischenstände mit aufgesetzten Kinnhöckern hat sie abgelehnt.
- Emu: heller graubrauner V-Kragen, cremefarbene Brust; Augen nach vorn gedreht (wirkten schielend).
- Tipp für weitere Tiere: Modell ohne Perspektive halb durchsichtig über das Zielbild legen und Umrisse abmessen.
- `ek.py pruefen` lief nicht (kein `tools/node_modules`, keine Paketinstallation); Syntax-Check und Vorschau-Renderings ohne NaN. Spiel- und Handy-Test offen.

## Wüste Feinschliff (22.12., Nisi)
- Quellfall als Kaskade: Spalt im Fels, zwei Wasserschalen (in `wuFels` eingeschnitten: `schalen`, `hoehlen`), Teich. Lage in `WUD.becken`. Flacher Schaum statt Kugeln. Ein zusätzlicher Kollisionskreis an den Schalen.
- Pflanzen neu aus eigenen Netzen (`wuBlatt`, `wuHalme`, `wuBluete`, `wuGruen`, `wuSchilf`, `wuSeerose`, `wuRanke`): Agave, Aloe (manche mit Blütenstab), Echeveria, Feigenkaktus, Säulen- und Kugelkakteen, Gras, Totholz. Palmen unverändert. Grün auf dem Quellfels sitzt per Strahl auf der Oberfläche.
- Fackeln: Sockel, drei geschwungene Füße, Lotusschale, Feuerzungen (`wuZunge`), Funken, dünner Rauch (`wuRauchTex`).
- Pyramidenspitze: `wuSpitze` (Platte, Türkisband, Schlussstein mit Sonnen).
- Test: pruefen ohne Fehler, Laufen/Springen, Tierlauf Tag und Nacht, Hängematte und Flöte. Dreiecke 12,29 → 12,59 Mio. Handy ungetestet.

## Zebrafink neu nach Steffis Zielbild (22.12., Steffi „perfekt“)
- `NEU['Zebrafink']`, ersetzt den alten Vogel-Zweig; `neu:1` in `PETS`, eigener Eintrag in `GANG`. Rosakakadu nutzt den alten Code weiter.
- Flügel: glatte Schicht plus einzeln nachgezeichnete Federn (flattern über `ouGelenk`). Schwanz: fünf Federn mit weißen Binden.
- Gesicht und Brust: feine gemalte Haut (Vielecke/Pinselstriche aus dem Zielbild) knapp über dem Körper.
- Augen: flache Wölbung direkt auf der Kopffläche (kein aufgesetzter Augapfel). Pausbäckchen sind echte Wölbungen im Kopfkörper.
- Kopf: kleine Federchen, Bäckchen mit feinen Härchen. Stirn und Schnabel leicht vorgezogen, damit das Auge von der Seite im Gesicht sitzt.
- Runden mit Steffi: erst zu wenig Detail, dann Augen abstehend und Bäckchen fehlten, dann Augen zu weit auseinander und Kopf zu glatt.
- Ca. 310.000 Dreiecke (andere neue Tiere ca. 190.000), Aufbau in der Vorschau ca. 2 s: am Handy auf Ruckeln achten.
- Geprüft: Vorschau (wach, liegend, schlafend, Laufen), `node --check`. Nicht geprüft: `tools/ek.py` (node_modules fehlt), laufendes Spiel, Handy.

## Kletterbaum am Berg + Flusseukalyptus über dem Bach (22.12., Steffi)
- `ouHolz`: Ketten aus [x,y,z,Dicke] werden zu einem Netz verschmolzen, danach Rinde (Furchen, Schälplatten, Moos, Astlöcher) entlang jeder Kette gemalt. Für neue Bäume wiederverwendbar.
- `ouKletterbaum` bei (53.4, 8.2): Äste bis 9,4 lang (nach Norden kurz wegen Zaun), Wurzeln, vier davon tauchen in den See (Wellenringe), Laubpolster und Lianen wie im Asien-Bereich. Neue Aktivität `klettern` (`sp.weg`, `ouPose`).
- `ouTorbaum` bei (46.75, 24.2, Drehung 0.927): der alte Höhlenbaum niedrig über dem Bach, Stammfüße auf beiden Ufern. Ersetzt den Baum bei (45.2, 27.9); der kleine bei (30.8, 6.4) ist unverändert. Erste Fassungen (Stelzenwurzeln, hoch) fand Steffi zu ausgedacht.
- Geprüft: Syntax, Zaunabstand (z min 3.2), Vorschau mit eigenem Renderer (Holz + Laub ca. 52.000 und 125.000 Dreiecke). Nicht geprüft: `ek.py pruefen` (three.js fehlte), Spiel, Klettern in Bewegung, Handy.
- Steffi hat die Vorschaubilder gesehen und das Hochladen freigegeben (22.12.).

## Waran neu (22.12., Steffi)
- `NEU['Waran']` nach Steffis Rundum-Ansicht, ersetzt den alten Echsen-Zweig; `neu:1` und neue Farben in `PETS`, `GANG['Waran']`.
- Bewegung: läuft auf allen Vieren. `maennchen` passt zur neuen Form (Kopf bleibt gerade, Arme hängen, Hinterbeine und Schwanz am Boden, Lift 0,9). Züngelt alle paar Sekunden (`ouZunge`).
- Ca. 200.000 Dreiecke, Aufbau in der Vorschau ca. 1,5 s (erste Fassung 286.000 / 3 s; abgespeckt durch gröbere Grundnetze und fünfeckige Schüppchen).
- Geprüft: Vorschau (wach, liegend, schlafend, Laufen, Männchen), `node --check`. Nicht geprüft: `ek.py`, laufendes Spiel, Handy, Klettern auf dem neuen Baum (`klettern` bewegt die Beine nicht).
- Steffi hat die Bilder gesehen und das Hochladen freigegeben.

## Outback-Bewegungen: Hüpfen, Fliegen, Klettern (22.12., Steffi)
- Känguru (`kaengHupf`): Beine stoßen nach hinten ab und schwingen zur Landung vor, Schwanz hält dagegen, Arme angezogen. Sprungtakt 6 statt 9, Höhe 0,6.
- Zebrafink (`zfFlug`): ab ca. 5 m Weg Wellenflug (0,62 s flattern, dann gefaltete Flügel), die letzten ca. 2,5 m tippelt er. Flugflügel aus einzelnen Federn (`zfFluegelGe`, erst beim ersten Flug gebaut), kein zweites Tiermodell. Geht auch beim Auf- und Absteigen auf Ast und Nest.
- Klettern (`OU_ACT.klettern`): Beine laufen mit, Wippen und Schaukeln verkleinert. Bilby und Kragenechse rutschen noch, bis sie einen `GANG`-Eintrag haben.
- Geprüft: `node --check`, bewegte Vorschau mit den Funktionen aus der `index.html`. Nicht geprüft: `ek.py`, laufendes Spiel, Handy.

## Galaxie-Alien (22.12., Steffi)
- Ersetzt das Haustier Galaxiedrache (Kosmos-Ei) an derselben Stelle in `PETS`: vorhandene Drachen im Spielstand werden zum Alien. Der Wächter Sternendrache bleibt.
- `NEU['Galaxie-Alien']` nach Steffis Rundum-Bild: großer Kopf mit prallen Backen (Exponent 2.75), drei lila Augen, Antennen mit rosa Kugeln, Blattohren, heller Bauch, Stummelschwanz. Haut-Shader `alienhaut` (Verlauf, lila Rand), Glitzersterne und Funkelsternchen.
- Augen: je eine weich gemalte, flache Fläche mit Vertexfarben (`augFarbe`) plus zarter Schein. Erste Fassung gewölbt: von schräg verrutschten die Pupillen, das dritte Auge wirkte schielig.
- Bewegung: aufrecht auf zwei Beinen (`GANG` `zweibein`, `zweiGang`), winkt, wenn man nah ist, funkt ab und zu mit den Antennen.
- Geprüft: eigene Vorschau (Rundum, Laufen, Sitzen, Schlafen, Winken), `node --check`. Nicht geprüft: `ek.py`, laufendes Spiel, Handy, Shader in echtem three.js.
- Steffi hat die Bilder gesehen und das Hochladen freigegeben.

## Schneeland neu gestaltet (22./23.12., Nisi)
- Iglu neu (unregelmäßige Schneeblöcke, Kappen, Eiszapfen, Fenster, eingerichtet; Körbchen nur für kleine Tiere), Kranz auf dem Schlussstein, echte Lichterketten (`snKette`, `IGKETTE`, am Eingang und unter der Schneekappe).
- Eisfläche und Eisloch neu, Schneeboden mit Wehen und Spuren, neue Tannen, Bänke, Laternen, Schneemänner. Schlittschuhbude (`schGestell`) und Deko-Schlitten (`schSchlitten`).
- Seeform: Buchten und Landzunge über `SNP.see.bu` (`snSee`), Schilf.
- Erst ein gefrorener Wasserfall als Blickfang: sah aus wie Würmer, raus. Stattdessen Rodelhügel (`ROD`, `snRodel`).
- Haustier-Aktivität `rodeln` (`rodelPose`, 4 Plätze, einer nur für den Pinguin): Stufen hoch, rutschen, auf dem Eis ausdrehen, zurück. `RODAUF` liegen auf dem Bauch, die anderen bleiben waagerecht und sinken um `RODTIEF` in den Schnee.
- Geprüft: `ek.py pruefen`, Tier-Lauf Tag/Nacht (kein NaN, Pinguine rutschen von selbst), Laufen/Springen. Nicht geprüft: Bewegung im echten Spiel, Handy. Springen über den hinteren Zaunrand (bis z 107) ging schon vorher.
- Nisi hat die Bilder gesehen und das Hochladen freigegeben.

## Feen-Outfits, Lockenfee, neue Hüte fertig (22./23.12., Nisi)
- Neue Komplett-Looks nach Nisis Blättern: Lockenfee (`vierlocken`, Kleid `bluete`, Blütenflügel, Schnürstiefel, Blumenarmbänder, Blütenspangen), Pilzmädchen und Beeren-Fee (lange Flechtzöpfe `flecht`/`flechts`, ohne Sachen in der Hand). Alle Einzelteile stehen auch unter „Anpassen“.
- Spitze Ohren für alle Feen (`ohr`, `hOhr` rückt die Haare dahinter ein Stück zurück).
- Längeres Pony nur bei `flecht`/`flechts` (`ponyLang`); die 17 alten Frisuren sind pixelgleich wie vorher (Nisis Wunsch).
- Lockenfee-Haare in mehreren Runden: aus „Würmern“ wurden modellierte S-Locken (`hForm`/`hSkulpt`), Pony oben mit der Kappe verschmolzen (`vlGrund`, `hKappeForm`), Glanz über `aH.z=-1` (Rauheit 0.36).
- Raus: Hacker, Pirat, Astronautenhelm, Katzenohren, Rucksack. Alte Spielstände werden beim Laden auf „Nichts“ gestellt.
- Schleifen beim Pharaotuch und bei den Hörnchen verschoben (stachen durch), Zöpfe unter Strohhut/Zylinder oben rund statt zackig.
- Geprüft: `ek.py pruefen`, Reiten, alle Hüte mit den neuen Haaren. Nicht geprüft: Handy (Lockenfee ca. 440.000 Dreiecke, erster Aufbau am Testrechner ca. 2,5 s).
- Nisi hat die Bilder gesehen und das Hochladen freigegeben.

## Bilby neu nach Zielbild (23.12., Steffi)
- Neu gebaut nach Steffis Rundum-Bild (`'Bilby'(H)` in `NEU`): sitzt, schläft, läuft auf vier Pfoten (`GANG`), klettert, scharrt beim Buddeln mit den Ärmchen. Ca. 132.000 Dreiecke sitzend, 111.000 laufend.
- Runden: Schnauze von der Seite abgepaust (war zu lang und huckelig), Nase läuft in die Schnute statt draufzusitzen, Augenfläche flach und um `AW` 0.72 nach außen gedreht.
- Von vorne wirkten die Augen gequetscht, weil neben dem schmalen Nasenrücken dunkle Rinnen standen: Rücken breiter, und am Ende des Builders werden nur die Normalen im Gesicht geglättet (auch unterm Kinn, sonst grünlich).
- Geprüft: Vorschau-Renderer in allen Haltungen (kein NaN), `node --check`. Nicht geprüft: `ek.py pruefen` (`tools/node_modules` fehlt), echtes Spiel, Handy.
- Steffi hat die Bilder gesehen und das Hochladen freigegeben.

## Kragenechse neu nach Zielbild (23.12., Steffi)
- Neu gebaut nach Steffis Rundum-Bild (`'Kragenechse'(H)` in `NEU`): Kragenumriss aus der Vorderansicht abgepaust und gefaltet, Rumpfprofil aus der Seitenansicht, vier Beine (`GANG`), geringelter Schwanz. Altes Modell (drei Scheiben) entfernt.
- Kragen steht jetzt immer offen wie auf dem Bild (vorher klein, klappte nur bei Nähe auf). Kommt man nah: etwas größer, kippt vor, zittert, dreht sich zur Figur, ❗. Zum Schlafen angelegt. Gruppe `ouKragen` bleibt im Ursprung, Drehpunkt in `userData.dreh`.
- Augen: auf den Kopf projiziert wickelten sie sich um die Backe (schief, von der Seite schmal). Lösung: unter jedem Auge ist `kopfF` eine Kugel.
- Ca. 185.000 Dreiecke sitzend (erster Stand 235.000, Schuppen und Kragen gröber, kein sichtbarer Unterschied).
- Noch anders als das Bild: Flankentupfen blasser, Schwanzspitze biegt weniger nach vorn.
- Geprüft: Vorschau-Renderer in allen Haltungen (kein NaN), `node --check`. Nicht geprüft: `ek.py pruefen` (`tools/node_modules` fehlt), echtes Spiel, Handy.
- Steffi hat die Bilder gesehen und das Hochladen freigegeben.

## Sechs Wünsche rund um Wüste, Outback und Urzeit (23.12., Nisi)
- Wüsten- und Outback-Boden reichen bis an die Zäune (`wuD` mit Schalter `zaun`, `ouZaun`).
- Outback: Lehmhügel ist jetzt ein Ameisenhaufen (`AH`, `ouAmeisenhaufen`, 45 Ameisen als InstancedMesh, `ouAmeisenFx`). `ouKathedrale` gelöscht.
- Känguru: Seitenlage `lummel` (sah aus wie Totenstarre) raus, die zwei Plätze nutzen die Schlafpose.
- Moorteich: Nordufer von z ca. 15,4 auf ca. 18 zurück (`UV.TE` z 21.7, rz 3.9, `uvTF`), nach Nisis eingezeichneter Linie, neu bepflanzt.
- Koi füttern: Futter liegt erst in der Hand und wird geworfen (`gaWurf`, `armDreh`). Vorher kam es aus dem Bauch.
- Pyramide: Steinspitze statt Gold (samt Funkeln), vorn eine kleine ausgebrochene Öffnung mit dunklem Gang (`wuOeffnung`, `WU_LOCH`), man kann nicht rein.
- Geprüft: `ek.py pruefen`, Tier-Lauf Tag/Nacht, Laufen/Springen an den geänderten Stellen (gleich wie vorher). Nicht geprüft: echtes Spiel, Handy.
- Nisi hat die Bilder gesehen und das Hochladen freigegeben.

## Lockenfee-Feinschliff: Schleifen, Haarstruktur, Jetpack raus (23.12., Nisi)
- Die vier Schleifen schwebten neben den Zöpfen. Jetzt kommt ihr Platz aus denselben Daten wie der Gummi-Ring (`lockenSchleifen`); oben legt sich die äußere Schlaufe über den Zopf. Unter Zylinder und Strohhut oben keine (Krempe).
- Haarstruktur: feine Rillen je Locke (`hForm`, zweite Rille `zweit` in den Zöpfen), Kappe hinten zum oberen Gummi gekämmt. Shader `haar4`: `aH.z` unter -1 = Glanzhaar mit Strähnchen. Die alten Frisuren sind pixelgleich.
- Jetpack aus den Skins entfernt, alte Spielstände werden auf „Nichts“ gestellt.
- Krone bei der Lockenfee schmaler und höher, damit sie nicht in die Schleifen sticht.
- Geprüft: `ek.py pruefen`, Schleifen ganz nah auch mit Hüten. Nicht geprüft: Handy.
- Nisi hat die Bilder gesehen und das Hochladen freigegeben.

## Mandrill, Kapuzineräffchen und Stinktier neu (23.12.)
Steffi, drei Zielbilder. Kapuziner und Stinktier überarbeitet, das „Äffchen“ durch ein Mandrillbaby ersetzt (gleicher Platz in `PETS`, Spielstände passen weiter).
- Bewegungen: alle drei laufen auf vier Beinen (`GANG`), Lage 3 ist das Steh-Modell. Die Sitzfigur hat Gelenke `ouKopf`, `ouArm` (`dvPose`, `dvSpiel`).
- Aktivitäten: Mandrill im Laub wühlen (`wuehlen`) und Fellpflege (`pflege`); Kapuziner Nüsse knacken (`knacken`) und mit Blättern einreiben (`einreiben`); Stinktier Warntanz im Handstand (`handstand`) und Käfer am Baumstumpf suchen (`stoebern`). Plätze in `dvDschungel` / `dvWald`.
- Der Mandrill übernimmt Trommeln, Banane usw. vom Äffchen; die Liane gehört jetzt dem Kapuziner.
- Runden: Stinktier-Backen erst spitz, dann zu dick, jetzt schlank mit Fransen; Nase von Kugel auf anliegende Kappe. Mandrill-Bart von Weißgelb zu Hellbraun, an die Backen angebunden; Backenfell erst dicke Locken, dann feine Härchen in Fellfarbe. Der Bart hat eine eigene Zufallsfolge, damit er so bleibt.
- Geprüft nur mit Vorschau-Renderer (Standbilder, Bildfolgen) und einem Ersatz-Starttest (Skript lädt ganz durch). `ek.py pruefen` ging nicht (kein three.js auf dem Rechner).

## Trommeln mit den neuen Tieren (23.12.)
Steffi. Der Mandrill traf die Trommel nicht: Arme sind nur gedreht, nicht mehr gestreckt wie beim Äffchen.
- Trommeln 1 und 2 (für die Tiere) niedriger: H 0.5 / 0.56, R 0.46 / 0.54. Die Trommel der Figur ist unverändert.
- `dvSpiel` rechnet den Armwinkel aus Trommelhöhe und `userData.hand`. Platz: 1.25+0.95*Größe (`trPlatz`) hinter der Trommel; die Gebiets-Plätze stehen jetzt genauso (vorher viel zu weit weg).
- `affeGreif` (alter Greif-Code) fasst nur noch Zahlen an, sonst setzt er die neuen Gelenk-Arme zurück.
- Gemessen und gerendert mit dem Vorschau-Renderer, nicht im echten Spiel.

## Bank, Rodeln für die Spielerin, Moor-Wasserfälle (23.12., Nisi)
- Schlittschuhbude (`schGestell`, `schSchuh`) entfernt. Die Bank steht schräg an ihrem Platz (`SNP.banke`), Laterne mit Abstand (`SNP.bankLicht`), lila Baum am alten Bankplatz (`SNP.lila`).
- Rodeln: Knopf „Rodeln!“ am Hügel (`rodelPlatz`, `rodelSpieler`), Stufen hoch, sitzend runter aufs Eis. Erst auf dem Bauch gebaut, Nisi wollte auf den Po wie bei den anderen Rutschen.
- Wasserfälle: Erster Versuch mit Steinstufen und Felswänden war nicht gewollt und ist komplett raus. Gemeint war: oben lief das Wasser „abgehakt“ rein. Jetzt endet das Teichwasser sauber unter dem Fall (ohne weißen Zackenrand), der Fall blendet weich ein und biegt rund über die Kante, das Ufer an der Kante ist etwas höher (`uvH`).
- Kleiner Fall: oben am Austritt wenig breiter (`uvRinne`). Ein Ufersteinchen am Steilhang hing in der Luft und sitzt jetzt tiefer (`uvRinneUfer`).
- Geprüft: `ek.py pruefen`, Tier-Lauf Tag/Nacht, Laufen/Springen. Nicht geprüft: echtes Spiel, Handy.

## Kosmischer Hirsch: 12. Kosmos-Tier und Reittier (23.12.)
Nach Steffis Rundum-Ansicht, von ihr freigegeben („perfekt“). `NEU['Kosmischer Hirsch']`, Laufen `hirschGang` (vier Beine mit Knien, verbeugt sich bei Nähe, lässt Sterne aus dem Geweih rieseln).
Magisches Ei jetzt auch im Kosmos, `MAGIE_P` 0.04 → 0.06 (Mondwölfchen und Sternenkeim bleiben bei je 2 %).
Reittier: `S.mountArt`/`mountArt()`, `HIRSCH_SC` 1.6, gleicher Sattel wie beim Einhorn (ohne Zaumzeug), Auswahl im Shop unter „Reittier“, gesperrt bis geschlüpft. Beim Reiten liegt die Mähne enger an (`reit`).
Geprüft: Syntax, Vorschau-Bilder (stehen, liegen, schlafen, Reit-Form ohne Sattel), ca. 323.000 Dreiecke. Nicht geprüft: echtes Spiel, Sattel und Reiterin, Handy, `tools/ek.py pruefen` (ging in der Cloud nicht).

## Die fünf Einhörner neu, mit eigenen Sätteln (23.12.)
Steffi wollte das Regenbogen-Einhorn 1:1 nach ihrem Zielbild (schlanker, magischer, Seidenhaare, längeres weißliches Horn, Glitzer am Körper, feine Hufe, Fesselbehang) und die anderen vier im selben Stil. Abgenommen nach Bildern: Regenbogen, Blüten, Eis, Feuer, Sternen, jedes mit eigenem Sattel (ersetzt für Einhörner die alten Sattel-Stile; die Auswahl „Sattel-Stil“ gibt es nur noch beim Hirsch).
Technik: `ehKern({tier,pose,sattel})` baut Körper, Haare und Sattel als fertige Netze (Haltung 0 Stehen, 1 Schlafen, 2 wach Liegen), ca. 172.000 bis 194.000 Dreiecke. `ehTier` zeigt bis dahin das alte Einhorn und tauscht dann aus. Bauzeit am Rechner 5 bis 11 s je Netz, danach aus IndexedDB. Laufen über den Gang-Shader (`GANG`, nur der Körper), Reiten mit `ehSitz`.
Geprüft: Netze gleich wie die abgenommenen, Einbau im Probelauf mit Attrappen, Syntax. Bilder mit eigenem Zeichenprogramm, nicht aus dem Spiel. `tools/ek.py` lief nicht (Werkzeuge ließen sich nicht einrichten).

## Rosa Kakadu neu nach Steffis Zielbild (23.12.)
Letzter Platzhalter im Outback. Vorlage: "Rosa Kakadu, Rundum-Ansicht". Erste Fassung abgelehnt: Haube wie aufgeklebt, Schnabel klobig, Flügel ohne Übergang und nicht fein. Zweite Fassung: Steffi "sieht toll aus, lad hoch".
Haube: Federn als Abstandsfelder (`KAMM`, `feder_`), weich mit dem Kopf verschmolzen (`kopfH`), ein Netz, am Ansatz genau die Kopffarbe. Schnabel: Umriss aus dem Zielbild nachgezeichnet, als Fläche zwischen Firstlinie und Schneide (`schale`). Flügel: Dicke läuft zur Schulter auf null, viele kleine Federreihen, Brustflaum über der Vorderkante. Offene Flügel: eigene Form `kkFluegelGe` (der Fink bleibt wie er war).
Bewegungen: tippelt, flattert in Runden (`zfFlug`), Duschen mit ausgebreiteten Flügeln, Kopfüber am Ast (`kkFluegel`).
Geprüft: ca. 205.000 Dreiecke, keine NaN in allen Haltungen, Aufbau etwa so lang wie beim Zebrafinken, ganzes Skript im Probelauf mit Attrappen durchgelaufen. Bilder mit eigenem Zeichenprogramm, nicht aus dem Spiel; `tools/ek.py` lief nicht (kein `node_modules`, Netz gesperrt). Handy ungetestet.

## Kosmos neu gestaltet (23.12., Nisi)
Nach ihren Zielbildern (Kristallbäume, Sternenbett), drei Runden.
- Boden: acht große Krater (`KOP.krater`) plus kleine, Moosinseln (`KOMOOS`) als Pflanzplätze, Bodensternchen. Trampelpfade erst gebaut, dann auf ihren Wunsch entfernt.
- Bäume, Büsche (`KOBUSCH`) und Pilze (`KOPILZ`) im Kristallstil, Bäume auch in der Fläche, großer bunter Baum hinter dem Glockenspiel.
- Sternenbett: Felsplattform mit Steintreppe (`koPlattform`), Holz-Doppelbogen mit Mond und Ranken, rundes Flicken-Bett, Zaun, Fernrohr. Sterne-gucken-Kamera liegt über dem Bogen. Mittleres Kissen und Hocker entfernt, ein großes Kuschelkissen (`KODECKE2`).
- Glockenspiel schräg und drehbar (`KOP.gate.yaw`, `KOG.pt`), Position nach ihrer Linie (-9, 12.6).
- Schwerelos-Strudel: facettierter Steinrand mit Leuchtlinie und Kristallen (`koNebRand`), neue Nebeltextur (1024, sRGB), Glitzerstaub (`koGlitzBau`), Wirbelbänder (`koWirbel`), kleine Planeten, Mond und Sterne (`koHimmel`).
- Geprüft: `ek.py pruefen`, Laufen/Treppe, Glockenspiel, Sterne gucken, Schweben, Tierplätze Tag/Nacht. Nicht geprüft: echtes Spiel, Handy.

## Schneeland: zwei Bänke raus (23.12., Nisi)
Die Bank mit den Kissen am Iglu und die beim lila Baum am Teich sind samt Picknick-Tischchen entfernt (`SNP.banke` hat nur noch die Bank am alten Platz der Schlittschuhbude). Die früheren Plätze bleiben bei den Schlafmulden ausgespart, damit sich nichts anderes verschiebt. Laternen unverändert.

## Tempo: Schatten, Bündeln, Tierschilder, Ladezeit (23.12.)
Nisi: Laden dauert lange, es ruckelt; Namen über den Tieren nur noch beim Antippen. Von vier Vorschlägen gewählt: 1 (Schatten) und 3 (Einzelteile zusammenfassen). Nicht gewählt, noch möglich: schlankere Figur/Tiere (2), Tiere erst nach dem Startbildschirm laden mit Ladebalken (4).
- Tierschilder: `s.lab` nur für das angetippte Tier (`petsSchritt`).
- Gebiete wurden beim Start zweimal gebaut; jetzt nur noch in `featuresLoad()`. `golemInit` hält die Golem-Kollision auch beim Neubau.
- `schattenSparen`: castShadow aus, außer `userData.baum`/`userData.tier`.
- `buTakt`: sucht alle 60 Bilder neue Gruppen, fasst Teile gleicher Materialart je 32-m-Kachel zusammen (nur bis 2.500 Punkte), löst geänderte Teile wieder heraus.
- Gemessen mit 80 Tieren (vorher → nachher, Stand 3f13fce): Zeichenaufträge Start 1132→625, Mitte 1775→888, Asien 1799→941, Wüste 1870→989, Kosmos 2003→1126, Biom 747→522. Dreiecke (Mio): 5,37→3,00 / 6,94→4,34 / 10,17→7,59 / 8,65→5,86 / 10,44→8,26 / 1,99→1,82. Speicher 895→928 MB. Laden auf dem Testrechner 69→51 s.
- `tools/ek.py pruefen` läuft hier in `Page.goto: Timeout` (Laden über 30 s); geprüft mit längerem Zeitlimit.

### Offene Tests (Stand 23.12., aus CLAUDE.md hierher)
- Im echten Spiel/Handy ungetestet: Känguru-Hüpfen, Zebrafink-Flug, Klettern-Beine; Galaxie-Alien (Laufen, Winken, Funken, Haut, Augen; 80.000 Dreiecke); Bilby (Laufen, Klettern, Buddeln, Gesichtslicht; 132.000); Kragenechse (Laufen, Klettern, Kragen-Zittern, Schlafen; 185.000); Mandrill, Kapuziner, Stinktier, Hirsch (auch Reiten); Schneeland-Rutschen; Outback-Bäume `ouKletterbaum`/`ouTorbaum`; neue Einhörner (Start, erste Ladezeit, Liegen, Laufen, Reit-Sitz; 180.000); Rosa Kakadu (Laufen, Fliegen, Duschen, Kopfüber; 205.000); neuer Kosmos.
- Laufen auf vier Beinen, Koala-Klammern und Schönlori-Tippeln/Flügelschlag (22.12.): Test im Spiel offen (Ruckeln beim ersten Loslaufen). Mondwölfchen hüpft noch.

## Kosmos: Boden bis fast an den Zaun, Krater vor dem Glockenspiel, Sterne-Knopf (23.12., Nisi)
- Mondboden auf der Zaunseite verlängert (bis ca. lokal x -20.9, z -8..19): `koRho` = Kern (`koRhoKern`) weich vereint mit abgerundetem Streifen. Pflanzen und alte Kiesel rechnen weiter mit dem Kern, damit nichts wandert.
- Sechs neue Krater (`neu:1`) und fünf Bodensterne vor dem Glockenspiel.
- „Sterne gucken“ reicht jetzt bis oben an die Treppe (Radius `s.r+3.4`). Nisi kam einmal nicht aufs Bett, danach ging es; nicht nachstellbar (Treppe ist gesperrt beim Reiten oder mit Ei).

## Kosmos: zwei Bäume (23.12., Nisi)
- Kleiner Silberbaum neben dem Glockenspiel (lokal -12.6, 3.0) mit eigener Moosinsel; der kleine Krater dort ist nach (-16.0, 1.4) gewandert.
- Eckbaum hinter dem Sternenbett (-17, -15) jetzt großer bunter Baum wie die beiden anderen (Höhe 10.4, unter 11, sonst bekäme er die Mondschaukel).
- Nebenbei gesehen, war schon vorher so: ein Netz am Ursprung hat NaN-Werte (Konsole: `computeBoundingSphere`), ohne sichtbare Folge; noch nicht untersucht.

## Entdeckerin und Wald-Einhorn (23.12.)
- Prinzessin-Look raus, dafür „Entdeckerin“ nach Nisis zweitem Rundum-Blatt: Kleidung `natur` (Latzhose, Hemd mit Kragen und gekrempelten Ärmeln, Flechtgürtel, geblümte Umschläge), Schuhe Wanderstiefel, Frisur `abenteuer` („Abenteuerzöpfe“: Kürbis-Dutts, Flechtkranz, sechs Zöpfe, S-Locken per `hSkulpt`, Blätter alle grün). Code: `abFrisur`, `abSchmuck`, `naturKleid`, `naturBein`, `naturAermel`, `naturSchuh`.
- Ein erster Entwurf (Senfstreifen, Wuschelzopf) wurde auf Nisis Wunsch ersetzt.
- Wald-Einhorn (`EH_ART` 'wald', `UNIV`-Gewicht 14 von 100; Regenbogen 30, Blüten 22, Eis 13, Feuer 13, Sternen 8): eigener Sattel ohne Zaumzeug, lockerer Blumenkranz mit Ranke, Blätter in den Haaren, Goldsterne. Kopfänderungen nur im Block `if(TIER==='wald')` in `ehKern`; die fünf anderen Einhörner sind unverändert. Schlüpfen aus dem Ei im Test geprüft.
- Offen: Feinschliff an der Entdeckerin; im Spiel/Handy ungetestet.

## Zweig-Hüpfer neu nach Steffis Zielbild (23.12., „absolut perfekt“, hochgeladen)
- `wichtNetze` Art 10 (Art 11 bleibt der Sternenkeim): Birkenrinde, Ästchen aus dem Kopf gewachsen, Blätterschopf, Blattkragen, Ranke, Eichel-Rassel, Schlafpose im Sitzen. Maße aus dem Rundum-Blatt, 474 Bildpunkte = 1. Ca. 152.000 Dreiecke. Der alte `NEU._wicht`-Builder dieses Wesens ist raus.
- Teile g, kopf, armM/armP (Rassel), beinM/beinP mit Drehpunkten in `T.piv`; `wichtKind` macht daraus Gelenk-Gruppen. Freu-Gesicht auch über `userData.frohBis`.
- `huepferGang`: tippelt, winkt, wenn man nah ist. `ZH_ACT`: `rasseln` (Tanz mit der Eichel, dann horchen) und `hopsen` (drei Sprünge, der dritte mit Drehung, Blättchen). Zwei eigene Plätze vor dem Zauberbaum (lokal -3.0, 6.5 und 3.2, 6.2).
- Geprüft: Syntax, keine NaN, ganzes Skript lädt im Ersatztest (Kosmos-Deko nur in der Testkopie überbrückt), Eichel und Hand gehen bei keinem Ablauf in den Kopf. `tools/ek.py pruefen` lief nicht (kein `node_modules`). Im Spiel und am Handy ungetestet.

## Reiten: richtig im Sattel, Zügel in den Händen (23.12.)
Nisi (mit Screenshot): Figur schwebte, Riemen am Maul und Zügel falsch.
- Ursache Schweben: Sitzhöhe nach tiefstem Kleidungsstück (`unten(a)`), bei Röcken bis 0,5 zu hoch. Jetzt Po-Unterseite `PO_Y=1.09` (× Größe) auf der Sattelfläche (neue Einhörner `ehSitz[0]*RIDE_SC-0.13`, Hirsch `2.195*HIRSCH_SC`).
- Beine hängen gestreckt seitlich herunter (`REITBEIN`), nicht mehr wie auf einem Stuhl. Röcke fallen über die Beine (`rockFaellt`, Zweig `reit`): je Spalte wird der Saum über den Oberschenkel gehoben, nach oben auslaufend, dadurch bleiben Borten dick. Erster Versuch (jede Ecke einzeln hochschieben) gab Fetzen. `r=0.335`: das schräge Bein ist senkrecht gemessen dicker als sein Radius.
- Nasenriemen schräg nach Nisis Linie (oben vor dem Auge, unten hinten am Kiefer), Ringe unten hinten.
- Zügel nicht mehr im Sattelnetz: `zuegelNeu` zeichnet sie jedes Bild vom Ring (`Z.zaum`) außen an der Mähne in die Hände (`griff`), Bogen zwischen den Händen. Mit Ei hängen sie über dem Knauf.
- Wald-Einhorn und Hirsch haben weiterhin kein Zaumzeug.

## Einhorn sprang zwischen alt und neu (23.12.)
Nisi: „glitcht immer noch zwischen dem alten und dem neuen Einhorn“.
- Ursache: Jedes neue Netz (Stehen, Schlafen, Liegen, Reittier) wird erst beim ersten Gebrauch gebaut (hier 1,6–3,3 s je Netz, am Handy vermutlich länger). Solange stand das alte Einhorn als Platzhalter da. Nach jeder Änderung an `ehKern` wird alles neu gebaut.
- Jetzt: kein Platzhalter mehr (nur Funkeln), Schlaf-/Liegehaltung wechselt erst, wenn das Netz da ist (`ehBereit`), `rideOn` wartet auf das Reittiernetz, das bei vorhandenem Sattel vorab geholt wird.
- Absicherung: IndexedDB nach 2,5 s aufgeben, Worker nach 60 s selbst bauen.
- Test mit echtem Ladeweg (`navigator.webdriver` überschrieben), erste und zweite Sitzung.

## Sternendrache-Wächter neu nach Steffis Blatt (23.12., „sieht mega aus“, hochgeladen)
- `drachenNetze` (Worker, ca. 122.000 Dreiecke) und `drachenWaechter`: Galaxie-Haut, Kristalle, Flügel mit Sternen, Maul direkt nach dem Blatt abgezeichnet.
- Schläft auf seiner Steinplatte; die Platte bleibt daheim, er läuft dorthin zurück (`userData.heimschlaf`). Feuer wie vorher (`wGlut`). Die alte `drache()` bleibt für den Haustier-Code.
- Nur mit Node-Simulation getestet, nicht in echtem 3D und nicht am Handy.
- Rauchschwaden aus den Mundwinkeln (`drachenRauch`, Steffi 23.12. „lad hoch“): weiche durchsichtige Bänder, atmen im 3,4-s-Takt, weg beim Schlafen und Feuerspeien. Nur mit Simulation und eigenem Vorschau-Renderer geprüft.

## Lavagolem nochmal neu: weicher, Feuer wie am Vulkan (23.12., Steffi „sieht fantastisch aus“, hochgeladen)
- `golemNetze` (Worker, ca. 82.000 Dreiecke): Brocken nach Steffis Blatt, dunkle Umrisse raus („zu comic“), weiche Schatten zwischen den Steinen.
- `golemWaechter`: Flammen als Shader-Flächen (`GOLEM_FEUER`), Rauch über `vuRauch`, Glutfunken und Ascheflocken, Namensschild höher (`u.h`).
- Geprüft: Syntax, Wächter-Simulation in Node, Flammen-Shader im Testbrowser, eigener Vorschau-Renderer. `pruefen`, laufendes Spiel und Handy nicht.

## Neuer Dschungel mit Blätterschirm (23.12., Steffi „genau so will ich den haben“, hochgeladen)
- Neu: Urwaldriese mit Höhle und Steg hinten herum, lebende Wurzelbrücken, Baumhaus als Blätterschirm (blendet bewusst nicht aus), Netz, 2 Stockschaukeln, 2 Schwing-Lianen, Kletterfeige, Nester, Trommeln im Lehmfleck, Quellfels mit Teich, Bach und Matschpfütze, fleischfressende Pflanze mit 3 Köpfen, Blütenbogen und Weg zum Zauberbaum.
- Raus: Dschungel-Rutsche (Steffis Wunsch) samt `jRutschAuf`, `dBaum`, `dBruecke`, `dLeiter`.
- Code: Modul `DJ` vor `ZB.jungle=DJ.zone`; Trommeln, Teich und Wasser leiten dorthin weiter. Blätter tragen ein gerechnetes Bild (`alphaTest`, Gruppen mit `keep`).
- Wege: Wurzelaufgang, beide Brücken und Steg sind EIN `b`-Pfad in `st.klettern` (bei getrennten hing man an den Nahtstellen).
- Tempo: abgespeckt auf ca. 705.000 Dreiecke (alter Dschungel ca. 746.000, Vorschau-Zählung). Schatten werfen nur Stämme, Äste, Kronen (ca. 118.000 statt 285.000): neue Teile ohne `baum:1`, wenn es kein Baum ist.
- Geprüft: Syntax, unbekannte Namen (tsc), Wege und Erreichbarkeit nachgerechnet, eigener Vorschau-Renderer (ohne Tiere und Schatten). `pruefen`, laufendes Spiel, Schwingen/Schaukeln in Bewegung und Handy nicht.

## T-Rex-Wächter neu (23.12., Steffi „den können wir so nehmen“, hochgeladen)
- Erste Version realistisch (Steffi: passt stilistisch nicht zu Mondwolf und Waldweisem), dann im Spielstil: klare Rot-Braun-Flächen, großer Kopf, Bernsteinaugen mit Schlitzpupillen, Brauen, Kratznarben, weniger und größere Fangzähne mit Zahnfleischrand.
- `trexNetze` (Worker, ca. 151.000 Dreiecke), `trexWaechter`: Beine mit Hüfte, Knie, Ferse, Zehen (Füße folgen dem echten Weg), Schwanz und Rumpf ein Netz mit Welle, Hals dreht weich mit. Die Netze werden pro Bild verbogen (Node ca. 1,5 ms), nur solange sichtbar.
- Geprüft: Syntax, Wächter-Simulation in Node, Zähne dringen nirgends ein, eigener Vorschau-Renderer mit dem echten Spielcode. `pruefen`, laufendes Spiel und Handy nicht.

## Einhörner mit dicken Locken, etwas breiter, neuer Waldkranz (23.12., Steffi „alle hochladen“, hochgeladen)
- Nisi: Haare wirkten wie Zuckerwatte. Jede Strähne ist jetzt ein runder Strang mit Rillen und eingerollter Spitze (`locken()` in `ehKern`), darunter eine dünnere glatte Unterlage.
- Im Schlaf (pose 1) Locken dünner und ohne Einrollen, sonst verknäulen sie sich.
- Figur: Mittelding zwischen der alten und der Breite vom Zielbild.
- Blüten-Einhorn: Blumenhalskette höher, Schmuck liegt auf den Locken.
- Wald-Einhorn: neu modellierter Blumenkranz passend zur Frisur.
- Am Handy und beim Reiten nicht getestet.

## Yeti-Wächter neu (23.12., Steffi „der ist fantastisch“, hochgeladen)
- Nach Steffis 360°-Blatt: flauschiger Körper mit Fellkapuze, hellblaues Gesicht, leuchtende Augen, Eishörner, drei Stirnkristalle, Schulterplatten und Armschienen mit Rauten-Rune, Seilkette mit Kristallzähnen, blaue Hände und Zehen, Puschelschwanz. Der alte wKit-Yeti ist raus, der Gorilla unverändert.
- `yetiNetze` (Worker, ca. 174.000 Dreiecke, in Node ca. 4 s), `yetiWaechter`: Körper wiegt um die Hüfte (`wiege`), Beine drehen nur dort, damit keine Beinkante vor dem Bauch steht; Arme schwingen gegengleich, Vorführung mit hochgerissenen Armen und Brüllen, eigenes Blinzeln.
- Unterschiede zum Blatt: keine gezeichneten Umrisse, Schulterplatten etwas seitlicher.
- Geprüft: Syntax, Wächter-Simulation in Node, `yetiNetze` läuft für sich allein, eigener Vorschau-Renderer. `pruefen`, laufendes Spiel und Handy nicht.

## Storch neu (23.12., Steffi „das ist perfekt“, hochgeladen)
- `'Storch'(H)` in `NEU` nach Steffis Zielbild: Küken mit großem Kopf, Kulleraugen, rosa Bäckchen, langem Schnabel. Kopf, Hals und Rumpf sind EIN Netz (zwei Netze gaben eine sichtbare Kante am Hals), bei y 2,07 in fest und beweglich geteilt.
- Steffis Wünsche: buschiger Übergang Hals/Brust (viele feine Strähnen), kein Huppel über dem Schnabel, Härchen am Hinterkopf laufen mit der Rundung nach unten.
- Beschäftigungen: auf einem Bein im Teich stehen, klappern mit dem Kopf im Nacken. Gelenke in `stTier`, der Hals biegt im Shader (`stBiegMat`).
- Falle: alles, was zum Kopf gehört, vor dem Zusammenfassen anlegen, sonst bleibt es beim Klappern in der Luft stehen.
- Ca. 200.000 Dreiecke stehend. Geprüft: Syntax, unbekannte Namen (tsc), `stTier` in Node, eigener Vorschau-Renderer. `pruefen`, laufendes Spiel und Handy nicht. Der Schatten des Halses biegt nicht mit.

## Drei neue Einhörner: Mitternacht, Sternenglanz, Nordlicht (23.12., Steffi „kannst du alle hochladen“, hochgeladen)
- Mitternachts-Einhorn und Sternenglanz nach Steffis Zielblättern, Nordlicht eigener Entwurf. Ans Ende von `UNIV` (Spielstand merkt sich die Nummer), eigene Sättel, Stirnstern und Kinnbärtchen beim Sternenglanz, je zwei Faxen (`ehTrick`).
- Häufigkeit: Mitternacht und Nordlicht je Gewicht 8 (`rollUV` teilt durch die Summe, die alten werden etwas seltener). Sternenglanz nur als magisches Ei, eigener Wurf `EINH_MAGIE_P` 2 % je Spieltag in Asien, Zauberwald oder Kosmos.
- Glanz in `ehMatGlanz`: Sternenglanz Perlschimmer Silber/Champagner plus Glitzerstaub; Nordlicht langsam wandernde Polarlichtfarben im Haar; Mitternacht funkelnde Sterne.
- Verworfen (Steffi): Aurora auf dem Körper, Regenbogentöne beim Sternenglanz, wehende Polarlicht-Schleier („zu krass“, Sorge ums Ruckeln), auch die zarte Schleier-Variante. Nordlicht-Körper dämmerblau statt weiß.
- Geprüft: Syntax, Starttest mit Platzhaltern, 800 Spieltage `resetEggs` und Schlüpfen der drei, alle Posen ohne NaN, die alten sechs Netze unverändert, eigener Vorschau-Renderer. `pruefen`, laufendes Spiel, Reiten und Handy nicht.

## Sitzen mit geraden Beinen, kleine Ohren, Entdeckerin nach Zielblatt (23.12., Nisi „I love it“, hochgeladen)
- Sitzen auf Bänken, Schaukeln usw. (`sitzBeine`): Beine gerade. Nisi: geknickt wirken sie viel zu groß, dafür ist die Figur zu klein.
- Ohren: `rundOhrGeo`/`rundOhren` für alle Figuren mit runden Ohren, vorher nur zwei Kreise („furchtbar“).
- Entdeckerin (`natur`): Latz oben breiter und aus einem Netz mit der Hose (`natKante`, `NAT_BEIN`, `chNatBein`), flache Gesäßtaschen, Gürtel enger, Riegel liegt am Ärmel (`naturAermel`).
- Frisur `abenteuer`, 5 Runden nach dem Zielblatt mit 5 Ansichten: feine Kopfzöpfe; Pony aus dem Mittelscheitel, quillt mit Schwung unter dem Flechtkranz hervor (`abStirn` mit `schwung`, `abBausch`, `AB_LINIE`); über dem Ohr fließt es nach hinten (`abZurueck`); lange Strähne beginnt unter dem Kranz (`abPony`); Rücken flach am Kopf (`vor` in `abLocken`); die Locken tauchen oben unter den Kranz ein, sonst stehen runde Enden frei.
- Nisi zu den hängenden Zöpfen: „schön wie sie sind“, nicht dünner machen.
- Kränze (Blumen, Wald, Erdbeer, Beeren, Mondkrone) dürfen bei dieser Frisur bis 1,42 statt 1,27 Kopfradien nach außen, sonst versinken sie im Pony.
- Hat geholfen: Zielblatt per SIFT (OpenCV) deckungsgleich auf den Render legen und halb und halb ansehen, da sieht man jede Kerbe im Umriss.
- `tools/ek.py`: lädt mit `wait_until='commit'` und langer Geduld (ohne Grafikkarte über 30 s).
- Geprüft: `pruefen` ohne Fehler, Kappe und Blumenkranz mit der Frisur gerendert. Handy nicht.

## Kosmos leuchtet nachts (23.12., Nisi: „Wunderschön“)
- Sterne und Monde haben eigenes Material `koSternMat` (Funkeln im Shader, wird nicht gebündelt); `koLicht` merkt sie für den Schein.
- `koNachtBau` baut beim ersten Nachtwerden zwei Netze: Schein mit Strahlen samt Glitzerstaub (Punkte) und Lichtflecken am Boden. Tags unsichtbar.
- Kristallkronen, Stämme und Sternkissen leuchten nachts mit (`koGemMat` hat dafür zwei Werte). Die Mondschaukel hat keinen Schein (bewegt sich).
- Testrechner nachts: 505 → 518 Zeichenaufträge. Am Handy ungetestet.

## Kosmos-Nachtlicht sparsamer (23.12., Nisi: „es ruckelt wieder mehr“)
- Schein in den Kronen nur bei jedem zweiten Stern, Glitzerstaub 170 → 80, Punktgröße höchstens 110, Lichtflecken nur unter Bodensternen.
- Schein und Flecken nur, wenn die Spielerin in der Nähe ist (< 60 um `KO`); die Nacht-Rechnung in den Shadern wird tags übersprungen.
- Ursache nicht bewiesen (am Testrechner im Messrauschen). Ruckelt es auch tags oder weit weg, woanders suchen.

## Körper, Gesicht und Ohren nach Nisis Entwurf (23.12., Nisi: „sehr zufrieden“)
- Körper weniger kastig (Rumpfprofil `CHP`, `CH_VORN`, `CH_HINTEN`), Ohren anliegend und über dem Haar sichtbar. Vorlagen waren Geminis Blätter; wo sie dem Entwurf widersprechen, gilt der Entwurf.
- Kopf neu aus dem Umriss der Vorlage (`KUM`, `KTOP` 0,70, `KBOT` -0,877), Stupsnase mit Schwung im Profil. Augen aus der Vorlage nachgezeichnet, keine Mulden mehr (die wirkten hohl).
- Verworfen: Kopfgruppe strecken (zu lang), breiter Unterkiefer, hohe Stirn.
- Entdeckerin: Haaransatz tiefer (`AB_LINIE`), Wellen rahmen die Stirn bis zu den Brauen (`abStirn`), weicher Schatten auf der Haut (`abHautSchatten`, folgt den Locken von selbst).
- Mund: -0,63 → -0,56 (zu hoch) → **-0,62** (Nisis Wahl aus drei Höhen). Nase von vorn probeweise weg, dann doch wieder da.
- Geprüft: `pruefen` ohne Fehler, Gesichter, Hüte, Frisuren, Kleidung und Spielansicht gerendert. Handy nicht.

## Kürzeres Kinn (23.12., Nisi: „B sieht gut aus“)
- Nisi fand das Gesicht noch zu lang. Gemessen an ihrem Entwurf lag die Länge unter den Augen (Augen → Mund → Kinn).
- `KBOT` -0.877 → -0.765 (Kinn so hoch wie im Entwurf). Alles unter y -0.3 wird mit `kinnY`/`kinnZu` zusammengeschoben (Umriss, Profile, Schatten, Mund, Nase, Bäckchen). Augen und Stirn unverändert.
- `KOPFY` sinkt um das Gleiche (mal 0.98), damit der Hals nicht länger wird. Die Haare behalten ihre Länge (fester Faktor 0.877 in `kopfZieh`).
- Zur Wahl standen -0.80 (A) und -0.765 (B). Tierköpfe (`rund`) behalten die alten Höhen.
- Geprüft mit den fertigen Outfits und allen Gesichtsausdrücken. Handy ungetestet.

## Latz, Hosenbund, Ohren, Zopfenden (24.12., Nisi: „lad hoch“)
- **Latz (Entdeckerin):** Gemeint war die Seitenkante, nicht der Bauch (erst missverstanden). Sie machte unten einen Bogen nach vorne, dahinter schaute Shirt vor. Jetzt von der Seite eine Gerade: `natZ(y)=0.09+(y-NAT_BUND)*0.317`, `natKante` rechnet mit der Tiefe z statt mit x.
- **Hose:** `NAT_BUND` 1.68, Gürtel `yg` 1.52 → 1.66 (der Po ist bei ca. 1.5 am weitesten). Tasche 1.74 bis 1.975, Eichel und Blatt kleiner, Träger, Nähte und Gesäßtaschen höher.
- **Ohren (nur die runden):** `ROHR` z -0.08 → 0.02, y -0.33 → -0.245 (`HOHR` entsprechend); `rohrX` nimmt `ROHR.y`. Erst nur vor, dann „weiter hoch“. In Pixie und Stachel rücken Strähnen bei runden Ohren nach vorne (bei Stachel streift noch eine Spitze das Ohr). Feenohren unverändert.
- **Zopfenden:** die hinteren Zöpfe haben jetzt ein spitzes Ende unter dem Gummi, die Blätter stehen schräg nach außen.
- Geprüft: `pruefen`, Seite/schräg/hinten, Sitzen, Laufen, alle Frisuren mit runden Ohren, im Spiel. Handy nicht.

## Ellenbogen, Arme, Feenflügel (24.12., Nisi)
- Anlass: bei Hosen verschwanden die Arme in der Hose, bei Kleidern die unteren Flügel im Rock. Verworfen: untere Flügel weit nach hinten biegen (gefiel nicht), Arme einfach abspreizen („stehen zu weit ab“).
- **Ellenbogen** `chEllbogenGelenk` (Drehpunkt y -0.36, Hand wird starr mitversetzt). Ruhehaltung je Outfit `ARMRUHE` [Oberarm anhängen, Unterarm nach außen]; Gehen, Rennen, Winken, Springen in `lebendig`. `armDreh`/`armZiel` setzen `Pl.ebAus`: Füttern, Schmusen, Trommeln wie bisher. Sitzen/Reiten unverändert.
- Gemessen (Handpunkte im Körper, Stehen): Entdeckerin 16 → 2 %, Tutu 24 → 0 %.
- **Feenflügel** (die fünf Design-Paare): Rücklage 27,5° → 17° (`m` 0.52 → 0.3), außer bei `FL_HAAR` (Haar liegt auf dem Rücken): dort wie vorher. Rosa-blaue `feen`, Feder- und Fledermausflügel unverändert.
- Geprüft: `pruefen` ohne Fehler; Stehen, Gehen, Rennen, Winken, Springen gerendert. Reiten und Handy nicht angeschaut.

## Gesicht höher (24.12., Nisi: „Definitiv B, lad hoch“)
- Augen, Nase, Mund, Bäckchen, Augenpartie, Brille und runde Ohren um `GHUB`=0.075 nach oben; Brauen nur 0.6 davon (bleiben unter dem Pony sichtbar, Abstand zum Auge wie im Entwurf).
- Kopfumriss und Kinn unverändert. Abgelehnt: A (Kinn mit hoch, `KBOT` -0.69), sah fast aus wie vorher.
- Die Gesichtsprofile in `kopfP` rechnen mit eigener Höhe `yg` (Kinnstauchung 0.806 fest), Bäckchen/Nasenschatten/Mund als feste Zahlen + `GHUB`.
- Geprüft: `pruefen`, vorn/Seite, alle Frisuren und Hüte (Augen frei), Gesichtsausdrücke. Handy nicht.

## Wald-Einhorn: Zügel und Haselnussaugen (24.12., Nisi)
- Zaumzeug wie bei den anderen (Nasenriemen, Goldbiesen, Ringe), an jedem Ring zwei Blättchen mit Goldknopf. Ersetzt „ohne Zaumzeug“ vom 23.12.
- Augen Haselnuss statt Lila (`iris` in `ALT.wald`), Lider dunkelbraun (`DUNKEL`, nur Wald). Zur Wahl standen auch Moosgrün, Honiggold, Waldsee.
- Geprüft: `pruefen` ohne Fehler; Kopf aus mehreren Winkeln, Reiten mit Zügeln von beiden Seiten und im Trab. Handy nicht.
- Beim Spielstart mit Einhorn-Bau kommt eine `computeBoundingSphere … NaN`-Warnung, auch schon ohne diese Änderung; Ursache nicht gesucht.

## Mess-Anzeige `?fps` (24.12.)
- Nur mit `?fps` am Link, oben rechts (`MESS` vor `loop`): FPS, längstes Bild (5 s), Draw Calls und Dreiecke inkl. Schatten, Rechenzeit (JS), Schärfe (`PR`), Schatten an/aus.
- Geprüft: `pruefen` ohne Fehler, Bild in Handygröße. Am Handy noch nicht.

## Unsichtbar abgespeckt (24.12.)
- `schmal` in `kacheln`: color/normal der großen Welt-Netze als Uint16/Int16. 3D-Daten im Test 581 → 509 MB.
- Berg: `bgZelle` merkt die Nachbarzellen, `saeuleFern`/`gratFern` überspringen ferne Felsen. `ZB.berg` 5,0 → 4,0 s, Laden gesamt 25 → 24 s (ohne Grafikkarte).
- Geprüft: Form-Prüfsumme und Dreiecke identisch, 5 Ansichten Pixelvergleich, `pruefen` ohne Fehler. Handy nicht.

## Mess-Anzeige wieder raus (24.12.)
- Auf Nisis Wunsch entfernt. Zum Zurückholen: Code aus Commit c15fbd4.

## Taschen und Haar-Schatten (24.12.)
- Entdeckerin: Gesäßtaschen `x0` 0.2 → 0.232, `y0` 1.46 → 1.42.
- `haarTiefe` in `haarBau`: Schatten fest in den Haarfarben, keine zusätzlichen Dreiecke. Abenteuerzöpfe (Standardwerte) und Lockenfee (0.68, 0.24, 0.35).
- Geprüft: `pruefen` ohne Fehler, Vorher/Nachher-Bilder von Nisi abgenommen. Handy nicht.

## Tiefseetiere mit eigenen Momenten (26.12., Steffi)
Wie beim Bergsee in `seeKunst`: Anglerfisch leuchtet, Qualle pumpt und glüht, Seepferdchen zu zweit oder am Halm, Krakenbaby winkt und macht Tinte, Leviathan springt, Clownfisch flitzt, Delfin tanzt, Nixenkätzchen platscht, Seestern winkt, Kugelfisch plustert, Rochen springt. Leuchten als weiche Sprites (`seeGlow`), nie als Kugel.
