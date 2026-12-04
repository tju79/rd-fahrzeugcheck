"""Prüfprotokoll eines digital durchgeführten Checks als PDF (A4 hoch) – Nachweis für das Archiv."""
import io

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

W = A4[0] - 28 * mm
INK = colors.HexColor("#1b1f23")
MUT = colors.HexColor("#666666")
LINE = colors.HexColor("#b5bcc4")
HEAD = colors.HexColor("#e8eef5")
BAD = colors.HexColor("#fde8e6")
WARN = colors.HexColor("#fff4d6")

_ss = getSampleStyleSheet()
ST = dict(
    title=ParagraphStyle("t", parent=_ss["Title"], fontSize=19, leading=23, alignment=0, spaceAfter=2, textColor=INK),
    h2=ParagraphStyle("h2", parent=_ss["Heading2"], fontSize=12.5, leading=15, spaceBefore=8, spaceAfter=3, textColor=INK),
    body=ParagraphStyle("b", parent=_ss["Normal"], fontSize=9.5, leading=12, textColor=INK),
    small=ParagraphStyle("s", parent=_ss["Normal"], fontSize=8, leading=10, textColor=INK),
    mut=ParagraphStyle("m", parent=_ss["Normal"], fontSize=8, leading=10, textColor=MUT),
    head=ParagraphStyle("hd", parent=_ss["Normal"], fontSize=8, leading=10, fontName="Helvetica-Bold", textColor=INK),
)

ERG = {"ok": "OK", "fehlt": "Fehlt", "zu_wenig": "Zu wenig", "abgelaufen": "Abgelaufen", "defekt": "Defekt", "na": "n. v."}


def esc(t):
    return str(t if t is not None else "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def P(t, k="small"):
    return Paragraph(esc(t), ST[k])


class _Numbered(rl_canvas.Canvas):
    meta = {}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        n = len(self._saved)
        for st in self._saved:
            self.__dict__.update(st)
            self.setFont("Helvetica", 8)
            self.setFillColor(MUT)
            m = self.meta
            self.drawString(14 * mm, 9 * mm, "Prüfprotokoll Check %s · %s · %s" % (m.get("id", ""), m.get("kennzeichen", ""), m.get("datum", "")))
            self.drawRightString(A4[0] - 14 * mm, 9 * mm, "Seite %d von %d" % (self._pageNumber, n))
            self.drawString(14 * mm, 5.5 * mm, "Fahrzeugcheck %s · erstellt %s" % (m.get("app_version", ""), m.get("erstellt", "")))
            super().showPage()
        super().save()


def _grid(extra=()):
    return TableStyle([("GRID", (0, 0), (-1, -1), 0.4, LINE), ("BACKGROUND", (0, 0), (-1, 0), HEAD),
                       ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                       ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5), ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)] + list(extra))


