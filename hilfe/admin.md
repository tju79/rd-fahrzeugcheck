# Hilfe für die Konfiguration

Diese Seite erklärt die Begriffe und typische Abläufe in der Konfiguration. Die Texte liegen als Datei `hilfe/admin.md` im Projekt und werden mit der App aktualisiert. Kurzhilfen gibt es außerdem an den Feldern unter dem Zeichen ⓘ.

## Das Grundprinzip

- **Fahrzeugtyp**: KTW, N-KTW, RTW, NEF. Der Mitarbeiter startet den Check über Rufname und Kennzeichen, daraus ergibt sich der Typ.
- **Baureihe**: Ein Ausbau eines Fahrzeugs mit eigener Soll-Liste (z. B. „Ford Transit XL“, „Mercedes RTW“). Eine Baureihe gilt für einen oder mehrere Fahrzeugtypen. Jede hat eine Farbe, die überall wiederkehrt.
- **Behältnis**: Ein Ort im Fahrzeug (Schrank, Fach, Tasche, Rucksack …), verschachtelbar. Behältnisse gehören immer zu genau einer Baureihe.
- **Artikel**: Ein Material oder Gerät. Es gibt ihn nur einmal. Name, Kategorie, Bestellnummer und Größen gelten für alle Orte.
- **Ort (Position)**: Die Verbindung „Artikel liegt in Behältnis X der Baureihe Y“ mit Soll, Gilt für, Prüfart und Verfall. Ein Artikel kann mehrere Orte haben.
- **Fahrzeugprüfung**: Prüfpunkte am Fahrzeug selbst (Öl, Beleuchtung, Reifen). Sie werden einmal für alle Baureihen gepflegt („gemeinsam“). Mit „Gilt für“ schränkst du auf Fahrzeugtypen ein.

## Häufige Fragen

### Was bewirkt „Art“ bei einem Behältnis?
Nichts Funktionales. „Art“ (Schrank, Fach, Tasche …) ist nur eine Beschriftung und erscheint im Check und im Prüfprotokoll. Was ein Behältnis herausnehmbar macht, ist **„Mobil“**.

### Was bedeutet „Mobil“?
„Mobil: ja“ heißt Tasche, Rucksack oder Mappe, die man aus dem Fahrzeug nimmt. Nur dann wird der „Standort im Fahrzeug“ angezeigt.

### Wie lege ich ein Gerät mit Zubehör an (z. B. Funkgerät)?
Lege ein Behältnis mit dem Namen des Geräts an und darin das Zubehör als Artikel. Das Gerät selbst ist ein Artikel mit „Medizingerät: ja“ (erscheint dann unter „Geräte“).

### Wie gilt etwas nur für RTW und NEF?
Bei „Gilt für“ die gewünschten Fahrzeugtypen anklicken. Mehrere gleichzeitig sind möglich, mindestens einer muss bleiben. Alle Typen angeklickt bedeutet „alle“. Das gilt für Prüfpunkte, Artikel in Behältnissen und ganze Behältnisse.

### Warum sehe ich „Gilt für“ auch bei einer Baureihe mit nur einem Typ?
Damit die Maske in jeder Baureihe gleich aussieht. Das Feld ist dort nur eine Anzeige.

### Was ist der Unterschied zwischen den Prüfarten?
- **Menge**: Ist-Menge gegen das Soll zählen. Ein Mangel landet in der Auffüll- und Bestellliste.
- **Vorhanden**: Nur prüfen, ob es da ist. Ein Mangel landet in der Auffüll- und Bestellliste.
- **Funktion**: Funktioniert es? Ein Mangel ist ein **Fehler** (Fehlerübersicht), es wird nichts nachbestellt.
- **Messwert**: Wie Funktion, zusätzlich wird ein Wert eingetragen (z. B. Druck in bar).
- **Gerätecheck**: Für Geräte, wie Funktion: Ein Mangel ist ein Fehler.

### Was steht im Check unter dem Namen eines Punkts?
Nur der **Hinweis**, falls du einen eingetragen hast (Feld „Hinweis“ beim Prüfpunkt oder beim Ort eines Artikels), dazu ein erfasstes Verfallsdatum oder eine Bemerkung. Ohne Hinweis gibt es keine Zeile. Die Prüfart wird dem Prüfer nicht angezeigt, er sieht an den Knöpfen und Feldern, was zu tun ist.

### Was bewirkt „Verfall“?
Bei Artikeln mit Verfall muss im Check das kürzeste Verfallsdatum eingetragen werden. Läuft es innerhalb des eingestellten Vorlaufs ab, wird der Artikel als „abgelaufen“ erfasst. Die Vorlaufzeit stellst du unter „Einstellungen“ ein. In der Fahrzeugprüfung ist die Spalte ausgeblendet und erscheint bei Bedarf (z. B. Verbandkasten, Feuerlöscher, Plaketten).

### Wofür sind „Größen / Varianten“?
Kommagetrennt eintragen (z. B. `Gr. 3, Gr. 4, Gr. 5`). Im Check steht ein Eintrag. Bei einem Mangel wird die betroffene Größe abgefragt (mehrere möglich). Das Soll gilt **je Größe**: Fehlen zwei Größen bei „je 1“, ist der Bedarf 2.

### Warum sehe ich den Artikel nicht im Baum unter „Artikel“?
Die Ansicht „Nach Ort“ zeigt eine einzelne Baureihe (Auswahl im Band oben). Fehlt der Artikel dort, steht er am Ende unter „Nicht in dieser Baureihe“, von dort nimmst du ihn mit „+ aufnehmen“ auf. Unter „Alle Baureihen“ werden gleichnamige Orte zusammengefasst, das ist ungenau.

### Was bedeutet „noch kein Ort“ bei einem Artikel?
Der Artikel existiert, liegt aber in keinem Behältnis und erscheint daher in keinem Check. Weise ihm rechts einen Ort zu oder entferne ihn mit „Überall entfernen“.

### Wie ändere ich die Reihenfolge der Baureihen?
Unter „Baureihen & Soll-Listen“ am Griff ⠿ ziehen. Sie gilt überall (Geräte, Kennzeichen-Zuordnung, Auswahllisten). Ohne eigene Reihenfolge wird nach Fahrzeugtyp und Name sortiert.

### Wie ändere ich die Farbe einer Baureihe?
Unter „Baureihen & Soll-Listen“ bei der Baureihe „Name, Farbe, …“ aufklappen und einen Farbpunkt wählen. Die Farbe erscheint im Kontextband, bei den Orten, in „Geräte“ und als Streifen im Check.

### Ich habe Name oder Kategorie eines Artikels geändert. Was passiert?
Die Änderung gilt für alle Orte des Artikels in allen Baureihen. Gibt es mehrere Orte, fragt die App vorher nach.

### Wie lege ich eine neue Baureihe an?
Unter „Baureihen & Soll-Listen“ „+ Neue Baureihe anlegen“ aufklappen, Namen und Fahrzeugtypen wählen und als Ausgangspunkt eine vorhandene Baureihe kopieren oder mit leerer Liste starten. Danach unter „Fahrzeuge“ die Kennzeichen zuordnen und unter „Artikel“ über „Nicht in dieser Baureihe“ fehlende Artikel aufnehmen.

### Wie bereinige ich doppelte Prüfpunkte in der Fahrzeugprüfung?
In „Fahrzeugprüfung“ auf „Doppelte entfernen“. Was die gemeinsame Liste schon abdeckt, wird aus den Baureihen entfernt. Was bleibt, wird dir angezeigt.
