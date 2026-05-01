# Binance Futures Testnet Trading Bot

## 📌 Overview

A Python-based CLI trading bot that interacts with the Binance Futures Testnet (USDT-M).
It enables users to place MARKET and LIMIT orders with proper validation, logging, and error handling.

---

## 🚀 Features

* Place **BUY** and **SELL** orders
* Supports **MARKET** and **LIMIT** order types
* CLI interface using `argparse`
* Input validation (symbol, quantity, price)
* Structured modular code
* Logging of API requests, responses, and errors
* Graceful error handling

---

## 🛠️ Tech Stack

* Python 3.x
* `python-binance`
* Binance Futures Testnet API

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd trading_bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys

Add your Binance Futures Testnet API credentials in:

```
bot/client.py
```

### 4. Get Testnet Funds

* Visit Binance Futures Testnet
* Use the **Faucet** to add USDT balance

---

## ▶️ Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 20000
```

---

## 📊 Sample Output

```
===== ORDER SUMMARY =====
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.01
=========================

✅ Order Successful
Order ID      : 12345678
Status        : NEW
Executed Qty  : 0.0000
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
│   ├── validators.py
│
├── cli.py
├── requirements.txt
├── README.md
├── bot.log
```

---

## 🧾 Logging

All API interactions are logged in:

```
bot.log
```

Includes:

* Request details
* API responses
* Error messages

---

## ⚠️ Note on Testnet Behavior

Orders on Binance Futures Testnet may remain in `"NEW"` status and not execute immediately due to limited liquidity. This is expected behavior.

---

## 🔒 Security Note

Do **not** commit your API keys to the repository.
Replace them locally before running the application.

---

## ✅ Evaluation Coverage

This project demonstrates:

* Order placement (MARKET & LIMIT)
* CLI-based interaction
* Input validation
* Logging and error handling
* Clean and modular design

---

## 📌 Assumptions

* User has valid Binance Futures Testnet API credentials
* Testnet account has sufficient USDT balance
* Stable internet connection

---

## 👨‍💻 Author

Sarthak Kalyani
