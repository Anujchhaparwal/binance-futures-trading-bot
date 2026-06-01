# Binance Futures Testnet Trading Bot

## Overview

This project is a simplified trading bot built in Python for Binance Futures Testnet (USDT-M).

The application supports:

* Market Orders
* Limit Orders
* BUY and SELL operations
* Input validation
* Logging
* Error handling
* Command Line Interface (CLI)

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── .env
├── requirements.txt
└── README.md
```

---

## Setup

1. Create virtual environment

```bash
python -m venv venv
```

2. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Create `.env`

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

---

## Run

```bash
python cli.py
```

---

## Example Market Order

```text
BTCUSDT
BUY
MARKET
0.001
```

---

## Example Limit Order

```text
BTCUSDT
BUY
LIMIT
0.001
50000
```

---
## Sample Outputs

### Market Order

See: screenshots/market_order.png

### Limit Order

See: screenshots/limit_order.png

## Assumptions

* Binance Futures Testnet account is active.
* Valid API credentials are configured in `.env`.
* User enters valid Binance Futures symbols.
