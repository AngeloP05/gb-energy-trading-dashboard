import requests
import pandas as pd

def fetch_elexon_prices(date):
    base_url = 'https://data.elexon.co.uk/bmrs/api/v1/balancing/settlement/system-prices/'
    url = f'{base_url}{date}'
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data



def fetch_price_history(dates):

    all_records = []

    for date in dates:
       
       data = fetch_elexon_prices(date)
       all_records.extend(data['data'])
       print(data['data'][0]['settlementDate'])
       print(len(data['data']))

    prices_history = pd.DataFrame(all_records)
    return prices_history

