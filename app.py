import datetime
import os
import sqlite3

from flask import Flask, abort, g, jsonify, redirect, render_template_string, request

import auth
import hilfe
import icons
import mailer
import seed
import version
from admin_page import ADMIN_PAGE
from pages import HEAD as PAGE_HEAD
from pages import BESTELLUNG_PAGE, CHECK_PAGE, FEHLER_PAGE, HOME_PAGE, NACHFUELLEN_PAGE, RESTE_PAGE, ARCHIV_PAGE

DB_PATH = os.environ.get("DB_PATH", "/data/check.db")
# Artikel aus seed.py nur auf ausdrücklichen Wunsch einspielen (Standard: nur die Behälter-Struktur)
SEED_ARTIKEL = os.environ.get("SEED_ARTIKEL", "0") == "1"
app = Flask(__name__)
app.json.sort_keys = False

BAUART = {"ktw": "ktw", "nktw": "ktw", "rtw": "rtw", "nef": "nef"}  # KTW und NKTW teilen sich den Kennzeichen-Pool
TYP_DEFAULT = {"ktw": ("Krankenwagen", "KTW"), "nktw": ("Notfallkrankenwagen", "NKTW"),
               "rtw": ("Rettungswagen", "RTW"), "nef": ("Notarzteinsatzfahrzeug", "NEF")}
BAUREIHEN_FARBEN = ["#2563eb", "#16a34a", "#ea580c", "#9333ea", "#0891b2", "#db2777", "#ca8a04", "#475569"]
STATUS = {"ok", "fehlt", "zu_wenig", "abgelaufen", "defekt", "na"}
DEFAULT_WACHEN = ["RW Bad Homburg", "RW Königstein", "RW Kronberg", "RW Schmitten", "RW Köppern"]

SCHEMA = """
CREATE TABLE IF NOT EXISTS wache(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS rufname(id INTEGER PRIMARY KEY, name TEXT, typ TEXT, wache_id INTEGER, regel_kz_id INTEGER, aktiv INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS kennzeichen(id INTEGER PRIMARY KEY, kz TEXT, bauart TEXT, ersatz INTEGER DEFAULT 0, aktiv INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS kategorie(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, liste TEXT DEFAULT 'Allgemein');
CREATE TABLE IF NOT EXISTS nachliste(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, entnahme TEXT DEFAULT '', titel TEXT DEFAULT '', sort INTEGER);
CREATE TABLE IF NOT EXISTS benutzer(id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, name TEXT NOT NULL, pw_hash TEXT, rolle TEXT DEFAULT 'pruefer', aktiv INTEGER DEFAULT 1, created_at TEXT);
CREATE TABLE IF NOT EXISTS fahrzeugtyp(key TEXT PRIMARY KEY, name TEXT, kurz TEXT, sort INTEGER);
CREATE TABLE IF NOT EXISTS setting(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS template(id INTEGER PRIMARY KEY, name TEXT, typen TEXT, version TEXT,
  freigabe_von TEXT, freigabe_datum TEXT, hinweis TEXT);
CREATE TABLE IF NOT EXISTS container(id INTEGER PRIMARY KEY, template_id INTEGER, parent_id INTEGER,
  name TEXT, art TEXT, mobil INTEGER DEFAULT 0, standort TEXT DEFAULT '', sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS artikel(id INTEGER PRIMARY KEY, name TEXT UNIQUE, kategorie TEXT DEFAULT 'Allgemein',
  bestellnr TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS item(id INTEGER PRIMARY KEY, template_id INTEGER, container_id INTEGER, artikel_id INTEGER,
  soll INTEGER, soll_art TEXT, pruefart TEXT, verfall INTEGER DEFAULT 0, gueltig TEXT DEFAULT 'alle',
  optional INTEGER DEFAULT 0, hinweis TEXT DEFAULT '', sort INTEGER DEFAULT 0, aktiv INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS chk(id INTEGER PRIMARY KEY, template_id INTEGER, template_version TEXT, typ TEXT,
  rufname TEXT, kennzeichen TEXT, wache_id INTEGER, datum TEXT, status TEXT DEFAULT 'offen',
  erstellt_von TEXT, abgeschlossen_von TEXT, created_at TEXT);
CREATE TABLE IF NOT EXISTS result(check_id INTEGER, item_id INTEGER, status TEXT, ist INTEGER, verfall_datum TEXT,
  messwert TEXT, bemerkung TEXT, bearbeiter TEXT, updated_at TEXT, PRIMARY KEY(check_id, item_id));
CREATE TABLE IF NOT EXISTS claim(check_id INTEGER, container_id INTEGER, bearbeiter TEXT, state TEXT, updated_at TEXT,
  PRIMARY KEY(check_id, container_id));
CREATE TABLE IF NOT EXISTS refill(check_id INTEGER, item_id INTEGER, menge INTEGER DEFAULT 0, status TEXT DEFAULT 'offen',
  bestellt INTEGER DEFAULT 0, bearbeiter TEXT, updated_at TEXT, PRIMARY KEY(check_id, item_id));
CREATE TABLE IF NOT EXISTS fehler(id INTEGER PRIMARY KEY, check_id INTEGER, kennzeichen TEXT, rufname TEXT, wache_id INTEGER,
  text TEXT, gemeldet_von TEXT, erstellt TEXT, status TEXT DEFAULT 'offen', status_von TEXT, status_am TEXT, qm INTEGER DEFAULT 0, qm_von TEXT, qm_am TEXT);
CREATE TABLE IF NOT EXISTS fehler_status(check_id INTEGER, item_id INTEGER, status TEXT DEFAULT 'offen', status_von TEXT,
  status_am TEXT, qm INTEGER DEFAULT 0, qm_von TEXT, qm_am TEXT, PRIMARY KEY(check_id, item_id));
"""


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH, timeout=15)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_):
    d = g.pop("db", None)
    if d is not None:
        d.close()


def q(sql, args=()):
    return [dict(r) for r in db().execute(sql, args).fetchall()]


def q1(sql, args=()):
    r = db().execute(sql, args).fetchone()
    return dict(r) if r else None


def ex(sql, args=()):
    cur = db().execute(sql, args)
    db().commit()
    return cur.lastrowid


def typen_info():
    rows = {r["key"]: r for r in q("SELECT * FROM fahrzeugtyp")}
    kurz, lang = {}, {}
    order = sorted(TYP_DEFAULT, key=lambda k: (rows[k]["sort"] if k in rows and rows[k].get("sort") is not None else 100 + list(TYP_DEFAULT).index(k)))
    for k in order:
        n, kz = TYP_DEFAULT[k]
        r = rows.get(k)
        n, kz = (r["name"] or n, r["kurz"] or kz) if r else (n, kz)
        kurz[k], lang[k] = kz, "%s (%s)" % (n, kz)
    bn = {"ktw": kurz["ktw"] + " / " + kurz["nktw"], "rtw": kurz["rtw"], "nef": kurz["nef"]}
    bauart = {}
    for k in order:
        b = BAUART[k]
        bauart.setdefault(b, bn[b])
    return lang, kurz, bauart, {k: (rows[k]["name"] if k in rows and rows[k]["name"] else TYP_DEFAULT[k][0]) for k in order}


@app.context_processor
def inject_version():
    return {"ver": {"version": version.VERSION, "build": version.BUILD_SHA + (" · " + version.BUILD_DATE if version.BUILD_DATE != "–" else "")}}


VERSION_PAGE_T = PAGE_HEAD + """<h1>Changelog</h1>
<div class="card"><b>Aktuell: Version {{ ver.version }}</b><div class="muted">Build {{ ver.build }}</div></div>
{% for v, d, items in changelog %}<div class="card"><h2 style="margin-top:0">{{ v }} <span class="muted">· {{ d }}</span></h2><ul>{% for i in items %}<li>{{ i }}</li>{% endfor %}</ul></div>{% endfor %}
</main><footer class="ver">Fahrzeugcheck · Version {{ ver.version }} · Build {{ ver.build }}</footer></body></html>"""


def auth_name():
    return g.user["name"] if g.get("user") else ""


def get_setting(key, default):
    r = q1("SELECT value FROM setting WHERE key=?", (key,))
    return r["value"] if r else default


def init_db():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.execute("PRAGMA journal_mode=WAL")
    con.executescript(SCHEMA)
    if con.execute("SELECT COUNT(*) FROM template").fetchone()[0] == 0:
        paths, items = seed.parse()
        cur = con.execute(
            "INSERT INTO template(name, typen, version, freigabe_von, freigabe_datum, hinweis) VALUES(?,?,?,?,?,?)",
            ("KTW / NKTW (Ford Transit XL)", "ktw,nktw", "Entwurf %s (Basis: Bogen 1.3, 06/2024)" % datetime.date.today().isoformat(),
             "", "", "Noch nicht freigegeben. Startdaten aus dem Muster-Bogen, angepasst nach Rückmeldung."))
        tid = cur.lastrowid
        cmap = {}
        for n, p in enumerate(paths):
            parts = p.split(" › ")
            for d in range(1, len(parts) + 1):
                sub = " › ".join(parts[:d])
                if sub in cmap:
                    continue
                parent = cmap.get(" › ".join(parts[:d - 1])) if d > 1 else None
                if d == 1:
                    art, mobil, stand = seed.TOP_MOBIL.get(parts[0], ("Bereich", 0, ""))
                else:
                    art, mobil, stand = ("Fach", 0, "")
                if parts[0] == "Materialschrank" and d == 2 and parts[1] == "O2 Tasche (neben Rucksack)":
                    art, mobil = "Tasche", 1
                cur = con.execute(
                    "INSERT INTO container(template_id,parent_id,name,art,mobil,standort,sort) VALUES(?,?,?,?,?,?,?)",
                    (tid, parent, parts[d - 1], art, mobil, stand, len(cmap)))
                cmap[sub] = cur.lastrowid
        for n, it in enumerate(items if SEED_ARTIKEL else []):
            r = con.execute("SELECT id FROM artikel WHERE name=?", (it["name"],)).fetchone()
            if r:
                aid = r[0]
                if it["kategorie"] != "Allgemein":
                    con.execute("UPDATE artikel SET kategorie=? WHERE id=?", (it["kategorie"], aid))
            else:
                aid = con.execute("INSERT INTO artikel(name, kategorie) VALUES(?,?)", (it["name"], it["kategorie"])).lastrowid
            con.execute(
                "INSERT INTO item(template_id,container_id,artikel_id,soll,soll_art,pruefart,verfall,gueltig,optional,hinweis,sort)"
                " VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                (tid, cmap[it["path"]], aid, it["soll"], it["soll_art"], it["pruefart"], it["verfall"], it["gueltig"],
                 it["optional"], it["hinweis"], n))
        for w in DEFAULT_WACHEN:
            con.execute("INSERT OR IGNORE INTO wache(name) VALUES(?)", (w,))
        con.execute("INSERT OR IGNORE INTO setting(key,value) VALUES('verfall_vorlauf','1')")
        con.commit()
    try:
        con.execute("ALTER TABLE kennzeichen ADD COLUMN template_id INTEGER")
        con.commit()
    except sqlite3.OperationalError:
        pass
    try:
        con.execute("ALTER TABLE chk ADD COLUMN art TEXT DEFAULT 'monat'")
        con.commit()
    except sqlite3.OperationalError:
        pass
    # Prüfart „Datum“ und „Optional“ entfallen: Datum wird über „Verfall“ erfasst, jede Position ist Pflicht
    con.execute("UPDATE item SET verfall=1, pruefart='Menge' WHERE pruefart='Datum'")
    con.execute("UPDATE item SET optional=0 WHERE optional=1")
    con.commit()
    # Prüfpunkte der Fahrzeugprüfung sind Funktionsprüfungen (keine Menge, kein Soll, kein Nachfüllen)
    fz = {r[0] for r in con.execute("WITH RECURSIVE t(id) AS (SELECT id FROM container WHERE parent_id IS NULL AND art='Fahrzeugprüfung' "
                                    "UNION SELECT c.id FROM container c JOIN t ON c.parent_id=t.id) SELECT id FROM t")}
    if fz:
        con.execute("UPDATE item SET pruefart='Funktion', soll=NULL WHERE pruefart='Menge' AND verfall=0 AND container_id IN (%s)" % ",".join(map(str, fz)))
        con.commit()
    try:
        con.execute("ALTER TABLE benutzer ADD COLUMN foto TEXT")
        con.commit()
    except sqlite3.OperationalError:
        pass
    for _tab, _col in (("artikel", "groessen"), ("result", "groesse")):
        try:
            con.execute("ALTER TABLE %s ADD COLUMN %s TEXT DEFAULT ''" % (_tab, _col))
            con.commit()
        except sqlite3.OperationalError:
            pass
    try:
        con.execute("ALTER TABLE template ADD COLUMN gemeinsam INTEGER DEFAULT 0")
        con.commit()
    except sqlite3.OperationalError:
        pass
    try:
        con.execute("ALTER TABLE template ADD COLUMN sort INTEGER")
        con.commit()
    except sqlite3.OperationalError:
        pass
    try:
        con.execute("ALTER TABLE template ADD COLUMN farbe TEXT DEFAULT ''")
        con.commit()
    except sqlite3.OperationalError:
        pass
    # Baureihen ohne Farbe bekommen der Reihe nach eine freie Farbe der Palette
    _used = {r[0] for r in con.execute("SELECT farbe FROM template WHERE COALESCE(farbe,'')<>''")}
    for _r in con.execute("SELECT id FROM template WHERE COALESCE(farbe,'')='' AND COALESCE(gemeinsam,0)=0 ORDER BY id").fetchall():
        _f = next((f for f in BAUREIHEN_FARBEN if f not in _used), BAUREIHEN_FARBEN[_r[0] % len(BAUREIHEN_FARBEN)])
        con.execute("UPDATE template SET farbe=? WHERE id=?", (_f, _r[0]))
        _used.add(_f)
    con.commit()
    try:
        con.execute("ALTER TABLE artikel ADD COLUMN geraet INTEGER DEFAULT 0")
        con.commit()
    except sqlite3.OperationalError:
        pass
    try:
        con.execute("ALTER TABLE nachliste ADD COLUMN mail_an TEXT DEFAULT ''")
        con.commit()
    except sqlite3.OperationalError:
        pass
    try:  # 0.15.3: Feld „Lieferant“ entfällt
        con.execute("ALTER TABLE artikel DROP COLUMN lieferant")
        con.commit()
    except sqlite3.OperationalError:
        pass
    for col in ("bestellt_von TEXT", "bestellt_am TEXT"):
        try:
            con.execute("ALTER TABLE refill ADD COLUMN " + col)
            con.commit()
        except sqlite3.OperationalError:
            pass
    for tbl in ("fahrzeugtyp", "wache", "kategorie"):
        try:
            con.execute("ALTER TABLE %s ADD COLUMN sort INTEGER" % tbl)
            con.commit()
        except sqlite3.OperationalError:
            pass
    # 0.12.0: Nachfülllisten sind pflegbar; die beiden bisherigen werden als Standard angelegt
    if not con.execute("SELECT 1 FROM nachliste").fetchone():
        for i, (n, e, t) in enumerate((("Allgemein", "Materiallager", "Bestellung Materiallager"),
                                       ("Medikamente", "Medikamententresor",
                                        "Fehlmeldung Medikamente (Tresor-Team, Bestellung über Apotheke)"))):
            con.execute("INSERT INTO nachliste(name,entnahme,titel,sort) VALUES(?,?,?,?)", (n, e, t, i))
        con.commit()
    # 0.11.0: Fahrzeugtechnik ist keine Behälter-Struktur, sondern ein eigener Prüfbereich
    con.execute("UPDATE container SET art='Fahrzeugprüfung' WHERE parent_id IS NULL AND name='Fahrzeug' AND art='Bereich'")
    con.commit()
    con.execute("INSERT OR IGNORE INTO setting(key,value) VALUES('verfall_vorlauf_quartal','3')")
    con.commit()
    for n, l in (("Allgemein", "Allgemein"), ("Medikament", "Medikamente"), ("Hygiene", "Allgemein")):
        con.execute("INSERT OR IGNORE INTO kategorie(name,liste) VALUES(?,?)", (n, l))
    con.execute("INSERT OR IGNORE INTO kategorie(name,liste) SELECT DISTINCT kategorie, 'Allgemein' FROM artikel WHERE kategorie IS NOT NULL")
    con.commit()
    con.close()


