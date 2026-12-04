"""Papier-Prüfbogen (PDF) zum Ausfüllen mit dem Kugelschreiber.

Aufbau: Deckblatt mit Kopfdaten und Laufweg, danach je Station (oberstes Behältnis) mindestens eine Seite
in der Reihenfolge der Konfiguration (= Reihenfolge der Bauweise), am Ende Mängel- und Abschlussseite.
Die Funktion bekommt nur einfache Datenstrukturen und kennt weder Flask noch die Datenbank.
"""
import datetime
import io
import re

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, KeepTogether, PageBreak, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle)

INK = colors.HexColor("#1b1f24")
MUT = colors.HexColor("#5f6b7a")
LINE = colors.HexColor("#8a94a1")
RED = colors.HexColor("#c8102e")
HATCH = colors.HexColor("#e4e7ec")
GROUP = colors.HexColor("#d9dee5")
MED = colors.HexColor("#efe9fb")

PW, PH = A4
LM = RM = 12 * mm
TM, BM = 26 * mm, 16 * mm
W = PW - LM - RM

ST = {
    "n": ParagraphStyle("n", fontName="Helvetica", fontSize=8.6, leading=10.2, textColor=INK),
    "nb": ParagraphStyle("nb", fontName="Helvetica-Bold", fontSize=8.6, leading=10.2, textColor=INK),
    "h": ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=8.6, leading=10, textColor=colors.white),
    "sub": ParagraphStyle("sub", fontName="Helvetica-Bold", fontSize=9, leading=11, textColor=INK),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=7.4, leading=9, textColor=MUT),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13, textColor=INK),
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=INK),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=INK, spaceBefore=8, spaceAfter=3),
    "c": ParagraphStyle("c", fontName="Helvetica", fontSize=8, leading=9.5, textColor=INK, alignment=1),
}


