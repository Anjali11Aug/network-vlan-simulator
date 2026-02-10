# Network VLAN Simulator & Monitoring Dashboard (Python)

A Python-based network simulation tool that models VLAN segmentation, automatic IP assignment, device connectivity testing, and configuration generation with a live Flask monitoring dashboard.

This project demonstrates core networking concepts and how network automation logic can be implemented programmatically without physical hardware.

---

## 📌 Why this project?

Modern network engineers and network automation engineers do not manually configure every device.

Instead, they:
- automate configurations
- dynamically assign IPs
- segment networks using VLANs
- validate connectivity
- monitor health using dashboards

This project simulates those real-world tasks in software using Python to understand:
- VLAN behavior
- logical network segmentation
- automated configuration generation
- monitoring workflows

It bridges **networking fundamentals + Python automation**.

---

## 📌 What problem does it solve?

In real networks:
- multiple departments share the same switch
- devices must be isolated for security
- manual configuration is slow and error-prone

We need:
✔ automatic IP management  
✔ VLAN segmentation  
✔ connectivity validation  
✔ monitoring  

This simulator recreates these processes programmatically.

---

## 📌 Networking concept explained (VLAN)

### What is VLAN?

VLAN (Virtual Local Area Network) is a logical grouping of devices into separate broadcast domains, even if they share the same physical switch.

### Behavior:

Devices in same VLAN:
→ can communicate

Devices in different VLANs:
→ cannot communicate (unless routed)

### Example:

VLAN 10 → HR  
VLAN 20 → Finance  

HR cannot directly access Finance.

This improves:
- security
- performance
- isolation
- management

---

## 📌 How this project simulates real networks

| Real Network Concept | Simulator Implementation |
|----------------------|--------------------------|
| Switch VLAN table | Python dictionary (vlan → devices) |
| DHCP IP assignment | Automatic IP generator |
| Device configs | Generated switch-style config text |
| Connectivity tests | Simulated ping logic |
| Monitoring tools | Flask dashboard |
| Logs | JSON log file |

This is a software-level simulation of real network behavior.

---

## 📌 Features

### ✅ VLAN Segmentation
Devices are grouped into VLANs logically.

### ✅ Automatic IP Assignment
IPs are automatically generated per VLAN:
192.168.<vlan>.<host>

### ✅ Simulated Connectivity Tests
- Same VLAN → success
- Different VLAN → blocked
- Random latency added to mimic real networks

### ✅ Configuration Generation
Automatically generates switch-like configuration:
interface PC1
switchport access vlan 10
ip address 192.168.10.2


### ✅ Monitoring Dashboard
Flask web UI displays:
- connectivity status
- latency
- generated configs

### ✅ Logging
Network setups saved into:
network_log.json

## 📌 Example Output

<img width="1899" height="881" alt="image" src="https://github.com/user-attachments/assets/c5003e82-4e13-4a63-a3f9-d7aa552bc425" />


<img width="1895" height="867" alt="image" src="https://github.com/user-attachments/assets/9f24872b-b284-4eb9-9eb0-3e73c66eadca" />