# ------------------------------------------------------------------ Hilfsfunktionen

def top_of(cmap, cid):
    while cmap[cid]["parent_id"]:
        cid = cmap[cid]["parent_id"]
    return cid


def path_of(cmap, cid):
    parts = []
    while cid:
        parts.append(cmap[cid]["name"])
        cid = cmap[cid]["parent_id"]
    return list(reversed(parts))


def get_check(cid):
    c = q1("SELECT c.*, w.name AS wache FROM chk c LEFT JOIN wache w ON w.id=c.wache_id WHERE c.id=?", (cid,))
    if not c:
        abort(404)
    return c


def gem_id():
    """Gemeinsame Soll-Liste (Fahrzeugprüfung für alle Baureihen). Wird bei Bedarf angelegt, die Typen bleiben aktuell."""
    typen = ",".join(TYP_DEFAULT)
    r = q1("SELECT id, typen FROM template WHERE gemeinsam=1")
    if not r:
        return ex("INSERT INTO template(name,typen,version,freigabe_von,freigabe_datum,hinweis,gemeinsam) VALUES(?,?,?,?,?,?,1)",
                  ("Für alle Baureihen (gemeinsam)", typen, "", "", "", "Gemeinsame Fahrzeugprüfung aller Baureihen."))
    if r["typen"] != typen:
        ex("UPDATE template SET typen=? WHERE id=?", (typen, r["id"]))
    return r["id"]


def gilt_typ(g, typ):
    """Gilt die Position für den Fahrzeugtyp? gueltig ist 'alle' oder eine Liste wie 'rtw,nef'."""
    return g == "alle" or typ in (g or "").split(",")


def gilt_set(g, typen):
    return set(typen) if g == "alle" else {x for x in (g or "").split(",") if x}


def norm_gilt(v, typen):
    """Eingabe (Liste oder Text) auf erlaubte Typen der Baureihe prüfen. 'alle', wenn alle Typen gewählt sind. None = ungültig."""
    typen = list(typen)
    if isinstance(v, str):
        v = typen if v == "alle" else v.split(",")
    sel = [x for x in typen if x in (v or [])]
    if not sel or len(sel) != len(set(v)):
        return None
    return "alle" if len(sel) == len(typen) else ",".join(sel)


def _gilt_kopie(g, typen):
    """Gilt-für beim Kopieren in eine Baureihe mit anderen Fahrzeugtypen."""
    sel = gilt_set(g, typen) & set(typen)
    return "alle" if not sel or sel == set(typen) else ",".join(x for x in typen if x in sel)


def tpl_sorted(rows):
    """Baureihen in der gewählten Reihenfolge; ohne eigene Reihenfolge nach Fahrzeugtyp (KTW, N-KTW, RTW, NEF …), dann Name."""
    pos = {k: i for i, k in enumerate(typen_info()[1])}
    rows = [dict(r) for r in rows]
    return sorted(rows, key=lambda r: (1 if r.get("gemeinsam") else 0, 0 if r.get("sort") is not None else 1, r.get("sort") or 0,
                                       min((pos.get(x, 99) for x in (r.get("typen") or "").split(",")), default=99), (r.get("name") or "").lower()))


def check_items(c):
    """Aktive Positionen, die für den Fahrzeugtyp des Checks gelten (Baureihe plus gemeinsame Fahrzeugprüfung)."""
    rows = q("SELECT i.*, a.name, a.kategorie, a.groessen FROM item i JOIN artikel a ON a.id=i.artikel_id "
             "WHERE i.template_id IN (?,?) AND i.aktiv=1 ORDER BY i.sort", (c["template_id"], gem_id()))
    return [r for r in rows if gilt_typ(r["gueltig"], c["typ"])]


def container_map(tid, mit_gem=True):
    m = {}
    g = gem_id() if mit_gem else None
    if g and g != tid:
        m.update({r["id"]: r for r in q("SELECT * FROM container WHERE template_id=? ORDER BY sort", (g,))})
    m.update({r["id"]: r for r in q("SELECT * FROM container WHERE template_id=? ORDER BY sort", (tid,))})
    return m


CHECK_ARTEN = {"monat": "Monatscheck", "quartal": "Quartalscheck"}


def verfall_grenze(art="monat"):
    vor = int(get_setting("verfall_vorlauf_quartal", "3") if art == "quartal" else get_setting("verfall_vorlauf", "1"))
    t = datetime.date.today()
    y, m = t.year, t.month + vor + 1
    while m > 12:
        m -= 12
        y += 1
    return datetime.date(y, m, 1) - datetime.timedelta(days=1)


def state_of(cid):
    c = get_check(cid)
    res = {r["item_id"]: r for r in q("SELECT * FROM result WHERE check_id=?", (cid,))}
    claims = q("SELECT * FROM claim WHERE check_id=?", (cid,))
    return {"status": c["status"], "results": res, "claims": claims}


GERAET_ARTEN = ("Funktion", "Messwert", "Gerätecheck")


def sizes(txt):
    """Größen/Varianten eines Artikels bzw. einer Auswahl: kommagetrennt."""
    return [x.strip() for x in (txt or "").split(",") if x.strip()]


def need_of(item, res):
    """Nachfüllbedarf. Geräte/Funktionsprüfungen (z. B. Zusatzheizung) werden nicht nachgefüllt:
    ein Mangel daran ist ein Fehler und steht in der Fehlerübersicht."""
    if item["pruefart"] in GERAET_ARTEN:
        return 0
    st = res["status"]
    soll = item["soll"] or 1
    if sizes(item.get("groessen")) and sizes(res.get("groesse")) and st in ("zu_wenig", "fehlt", "abgelaufen", "defekt"):
        return soll * len(sizes(res.get("groesse")))  # Soll gilt je Größe
    if st == "zu_wenig":
        return max(1, soll - (res["ist"] or 0))
    if st in ("fehlt", "abgelaufen", "defekt"):
        return soll
    return 0


# ------------------------------------------------------------------ Seiten

HILFE_PAGE_T = PAGE_HEAD + """<style>.faq{background:#fff;border:1px solid var(--line);border-radius:10px;margin:8px 0;padding:0 14px}.faq summary{cursor:pointer;font-weight:600;padding:12px 0}.faq .ans{padding:0 0 10px}.hilfe code{background:#eef1f5;padding:1px 5px;border-radius:4px}.hilfe{max-width:860px}</style>
<div class="hilfe"><p><a href="/admin">← Zur Konfiguration</a></p>{{ body|safe }}</div>
</main><footer class="ver">Fahrzeugcheck · Version {{ ver.version }} · Build {{ ver.build }}</footer></body></html>"""


@app.get("/hilfe")
def hilfe_seite():
    body = hilfe.render("admin")
    if body is None:
        abort(404)
    return render_template_string(HILFE_PAGE_T, body=body)


@app.get("/favicon.svg")
def favicon_svg():
    return app.response_class(icons.SVG, mimetype="image/svg+xml", headers={"Cache-Control": "public, max-age=86400"})


@app.get("/favicon.ico")
def favicon_ico():
    return app.response_class(icons.P32, mimetype="image/png", headers={"Cache-Control": "public, max-age=86400"})


@app.get("/apple-touch-icon.png")
def favicon_apple():
    return app.response_class(icons.P180, mimetype="image/png", headers={"Cache-Control": "public, max-age=86400"})


@app.get("/icon-192.png")
def favicon_192():
    return app.response_class(icons.P192, mimetype="image/png", headers={"Cache-Control": "public, max-age=86400"})


@app.route("/version")
def version_page():
    return render_template_string(VERSION_PAGE_T, changelog=version.CHANGELOG)


@app.route("/")
def home():
    return render_template_string(HOME_PAGE)


@app.route("/check/<int:cid>")
def check_page(cid):
    get_check(cid)
    return render_template_string(CHECK_PAGE, cid=cid)


@app.route("/check/<int:cid>/nachfuellen")
def refill_page(cid):
    get_check(cid)
    return render_template_string(NACHFUELLEN_PAGE, cid=cid)


@app.route("/bestellung")
def order_page():
    return render_template_string(BESTELLUNG_PAGE)


@app.route("/admin")
def admin_page():
    return render_template_string(ADMIN_PAGE)


# Artikel, die in der Konfiguration erscheinen: mit aktivem Ort oder noch ohne Ort.
# Stammsätze, die nur noch in alten Checks vorkommen (Positionen deaktiviert), bleiben für die Historie, zählen aber nicht.
SICHTBAR = "(id IN (SELECT artikel_id FROM item WHERE aktiv=1) OR id NOT IN (SELECT artikel_id FROM item))"


def nachlisten():
    return q("SELECT id, name, entnahme, titel, COALESCE(mail_an, '') AS mail_an FROM nachliste ORDER BY COALESCE(sort, 1000 + id), id")


def kat_liste():
    """Kategorie -> Name der Nachfüllliste (unbekannte/gelöschte Listen fallen auf die erste Liste zurück)."""
    ls = nachlisten()
    namen = {l["name"] for l in ls}
    first = ls[0]["name"] if ls else "Allgemein"
    return {k["name"]: (k["liste"] if k["liste"] in namen else first) for k in q("SELECT name, liste FROM kategorie")}


# ------------------------------------------------------------------ API: Start

def aufbewahrung_grenze():
    """Datum (ISO), an dem ein Check als „älter als die Aufbewahrungsfrist“ gilt (Standard 6 Monate, nur Anzeige)."""
    mon = int(get_setting("aufbewahrung_monate", "6"))
    t = datetime.date.today()
    y, m = t.year, t.month - mon
    while m < 1:
        m += 12
        y -= 1
    return datetime.date(y, m, min(t.day, 28)).isoformat()


def add_mitarbeiter(checks):
    grenze = aufbewahrung_grenze()
    for c in checks:
        # alle Mitarbeiter, die am Check beteiligt waren: Ersteller, Erfasser einzelner Positionen, Bereichs-Übernahmen
        namen = [c["erstellt_von"]] + [r["b"] for r in q(
            "SELECT bearbeiter AS b FROM result WHERE check_id=? UNION SELECT bearbeiter FROM claim WHERE check_id=? ORDER BY 1",
            (c["id"], c["id"]))]
        c["mitarbeiter"] = list(dict.fromkeys(n for n in namen if n))
        c["alt"] = bool(c["datum"]) and c["datum"] <= grenze
    return checks


@app.route("/archiv")
def archiv_page():
    return render_template_string(ARCHIV_PAGE)


