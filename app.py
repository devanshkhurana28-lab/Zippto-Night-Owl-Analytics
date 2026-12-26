
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto | Night Owl Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv("reports/dashboard_orders.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

st.title("Zippto | Night Owl Analytics")
st.subheader("Night-time Grocery Delivery Performance")

st.sidebar.header("Dashboard Filters")

cities = st.sidebar.multiselect(
    "Select City",
    sorted(df["city"].dropna().unique()),
    default=sorted(df["city"].dropna().unique())
)

periods = st.sidebar.multiselect(
    "Select Time Period",
    sorted(df["time_period"].dropna().unique()),
    default=sorted(df["time_period"].dropna().unique())
)

groups = st.sidebar.multiselect(
    "Experiment Group",
    sorted(df["experiment_group"].dropna().unique()),
    default=sorted(df["experiment_group"].dropna().unique())
)

filtered = df[
    df["city"].isin(cities)
    & df["time_period"].isin(periods)
    & df["experiment_group"].isin(groups)
].copy()

if filtered.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

orders = filtered["order_id"].nunique()
net_gmv = filtered["net_gmv"].sum()
aov = filtered["gmv"].sum() / orders
margin = filtered["contribution_margin"].sum() / orders
on_time = filtered["on_time"].astype(str).str.lower().isin(
    ["true", "1"]
).mean() * 100

st.markdown("### Key Performance Indicators")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Delivered Orders", f"{orders:,}")
c2.metric("Net GMV", f"₹{net_gmv:,.0f}")
c3.metric("AOV", f"₹{aov:,.2f}")
c4.metric("Contribution / Order", f"₹{margin:,.2f}")
c5.metric("On-Time Delivery", f"{on_time:.2f}%")

st.divider()

st.markdown("### City Performance")

city_summary = (
    filtered.groupby("city")
    .agg(
        Orders=("order_id", "nunique"),
        Net_GMV=("net_gmv", "sum"),
        Contribution=("contribution_margin", "sum")
    )
    .reset_index()
)

left, right = st.columns(2)

with left:
    st.markdown("#### Delivered Orders by City")
    st.bar_chart(city_summary.set_index("city")["Orders"])

with right:
    st.markdown("#### Contribution by City")
    st.bar_chart(city_summary.set_index("city")["Contribution"])

st.divider()

st.markdown("### Night vs Day Performance")

period_summary = (
    filtered.groupby("time_period")
    .agg(
        Orders=("order_id", "nunique"),
        GMV=("gmv", "sum"),
        Contribution=("contribution_margin", "sum")
    )
)

period_summary["Contribution per Order"] = (
    period_summary["Contribution"] / period_summary["Orders"]
)

st.dataframe(period_summary, use_container_width=True)

st.markdown("### Weekly Order Trend")

weekly = (
    filtered.groupby("week_start")["order_id"]
    .nunique()
    .sort_index()
)

st.line_chart(weekly)

st.markdown("### Experiment Group Performance")

experiment_summary = (
    filtered.groupby("experiment_group")
    .agg(
        Orders=("order_id", "nunique"),
        GMV=("gmv", "sum"),
        Contribution=("contribution_margin", "sum")
    )
)

st.dataframe(experiment_summary, use_container_width=True)

st.caption(
    "Zippto Night Owl Analytics | Data-driven evaluation "
    "of night-time grocery delivery operations."
)
