from datetime import datetime
from zoneinfo import ZoneInfo
from datetime import timedelta
from datetime import timezone

def count_duplicate_periods(prices_history):
    duplicate_prices = prices_history.duplicated(subset=['settlementDate','settlementPeriod']).sum()
    return duplicate_prices

def check_period_coverage(day_rows, expected_periods):
    actual_periods = set(day_rows['settlementPeriod'])
    expected_price_set = set(expected_periods)
    
    unexpected_price_periods = actual_periods - expected_price_set 
    missing_price_periods = expected_price_set - actual_periods
    return missing_price_periods, unexpected_price_periods

def get_expected_periods(date):
    london = ZoneInfo('Europe/London')

    start = datetime.fromisoformat(date).replace(tzinfo=london)
    end = start + timedelta(days=1)

    start_utc = start.astimezone(timezone.utc)
    end_utc = end.astimezone(timezone.utc)

    hours = (end_utc - start_utc).total_seconds()/3600

    number_of_periods = int(hours*2)

    return set(range(1, number_of_periods + 1))

def validate_price_history(prices_history):
    print('Duplicate date-period pairs:', count_duplicate_periods(prices_history))
    for date, day_rows in prices_history.groupby('settlementDate'):
        expected_periods = get_expected_periods(date)
        missing, unexpected = check_period_coverage(day_rows, expected_periods)
        print(date, 'Missing:', missing, 'Unexpected:', unexpected)