import streamlit as st
import datetime
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import ta
# Configuration (Inlined to avoid ModuleNotFoundError on deployment)
APP_TITLE = "Stock Market Analytics"
APP_TAGLINE = "Your gateway to financial insights"
THEME_COLORS = {
    "primary": "#00FFAA",
    "background": "#0E1117",
    "secondary_background": "#262730",
    "text": "#FAFAFA"
}
DEFAULT_TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]

# Configure page
st.set_page_config(page_title=APP_TITLE, layout="wide")

def get_logo_url(website):
    if not website or website == 'N/A':
        return None
    domain = website.replace('https://', '').replace('http://', '').replace('www.', '').split('/')[0]
    return f"https://logo.clearbit.com/{domain}"

def main():
    # Top header with app name and tagline
    st.title(f"📈 {APP_TITLE}")
    st.markdown(f"*{APP_TAGLINE}*")
    st.divider()

    # Sidebar setup
    st.sidebar.header("Configuration")
    
    # 1. Stock ticker input field
    tickers_input = st.sidebar.text_input("Stock Tickers (comma-separated, max 5)", value=", ".join(DEFAULT_TICKERS[:3]))
    tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()][:5]
    if not tickers:
        st.warning("Please enter at least one valid ticker.")
        st.stop()
    ticker = tickers[0] # Primary ticker for single stock view
    
    # 2. Date range selector
    st.sidebar.subheader("Date Range")
    start_date = st.sidebar.date_input("Start Date", datetime.date.today() - datetime.timedelta(days=365))
    end_date = st.sidebar.date_input("End Date", datetime.date.today())
    
    # 3. Interval selector
    interval = st.sidebar.selectbox("Interval", options=["1d", "1wk", "1mo"], index=0)
    
    # Fetch Data
    st.subheader("Live Dashboard")
    
    with st.spinner(f"Fetching real-time data for {ticker.upper()}..."):
        try:
            stock = yf.Ticker(ticker.upper())
            info = stock.info
            
            # Extract basic info
            current_price = info.get("currentPrice", info.get("regularMarketPrice", 0.0))
            previous_close = info.get("previousClose", 0.0)
            
            # Calculate price change
            delta_str = None
            if current_price and previous_close:
                change = current_price - previous_close
                change_percent = (change / previous_close) * 100
                delta_str = f"{change:.2f} ({change_percent:.2f}%)"
            
            # KPIs - 3 Column Layout
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Current Price", f"${current_price:.2f}" if current_price else "N/A", delta=delta_str)
                day_low = info.get('dayLow')
                st.metric("Day Low", f"${day_low:.2f}" if day_low is not None else "N/A")
            with col2:
                day_high = info.get('dayHigh')
                st.metric("Day High", f"${day_high:.2f}" if day_high is not None else "N/A")
                volume = info.get('volume')
                st.metric("Volume", f"{volume:,}" if volume is not None else "N/A")
            with col3:
                market_cap = info.get('marketCap')
                mc_str = "N/A"
                if market_cap:
                    if market_cap >= 1e12:
                        mc_str = f"${market_cap/1e12:.2f}T"
                    elif market_cap >= 1e9:
                        mc_str = f"${market_cap/1e9:.2f}B"
                    else:
                        mc_str = f"${market_cap/1e6:.2f}M"
                st.metric("Market Cap", mc_str)
                
                pe_ratio = info.get('trailingPE', info.get('forwardPE'))
                st.metric("P/E Ratio", f"{pe_ratio:.2f}" if pe_ratio is not None else "N/A")
            
            st.divider()
            
            # Company Info Panel
            st.subheader("Company Information")
            col_info, col_logo = st.columns([3, 1])
            with col_info:
                st.write(f"**Name:** {info.get('longName', 'N/A')}")
                st.write(f"**Sector:** {info.get('sector', 'N/A')}")
                st.write(f"**Industry:** {info.get('industry', 'N/A')}")
                website = info.get('website', 'N/A')
                st.write(f"**Website:** [{website}]({website})" if website != 'N/A' else "**Website:** N/A")
            with col_logo:
                logo_url = get_logo_url(website)
                if logo_url:
                    try:
                        st.image(logo_url, width=100)
                    except:
                        pass
            
            with st.expander("Description"):
                st.write(info.get("longBusinessSummary", "No description available."))
                
        except Exception as e:
            st.error(f"Error fetching data for {ticker}: {e}")
            
    st.divider()
    st.subheader("Interactive Chart")
    
    # Chart Configuration
    col_chart1, col_chart2 = st.columns([1, 4])
    with col_chart1:
        st.write("#### Chart Settings")
        chart_type = st.radio("Chart Type", options=["Candlestick", "Line"])
        st.write("#### Technical Indicators")
        show_sma20 = st.checkbox("20-Day SMA")
        show_sma50 = st.checkbox("50-Day SMA")
        show_bb = st.checkbox("Bollinger Bands")
        
    with col_chart2:
        with st.spinner("Fetching historical data and rendering chart..."):
            try:
                hist = yf.download(ticker.upper(), start=start_date, end=end_date, interval=interval, progress=False)
                
                if hist.empty:
                    st.warning("No historical data found for the selected date range.")
                else:
                    # Fix multi-index columns if yfinance returns them
                    if isinstance(hist.columns, pd.MultiIndex):
                        hist.columns = hist.columns.droplevel(1)
                        
                    # Calculate Technical Indicators using ta library
                    if show_sma20:
                        hist['SMA_20'] = ta.trend.sma_indicator(hist['Close'], window=20)
                    if show_sma50:
                        hist['SMA_50'] = ta.trend.sma_indicator(hist['Close'], window=50)
                    if show_bb:
                        indicator_bb = ta.volatility.BollingerBands(close=hist['Close'], window=20, window_dev=2)
                        hist['BB_High'] = indicator_bb.bollinger_hband()
                        hist['BB_Low'] = indicator_bb.bollinger_lband()
                    
                    hist['RSI_14'] = ta.momentum.rsi(hist['Close'], window=14)
                    
                    # Create Plotly Subplots
                    fig = make_subplots(rows=3, cols=1, shared_xaxes=True, 
                                        vertical_spacing=0.03, 
                                        subplot_titles=(f"{ticker.upper()} Price", "Volume", "RSI (14)"), 
                                        row_heights=[0.6, 0.2, 0.2])
                    
                    # 1. Price Chart
                    if chart_type == "Candlestick":
                        fig.add_trace(go.Candlestick(x=hist.index,
                                                    open=hist['Open'],
                                                    high=hist['High'],
                                                    low=hist['Low'],
                                                    close=hist['Close'],
                                                    name="Price"), row=1, col=1)
                    else:
                        fig.add_trace(go.Scatter(x=hist.index, y=hist['Close'], mode='lines', name='Close Price'), row=1, col=1)
                    
                    # Overlays
                    if show_sma20:
                        fig.add_trace(go.Scatter(x=hist.index, y=hist['SMA_20'], line=dict(color='orange', width=1.5), name='SMA 20'), row=1, col=1)
                    if show_sma50:
                        fig.add_trace(go.Scatter(x=hist.index, y=hist['SMA_50'], line=dict(color='blue', width=1.5), name='SMA 50'), row=1, col=1)
                    if show_bb:
                        fig.add_trace(go.Scatter(x=hist.index, y=hist['BB_High'], line=dict(color='gray', width=1, dash='dash'), name='BB High'), row=1, col=1)
                        fig.add_trace(go.Scatter(x=hist.index, y=hist['BB_Low'], line=dict(color='gray', width=1, dash='dash'), name='BB Low', fill='tonexty', fillcolor='rgba(128,128,128,0.1)'), row=1, col=1)
                        
                    # 2. Volume Chart
                    colors = ['green' if row['Close'] >= row['Open'] else 'red' for index, row in hist.iterrows()]
                    fig.add_trace(go.Bar(x=hist.index, y=hist['Volume'], marker_color=colors, name="Volume"), row=2, col=1)
                    
                    # 3. RSI Chart
                    fig.add_trace(go.Scatter(x=hist.index, y=hist['RSI_14'], line=dict(color='purple', width=1.5), name='RSI 14'), row=3, col=1)
                    fig.add_hline(y=70, line_dash="dash", line_color="red", row=3, col=1)
                    fig.add_hline(y=30, line_dash="dash", line_color="green", row=3, col=1)
                    
                    # Update layout
                    fig.update_layout(height=800, xaxis_rangeslider_visible=False, 
                                      margin=dict(l=0, r=0, t=30, b=0),
                                      template="plotly_dark",
                                      showlegend=True)
                    
                    st.plotly_chart(fig, use_container_width=True)
                        
            except Exception as e:
                st.error(f"Error fetching historical data: {e}")
                
    # ==========================
    # MULTI-STOCK COMPARISON
    # ==========================
    st.divider()
    st.header("Multi-Stock Comparison")
    
    if len(tickers) > 1:
        with st.spinner("Fetching comparison data..."):
            
            # Display logos for compared companies
            logo_cols = st.columns(len(tickers))
            for idx, t in enumerate(tickers):
                with logo_cols[idx]:
                    try:
                        t_web = yf.Ticker(t).info.get('website')
                        l_url = get_logo_url(t_web)
                        if l_url:
                            st.image(l_url, width=50)
                    except:
                        pass
                    st.write(f"**{t}**")
                    
            try:
                # yf.download with multiple tickers returns a MultiIndex column DataFrame
                comp_data = yf.download(tickers, start=start_date, end=end_date, interval=interval, progress=False)
                
                # Extract 'Close' prices
                if 'Close' in comp_data:
                    close_prices = comp_data['Close']
                else:
                    close_prices = comp_data  # Fallback if only 1 column returned
                    
                # Ensure it's a DataFrame
                if isinstance(close_prices, pd.Series):
                    close_prices = close_prices.to_frame()
                
                # Normalize prices to 100 at start date
                normalized_comp = close_prices / close_prices.bfill().iloc[0] * 100
                
                # Plot normalized prices
                fig_comp = go.Figure()
                for col in normalized_comp.columns:
                    fig_comp.add_trace(go.Scatter(x=normalized_comp.index, y=normalized_comp[col], mode='lines', name=col))
                
                fig_comp.update_layout(title="Normalized Price Comparison (Base=100)", 
                                       template="plotly_dark", height=500,
                                       margin=dict(l=0, r=0, t=30, b=0))
                st.plotly_chart(fig_comp, use_container_width=True)
                
                # Correlation Heatmap
                st.subheader("Correlation Heatmap")
                corr_matrix = close_prices.corr()
                fig_corr = go.Figure(data=go.Heatmap(
                                z=corr_matrix.values,
                                x=corr_matrix.columns,
                                y=corr_matrix.index,
                                colorscale='RdBu',
                                zmin=-1, zmax=1))
                fig_corr.update_layout(template="plotly_dark", height=500, margin=dict(l=0, r=0, t=0, b=0))
                st.plotly_chart(fig_corr, use_container_width=True)
                
            except Exception as e:
                st.error(f"Error fetching comparison data: {e}")
    else:
        st.info("Enter multiple comma-separated tickers in the sidebar to view the comparison.")
        
    # ==========================
    # MARKET OVERVIEW
    # ==========================
    st.divider()
    st.header("Market Overview")
    
    # 1. Major Indices
    indices = {"S&P 500": "^GSPC", "Dow Jones": "^DJI", "Nasdaq": "^IXIC", "Nifty 50": "^NSEI"}
    index_cols = st.columns(4)
    
    with st.spinner("Fetching market indices..."):
        for i, (name, symbol) in enumerate(indices.items()):
            try:
                idx_ticker = yf.Ticker(symbol)
                idx_hist = idx_ticker.history(period="5d")
                if len(idx_hist) >= 2:
                    current = idx_hist['Close'].iloc[-1]
                    prev = idx_hist['Close'].iloc[-2]
                    change = current - prev
                    change_pct = (change / prev) * 100
                    delta_str = f"{change:.2f} ({change_pct:.2f}%)"
                    index_cols[i].metric(name, f"{current:,.2f}", delta=delta_str)
            except:
                index_cols[i].metric(name, "Error")

    # 2. Sector Performance
    st.subheader("Sector Performance (ETFs)")
    sector_etfs = {"Technology": "XLK", "Financials": "XLF", "Energy": "XLE", 
                   "Health Care": "XLV", "Consumer Disc": "XLY", "Industrials": "XLI", 
                   "Communication": "XLC", "Utilities": "XLU", "Real Estate": "XLRE", 
                   "Consumer Staples": "XLP", "Materials": "XLB"}
    
    with st.spinner("Fetching sector performance..."):
        try:
            sector_symbols = list(sector_etfs.values())
            # Fetch 5-day data to get recent changes
            sector_data = yf.download(sector_symbols, period="5d", progress=False)
            
            if 'Close' in sector_data:
                s_close = sector_data['Close']
            else:
                s_close = sector_data
                
            if len(s_close) >= 2:
                # Calculate percent change from yesterday to today
                sector_pct_change = ((s_close.iloc[-1] - s_close.iloc[-2]) / s_close.iloc[-2] * 100).dropna()
                
                # Map symbols back to names
                perf_df = pd.DataFrame({
                    'Sector': [k for k, v in sector_etfs.items() if v in sector_pct_change.index],
                    'Change (%)': [sector_pct_change[v] for k, v in sector_etfs.items() if v in sector_pct_change.index]
                }).sort_values('Change (%)', ascending=True)
                
                # Plot bar chart
                colors = ['#ff4b4b' if val < 0 else '#09ab3b' for val in perf_df['Change (%)']]
                fig_sector = go.Figure(go.Bar(
                    x=perf_df['Change (%)'],
                    y=perf_df['Sector'],
                    orientation='h',
                    marker_color=colors,
                    text=[f"{val:.2f}%" for val in perf_df['Change (%)']],
                    textposition='auto'
                ))
                fig_sector.update_layout(title="Daily Sector Performance", 
                                         template="plotly_dark", height=500,
                                         xaxis_title="Change (%)",
                                         margin=dict(l=0, r=0, t=30, b=0))
                st.plotly_chart(fig_sector, use_container_width=True)
        except Exception as e:
            st.error(f"Error fetching sector data: {e}")

if __name__ == "__main__":
    main()
