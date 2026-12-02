"""Sichtbare App-Version. Quelle ist CHANGELOG.md: die oberste Version ist die aktuelle.
Bei jeder Änderung dort einen neuen Abschnitt „## x.y.z – JJJJ-MM-TT“ oben einfügen.
BUILD_SHA / BUILD_DATE setzt der GitHub-Actions-Build automatisch."""
import os
import re

BUILD_SHA = os.environ.get("BUILD_SHA", "")[:7] or "lokal"
BUILD_DATE = os.environ.get("BUILD_DATE", "") or "–"


def _parse():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CHANGELOG.md")
    out, cur = [], None
    try:
        for line in open(path, encoding="utf-8"):
            m = re.match(r"##\s+(\S+)\s*[–-]\s*(\S+)", line)
            if m:
                cur = (m.group(1), m.group(2), [])
                out.append(cur)
            elif cur and line.lstrip().startswith("- "):
                cur[2].append(line.strip()[2:])
    except OSError:
        pass
    return out


CHANGELOG = _parse()
VERSION = CHANGELOG[0][0] if CHANGELOG else "unbekannt"
