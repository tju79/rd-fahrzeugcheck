# Changelog

Neueste Version zuerst. Die oberste Version ist die angezeigte App-Version.

## 0.32.1 – 2027-01-01
- Check: Die graue Zeile unter dem Namen zeigt nicht mehr die Prüfart („Funktion“, „Menge“ …), sondern nur noch einen optionalen **Hinweis**. Ohne Hinweis entfällt die Zeile. Interne Datenpflege-Notizen werden nicht mehr angezeigt
- Konfiguration: Neues Feld „Hinweis“ bei den Prüfpunkten der Fahrzeugprüfung und bei den Orten eines Artikels (gilt je Ort). Bestehende Hinweise bleiben erhalten
- Papier-Prüfbogen (PDF): der Zusatz „Funktion prüfen“/„Gerätecheck“ entfällt, es erscheint nur der Hinweis

## 0.32.0 – 2027-01-01
- Neue Hilfeseite unter „Hilfe“ im Benutzermenü (Adresse /hilfe): Grundprinzip (Baureihe, Behältnis, Artikel, Ort, Fahrzeugprüfung) und aufklappbare FAQ für die Konfiguration. Die Texte liegen als Markdown-Datei `hilfe/admin.md` im Projekt und werden mit der App ausgeliefert
- Kurzhilfe ⓘ in der Konfiguration neben Art, Mobil, Standort, Gilt für, Größen, Medizingerät und Prüfart; Klick zeigt zwei Sätze, Esc oder Klick daneben schließt

## 0.31.0 – 2027-01-01
- Artikel → „Nach Ort“ zeigt standardmäßig den Baum **einer einzelnen Baureihe**: genau deren Behältnisse in der Reihenfolge der Behältnis-Ansicht, Zähler stimmen je Baureihe. Oben steht ein Kontextband mit Farbe und Auswahl der Baureihe. „Alle Baureihen“ bleibt wählbar (Orte mit gleichem Namen werden dann nur nach Namen zusammengefasst, mit Warnhinweis)
- Neue Gruppe „Nicht in dieser Baureihe“ am Ende des Baums: Artikel, die es in der gewählten Baureihe noch nicht gibt, mit Knopf „+ aufnehmen“ (Behältnis, Soll, Gilt für) – praktisch für den Aufbau neuer Baureihen
- In den Artikel-Details ist die Baureihe, die links im Baum gezeigt wird, mit „im Baum links“ markiert

## 0.30.2 – 2027-01-01
- Fahrzeugprüfung: Beim Umbenennen oder Löschen eines Prüfpunkts bleibt kein Artikel ohne Ort mehr unter „Artikel“ zurück. Bereits vorhandene Reste (Eintrag „noch kein Ort“) lassen sich dort mit „Überall entfernen“ löschen

## 0.30.1 – 2027-01-01
- Behältnis-Auswahllisten (Artikel → Orte im Fahrzeug, Gerät platzieren) stehen jetzt in der Reihenfolge der Behältnis-Ansicht: Oberebene nach Sortierung, darunter ihre Unterfächer, statt durcheinander

