# week11_first_app.py
# I found it so weird at first how every click restarts the whole app!
import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

name = st.text_input("Your name")
if st.button("Scan now"):
    st.write("Scanning...")
    # week11_counter.py
# Had to look up session_state because my counter kept resetting!
import streamlit as st

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total:", st.session_state.count)
# week11_data_filter.py
# Live filtering is actually really cool once it works!
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

cities = sorted(df["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered = df[df["city"].isin(chosen) & (df["sales"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])