def esc(s):
    return str(s if s is not None else "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Marker(Flowable):
    """Unsichtbar: merkt sich die aktuelle Station für die Seitenkopfzeile."""
    def __init__(self, name, art="", standort=""):
        super().__init__()
        self.name, self.art, self.standort = name, art, standort
        self.width = self.height = 0

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        d = self.canv._doctemplate
        d._cur = (self.name, self.art, self.standort)
        d._starts.setdefault(self.name, self.canv.getPageNumber())


class Doc(BaseDocTemplate):
    def __init__(self, buf, meta, total=0, starts=None):
        super().__init__(buf, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                         title="Fahrzeugcheck %s" % meta.get("art_name", ""), author="Fahrzeugcheck")
        self.meta, self.total, self._cur, self._starts = meta, total, ("", "", ""), {}
        self.addPageTemplates([PageTemplate(id="p", frames=[Frame(LM, BM, W, PH - TM - BM, 0, 0, 0, 0)])])

    def afterPage(self):
        self._page(self.canv, self)

    def _page(self, c, doc):
        m, n = self.meta, c.getPageNumber()
        c.saveState()
        # Kopf: Station groß, darunter Fahrzeugfelder zum Ausfüllen (jede Seite einzeln zuordenbar)
        c.setFillColor(RED)
        c.rect(LM, PH - 14 * mm, W, 8 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 12)
        name = self._cur[0] if n > 1 else "Deckblatt"
        c.drawString(LM + 3 * mm, PH - 11.4 * mm, name)
        c.setFont("Helvetica", 8.5)
        c.drawRightString(LM + W - 3 * mm, PH - 11.4 * mm, "%s · %s" % (m.get("art_name", ""), m.get("baureihe", "")))
        c.setFillColor(INK)
        c.setFont("Helvetica", 8)
        y = PH - 20.5 * mm
        x = LM
        for lbl, w in (("Rufname", 42), ("Kennzeichen", 40), ("Datum", 30), ("Prüfer", 60)):
            c.drawString(x, y, lbl + ":")
            lw = c.stringWidth(lbl + ":", "Helvetica", 8)
            c.setStrokeColor(LINE)
            c.setLineWidth(0.5)
            c.line(x + lw + 1.5 * mm, y - 1, x + w * mm - 2 * mm, y - 1)
            x += w * mm
        # Fuß
        c.setFont("Helvetica", 7.3)
        c.setFillColor(MUT)
        c.drawString(LM, 10.5 * mm, "Soll-Liste: %s" % m.get("baureihe", ""))
        c.drawString(LM, 7 * mm, str(m.get("version", ""))[:95])
        c.drawRightString(LM + W, 10.5 * mm, "Seite %d%s" % (n, " von %d" % self.total if self.total else ""))
        c.drawRightString(LM + W, 7 * mm, "erstellt %s · Fahrzeugcheck %s" % (m.get("erstellt", ""), m.get("app_version", "")))
        c.restoreState()


def _tree(containers):
    kids = {}
    for c in containers:
        kids.setdefault(c["parent_id"], []).append(c)
    for v in kids.values():
        v.sort(key=lambda c: (c["sort"], c["id"]))
    return kids


# Spalten: Soll | Artikel | Ist | Verfall | Messwert | OK | Mangel | Bemerkung
COLS = [9, 56, 12, 19, 16, 8, 13, 52]
COLW = [c * mm for c in COLS]
scale = W / sum(COLW)
COLW = [c * scale for c in COLW]
HEAD = ["Soll", "Artikel / Prüfpunkt", "Ist", "Verfall", "Messwert", "OK", "Mangel", "Bemerkung"]


def _rows_for(top, kids, by_c, kat_liste):
    """Zeilen einer Station: Zwischenüberschriften je (Unter-)Behältnis, darunter die Positionen."""
    rows, styles = [], []

    def add_items(cid):
        for it in by_c.get(cid, []):
            r = len(rows) + 1                      # +1: Kopfzeile
            pa = it["pruefart"] or "Menge"
            soll = it["soll"]
            nm = esc(it["name"]) + (' <font size="7" color="#5f6b7a">(optional)</font>' if it.get("optional") else "")
            hint = []
            if pa in ("Funktion", "Gerätecheck"):
                hint.append("Funktion prüfen" if pa == "Funktion" else "Gerätecheck")
            h = str(it.get("hinweis") or "")
            # interne Datenpflege-Notizen (aufgelöste „je N“-Zeilen, offene Fragen K1…) gehören nicht auf den Bogen
            if h and not h.startswith("~") and "aufgelöst" not in h and not re.search(r"\(K\d+", h):
                hint.append(esc(h))
            cell = Paragraph(nm + ('<br/><font size="7" color="#5f6b7a">%s</font>' % " · ".join(hint) if hint else ""), ST["n"])
            rows.append([Paragraph(str(soll) if soll is not None else "–", ST["c"]), cell, "", "", "", "", "", ""])
            if pa not in ("Menge",) or not soll:
                styles.append(("BACKGROUND", (2, r), (2, r), HATCH))        # Ist nicht nötig
            if not it["verfall"]:
                styles.append(("BACKGROUND", (3, r), (3, r), HATCH))
            else:
                rows[-1][3] = Paragraph('<font color="#8a94a1">__ / ____</font>', ST["c"])
            if pa != "Messwert":
                styles.append(("BACKGROUND", (4, r), (4, r), HATCH))
            if kat_liste.get(it.get("kategorie")) == "Medikamente":
                for ci in (0, 1):
                    styles.append(("BACKGROUND", (ci, r), (ci, r), MED))

    def walk(c, depth):
        items = by_c.get(c["id"], [])
        has_kids = bool(kids.get(c["id"]))
        if depth or (items and has_kids):
            label = esc(c["name"]) if depth else "Direkt in %s" % esc(c["name"])
            if c.get("mobil"):
                label += " &nbsp;<font size='7.5' color='#5f6b7a'>mobil%s</font>" % (
                    " · Standort: " + esc(c["standort"]) if c.get("standort") else "")
            r = len(rows) + 1
            rows.append([Paragraph(label, ST["sub"])] + [""] * 7)
            styles.extend([("SPAN", (0, r), (-1, r)), ("BACKGROUND", (0, r), (-1, r), GROUP)])
        add_items(c["id"])
        for k in kids.get(c["id"], []):
            walk(k, depth + 1)

    walk(top, 0)
    return rows, styles


def _station_table(top, kids, by_c, kat_liste):
    rows, styles = _rows_for(top, kids, by_c, kat_liste)
    if not rows:
        return None
    t = Table([[Paragraph(h, ST["h"]) for h in HEAD]] + rows, colWidths=COLW, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("GRID", (0, 0), (-1, -1), 0.45, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ] + styles))
    return t