## 0.30.0 – 2027-01-01
- „Gilt für“ ist jetzt eine Mehrfachauswahl: je Fahrzeugtyp ein Schalter (KTW, N-KTW, RTW, NEF). Ein Prüfpunkt oder Artikel kann so z. B. nur für RTW und NEF gelten (Pressluft Öl), ohne je Baureihe einzeln gepflegt zu werden. Alle Schalter an = „alle“; mindestens ein Typ muss bleiben. Bestehende Einträge („alle“ oder ein Typ) bleiben unverändert gültig. Gilt auch für ganze Behältnisse und beim „Aufnehmen“ von Geräten
- Fahrzeugprüfung: Die Spalte „Verfall“ ist ausgeblendet und erscheint automatisch, sobald ein Prüfpunkt Verfall hat (z. B. Verbandkasten, Feuerlöscher, Plaketten), oder per Link „Verfall-Spalte einblenden“
- Jede Baureihe hat eine Farbe (automatisch vergeben, änderbar unter Konfiguration → Baureihen & Soll-Listen). Sie erscheint im neuen Kontextband, bei den Orten im Fahrzeug, in „Geräte“ und als schmaler Streifen im Check
- Kontextband oben in Behältnisse und Fahrzeugprüfung: zeigt dauerhaft „Du bearbeitest die Baureihe …“ mit Farbe, Fahrzeugtypen und dem Wechsel der Baureihe. Der Wechsel geschieht nur noch dort
- Behältnis-Maske immer gleich aufgebaut: „Gilt für“ steht auch bei Baureihen mit nur einem Fahrzeugtyp an derselben Stelle (mit Hinweis), statt zu verschwinden
- Artikel: die Felder, die für alle Orte gelten (Name, Kategorie, Größen …), stehen in einem eigenen Kasten; Name- und Kategorieänderungen fragen bei mehreren Orten nach. Der Kopf mit Artikelname bleibt beim Scrollen sichtbar, der gewählte Artikel in der Liste ist deutlicher markiert
- „Orte im Fahrzeug“ als Gruppen je Baureihe (farbiger Rand, kompakte Tabelle mit Behältnis, Soll, Gilt für, Prüfart, Verfall); Baureihen ohne den Artikel sind als „nicht vorhanden“ gekennzeichnet
- Geräte: Farbbänder je Baureihe und Filter „Nur Lücken zeigen“
- Baureihen & Soll-Listen kompakter: eine Zeile je Baureihe, Details (Name, Farbe, Typen, Version, Freigabe) aufklappbar, „Neue Baureihe“ eingeklappt. Reihenfolge per Maus am Griff ⠿; ohne eigene Reihenfolge wird nach Fahrzeugtyp (KTW, N-KTW, RTW, NEF) und Name sortiert. Sie gilt in Geräte, Kennzeichen-Zuordnung und Auswahllisten
- Check-Kopf: „Rufname · Kennzeichen“ groß, darunter Typ, Wache, Datum und die Baureihe als Chip mit Farbe; Farbstreifen am Rand

## 0.29.0 – 2027-01-01
- Benutzermenü oben rechts: Statt „Passwort ändern · Abmelden“ steht dort ein Eintrag mit Bild (oder Initialen) und Name. Ein Klick öffnet ein Menü mit Name, Rolle, „Passwort ändern“ (nur bei Konten mit Passwort) und „Abmelden“; schließt mit Klick daneben oder Esc
- Office-365-Anmeldung übernimmt das Profilfoto (Microsoft Graph, Berechtigung „User.Read“, die in der App-Registrierung meist schon vorhanden ist). Ohne Foto erscheinen Initialen in einer vom Namen abhängigen Farbe

## 0.28.0 – 2026-12-26
- Größen/Varianten am Artikel (Konfiguration → Artikel, Feld „Größen / Varianten“, kommagetrennt, z. B. „Gr. 3, Gr. 4, Gr. 5“): Der Check zeigt nur einen Eintrag mit allen Größen. Bei „OK“ wird nichts weiter gefragt, bei einem Mangel (Fehlt, Zu wenig, Abgelaufen, Defekt) muss die betroffene Größe angetippt werden (mehrere möglich). Das Soll gilt je Größe: fehlen zwei Größen bei „je 1“, ist der Bedarf 2
- Die Größe steht im Namen in der Auffüllliste, Resteliste, Bestellung, Fehlerübersicht und im Prüfprotokoll (z. B. „Larynxtubus (Gr. 4)“). In der Sammelbestellung stehen gleiche Größenkombinationen zusammen. Artikel ohne Größen verhalten sich wie bisher
- Enthält die Änderungen aus 0.27.0 (Artikelbaum)

## 0.27.0 – 2026-12-26
- Artikel als Baum: Die Artikelliste hat die Ansichten „Nach Ort“ (Station → Fach → Artikel, wie im Monatscheck; ein Artikel steht unter jedem seiner Orte), „Nach Kategorie“ und die bisherige „Liste“. Gruppen lassen sich auf- und zuklappen („alle auf“ / „alle zu“); bei Suche und Filtern sind alle Treffer aufgeklappt. In den Baumansichten entfällt die Markierung „Alle Fahrzeuge“, nur Abweichungen werden gezeigt

## 0.26.3 – 2026-12-10
- Fahrzeugprüfung: Prüfpunkte lassen sich jetzt direkt in der Liste löschen (Knopf ✕ mit Rückfrage). Bereits erfasste Checks bleiben erhalten

