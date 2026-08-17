import os
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# CONFIGURATION
# ============================================================

DATA_FILE = "data/network_traffic.csv"
SCREENSHOT_FOLDER = "screenshots"


# ============================================================
# CREATE OUTPUT FOLDER
# ============================================================

os.makedirs(
    SCREENSHOT_FOLDER,
    exist_ok=True
)


# ============================================================
# LOAD NETWORK DATA
# ============================================================

data = pd.read_csv(DATA_FILE)


print("=" * 50)
print("       NETWORK TRAFFIC VISUALIZATION")
print("=" * 50)


# ============================================================
# 1. PROTOCOL DISTRIBUTION
# ============================================================

protocol_counts = data["Protocol"].value_counts()


plt.figure(figsize=(8, 5))

protocol_counts.plot(
    kind="bar"
)

plt.title(
    "Network Traffic by Protocol"
)

plt.xlabel(
    "Protocol"
)

plt.ylabel(
    "Number of Packets"
)

plt.tight_layout()

plt.savefig(
    os.path.join(
        SCREENSHOT_FOLDER,
        "protocol_distribution.png"
    ),
    dpi=150
)

plt.show()

plt.close()


# ============================================================
# 2. PACKET SIZE DISTRIBUTION
# ============================================================

plt.figure(figsize=(8, 5))

plt.hist(
    data["Packet Size"],
    bins=10
)

plt.title(
    "Packet Size Distribution"
)

plt.xlabel(
    "Packet Size (bytes)"
)

plt.ylabel(
    "Number of Packets"
)

plt.tight_layout()

plt.savefig(
    os.path.join(
        SCREENSHOT_FOLDER,
        "packet_size_distribution.png"
    ),
    dpi=150
)

plt.show()

plt.close()


# ============================================================
# COMPLETION MESSAGE
# ============================================================

print("\nVisualization complete!")

print(
    f"Charts saved in: {SCREENSHOT_FOLDER}/"
)

print("=" * 50)