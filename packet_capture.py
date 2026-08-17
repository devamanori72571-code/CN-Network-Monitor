from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, DNS
import csv
import os
from datetime import datetime


# ============================================================
# CONFIGURATION
# ============================================================

CAPTURE_COUNT = 500

# Change this if your network interface name is different.
NETWORK_INTERFACE = "Intel(R) Wi-Fi 6E AX211 160MHz"

OUTPUT_FILE = "data/network_traffic.csv"


# ============================================================
# PACKET STORAGE
# ============================================================

packets_data = []


# ============================================================
# PACKET PROCESSING
# ============================================================

def process_packet(packet):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    source = "Unknown"
    destination = "Unknown"
    protocol = "Other"

    source_port = ""
    destination_port = ""

    # --------------------------------------------------------
    # Get IP addresses
    # --------------------------------------------------------

    if IP in packet:

        source = packet[IP].src
        destination = packet[IP].dst

    elif IPv6 in packet:

        source = packet[IPv6].src
        destination = packet[IPv6].dst


    # --------------------------------------------------------
    # Identify protocol
    # --------------------------------------------------------

    if DNS in packet:

        protocol = "DNS"

    elif TCP in packet:

        protocol = "TCP"

        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport

    elif UDP in packet:

        protocol = "UDP"

        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport

    elif ICMP in packet:

        protocol = "ICMP"


    # --------------------------------------------------------
    # Store packet information
    # --------------------------------------------------------

    packets_data.append([
        timestamp,
        source,
        destination,
        protocol,
        source_port,
        destination_port,
        len(packet)
    ])


    # --------------------------------------------------------
    # Console output
    # --------------------------------------------------------

    print(
        f"{protocol:5} | "
        f"{source} -> {destination} | "
        f"Size: {len(packet)} bytes"
    )


# ============================================================
# START CAPTURE
# ============================================================

print("=" * 42)
print("       NETWORK TRAFFIC MONITOR")
print("=" * 42)

print(f"Capturing {CAPTURE_COUNT} packets...")
print("Browse normally while capture is running.\n")


try:

    sniff(
        iface=NETWORK_INTERFACE,
        count=CAPTURE_COUNT,
        prn=process_packet
    )

except Exception as error:

    print("\nPacket capture failed.")
    print(f"Error: {error}")

    raise


# ============================================================
# SAVE DATA
# ============================================================

os.makedirs(
    os.path.dirname(OUTPUT_FILE),
    exist_ok=True
)


with open(
    OUTPUT_FILE,
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Timestamp",
        "Source IP",
        "Destination IP",
        "Protocol",
        "Source Port",
        "Destination Port",
        "Packet Size"
    ])

    writer.writerows(packets_data)


# ============================================================
# COMPLETION MESSAGE
# ============================================================

print("\n" + "=" * 42)
print("Capture complete!")
print(f"{len(packets_data)} packets saved successfully.")
print(f"File: {OUTPUT_FILE}")
print("=" * 42)