## 0.26.2 – 2026-12-10
- „Doppelte entfernen“ vergleicht jetzt ohne Beachtung von Groß-/Kleinschreibung und überzähligen Leerzeichen und zeigt danach an, welche Prüfpunkte der Baureihen stehen geblieben sind und warum (nicht in der gemeinsamen Liste bzw. dort nur für anderen Typ)

## 0.26.1 – 2026-12-10
- Prüfpunkte der Fahrzeugprüfung werden automatisch auf die Prüfart „Funktion“ ohne Soll-Wert umgestellt (vorher „Menge“ mit „0×“ im Check). Betrifft nur bestehende Punkte ohne Verfall; alte Checks bleiben unverändert

## 0.26.0 – 2026-12-10
- Gemeinsame Fahrzeugprüfung: Prüfpunkte, die für alle Fahrzeuge gleich sind (Blinker, Warnlicht, Blaulicht …), werden nur noch einmal unter „Fahrzeugprüfung“ → „Für alle Baureihen (gemeinsam)“ gepflegt; „Gilt für“ schränkt bei Bedarf auf einen Fahrzeugtyp ein. Die Baureihen enthalten nur noch Besonderheiten. Im Check erscheint beides zusammen
- Neue Prüfpunkte haben automatisch die Prüfart „Funktion“ und brauchen keinen Soll-Wert. Prüfpunkte lassen sich direkt in der Liste umbenennen
- Prüfpunkte der Fahrzeugprüfung erscheinen nicht mehr in der Artikelliste
- Bestehende Daten: „In gemeinsame Liste übernehmen“ (je Baureihe) kopiert die Fahrzeugprüfung einer Baureihe in die gemeinsame Liste, „Doppelte entfernen“ löscht danach aus den Baureihen alles, was dort schon steht. Bereits erfasste Checks bleiben unverändert

## 0.25.0 – 2026-12-10
- Verfallsdatum ist Pflicht, wenn die Position den Haken „Verfall“ hat: „OK“ speichert erst mit eingetragenem Datum (leeres Feld rot markiert, Hinweis und Fokus ins Feld; zusätzlich Prüfung auf dem Server). Bei Mangel (Fehlt, Zu wenig, Defekt, Abgelaufen) bleibt das Datum freiwillig. Liegt das Datum innerhalb der Verfallsgrenze, wird die Position wie bisher als „abgelaufen“ erfasst und kommt auf die Nachfüll- und Bestellliste
- Prüfart „Datum“ und Haken „Optional“ entfallen (ohne eigene Funktion bzw. ohne Einsatz). Bestehende Positionen mit Prüfart „Datum“ werden automatisch auf „Menge“ mit gesetztem Verfall umgestellt, als „Optional“ markierte Positionen sind künftig normale Pflichtpositionen; der Knopf „nicht vorhanden“ im Check entfällt. Alte Checks bleiben unverändert

## 0.24.0 – 2026-12-09
- Geräte-Übersicht je Fahrzeugtyp: Die Spalten zeigen die Typen jeder Baureihe (z. B. KTW und NKTW). Gilt ein Gerät für alle Typen einer Baureihe, steht es über deren ganze Breite; ist es nur für einen Typ vorgesehen, zeigt die Übersicht es nur dort, beim anderen Typ steht „+ platzieren“
- „Gilt für“ jetzt auch am Behältnis (Behältnisse, bei Baureihen mit mehreren Typen): setzt alle Positionen im Behältnis samt Unterfächern auf einmal auf alle Typen oder nur einen (z. B. Corpuls3 nur N-KTW); bei uneinheitlichen Positionen steht „gemischt“ und es kommt eine Rückfrage. Neue Positionen übernehmen die Einschränkung, wenn alle bisherigen Positionen im Behältnis gleich eingestellt sind
- „+ platzieren“ hat die Auswahl „Gilt für“ (alle Typen oder nur ein Typ) und schlägt den Typ der angeklickten Spalte vor

## 0.23.0 – 2026-12-09
- Seiten-Icon: rotes Symbol mit Klemmbrett und Haken als Favicon (SVG, mit PNG-Reserve) und als Icon für den Startbildschirm von Tablets (Apple-Touch-Icon); auch auf der Anmeldeseite, dazu Browserfarbe Rot auf Mobilgeräten