@app.get("/api/archiv")
def api_archiv():
    a = request.args
    w, p = [], []
    if a.get("q", "").strip():
        t = "%" + a["q"].strip() + "%"
        w.append("(c.rufname LIKE ? OR c.kennzeichen LIKE ? OR c.erstellt_von LIKE ? OR c.abgeschlossen_von LIKE ?"
                 " OR EXISTS(SELECT 1 FROM result r WHERE r.check_id=c.id AND r.bearbeiter LIKE ?)"
                 " OR EXISTS(SELECT 1 FROM claim cl WHERE cl.check_id=c.id AND cl.bearbeiter LIKE ?))")
        p += [t] * 6
    if a.get("von"):
        w.append("c.datum>=?"); p.append(a["von"])
    if a.get("bis"):
        w.append("c.datum<=?"); p.append(a["bis"])
    if a.get("art") in CHECK_ARTEN:
        w.append("c.art=?"); p.append(a["art"])
    if a.get("status") in ("offen", "abgeschlossen"):
        w.append("c.status=?"); p.append(a["status"])
    if a.get("wache_id", type=int):
        w.append("c.wache_id=?"); p.append(a.get("wache_id", type=int))
    if a.get("typ"):
        w.append("c.typ=?"); p.append(a["typ"])
    if a.get("alt") == "1":
        w.append("c.datum<=?"); p.append(aufbewahrung_grenze())
    where = (" WHERE " + " AND ".join(w)) if w else ""
    total = q1("SELECT COUNT(*) AS n FROM chk c" + where, p)["n"]
    lim = max(1, min(200, a.get("limit", 50, type=int)))
    off = max(0, a.get("offset", 0, type=int))
    rows = q("SELECT c.id, c.typ, c.art, c.rufname, c.kennzeichen, c.datum, c.status, c.erstellt_von, c.abgeschlossen_von, w.name AS wache "
             "FROM chk c LEFT JOIN wache w ON w.id=c.wache_id" + where + " ORDER BY c.datum DESC, c.id DESC LIMIT ? OFFSET ?", p + [lim, off])
    return jsonify(checks=add_mitarbeiter(rows), total=total, monate=int(get_setting("aufbewahrung_monate", "6")))



@app.get("/api/stamm")
def api_stamm():
    checks = q("SELECT c.id, c.typ, c.art, c.rufname, c.kennzeichen, c.datum, c.status, c.erstellt_von, c.abgeschlossen_von, w.name AS wache "
               "FROM chk c LEFT JOIN wache w ON w.id=c.wache_id ORDER BY c.id DESC LIMIT 40")
    add_mitarbeiter(checks)
    return jsonify(typen=typen_info()[0], typen_kurz=typen_info()[1], wachen=q("SELECT * FROM wache ORDER BY CASE WHEN sort IS NULL THEN 1 ELSE 0 END, sort, name"),
                   rufnamen=q("SELECT * FROM rufname WHERE aktiv=1 ORDER BY name"), kennzeichen=q("SELECT * FROM kennzeichen WHERE aktiv=1 ORDER BY ersatz, kz"), bauart=BAUART,
                   baureihen=tpl_sorted(q("SELECT id, name, typen, sort, farbe, gemeinsam FROM template WHERE COALESCE(gemeinsam,0)=0")),
                   verfuegbar=[t for tpl in q("SELECT typen FROM template WHERE COALESCE(gemeinsam,0)=0") for t in tpl["typen"].split(",")],
                   checks=checks)


@app.post("/api/check")
def api_check_new():
    d = request.get_json(force=True)
    typ = d.get("typ")
    rn = q1("SELECT * FROM rufname WHERE id=? AND aktiv=1", (d.get("rufname_id") or 0,))
    kzr = q1("SELECT * FROM kennzeichen WHERE id=? AND aktiv=1", (d.get("kennzeichen_id") or 0,))
    if not rn or not kzr or not d.get("wache_id"):
        return jsonify(error="Rufname, Kennzeichen und Rettungswache sind Pflicht."), 400
    if kzr["bauart"] != BAUART.get(typ):
        return jsonify(error="Das Kennzeichen passt nicht zum Fahrzeugtyp."), 400
    tpls = [t for t in tpl_sorted(q("SELECT * FROM template WHERE COALESCE(gemeinsam,0)=0")) if typ in t["typen"].split(",")]
    tpl = next((t for t in tpls if t["id"] == kzr["template_id"]), None)
    if not tpl and len(tpls) == 1:
        tpl = tpls[0]
    if not tpl:
        if not tpls:
            return jsonify(error="Für diesen Fahrzeugtyp ist noch keine Soll-Liste hinterlegt."), 400
        return jsonify(error="Dem Kennzeichen %s ist noch keine Baureihe zugeordnet (Konfiguration › Fahrzeuge)." % kzr["kz"]), 400
    n_pos = sum(1 for r in q("SELECT gueltig FROM item WHERE template_id IN (?,?) AND aktiv=1", (tpl["id"], gem_id()))
                if gilt_typ(r["gueltig"], typ))
    if not n_pos:
        return jsonify(error="Die Soll-Liste der Baureihe „%s“ enthält für diesen Fahrzeugtyp noch keine Artikel. "
                             "Bitte zuerst in der Konfiguration Artikel zuordnen." % tpl["name"]), 400
    rufname, kz = rn["name"], kzr["kz"]
    art = "quartal" if d.get("art") == "quartal" else "monat"
    cid = ex("INSERT INTO chk(template_id,template_version,typ,rufname,kennzeichen,wache_id,datum,erstellt_von,created_at,art)"
             " VALUES(?,?,?,?,?,?,?,?,?,?)",
             (tpl["id"], tpl["version"], typ, rufname, kz, d["wache_id"], datetime.date.today().isoformat(),
              auth_name(), now(), art))
    return jsonify(id=cid)


# ------------------------------------------------------------------ API: Check

@app.get("/api/check/<int:cid>")
def api_check(cid):
    c = get_check(cid)
    tpl = q1("SELECT * FROM template WHERE id=?", (c["template_id"],))
    cmap = container_map(c["template_id"])
    items = check_items(c)
    for it in items:
        it["top"] = top_of(cmap, it["container_id"])
        it["pfad"] = path_of(cmap, it["container_id"])[1:]
    used = {it["top"] for it in items}
    tops = [{"id": k, "name": v["name"], "art": v["art"], "mobil": v["mobil"], "standort": v["standort"]}
            for k, v in cmap.items() if v["parent_id"] is None and k in used]
    return jsonify(check=c, template=tpl, tops=tops, items=items, typen=typen_info()[0], grenze=verfall_grenze(c["art"]).isoformat(), art_name=CHECK_ARTEN.get(c["art"], "Monatscheck"),
                   **state_of(cid))


@app.get("/api/check/<int:cid>/state")
def api_state(cid):
    return jsonify(state_of(cid))


@app.post("/api/check/<int:cid>/result")
def api_result(cid):
    c = get_check(cid)
    d = request.get_json(force=True)
    if c["status"] != "offen":
        return jsonify(error="Der Check ist bereits abgeschlossen."), 409
    status = d.get("status")
    if status not in STATUS:
        return jsonify(error="Unbekannter Status"), 400
    item = q1("SELECT i.*, a.groessen FROM item i JOIN artikel a ON a.id=i.artikel_id WHERE i.id=? AND i.template_id IN (?,?)",
              (d.get("item_id"), c["template_id"], gem_id()))
    if not item:
        abort(404)
    gr_all = sizes(item["groessen"])
    gr = d.get("groesse") or []
    gr = sizes(gr) if isinstance(gr, str) else [str(x).strip() for x in gr if str(x).strip()]
    gr = [x for x in gr_all if x in gr]  # nur gültige, in der Reihenfolge des Artikels
    if status in ("fehlt", "zu_wenig", "abgelaufen", "defekt") and gr_all and not gr:
        return jsonify(error="Bitte die betroffene Größe wählen."), 400
    if status not in ("fehlt", "zu_wenig", "abgelaufen", "defekt"):
        gr = []
    vd = (d.get("verfall_datum") or "").strip()
    if status == "ok" and item["verfall"] and not vd:
        return jsonify(error="Bitte das Verfallsdatum eintragen (kürzestes Datum der vorhandenen Packungen)."), 400
    if vd:
        try:
            dt = datetime.date.fromisoformat(vd)
        except ValueError:
            return jsonify(error="Ungültiges Datum"), 400
        if status == "ok" and dt <= verfall_grenze(c["art"]):
            status = "abgelaufen"
    ist = d.get("ist")
    ist = int(ist) if str(ist or "").strip().lstrip("-").isdigit() else None
    ex("INSERT INTO result(check_id,item_id,status,ist,verfall_datum,messwert,bemerkung,bearbeiter,updated_at,groesse)"
       " VALUES(?,?,?,?,?,?,?,?,?,?) ON CONFLICT(check_id,item_id) DO UPDATE SET status=excluded.status, ist=excluded.ist,"
       " verfall_datum=excluded.verfall_datum, messwert=excluded.messwert, bemerkung=excluded.bemerkung,"
       " bearbeiter=excluded.bearbeiter, updated_at=excluded.updated_at, groesse=excluded.groesse",
       (cid, item["id"], status, ist, vd, (d.get("messwert") or "").strip(), (d.get("bemerkung") or "").strip(),
        auth_name(), now(), ", ".join(gr)))
    return jsonify(result=q1("SELECT * FROM result WHERE check_id=? AND item_id=?", (cid, item["id"])))


@app.delete("/api/check/<int:cid>/result/<int:iid>")
def api_result_delete(cid, iid):
    if get_check(cid)["status"] == "offen":
        ex("DELETE FROM result WHERE check_id=? AND item_id=?", (cid, iid))
    return jsonify(ok=True)


@app.post("/api/check/<int:cid>/claim")
def api_claim(cid):
    get_check(cid)
    d = request.get_json(force=True)
    if d.get("state") == "frei":
        ex("DELETE FROM claim WHERE check_id=? AND container_id=?", (cid, d["container_id"]))
    else:
        ex("INSERT INTO claim(check_id,container_id,bearbeiter,state,updated_at) VALUES(?,?,?,?,?)"
           " ON CONFLICT(check_id,container_id) DO UPDATE SET bearbeiter=excluded.bearbeiter, state=excluded.state,"
           " updated_at=excluded.updated_at",
           (cid, d["container_id"], auth_name(), d.get("state", "in_arbeit"), now()))
    return jsonify(ok=True)


@app.post("/api/check/<int:cid>/finish")
def api_finish(cid):
    get_check(cid)
    d = request.get_json(force=True)
    ex("UPDATE chk SET status='abgeschlossen', abgeschlossen_von=? WHERE id=?", (auth_name(), cid))
    return jsonify(ok=True)


@app.delete("/api/check/<int:cid>")
def api_check_delete(cid):
    """Nur Administrator: Check samt Ergebnissen, Auffüllungen, Bereichs-Übernahmen und gemeldeten Fehlern löschen."""
    get_check(cid)
    for t in ("result", "claim", "refill", "fehler", "fehler_status"):
        ex("DELETE FROM %s WHERE check_id=?" % t, (cid,))
    ex("DELETE FROM chk WHERE id=?", (cid,))
    return jsonify(ok=True)


@app.post("/api/check/<int:cid>/reopen")
def api_reopen(cid):
    get_check(cid)
    ex("UPDATE chk SET status='offen' WHERE id=?", (cid,))
    return jsonify(ok=True)


# ------------------------------------------------------------------ API: Nachfüllen / Bestellung

def mangel_lines(cid):
    c = get_check(cid)
    cmap = container_map(c["template_id"])
    results = {r["item_id"]: r for r in q("SELECT * FROM result WHERE check_id=?", (cid,))}
    refills = {r["item_id"]: r for r in q("SELECT * FROM refill WHERE check_id=?", (cid,))}
    out = []
    klist = kat_liste()
    first_liste = (nachlisten() or [{"name": "Allgemein"}])[0]["name"]
    for it in check_items(c):
        r = results.get(it["id"])
        if not r:
            continue
        need = need_of(it, r)
        if need <= 0:
            continue
        rf = refills.get(it["id"], {"menge": 0, "status": "offen", "bestellt": 0, "bestellt_von": None, "bestellt_am": None})
        top = it["container_id"]
        while cmap[top]["parent_id"]:
            top = cmap[top]["parent_id"]
        rest = max(0, need - rf["menge"]) if rf["status"] != "offen" else 0
        gname = it["name"] + (" (%s)" % r["groesse"] if r["groesse"] else "")
        out.append(dict(item_id=it["id"], name=gname, artikel=it["name"], groesse=r["groesse"] or "", kategorie=it["kategorie"],
                        liste=klist.get(it["kategorie"], first_liste),
                        ort=" › ".join(path_of(cmap, it["container_id"])), mangel=r["status"], ist=r["ist"],
                        verfall_datum=r["verfall_datum"], bemerkung=r["bemerkung"], need=need, menge=rf["menge"],
                        refill_status=rf["status"], rest=rest, bestellt=rf["bestellt"],
                        bestellt_von=rf["bestellt_von"], bestellt_am=rf["bestellt_am"], top_id=top))
    out.sort(key=lambda x: (x["liste"], x["ort"], x["name"]))
    return out


def resteliste(cid, liste_id):
    """Resteliste (Bestellung/Fehlmeldung) einer Nachfüllliste für ein Fahrzeug: Metadaten + Zeilen."""
    c = get_check(cid)
    li = q1("SELECT id, name, entnahme, titel FROM nachliste WHERE id=?", (liste_id,))
    if not li:
        abort(404)
    art = {r["name"]: r for r in q("SELECT * FROM artikel")}
    rows = []
    done = None
    for ln in mangel_lines(cid):
        if ln["liste"] != li["name"] or ln["rest"] <= 0:
            continue
        a = art.get(ln["artikel"], {})
        rows.append(dict(name=ln["name"], menge=ln["rest"], bestellnr=a.get("bestellnr") or ""))
        if ln["bestellt"] and ln["bestellt_von"]:
            done = (ln["bestellt_von"], (ln["bestellt_am"] or "")[:16].replace("T", " "))
    meta = dict(titel=li["titel"] or li["name"], liste=li["name"], entnahme=li["entnahme"], rufname=c["rufname"],
                kennzeichen=c["kennzeichen"], wache=c["wache"] or "", datum=c["datum"],
                art_name=CHECK_ARTEN.get(c["art"], "Monatscheck"), offen=c["status"] == "offen",
                erstellt=datetime.datetime.now().strftime("%d.%m.%Y %H:%M"), von=auth_name(), weitergegeben=done)
    return meta, rows


