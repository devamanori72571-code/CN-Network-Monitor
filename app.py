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
    layout="wide"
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
# TITLE
# ============================================================

st.title("🌐 Network Traffic Monitor")

st.caption(
    "Network packet analysis using Python, Scapy, Pandas, Plotly and Streamlit"
)


# ============================================================
# CAPTURE BUTTON
# ============================================================

if st.button("🔄 Capture 500 New Packets", type="primary"):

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
        st.session_state["capture_time"] = datetime.now().strftime(
            "%H:%M:%S"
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
]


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


col1, col2, col3, col4 = st.columns(4)


col1.metric(
    "📦 Packets",
    f"{total_packets:,}"
)


col2.metric(
    "💾 Total Traffic",
    f"{total_bytes:,} B"
)


col3.metric(
    "📊 Average Packet",
    f"{average_packet_size:.2f} B"
)


col4.metric(
    "🌐 Unique IPs",
    unique_ips
)


st.divider()


# ============================================================
# PROTOCOL DISTRIBUTION
# ============================================================

st.subheader("📡 Protocol Distribution")


protocol_counts = (
    filtered_data["Protocol"]
    .value_counts()
    .reset_index()
)


protocol_counts.columns = [
    "Protocol",
    "Packets"
]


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


st.plotly_chart(
    fig_protocol,
    width="stretch"
)


# ============================================================
# PACKET SIZE DISTRIBUTION
# ============================================================

st.subheader("📦 Packet Size Distribution")


fig_size = px.histogram(
    filtered_data,
    x="Packet Size",
    nbins=20,
    title="Distribution of Packet Sizes"
)


st.plotly_chart(
    fig_size,
    width="stretch"
)


# ============================================================
# TRAFFIC VOLUME BY PROTOCOL
# ============================================================

st.subheader("📊 Traffic Volume by Protocol")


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
    title="Total Traffic by Protocol"
)


st.plotly_chart(
    fig_traffic,
    width="stretch"
)


# ============================================================
# SOURCE AND DESTINATION IPs
# ============================================================

col1, col2 = st.columns(2)


with col1:

    st.subheader("🌐 Top Source IPs")

    source_ips = (
        filtered_data["Source IP"]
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
        width="stretch",
        hide_index=True
    )


with col2:

    st.subheader("🎯 Top Destination IPs")

    destination_ips = (
        filtered_data["Destination IP"]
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
        width="stretch",
        hide_index=True
    )


# ============================================================
# DESTINATION PORTS
# ============================================================

st.subheader("🔌 Most Used Destination Ports")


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
    width="stretch",
    hide_index=True
)


# ============================================================
# RAW PACKET DATA
# ============================================================

st.divider()

st.subheader("📋 Captured Packet Data")


st.dataframe(
    filtered_data,
    width="stretch",
    hide_index=True
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "CN Network Monitor • Computer Networks Portfolio Project"
)