## 0.22.0 – 2026-12-09
- Medizingerät wird nur noch am Artikel eingestellt („Medizingerät: ja/nein“ bei Artikel und beim Anlegen, Filter „Medizingeräte“, Kennzeichnung „Gerät“ in der Liste). Die Markierung an Behältnissen und die Behältnis-Art „Gerät“ aus 0.21.0 entfallen; damit sind auch Geräte wie Druckminderer oder Blutdruckmessgerät möglich, die in einem Behältnis liegen
- Menüpunkt „Geräte“ (Kürzel G) zeigt die Geräte-Artikel je Baureihe mit ihrem Behältnis und der Prüfart. „+ platzieren“ nimmt ein Gerät in einer Baureihe auf (Behältnis und Soll wählbar, Prüfart und Verfall werden vom bestehenden Ort übernommen); liegt es woanders in einem Behältnis gleichen Namens, lässt sich dieses samt Inhalt kopieren. „+ Gerät anlegen“ legt einen neuen Geräte-Artikel an

## 0.21.0 – 2026-12-08
- Behältnis kopieren: Unter „Behältnisse“ gibt es „⧉ Kopieren …“. Das Behältnis wird samt Unterfächern und Positionen in eine wählbare Baureihe unter ein wählbares Behältnis (oder auf die oberste Ebene) kopiert, auch in dieselbe Baureihe (Name mit „(Kopie)“). Die Kopie ist unabhängig vom Original; „Gilt für“ wird auf „alle“ gesetzt, wenn die Ziel-Baureihe den Fahrzeugtyp nicht hat. Prüfbereiche der Fahrzeugprüfung lassen sich nicht kopieren
- Medizingeräte: Behältnisse lassen sich als „Medizingerät“ markieren. Neuer Menüpunkt „Geräte“ (Kürzel G) mit Übersicht Gerät × Baureihe (mit Fahrzeugtypen): Haken mit Positionszahl und Link zum Behältnis, fehlende Baureihen mit „+ kopieren“; „+ Gerät anlegen“ für neue Geräte. „Baureihe kopieren“ übernimmt die Markierung

## 0.20.0 – 2026-12-08
- Behältnisse per Maus in ein anderes Behältnis verschieben: Am Griff ⠿ ziehen. Am oberen oder unteren Rand einer Zeile wird davor bzw. danach einsortiert (auch in einem anderen Behältnis oder auf der obersten Ebene), in der Mitte einer Zeile wird das Behältnis dort hineingelegt. Ein Wechsel der Ebene wird erst nach Rückfrage „Ja, verschieben“ / „Abbrechen“ ausgeführt (Esc oder Klick daneben bricht ab); reines Sortieren braucht keine Bestätigung. Positionen und Unterfächer wandern mit; ein Verschieben in sich selbst oder ein eigenes Unterfach wird verhindert, die Fahrzeugprüfung bleibt getrennt

## 0.19.0 – 2026-12-08
- Behältnis löschen: Entfernte (inaktive) und ungenutzte Positionen blockieren das Löschen nicht mehr und werden mit dem Behältnis gelöscht. Gesperrt bleibt es nur, wenn erfasste Checks darauf verweisen (mit Anzahl in der Meldung); die Rückfrage nennt die Zahl der betroffenen Positionen
- Tastenkürzel in der Konfiguration (außerhalb von Eingabefeldern): F Fahrzeugprüfung, B Behältnisse, A Artikel, K Kategorien, E Einstellungen, U User (nur Admin); Menüpunkt „Benutzer“ heißt jetzt „User“; die Buchstaben stehen im Menü

## 0.18.0 – 2026-12-04
- Artikel werden nur noch unter „Artikel“ gepflegt: Die Behältnis-Seite zeigt die enthaltenen Artikel nur an (Soll, Gilt für, Verfall) und hat kein „Neu hinzufügen“ mehr; nur die Prüfpunkte der Fahrzeugprüfung bleiben dort bearbeitbar
- Artikel › Orte nach Baureihe gegliedert: Je Baureihe stehen die Orte des Artikels oder „nicht vorhanden“ mit Auswahl, um ihn dort aufzunehmen (auch für die RTW-Baureihe). Neu „In allen Baureihen anwenden“: legt den Artikel in den Baureihen ohne ihn in das Behältnis mit gleichem Namen und übernimmt Soll, Prüfart und Verfall