def render(meta, bereiche, summary, maengel, fehler):
    """meta: Kopfdaten; bereiche: [{name, art, standort, claim, rows}]; summary: dict; maengel: Nachfüllzeilen; fehler: freie Fehlermeldungen."""
    buf = io.BytesIO()
    cls = type("N", (_Numbered,), {"meta": meta})
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=14 * mm, bottomMargin=16 * mm,
                            title="Prüfprotokoll %s %s" % (meta["kennzeichen"], meta["datum"]), author="Fahrzeugcheck")
    s = [Paragraph("Prüfprotokoll – %s" % esc(meta["art_name"]), ST["title"]),
         Paragraph("%s · %s" % (esc(meta["typ_name"]), esc(meta["baureihe"])), ST["mut"]), Spacer(1, 3 * mm)]
    kv = [("Fahrzeug", "%s · %s" % (meta["rufname"], meta["kennzeichen"])), ("Rettungswache", meta["wache"]),
          ("Datum des Checks", meta["datum"]), ("Soll-Liste", meta["soll_version"]),
          ("Mitarbeiter", ", ".join(meta["mitarbeiter"]) or "–"),
          ("Status", ("abgeschlossen von %s" % meta["abgeschlossen_von"]) if meta["status"] != "offen" else "noch offen (nicht abgeschlossen)"),
          ("Verfallsgrenze", "bis %s ablaufende Artikel gelten als abgelaufen" % meta["grenze"])]
    t = Table([[P(k, "head"), P(v, "body")] for k, v in kv], colWidths=[34 * mm, W - 34 * mm])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, LINE), ("BACKGROUND", (0, 0), (0, -1), HEAD), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    s += [t, Spacer(1, 3 * mm)]
    sm = summary
    s.append(P("Ergebnis: %d Positionen, davon %d in Ordnung, %d mit Mangel, %d ohne Eintrag, %d nicht vorhanden. Mängel: fehlt %d · zu wenig %d · abgelaufen %d · defekt %d."
               % (sm["gesamt"], sm["ok"], sm["mangel"], sm["offen"], sm["na"], sm["fehlt"], sm["zu_wenig"], sm["abgelaufen"], sm["defekt"]), "body"))
    # ---- Bereiche
    for b in bereiche:
        s.append(Paragraph(esc(b["name"]) + (" <font size=8 color='#666666'>(%s)</font>" % esc(b["standort"]) if b.get("standort") else ""), ST["h2"]))
        cl = b.get("claim")
        s.append(P(("Abgezeichnet von %s am %s" % (cl["bearbeiter"], cl["updated_at"][:16].replace("T", " "))) if cl and cl["state"] == "fertig"
                   else ("In Bearbeitung durch %s – nicht abgezeichnet" % cl["bearbeiter"]) if cl else "Nicht abgezeichnet", "mut"))
        head = [P(x, "head") for x in ("Position", "Soll", "Ergebnis", "Ist", "Verfall", "Bemerkung")]
        data, style = [head], []
        last = None
        for i, r in enumerate(b["rows"], start=1):
            pf = r["pfad"]
            name = r["name"] + (" (nicht mehr in der Soll-Liste)" if r.get("inaktiv") else "")
            if r.get("messwert"):
                name += " · Messwert: %s" % r["messwert"]
            data.append([P((pf + " › " if pf else "") + name), P("" if r["soll"] is None else r["soll"]), P(ERG.get(r["status"], "–")),
                         P("" if r["ist"] is None else r["ist"]), P(r["verfall"] or ""), P(r["bemerkung"] or "")])
            if r["status"] in ("fehlt", "zu_wenig", "abgelaufen", "defekt"):
                style.append(("BACKGROUND", (0, i), (-1, i), BAD))
            elif r["status"] is None:
                style.append(("BACKGROUND", (0, i), (-1, i), WARN))
        tb = Table(data, colWidths=[78 * mm, 11 * mm, 20 * mm, 11 * mm, 23 * mm, W - 143 * mm], repeatRows=1)
        tb.setStyle(_grid(style))
        s.append(tb)
    # ---- Mängel / Nachfüllen
    s.append(Paragraph("Mängel, Nachfüllung und Bestellung", ST["h2"]))
    if maengel:
        data = [[P(x, "head") for x in ("Material", "Mangel", "Bedarf", "Aufgefüllt", "Rest", "Liste", "Weitergegeben")]]
        for m in maengel:
            auf = "–" if m["refill_status"] == "offen" else ("nicht verfügbar" if m["refill_status"] == "nicht_verfuegbar" else str(m["menge"]))
            wg = ("%s, %s" % (m["bestellt_von"], (m["bestellt_am"] or "")[:16].replace("T", " "))) if m["bestellt"] and m["bestellt_von"] else ("–" if m["rest"] else "")
            data.append([P(m["name"]), P(ERG.get(m["mangel"], m["mangel"])), P(m["need"]), P(auf), P(m["rest"] if m["refill_status"] != "offen" else "–"),
                         P(m["liste"]), P(wg)])
        tb = Table(data, colWidths=[52 * mm, 18 * mm, 13 * mm, 24 * mm, 11 * mm, 24 * mm, W - 142 * mm], repeatRows=1)
        tb.setStyle(_grid())
        s.append(tb)
    else:
        s.append(P("Keine Mängel mit Nachfüllbedarf.", "body"))
    # ---- freie Fehlermeldungen
    s.append(Paragraph("Fehler am Fahrzeug (freie Meldungen)", ST["h2"]))
    if fehler:
        data = [[P(x, "head") for x in ("Meldung", "Gemeldet", "Status", "QM-Ticket")]]
        for f in fehler:
            data.append([P(f["text"]), P("%s, %s" % (f["gemeldet_von"], (f["erstellt"] or "")[:16].replace("T", " "))), P(f["status"]),
                         P("ja (%s)" % f["qm_von"] if f["qm"] and f["qm_von"] else "ja" if f["qm"] else "nein")])
        tb = Table(data, colWidths=[84 * mm, 44 * mm, 24 * mm, W - 152 * mm], repeatRows=1)
        tb.setStyle(_grid())
        s.append(tb)
    else:
        s.append(P("Keine Fehler gemeldet.", "body"))
    s += [Spacer(1, 4 * mm), P("Dieses Protokoll wurde am %s aus den im Fahrzeugcheck erfassten Daten erzeugt. Es gibt den Stand zum Erstellungszeitpunkt wieder." % meta["erstellt"], "mut")]
    doc.build(s, canvasmaker=cls)
    return buf.getvalue()
