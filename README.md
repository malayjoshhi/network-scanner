# 📡 Multi-Threaded Subnet Network Scanner

A fast network discovery tool in Python designed to sweep CIDR subnets (e.g. `192.168.1.0/24`), identify online live hosts, and resolve local hostnames.

---

## 🌟 Features

- Multi-threaded host status sweeps across IP network subnets.
- Automates reverse DNS lookups to resolve local server/router names.
- Tabular CLI output summarizing subnet landscape.

---

## 🚀 Quick Start

```bash
# Scan local loopback subnet
python main.py 127.0.0.1/32

# Scan full local network subnet
python main.py 192.168.1.0/24 -t 100
```
