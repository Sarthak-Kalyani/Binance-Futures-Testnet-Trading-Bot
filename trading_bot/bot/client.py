from binance.client import Client

API_KEY = "2vaE3MJjVcjDyG1v5omoMZEYAKv7MN5g2zoQAHVzRhBrgBkOqiGQiz84f95AY9fu"
API_SECRET = "VMTDteEQ1HbaVsa1eETfH6I9KBF5d9YAXBLvZONnzuc7JkGOH1ymDI2qbr31KYCl"

def get_client():
    client = Client(API_KEY, API_SECRET)
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return client