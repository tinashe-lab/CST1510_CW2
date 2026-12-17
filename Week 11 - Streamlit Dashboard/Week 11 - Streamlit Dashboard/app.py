import time

import pandas as pd
import streamlit as st

st.set_page_config(page_title="My Dashboard")


@st.cache_data
def slow_load():
    time.sleep(1)
    return pd.DataFrame({
        "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
        "type": ["router", "switch", "access point", "router"],
        "open_issues": [12, 3, 0, 45],
    })


@st.cache_data
def refresh_feed():
    return pd.DataFrame({"ip": ["10.0.0.5", "10.0.0.9"], "severity": ["high", "low"]})


df = slow_load()

st.sidebar.title("Filters")
chosen = st.sidebar.selectbox("Type", ["all"] + sorted(df["type"].unique()))
minimum = st.sidebar.number_input("Minimum open issues", min_value=0, value=0, step=1)

filtered = df if chosen == "all" else df[df["type"] == chosen]
filtered = filtered[filtered["open_issues"] >= minimum]

st.title("Device Dashboard")

left, right = st.columns(2)
left.metric("Online", 11)
right.metric("Offline", 1)

col1, col2 = st.columns(2)
col1.metric("Devices shown", len(filtered))
col2.metric("Total open issues", int(filtered["open_issues"].sum()))