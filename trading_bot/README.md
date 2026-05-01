# Binance Futures Testnet Trading Bot

## 📌 Overview

This project is a Python-based CLI trading bot that interacts with the Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders with proper input validation, logging, and error handling.

---

## 🚀 Features

* Place **BUY** and **SELL** orders
* Supports **MARKET** and **LIMIT** order types
* CLI-based input using `argparse`
* Structured code (separate modules for client, orders, logging)
* Logging of API requests, responses, and errors
* Exception handling for invalid inputs and API failures

---

## 🛠️ Tech Stack

* Python 3.x
* python-binance library
* Binance Futures Testnet API

---

## ⚙️ Setup Instructions

1. Clone the repository:

```
git clone <your-repo-link>
cd trading_bot
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Add your Binance Testnet API keys in:

```
bot/client.py
```

4. Get test funds:

* Go to Binance Futures Testnet
* Use **Faucet** to add USDT balance

---

## ▶️ Usage

### MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### LIMIT Order

```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 20000
```

---

## 📊 Sample Output

```
Placing Order...
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.01}

✅ Order Successful
Order ID: 12345678
Status: NEW
Executed Qty: 0.0000
ℹ️ Order placed successfully but not executed yet (Testnet behavior)
```

---

## 📁 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
├── bot.log
```

---

## 🧾 Logging

* All API requests, responses, and errors are logged in:

```
bot.log
```

---

## ⚠️ Note on Testnet Behavior

Orders on Binance Futures Testnet may remain in `"NEW"` status and not execute immediately due to limited liquidity. This is expected behavior and does not indicate failure.

---

## ✅ Evaluation Coverage

This project fulfills:

* Order placement (MARKET & LIMIT)
* CLI-based input handling
* Logging and error handling
* Clean and modular code structure

---

## 📌 Assumptions

* User has valid Binance Futures Testnet API credentials
* Testnet account has sufficient USDT balance
* Internet connection is stable

---

## 🙌 Author

Sarthak Kalyani
