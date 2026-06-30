import argparse
import sys
import time
from scanner import NetworkScanner

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

BANNER = f"""{CYAN}
  _  _ ___ _____  ___  ___ _  _ _  _ ___ ___ 
 | \| | __|_   _|/ __|/ __| || | \| | __| _ \\
 | .` | _|  | |  \__ \ (__| __ | .` | _||   /
 |_|\_|___| |_|  |___/\___|_||_|_|\_|___|_|_\\
{RESET}   Multi-Threaded Subnet Host Discovery Tool v1.0
"""

def main():
    print(BANNER)
    parser = argparse.ArgumentParser(description="Subnet Network Host Discovery Scanner")
    parser.add_argument("subnet", help="Target Subnet CIDR (e.g. 192.168.1.0/24 or 127.0.0.1/32)")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Concurrent scanner threads (Default: 50)")
    args = parser.parse_args()

    try:
        print(f"[*] Target Subnet: {YELLOW}{args.subnet}{RESET}")
        print(f"[*] Scanning active network hosts...\n")

        start_time = time.time()
        scanner = NetworkScanner(args.subnet)
        hosts = scanner.scan_subnet(threads=args.threads)
        elapsed = time.time() - start_time

        print(f"{GREEN}{'IP ADDRESS':<18}{'STATUS':<10}{'ACTIVE PORT':<15}{'HOSTNAME'}{RESET}")
        print("-" * 60)
        for h in hosts:
            print(f"{GREEN}{h['ip']:<18}{h['status']:<10}{str(h['active_port']):<15}{h['hostname']}{RESET}")

        print("-" * 60)
        print(f"[*] Subnet scan complete in {YELLOW}{elapsed:.2f}{RESET} seconds.")
        print(f"[*] Online hosts discovered: {GREEN}{len(hosts)}{RESET}")

    except Exception as e:
        print(f"{RED}[-] Error: {e}{RESET}")
        sys.exit(1)

if __name__ == "__main__":
    main()
