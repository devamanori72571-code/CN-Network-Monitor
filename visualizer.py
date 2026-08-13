import pandas as pd
import matplotlib.pyplot as plt

# Load network data
data = pd.read_csv("data/network_traffic.csv")

# -------------------------------
# 1. Protocol Distribution
# -------------------------------

protocol_counts = data["Protocol"].value_counts()

plt.figure(figsize=(8, 5))
protocol_counts.plot(kind="bar")

plt.title("Network Traffic by Protocol")
plt.xlabel("Protocol")
plt.ylabel("Number of Packets")
plt.tight_layout()

plt.savefig("screenshots/protocol_distribution.png")
plt.show()


# -------------------------------
# 2. Packet Size Distribution
# -------------------------------

plt.figure(figsize=(8, 5))

plt.hist(data["Packet Size"], bins=10)

plt.title("Packet Size Distribution")
plt.xlabel("Packet Size (bytes)")
plt.ylabel("Number of Packets")
plt.tight_layout()

plt.savefig("screenshots/packet_size_distribution.png")
plt.show()