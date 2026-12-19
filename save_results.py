import pandas as pd

data = {
    "Routing Method": ["Reactive Routing", "Shortest Path Routing"],
    "Throughput (packets/sec)": [2397.26, 2694.88],
    "Packet Loss (%)": [20, 10],
    "Latency (ms)": [25, 15]
}

df = pd.DataFrame(data)

df.to_csv("performance_results.csv", index=False)

print("Performance results saved successfully!")
print(df)