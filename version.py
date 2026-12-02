"""Sichtbare App-Version. VERSION bei jeder Änderung hochzählen und CHANGELOG ergänzen.
BUILD_SHA / BUILD_DATE setzt der GitHub-Actions-Build automatisch."""
import os

VERSION = "0.9.0"
BUILD_SHA = os.environ.get("BUILD_SHA", "")[:7] or "lokal"
BUILD_DATE = os.environ.get("BUILD_DATE", "") or "–"

CHANGELOG = [
    ("0.9.0", "2026-12-02", [
        "Benutzerverwaltung mit drei Gruppen (Prüfer, Konfiguration/Leitung, Administrator), optional Anmeldung mit Office 365",
        "Rufnamen und Kennzeichen zentral pflegen: Regelfahrzeuge und Ersatzfahrzeuge in einer Maske",
        "Fahrzeugtypen und Rettungswachen umbenennen, Reihenfolge der Fahrzeugtypen einstellen",
        "Artikel-Kategorien frei pflegbar, Konfiguration der Artikel übersichtlicher",
        "Sichtbare Versionsanzeige",
    ]),
    ("0.1.0", "2026-11-30", [
        "Erster Prototyp: Check für KTW/NKTW, Mängel, Nachfüllen, Bestellung, mehrere Personen gleichzeitig",
    ]),
]