@app.route("/check/<int:cid>/resteliste")
def resteliste_page(cid):
    meta, rows = resteliste(cid, request.args.get("liste", type=int) or 0)
    return render_template_string(RESTE_PAGE, m=meta, rows=rows)


def resteliste_pdf_bytes(meta, rows):
    import io
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    ss = getSampleStyleSheet()
    h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=18, spaceAfter=4)
    nrm = ParagraphStyle("n", parent=ss["Normal"], fontSize=11, leading=14)
    sm = ParagraphStyle("s", parent=ss["Normal"], fontSize=9, leading=12, textColor=colors.HexColor("#555555"))
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                            title="%s – %s" % (meta["titel"], meta["kennzeichen"]))
    esc = lambda t: (t or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    el = [Paragraph(esc(meta["titel"]), h1),
          Paragraph("<b>Fahrzeug:</b> %s · %s &nbsp;&nbsp; <b>Wache:</b> %s" % (esc(meta["rufname"]), esc(meta["kennzeichen"]), esc(meta["wache"])), nrm),
          Paragraph("<b>Check:</b> %s vom %s%s" % (esc(meta["art_name"]), esc(meta["datum"]),
                    " (noch nicht abgeschlossen)" if meta["offen"] else ""), nrm)]
    if meta["entnahme"]:
        el.append(Paragraph("<b>Entnahme aus:</b> %s" % esc(meta["entnahme"]), nrm))
    el.append(Spacer(1, 6 * mm))
    if rows:
        data = [["Material", "Menge", "Bestellnr."]] + [[Paragraph(esc(r["name"]), nrm), str(r["menge"]), esc(r["bestellnr"])] for r in rows]
        t = Table(data, colWidths=[110 * mm, 20 * mm, 44 * mm], repeatRows=1)
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef5")), ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                               ("FONTSIZE", (0, 0), (-1, -1), 11), ("ALIGN", (1, 0), (1, -1), "CENTER"),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#999999")),
                               ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        el.append(t)
    else:
        el.append(Paragraph("Nichts zu bestellen.", nrm))
    el.append(Spacer(1, 10 * mm))
    if meta["weitergegeben"]:
        el.append(Paragraph("Weitergegeben/bestellt von %s am %s" % (esc(meta["weitergegeben"][0]), esc(meta["weitergegeben"][1])), nrm))
    else:
        el.append(Paragraph("Weitergegeben an: ______________________ &nbsp; am: ____________ &nbsp; Name: ______________________", nrm))
    el.append(Spacer(1, 6 * mm))
    el.append(Paragraph("Erstellt am %s von %s · Fahrzeugcheck %s" % (esc(meta["erstellt"]), esc(meta["von"]), esc(version.VERSION)), sm))
    doc.build(el)
    return buf.getvalue()


def resteliste_dateiname(meta):
    return "Resteliste_%s_%s.pdf" % (meta["kennzeichen"].replace(" ", "").replace("/", "-"), meta["datum"])


@app.route("/check/<int:cid>/resteliste.pdf")
def resteliste_pdf(cid):
    from flask import Response
    meta, rows = resteliste(cid, request.args.get("liste", type=int) or 0)
    return Response(resteliste_pdf_bytes(meta, rows), mimetype="application/pdf",
                    headers={"Content-Disposition": 'inline; filename="%s"' % resteliste_dateiname(meta)})


@app.post("/api/check/<int:cid>/resteliste/mail")
def api_resteliste_mail(cid):
    """Resteliste einer Nachfüllliste als PDF an die hinterlegten Empfänger senden und als weitergegeben markieren."""
    lid = request.get_json(force=True).get("liste") or 0
    li = q1("SELECT * FROM nachliste WHERE id=?", (lid,))
    if not li:
        abort(404)
    an, _ = mailer.parse_addrs(li["mail_an"])
    meta, rows = resteliste(cid, lid)
    if not rows:
        return jsonify(error="Es gibt nichts zu bestellen."), 400
    text = "%s\nFahrzeug: %s · %s (%s)\n%s vom %s\n\n%s\n\nGesendet von %s über den Fahrzeugcheck." % (
        meta["titel"], meta["rufname"], meta["kennzeichen"], meta["wache"], meta["art_name"], meta["datum"],
        "\n".join("%s × %s%s" % (r["menge"], r["name"], " (Best.-Nr. %s)" % r["bestellnr"] if r["bestellnr"] else "") for r in rows),
        auth_name())
    try:
        mailer.send(smtp_cfg(), an, "%s – %s – %s" % (meta["titel"], meta["kennzeichen"], meta["datum"]), text,
                    [(resteliste_dateiname(meta), resteliste_pdf_bytes(meta, rows), "application/pdf")])
    except RuntimeError as e:
        return jsonify(error=str(e)), 502
    for ln in mangel_lines(cid):
        if ln["liste"] == li["name"] and ln["rest"] > 0 and not ln["bestellt"]:
            ex("UPDATE refill SET bestellt=1, bestellt_von=?, bestellt_am=? WHERE check_id=? AND item_id=?",
               (auth_name(), now(), cid, ln["item_id"]))
    return jsonify(ok=True, an=an)


def _de(d):
    try:
        return datetime.date.fromisoformat(d).strftime("%d.%m.%Y")
    except (TypeError, ValueError):
        return d or ""


@app.route("/check/<int:cid>/protokoll.pdf")
def protokoll_pdf(cid):
    """Prüfprotokoll des digitalen Checks (Nachweis fürs Archiv)."""
    import pdfprotokoll
    from flask import Response
    c = get_check(cid)
    tpl = q1("SELECT * FROM template WHERE id=?", (c["template_id"],)) or {}
    cmap = container_map(c["template_id"])
    results = {r["item_id"]: r for r in q("SELECT * FROM result WHERE check_id=?", (cid,))}
    claims = {r["container_id"]: r for r in q("SELECT * FROM claim WHERE check_id=?", (cid,))}
    items = check_items(c)
    have = {i["id"] for i in items}
    for e in q("SELECT i.*, a.name, a.kategorie, a.groessen FROM item i JOIN artikel a ON a.id=i.artikel_id WHERE i.template_id IN (?,?) AND i.aktiv=0", (c["template_id"], gem_id())):
        if e["id"] in results and e["id"] not in have:
            e["inaktiv"] = True
            items.append(e)
    items.sort(key=lambda i: (i["sort"] if i["sort"] is not None else 0, i["id"]))
    by_top = {}
    for it in items:
        by_top.setdefault(top_of(cmap, it["container_id"]), []).append(it)
    bereiche = []
    for tid, top in cmap.items():
        if top["parent_id"] is not None or tid not in by_top:
            continue
        rows = []
        for it in by_top[tid]:
            r = results.get(it["id"]) or {}
            rows.append(dict(pfad=" › ".join(path_of(cmap, it["container_id"])[1:]), name=it["name"] + (" (%s)" % r["groesse"] if r.get("groesse") else ""), soll=it["soll"], status=r.get("status"),
                             ist=r.get("ist"), verfall=_de(r.get("verfall_datum")), messwert=r.get("messwert"), bemerkung=r.get("bemerkung"),
                             inaktiv=bool(it.get("inaktiv"))))
        bereiche.append(dict(name=top["name"], art=top["art"], standort=top["standort"] if top["mobil"] else "", claim=claims.get(tid), rows=rows))
    allrows = [r for b in bereiche for r in b["rows"]]
    cnt = lambda st: sum(1 for r in allrows if r["status"] == st)
    summary = dict(gesamt=len(allrows), ok=cnt("ok"), na=cnt("na"), offen=sum(1 for r in allrows if r["status"] is None),
                   fehlt=cnt("fehlt"), zu_wenig=cnt("zu_wenig"), abgelaufen=cnt("abgelaufen"), defekt=cnt("defekt"))
    summary["mangel"] = summary["fehlt"] + summary["zu_wenig"] + summary["abgelaufen"] + summary["defekt"]
    ma = add_mitarbeiter([dict(c)])[0]["mitarbeiter"]
    meta = dict(id=cid, art_name=CHECK_ARTEN.get(c["art"], "Monatscheck"), typ_name=typen_info()[0].get(c["typ"], c["typ"]),
                baureihe=tpl.get("name", ""), soll_version=c["template_version"] or "", rufname=c["rufname"], kennzeichen=c["kennzeichen"],
                wache=c["wache"] or "", datum=_de(c["datum"]), mitarbeiter=ma, status=c["status"], abgeschlossen_von=c["abgeschlossen_von"] or "",
                grenze=_de(verfall_grenze(c["art"]).isoformat()), erstellt=datetime.datetime.now().strftime("%d.%m.%Y %H:%M"),
                app_version=version.VERSION)
    pdf = pdfprotokoll.render(meta, bereiche, summary, mangel_lines(cid), q("SELECT * FROM fehler WHERE check_id=? ORDER BY id", (cid,)))
    fn = "Pruefprotokoll_%s_%s.pdf" % (c["kennzeichen"].replace(" ", "").replace("/", "-"), c["datum"])
    return Response(pdf, mimetype="application/pdf", headers={"Content-Disposition": 'inline; filename="%s"' % fn})


@app.get("/api/check/<int:cid>/mangel")
def api_mangel(cid):
    c = get_check(cid)
    cmap = container_map(c["template_id"])
    tops = [dict(id=v["id"], name=v["name"]) for v in cmap.values() if not v["parent_id"]]
    return jsonify(check=c, lines=mangel_lines(cid), listen=nachlisten(), tops=tops, mail_ok=mailer.ready(smtp_cfg()),
                   art_name=CHECK_ARTEN.get(c["art"], "Monatscheck"))


@app.post("/api/check/<int:cid>/refill")
def api_refill(cid):
    get_check(cid)
    d = request.get_json(force=True)
    st = d.get("status")
    if st not in ("offen", "aufgefuellt", "nicht_verfuegbar"):
        return jsonify(error="Unbekannter Status"), 400
    menge = int(d.get("menge") or 0) if st == "aufgefuellt" else 0
    ex("INSERT INTO refill(check_id,item_id,menge,status,bearbeiter,updated_at) VALUES(?,?,?,?,?,?)"
       " ON CONFLICT(check_id,item_id) DO UPDATE SET menge=excluded.menge, status=excluded.status,"
       " bearbeiter=excluded.bearbeiter, updated_at=excluded.updated_at, bestellt=0, bestellt_von=NULL, bestellt_am=NULL",
       (cid, d["item_id"], menge, st, auth_name(), now()))
    return jsonify(ok=True)


@app.post("/api/check/<int:cid>/bestellt")
def api_check_ordered(cid):
    """Mitarbeiter gibt die Resteliste einer Nachfüllliste für dieses Fahrzeug weiter (bzw. nimmt das zurück)."""
    get_check(cid)
    d = request.get_json(force=True)
    liste = d.get("liste")
    undo = bool(d.get("undo"))
    for ln in mangel_lines(cid):
        if ln["liste"] != liste or ln["rest"] <= 0:
            continue
        if undo:
            ex("UPDATE refill SET bestellt=0, bestellt_von=NULL, bestellt_am=NULL WHERE check_id=? AND item_id=?", (cid, ln["item_id"]))
        elif not ln["bestellt"]:
            ex("UPDATE refill SET bestellt=1, bestellt_von=?, bestellt_am=? WHERE check_id=? AND item_id=?",
               (auth_name(), now(), cid, ln["item_id"]))
    return jsonify(ok=True)


@app.get("/api/bestellung")
def api_order():
    lines = []
    for c in q("SELECT id, kennzeichen, rufname, datum FROM chk WHERE status='abgeschlossen' ORDER BY id"):
        for ln in mangel_lines(c["id"]):
            if ln["rest"] > 0 and not ln["bestellt"]:
                ln.update(check_id=c["id"], kennzeichen=c["kennzeichen"], rufname=c["rufname"], datum=c["datum"])
                lines.append(ln)
    agg = {}
    for ln in lines:
        a = agg.setdefault((ln["liste"], ln["name"]), dict(name=ln["name"], artikel=ln["artikel"], liste=ln["liste"], kategorie=ln["kategorie"],
                                                         menge=0, fahrzeuge=[], keys=[]))
        a["menge"] += ln["rest"]
        a["fahrzeuge"].append("%s (%s)" % (ln["kennzeichen"], ln["rest"]))
        a["keys"].append([ln["check_id"], ln["item_id"]])
    art = {r["name"]: r for r in q("SELECT * FROM artikel")}
    res = sorted(agg.values(), key=lambda x: (x["liste"], x["name"]))
    for r in res:
        r["bestellnr"] = art.get(r["artikel"], {}).get("bestellnr", "")
    return jsonify(lines=res, listen=nachlisten())


@app.post("/api/bestellung/bestellt")
def api_ordered():
    d = request.get_json(force=True)
    for cid, iid in d.get("keys", []):
        ex("UPDATE refill SET bestellt=1, bestellt_von=?, bestellt_am=? WHERE check_id=? AND item_id=?",
           (auth_name(), now(), cid, iid))
    return jsonify(ok=True)


# ------------------------------------------------------------------ API: Fehlerübersicht

FEHLER_STATUS = ("offen", "angesprochen", "erledigt")
MANGEL_ARTEN = ("defekt", "fehlt", "zu_wenig", "abgelaufen")


@app.route("/fehler")
def fehler_page():
    return render_template_string(FEHLER_PAGE)


