# Fahrzeugcheck Rettungsdienst (Prototyp)

Web-App für den Monatscheck von Rettungsdienstfahrzeugen. Läuft als Docker-Container, bedient wird sie im Browser
(Tablet im Fahrzeug, PC für die Konfiguration).

## Starten
```
docker compose up -d --build
```
Danach im Browser: `http://<server>:8080`  (Tablets im selben WLAN).
Alle Daten liegen in `./data/check.db` (SQLite). Ein Backup ist eine Kopie dieser Datei.

## Ablauf
1. **Start:** Fahrzeugtyp, Rufname, KFZ-Kennzeichen, Rettungswache (Dropdown), Name der Erfassungsperson.
2. **Check:** Bereich für Bereich abhaken (OK / Mangel). Mehrere Personen arbeiten parallel: Bereich übernehmen,
   später abzeichnen. Die Ansicht aktualisiert sich alle 3 Sekunden.
3. **Nachfüllen:** Zwei Listen (Allgemein inkl. Hygiene aus dem Materiallager, Medikamente aus dem Tresor).
4. **Bestellung:** Was nicht verfügbar war, landet automatisch auf der Bestellliste (Materiallager) bzw. der
   Fehlmeldung Medikamente (Tresor-Team). Seite „Bestellung“ fasst alle Fahrzeuge pro Artikel zusammen.

## Konfiguration (am PC, Seite „Konfiguration“)
Wachen, Verfallsvorlauf, Version/Freigabe der Soll-Liste, Behältnisse (inkl. Standort mobiler Taschen),
Artikel mit Sollmenge, Prüfart, Kategorie, Verfallsdatum, Gültigkeit (KTW/NKTW) und Hinweis.

## Stand / bekannte Lücken
- Startdaten: nur KTW/NKTW (Bogen 1.3, angepasst). RTW und NEF folgen.
- Standort von Schienungs-/Sonderlagentasche und blauer Mappe ist noch offen (in der Konfiguration eintragbar).
- Keine Anmeldung/Benutzerverwaltung: der Name wird pro Gerät gespeichert. Nur im internen Netz betreiben.
- Aufbewahrung 6 Monate ist noch nicht automatisiert.
- Soll-Listen werden noch nicht als eigene Versionen kopiert; Änderungen wirken auf neue und laufende Checks.
