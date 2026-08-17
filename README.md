# 🌐 Network Traffic Monitor

A Python-based **Computer Networks project** that captures, analyzes, and visualizes network traffic using **Scapy, Pandas, Matplotlib, Plotly, and Streamlit**.

The project combines **Computer Networks concepts with Python-based data analysis and visualization** to provide both command-line traffic analysis and an interactive web dashboard.

---

## 🚀 Features

- 📡 Capture live network packets using Scapy
- 📦 Analyze packet size and traffic volume
- 🔌 Identify protocols such as TCP, UDP, DNS, ICMP, and other traffic
- 🌐 Analyze source and destination IP addresses
- 🔢 Analyze destination ports
- 📊 Generate static traffic visualizations using Matplotlib
- 📈 Generate interactive visualizations using Plotly
- 🔎 Filter traffic by protocol
- 🔄 Capture 500 new packets directly from the dashboard
- 📋 View captured packet information in an interactive table
- 📊 View traffic statistics through an interactive Streamlit dashboard

---

## 🏗️ Project Architecture

```text
                    Network Interface
                           ↓
                         Scapy
                           ↓
                    Packet Capture
                           ↓
                  network_traffic.csv
                     /          \
                    /            \
                   ↓              ↓
             analyzer.py    visualizer.py
                   ↓              ↓
          Traffic Analysis    Static Charts
                   \              /
                    \            /
                     ↓          ↓
                      app.py
                        ↓
                Streamlit Dashboard
                        ↓
              Interactive Visualization

              🛠️ Technologies Used


🛠️ Technologies Used
Technology	             Purpose
Python	              Core programming language
Scapy	              Network packet capture
Pandas         	Data processing and analysis
Matplotlib	       Static data visualization
Plotly	              Interactive visualizations
Streamlit	       Interactive web dashboard
Npcap	              Windows packet capture support


📁 Project Structure
CN-Network-Monitor/
│
├── data/
│   └── network_traffic.csv        # Generated locally, not tracked
│
├── screenshots/
│   ├── protocol_distribution.png
│   └── packet_size_distribution.png
│
├── app.py                         # Streamlit dashboard
├── analyzer.py                    # Traffic analysis
├── packet_capture.py              # Packet capture using Scapy
├── visualizer.py                  # Static visualizations
├── requirements.txt               # Python dependencies
├── .gitignore
└── README.md


⚙️ Installation
1. Clone the repository
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd CN-Network-Monitor
2. Create a virtual environment
python -m venv cn-monitor
3. Activate the environment on Windows
cn-monitor\Scripts\activate
4. Install dependencies
pip install -r requirements.txt
5. Install Npcap

Windows users need Npcap for packet capture.

During installation, enable:

Install Npcap in WinPcap API-compatible Mode

Packet capture may also require appropriate permissions depending on the Windows environment.


▶️ Running the Project
Capture Network Packets
python packet_capture.py

The captured traffic is saved locally as:

data/network_traffic.csv

The current implementation captures 500 packets.

Analyze Captured Traffic
python analyzer.py

This generates a command-line analysis report containing:

Packet statistics
Protocol distribution
Top source IPs
Top destination IPs
Destination port analysis
Traffic volume by protocol
Generate Static Visualizations
python visualizer.py

This generates:

screenshots/protocol_distribution.png
screenshots/packet_size_distribution.png
Launch the Interactive Dashboard
streamlit run app.py

The dashboard provides protocol filtering, packet statistics, traffic visualization, IP analysis, port analysis, and packet-level data.

📊 Dashboard

The Streamlit dashboard provides:

📦 Total packet count
💾 Total traffic volume
📏 Average packet size
🌐 Unique IP addresses
📡 Protocol distribution
📦 Packet-size distribution
📊 Traffic volume by protocol
📤 Top source IPs
📥 Top destination IPs
🔌 Most-used destination ports
📋 Captured packet data
Dashboard Preview

Final dashboard screenshots will be added here after the dashboard is finalized.


🔐 Privacy Note

Captured network traffic can contain information specific to the computer and network where the project is executed.

For this reason, raw captured traffic data is not included in the repository.

The .gitignore file excludes:

data/network_traffic.csv

Users should generate their own dataset locally when running the project.

🎯 Learning Objectives

This project demonstrates practical Computer Networks concepts including:

Packet capture and packet structure
IP addressing
TCP and UDP
DNS
Network ports
Network traffic analysis
Client-server network communication
Network monitoring

It also demonstrates the use of Python, data processing, and data visualization to analyze real network traffic.

🔮 Future Improvements

Possible future versions could include:

Real-time packet streaming
DNS query analysis
HTTP/HTTPS traffic statistics
Traffic anomaly detection
Bandwidth monitoring
IP geolocation
Alert system for unusual traffic
Historical traffic comparison

👨‍💻 Author
Dev Manori

Computer Science Engineering | Data Science

⭐ If you find this project useful, consider starring the repository.
