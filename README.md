
# SDN DDoS Attack Detection and Mitigation Simulation

## 1. Project Overview

This project simulates DDoS attack detection and mitigation in a Software-Defined Networking (SDN) environment.

It demonstrates how normal traffic and attack traffic can be analyzed, how entropy-based detection identifies suspicious traffic, and how simulated mitigation blocks attack packets.

It also compares Reactive Routing and Shortest Path Routing.

## 2. Project Objectives

- Simulate an SDN network topology.
- Generate normal and attack traffic.
- Analyze network traffic.
- Detect DDoS attacks using entropy.
- Demonstrate automatic attack mitigation.
- Compare routing performance.

## 3. Network Topology

The simulated network contains 12 hosts:

- 6 Legitimate Clients (h1–h6)
- 4 Attackers (h7–h10)
- 2 Target Servers (h11–h12)

## 4. Technologies Used

- Python
- Visual Studio Code
- PowerShell
- Python Standard Libraries

## 5. Main Features

1. Network Topology Simulation
2. Normal Traffic Analysis
3. DDoS Attack Traffic Simulation
4. Entropy-Based DDoS Detection
5. Sliding Window Detection
6. Automatic Mitigation Simulation
7. Routing Performance Comparison
8. Final Simulation Results

## 6. Routing Comparison

| Metric | Reactive Routing | Shortest Path Routing |
|---|---:|---:|
| Latency | 26 ms | 16 ms |
| Throughput | 80 packets/sec | 100 packets/sec |
| Packet Loss | 20% | 10% |

## 7. How to Run

Open the project folder in VS Code.

Open the terminal and run:

```bash
python main_simulation.py
```

## 8. Important Note

This project is a Python-based simulation. The routing metrics are illustrative values defined in the code, not measurements from a real SDN network.

The mitigation process changes simulated packet counters only. It does not install real OpenFlow rules or block actual network traffic.

## 9. Conclusion

The simulation demonstrates the basic concepts of SDN DDoS detection, entropy analysis, mitigation, and routing comparison.

Based on the illustrative values used, Shortest Path Routing performs better than Reactive Routing in latency, throughput, and packet loss.
