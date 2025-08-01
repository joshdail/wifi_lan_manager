import os
import re
import requests
from datetime import datetime, timedelta

OUI_URL = "https://standards-oui.ieee.org/oui/oui.txt"
CACHE_DIR = os.path.expanduser("~/.cache/wifi_lan_manager")
CACHE_FILE = os.path.join(CACHE_DIR, "oui.txt")
CACHE_MAX_AGE_DAYS = 30

def download_oui_data():
    os.makedirs(CACHE_DIR, exist_ok=True)

    if os.path.exists(CACHE_FILE):
        mtime = datetime.fromtimestamp(os.path.getmtime(CACHE_FILE))
        if datetime.now() - mtime < timedelta(days=CACHE_MAX_AGE_DAYS):
            return CACHE_FILE

    print("Downloading fresh OUI data...")
    response = requests.get(OUI_URL, timeout=10)
    response.raise_for_status()

    with open(CACHE_FILE, "w") as f:
        f.write(response.text)

    return CACHE_FILE

def parse_oui_file(path):
    vendor_map = {}
    pattern = re.compile(r"^(?P<prefix>[0-9A-F]{6})\s+\(base 16\)\s+(?P<vendor>.+)$", re.IGNORECASE)

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            match = pattern.match(line.strip())
            if match:
                prefix = match.group("prefix").upper()
                vendor = match.group("vendor").strip()
                prefix_colon = ":".join(prefix[i:i+2] for i in range(0, 6, 2))
                vendor_map[prefix_colon] = vendor

    return vendor_map

def load_oui_database():
    path = download_oui_data()
    return parse_oui_file(path)

def lookup_vendor(mac, db):
    try:
        return db.get(mac.upper()[0:8])
    except Exception:
        return None

def enrich_with_vendors(devices, vendor_db):
    for d in devices:
        d['vendor'] = lookup_vendor(d['mac'], vendor_db)
    return devices
