# 🌐 Network Traffic Monitor

A Python-based **Computer Networks project** that captures, analyzes, and visualizes network traffic using **Scapy, Pandas, Plotly, and Streamlit**.

## 🚀 Features

* 📡 Capture live network packets using Scapy
* 📦 Analyze packet size and traffic volume
* 🔌 Identify network protocols such as TCP, UDP, DNS and ICMP
* 🌐 Analyze source and destination IP addresses
* 🔢 Analyze destination ports
* 📊 Generate interactive network traffic visualizations
* 🔎 Filter traffic by protocol
* 🔄 Capture 500 new packets directly from the dashboard
* 📋 View captured packet information in an interactive table

## 🏗️ Project Architecture

```text
Network Interface
       ↓
     Scapy
       ↓
 Packet Capture
       ↓
      CSV
       ↓
     Pandas
       ↓
Traffic Analysis
       ↓
Plotly + Streamlit
       ↓
Interactive Dashboard
```

## 🛠️ Technologies Used

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Core programming language      |
| Scapy      | Network packet capture         |
| Pandas     | Data processing and analysis   |
| Plotly     | Interactive visualizations     |
| Streamlit  | Web dashboard                  |
| Npcap      | Windows packet capture support |

## 📁 Project Structure

```text
CN-Network-Monitor/
│
├── data/
│
├── screenshots/
│
├── app.py
├── analyzer.py
├── packet_capture.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd CN-Network-Monitor
```

### 2. Create a virtual environment

```bash
python -m venv cn-monitor
```

### 3. Activate the environment on Windows

```bash
cn-monitor\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Npcap

Windows users need Npcap for packet capture.

During installation, enable:

```text
Install Npcap in WinPcap API-compatible Mode
```

## ▶️ Running the Project

### Capture network packets

```bash
python packet_capture.py
```

The captured data is stored locally as:

```text
data/network_traffic.csv
```

### Analyze the captured traffic

```bash
python analyzer.py
```

### Launch the dashboard

```bash
streamlit run app.py
```

The dashboard provides protocol filtering, packet statistics, IP analysis, port analysis, traffic visualizations, and packet-level data.

## 📊 Dashboard

The dashboard displays:

* Total packets
* Total traffic volume
* Average packet size
* Unique IP addresses
* Protocol distribution
* Packet-size distribution
* Traffic volume by protocol
* Top source IPs
* Top destination IPs
* Most-used destination ports

## 🔐 Privacy Note

Captured network traffic can contain information specific to the computer and network where the project is executed.

For this reason, raw captured traffic data is **not included in the repository**.

The `.gitignore` file excludes:

```text
data/network_traffic.csv
```

Users should generate their own dataset locally.

## 🎯 Learning Objectives

This project demonstrates practical Computer Networks concepts including:

* Packet switching
* IP addressing
* TCP and UDP
* DNS
* Network ports
* Packet structure
* Network traffic analysis
* Client-server communication
* Network monitoring

It also combines Computer Networks with **Python and data visualization**.

## 🔮 Future Improvements

Possible future versions could include:

* Real-time packet streaming
* DNS query analysis
* HTTP/HTTPS traffic statistics
* Traffic anomaly detection
* Bandwidth monitoring
* IP geolocation
* Alert system for unusual traffic
* Historical traffic comparison

## 👨‍💻 Author

**Dev Manori**

Computer Science Engineering | Data Science

---

⭐ If you find this project useful, consider starring the repository.
