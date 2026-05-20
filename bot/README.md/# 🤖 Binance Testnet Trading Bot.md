# 🤖 Binance Testnet Trading Bot

A Python CLI trading bot that places Market and Limit orders on Binance Spot Testnet.

## Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd trading_bot
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add API keys
Create a `.env` file in the root folder:
## How to Run

### Place a MARKET BUY order
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a LIMIT SELL order
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 77000
```

### Place a MARKET SELL order
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type MARKET --quantity 0.01
```

## CLI Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| --symbol | Yes | Trading pair e.g. BTCUSDT |
| --side | Yes | BUY or SELL |
| --type | Yes | MARKET or LIMIT |
| --quantity | Yes | Amount to trade e.g. 0.01 |
| --price | Only for LIMIT | Price e.g. 77000 |

## Project Structure

## Assumptions

- Uses Binance Spot Testnet (testnet.binance.vision) as Binance
  Futures Testnet (testnet.binancefuture.com) is not accessible
  from India without a VPN.
- All orders use fake money — no real funds involved.
- Log files are saved in the `logs/` folder automatically.

## Logs

Log files are automatically created in `logs/trading_bot.log`.
Every order request and response is logged with timestamps.

s