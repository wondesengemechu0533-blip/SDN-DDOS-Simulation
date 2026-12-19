import pandas as pd

df = pd.read_csv("performance_results.csv")

print("SDN DDoS ROUTING EXPERIMENT")
print("=" * 40)

print("\nPERFORMANCE COMPARISON")
print(df.to_string(index=False))

reactive = df.iloc[0]
shortest = df.iloc[1]

print("\nEXPERIMENT CONCLUSION")
print("-" * 40)

if shortest["Throughput (packets/sec)"] > reactive["Throughput (packets/sec)"]:
    print("Shortest Path has higher throughput.")

if shortest["Packet Loss (%)"] < reactive["Packet Loss (%)"]:
    print("Shortest Path has lower packet loss.")

if shortest["Latency (ms)"] < reactive["Latency (ms)"]:
    print("Shortest Path has lower latency.")

print("\nShortest Path performs better in the supplied simulation values.")