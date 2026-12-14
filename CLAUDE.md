# Eierklau 3D

Browser-Spiel (three.js r160), komplett in `index.html`. Zwei Freundinnen bauen daran, jede mit ihrem eigenen Claude.
In diesem Repo ist Claude für die **Tiere** zuständig. Sprache: Deutsch, locker, kurz, ehrlich. Pro-Limit: sparsam arbeiten.

## Stand 14.12.2026, morgens (Übergabe)
- **Alle 86 Tiere sind neu gebaut** und gepusht.
- Offene Frage an sie: Die Robbe schwebt beim Laufen wie die Fische (`userData.glide`). Soll sie lieber am Boden rutschen?
- Die neuen Tiere sind abgenommen (16-35k Dreiecke, beim Handy-Test mit prüfen).
- Alle 9 Wächter sind abgenommen. Nicht ohne Wunsch anfassen.
- Das Spiel ist bewusst Single Player: `BOTDEF` ist leer, es gibt keine Computer-Nachbarn.
- Ihr Gehege: Haus und Schild "Dein Gehege" sind raus (`ohneHaus` in `Base`), der Zaun läuft hinten durch. Kein "Du" mehr über der Figur.
- Außerdem neu: Schlafpose (`einkuscheln`, `SCHLAF`), Welt ist fest (`festBei`; mit `WEICH` gebaut = durchlaufbar), Wegfindung der Tiere, Trampolin begehbar.
- Schlafen bei neuen Tieren: Augen (`eyeM` auf `PG.s`) schließen automatisch; Beine bei `SCHLAF` in `SCHLAF.beine` eintragen statt bauen.
- Rückmeldung steht noch aus: Handy-Test (Ruckeln? Dinos haben je 30-40k Dreiecke), bleibt jemand hängen, kommt das Einhorn über den Fluss?
- Noch nicht entschieden: Augen sehen von der Seite dick aus (sie bespricht das mit Steffi). Nixe Variante B ist vorläufig.

## Wunschliste (14.12.)
- Neu machen: Spielfigur, Fluss (durchlaufbar ist er schon), Palmen, Feen, Sattel.
- Wächter sollen schneller zurücklaufen (Wunsch betrifft nur das Zurücklaufen, nicht ihr Aussehen).

## Stil (Wünsche aus dem bisherigen Feedback)
- Cute bleibt. Details ins Gesicht, Hände und Füße simpel.
- Keine "Bubbles" (Kugelketten, Scheibenstapel), nichts Schwebendes, keine sichtbaren Bein-Oberkanten, keine komischen Knicke.
- Zähne nie über der Mundlinie, kein Fell im offenen Maul, keine "Schwimmhäute" in den Mundwinkeln.
- Heller Bauch trifft die Mundlinie. Mund darf Augen oder Tentakel nicht berühren. Gliedmaßen anatomisch sinnvoll ansetzen.
- Ein bisschen frech ist gut, griesgrämig nicht.

## Arbeitsweise
- `index.html` nie ganz lesen (rund 487.000 Zeichen): mit grep suchen, gezielt Ausschnitte lesen.
- Vor dem Zeigen selbst rendern (`tools/ek.py`), Gesichter auch in Nahansicht prüfen.
- Formen-Helfer: `wKit(g,k)` (Ellipsoide, Flächen, Röhren, Büschel), Beispiele in den Wächter-Funktionen.
- In `makePet`: `schale` (Fläche mit Farbfeldern), `netz` + `smin`/`ell`/`kegel` (Teile verschmelzen zu einer Form, siehe Robbe und Seestern).
- Nach Änderungen `python3 tools/ek.py pruefen`. Committen und pushen erst nach ihrem OK.
- Die Freundin baut ebenfalls am Spiel. Schickt sie eine neuere Fassung, zusammenführen und nichts davon überschreiben.

## Später
- Spielstand sichern/laden ist drin (`bSave`, unten im Index-Menü). Die Freundin braucht für ihren alten Stand (`localStorage` `eierklau3d_v1`) noch einen Export in ihrer alten Version.
- Handy-Leistung prüfen. Vierbeiner vielleicht noch detaillierter (ihr Wunsch, nicht dringend).
- Live: https://denisimu94-art.github.io/Eierklau/
