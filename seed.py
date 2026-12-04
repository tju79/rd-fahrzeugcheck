# Startdaten: KTW/NKTW (Ford Transit XL), übertragen aus dem Überprüfungsbogen 1.3 (06/2024)
# und angepasst nach den Antworten von Thomas (K1-K12).
# Format je Zeile:  Soll;Artikel;Prüfart;Gültig;Verfall;Kategorie;Hinweis
#   Prüfart: F=Funktion, D=Datum, W=Messwert, G=Gerätecheck, leer=Menge/Vorhanden
#   Gültig:  leer=KTW+NKTW, K=nur KTW, N=nur NKTW, N?=NKTW (aus Position abgeleitet), O=optional je Fahrzeug
#   Verfall: j = Verfallsdatum im Bogen vorgesehen
#   Kategorie: leer=Allgemein, M=Medikament, H=Hygiene
#   Hinweis: "~..." = aus einer "je N"-Zeile aufgelöst

DATA = r'''
## Fahrzeug › Motor
;Ölstand;F
;Kühlwasser;F
;Bremsflüssigkeit;F
;Scheibenwaschwasser;F
## Fahrzeug › Elektrische Anlage
;Standlicht;F
;Abblendlicht;F
;Fernlicht;F
;Nebelscheinwerfer;F
;Nebelschlussleuchte;F
;Blinker links / rechts;F
;Warnblinkanlage;F
;Rücklichter;F
;Bremslicht;F
;Kennzeichenbeleuchtung;F
;Blaulichter;F
;Leselampe;F
;Zusatzheizung;F
;Hupe;F
## Fahrerraum
1;Tordrücker Wache;;O;;;nur manche Fahrzeuge (bisher „Fernbedienung Wache“)
1;Schrankendrücker KH HG;;;;;alle Fahrzeuge (bisher „Fernbedienung KH HG“)
1;Tankkarte;D;;j;;Ablaufdatum prüfen (Fahrertür)
1;Schuhlöffel
1;Funkgerät MRT
2;Funkgerät HRT
1;RescueTrack
2;Helm;;;;;Ort laut Bogen: Decke
1;NidaPAD + Halterung
1;Einmalhandschuhe Gr. S;;;;;~Je 1 Handschuhe S-M-L-XL
1;Einmalhandschuhe Gr. M;;;;;~Je 1 Handschuhe S-M-L-XL
1;Einmalhandschuhe Gr. L;;;;;~Je 1 Handschuhe S-M-L-XL
1;Einmalhandschuhe Gr. XL;;;;;~Je 1 Handschuhe S-M-L-XL
1;Bacillol;;;;H
## Fahrerraum › Beifahrersitz
1;Feuerlöscher;;;;;liegt unter dem Beifahrersitz
;Feuerlöscher Prüfsiegel;F;;;;Prüfsiegel kontrollieren
## MANV / rote Mappe
;Gefahrgutübersicht
;Bändchen rot;;;;;~rot/gelb/grün/schw.-Bändchen
;Bändchen gelb;;;;;~rot/gelb/grün/schw.-Bändchen
;Bändchen grün;;;;;~rot/gelb/grün/schw.-Bändchen
;Bändchen schwarz;;;;;~rot/gelb/grün/schw.-Bändchen
;MANV-Protokolle
10;Verletztenanhängekarten
5;Notfallprotokolle
;PZC-Übersicht
## HNR / blaue Mappe
Div.;Bedienungsanleitungen
3;Kostenübernahmen
2;Unfallberichte
3;Visitenkarten
1;Kopie KFZ-Schein
1;Fahrzeugtauschliste
10;Transportverweigerung
10;Transportverzicht
## Patientenraum
;Beleuchtung groß;F
;Beleuchtung klein;F
;Powerload-Trage
;Ferno Scoop EXL;;;;;Ort laut Bogen: Hecktür
;Tragestuhl
;Rampe
;Rettungstuch;;;;;Ort laut Bogen: Trage
;Funkgerät MRT
;Rollboard;;;;;Ort laut Bogen: Trage
;Raupe;;;;;Ort laut Bogen: Hecktür
## Patientenraum › MPG
;AED;G;K;j;;Prüfung betriebsbereit?
;AED-Elektroden;D;K;j
;corpuls C3;G;N;j;;ersetzt das Meducore
;Ladeeinheit corpuls3;;N;;;ersetzt die Halteplatte „Basestation 3“ (wie RTW)
;2L-Sauerstoffflasche (Druck in bar);W;N?;j;;Zuordnung/Ausstattung offen (K1)
;Kabel Sichtprüfung;F;N?;j;;Zuordnung/Ausstattung offen (K1)
;EKG-Klebeelektroden;;N?;j;;Zuordnung/Ausstattung offen (K1)
;Defi-Elektroden Erw. + Kind;;N?;j;;Zuordnung/Ausstattung offen (K1)
;Oxy-Klebesensor Kind;;N?;j;;Zuordnung/Ausstattung offen (K1)
;Sauerstoffbrille;;N?;j;;Zuordnung/Ausstattung offen (K1)
;Sauerstoffmaske;;N?;j;;Zuordnung/Ausstattung offen (K1)
;Einwegrasierer;;;j
;Inhalationsmodul O2;;;j
;Akkuvac;G;;j;;betriebsbereit?
;2L-Ersatzsauerstoffflasche (Druck in bar);W;;j
;10L-Sauerstoffflasche (Druck in bar);W;;j
## Seitenschrank Fahrerseite
;Absaugpumpe (Hand)
;Vakuummatratze + Laken
;Kinderrückhaltesystem
## Staufach Decke/Tragetisch
3;Laken
6;Einmallaken
6;Einmaldecken
## Staufach Decke
10;Mundschutz FFP2
3;Mundschutz FFP3
3;Infektionsschutzbekleidung XL
3;Infektionsschutzbekleidung XXL
10;MRSA-Schutzkittel
1;Ersatzakku Powerload
1;Ladegerät Powerload-Akku
2;Faceshield
## Materialschrank › Block „Materialschrank“
3;Nierenschalen
3;SicSac
5;Moltex
1;Einmalhandschuhe Gr. XL (Packung)
2;Gesichtsschutz
2;Wäschesäcke
## Schienungstasche
2;Halskrause Erwachsene verstellbar
1;Halskrause Kind verstellbar
1;Beckenschlinge Standard
;Fernogurte
2;Quick Fix / Samsplint
1;Luftpumpe
## Sonderlagentasche
2;Chest-Seal
5;Celox-Gauze
5;Tourniquets
1;Leukoplast 2,5 cm
5;Kompressen 10x10 cm
5;Mullbinden
## Materialschrank › Diagnostik
1;Blutdruckmanschette
1;Stethoskop
1;SpO2-Fingerclip;;K
1;Listerschere;;;;;~Je 1 Listerschere, Kleiderschere, RobinSafety-Schere
1;Kleiderschere;;;;;~Je 1 Listerschere, Kleiderschere, RobinSafety-Schere
1;RobinSafety-Schere;;;;;~Je 1 Listerschere, Kleiderschere, RobinSafety-Schere
1;BZ-Gerät inkl. Sensoren und Lanzetten
1;Pupillenleuchte
1;Thermoscan
1;Thermoscanhüllen
## Materialschrank › Verbandmaterial
8;Kompressen (à 2 Stück)
1;Leukosilk 2,5 cm
1;Leukoplast 2,5 cm
1;Wundschnellverband
1;Verbandtuch 60x80
1;Verbandtuch 80x120
1;Rettungsdecke
2;Dreiecktücher
3;Verbandpäckchen mittel
3;Mullbinden
## Materialschrank › Aluderm
1;Aluderm-Verbandtuch 60x80
1;Aluderm-Verbandtuch 80x120
## Materialschrank › Zugang
10;Tupfer
4;Braunülenpflaster
1;Kanülenabwurf
3;i.m. Nadel
1;Braunüle rosa
2;Braunüle grün
2;Braunüle weiß
1;Braunüle orange
1;Hautdesinfektionsspray;;;;H
2;Infusionssystem
1;Stauband
## Materialschrank › Infusionen
2;Jonosteril 500 ml;;;;M;war im Bogen doppelt geführt – nur einmal im Schrank
## Materialschrank › O2 Tasche (neben Rucksack)
1;Sauerstoffflasche 2 l;W
1;Druckminderer
1;O2-Maske
2;O2-Brille
## Materialschrank › Sonstiges
1;Robin Rettungsschere
1;Listerschere
2;Kühlpack
2;Desinfektionsschutzhandschuhe
1;Desinfektionsspender;;;;H
1;Flächendesinfektion;;;;H
## Materialschrank › Fach über Trage
4;O2-Brille
2;O2-Maske
2;Hyperventilationsmaske
1;Einmalhandschuhe Gr. S;;;;;~1x Handschuhe S-M-L-XL
1;Einmalhandschuhe Gr. M;;;;;~1x Handschuhe S-M-L-XL
1;Einmalhandschuhe Gr. L;;;;;~1x Handschuhe S-M-L-XL
1;Einmalhandschuhe Gr. XL;;;;;~1x Handschuhe S-M-L-XL
3;Nierenschalen
3;SicSac
3;Moltex
2;Gesichtsschutz
2;Wäschesäcke
2;Filta-Maske
1;Absaugkatheter Ch 10
2;Absaugkatheter Ch 18
1;Fingertipsystem;;;;;~je 1 Fingertipsystem + Receptalbeutel
1;Receptalbeutel;;;;;~je 1 Fingertipsystem + Receptalbeutel
## Notfallrucksack › Diagnostik
1;RR-Messgerät
1;Stethoskop
1;BZ-Messgerät
5;BZ-Sensoren
3;BZ-Lanzetten
;BZ-Prüfwert;W
1;Diagnostikleuchte
1;Thermometer (rektal) + Hüllen
1;Listerschere
1;Kleiderschere
## Notfallrucksack › Zugang
10;Tupfer
4;Braunülenpflaster
1;Kanülenabwurf
1;Hautdesinfektionsspray;;;;H
1;Notlabor
1;Braunüle gelb
1;Braunüle blau
2;Braunüle rosa
2;Braunüle grün
1;Braunüle weiß
1;Braunüle orange
1;Butterfly
2;Verschlussstopfen
1;Infusionssystem
1;Jonosteril 500 ml;;;;M
2;Mülltüten
## Notfallrucksack › Intubation
1;Larynxtubus Gr. 3
1;Larynxtubus Gr. 4
1;Larynxtubus Gr. 5
1;Cuffschutz
1;Instillagel;;;;M
1;Blockerspritze LTS
1;Tubusverlängerung
1;Schutzbrille
1;Tubusfixierung
1;Guedeltubus Gr. 2
1;Guedeltubus Gr. 3
1;Guedeltubus Gr. 4
1;Magensonde CH 16
1;Sekretbeutel;;;;;Bogen: „Urinbeutel“ – Doppelfunktion Urin-/Sekretbeutel
## Notfallrucksack › Absaugung
1;Absaugpumpe manuell
2;Absaugkatheter Ch 18
1;Absaugkatheter Ch 8
1;Absaugkatheter Ch 10
1;Fingertipsystem
## Notfallrucksack › Beatmungsset
1;Ambu-Beutel Erwachsene (Beatmungsset)
1;Beatmungsmaske S
1;Beatmungsmaske L
1;Anschluss Ventil
2;Set Mundschutz Patient;;;;;im Bogen gelb markiert
## Notfallrucksack › Kinder
1;Ambu-Beutel Kind
1;Maske Kind
1;Anschluss Ventil
1;Beatmungsmaske Toddler;;;;;~je 1 Toddler, Neonate, Infant (Kindermasken)
1;Beatmungsmaske Neonate;;;;;~je 1 Toddler, Neonate, Infant (Kindermasken)
1;Beatmungsmaske Infant;;;;;~je 1 Toddler, Neonate, Infant (Kindermasken)
1;Orosauger
1;Nabelschere
1;Einwegskalpell
2;Nabelbinden
2;Nabelklemmen
1;Silberwindel
## Notfallrucksack › Verbandmaterial
1;Leukosilk 2,5 cm
1;Leukoplast 2,5 cm
2;Verbandpäckchen
2;Mullbinden
2;Dreiecktücher
5;Kompressen
1;Verbandtuch 80x120
1;Rettungsdecke
1;Coolpack
1;SicSac
1;Moltex
## Notfallrucksack › Medikamente
3;Amiodaron 150 mg;;;j;M
4;Glucose 5%;;;j;M
4;NaCl 0,9% 10 ml;;;j;M
3;Adrenalin 1 mg;;;j;M
1;Suprarenin 25 mg;;;j;M
4;Salbutamol 1,25 mg;;;j;M
2;Ipratropiumbromid 0,5 mg;;;j;M
3;Spritze 1 ml;;;j;;~Je 3 Spritzen 1ml, 20ml – Kategorie offen (K3)
3;Spritze 20 ml;;;j;;~Je 3 Spritzen 1ml, 20ml – Kategorie offen (K3)
5;Spritze 2 ml;;;j;;~Je 5 Spritzen 2ml,5ml,10ml – Kategorie offen (K3)
5;Spritze 5 ml;;;j;;~Je 5 Spritzen 2ml,5ml,10ml – Kategorie offen (K3)
5;Spritze 10 ml;;;j;;~Je 5 Spritzen 2ml,5ml,10ml – Kategorie offen (K3)
5;Kanülen rosa;;;j;;Kategorie offen (K3)
5;Verschlussstopfen;;;j;;Kategorie offen (K3)
'''