## 0.17.0 – 2026-12-04
- Artikel: Die Filter orientieren sich an der aktuellen Auswahl. Jeder Filter zeigt die Zahl der passenden Artikel, Filter ohne Treffer werden ausgeblendet (außer dem gerade gewählten). Die farbige Kennzeichnung der Kategorie richtet sich nach der zugeordneten Nachfüllliste statt nach einem festen Listennamen
- Sortieren per Maus: Am Griff ⠿ lassen sich Behältnisse (innerhalb derselben Ebene, samt Unterfächern), die Artikel eines Behältnisses sowie Fahrzeugtypen, Rettungswachen, Kategorien und Nachfülllisten per Drag & Drop verschieben. Die Pfeile ▲▼ bleiben erhalten. Die Reihenfolge der Artikel eines Behältnisses bestimmt auch die Reihenfolge im Check

## 0.16.0 – 2026-12-04
- Prüfprotokoll als PDF für jeden digitalen Check (Nachweis fürs Archiv): Kopfdaten mit Fahrzeug, Wache, Datum, Soll-Liste und Mitarbeitern, Ergebnisübersicht, je Bereich alle Positionen mit Ergebnis, Ist, Verfall und Bemerkung (Mängel rot, nicht erfasste gelb) samt Abzeichnung des Bereichs, Mängel mit Nachfüllung und Weitergabe, freie Fehlermeldungen. Aufrufbar im Check, auf der Nachfüllseite und im Archiv („PDF“)

## 0.15.2 – 2026-12-04
- Artikel: Das nicht genutzte Feld „Lieferant“ entfällt in der Oberfläche (beim Anlegen und Bearbeiten). Die Stelle für die Bestellung ergibt sich aus der Nachfüllliste. Die Datenbankspalte wird beim Start entfernt

## 0.15.1 – 2026-12-04
- Artikel: Bei „Weiterer Ort“ und in der Ortsauswahl erscheinen die Prüfbereiche der Fahrzeugprüfung (Fahrzeug, Motorraum, Elektrische Anlage …) nicht mehr als Lagerorte; nur noch Behältnisse

## 0.15.0 – 2026-12-04
- Neue Seite „Archiv“ (für alle Benutzer, in der Menüleiste): alle Checks mit Suche (Rufname, Kennzeichen, Mitarbeiter) und Filtern nach Datum von/bis, Check-Art, Status, Wache, Fahrzeugtyp und Aufbewahrung; 50 Checks pro Seite mit „Mehr anzeigen“, Drucken. Administratoren können dort Checks löschen
- Checks, die älter als 6 Monate sind (QM-Vorgabe), tragen das Symbol ⏳ im Archiv und in der Liste der letzten Checks. Es wird nichts automatisch gelöscht

## 0.14.0 – 2026-12-04
- E-Mail-Versand (SMTP): Administratoren hinterlegen unter Konfiguration › Einstellungen Server, Port, Verschlüsselung, Anmeldung und Absender und können eine Testmail senden. Je Nachfüllliste lassen sich Empfänger eintragen (Konfiguration › Nachfülllisten). Auf der Nachfüllseite sendet „Per E-Mail senden“ die Resteliste als PDF an diese Empfänger und markiert sie als weitergegeben. Das Passwort wird nicht angezeigt und nur Administratoren können die Mail-Einstellungen ändern

## 0.13.2 – 2026-12-04
- Administrator kann Checks endgültig löschen („löschen“ in der Liste der letzten Checks und „Check löschen“ im Check). Bestätigung durch Eingabe des Kennzeichens; gelöscht werden Ergebnisse, Auffüllungen, Bereichs-Übernahmen und die zum Check gemeldeten Fehler samt QM-Haken. Andere Rollen haben diese Funktion nicht

## 0.13.1 – 2026-12-04
- Konfigurationsmenü neu geordnet: Fahrzeuge (Typen, Baureihen & Soll-Listen, Regel-/Ersatzfahrzeuge), Soll-Liste (Fahrzeugprüfung, Behältnisse, Artikel), Nachfüllen & Bestellung (Kategorien, Nachfülllisten), Organisation (Rettungswachen), System

