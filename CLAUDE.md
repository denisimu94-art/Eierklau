# Eierklau 3D

Browser-Spiel (three.js r160), komplett in `index.html`. Zwei Freundinnen bauen daran, jede mit ihrem eigenen Claude.
In diesem Repo ist Claude für die **Tiere** zuständig. Sprache: Deutsch, locker, kurz, ehrlich. Pro-Limit: sparsam arbeiten.

## Stand 14.12.2026
- Alle 9 Wächter sind neu (`GUARD`, Funktionen `...Waechter()`) und abgenommen. Nicht ohne Wunsch anfassen.
- Schon überarbeitete Tiere: Drachen, Greif, Waschbär, Eichhörnchen, Rehkitz, Kelpie, Pferde-Mähnen, Pegasus-Flügel, buschige Schwänze.
- Offen: die übrigen Tiere. Am meisten bringt es, die gemeinsamen Grundbauten zu verbessern statt einzelne Tiere:
  in `makePet` die Zweige `ty==='mam'` (19 Tiere), `'sit'` (13), `'bird'` (13), `'blob'` (10). Feedback gesammelt abholen.

## Stil (Wünsche aus dem bisherigen Feedback)
- Cute bleibt. Details ins Gesicht, Hände und Füße simpel.
- Keine "Bubbles" (Kugelketten, Scheibenstapel), nichts Schwebendes, keine sichtbaren Bein-Oberkanten, keine komischen Knicke.
- Zähne nie über der Mundlinie, kein Fell im offenen Maul, keine "Schwimmhäute" in den Mundwinkeln.
- Heller Bauch trifft die Mundlinie. Mund darf Augen oder Tentakel nicht berühren. Gliedmaßen anatomisch sinnvoll ansetzen.
- Ein bisschen frech ist gut, griesgrämig nicht.

## Arbeitsweise
- `index.html` nie ganz lesen (rund 376.000 Zeichen): mit grep suchen, gezielt Ausschnitte lesen.
- Vor dem Zeigen selbst rendern (`tools/ek.py`), Gesichter auch in Nahansicht prüfen.
- Formen-Helfer: `wKit(g,k)` (Ellipsoide, Flächen, Röhren, Büschel), Beispiele in den Wächter-Funktionen.
- Nach Änderungen `python3 tools/ek.py pruefen`. Committen und pushen erst nach ihrem OK.
- Die Freundin baut ebenfalls am Spiel. Schickt sie eine neuere Fassung, zusammenführen und nichts davon überschreiben.

## Später
- Handy-Leistung testen (der Yeti hat jetzt rund 77.000 Dreiecke).
- GitHub Pages. Der Spielstand (`localStorage` `eierklau3d_v1`) zieht nicht auf eine neue Adresse um: Export/Import einbauen.
