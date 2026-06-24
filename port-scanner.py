#!/usr/bin/env python3
"""Simple TCP port scanner using sockets."""

import socket
import sys
from concurrent.futures import ThreadPoolExecutor

def scan_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((host, port))
        s.close()
        if result == 0:
            return port
    except:
        pass
    return None

def scan(host, ports):
    print(f"Scanning {host}...")
    open_ports = []
    with ThreadPoolExecutor(max_workers=50) as executor:
        futures = {executor.submit(scan_port, host, p): p for p in ports}
        for future in futures:
            result = future.result()
            if result:
                open_ports.append(result)
                print(f"  Port {result} - OPEN")
    return sorted(open_ports)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 port-scanner.py <host> [ports]")
        sys.exit(1)
    host = sys.argv[1]
    ports = range(1, 1025) if len(sys.argv) < 3 else [int(p) for p in sys.argv[2].split(',')]
    open_ports = scan(host, ports)
    print(f"\nOpen ports: {open_ports}")