## 0.13.0 – 2026-12-04
- Nachfüllen schon im laufenden Check: In der Check-Seite steht „Nachfüllliste (n offen)“, und bei jedem Bereich mit Mängeln „Jetzt nachfüllen“. Die Nachfüllseite lässt sich nach Bereich filtern, sodass der Mitarbeiter nach einem fertigen Behältnis (z. B. Notfallrucksack) sofort auffüllen oder „nicht verfügbar“ melden kann
- Neuer Haken „Resteliste weitergegeben / bestellt“ je Nachfüllliste und Fahrzeug für alle Mitarbeiter (mit Name und Zeit, zurücknehmbar). Die Sammelseite „Bestellung“ der Leitung blendet weitergegebene Positionen aus. Ändert sich eine Position danach, ist sie wieder offen
- Export der Resteliste je Nachfüllliste und Fahrzeug: eigene Druckansicht und PDF (Fahrzeug, Wache, Check, Material, Menge, Bestellnummer, Feld „weitergegeben an“). E-Mail-Versand folgt später

## 0.12.0 – 2026-12-04
- Nachfülllisten sind pflegbar (Konfiguration › Nachfülllisten): eigener Name, „Entnahme aus“ und Titel der Bestellung je Liste, neue Listen anlegen, umbenennen, ordnen, löschen. Kategorien ordnest du einer beliebigen Liste zu. Nachfüllseite, Bestellseite und „Als Text kopieren“ nutzen diese Listen. Die bisherigen Listen „Allgemein“ und „Medikamente“ bleiben als Standard bestehen

## 0.11.5 – 2026-12-04
- Kategorien: Spaltenüberschriften (Kategorie, Nachfüllliste, Artikel, Ordnen / Löschen)

## 0.11.4 – 2026-12-04
- Vorbereitung Prüfbogen als PDF: PDF-Bibliothek (ReportLab) im Image installiert und ein Baustein zum Erzeugen des Bogens abgelegt. Noch nicht in der Oberfläche sichtbar; Layout und Einbindung folgen

## 0.11.3 – 2026-12-04
- Letzte Checks: neue Spalte „Mitarbeiter“ mit allen Beteiligten (Ersteller, Erfasser der Positionen, Bereichs-Übernahmen) und dem Namen, der den Check abgeschlossen hat
- Kategorien: nach „Alle Artikel entfernen“ zählten Reste aus alten Checks weiter als Artikel und verhinderten das Löschen. Sie werden jetzt nicht mehr mitgezählt, und eine Kategorie lässt sich löschen (die Reste wandern in die erste verbleibende Kategorie; mindestens eine Kategorie bleibt bestehen)

## 0.11.2 – 2026-12-04
- Quartalscheck: Beim Start wird zwischen Monatscheck und Quartalscheck gewählt. Der Quartalscheck hat einen eigenen, längeren Verfallsvorlauf (Standard 3 Monate, unter System einstellbar). Die Check-Art steht im Kopf des Checks, auf der Nachfüllseite und in der Liste der letzten Checks
- Fahrzeugprüfung: Texte passend („Prüfpunkte“ statt „Artikel“); bei den Behältnissen erscheint der Hinweis „nur Unterfächer“ nur noch, wenn es wirklich Unterfächer gibt; bei der Fahrzeugprüfung entfällt er

## 0.11.1 – 2026-12-04
- Optik der Konfiguration überarbeitet: Formularfelder ordnen sich in einer Zeile an, Knöpfe brechen nicht mehr um, nichts wird am Rand abgeschnitten, Artikelliste übersichtlicher
- Einstellungen: Fahrzeugtypen, Rettungswachen und Artikel-Kategorien werden kompakt in einer Zeile je Eintrag angezeigt
- Fahrzeugprüfung: Auswahlen für Art, Mobil und Standort (gelten nur für Fächer und Taschen) entfallen; dort gibt es nur Name, Reihenfolge, Unterpunkte und Positionen

