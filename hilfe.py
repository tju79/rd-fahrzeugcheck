"""Hilfeseiten: Markdown-Dateien im Ordner hilfe/ werden als einfache HTML-Seite angezeigt.
Unterstützt Überschriften (#, ##, ###), Listen (-), **fett**, `Code` und Absätze. Jede ###-Frage ist aufklappbar."""
import html
import os
import re

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hilfe")


def _inline(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", t)


def render(name):
    path = os.path.join(DIR, name + ".md")
    if not re.fullmatch(r"[a-z0-9_-]+", name) or not os.path.isfile(path):
        return None
    out, lst, det = [], False, False

    def close_list():
        nonlocal lst
        if lst:
            out.append("</ul>")
            lst = False

    def close_det():
        nonlocal det
        close_list()
        if det:
            out.append("</div></details>")
            det = False

    for ln in open(path, encoding="utf-8").read().splitlines():
        if ln.startswith("### "):
            close_det()
            out.append('<details class="faq"><summary>%s</summary><div class="ans">' % _inline(ln[4:]))
            det = True
        elif ln.startswith("## "):
            close_det()
            out.append("<h2>%s</h2>" % _inline(ln[3:]))
        elif ln.startswith("# "):
            out.append("<h1>%s</h1>" % _inline(ln[2:]))
        elif ln.startswith("- "):
            if not lst:
                out.append("<ul>")
                lst = True
            out.append("<li>%s</li>" % _inline(ln[2:]))
        elif ln.strip():
            close_list()
            out.append("<p>%s</p>" % _inline(ln))
        else:
            close_list()
    close_det()
    return "\n".join(out)
