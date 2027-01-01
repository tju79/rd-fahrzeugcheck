"""Benutzerverwaltung: Anmeldung, drei Rollen, Benutzer-API."""
import base64
import datetime
import json
import os
import re
import secrets
import time
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

from flask import Response, abort, g, jsonify, redirect, render_template_string, request, session
from werkzeug.security import check_password_hash, generate_password_hash

ROLLEN = {"pruefer": 1, "leitung": 2, "admin": 3}
ROLLEN_NAME = {"pruefer": "Prüfer", "leitung": "Konfiguration/Leitung", "admin": "Administrator"}
FAILS = {}  # (ip, user) -> (Anzahl, gesperrt_bis)
MAX_FAILS, LOCK_SEC = 5, 300

LOGIN_PAGE = """<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Anmeldung – Fahrzeugcheck</title><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#c8102e">
<style>
:root{--bg:#f4f5f7;--card:#fff;--ink:#1b1f24;--mut:#5f6b7a;--line:#d9dee5;--red:#c8102e;--bad:#b3261e}
@media(prefers-color-scheme:dark){:root{--bg:#15181c;--card:#1f2428;--ink:#eceff3;--mut:#9aa6b4;--line:#333b44}}
*{box-sizing:border-box}body{margin:0;font:18px/1.35 system-ui,sans-serif;background:var(--bg);color:var(--ink);min-height:100vh;display:grid;place-items:center;padding:16px}
.c{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;width:100%;max-width:400px}
h1{font-size:22px;margin:0 0 4px}p{color:var(--mut);font-size:15px;margin:4px 0 12px}
label{display:block;font-size:14px;color:var(--mut);margin:12px 0 4px}
input{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:10px;font:inherit;min-height:46px;background:var(--card);color:var(--ink)}
button{width:100%;margin-top:16px;min-height:48px;border-radius:10px;border:0;background:var(--red);color:#fff;font:inherit;font-weight:700;cursor:pointer}
.err{color:var(--bad);margin-top:10px;font-size:15px}
</style></head><body><form class="c" method="post">
<h1>Fahrzeugcheck</h1>
{% if setup %}<p>Ersteinrichtung: Legen Sie den ersten Administrator an.</p>
<label>Anzeigename (Erfassungsperson)</label><input name="name" required autocomplete="name">
<label>Benutzername</label><input name="username" required autocomplete="username" autocapitalize="none">
<label>Passwort (mind. 8 Zeichen)</label><input type="password" name="pw" required minlength="8" autocomplete="new-password">
<label>Passwort wiederholen</label><input type="password" name="pw2" required minlength="8" autocomplete="new-password">
<button>Administrator anlegen</button>
{% else %}<p>Bitte anmelden.</p>
<label>Benutzername</label><input name="username" required autofocus autocomplete="username" autocapitalize="none">
<label>Passwort</label><input type="password" name="pw" required autocomplete="current-password">
<button>Anmelden</button>
{% if ms %}<a href="/login/microsoft?next={{ nxt }}" style="display:block;text-align:center;margin-top:12px;padding:13px;border:1px solid var(--line);border-radius:10px;color:var(--ink);text-decoration:none;font-weight:700">Mit Office 365 anmelden</a>{% endif %}{% endif %}
<input type="hidden" name="next" value="{{ nxt }}">
{% if err %}<div class="err">{{ err }}</div>{% endif %}
<p style="text-align:center;margin-top:16px;font-size:13px"><a href="/version" style="color:inherit">Version {{ ver.version }}</a> · Build {{ ver.build }}</p>
</form></body></html>"""


MS_TENANT = os.environ.get("MS_TENANT_ID", "").strip()
MS_CLIENT = os.environ.get("MS_CLIENT_ID", "").strip()
MS_SECRET = os.environ.get("MS_CLIENT_SECRET", "").strip()
BASE_URL = os.environ.get("BASE_URL", "").strip().rstrip("/")
MS_ENABLED = bool(MS_TENANT and MS_CLIENT and MS_SECRET and BASE_URL)


