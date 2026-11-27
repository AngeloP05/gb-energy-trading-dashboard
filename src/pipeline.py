from datetime import datetime, timedelta
from fetch_elexon import fetch_price_history
from validation import validate_price_history
from analysis import build_daily_summary
import pandas as pd

start_date = datetime(2026, 10, 1)


def generate_dates(start_date, number_of_days):
    dates = []
    for i in range(number_of_days):
        current_date = start_date + timedelta(days=i)
        dates.append(current_date.strftime('%Y-%m-%d'))
    return dates

def run_pipeline(dates):

    prices_history = fetch_price_history(dates)
    validate_price_history(prices_history)
    daily_summary = build_daily_summary(prices_history)

    return prices_history, daily_summary

def export_results(prices_history, daily_summary):
    prices_history.to_csv('data/processed/elexon_prices_october_2026.csv', index=False)

    daily_summary.to_csv('data/processed/elexon_daily_summary_october_2026.csv', index=False)

    daily_summary.to_excel('data/processed/elexon_daily_summary_october_2026.xlsx', sheet_name='Daily Summary', index=False)

    print('Files exported successfully.')

def load_saved_date():
    prices_history = pd.read_csv('data/processed/elexon_prices_october_2026.csv')
    daily_summary = pd.read_csv('data/processed/elexon_daily_summary_october_2026.csv')
    
    return prices_history, daily_summary

#print('Total rows:', len(prices_history))
#print('Unique dates:', prices_history['settlementDate'].nunique())
#print(daily_summary.shape)




if __name__ == "__main__":
    start_date = datetime(2026, 10, 1)
    dates = generate_dates(start_date, 31)

    prices_history, daily_summary = run_pipeline(dates)
    export_results(prices_history, daily_summary)
    price_history, daily_summary = load_saved_date()


    print('Dates generated:', len(dates))
    print('First date:', dates[0])
    print('Last date:', dates[-1])

    print('Loaded rows:', len(prices_history))
    print('Loaded dates:', prices_history['settlementDate'].nunique())
    print('Summary shape:', daily_summary.shape)