TOP_MOBIL = {  # oberste Behältnisse: (Art, mobil, Standort)
    "Fahrzeug": ("Fahrzeugprüfung", 0, ""),
    "Fahrerraum": ("Bereich", 0, ""),
    "MANV / rote Mappe": ("Mappe", 1, "Fahrerraum"),
    "HNR / blaue Mappe": ("Mappe", 1, ""),
    "Patientenraum": ("Bereich", 0, ""),
    "Seitenschrank Fahrerseite": ("Schrank", 0, ""),
    "Staufach Decke/Tragetisch": ("Staufach", 0, ""),
    "Staufach Decke": ("Staufach", 0, ""),
    "Materialschrank": ("Schrank", 0, ""),
    "Schienungstasche": ("Tasche", 1, ""),
    "Sonderlagentasche": ("Tasche", 1, ""),
    "Notfallrucksack": ("Rucksack", 1, ""),
}

NO_TOP = ("Fahrzeug", "Fahrerraum", "MANV / rote Mappe", "HNR / blaue Mappe", "Seitenschrank Fahrerseite", "Staufach Decke/Tragetisch")
NO_KW = ["rampe", "tragestuhl", "trage", "ferno", "rollboard", "raupe", "rettungstuch", "beleuchtung", "powerload", "ladegerät",
         "ladeeinheit", "ersatzakku", "funkgerät", "absaugpumpe", "vakuummatratze", "kinderrückhaltesystem", "laken",
         "einmaldecken", "wäschesäcke", "stethoskop", "blutdruckmanschette", "pupillenleuchte", "diagnostikleuchte",
         "rr-messgerät", "bz-messgerät", "schere", "halskrause", "beckenschlinge", "luftpumpe", "fernogurte", "quick fix",
         "fingerclip", "kanülenabwurf", "stauband", "druckminderer", "nierenschalen", "sicsac", "moltex", "mülltüten",
         "schutzbrille", "gesichtsschutz", "faceshield", "desinfektionsspender", "feuerlöscher"]


