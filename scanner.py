import socket
import concurrent.futures
import ipaddress
from typing import List, Dict, Any

class NetworkScanner:
    """
    Scans a local IP subnet to discover active online hosts and resolve hostnames.
    """
    def __init__(self, subnet: str, timeout: float = 0.5):
        self.subnet = subnet
        self.timeout = timeout

    def check_host(self, ip_str: str) -> Dict[str, Any]:
        """Checks if a host responds on common connection ports (80, 443, 22, 445, 135)."""
        common_ports = [80, 443, 22, 445, 135]
        for port in common_ports:
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                    sock.settimeout(self.timeout)
                    if sock.connect_ex((ip_str, port)) == 0:
                        hostname = self._resolve_hostname(ip_str)
                        return {"ip": ip_str, "status": "ONLINE", "hostname": hostname, "active_port": port}
            except Exception:
                pass
        return {}

    def _resolve_hostname(self, ip_str: str) -> str:
        try:
            return socket.gethostbyaddr(ip_str)[0]
        except Exception:
            return "N/A"

    def scan_subnet(self, threads: int = 50) -> List[Dict[str, Any]]:
        try:
            network = ipaddress.ip_network(self.subnet, strict=False)
        except ValueError as e:
            raise ValueError(f"Invalid CIDR subnet notation: {self.subnet}")

        active_hosts = []
        ip_list = [str(ip) for ip in network.hosts()]

        with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
            future_to_ip = {executor.submit(self.check_host, ip): ip for ip in ip_list}
            for future in concurrent.futures.as_completed(future_to_ip):
                res = future.result()
                if res:
                    active_hosts.append(res)

        return sorted(active_hosts, key=lambda x: ipaddress.ip_address(x['ip']))
