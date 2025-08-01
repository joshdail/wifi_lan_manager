import sys
import json
import ipaddress
import psutil
from wifi_lan_manager.scanner.core import run_scan
from wifi_lan_manager.scanner.utils import detect_local_cidr  # You need to implement this

def validate_cidr(cidr: str) -> str:
    try:
        ipaddress.IPv4Network(cidr)
        return cidr
    except ValueError:
        print(json.dumps({"error": "Invalid network CIDR"}), file=sys.stderr)
        sys.exit(1)

def validate_interface(iface: str) -> str:
    interfaces = psutil.net_if_addrs().keys()
    if iface not in interfaces:
        print(json.dumps({"error": f"Invalid network interface: {iface}"}), file=sys.stderr)
        sys.exit(1)
    return iface

def main():
    """
    Run a full network scan and return results as JSON.
    Usage:
        python cli.py <CIDR> [interface]
        OR
        python cli.py            # autodetects CIDR and interface
    """
    if len(sys.argv) == 1:
        # Auto-detect network CIDR and interface
        cidr, iface = detect_local_cidr()
    elif len(sys.argv) == 2:
        cidr = validate_cidr(sys.argv[1])
        iface = None
    elif len(sys.argv) == 3:
        cidr = validate_cidr(sys.argv[1])
        iface = validate_interface(sys.argv[2])
    else:
        print("Usage: python cli.py <network_cidr> [interface]", file=sys.stderr)
        sys.exit(1)

    try:
        results = run_scan(cidr, iface)
        print(json.dumps(results, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
