import pandas as pd
import streamlit as st

df = pd.DataFrame({"Name": ["Alice", "Bob", "Charlie"], "Age": [25, 30, 35]})

st.dataframe(df)

count = len(df)
st.metric("people online", count, delta=count - 5)

if count >= 5:
    st.success("All systems normal")
elif count >= 3:
    st.warning("Some devices need attention")
else:
    st.error("Critical: fewer than 3 online")

threshold = st.slider("Minimum age", min_value=20, max_value=40, value=20)
search = st.text_input("Filter by name")

filtered_df = df[df["Age"] >= threshold]
if search:
    filtered_df = filtered_df[filtered_df["Name"].str.contains(search, case=False, na=False)]

st.metric("Rows matched", len(filtered_df))
st.dataframe(filtered_df)

sales = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

cities = sorted(sales["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)

sales_filtered = sales[sales["city"].isin(chosen) & (sales["sales"] >= minimum)]
st.metric("Rows shown", len(sales_filtered))

if sales_filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(sales_filtered.set_index("day")["sales"])
    st.bar_chart(sales_filtered.groupby("city")["sales"].sum())