@app.post("/api/check/<int:cid>/fehler")
def api_fehler_add(cid):
    c = get_check(cid)
    t = (request.get_json(force=True).get("text") or "").strip()
    if not t:
        return jsonify(error="Bitte den Fehler beschreiben."), 400
    ex("INSERT INTO fehler(check_id,kennzeichen,rufname,wache_id,text,gemeldet_von,erstellt) VALUES(?,?,?,?,?,?,?)",
       (cid, c["kennzeichen"], c["rufname"], c["wache_id"], t, auth_name(), now()))
    return jsonify(ok=True)


@app.get("/api/check/<int:cid>/fehler")
def api_fehler_check(cid):
    get_check(cid)
    return jsonify(fehler=q("SELECT id, text, gemeldet_von, erstellt, status FROM fehler WHERE check_id=? ORDER BY id", (cid,)))


@app.get("/api/fehler")
def api_fehler():
    out = []
    for f in q("SELECT f.*, w.name AS wache FROM fehler f LEFT JOIN wache w ON w.id=f.wache_id ORDER BY f.id DESC"):
        out.append(dict(key="f:%d" % f["id"], art="fahrzeug", titel="Fehler am Fahrzeug", text=f["text"], ort="",
                        kennzeichen=f["kennzeichen"], rufname=f["rufname"], wache=f["wache"] or "", check_id=f["check_id"],
                        von=f["gemeldet_von"], datum=(f["erstellt"] or "")[:10], status=f["status"] or "offen",
                        status_von=f["status_von"] or "", status_am=(f["status_am"] or "")[:16],
                        qm=bool(f["qm"]), qm_von=f["qm_von"] or "", qm_am=(f["qm_am"] or "")[:16]))
    cmaps = {}
    rows = q("SELECT r.*, c.kennzeichen, c.rufname, c.datum, c.template_id, w.name AS wache, i.container_id, a.name, "
             "i.pruefart, a.groessen, s.status AS fstatus, s.status_von, s.status_am, s.qm, s.qm_von, s.qm_am FROM result r JOIN chk c ON c.id=r.check_id "
             "JOIN item i ON i.id=r.item_id JOIN artikel a ON a.id=i.artikel_id LEFT JOIN wache w ON w.id=c.wache_id "
             "LEFT JOIN fehler_status s ON s.check_id=r.check_id AND s.item_id=r.item_id "
             "WHERE r.status IN ('defekt','fehlt','zu_wenig','abgelaufen') ORDER BY r.check_id DESC")
    for r in rows:
        cm = cmaps.setdefault(r["template_id"], container_map(r["template_id"]))
        extra = []
        if r["status"] == "zu_wenig" and r["ist"] is not None:
            extra.append("vorhanden: %s" % r["ist"])
        if r["verfall_datum"]:
            extra.append("Verfall %s" % r["verfall_datum"])
        if r["bemerkung"]:
            extra.append("„%s“" % r["bemerkung"])
        out.append(dict(key="c:%d:%d" % (r["check_id"], r["item_id"]), art=r["status"], geraet=r["pruefart"] in GERAET_ARTEN,
                        titel=r["name"] + (" (%s)" % r["groesse"] if r["groesse"] else ""), text=" · ".join(extra),
                        ort=" › ".join(path_of(cm, r["container_id"])) if r["container_id"] in cm else "",
                        kennzeichen=r["kennzeichen"], rufname=r["rufname"], wache=r["wache"] or "", check_id=r["check_id"],
                        von=r["bearbeiter"] or "", datum=r["datum"] or "", status=r["fstatus"] or "offen",
                        status_von=r["status_von"] or "", status_am=(r["status_am"] or "")[:16],
                        qm=bool(r["qm"]), qm_von=r["qm_von"] or "", qm_am=(r["qm_am"] or "")[:16]))
    return jsonify(fehler=out)


def fehler_update(key, **felder):
    """Setzt Felder (status/qm samt Bearbeiter und Zeit) an einem freien Fehler oder einem Checklisten-Mangel."""
    p = str(key or "").split(":")
    sets = ", ".join("%s=?" % k for k in felder)
    vals = list(felder.values())
    if p[0] == "f" and len(p) == 2 and p[1].isdigit():
        ex("UPDATE fehler SET %s WHERE id=?" % sets, vals + [int(p[1])])
    elif p[0] == "c" and len(p) == 3 and p[1].isdigit() and p[2].isdigit():
        ex("INSERT OR IGNORE INTO fehler_status(check_id,item_id) VALUES(?,?)", (int(p[1]), int(p[2])))
        ex("UPDATE fehler_status SET %s WHERE check_id=? AND item_id=?" % sets, vals + [int(p[1]), int(p[2])])
    else:
        return False
    return True


@app.post("/api/fehler/status")
def api_fehler_status():
    d = request.get_json(force=True)
    if d.get("status") not in FEHLER_STATUS:
        return jsonify(error="Unbekannter Status"), 400
    if not fehler_update(d.get("key"), status=d["status"], status_von=auth_name(), status_am=now()):
        return jsonify(error="Unbekannter Eintrag"), 400
    return jsonify(ok=True)


@app.post("/api/fehler/qm")
def api_fehler_qm():
    d = request.get_json(force=True)
    on = 1 if d.get("qm") else 0
    if not fehler_update(d.get("key"), qm=on, qm_von=auth_name() if on else "", qm_am=now() if on else ""):
        return jsonify(error="Unbekannter Eintrag"), 400
    return jsonify(ok=True)


# ------------------------------------------------------------------ API: Admin

@app.get("/api/admin")
def api_admin():
    gem_id()
    tpl = tpl_sorted(q("SELECT * FROM template"))
    out = []
    for t in tpl:
        cmap = container_map(t["id"], False)
        items = q("SELECT i.*, a.name, a.kategorie, a.bestellnr FROM item i JOIN artikel a ON a.id=i.artikel_id "
                  "WHERE i.template_id=? AND i.aktiv=1 ORDER BY i.sort", (t["id"],))
        conts = [dict(c, pfad=" › ".join(path_of(cmap, c["id"]))) for c in cmap.values()]
        out.append(dict(template=t, containers=conts, items=items))
    return jsonify(templates=out, wachen=q("SELECT * FROM wache ORDER BY CASE WHEN sort IS NULL THEN 1 ELSE 0 END, sort, name"),
                   rufnamen=q("SELECT r.*, (SELECT COUNT(*) FROM chk c WHERE c.rufname=r.name) AS n_checks FROM rufname r ORDER BY r.name"),
                   kennzeichen=q("SELECT k.*, (SELECT COUNT(*) FROM chk c WHERE c.kennzeichen=k.kz) AS n_checks FROM kennzeichen k ORDER BY k.bauart, k.ersatz, k.kz"),
                   typen=typen_info()[0], typen_kurz=typen_info()[1], typen_name=typen_info()[3], bauart_name=typen_info()[2],
                   kategorien=q("SELECT k.*, (SELECT COUNT(*) FROM artikel a WHERE a.kategorie=k.name AND (a.id IN (SELECT artikel_id FROM item WHERE aktiv=1) OR a.id NOT IN (SELECT artikel_id FROM item))) AS n FROM kategorie k ORDER BY COALESCE(k.sort, 1000 + k.id), k.id"),
                   nachlisten=[dict(l, n=(q1("SELECT COUNT(*) AS n FROM kategorie WHERE liste=?", (l["name"],)) or {"n": 0})["n"]) for l in nachlisten()],
                   artikel_alle=q("SELECT id, name, kategorie, bestellnr, geraet, groessen FROM artikel WHERE " + SICHTBAR),
                   verfall_vorlauf=int(get_setting("verfall_vorlauf", "1")),
                   verfall_vorlauf_quartal=int(get_setting("verfall_vorlauf_quartal", "3")),
                   smtp=(lambda c: dict(host=c["host"], port=c["port"], sec=c["sec"], user=c["user"], von=c["von"], name=c["name"],
                                        pw_gesetzt=bool(c["pw"])))(smtp_cfg()) if (g.get("user") or {}).get("rolle") == "admin" else None)


@app.post("/api/admin/wache")
def api_wache_add():
    n = (request.get_json(force=True).get("name") or "").strip()
    if n:
        db().execute("INSERT OR IGNORE INTO wache(name) VALUES(?)", (n,))
        db().commit()
    return jsonify(ok=True)


@app.patch("/api/admin/wache/<int:wid>")
def api_wache_patch(wid):
    n = (request.get_json(force=True).get("name") or "").strip()
    if not n:
        return jsonify(error="Der Name darf nicht leer sein."), 400
    if q1("SELECT 1 AS x FROM wache WHERE lower(name)=lower(?) AND id<>?", (n, wid)):
        return jsonify(error="Diese Rettungswache gibt es bereits."), 409
    ex("UPDATE wache SET name=? WHERE id=?", (n, wid))
    return jsonify(ok=True)


def _set_order(table, ids):
    have = [r["id"] for r in q("SELECT id FROM %s" % table)]
    if sorted(ids) != sorted(have):
        return jsonify(error="Ungültige Reihenfolge."), 400
    for i, rid in enumerate(ids):
        db().execute("UPDATE %s SET sort=? WHERE id=?" % table, (i, rid))
    db().commit()
    return jsonify(ok=True)


@app.post("/api/admin/baureihe-reihenfolge")
def api_tpl_order():
    order = [int(x) for x in (request.get_json(force=True).get("order") or [])]
    have = [r["id"] for r in q("SELECT id FROM template WHERE COALESCE(gemeinsam,0)=0")]
    if sorted(order) != sorted(have):
        return jsonify(error="Ungültige Reihenfolge."), 400
    for i, rid in enumerate(order):
        db().execute("UPDATE template SET sort=? WHERE id=?", (i, rid))
    db().commit()
    return jsonify(ok=True)


@app.post("/api/admin/wache-reihenfolge")
def api_wache_order():
    return _set_order("wache", [int(x) for x in (request.get_json(force=True).get("order") or [])])


@app.post("/api/admin/kategorie-reihenfolge")
def api_kat_order():
    return _set_order("kategorie", [int(x) for x in (request.get_json(force=True).get("order") or [])])


@app.post("/api/admin/fahrzeugtyp-reihenfolge")
def api_typ_order():
    order = request.get_json(force=True).get("order") or []
    if sorted(order) != sorted(TYP_DEFAULT):
        return jsonify(error="Ungültige Reihenfolge."), 400
    info = typen_info()
    for i, k in enumerate(order):
        n = info[3][k]
        ex("INSERT INTO fahrzeugtyp(key,name,kurz,sort) VALUES(?,?,?,?) ON CONFLICT(key) DO UPDATE SET sort=excluded.sort", (k, n, info[1][k], i))
    return jsonify(ok=True)


@app.patch("/api/admin/fahrzeugtyp/<key>")
def api_typ_patch(key):
    if key not in TYP_DEFAULT:
        abort(404)
    d = request.get_json(force=True)
    n, kz = (d.get("name") or "").strip(), (d.get("kurz") or "").strip()
    if not n or not kz:
        return jsonify(error="Bezeichnung und Kürzel dürfen nicht leer sein."), 400
    if any(k != key and v == kz for k, v in typen_info()[1].items()):
        return jsonify(error="Dieses Kürzel wird bereits für einen anderen Fahrzeugtyp verwendet."), 409
    ex("INSERT INTO fahrzeugtyp(key,name,kurz,sort) VALUES(?,?,?,?) ON CONFLICT(key) DO UPDATE SET name=excluded.name, kurz=excluded.kurz",
       (key, n, kz, list(typen_info()[0]).index(key)))
    return jsonify(ok=True)


@app.delete("/api/admin/wache/<int:wid>")
def api_wache_del(wid):
    if q1("SELECT 1 AS x FROM chk WHERE wache_id=?", (wid,)):
        return jsonify(error="Die Wache wird in vorhandenen Checks verwendet und kann nicht gelöscht werden."), 409
    ex("DELETE FROM wache WHERE id=?", (wid,))
    return jsonify(ok=True)


@app.post("/api/admin/rufname")
def api_rn_add():
    d = request.get_json(force=True)
    return jsonify(id=ex("INSERT INTO rufname(name,typ,wache_id) VALUES(?,?,?)",
                         ((d.get("name") or "").strip(), d.get("typ") or "ktw", d.get("wache_id") or None)))


@app.patch("/api/admin/rufname/<int:rid>")
def api_rn_patch(rid):
    d = request.get_json(force=True)
    for k in ("name", "typ", "wache_id", "regel_kz_id", "aktiv"):
        if k in d:
            v = d[k]
            v = (v or "").strip() if k == "name" else (1 if v else 0) if k == "aktiv" else (v or None)
            ex("UPDATE rufname SET %s=? WHERE id=?" % k, (v, rid))
    return jsonify(ok=True)


@app.delete("/api/admin/rufname/<int:rid>")
def api_rn_del(rid):
    ex("DELETE FROM rufname WHERE id=?", (rid,))
    return jsonify(ok=True)


@app.post("/api/admin/kennzeichen")
def api_kz_add():
    d = request.get_json(force=True)
    return jsonify(id=ex("INSERT INTO kennzeichen(kz,bauart,ersatz,template_id) VALUES(?,?,?,?)",
                         ((d.get("kz") or "").strip().upper(), d.get("bauart") or "ktw", 1 if d.get("ersatz") else 0,
                          d.get("template_id") or None)))


@app.patch("/api/admin/kennzeichen/<int:kid>")
def api_kz_patch(kid):
    d = request.get_json(force=True)
    for k in ("kz", "bauart", "ersatz", "aktiv", "template_id"):
        if k in d:
            v = d[k]
            v = (v or "").strip().upper() if k == "kz" else (1 if v else 0) if k in ("aktiv", "ersatz") else (v or None) if k == "template_id" else v
            ex("UPDATE kennzeichen SET %s=? WHERE id=?" % k, (v, kid))
    return jsonify(ok=True)


