# 📈 StockVision — Streamlit Stock Market Dashboard

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![yfinance](https://img.shields.io/badge/yfinance-Free%20API-00C805?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

> A fully interactive, real-time stock market dashboard built with **Streamlit**, **yfinance**, and **Plotly** — no paid API keys required.

---

## 📸 Preview

```
┌─────────────────────────────────────────────────────────────┐
│  📈 StockVision Dashboard                   🔴 LIVE          │
│─────────────────────────────────────────────────────────────│
│  [Sidebar]           │   AAPL  ▲ +1.23%   $189.45           │
│  • Ticker Input      │   ┌─────────────────────────────┐    │
│  • Date Range        │   │  Candlestick Chart + Volume  │    │
│  • Interval          │   │  with SMA / Bollinger Bands  │    │
│  • Chart Type        │   └─────────────────────────────┘    │
│  • Indicators        │   RSI | MACD | News | Financials     │
└─────────────────────────────────────────────────────────────┘
```

---

## 🌟 Features

### 📊 Live Market Data
- Real-time stock prices, day high/low, volume, market cap, P/E ratio
- Color-coded price change indicators (green ↑ / red ↓)
- Company overview: sector, industry, website, business description

### 📉 Interactive Charts
- **Candlestick** and **Line** chart toggle
- **Technical Indicators**: SMA (20/50-day), Bollinger Bands, RSI, MACD
- Volume bars displayed below the main chart
- Fully responsive Plotly charts with zoom/pan support

### 🔍 Multi-Stock Comparison
- Compare up to **5 stocks** simultaneously on a normalized chart
- **Correlation heatmap** across selected tickers
- Side-by-side performance metrics

### 🌍 Market Overview
- Live data for major indices: S&P 500, Dow Jones, NASDAQ, Nifty 50
- **Sector performance** bar chart using sector ETFs (XLK, XLF, XLE, etc.)
- Color-coded gain/loss cards for each index

### 📰 News & Financials
- Latest stock news feed with clickable links, publisher & timestamp
- **Income Statement**, **Balance Sheet**, **Cash Flow** tabs
- **Earnings Calendar** for upcoming results
- **Export to CSV** — download historical data instantly

---

## 🛠️ Tech Stack

| Technology     | Purpose                          | Cost        |
|----------------|----------------------------------|-------------|
| `Streamlit`    | Web app framework / UI           | Free        |
| `yfinance`     | Yahoo Finance stock data API     | Free / No Key |
| `Plotly`       | Interactive charting             | Free        |
| `Pandas`       | Data manipulation                | Free        |
| `ta`           | Technical analysis indicators    | Free        |
| `requests`     | HTTP requests (supplemental)     | Free        |

> ✅ **100% Free** — No API keys, no subscriptions, no rate-limit headaches.

---

## 📁 Project Structure

```
stockvision/
│
├── app.py                  # Main Streamlit app entry point
├── config.py               # App configuration & default settings
├── requirements.txt        # Python dependencies
│
├── .streamlit/
│   └── config.toml         # Streamlit theme configuration (dark mode)
│
├── modules/
│   ├── data_fetcher.py     # yfinance data fetching functions
│   ├── charts.py           # Plotly chart builders (candlestick, RSI, etc.)
│   ├── indicators.py       # Technical indicator calculations (SMA, BB, RSI)
│   ├── overview.py         # Company info & KPI cards
│   ├── comparison.py       # Multi-stock comparison & correlation
│   ├── market.py           # Market indices & sector heatmap
│   ├── news.py             # News feed renderer
│   └── financials.py       # Financial statements tabs
│
├── assets/
│   └── style.css           # Custom CSS for cards and UI polish
│
└── README.md               # You are here 📍
```

---

## ⚡ Quick Start

### 1. Prerequisites
- Python **3.9+** installed
- PowerShell (Windows) or Terminal (Mac/Linux)

### 2. Clone the Repository
```bash
git clone https://github.com/yourusername/stockvision.git
cd stockvision
```

### 3. Set PowerShell Execution Policy (Windows Only)
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 4. Create & Activate Virtual Environment
```powershell
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 5. Install Dependencies
```bash
pip install -r requirements.txt
```

### 6. Run the App
```bash
streamlit run app.py
```

The app will open automatically at **http://localhost:8501** 🚀

---

## 📦 requirements.txt

```txt
streamlit>=1.32.0
yfinance>=0.2.38
pandas>=2.0.0
plotly>=5.18.0
ta>=0.11.0
requests>=2.31.0
numpy>=1.26.0
```

Install all at once:
```bash
pip install streamlit yfinance pandas plotly ta requests numpy
```

---

## ⚙️ Configuration

Edit `config.py` to customize default settings:

```python
# config.py

APP_TITLE = "StockVision"
APP_ICON = "📈"
DEFAULT_TICKER = "AAPL"
DEFAULT_TICKERS = ["AAPL", "MSFT", "GOOGL"]
DEFAULT_PERIOD = "6mo"
DEFAULT_INTERVAL = "1d"

# Color palette
COLOR_UP = "#00C805"       # Green for gains
COLOR_DOWN = "#FF3B30"     # Red for losses
COLOR_NEUTRAL = "#A0A0A0"  # Grey for neutral
BACKGROUND = "#0E1117"     # Dark background

# Indices to display in Market Overview
INDICES = {
    "S&P 500": "^GSPC",
    "Dow Jones": "^DJI",
    "NASDAQ": "^IXIC",
    "Nifty 50": "^NSEI",
}

# Sector ETFs
SECTOR_ETFS = {
    "Technology": "XLK",
    "Financials": "XLF",
    "Energy": "XLE",
    "Healthcare": "XLV",
    "Consumer Disc.": "XLY",
    "Industrials": "XLI",
    "Communication": "XLC",
    "Utilities": "XLU",
    "Real Estate": "XLRE",
    "Consumer Staples": "XLP",
    "Materials": "XLB",
}
```

---

## 🎨 Dark Theme Setup

Create `.streamlit/config.toml`:

```toml
[theme]
base = "dark"
primaryColor = "#00C805"
backgroundColor = "#0E1117"
secondaryBackgroundColor = "#161B22"
textColor = "#FAFAFA"
font = "monospace"
```

---

## 📊 How Each Module Works

### `data_fetcher.py`
Wraps `yfinance` to provide clean functions:
- `get_stock_info(ticker)` → Returns company metadata
- `get_historical_data(ticker, start, end, interval)` → Returns OHLCV DataFrame
- `get_news(ticker)` → Returns list of recent news articles
- `get_financials(ticker)` → Returns income, balance sheet, cash flow

### `charts.py`
Builds all Plotly figures:
- `candlestick_chart(df)` → Full OHLCV candlestick with volume
- `line_chart(df)` → Simple closing price line chart
- `rsi_chart(df)` → RSI indicator subplot
- `comparison_chart(dfs)` → Normalized multi-stock comparison

### `indicators.py`
Calculates technical indicators using `ta` library:
- SMA 20 & SMA 50
- Bollinger Bands (Upper, Middle, Lower)
- RSI (14-day)
- MACD & Signal Line

---

## 🖥️ App Sections Walkthrough

```
📌 SIDEBAR
├── Stock Ticker Input (text field)
├── Date Range (start & end date pickers)
├── Data Interval (1d / 1wk / 1mo)
└── Indicators (multi-select checkboxes)

🏠 MAIN AREA
├── [Tab 1] Dashboard
│   ├── KPI Metrics Row (Price, High, Low, Volume, Market Cap, P/E)
│   ├── Company Description Card
│   └── Interactive Price Chart (Candlestick/Line + Indicators)
│
├── [Tab 2] Market Overview
│   ├── Major Indices Cards
│   └── Sector Performance Bar Chart
│
├── [Tab 3] Compare Stocks
│   ├── Multi-ticker Input
│   ├── Normalized Comparison Chart
│   └── Correlation Heatmap
│
├── [Tab 4] News Feed
│   └── Clickable News Cards
│
└── [Tab 5] Financials
    ├── Income Statement
    ├── Balance Sheet
    ├── Cash Flow
    └── Earnings Calendar
```

---

## 🚨 Known Limitations

| Limitation | Details |
|------------|---------|
| **Data Delay** | Yahoo Finance data is delayed ~15 minutes for free tier |
| **Rate Limits** | yfinance may throttle excessive requests; add `time.sleep()` between bulk fetches |
| **News** | News data availability varies by ticker |
| **Weekends/Holidays** | No trading data on market holidays; app handles gracefully |
| **Crypto** | Works with crypto tickers too (e.g., `BTC-USD`, `ETH-USD`) |

---

## 💡 Usage Tips

- 🔎 Try **Indian stocks** by appending `.NS` (NSE) or `.BO` (BSE): e.g., `RELIANCE.NS`, `TCS.NS`
- 🪙 Try **crypto**: `BTC-USD`, `ETH-USD`, `SOL-USD`
- 📆 Use **1wk or 1mo** intervals for long-term trend analysis
- 📥 Use the **Download CSV** button to export data for Excel analysis
- 🔁 Compare **sector ETFs** directly: `XLK`, `XLF`, `XLE`

---

## 🤝 Contributing

Contributions are welcome! Here's how:

```bash
# 1. Fork the repo
# 2. Create a feature branch
git checkout -b feature/add-watchlist

# 3. Commit your changes
git commit -m "feat: add persistent watchlist with localStorage"

# 4. Push and open a Pull Request
git push origin feature/add-watchlist
```

### Ideas for Contribution
- [ ] Portfolio tracker with P&L calculation
- [ ] Watchlist with persistent storage
- [ ] Price alerts via email/SMS
- [ ] Options chain viewer
- [ ] AI-powered stock summary using free LLM APIs
- [ ] Mobile-responsive layout improvements

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License — Free to use, modify, and distribute.
Just give credit where it's due. 🙏
```

---

## 🙏 Acknowledgements

- [**yfinance**](https://github.com/ranaroussi/yfinance) by Ran Aroussi — the backbone of all market data
- [**Streamlit**](https://streamlit.io) — for making Python web apps ridiculously easy
- [**Plotly**](https://plotly.com/python/) — for beautiful, interactive charts
- [**ta (Technical Analysis Library)**](https://github.com/bukosabino/ta) — for clean indicator calculations
- [**Yahoo Finance**](https://finance.yahoo.com) — free market data source

---

## 📬 Contact

Built with ❤️ for the open-source trading community.

- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Name](https://linkedin.com/in/yourprofile)
- Email: yourmail@example.com

---

<div align="center">

⭐ **Star this repo if you found it useful!** ⭐

*Data provided by Yahoo Finance via yfinance. Not financial advice.*

</div>
