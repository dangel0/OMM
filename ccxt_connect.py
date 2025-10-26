import ccxt

from dotenv import dotenv_values
import requests

class AlpacaConnector:
    def __init__(self):
        self.config = dotenv_values('.env')
        self.api_key = self.config['AP_KEY']
        self.api_secret = self.config['AP_SECRET']

    def connect_alpaca_paper(self): 
        # paper (override base URL so ccxt uses paper endpoint)
        alpaca = ccxt.alpaca({
            'apiKey': self.api_key,
            'secret': self.api_secret,
            'urls': {
                'api': 'https://paper-api.alpaca.markets'   # override base url to paper
            }
        })
        alpaca.set_sandbox_mode(True)
        return alpaca
    
    def get_latest_price(self, symbol):
        url = f"https://data.alpaca.markets/v2/stocks/{symbol}/trades/latest"

        headers = {
            "accept": "application/json",
            "APCA-API-KEY-ID": self.api_key,
            "APCA-API-SECRET-KEY": self.api_secret
        }

        response = requests.get(url, headers=headers)

        return response.json()['trade']['p']

    def get_options(self, symbol, expiry):
        url = f"https://paper-api.alpaca.markets/v2/options/contracts?underlying_symbols={symbol}&expiration_date={expiry}&limit=1000"

        headers = {
            "accept": "application/json",
            "APCA-API-KEY-ID": self.api_key,
            "APCA-API-SECRET-KEY": self.api_secret
        }

        response = requests.get(url, headers=headers)

        return response.json()
    
    def get_option_latest(self, symbol):
        url = f"https://data.alpaca.markets/v1beta1/options/trades/latest?symbols={symbol}&feed=indicative"

        headers = {
            "accept": "application/json",
            "APCA-API-KEY-ID": self.api_key,
            "APCA-API-SECRET-KEY": self.api_secret
        }

        response = requests.get(url, headers=headers)

        return response.json()['trades'][symbol]['p']
    