def verfall_regel(top, name):
    """Regel K10: Verfallsdatum bei Verbrauchsmaterial und Medikamenten, nicht bei Technik, Papier, Wäsche."""
    nm = name.lower()
    if any(k in nm for k in ("nabelschere", "handschuhe", "bacillol")):
        return True
    if top in NO_TOP or nm == "thermoscan":
        return False
    return not any(k in nm for k in NO_KW)


def parse():
    """Gibt Liste von Behältnispfaden und Positionen zurück."""
    paths, items, path = [], [], None
    for line in DATA.strip().splitlines():
        if line.startswith("## "):
            path = line[3:].strip()
            if path not in paths:
                paths.append(path)
            continue
        f = line.split(";")
        f += [""] * (7 - len(f))
        soll, name, art, gv, verf, kat, hin = [x.strip() for x in f[:7]]
        split = hin.startswith("~")
        if split:
            hin = "aus „%s“ aufgelöst" % hin[1:]
        top = path.split(" › ")[0]
        pruef = {"F": "Funktion", "D": "Datum", "W": "Messwert", "G": "Gerätecheck"}.get(art) or ("Menge" if soll.isdigit() else "Vorhanden")
        if split:
            soll_art = "je Variante"
        elif soll.isdigit():
            soll_art = "genau"
        elif soll == "Div.":
            soll_art = "variabel"
        else:
            soll_art = "ohne Angabe"
        items.append(dict(
            path=path, name=name,
            soll=int(soll) if soll.isdigit() else None,
            soll_art=soll_art, pruefart=pruef,
            kategorie={"": "Allgemein", "M": "Medikament", "H": "Hygiene"}[kat],
            verfall=1 if (verf == "j" or verfall_regel(top, name)) else 0,
            gueltig={"": "alle", "K": "ktw", "N": "nktw", "N?": "nktw", "O": "alle"}[gv],
            optional=1 if gv == "O" else 0,
            hinweis=hin,
        ))
    return paths, items
