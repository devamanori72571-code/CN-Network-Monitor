import pandas as pd

data = pd.read_csv("data/network_traffic.csv")

print("\n" + "=" * 55)
print("        NETWORK TRAFFIC ANALYSIS REPORT")
print("=" * 55)

# Basic statistics
print(f"\nTotal Packets       : {len(data)}")
print(f"Total Traffic      : {data['Packet Size'].sum():,} bytes")
print(f"Average Packet Size: {data['Packet Size'].mean():.2f} bytes")
print(f"Largest Packet     : {data['Packet Size'].max()} bytes")
print(f"Smallest Packet    : {data['Packet Size'].min()} bytes")

# Protocol analysis
print("\n" + "-" * 55)
print("PROTOCOL DISTRIBUTION")
print("-" * 55)

protocols = data["Protocol"].value_counts()

for protocol, count in protocols.items():
    percentage = (count / len(data)) * 100
    print(f"{protocol:<10} : {count:>4} packets ({percentage:.2f}%)")

# Source IP analysis
print("\n" + "-" * 55)
print("TOP SOURCE IPs")
print("-" * 55)

print(data["Source IP"].value_counts().head(10).to_string())

# Destination IP analysis
print("\n" + "-" * 55)
print("TOP DESTINATION IPs")
print("-" * 55)

print(data["Destination IP"].value_counts().head(10).to_string())

# Destination port analysis
print("\n" + "-" * 55)
print("TOP DESTINATION PORTS")
print("-" * 55)

ports = data["Destination Port"].dropna()

if len(ports) > 0:
    print(ports.value_counts().head(10).to_string())
else:
    print("No port information available.")

# Traffic by protocol
print("\n" + "-" * 55)
print("TRAFFIC VOLUME BY PROTOCOL")
print("-" * 55)

traffic = data.groupby("Protocol")["Packet Size"].agg(
    ["count", "sum", "mean"]
)

traffic.columns = [
    "Packets",
    "Total Bytes",
    "Average Bytes"
]

print(traffic.sort_values("Total Bytes", ascending=False).to_string())

print("\n" + "=" * 55)
print("              ANALYSIS COMPLETE")
print("=" * 55)