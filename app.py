import streamlit as st
import pandas as pd

st.set_page_config(
    page_title='GB Electricity Trading Dashboard',
    layout='wide'
)

st.title('GB Electricity Trading Dashboard')
st.caption('Elexon imbalance settlement data | Ocotber 2026')

prices_history = pd.read_csv('data/processed/elexon_prices_october_2026.csv')

daily_summary = pd.read_csv('data/processed/elexon_daily_summary_october_2026.csv')

st.subheader('Imbalance Price by Settlement Period')



selected_date = st.selectbox(
    'Select a settlement date',
    daily_summary['settlementDate'].unique()
)

filtered_summary = daily_summary[daily_summary['settlementDate'] == selected_date]

filtered_prices = prices_history[
    prices_history['settlementDate'] == selected_date
]

st.line_chart(
    filtered_prices,
    x='settlementPeriod',
    y='systemBuyPrice'
)

st.subheader('Daily Market Summary')
st.dataframe(filtered_summary)