def _lines(n, cols, widths, h=8 * mm, head=None):
    data = ([head] if head else []) + [[""] * cols for _ in range(n)]
    t = Table(data, colWidths=widths, rowHeights=([6 * mm] if head else []) + [h] * n)
    st = [("GRID", (0, 0), (-1, -1), 0.45, LINE)]
    if head:
        st += [("BACKGROUND", (0, 0), (-1, 0), GROUP), ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
               ("FONTSIZE", (0, 0), (-1, 0), 8), ("VALIGN", (0, 0), (-1, 0), "MIDDLE")]
    t.setStyle(TableStyle(st))
    return t


def render(containers, items, meta, kat_liste=None):
    """containers: dicts mit id,parent_id,name,art,mobil,standort,sort. items: dicts mit container_id,name,kategorie,soll,
    pruefart,verfall,optional,hinweis (bereits auf den Fahrzeugtyp gefiltert, in Soll-Listen-Reihenfolge).
    meta: art_name, baureihe, version, erstellt, app_version, verfall_text, typ_name. Rückgabe: PDF-Bytes."""
    kat_liste = kat_liste or {}
    kids = _tree(containers)
    by_c = {}
    for it in items:
        by_c.setdefault(it["container_id"], []).append(it)

    def under(c):
        s = [c["id"]]
        for k in kids.get(c["id"], []):
            s += under(k)
        return s

    tops = [c for c in kids.get(None, []) if any(by_c.get(i) for i in under(c))]
    counts = {c["name"]: sum(len(by_c.get(i, [])) for i in under(c)) for c in tops}

    def build(total, starts):
        buf = io.BytesIO()
        doc = Doc(buf, meta, total)
        s = []
        # ---- Deckblatt
        s += [Paragraph("Fahrzeugcheck – %s" % esc(meta["art_name"]), ST["title"]),
              Paragraph("%s · %s" % (esc(meta.get("typ_name", "")), esc(meta["baureihe"])), ST["body"]), Spacer(1, 6 * mm)]
        kopf = Table([[Paragraph("<b>Rufname</b>", ST["body"]), "", Paragraph("<b>Kennzeichen</b>", ST["body"]), ""],
                      [Paragraph("<b>Rettungswache</b>", ST["body"]), "", Paragraph("<b>Datum</b>", ST["body"]), ""],
                      [Paragraph("<b>Prüfer/in</b>", ST["body"]), "", Paragraph("<b>Weitere Beteiligte</b>", ST["body"]), ""]],
                     colWidths=[32 * mm, W / 2 - 32 * mm, 36 * mm, W / 2 - 36 * mm], rowHeights=[11 * mm] * 3)
        kopf.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                  ("BACKGROUND", (0, 0), (0, -1), HATCH), ("BACKGROUND", (2, 0), (2, -1), HATCH)]))
        s += [kopf, Spacer(1, 5 * mm), Paragraph("So wird der Bogen ausgefüllt", ST["h2"])]
        leg = [
            "<b>Ist</b>: tatsächlich vorhandene Menge eintragen, wenn sie vom Soll abweicht oder das Feld weiß ist. "
            "<b>Verfall</b>: das früheste Verfallsdatum (Monat / Jahr) eintragen. <b>Messwert</b>: z. B. Druck in bar.",
            "<b>OK</b> ankreuzen, wenn die Position in Ordnung ist. <b>Mangel</b> ankreuzen bei fehlt, zu wenig, abgelaufen oder defekt – "
            "und in <b>Bemerkung</b> kurz beschreiben (z. B. „2 von 4“, „Display defekt“).",
            "<b>Grau</b> hinterlegte Felder sind für diese Position nicht auszufüllen. <b>Lila</b> hinterlegt sind Medikamente (Tresor).",
            "<b>%s</b>" % esc(meta.get("verfall_text", "")),
            "Jede Station am Ende abzeichnen. Neue Fehler am Fahrzeug, die zu keiner Position gehören, auf der letzten Seite eintragen.",
        ]
        s += [Paragraph("• " + t, ST["body"]) for t in leg]
        s += [Paragraph("Laufweg (Reihenfolge der Stationen)", ST["h2"])]
        rows = [[Paragraph("<b>Station</b>", ST["n"]), Paragraph("<b>Positionen</b>", ST["n"]), Paragraph("<b>Seite</b>", ST["n"]),
                 Paragraph("<b>abgezeichnet</b>", ST["n"])]]
        for i, c in enumerate(tops, 1):
            rows.append([Paragraph("%d. %s" % (i, esc(c["name"])), ST["n"]), Paragraph(str(counts[c["name"]]), ST["c"]),
                         Paragraph(str(starts.get(c["name"], "")), ST["c"]), ""])
        lw = Table(rows, colWidths=[W * .5, W * .14, W * .1, W * .26], repeatRows=1)
        lw.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.45, LINE), ("BACKGROUND", (0, 0), (-1, 0), GROUP),
                                ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
        s += [lw]
        # ---- Stationen
        for c in tops:
            t = _station_table(c, kids, by_c, kat_liste)
            if t is None:
                continue
            s += [PageBreak(), Marker(c["name"], c.get("art", ""), c.get("standort", ""))]
            if c.get("mobil") or c.get("standort"):
                s += [Paragraph("%s%s" % ("Mobil (Tasche/Rucksack/Mappe)" if c.get("mobil") else c.get("art", ""),
                                          " · Standort im Fahrzeug: <b>%s</b>" % esc(c["standort"]) if c.get("standort") else ""), ST["small"]),
                      Spacer(1, 1.5 * mm)]
            s += [t, Spacer(1, 3 * mm)]
            sign = Table([[Paragraph("Station abgezeichnet von:", ST["n"]), "", Paragraph("Uhrzeit:", ST["n"]), ""]],
                         colWidths=[42 * mm, W - 42 * mm - 52 * mm, 16 * mm, 36 * mm], rowHeights=[9 * mm])
            sign.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, LINE), ("LINEAFTER", (0, 0), (1, 0), 0.45, LINE),
                                      ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BACKGROUND", (0, 0), (0, 0), HATCH),
                                      ("BACKGROUND", (2, 0), (2, 0), HATCH)]))
            s.append(KeepTogether([sign]))
        # ---- Abschluss
        s += [PageBreak(), Marker("Mängel & Abschluss")]
        s += [Paragraph("Fehler am Fahrzeug (nicht an einer Position der Liste)", ST["h2"]),
              _lines(7, 3, [W * .30, W * .52, W * .18], head=["Ort / Bauteil", "Beschreibung", "QM-Ticket (ja / nein)"]),
              Paragraph("Sonstige Bemerkungen", ST["h2"]), _lines(4, 1, [W], h=8 * mm),
              Paragraph("Abschluss", ST["h2"])]
        ab = Table([[Paragraph("Check abgeschlossen von", ST["n"]), "", Paragraph("Datum / Uhrzeit", ST["n"]), "", Paragraph("Unterschrift", ST["n"]), ""],
                    [Paragraph("Nachgefüllt / bestellt von", ST["n"]), "", Paragraph("Datum / Uhrzeit", ST["n"]), "", Paragraph("Unterschrift", ST["n"]), ""],
                    [Paragraph("Mängel besprochen mit (Leitung)", ST["n"]), "", Paragraph("Datum / Uhrzeit", ST["n"]), "", Paragraph("Unterschrift", ST["n"]), ""]],
                   colWidths=[W * .17, W * .19, W * .11, W * .14, W * .12, W * .27], rowHeights=[12 * mm] * 3)
        ab.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                ("BACKGROUND", (0, 0), (0, -1), HATCH), ("BACKGROUND", (2, 0), (2, -1), HATCH), ("BACKGROUND", (4, 0), (4, -1), HATCH)]))
        s += [ab]
        doc.build(s)
        return buf.getvalue(), doc.page, dict(doc._starts)

    # Erster Durchlauf: Seitenzahlen und Startseiten der Stationen, zweiter Durchlauf mit "Seite x von y"
    _, n, starts = build(0, {})
    pdf, n2, _ = build(n, starts)
    return pdf
