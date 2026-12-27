#!/usr/bin/env python3
"""Update the public credential wallet from credentials.json.

Usage:
  python3 update_wallet.py

Add or edit credentials only in credentials.json. The script regenerates
credential cards and renewal status without exposing private identifiers.
"""
from __future__ import annotations
import json
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "credentials.json"
HTML = ROOT / "index.html"
START = '<section class="grid">'
END = '</section>'

def display_date(value: str | None) -> str:
    if not value:
        return "No printed expiration"
    return datetime.strptime(value, "%Y-%m-%d").strftime("%B %-d, %Y")

def status_label(item: dict) -> tuple[str, str]:
    expires = item.get("expires")
    state = item.get("status", "current")
    if state == "member": return "MEMBER", "status"
    if state == "completed": return "COMPLETED", "status"
    if state == "verify-renewal": return "VERIFY RENEWAL", "status warn"
    if expires:
        days = (date.fromisoformat(expires) - date.today()).days
        if days < 0: return "EXPIRED / VERIFY", "status danger"
        if days <= 120: return "RENEWAL DUE", "status warn"
    return "CURRENT", "status"

def card(item: dict) -> str:
    label, cls = status_label(item)
    return f'''<article class="card"><div class="card-top"><div><h3>{item["name"]}</h3><div class="issuer">{item["issuer"]}</div></div><span class="{cls}">{label}</span></div><div class="meta"><div><div class="label">Expires</div><div class="value">{display_date(item.get("expires"))}</div></div><div><div class="label">Renew by</div><div class="value">{display_date(item.get("renew_by")) if item.get("renew_by") else "—"}</div></div><div><div class="label">Category</div><div class="value">{item["category"]}</div></div></div></article>'''

data = json.loads(DATA.read_text())
html = HTML.read_text()
a = html.index(START)
b = html.index(END, a) + len(END)
new_grid = START + "\n" + "\n".join(card(x) for x in data["credentials"]) + "\n" + END
html = html[:a] + new_grid + html[b:]
html = html.replace('Last updated: December 2026', 'Last updated: ' + date.today().strftime('%B %Y'))
HTML.write_text(html)
print(f'Updated {HTML} with {len(data["credentials"])} credentials')
