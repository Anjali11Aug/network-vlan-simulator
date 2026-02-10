import yaml
import random
import json
from collections import defaultdict


class Device:
    def __init__(self, name, vlan, ip):
        self.name = name
        self.vlan = vlan
        self.ip = ip
        self.status = "UP"


class NetworkSimulator:

    def __init__(self, config_file):
        self.devices = []
        self.vlans = defaultdict(list)
        self.logs = []

        self.load_and_assign(config_file)

    # -------------------------
    # VLAN creation + IP assign
    # -------------------------
    def load_and_assign(self, file):
        with open(file) as f:
            data = yaml.safe_load(f)

        counters = defaultdict(int)

        for d in data["devices"]:
            vlan = d["vlan"]

            counters[vlan] += 1
            ip = f"192.168.{vlan}.{counters[vlan]+1}"

            device = Device(d["name"], vlan, ip)

            self.devices.append(device)
            self.vlans[vlan].append(device)

            self.logs.append({
                "event": "DEVICE_ADDED",
                "device": d["name"],
                "vlan": vlan,
                "ip": ip
            })

    # -------------------------
    # Simulated ping
    # -------------------------
    def ping(self, d1, d2):
        if d1.vlan != d2.vlan:
            return False, "Blocked (Different VLAN)"

        latency = random.randint(1, 20)
        return True, f"{latency} ms"

    # -------------------------
    # Generate fake switch config
    # -------------------------
    def generate_config(self):
        config = []

        for d in self.devices:
            cfg = f"""
interface {d.name}
 switchport access vlan {d.vlan}
 ip address {d.ip}
"""
            config.append(cfg)

        return "\n".join(config)

    # -------------------------
    # Health check
    # -------------------------
    def health_check(self):
        results = []

        for d in self.devices:
            for other in self.devices:
                if d != other:
                    success, info = self.ping(d, other)

                    results.append({
                        "src": d.name,
                        "dst": other.name,
                        "result": info if success else "FAILED"
                    })

        return results

    # -------------------------
    # Save logs
    # -------------------------
    def save_logs(self):
        with open("network_log.json", "w") as f:
            json.dump(self.logs, f, indent=4)