@app.delete("/api/admin/kennzeichen/<int:kid>")
def api_kz_del(kid):
    ex("DELETE FROM kennzeichen WHERE id=?", (kid,))
    ex("UPDATE rufname SET regel_kz_id=NULL WHERE regel_kz_id=?", (kid,))
    return jsonify(ok=True)


@app.post("/api/admin/kategorie")
def api_kat_add():
    n = (request.get_json(force=True).get("name") or "").strip()
    if not n:
        return jsonify(error="Bitte einen Namen angeben."), 400
    if q1("SELECT 1 AS x FROM kategorie WHERE lower(name)=lower(?)", (n,)):
        return jsonify(error="Diese Kategorie gibt es bereits."), 409
    ls = nachlisten()
    return jsonify(id=ex("INSERT INTO kategorie(name,liste) VALUES(?,?)", (n, ls[0]["name"] if ls else "Allgemein")))


@app.patch("/api/admin/kategorie/<int:kid>")
def api_kat_patch(kid):
    d = request.get_json(force=True)
    k = q1("SELECT * FROM kategorie WHERE id=?", (kid,))
    if not k:
        abort(404)
    if d.get("liste") and q1("SELECT 1 AS x FROM nachliste WHERE name=?", (d["liste"],)):
        ex("UPDATE kategorie SET liste=? WHERE id=?", (d["liste"], kid))
    n = (d.get("name") or "").strip()
    if n and n != k["name"]:
        if q1("SELECT 1 AS x FROM kategorie WHERE lower(name)=lower(?) AND id<>?", (n, kid)):
            return jsonify(error="Diese Kategorie gibt es bereits."), 409
        ex("UPDATE kategorie SET name=? WHERE id=?", (n, kid))
        ex("UPDATE artikel SET kategorie=? WHERE kategorie=?", (n, k["name"]))
    return jsonify(ok=True)


@app.delete("/api/admin/kategorie/<int:kid>")
def api_kat_del(kid):
    k = q1("SELECT * FROM kategorie WHERE id=?", (kid,))
    if not k:
        abort(404)
    if q1("SELECT 1 AS x FROM artikel WHERE kategorie=? AND " + SICHTBAR, (k["name"],)):
        return jsonify(error="Die Kategorie wird noch von Artikeln verwendet. Bitte zuerst die Artikel einer anderen Kategorie zuordnen."), 409
    rest = q1("SELECT name FROM kategorie WHERE id<>? ORDER BY COALESCE(sort, 1000 + id), id", (kid,))
    if not rest:
        return jsonify(error="Mindestens eine Kategorie muss bestehen bleiben."), 409
    # Stammsätze, die nur noch in alten Checks vorkommen, wandern in die erste verbleibende Kategorie
    ex("UPDATE artikel SET kategorie=? WHERE kategorie=?", (rest["name"], k["name"]))
    ex("DELETE FROM kategorie WHERE id=?", (kid,))
    return jsonify(ok=True)


@app.post("/api/admin/nachliste")
def api_nl_add():
    d = request.get_json(force=True)
    n = (d.get("name") or "").strip()
    if not n:
        return jsonify(error="Bitte einen Namen angeben."), 400
    if q1("SELECT 1 AS x FROM nachliste WHERE lower(name)=lower(?)", (n,)):
        return jsonify(error="Diese Nachfüllliste gibt es bereits."), 409
    mx = q1("SELECT COALESCE(MAX(sort), 0) AS m FROM nachliste")["m"]
    return jsonify(id=ex("INSERT INTO nachliste(name,entnahme,titel,sort) VALUES(?,?,?,?)",
                         (n, (d.get("entnahme") or "").strip(), (d.get("titel") or "").strip() or "Bestellung " + n, mx + 1)))


@app.patch("/api/admin/nachliste/<int:lid>")
def api_nl_patch(lid):
    d = request.get_json(force=True)
    l = q1("SELECT * FROM nachliste WHERE id=?", (lid,))
    if not l:
        abort(404)
    if "mail_an" in d:
        gut, schlecht = mailer.parse_addrs(d["mail_an"])
        if schlecht:
            return jsonify(error="Ungültige E-Mail-Adresse: %s" % ", ".join(schlecht)), 400
        ex("UPDATE nachliste SET mail_an=? WHERE id=?", ("; ".join(gut), lid))
    for f in ("entnahme", "titel"):
        if f in d:
            ex("UPDATE nachliste SET %s=? WHERE id=?" % f, ((d[f] or "").strip(), lid))
    n = (d.get("name") or "").strip()
    if n and n != l["name"]:
        if q1("SELECT 1 AS x FROM nachliste WHERE lower(name)=lower(?) AND id<>?", (n, lid)):
            return jsonify(error="Diese Nachfüllliste gibt es bereits."), 409
        ex("UPDATE nachliste SET name=? WHERE id=?", (n, lid))
        ex("UPDATE kategorie SET liste=? WHERE liste=?", (n, l["name"]))
    return jsonify(ok=True)


@app.delete("/api/admin/nachliste/<int:lid>")
def api_nl_del(lid):
    l = q1("SELECT * FROM nachliste WHERE id=?", (lid,))
    if not l:
        abort(404)
    if q1("SELECT 1 AS x FROM kategorie WHERE liste=?", (l["name"],)):
        return jsonify(error="Dieser Liste sind noch Kategorien zugeordnet. Bitte zuerst die Kategorien einer anderen Liste zuordnen."), 409
    if q1("SELECT COUNT(*) AS n FROM nachliste")["n"] <= 1:
        return jsonify(error="Mindestens eine Nachfüllliste muss bestehen bleiben."), 409
    ex("DELETE FROM nachliste WHERE id=?", (lid,))
    return jsonify(ok=True)


@app.post("/api/admin/nachliste-reihenfolge")
def api_nl_order():
    return _set_order("nachliste", [int(x) for x in (request.get_json(force=True).get("order") or [])])


def smtp_cfg():
    return dict(host=get_setting("smtp_host", ""), port=get_setting("smtp_port", "587"), sec=get_setting("smtp_sec", "starttls"),
                user=get_setting("smtp_user", ""), pw=get_setting("smtp_pw", ""), von=get_setting("smtp_von", ""),
                name=get_setting("smtp_name", "Fahrzeugcheck"))


@app.post("/api/admin/smtp")
def api_smtp_save():
    d = request.get_json(force=True)
    host = (d.get("host") or "").strip()
    von = (d.get("von") or "").strip()
    try:
        port = int(d.get("port") or 587)
    except (TypeError, ValueError):
        return jsonify(error="Bitte eine gültige Portnummer angeben."), 400
    sec = d.get("sec") if d.get("sec") in ("starttls", "ssl", "none") else "starttls"
    if von and not mailer.MAIL_RE.match(von):
        return jsonify(error="Die Absenderadresse ist ungültig."), 400
    for k, v in (("smtp_host", host), ("smtp_port", str(port)), ("smtp_sec", sec), ("smtp_user", (d.get("user") or "").strip()),
                 ("smtp_von", von), ("smtp_name", (d.get("name") or "").strip() or "Fahrzeugcheck")):
        set_setting(k, v)
    if d.get("pw_clear"):
        set_setting("smtp_pw", "")
    elif d.get("pw"):
        set_setting("smtp_pw", d["pw"])
    return jsonify(ok=True)


@app.post("/api/admin/smtp-test")
def api_smtp_test():
    an, schlecht = mailer.parse_addrs((request.get_json(force=True).get("an") or ""))
    if schlecht or not an:
        return jsonify(error="Bitte eine gültige Empfängeradresse angeben."), 400
    try:
        mailer.send(smtp_cfg(), an, "Fahrzeugcheck – Testmail",
                    "Diese Testmail bestätigt, dass der E-Mail-Versand des Fahrzeugchecks funktioniert.\n\nGesendet von %s." % auth_name())
    except RuntimeError as e:
        return jsonify(error=str(e)), 502
    return jsonify(ok=True)


@app.post("/api/admin/setting")
def api_setting():
    d = request.get_json(force=True)
    if d.get("key") in ("verfall_vorlauf", "verfall_vorlauf_quartal"):
        try:
            v = max(0, min(12 if d["key"].endswith("quartal") else 6, int(d.get("value", 1))))
        except (TypeError, ValueError):
            return jsonify(error="Bitte eine Zahl angeben."), 400
        set_setting(d["key"], str(v))
    return jsonify(ok=True)


@app.post("/api/admin/template")
def api_tpl_add():
    d = request.get_json(force=True)
    name = (d.get("name") or "").strip()
    typen = [t for t in (d.get("typen") or []) if t in TYP_DEFAULT]
    if not name or not typen:
        return jsonify(error="Bitte Name der Baureihe und mindestens einen Fahrzeugtyp angeben."), 400
    if q1("SELECT 1 AS x FROM template WHERE lower(name)=lower(?)", (name,)):
        return jsonify(error="Diese Baureihe gibt es bereits."), 409
    src = q1("SELECT * FROM template WHERE id=?", (d.get("copy_from") or 0,))
    mx = q1("SELECT MAX(sort) AS m FROM template")["m"]
    benutzt = {r["farbe"] for r in q("SELECT farbe FROM template")}
    farbe = next((f for f in BAUREIHEN_FARBEN if f not in benutzt), BAUREIHEN_FARBEN[len(benutzt) % len(BAUREIHEN_FARBEN)])
    tid = ex("INSERT INTO template(name,typen,version,freigabe_von,freigabe_datum,hinweis,farbe,sort) VALUES(?,?,?,?,?,?,?,?)",
             (name, ",".join(typen), "Entwurf %s" % datetime.date.today().isoformat(), "", "",
              "Noch nicht freigegeben." + (" Kopie von %s." % src["name"] if src else ""), farbe, None if mx is None else mx + 1))
    if src:
        cmap, todo = {}, q("SELECT * FROM container WHERE template_id=? ORDER BY sort, id", (src["id"],))
        while todo:
            rest = []
            for c in todo:
                if c["parent_id"] and c["parent_id"] not in cmap:
                    rest.append(c)
                    continue
                cmap[c["id"]] = db().execute(
                    "INSERT INTO container(template_id,parent_id,name,art,mobil,standort,sort) VALUES(?,?,?,?,?,?,?)",
                    (tid, cmap.get(c["parent_id"]), c["name"], c["art"], c["mobil"], c["standort"], c["sort"])).lastrowid
            if len(rest) == len(todo):
                break
            todo = rest
        for i in q("SELECT * FROM item WHERE template_id=? AND aktiv=1 ORDER BY sort", (src["id"],)):
            g = _gilt_kopie(i["gueltig"], typen)
            db().execute("INSERT INTO item(template_id,container_id,artikel_id,soll,soll_art,pruefart,verfall,gueltig,optional,hinweis,sort)"
                         " VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                         (tid, cmap[i["container_id"]], i["artikel_id"], i["soll"], i["soll_art"], i["pruefart"], i["verfall"],
                          g, i["optional"], i["hinweis"], i["sort"]))
        db().commit()
    return jsonify(id=tid)


@app.delete("/api/admin/template/<int:tid>")
def api_tpl_del(tid):
    if q1("SELECT 1 AS x FROM template WHERE id=? AND gemeinsam=1", (tid,)):
        return jsonify(error="Die gemeinsame Fahrzeugprüfung kann nicht gelöscht werden."), 400
    if q1("SELECT 1 AS x FROM chk WHERE template_id=?", (tid,)):
        return jsonify(error="Mit dieser Baureihe wurden bereits Checks erfasst. Sie kann nicht gelöscht werden."), 409
    for t in ("item", "container"):
        db().execute("DELETE FROM %s WHERE template_id=?" % t, (tid,))
    db().execute("UPDATE kennzeichen SET template_id=NULL WHERE template_id=?", (tid,))
    db().execute("DELETE FROM template WHERE id=?", (tid,))
    db().commit()
    return jsonify(ok=True)


@app.post("/api/admin/container")
def api_container_add():
    d = request.get_json(force=True)
    name = (d.get("name") or "").strip()
    tid = d.get("template_id")
    if not name or not q1("SELECT 1 AS x FROM template WHERE id=?", (tid,)):
        return jsonify(error="Bitte einen Namen angeben."), 400
    par = d.get("parent_id") or None
    if par and not q1("SELECT 1 AS x FROM container WHERE id=? AND template_id=?", (par, tid)):
        return jsonify(error="Ungültiges übergeordnetes Behältnis."), 400
    srt = (q1("SELECT MAX(sort) AS m FROM container WHERE template_id=?", (tid,))["m"] or 0) + 1
    return jsonify(id=ex("INSERT INTO container(template_id,parent_id,name,art,mobil,standort,sort) VALUES(?,?,?,?,0,'',?)",
                         (tid, par, name, d.get("art") or ("Fach" if par else "Schrank"), srt)))


