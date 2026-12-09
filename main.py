#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic, stdlib only. Validates the gate (UTF-8, 1-1000 chars,
not only whitespace) and that each numbered step carries a price and a
quoted outreach script before writing.
"""
import os
import sys
from pathlib import Path

ENTRY = """$0: Netlify Forms, free subdomain, AI template. $200+$150+$150=$500 paid when live. 30/stepx10min=5h previews+2h finish fits 16/23/31h; 1 yes/step. Nos: listing Call/WA, wa.me test, skip landlines; name: reviews/site else business name.
1 H0-16 Google Maps dentists 4.5+; evening calls->voicemail. Services+tap-to-call+Forms booking $200. '[Name], [Clinic]: [312] reviews, no booking button. Yours: [link]. $200 if kept, live today. YES+WhatsApp no.?'
2 H17-40 Maps plumbers; emergencies->rivals. Services+area+tap-to-call+Forms quote $150. '[Name], [Firm]: no Maps website. Call page [link]. $150 when live, $0 upfront. YES+best WhatsApp no. to go live?'
3 H41-72 Maps restaurants; callers ask prices->priced rivals. Dishes+prices+WA order $150. '[Name], [Restaurant]: no Google menu tab/prices. Menu+ordering: [link]. $150 when live. YES+specials?'
Yes: finish 2h, link, collect; domain optional, client-paid later. Bump H13/H37/H69: 'Preview free till H16/H40/H72, same price when live. Go live?'"""

MAX_CHARS = 1000


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    for line in text.splitlines():
        if line[:2] in ("1 ", "2 ", "3 "):
            if "$" not in line or "'" not in line:
                raise ValueError(f"step missing price or script: {line[:40]}")
    if "$200+$150+$150=$500" not in text:
        raise ValueError("price math missing")
    for token in ("H0-16", "H17-40", "H41-72", "Google Maps", "WhatsApp"):
        if token not in text:
            raise ValueError(f"timeline/platform token missing: {token}")
    for token in (
        "Netlify Forms",
        "free subdomain",
        "wa.me test",
        "skip landlines",
        "30/step",
        "best WhatsApp no. to go live",
        "menu tab/prices",
        "client-paid later",
        "Bump H13/H37/H69",
        "same price when live",
    ):
        if token not in text:
            raise ValueError(f"fix token missing: {token}")


def write_entry(text: str) -> Path:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        tmp = out_dir / ".entry.txt.tmp"
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(target)
        return target
    except OSError:
        target = Path("entry.txt")
        target.write_text(text, encoding="utf-8")
        return target


def main() -> int:
    validate(ENTRY)
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
