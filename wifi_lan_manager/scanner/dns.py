import asyncio
import aiodns

async def bulk_reverse_dns(ip_list):
    """
    Perform asynchronous reverse DNS lookups on a list of IPs.

    Args:
        ip_list (list of str): IP addresses.

    Returns:
        dict[ip] = hostname or None
    """
    resolver = aiodns.DNSResolver()

    async def reverse(ip):
        try:
            result = await resolver.gethostbyaddr(ip)
            return ip, result.name
        except Exception:
            return ip, None

    tasks = [reverse(ip) for ip in ip_list]
    results = await asyncio.gather(*tasks)
    return {ip: hostname for ip, hostname in results}

async def enrich_with_hostnames(devices):
    ips = [d['ip'] for d in devices]
    hostnames = await bulk_reverse_dns(ips)
    for device in devices:
        device['hostname'] = hostnames.get(device['ip'])
    return devices