@app.post("/api/admin/container/<int:cid>/kopieren")
def api_container_copy(cid):
    """Behältnis samt Unterfächern und aktiven Positionen in eine Baureihe kopieren (auch in dieselbe).
    JSON: template_id (Ziel-Baureihe), parent_id (Ziel-Behältnis; leer = oberste Ebene)."""
    d = request.get_json(force=True)
    c = q1("SELECT * FROM container WHERE id=?", (cid,))
    tpl = q1("SELECT * FROM template WHERE id=?", (d.get("template_id") or 0,))
    if not c or not tpl:
        return jsonify(error="Ungültiges Ziel."), 400
    tid = tpl["id"]
    par = d.get("parent_id") or None
    if par and not q1("SELECT 1 AS x FROM container WHERE id=? AND template_id=?", (par, tid)):
        return jsonify(error="Ungültiges Ziel-Behältnis."), 400
    if _cont_top_art(cid) == "Fahrzeugprüfung" or (par and _cont_top_art(par) == "Fahrzeugprüfung"):
        return jsonify(error="Prüfbereiche der Fahrzeugprüfung lassen sich nicht kopieren."), 400
    typen = tpl["typen"].split(",")
    # Teilbaum einsammeln (Eltern vor Kindern)
    tree, todo = [c], [c["id"]]
    while todo:
        kids = q("SELECT * FROM container WHERE parent_id IN (%s) ORDER BY sort, id" % ",".join("?" * len(todo)), todo)
        tree += kids
        todo = [k["id"] for k in kids]
    srt = (q1("SELECT MAX(sort) AS m FROM container WHERE template_id=? AND parent_id IS ?", (tid, par))["m"] or 0) + 1
    name = c["name"]
    if c["template_id"] == tid and (c["parent_id"] or None) == par:
        name += " (Kopie)"
    cmap = {}
    for k in tree:
        cmap[k["id"]] = db().execute(
            "INSERT INTO container(template_id,parent_id,name,art,mobil,standort,sort) VALUES(?,?,?,?,?,?,?)",
            (tid, par if k["id"] == cid else cmap[k["parent_id"]], name if k["id"] == cid else k["name"], k["art"], k["mobil"],
             k["standort"], srt if k["id"] == cid else k["sort"])).lastrowid
    n = 0
    for i in q("SELECT * FROM item WHERE container_id IN (%s) AND aktiv=1 ORDER BY sort" % ",".join("?" * len(cmap)), list(cmap)):
        g = _gilt_kopie(i["gueltig"], typen)
        db().execute("INSERT INTO item(template_id,container_id,artikel_id,soll,soll_art,pruefart,verfall,gueltig,optional,hinweis,sort)"
                     " VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                     (tid, cmap[i["container_id"]], i["artikel_id"], i["soll"], i["soll_art"], i["pruefart"], i["verfall"],
                      g, i["optional"], i["hinweis"], i["sort"]))
        n += 1
    db().commit()
    return jsonify(id=cmap[cid], positionen=n)


@app.delete("/api/admin/container/<int:cid>")
def api_container_del(cid):
    if q1("SELECT 1 AS x FROM container WHERE parent_id=?", (cid,)):
        return jsonify(error="Das Behältnis enthält weitere Behältnisse. Bitte zuerst diese löschen."), 409
    # Nur Positionen, zu denen Check-Daten vorliegen, sperren das Löschen. Entfernte (inaktive) und
    # ungenutzte Positionen werden mit dem Behältnis gelöscht.
    used = q1("""SELECT COUNT(DISTINCT c) AS n FROM (
                   SELECT check_id AS c FROM result WHERE item_id IN (SELECT id FROM item WHERE container_id=?)
                   UNION SELECT check_id FROM refill WHERE item_id IN (SELECT id FROM item WHERE container_id=?)
                   UNION SELECT check_id FROM fehler_status WHERE item_id IN (SELECT id FROM item WHERE container_id=?)
                   UNION SELECT check_id FROM claim WHERE container_id=?)""", (cid, cid, cid, cid))["n"]
    if used:
        return jsonify(error="Das Behältnis wird in %d erfassten Check(s) verwendet und kann nicht gelöscht werden. "
                             "Nehmen Sie stattdessen die Artikel heraus oder löschen Sie zuerst diese Checks." % used), 409
    ex("DELETE FROM item WHERE container_id=?", (cid,))
    ex("DELETE FROM container WHERE id=?", (cid,))
    return jsonify(ok=True)


def _reorder_slots(table, ids, same):
    """Neue Reihenfolge für Geschwister: die vorhandenen sort-Werte werden in der neuen Reihenfolge neu vergeben."""
    ids = [int(x) for x in ids]
    rows = q("SELECT id, sort FROM %s WHERE id IN (%s)" % (table, ",".join("?" * len(ids))), ids) if ids else []
    if len(rows) != len(ids) or len(set(ids)) != len(ids) or not same(rows):
        return jsonify(error="Ungültige Reihenfolge."), 400
    slots = sorted((r["sort"] if r["sort"] is not None else 0) for r in rows)
    if len(set(slots)) != len(slots):
        slots = list(range(len(ids)))
    for sid, srt in zip(ids, slots):
        db().execute("UPDATE %s SET sort=? WHERE id=?" % table, (srt, sid))
    db().commit()
    return jsonify(ok=True)


@app.post("/api/admin/container-reihenfolge")
def api_container_order():
    ids = request.get_json(force=True).get("order") or []
    rows = q("SELECT template_id, parent_id FROM container WHERE id IN (%s)" % ",".join("?" * len(ids)), [int(x) for x in ids]) if ids else []
    if len({(r["template_id"], r["parent_id"]) for r in rows}) > 1:
        return jsonify(error="Ungültige Reihenfolge."), 400
    return _reorder_slots("container", ids, lambda r: True)


def _cont_top_art(cid):
    """Art des obersten Behältnisses über cid (Fahrzeugprüfung wird getrennt von den übrigen Behältnissen geführt)."""
    c = q1("SELECT * FROM container WHERE id=?", (cid,))
    while c and c["parent_id"]:
        c = q1("SELECT * FROM container WHERE id=?", (c["parent_id"],))
    return c["art"] if c else None


@app.post("/api/admin/container/<int:cid>/gilt")
def api_container_gilt(cid):
    """Alle aktiven Positionen im Behältnis samt Unterfächern auf einen Fahrzeugtyp (oder alle) setzen."""
    c = q1("SELECT * FROM container WHERE id=?", (cid,))
    if not c:
        abort(404)
    typen = q1("SELECT typen FROM template WHERE id=?", (c["template_id"],))["typen"].split(",")
    g = norm_gilt(request.get_json(force=True).get("gueltig") or "alle", typen)
    if g is None:
        return jsonify(error="Bitte mindestens einen gültigen Fahrzeugtyp wählen."), 400
    ids, todo = [cid], [cid]
    while todo:
        kids = [r["id"] for r in q("SELECT id FROM container WHERE parent_id IN (%s)" % ",".join("?" * len(todo)), todo)]
        ids += kids
        todo = kids
    n = db().execute("UPDATE item SET gueltig=? WHERE aktiv=1 AND container_id IN (%s)" % ",".join("?" * len(ids)),
                     [g] + ids).rowcount
    db().commit()
    return jsonify(ok=True, positionen=n)


@app.post("/api/admin/container/<int:cid>/verschieben")
def api_container_relocate(cid):
    """Behältnis unter ein anderes Behältnis (oder auf die oberste Ebene) verschieben.
    JSON: parent_id (null = oberste Ebene), before_id (Geschwister, vor dem eingefügt wird; leer = ans Ende)."""
    d = request.get_json(force=True)
    c = q1("SELECT * FROM container WHERE id=?", (cid,))
    if not c:
        abort(404)
    par = d.get("parent_id") or None
    before = d.get("before_id") or None
    if par:
        p = q1("SELECT * FROM container WHERE id=?", (int(par),))
        if not p or p["template_id"] != c["template_id"]:
            return jsonify(error="Ungültiges Ziel."), 400
        x = p
        while x:  # Ziel darf nicht das Behältnis selbst oder ein Unterfach davon sein
            if x["id"] == cid:
                return jsonify(error="Ein Behältnis kann nicht in sich selbst oder in eines seiner Unterfächer verschoben werden."), 400
            x = q1("SELECT * FROM container WHERE id=?", (x["parent_id"],)) if x["parent_id"] else None
        if (_cont_top_art(p["id"]) == "Fahrzeugprüfung") != (_cont_top_art(cid) == "Fahrzeugprüfung"):
            return jsonify(error="Die Fahrzeugprüfung wird getrennt von den übrigen Behältnissen geführt."), 400
        par = p["id"]
    elif c["parent_id"] and _cont_top_art(cid) == "Fahrzeugprüfung":
        return jsonify(error="Prüfpunkte der Fahrzeugprüfung bleiben unter ihrem Bereich."), 400
    sib = [r["id"] for r in q("SELECT id FROM container WHERE template_id=? AND parent_id IS ? AND id<>? ORDER BY sort, id",
                              (c["template_id"], par, cid))]
    if before and int(before) in sib:
        sib.insert(sib.index(int(before)), cid)
    else:
        sib.append(cid)
    db().execute("UPDATE container SET parent_id=? WHERE id=?", (par, cid))
    for i, sid in enumerate(sib, 1):
        db().execute("UPDATE container SET sort=? WHERE id=?", (i, sid))
    db().commit()
    return jsonify(ok=True)


@app.post("/api/admin/item-reihenfolge")
def api_item_order():
    ids = request.get_json(force=True).get("order") or []
    rows = q("SELECT template_id, container_id FROM item WHERE id IN (%s)" % ",".join("?" * len(ids)), [int(x) for x in ids]) if ids else []
    if len({(r["template_id"], r["container_id"]) for r in rows}) > 1:
        return jsonify(error="Ungültige Reihenfolge."), 400
    return _reorder_slots("item", ids, lambda r: True)


@app.post("/api/admin/container/<int:cid>/move")
def api_container_move(cid):
    c = q1("SELECT * FROM container WHERE id=?", (cid,))
    if not c:
        abort(404)
    sib = q("SELECT id, sort FROM container WHERE template_id=? AND parent_id IS ? ORDER BY sort, id", (c["template_id"], c["parent_id"]))
    ids = [s["id"] for s in sib]
    i, j = ids.index(cid), ids.index(cid) + (1 if (request.get_json(force=True).get("dir") or 0) > 0 else -1)
    if 0 <= j < len(ids):
        a_, b_ = sib[i], sib[j]
        db().execute("UPDATE container SET sort=? WHERE id=?", (b_["sort"], a_["id"]))
        db().execute("UPDATE container SET sort=? WHERE id=?", (a_["sort"], b_["id"]))
        db().commit()
    return jsonify(ok=True)


@app.patch("/api/admin/template/<int:tid>")
def api_tpl(tid):
    d = request.get_json(force=True)
    if "typen" in d:
        ty = [t for t in d["typen"] if t in TYP_DEFAULT]
        if not ty:
            return jsonify(error="Mindestens ein Fahrzeugtyp muss gewählt sein."), 400
        ex("UPDATE template SET typen=? WHERE id=?", (",".join(ty), tid))
    if "farbe" in d:
        if d["farbe"] not in BAUREIHEN_FARBEN:
            return jsonify(error="Unbekannte Farbe."), 400
        ex("UPDATE template SET farbe=? WHERE id=?", (d["farbe"], tid))
    for k in ("name", "version", "freigabe_von", "freigabe_datum", "hinweis"):
        if k in d:
            ex("UPDATE template SET %s=? WHERE id=?" % k, (d[k], tid))
    return jsonify(ok=True)


@app.patch("/api/admin/container/<int:cid>")
def api_container(cid):
    d = request.get_json(force=True)
    for k in ("name", "art", "mobil", "standort"):
        if k in d:
            ex("UPDATE container SET %s=? WHERE id=?" % k, (d[k], cid))
    return jsonify(ok=True)


def find_artikel(name, kategorie=None):
    r = q1("SELECT id FROM artikel WHERE name=?", (name,))
    if r:
        return r["id"]
    return ex("INSERT INTO artikel(name, kategorie) VALUES(?,?)", (name, kategorie or "Allgemein"))


@app.patch("/api/admin/item/<int:iid>")
def api_item(iid):
    d = request.get_json(force=True)
    it = q1("SELECT * FROM item WHERE id=?", (iid,))
    if not it:
        abort(404)
    if d.get("name"):
        ex("UPDATE item SET artikel_id=? WHERE id=?", (find_artikel(d["name"].strip()), iid))
        if it["artikel_id"] and not q1("SELECT 1 AS x FROM item WHERE artikel_id=?", (it["artikel_id"],)):
            ex("DELETE FROM artikel WHERE id=?", (it["artikel_id"],))  # beim Umbenennen eines Prüfpunkts bleibt kein verwaister Artikel zurück
    if "kategorie" in d:
        aid = q1("SELECT artikel_id FROM item WHERE id=?", (iid,))["artikel_id"]
        if not q1("SELECT 1 AS x FROM kategorie WHERE name=?", (d["kategorie"],)):
            return jsonify(error="Unbekannte Kategorie."), 400
        ex("UPDATE artikel SET kategorie=? WHERE id=?", (d["kategorie"], aid))
    if "bestellnr" in d:
        aid = q1("SELECT artikel_id FROM item WHERE id=?", (iid,))["artikel_id"]
        for k in ("bestellnr",):
            if k in d:
                ex("UPDATE artikel SET %s=? WHERE id=?" % k, (d[k], aid))
    for k in ("soll", "soll_art", "pruefart", "verfall", "gueltig", "optional", "hinweis", "container_id"):
        if k in d:
            v = d[k]
            if k == "gueltig":
                ty = q1("SELECT t.typen FROM item i JOIN template t ON t.id=i.template_id WHERE i.id=?", (iid,))["typen"].split(",")
                v = norm_gilt(v, ty)
                if v is None:
                    return jsonify(error="Bitte mindestens einen gültigen Fahrzeugtyp wählen."), 400
            if k == "soll":
                v = int(v) if str(v).strip().isdigit() else None
            ex("UPDATE item SET %s=? WHERE id=?" % k, (v, iid))
    return jsonify(ok=True)


