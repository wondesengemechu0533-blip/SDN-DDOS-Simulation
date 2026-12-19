
print("=" * 45)
print("SDN DDoS DETECTION AND MITIGATION SIMULATION")
print("=" * 45)

# STEP 1: Network Topology
print("\nSTEP 1: NETWORK TOPOLOGY")
import topology

# STEP 2: SDN Controller
print("\nSTEP 2: SDN CONTROLLER")
from sdn_controller import SDNController

controller = SDNController()
controller.show_network()
controller.find_route("S1", "S6")

# STEP 3: Routing Comparison
print("\nSTEP 3: ROUTING COMPARISON")
import routing_comparison

# STEP 4: Traffic Generation
print("\nSTEP 4: TRAFFIC GENERATION")
from attack_traffic import normal_traffic, attack_traffic

normal = normal_traffic()
attack = attack_traffic()

print("Normal Traffic:", len(normal))
print("Attack Traffic:", len(attack))
print("Total Traffic:", len(normal) + len(attack))

# STEP 5: Threshold-Based Detection
print("\nSTEP 5: THRESHOLD-BASED DETECTION")
from ddos_detection import detect_attack
threshold_result = detect_attack()

# STEP 6: Threshold-Based Mitigation
print("\nSTEP 6: THRESHOLD-BASED MITIGATION")
from automatic_mitigation import mitigate_attack
mitigate_attack(threshold_result)

# STEP 7: Entropy-Based Detection
print("\nSTEP 7: ENTROPY-BASED DETECTION")
from entropy_detection import detect_entropy_attack
entropy_result = detect_entropy_attack()

# STEP 8: Entropy-Based Mitigation
print("\nSTEP 8: ENTROPY-BASED MITIGATION")
from ddos_mitigation import run_mitigation
run_mitigation()

# STEP 9: Performance Results
print("\nSTEP 9: PERFORMANCE METRICS")
import performance_metrics

# STEP 10: Final Result
print("\nSTEP 10: SIMULATION COMPLETED")
print("All simulation modules executed.")
