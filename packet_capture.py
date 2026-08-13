from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, DNS
import csv
from datetime import datetime


packets_data = []


def process_packet(packet):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    source = "Unknown"
    destination = "Unknown"
    protocol = "Other"
    source_port = ""
    destination_port = ""

    # Get IP addresses
    if IP in packet:
        source = packet[IP].src
        destination = packet[IP].dst

    elif IPv6 in packet:
        source = packet[IPv6].src
        destination = packet[IPv6].dst

    # Identify protocol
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

    packets_data.append([
        timestamp,
        source,
        destination,
        protocol,
        source_port,
        destination_port,
        len(packet)
    ])

    print(
        f"{protocol:5} | "
        f"{source} -> {destination} | "
        f"Size: {len(packet)} bytes"
    )


print("==========================================")
print("     NETWORK TRAFFIC MONITOR")
print("==========================================")
print("Capturing 500 packets...")
print("Browse normally while capture is running.\n")


sniff(
    iface="Intel(R) Wi-Fi 6E AX211 160MHz",
    count=500,
    prn=process_packet
)


with open("data/network_traffic.csv", "w", newline="") as file:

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


print("\n==========================================")
print("Capture complete!")
print("500 packets saved successfully.")
print("File: data/network_traffic.csv")
print("==========================================")