import streamlit as st
import pandas as pd
import plotly.express as px
import subprocess
import sys
from datetime import datetime


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Network Traffic Monitor",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM STYLING
# ============================================================

st.markdown(
    """
    <style>

    /* Main page */
    .main {
        padding-top: 1rem;
    }

    /* Header */
    .dashboard-header {
        padding: 10px 0 20px 0;
    }

    .dashboard-title {
        font-size: 2.6rem;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .dashboard-subtitle {
        font-size: 1rem;
        opacity: 0.70;
        margin-bottom: 15px;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: rgba(128, 128, 128, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.18);
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        font-size: 0.95rem;
    }

    div[data-testid="stMetricValue"] {
        font-size: 1.65rem;
        font-weight: 700;
    }

    /* Section spacing */
    .section-title {
        font-size: 1.45rem;
        font-weight: 650;
        margin-top: 15px;
        margin-bottom: 10px;
    }

    /* Footer */
    .footer {
        text-align: center;
        opacity: 0.55;
        padding: 20px 0;
        font-size: 0.85rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# LOAD NETWORK DATA
# ============================================================

def load_data():
    try:
        return pd.read_csv("data/network_traffic.csv")
    except FileNotFoundError:
        return pd.DataFrame()


data = load_data()


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="dashboard-header">
        <div class="dashboard-title">🌐 Network Traffic Monitor</div>
        <div class="dashboard-subtitle">
            Interactive network packet analysis and traffic visualization
            using Python, Scapy, Pandas, Plotly and Streamlit
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# CAPTURE BUTTON
# ============================================================

capture_col1, capture_col2 = st.columns([1, 5])

with capture_col1:

    if st.button(
        "🔄 Capture 500 New Packets",
        type="primary",
        use_container_width=True
    ):

        with st.spinner(
            "Capturing 500 packets... Browse normally while capture is running."
        ):

            result = subprocess.run(
                [sys.executable, "packet_capture.py"],
                capture_output=True,
                text=True
            )

        if result.returncode == 0:

            st.session_state["capture_success"] = True

            st.session_state["capture_time"] = (
                datetime.now().strftime("%H:%M:%S")
            )

            st.session_state["capture_error"] = ""

            data = load_data()

        else:

            st.session_state["capture_success"] = False

            st.session_state["capture_error"] = result.stderr


# ============================================================
# CAPTURE STATUS
# ============================================================

if st.session_state.get("capture_success"):

    capture_time = st.session_state.get(
        "capture_time",
        ""
    )

    st.success(
        f"✅ Capture completed successfully — "
        f"500 packets saved at {capture_time}"
    )


if st.session_state.get("capture_success") is False:

    st.error("❌ Packet capture failed.")

    with st.expander("Show capture details"):

        st.code(
            st.session_state.get(
                "capture_error",
                "Unknown error"
            )
        )


# ============================================================
# CHECK DATA
# ============================================================

if data.empty:

    st.warning(
        "No network traffic data available. "
        "Click 'Capture 500 New Packets' to begin."
    )

    st.stop()


st.divider()


# ============================================================
# SIDEBAR FILTER
# ============================================================

st.sidebar.header("🔎 Traffic Filters")

protocols = sorted(
    data["Protocol"]
    .dropna()
    .unique()
)

selected_protocols = st.sidebar.multiselect(
    "Select Protocols",
    protocols,
    default=protocols
)


filtered_data = data[
    data["Protocol"].isin(selected_protocols)
].copy()


# ============================================================
# PRIVACY-SAFE IP DISPLAY
# ============================================================

# Create a separate copy for dashboard display.
# The original captured data remains unchanged.

display_data = filtered_data.copy()

ip_mapping = {}

all_ips = pd.concat(
    [
        display_data["Source IP"],
        display_data["Destination IP"]
    ]
).dropna().unique()


for index, ip in enumerate(all_ips, start=1):

    if ip not in ["Unknown", ""]:

        ip_mapping[ip] = f"IP-{index:03d}"


display_data["Source IP"] = (
    display_data["Source IP"]
    .map(ip_mapping)
    .fillna(display_data["Source IP"])
)

display_data["Destination IP"] = (
    display_data["Destination IP"]
    .map(ip_mapping)
    .fillna(display_data["Destination IP"])
)


# ============================================================
# SUMMARY STATISTICS
# ============================================================

total_packets = len(filtered_data)

total_bytes = filtered_data["Packet Size"].sum()

average_packet_size = (
    filtered_data["Packet Size"].mean()
    if total_packets > 0
    else 0
)

unique_ips = len(
    set(filtered_data["Source IP"].dropna())
    |
    set(filtered_data["Destination IP"].dropna())
)


# ============================================================
# KPI CARDS
# ============================================================

st.markdown(
    '<div class="section-title">📊 Network Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "📦 Total Packets",
    f"{total_packets:,}"
)

col2.metric(
    "💾 Total Traffic",
    f"{total_bytes:,} B"
)

col3.metric(
    "📏 Average Packet",
    f"{average_packet_size:.2f} B"
)

col4.metric(
    "🌐 Unique IPs",
    f"{unique_ips:,}"
)


st.divider()


# ============================================================
# PROTOCOL ANALYSIS
# ============================================================

st.markdown(
    '<div class="section-title">📡 Protocol Analysis</div>',
    unsafe_allow_html=True
)

protocol_counts = (
    filtered_data["Protocol"]
    .value_counts()
    .reset_index()
)

protocol_counts.columns = [
    "Protocol",
    "Packets"
]


col1, col2 = st.columns(2)


# ------------------------------------------------------------
# PROTOCOL BAR CHART
# ------------------------------------------------------------

with col1:

    fig_protocol = px.bar(
        protocol_counts,
        x="Protocol",
        y="Packets",
        text="Packets",
        title="Packets by Protocol"
    )

    fig_protocol.update_traces(
        textposition="outside"
    )

    fig_protocol.update_layout(
        margin=dict(l=20, r=20, t=60, b=20),
        height=420
    )

    st.plotly_chart(
        fig_protocol,
        use_container_width=True
    )


# ------------------------------------------------------------
# PROTOCOL DONUT CHART
# ------------------------------------------------------------

with col2:

    fig_donut = px.pie(
        protocol_counts,
        names="Protocol",
        values="Packets",
        hole=0.55,
        title="Protocol Distribution"
    )

    fig_donut.update_layout(
        margin=dict(l=20, r=20, t=60, b=20),
        height=420
    )

    st.plotly_chart(
        fig_donut,
        use_container_width=True
    )


# ============================================================
# PACKET SIZE DISTRIBUTION
# ============================================================

st.markdown(
    '<div class="section-title">📦 Packet Size Analysis</div>',
    unsafe_allow_html=True
)

fig_size = px.histogram(
    filtered_data,
    x="Packet Size",
    nbins=20,
    title="Distribution of Packet Sizes"
)

fig_size.update_layout(
    margin=dict(l=20, r=20, t=60, b=20),
    height=430
)

st.plotly_chart(
    fig_size,
    use_container_width=True
)


# ============================================================
# TRAFFIC VOLUME BY PROTOCOL
# ============================================================

st.markdown(
    '<div class="section-title">📊 Traffic Volume Analysis</div>',
    unsafe_allow_html=True
)

traffic_by_protocol = (
    filtered_data
    .groupby("Protocol")["Packet Size"]
    .sum()
    .reset_index()
)

traffic_by_protocol.columns = [
    "Protocol",
    "Total Bytes"
]


fig_traffic = px.bar(
    traffic_by_protocol,
    x="Protocol",
    y="Total Bytes",
    text="Total Bytes",
    title="Total Traffic Volume by Protocol"
)

fig_traffic.update_traces(
    textposition="outside"
)

fig_traffic.update_layout(
    margin=dict(l=20, r=20, t=60, b=20),
    height=430
)

st.plotly_chart(
    fig_traffic,
    use_container_width=True
)


# ============================================================
# IP ANALYSIS
# ============================================================

st.markdown(
    '<div class="section-title">🌐 IP Traffic Analysis</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# TOP SOURCE IPS
# ------------------------------------------------------------

with col1:

    st.subheader("📤 Top Source IPs")

    source_ips = (
        display_data["Source IP"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    source_ips.columns = [
        "Source IP",
        "Packets"
    ]

    st.dataframe(
        source_ips,
        use_container_width=True,
        hide_index=True
    )


# ------------------------------------------------------------
# TOP DESTINATION IPS
# ------------------------------------------------------------

with col2:

    st.subheader("📥 Top Destination IPs")

    destination_ips = (
        display_data["Destination IP"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    destination_ips.columns = [
        "Destination IP",
        "Packets"
    ]

    st.dataframe(
        destination_ips,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# DESTINATION PORTS
# ============================================================

st.markdown(
    '<div class="section-title">🔌 Port Analysis</div>',
    unsafe_allow_html=True
)

ports = (
    filtered_data["Destination Port"]
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

ports.columns = [
    "Destination Port",
    "Packets"
]

st.dataframe(
    ports,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# RAW PACKET DATA
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">📋 Captured Packet Data</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Showing {len(display_data):,} packets based on the selected protocol filters. "
    "IP addresses are anonymized for privacy."
)

st.dataframe(
    display_data,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        CN Network Monitor • Computer Networks Portfolio Project
        <br>
        Built with Python • Scapy • Pandas • Plotly • Streamlit
    </div>
    """,
    unsafe_allow_html=True
)