## 0.11.0 – 2026-12-04
- Ein Check lässt sich nur starten, wenn die Soll-Liste der Baureihe Artikel für den Fahrzeugtyp enthält (vorher: leere Check-Seite mit Fehler)
- Artikel lassen sich in der Konfiguration anlegen („+ Neuer Artikel“: Name, Kategorie, Bestellnummer, Lieferant); der Ort im Fahrzeug wird danach zugeordnet. Artikel ohne Ort bleiben sichtbar und lassen sich löschen
- Neuer Bereich „Fahrzeugprüfung“ in der Checkliste: Fahrzeugtechnik (Fahrzeug, Motor, Elektrische Anlage) steht nicht mehr unter Behältnisse. Bestehende Daten werden automatisch umgestellt

## 0.10.3 – 2026-12-04
- Fehler behoben: Die Konfigurationsseite ließ sich nicht mehr laden (Fehler im Knopf „Alle Artikel entfernen“)

## 0.10.2 – 2026-12-04
- Geräte und Funktionsprüfungen (z. B. Zusatzheizung) erscheinen bei Mangel nicht mehr in der Nachfüllliste, sondern nur in der Fehlerübersicht (dort immer sichtbar)

## 0.10.1 – 2026-12-04
- Neue Fehlerübersicht für alle angemeldeten Benutzer: Defekte und Mängel aus den Checks plus gemeldete Fehler am Fahrzeug, filterbar nach Art, Status und „ohne QM-Ticket“
- Status offen / angesprochen / erledigt und Haken „QM-Ticket geschrieben“ (mit Name und Zeit), Druck und CSV-Export
- Auf der Check-Seite können Fehler am Fahrzeug frei gemeldet werden (unabhängig von Artikeln)
- Alle Artikel entfernt: neue Installationen starten ohne Artikel, nur mit der Behältnis-Struktur
- Neu unter System: „Alle Artikel entfernen“ (mit Bestätigung) für bestehende Installationen; Behältnisse, Baureihen und Fahrzeuge bleiben erhalten

## 0.10.0 – 2026-12-04
- Baureihen: pro Baureihe (Ausbauer) eigene Soll-Liste mit eigener Aufteilung des Fahrzeugraums; Baureihe wird am Kennzeichen hinterlegt, auch bei Ersatzfahrzeugen
- Behältnisse und Unterfächer in der Konfiguration selbst anlegen, benennen, verschieben und löschen
- Neue Baureihe als leere Liste oder als Kopie einer vorhandenen anlegen; Fahrzeugtypen je Baureihe wählbar
- Beim Check-Start bestimmt das gewählte Kennzeichen die Soll-Liste; die Baureihe steht im Kopf des Checks

## 0.9.3 – 2026-12-04
- Reihenfolge der Artikel-Kategorien und der Rettungswachen in den Einstellungen verschiebbar (▲▼), gilt in allen Auswahllisten

## 0.9.2 – 2026-12-04
- Automatisches Deployen: nach dem Image-Bau stößt GitHub Dockhand per Webhook an

## 0.9.1 – 2026-12-04
- Konfiguration neu gegliedert: Seitenmenü mit Untermenüs (Checkliste: Artikel, Behältnisse, Kategorien, Soll-Liste; Fahrzeuge: Regelfahrzeuge, Ersatzfahrzeuge, Fahrzeugtypen, Rettungswachen; System: Einstellungen, Benutzer)
- Regel- und Ersatzfahrzeuge getrennt mit je eigener Anlegen-Maske; Anzahl je Menüpunkt, Pfadanzeige und gemerkter Menüpunkt beim Neuladen

## 0.9.0 – 2026-12-02
- Benutzerverwaltung mit drei Gruppen: Prüfer, Konfiguration/Leitung, Administrator
- Optionale Anmeldung mit Office 365 (Microsoft Entra ID)
- Rufnamen und Kennzeichen zentral pflegen: Regelfahrzeuge und Ersatzfahrzeuge in einer gemeinsamen Maske
- Fahrzeugtypen und Rettungswachen umbenennen, Reihenfolge der Fahrzeugtypen einstellen
- Artikel-Kategorien frei pflegbar, Konfiguration der Artikel übersichtlicher
- Sichtbare Versionsanzeige mit Changelog

## 0.1.0 – 2026-11-30
- Erster Prototyp: Check für KTW/NKTW, Mängel, Nachfüllen, Bestellung, mehrere Personen gleichzeitig
