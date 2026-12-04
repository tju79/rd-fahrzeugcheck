"""E-Mail-Versand per SMTP (Einstellungen in der Tabelle setting)."""
import re
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import formataddr

MAIL_RE = re.compile(r"^[^@\s,;]+@[^@\s,;]+\.[^@\s,;]+$")


def parse_addrs(text):
    """„a@x.de; b@y.de“ -> (Liste gültiger Adressen, Liste ungültiger Einträge)."""
    teile = [t.strip() for t in re.split(r"[;,\n]", text or "") if t.strip()]
    return [t for t in teile if MAIL_RE.match(t)], [t for t in teile if not MAIL_RE.match(t)]


def ready(cfg):
    return bool(cfg.get("host") and cfg.get("von"))


def send(cfg, an, subject, body, attachments=()):
    """Sendet eine Mail. Wirft RuntimeError mit verständlicher Meldung bei Fehlern."""
    if not ready(cfg):
        raise RuntimeError("Der E-Mail-Versand ist noch nicht eingerichtet (Konfiguration › Einstellungen).")
    if not an:
        raise RuntimeError("Kein Empfänger hinterlegt.")
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = formataddr((cfg.get("name") or "Fahrzeugcheck", cfg["von"]))
    msg["To"] = ", ".join(an)
    msg.set_content(body)
    for fn, data, mime in attachments:
        main, sub = mime.split("/", 1)
        msg.add_attachment(data, maintype=main, subtype=sub, filename=fn)
    host, port, sec = cfg["host"], int(cfg.get("port") or 587), cfg.get("sec") or "starttls"
    try:
        if sec == "ssl":
            s = smtplib.SMTP_SSL(host, port, timeout=20, context=ssl.create_default_context())
        else:
            s = smtplib.SMTP(host, port, timeout=20)
        with s:
            s.ehlo()
            if sec == "starttls":
                s.starttls(context=ssl.create_default_context())
                s.ehlo()
            if cfg.get("user"):
                s.login(cfg["user"], cfg.get("pw") or "")
            s.send_message(msg)
    except smtplib.SMTPAuthenticationError:
        raise RuntimeError("Anmeldung am Mailserver abgelehnt (Benutzername oder Passwort falsch).")
    except smtplib.SMTPRecipientsRefused:
        raise RuntimeError("Der Mailserver hat die Empfängeradresse abgelehnt.")
    except smtplib.SMTPSenderRefused:
        raise RuntimeError("Der Mailserver hat die Absenderadresse abgelehnt.")
    except (smtplib.SMTPException, ssl.SSLError) as e:
        raise RuntimeError("Mailserver-Fehler: %s" % (str(e)[:200] or e.__class__.__name__))
    except (OSError, TimeoutError) as e:
        raise RuntimeError("Mailserver nicht erreichbar (%s:%s): %s" % (host, port, str(e)[:120]))
