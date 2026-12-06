#!/usr/bin/env python3
"""
Profile SVG generator for Mulax Prime (adapted from xvviix gen_profile.py).

Generates data-driven SVG assets for the GitHub profile README.
"""
import datetime as dt
import json
import os
import re
import sys
import xml.sax.saxutils

USER = "mulaxprime"
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(HERE, "gitskins", "templates")
OUT = os.path.join(HERE, "gitskins")
 # Stats data - will be populated from GitHub API or use defaults
DEFAULT_STATS = {
    "stars": 120,
    "contribs": 842,
    "repos": 15,
    "followers": 51,
}


def e(text) -> str:
    return xml.sax.saxutils.escape(str(text), {'"': "&quot;"})


def build_stats(d):
    tpl = open(os.path.join(TEMPLATES, "stats.svg"), encoding="utf-8").read()
    vals = {
        "STARS": d["stars"], "CONTRIBS": d["contribs"],
        "REPOS": d["repos"], "FOLLOWERS": d["followers"],
    }
    mx = max(vals.values()) or 1
    for k, v in vals.items():
        tpl = tpl.replace("{{%s}}" % k, str(v))
        bar = max(2, round(136 * v / mx)) if v else 2
        tpl = tpl.replace("{{%s_BAR}}" % k, str(bar))
    return tpl


def build_sysinfo(d):
    tpl = open(os.path.join(TEMPLATES, "system-scan.svg"), encoding="utf-8").read()
    mono = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,monospace"
    rows = []
    # Info rows for Mulax Prime
    info_rows = [
        ("Profile", lambda d: "AI Developer | Bot Builder"),
        ("Location", lambda d: "Gaborone, Botswana"),
        ("Version", lambda d: "Mothusi V3.1 / Tsela"),
        ("Projects", lambda d: str(d["repos"])),
        ("Stars", lambda d: str(d["stars"])),
        ("Followers", lambda d: str(d["followers"])),
        ("Primary Lang", lambda d: "Python"),
        ("Tools", lambda d: "GitHub Actions, llama.cpp, Groq AI"),
    ]
    for i, (label, fn) in enumerate(info_rows):
        y = 144 + i * 39
        begin = 0.55 + 0.105 * i
        val = fn(d)
        if len(val) > 34:
            val = val[:33] + "…"
        rows.append(
            f'<clipPath id="scan-mulax-info-{i}"><rect x="548" y="{y - 19}" width="0" height="27">'
            f'<animate attributeName="width" from="0" to="580" begin="{begin:.3f}s" dur="0.32s" fill="freeze"/>'
            f'</rect></clipPath>\n'
            f'    <g clip-path="url(#scan-mulax-info-{i})">\n'
            f'      <text x="548" y="{y}" font-family="{mono}" font-size="14" font-weight="750" fill="#2dd4bf">{e(label)}</text>\n'
            f'      <line x1="660" y1="{y - 4}" x2="824" y2="{y - 4}" stroke="#5eead4" stroke-opacity="0.3" stroke-dasharray="2 5"/>\n'
            f'      <text x="842" y="{y}" font-family="{mono}" font-size="14" fill="#ccfbf1">{e(val)}</text>\n'
            f'    </g>'
        )
    return tpl.replace("{{INFO_ROWS}}", "\n".join(rows))


def main():
    # Use default stats; in production these would come from GitHub API
    d = DEFAULT_STATS.copy()

    os.makedirs(OUT, exist_ok=True)

    # Generate stats.svg
    stats = build_stats(d)
    with open(os.path.join(OUT, "stats.svg"), "w", encoding="utf-8") as f:
        f.write(stats)
    print(f"wrote gitskins/stats.svg ({len(stats)} bytes)")

    # Generate system-scan.svg
    sysinfo = build_sysinfo(d)
    with open(os.path.join(OUT, "system-scan.svg"), "w", encoding="utf-8") as f:
        f.write(sysinfo)
    print(f"wrote gitskins/system-scan.svg ({len(sysinfo)} bytes)")

    print("all sections OK")


if __name__ == "__main__":
    main()