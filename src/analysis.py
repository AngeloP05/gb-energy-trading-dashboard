import pandas as pd

def summarise_day(day_rows):
    correlation = day_rows['netImbalanceVolume'].corr(day_rows['systemBuyPrice'])
    zero_price_count = (day_rows['systemBuyPrice'] == 0).sum()
    nonzero_price = day_rows['systemBuyPrice'] != 0
    nonzero_rows = day_rows[nonzero_price]
    filtered_corr = nonzero_rows['netImbalanceVolume'].corr(nonzero_rows['systemBuyPrice'])
    return {
        'full_correlation': correlation,
        'zero_price_count': zero_price_count,
        'nonzero_price_correlation': filtered_corr
    }

def build_daily_summary(prices_history):
    daily_summaries = []

    for date, day_rows in prices_history.groupby('settlementDate'):
        summary = summarise_day(day_rows)
        summary['settlementDate'] = date
        daily_summaries.append(summary)

    daily_summary = pd.DataFrame(daily_summaries)
    daily_summary['correlation_change'] = (daily_summary['nonzero_price_correlation'] - daily_summary['full_correlation'])
    return daily_summary
