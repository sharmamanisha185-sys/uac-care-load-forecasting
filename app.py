
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="UAC Care Forecasting",
    layout="wide"
)

DATA_FILE = Path(__file__).parent / "uac_dataset_extracted_from_pdf.csv"

df = pd.read_csv(DATA_FILE)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

st.title("UAC Care Load & Placement Demand")
st.caption("Predictive Forecasting of Care Load & Placement Demand")

st.sidebar.header("Dashboard Navigation")
page = st.sidebar.radio(
    "Select Page",
    [
        "Care Load Overview",
        "Transfers & Discharges",
        "Forecasting",
        "Dataset"
    ]
)

if page == "Care Load Overview":
    st.subheader("Care Load Overview")

    latest_load = df["children_in_hhs_care"].iloc[-1]
    highest_load = df["children_in_hhs_care"].max()
    latest_transfers = df["transferred_from_cbp_to_hhs"].iloc[-1]
    latest_discharges = df["hhs_discharged"].iloc[-1]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Latest Reported HHS Care", f"{latest_load:,.0f}")
    c2.metric("Highest Reported Care Load", f"{highest_load:,.0f}")
    c3.metric("Latest Transfers", f"{latest_transfers:,.0f}")
    c4.metric("Latest Discharges", f"{latest_discharges:,.0f}")
    start_date = st.date_input(
    "Start Date",
    value=df["date"].min().date(),
    min_value=df["date"].min().date(),
    max_value=df["date"].max().date()
)

    end_date = st.date_input(
    "End Date",
    value=df["date"].max().date(),
    min_value=df["date"].min().date(),
    max_value=df["date"].max().date()
)

    filtered_df = df[
    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date)
]
    st.subheader("Reported HHS Care Load Trend")
    chart_data = df.set_index("date")[["children_in_hhs_care"]]
    st.line_chart(chart_data)

    st.caption(
        "Reporting dates are irregular. This chart shows reported observations, "
        "not a daily interpolated series."
    )

elif page == "Transfers & Discharges":
    st.subheader("Transfers & Discharges")

    flow_data = df.set_index("date")[
        ["transferred_from_cbp_to_hhs", "hhs_discharged"]
    ]
    st.line_chart(flow_data)

    st.subheader("Latest Reported Records")
    st.dataframe(df.tail(10), width="stretch")

elif page == "Forecasting":
    st.subheader("Baseline Care Load Forecast")

    df["baseline_forecast"] = df["children_in_hhs_care"].shift(1)

    forecast_data = df[
        ["date", "children_in_hhs_care", "baseline_forecast"]
    ].tail(30)

    st.write(
        "This baseline predicts each reported observation "
        "using the previous reported care-load value."
    )

    st.line_chart(
        forecast_data.set_index("date")[
            ["children_in_hhs_care", "baseline_forecast"]
        ]
    )

    st.dataframe(
        forecast_data,
        use_container_width=True
    )

else:
    st.subheader("Processed Dataset")
    st.write(f"Records: {len(df)}")
    st.write(f"Columns: {len(df.columns)}")
    st.dataframe(df, width="stretch")