@app.post("/api/admin/item")
def api_item_add():
    d = request.get_json(force=True)
    name = (d.get("name") or "").strip()
    if not name or not d.get("container_id"):
        return jsonify(error="Artikel und Behältnis sind Pflicht."), 400
    tid = q1("SELECT template_id FROM container WHERE id=?", (d["container_id"],))["template_id"]
    srt = (q1("SELECT MAX(sort) AS m FROM item WHERE template_id=?", (tid,))["m"] or 0) + 1
    pruef = d.get("pruefart") if d.get("pruefart") in ("Menge", "Vorhanden", "Funktion", "Messwert", "Gerätecheck") else (
        "Funktion" if _cont_top_art(d["container_id"]) == "Fahrzeugprüfung" else "Menge")
    typen = q1("SELECT typen FROM template WHERE id=?", (tid,))["typen"].split(",")
    gilt = norm_gilt(d["gueltig"], typen) if d.get("gueltig") else None
    if gilt is None:  # ohne Angabe: gilt für alle bisherigen Positionen im Behältnis dasselbe, gilt das auch hier
        vorh = {r["gueltig"] for r in q("SELECT gueltig FROM item WHERE container_id=? AND aktiv=1", (d["container_id"],))}
        gilt = vorh.pop() if len(vorh) == 1 and norm_gilt(next(iter(vorh)), typen) else "alle"
    iid = ex("INSERT INTO item(template_id,container_id,artikel_id,soll,soll_art,pruefart,verfall,gueltig,sort,optional)"
             " VALUES(?,?,?,?,?,?,?,?,?,?)",
             (tid, d["container_id"], find_artikel(name, d.get("kategorie")),
              int(d["soll"]) if str(d.get("soll", "")).isdigit() else None, "genau", pruef, 1 if d.get("verfall") else 0, gilt, srt,
              1 if d.get("optional") else 0))
    return jsonify(id=iid)


def _cpath(cid):
    p = []
    c = q1("SELECT * FROM container WHERE id=?", (cid,))
    while c:
        p.append(c["name"])
        c = q1("SELECT * FROM container WHERE id=?", (c["parent_id"],)) if c["parent_id"] else None
    return tuple(reversed(p))


def _gem_container(gid, path):
    """Behältnis der gemeinsamen Liste zu einem Namenspfad; fehlende Ebenen werden angelegt."""
    par = None
    for i, name in enumerate(path):
        r = q1("SELECT id FROM container WHERE template_id=? AND parent_id IS ? AND name=?", (gid, par, name))
        if r:
            par = r["id"]
            continue
        srt = (q1("SELECT MAX(sort) AS m FROM container WHERE template_id=? AND parent_id IS ?", (gid, par))["m"] or 0) + 1
        par = ex("INSERT INTO container(template_id,parent_id,name,art,mobil,standort,sort) VALUES(?,?,?,?,0,'',?)",
                 (gid, par, name, "Fahrzeugprüfung" if i == 0 else None, srt))
    return par


def _fz_conts(tid):
    return [c for c in q("SELECT * FROM container WHERE template_id=?", (tid,)) if _cont_top_art(c["id"]) == "Fahrzeugprüfung"]


@app.post("/api/admin/fahrzeugpruefung/uebernehmen")
def api_fz_uebernehmen():
    """Kopiert die Fahrzeugprüfung einer Baureihe in die gemeinsame Liste (vorhandene Punkte werden nicht doppelt angelegt)."""
    tid = int((request.get_json(force=True) or {}).get("template_id") or 0)
    t = q1("SELECT * FROM template WHERE id=? AND COALESCE(gemeinsam,0)=0", (tid,))
    if not t:
        return jsonify(error="Unbekannte Baureihe."), 404
    gid = gem_id()
    neu = 0
    for c in _fz_conts(tid):
        gc = None
        for i in q("SELECT * FROM item WHERE container_id=? AND aktiv=1 ORDER BY sort", (c["id"],)):
            for g in [i["gueltig"]]:
                if gc is None:
                    gc = _gem_container(gid, _cpath(c["id"]))
                vorh = [r["gueltig"] for r in q("SELECT gueltig FROM item WHERE container_id=? AND artikel_id=? AND aktiv=1", (gc, i["artikel_id"]))]
                if "alle" in vorh or (g != "alle" and gilt_set(g, []) <= set().union(*[gilt_set(x, []) for x in vorh])):
                    continue
                srt = (q1("SELECT MAX(sort) AS m FROM item WHERE template_id=?", (gid,))["m"] or 0) + 1
                ex("INSERT INTO item(template_id,container_id,artikel_id,soll,soll_art,pruefart,verfall,gueltig,optional,hinweis,sort)"
                   " VALUES(?,?,?,?,?,?,?,?,0,?,?)", (gid, gc, i["artikel_id"], i["soll"], i["soll_art"], i["pruefart"], i["verfall"], g, i["hinweis"], srt))
                neu += 1
        if gc is None and not q1("SELECT 1 AS x FROM container WHERE parent_id=?", (c["id"],)):
            _gem_container(gid, _cpath(c["id"]))
    return jsonify(ok=True, neu=neu)


def _norm(x):
    return " ".join((x or "").split()).casefold()


@app.post("/api/admin/fahrzeugpruefung/bereinigen")
def api_fz_bereinigen():
    """Entfernt aus allen Baureihen die Prüfpunkte, die die gemeinsame Liste bereits abdeckt, und danach leere Prüfbereiche.
    Verglichen wird nach Pfad (Namen) und Artikelname, ohne Groß-/Kleinschreibung und überzählige Leerzeichen."""
    gid = gem_id()
    gem = {}
    for gi in q("SELECT i.container_id, i.gueltig, a.name FROM item i JOIN artikel a ON a.id=i.artikel_id WHERE i.template_id=? AND i.aktiv=1", (gid,)):
        pfad = tuple(_norm(x) for x in _cpath(gi["container_id"]))
        gem.setdefault((pfad, _norm(gi["name"])), set()).add(gi["gueltig"])
    alle = set(TYP_DEFAULT)
    weg, bleiben = 0, []
    for t in q("SELECT id, typen FROM template WHERE COALESCE(gemeinsam,0)=0"):
        typen = set(t["typen"].split(","))
        for c in _fz_conts(t["id"]):
            pfad = tuple(_norm(x) for x in _cpath(c["id"]))
            for i in q("SELECT i.*, a.name FROM item i JOIN artikel a ON a.id=i.artikel_id WHERE i.container_id=? AND i.aktiv=1", (c["id"],)):
                g = gem.get((pfad, _norm(i["name"])))
                need = gilt_set(i["gueltig"], typen)
                if g and ("alle" in g or need <= set().union(*[gilt_set(x, []) for x in g])):
                    _item_weg(i["id"])
                    weg += 1
                else:
                    bleiben.append(" › ".join(_cpath(c["id"])) + " › " + i["name"] + ("" if g else " (nicht in gemeinsamer Liste)") + ("" if not g else " (gilt dort für anderen Typ)"))
        _leere_fz_conts(t["id"])
    return jsonify(ok=True, entfernt=weg, bleiben=bleiben)


def _gem_path_id(gid, path):
    par = None
    for name in path:
        r = q1("SELECT id FROM container WHERE template_id=? AND parent_id IS ? AND name=?", (gid, par, name))
        if not r:
            return None
        par = r["id"]
    return par


def _item_weg(iid):
    if q1("SELECT 1 AS x FROM result WHERE item_id=? UNION SELECT 1 FROM refill WHERE item_id=? UNION SELECT 1 FROM fehler_status WHERE item_id=?", (iid, iid, iid)):
        ex("UPDATE item SET aktiv=0 WHERE id=?", (iid,))
    else:
        aid = (q1("SELECT artikel_id FROM item WHERE id=?", (iid,)) or {}).get("artikel_id")
        ex("DELETE FROM item WHERE id=?", (iid,))
        # Prüfpunkte legen einen Artikel an; ohne weitere Verwendung bleibt keine Karteileiche unter „Artikel“ zurück
        if aid and not q1("SELECT 1 AS x FROM item WHERE artikel_id=?", (aid,)):
            ex("DELETE FROM artikel WHERE id=?", (aid,))


def _leere_fz_conts(tid):
    for _ in range(6):
        ch = False
        for c in _fz_conts(tid):
            if q1("SELECT 1 AS x FROM container WHERE parent_id=?", (c["id"],)) or q1("SELECT 1 AS x FROM claim WHERE container_id=?", (c["id"],)):
                continue
            if q1("SELECT 1 AS x FROM item WHERE container_id=? AND aktiv=1", (c["id"],)):
                continue
            if q1("SELECT 1 AS x FROM item WHERE container_id=? AND (id IN (SELECT item_id FROM result) OR id IN (SELECT item_id FROM refill) OR id IN (SELECT item_id FROM fehler_status))", (c["id"],)):
                continue
            ex("DELETE FROM item WHERE container_id=?", (c["id"],))
            ex("DELETE FROM container WHERE id=?", (c["id"],))
            ch = True
        if not ch:
            break


@app.delete("/api/admin/item/<int:iid>")
def api_item_del(iid):
    ex("UPDATE item SET aktiv=0 WHERE id=?", (iid,))
    return jsonify(ok=True)


@app.patch("/api/admin/artikel/<int:aid>")
def api_artikel(aid):
    d = request.get_json(force=True)
    if not q1("SELECT 1 AS x FROM artikel WHERE id=?", (aid,)):
        abort(404)
    if "name" in d:
        n = (d["name"] or "").strip()
        if not n:
            return jsonify(error="Der Name darf nicht leer sein."), 400
        other = q1("SELECT id FROM artikel WHERE name=? AND id<>?", (n, aid))
        if other:
            return jsonify(error="Einen Artikel mit diesem Namen gibt es schon. Nutze „Zusammenführen“.", conflict=other["id"]), 409
        ex("UPDATE artikel SET name=? WHERE id=?", (n, aid))
    for k in ("kategorie", "bestellnr"):
        if k in d:
            ex("UPDATE artikel SET %s=? WHERE id=?" % k, (d[k], aid))
    if "groessen" in d:
        ex("UPDATE artikel SET groessen=? WHERE id=?", (", ".join(sizes(d["groessen"])), aid))
    if "geraet" in d:
        ex("UPDATE artikel SET geraet=? WHERE id=?", (1 if d["geraet"] else 0, aid))
    return jsonify(ok=True)


@app.post("/api/admin/artikel/<int:aid>/merge")
def api_artikel_merge(aid):
    into = request.get_json(force=True).get("into")
    if not into or int(into) == aid or not q1("SELECT 1 AS x FROM artikel WHERE id=?", (into,)):
        return jsonify(error="Zielartikel ungültig."), 400
    ex("UPDATE item SET artikel_id=? WHERE artikel_id=?", (into, aid))
    ex("DELETE FROM artikel WHERE id=?", (aid,))
    return jsonify(ok=True)


@app.post("/api/admin/artikel")
def api_artikel_add():
    d = request.get_json(force=True)
    name = (d.get("name") or "").strip()
    if not name:
        return jsonify(error="Bitte einen Namen angeben."), 400
    kat = d.get("kategorie") or "Allgemein"
    if not q1("SELECT 1 AS x FROM kategorie WHERE name=?", (kat,)):
        return jsonify(error="Unbekannte Kategorie."), 400
    ex_ = q1("SELECT id FROM artikel WHERE lower(name)=lower(?)", (name,))
    if ex_:
        if q1("SELECT 1 AS x FROM item WHERE artikel_id=? AND aktiv=1", (ex_["id"],)):
            return jsonify(error="Einen Artikel „%s“ gibt es schon." % name), 409
        # nur noch in alten Checks vorhanden (Positionen deaktiviert): wieder verwenden
        ex("UPDATE artikel SET kategorie=?, bestellnr=?, geraet=? WHERE id=?",
           (kat, (d.get("bestellnr") or "").strip(), 1 if d.get("geraet") else 0, ex_["id"]))
        return jsonify(id=ex_["id"])
    return jsonify(id=ex("INSERT INTO artikel(name, kategorie, bestellnr, geraet, groessen) VALUES(?,?,?,?,?)",
                         (name, kat, (d.get("bestellnr") or "").strip(), 1 if d.get("geraet") else 0, ", ".join(sizes(d.get("groessen"))))))


@app.delete("/api/admin/artikel/<int:aid>")
def api_artikel_del(aid):
    ex("UPDATE item SET aktiv=0 WHERE artikel_id=?", (aid,))
    # Positionen ohne erfasste Ergebnisse und ein dann unbenutzter Artikel verschwinden ganz
    ex("DELETE FROM item WHERE artikel_id=? AND id NOT IN (SELECT item_id FROM result) AND id NOT IN (SELECT item_id FROM refill)", (aid,))
    ex("DELETE FROM artikel WHERE id=? AND id NOT IN (SELECT artikel_id FROM item)", (aid,))
    return jsonify(ok=True)



@app.post("/api/admin/artikel-alle-entfernen")
def api_artikel_alle():
    d = request.get_json(force=True) or {}
    if d.get("bestaetigung") != "ALLE ARTIKEL ENTFERNEN":
        return jsonify(error="Bestätigung fehlt."), 400
    con = db()
    # Positionen mit erfassten Ergebnissen/Nachfüllungen nur deaktivieren, alle anderen löschen
    con.execute("UPDATE item SET aktiv=0")
    con.execute("DELETE FROM item WHERE id NOT IN (SELECT item_id FROM result) AND id NOT IN (SELECT item_id FROM refill)")
    con.execute("DELETE FROM artikel WHERE id NOT IN (SELECT artikel_id FROM item)")
    con.commit()
    return jsonify(ok=True)


def set_setting(key, value):
    ex("INSERT INTO setting(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))


init_db()
with app.app_context():
    auth.register(app, q, q1, ex, db, get_setting, set_setting)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
