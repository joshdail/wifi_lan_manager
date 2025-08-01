from scapy.all import ARP, Ether, srp, Scapy_Exception
import sys

def arp_scan(network_cidr: str, iface: str = None, timeout: int = 2):
    """
    Scan the network for live hosts using ARP requests.

    Args:
        network_cidr (str): The network range to scan, e.g. "192.168.1.0/24"
        iface (str, optional): Interface to send packets from. Defaults to None.
        timeout (int, optional): Timeout in seconds for responses. Defaults to 2.

    Returns:
        list of dict: Each dict contains 'ip', 'mac'
    """
    packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=network_cidr)
    try:
        answered, _ = srp(packet, timeout=timeout, iface=iface, verbose=False)
    except Scapy_Exception as e:
        if "Permission denied" in str(e):
            print("ERROR: Permission denied when accessing network device.\n"
                  "You must run this script with elevated privileges (e.g., via sudo).")
            sys.exit(1)
        else:
            raise

    return [{'ip': recv.psrc, 'mac': recv.hwsrc} for _, recv in answered]
