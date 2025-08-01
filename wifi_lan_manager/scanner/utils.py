import netifaces
import ipaddress

def detect_local_cidr() -> tuple[str, str]:
    """
    Auto-detect the primary network interface and return (cidr, iface).
    
    Returns:
        tuple: (CIDR string, interface name)
    Raises:
        RuntimeError if no suitable interface is found.
    """
    for iface in netifaces.interfaces():
        addrs = netifaces.ifaddresses(iface)
        if netifaces.AF_INET in addrs:
            for info in addrs[netifaces.AF_INET]:
                ip = info.get("addr")
                netmask = info.get("netmask")
                if ip and netmask and not ip.startswith("127."):
                    network = ipaddress.IPv4Network(f"{ip}/{netmask}", strict=False)
                    return str(network), iface
    raise RuntimeError("No valid network interface found")
