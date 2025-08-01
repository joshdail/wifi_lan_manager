import asyncio
from .arp import arp_scan
from .dns import enrich_with_hostnames
from .vendor import load_oui_database, enrich_with_vendors

def run_scan(network_cidr: str, iface: str = None):
    """
    Perform a full scan with ARP, reverse DNS, and vendor enrichment.
    """
    devices = arp_scan(network_cidr, iface)
    devices = asyncio.run(enrich_with_hostnames(devices))
    vendor_db = load_oui_database()
    devices = enrich_with_vendors(devices, vendor_db)
    return devices