def _post_form(url, data):
    """Token-Abruf direkt bei Microsoft (TLS). Separat, damit testbar."""
    req = Request(url, data=urlencode(data).encode(), headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


def _get_photo(access_token):
    """Profilfoto des angemeldeten Benutzers aus Microsoft Graph (klein); None, wenn keines vorhanden ist."""
    try:
        req = Request("https://graph.microsoft.com/v1.0/me/photos/96x96/$value", headers={"Authorization": "Bearer " + access_token})
        with urlopen(req, timeout=10) as r:
            data = r.read(200_000)
        return data if data[:3] == b"\xff\xd8\xff" or data[:4] == b"\x89PNG" else None
    except Exception:
        return None


def _jwt_payload(tok):
    p = tok.split(".")[1]
    return json.loads(base64.urlsafe_b64decode(p + "=" * (-len(p) % 4)))


def register(app, q, q1, ex, db, get_setting, set_setting):
    app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
                      PERMANENT_SESSION_LIFETIME=datetime.timedelta(days=14))

    def secret():
        k = get_setting("secret_key", "")
        if not k:
            k = secrets.token_hex(32)
            set_setting("secret_key", k)
        return k

    app.secret_key = secret()

    def fingerprint(u):
        return (u["pw_hash"] or "")[-12:]

    def current():
        if "user" in g:
            return g.user
        g.user = None
        uid = session.get("uid")
        if uid:
            u = q1("SELECT * FROM benutzer WHERE id=? AND aktiv=1", (uid,))
            if u and session.get("fp") == fingerprint(u):
                g.user = u
        return g.user

    def public(u):
        if not u:
            return None
        return {"id": u["id"], "username": u["username"], "name": u["name"], "rolle": u["rolle"],
                "rolle_name": ROLLEN_NAME[u["rolle"]], "foto": bool(u.get("foto")), "lokal": bool(u.get("pw_hash"))}

    @app.context_processor
    def ctx():
        return {"me": public(current()) or {"rolle": "", "name": "", "rolle_name": ""}}

    def need_for(path, method):
        if path.startswith(("/api/admin/benutzer", "/api/admin/smtp")):
            return "admin"
        if path.startswith(("/admin", "/api/admin", "/bestellung", "/api/bestellung")):
            return "leitung"
        if method == "DELETE" and re.fullmatch(r"/api/check/\d+", path):
            return "admin"
        if re.fullmatch(r"/api/check/\d+/reopen", path):
            return "leitung"
        return "pruefer"

    @app.before_request
    def gate():
        p = request.path
        if p in ("/login", "/login/microsoft", "/login/microsoft/callback", "/healthz", "/version", "/favicon.svg", "/favicon.ico", "/apple-touch-icon.png", "/icon-192.png") or p.startswith("/static"):
            return None
        u = current()
        api = p.startswith("/api/")
        if not u:
            if api:
                return jsonify(error="Bitte anmelden."), 401
            return redirect("/login?next=" + quote(p))
        if ROLLEN[u["rolle"]] < ROLLEN[need_for(p, request.method)]:
            if api:
                return jsonify(error="Dazu fehlt die Berechtigung."), 403
            return redirect("/")
        return None

    @app.after_request
    def nocache(r):
        if request.path.startswith("/api/") or request.path in ("/login",):
            r.headers["Cache-Control"] = "no-store"
        return r

    @app.get("/healthz")
    def healthz():
        return "ok"

    def n_users():
        return q1("SELECT COUNT(*) AS n FROM benutzer")["n"]

    def safe_next(n):
        return n if n and n.startswith("/") and not n.startswith("//") else "/"

    @app.route("/login", methods=["GET", "POST"])
    def login():
        setup = n_users() == 0
        nxt = safe_next(request.values.get("next", "/"))
        err = ""
        if request.method == "POST":
            un = (request.form.get("username") or "").strip().lower()
            pw = request.form.get("pw") or ""
            if setup:
                nm = (request.form.get("name") or "").strip()
                if not un or not nm:
                    err = "Bitte alle Felder ausfüllen."
                elif len(pw) < 8:
                    err = "Das Passwort muss mindestens 8 Zeichen haben."
                elif pw != request.form.get("pw2"):
                    err = "Die Passwörter stimmen nicht überein."
                else:
                    uid = ex("INSERT INTO benutzer(username,name,pw_hash,rolle,created_at) VALUES(?,?,?,'admin',?)",
                             (un, nm, generate_password_hash(pw, method="pbkdf2:sha256"), datetime.datetime.now().isoformat(timespec="seconds")))
                    u = q1("SELECT * FROM benutzer WHERE id=?", (uid,))
                    session.clear(); session.permanent = True
                    session["uid"], session["fp"] = u["id"], fingerprint(u)
                    return redirect(nxt)
            else:
                key = (request.remote_addr, un)
                cnt, until = FAILS.get(key, (0, 0))
                if until > time.time():
                    err = "Zu viele Fehlversuche. Bitte in einigen Minuten erneut versuchen."
                else:
                    u = q1("SELECT * FROM benutzer WHERE lower(username)=? AND aktiv=1", (un,))
                    if u and u["pw_hash"] and check_password_hash(u["pw_hash"], pw):
                        FAILS.pop(key, None)
                        session.clear(); session.permanent = True
                        session["uid"], session["fp"] = u["id"], fingerprint(u)
                        return redirect(nxt)
                    cnt += 1
                    FAILS[key] = (cnt, time.time() + LOCK_SEC if cnt >= MAX_FAILS else 0)
                    err = "Benutzername oder Passwort falsch."
        return render_template_string(LOGIN_PAGE, setup=setup, nxt=nxt, err=err, ms=MS_ENABLED), (401 if err and request.method == "POST" else 200)

    def login_error(msg):
        return render_template_string(LOGIN_PAGE, setup=False, nxt="/", err=msg, ms=MS_ENABLED), 401

    @app.get("/login/microsoft")
    def ms_login():
        if not MS_ENABLED:
            abort(404)
        session["ms_state"], session["ms_nonce"] = secrets.token_urlsafe(24), secrets.token_urlsafe(24)
        session["ms_next"] = safe_next(request.args.get("next", "/"))
        return redirect("https://login.microsoftonline.com/%s/oauth2/v2.0/authorize?%s" % (MS_TENANT, urlencode({
            "client_id": MS_CLIENT, "response_type": "code", "redirect_uri": BASE_URL + "/login/microsoft/callback",
            "response_mode": "query", "scope": "openid profile email User.Read", "state": session["ms_state"], "nonce": session["ms_nonce"]})))

    @app.get("/login/microsoft/callback")
    def ms_callback():
        if not MS_ENABLED:
            abort(404)
        if request.args.get("error"):
            return login_error("Anmeldung bei Microsoft abgebrochen: " + request.args.get("error_description", request.args["error"])[:200])
        if not request.args.get("code") or request.args.get("state") != session.get("ms_state"):
            return login_error("Ungültige Anmeldung. Bitte erneut versuchen.")
        try:
            tok = _post_form("https://login.microsoftonline.com/%s/oauth2/v2.0/token" % MS_TENANT, {
                "client_id": MS_CLIENT, "client_secret": MS_SECRET, "grant_type": "authorization_code",
                "code": request.args["code"], "redirect_uri": BASE_URL + "/login/microsoft/callback"})
            c = _jwt_payload(tok["id_token"])
        except Exception:
            return login_error("Die Anmeldung bei Microsoft ist fehlgeschlagen.")
        if (c.get("aud") != MS_CLIENT or c.get("tid") != MS_TENANT or c.get("nonce") != session.get("ms_nonce")
                or c.get("exp", 0) < time.time()):
            return login_error("Das Microsoft-Token ist ungültig.")
        mail = (c.get("preferred_username") or c.get("email") or c.get("upn") or "").strip().lower()
        u = q1("SELECT * FROM benutzer WHERE lower(username)=? AND aktiv=1", (mail,))
        nxt = session.get("ms_next", "/")
        if not u:
            return login_error("Für %s gibt es kein Konto. Bitte beim Administrator anlegen lassen (Benutzername = Microsoft-E-Mail)." % mail)
        foto = _get_photo(tok.get("access_token", "")) if tok.get("access_token") else None
        ex("UPDATE benutzer SET foto=? WHERE id=?", (base64.b64encode(foto).decode() if foto else None, u["id"]))
        session.clear(); session.permanent = True
        session["uid"], session["fp"] = u["id"], fingerprint(u)
        return redirect(nxt)

    @app.route("/logout")
    def logout():
        session.clear()
        return redirect("/login")

    @app.get("/api/me")
    def api_me():
        return jsonify(public(current()))

    @app.get("/api/me/foto")
    def api_me_foto():
        u = current()
        if not u or not u.get("foto"):
            abort(404)
        raw = base64.b64decode(u["foto"])
        return Response(raw, mimetype="image/png" if raw[:4] == b"\x89PNG" else "image/jpeg", headers={"Cache-Control": "private, max-age=3600"})

    @app.post("/api/me/passwort")
    def api_me_pw():
        d = request.get_json(force=True)
        u = current()
        if not check_password_hash(u["pw_hash"] or "", d.get("alt") or ""):
            return jsonify(error="Das bisherige Passwort ist nicht korrekt."), 400
        neu = d.get("neu") or ""
        if len(neu) < 8:
            return jsonify(error="Das neue Passwort muss mindestens 8 Zeichen haben."), 400
        h = generate_password_hash(neu, method="pbkdf2:sha256")
        ex("UPDATE benutzer SET pw_hash=? WHERE id=?", (h, u["id"]))
        session["fp"] = h[-12:]
        return jsonify(ok=True)

    # ------------------------------------------------ Benutzerverwaltung (Administrator)
    def last_admin(uid):
        return not q1("SELECT 1 AS x FROM benutzer WHERE rolle='admin' AND aktiv=1 AND id<>?", (uid,))

    @app.get("/api/admin/benutzer")
    def api_users():
        return jsonify(benutzer=q("SELECT id,username,name,rolle,aktiv,created_at, pw_hash IS NOT NULL AS lokal FROM benutzer ORDER BY lower(name)"),
                       rollen=ROLLEN_NAME, ms=MS_ENABLED, me=current()["id"])

    @app.post("/api/admin/benutzer")
    def api_user_add():
        d = request.get_json(force=True)
        un, nm, pw, ro = (d.get("username") or "").strip().lower(), (d.get("name") or "").strip(), d.get("pw") or "", d.get("rolle")
        if not un or not nm or ro not in ROLLEN:
            return jsonify(error="Benutzername, Name und Gruppe sind Pflicht."), 400
        if pw and len(pw) < 8:
            return jsonify(error="Das Passwort muss mindestens 8 Zeichen haben."), 400
        if not pw and not MS_ENABLED:
            return jsonify(error="Bitte ein Passwort mit mindestens 8 Zeichen vergeben."), 400
        if q1("SELECT 1 AS x FROM benutzer WHERE lower(username)=?", (un,)):
            return jsonify(error="Diesen Benutzernamen gibt es bereits."), 409
        uid = ex("INSERT INTO benutzer(username,name,pw_hash,rolle,created_at) VALUES(?,?,?,?,?)",
                 (un, nm, generate_password_hash(pw, method="pbkdf2:sha256") if pw else None, ro, datetime.datetime.now().isoformat(timespec="seconds")))
        return jsonify(id=uid)

    @app.patch("/api/admin/benutzer/<int:uid>")
    def api_user_patch(uid):
        d = request.get_json(force=True)
        u = q1("SELECT * FROM benutzer WHERE id=?", (uid,))
        if not u:
            abort(404)
        if ("rolle" in d and d["rolle"] != "admin" or "aktiv" in d and not d["aktiv"]) and u["rolle"] == "admin" and last_admin(uid):
            return jsonify(error="Es muss mindestens ein aktiver Administrator bleiben."), 409
        if "rolle" in d:
            if d["rolle"] not in ROLLEN:
                return jsonify(error="Unbekannte Gruppe."), 400
            ex("UPDATE benutzer SET rolle=? WHERE id=?", (d["rolle"], uid))
        if "aktiv" in d:
            ex("UPDATE benutzer SET aktiv=? WHERE id=?", (1 if d["aktiv"] else 0, uid))
        if (d.get("name") or "").strip():
            ex("UPDATE benutzer SET name=? WHERE id=?", (d["name"].strip(), uid))
        if d.get("pw"):
            if len(d["pw"]) < 8:
                return jsonify(error="Das Passwort muss mindestens 8 Zeichen haben."), 400
            ex("UPDATE benutzer SET pw_hash=? WHERE id=?", (generate_password_hash(d["pw"], method="pbkdf2:sha256"), uid))
        return jsonify(ok=True)

    @app.delete("/api/admin/benutzer/<int:uid>")
    def api_user_del(uid):
        u = q1("SELECT * FROM benutzer WHERE id=?", (uid,))
        if not u:
            abort(404)
        if uid == current()["id"]:
            return jsonify(error="Das eigene Konto kann nicht gelöscht werden."), 409
        if u["rolle"] == "admin" and last_admin(uid):
            return jsonify(error="Es muss mindestens ein aktiver Administrator bleiben."), 409
        ex("DELETE FROM benutzer WHERE id=?", (uid,))
        return jsonify(ok=True)
