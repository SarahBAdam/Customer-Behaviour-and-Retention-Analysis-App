import streamlit as st
import pandas as pd
from churn_analysis import churn_summary

st.title("Customer Retention Analysis")

data = pd.read_csv("data/customers.csv")
rate = churn_summary(data)

st.metric("Churn Rate", f"{rate:.2%}")
st.dataframe(data)
