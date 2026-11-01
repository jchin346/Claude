"""Shared config and helpers for the review-tone research pipeline."""
import json
import os
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "output"

# SEC asks automated clients to identify themselves with a contact address.
SEC_USER_AGENT = os.environ.get("SEC_USER_AGENT", "review-tone research contact@example.com")

# Basket shown in the reel. Brands are for mapping products; verify Amazon exposure per company.
BASKET = [
    # ticker, SEC CIK, familiar brands
    ("LOGI", 1032975, "Logitech M510, MX Master"),
    ("SN", 1957132, "Shark, Ninja"),
    ("HELE", 916789, "OXO, Hydro Flask, Osprey"),
    ("HBB", 1709164, "Hamilton Beach, Proctor Silex"),
    ("NWL", 814453, "Rubbermaid, Sharpie, Coleman"),
    ("SPB", 109177, "Spectrum pet/home brands"),
    ("SONY", 313838, "Sony electronics"),
    ("PG", 80424, "Tide, Oral-B, Gillette"),
    ("CL", 21665, "Colgate"),
    ("CHD", 313927, "Arm & Hammer, TheraBreath"),
    ("CLX", 21076, "Clorox, Glad, Brita"),
    ("YETI", 1670592, "YETI"),
]
TICKERS = [b[0] for b in BASKET]
CIK = {b[0]: b[1] for b in BASKET}


def http_get(url, headers=None, retries=4, timeout=30):
    """GET with exponential backoff. Returns bytes."""
    hdrs = {"User-Agent": SEC_USER_AGENT}
    hdrs.update(headers or {})
    delay = 2
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if attempt == retries:
                raise
            time.sleep(delay)
            delay *= 2


def http_json(url, headers=None, data=None, method=None, timeout=60):
    hdrs = {"User-Agent": SEC_USER_AGENT, "Content-Type": "application/json"}
    hdrs.update(headers or {})
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, headers=hdrs, data=body, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())
