"""
Fintech Market Cap Treemap
==========================
Fetches live market cap data from Yahoo Finance and renders an
interactive treemap in the style of Google Finance sector charts.

Requirements:
    pip install yfinance plotly pandas

Usage:
    python fintech_marketcap_treemap.py
"""

import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

# -------------------------------------------------------------------
# Define fintech universe — tickers, display names, and sector groups
# -------------------------------------------------------------------

FINTECH_UNIVERSE = {
    "Payments Networks": {
        "V":    "Visa",
        "MA":   "Mastercard",
        "AXP":  "Amex",
        "PYPL": "PayPal",
        "FI":   "Fiserv",
        "FIS":  "FIS",
        "GPN":  "Global Payments",
        "SQ":   "Block",
        "ADYEN.AS": "Adyen",
        "WU":   "Western Union",
        "FLYW": "Flywire",
    },
    "Banking and Lending": {
        "NU":   "Nubank",
        "SOFI": "SoFi",
        "AFRM": "Affirm",
        "MELI": "MercadoLibre",
        "LC":   "LendingClub",
        "UPST": "Upstart",
        "DAVE": "Dave",
        "ML":   "MoneyLion",
    },
    "Brokers and Wealth": {
        "SCHW": "Schwab",
        "IBKR": "Interactive Brokers",
        "HOOD": "Robinhood",
        "ETSY": "eToro",  # placeholder — not yet listed
        "TW":   "Tradeweb",
        "MKTX": "MarketAxess",
    },
    "Exchanges and Market Infrastructure": {
        "ICE":  "ICE / NYSE",
        "NDAQ": "Nasdaq",
        "CME":  "CME Group",
        "CBOE": "CBOE",
        "DTCC": None,  # private — skip
    },
    "Market Data and Financial Information": {
        "SPGI": "S&P Global",
        "INTU": "Intuit",
        "MCO":  "Moody's",
        "MSCI": "MSCI",
        "FDS":  "FactSet",
        "BR":   "Broadridge",
        "MORN": "Morningstar",
    },
    "Digital Assets": {
        "COIN": "Coinbase",
        "MSTR": "MicroStrategy",
        "MARA": "Marathon Digital",
        "RIOT": "Riot Platforms",
        "GLXY.TO": "Galaxy Digital",
    },
    "Enterprise Fintech": {
        "BILL": "Bill.com",
        "PCTY": "Paylocity",
        "PAYC": "Paycom",
        "NCNO": "nCino",
        "ADP":  "ADP",
        "PAYX": "Paychex",
    },
    "Insurance and Pensions": {
        "LMND": "Lemonade",
        "ROOT": "Root",
        "OSCR": "Oscar Health",
        "CLOV": "Clover Health",
    },
}

# -------------------------------------------------------------------
# Fetch market cap data from Yahoo Finance
# -------------------------------------------------------------------

def fetch_market_caps(universe: dict) -> pd.DataFrame:
    rows = []
    for sector, tickers in universe.items():
        for ticker, name in tickers.items():
            if name is None:
                continue
            try:
                info = yf.Ticker(ticker).info
                market_cap = info.get("marketCap", None)
                if market_cap and market_cap > 0:
                    rows.append({
                        "sector": sector,
                        "ticker": ticker,
                        "name": name,
                        "market_cap_bn": round(market_cap / 1e9, 1),
                    })
                    print(f"  ✓ {name} ({ticker}): ${market_cap/1e9:.1f}B")
                else:
                    print(f"  ✗ {name} ({ticker}): no market cap data")
            except Exception as e:
                print(f"  ✗ {name} ({ticker}): error — {e}")
    return pd.DataFrame(rows)


# -------------------------------------------------------------------
# Build treemap
# -------------------------------------------------------------------

def build_treemap(df: pd.DataFrame) -> go.Figure:
    # Colour scale: green for large cap, yellow for mid, red for small
    # Map market cap to a normalised 0-1 scale for colouring
    df = df.copy()
    df["label"] = df["name"] + "<br>$" + df["market_cap_bn"].astype(str) + "B"

    fig = px.treemap(
        df,
        path=["sector", "name"],
        values="market_cap_bn",
        color="market_cap_bn",
        color_continuous_scale=[
            [0.0,  "#c0392b"],   # small — red
            [0.15, "#e67e22"],   # mid-small — orange
            [0.35, "#f1c40f"],   # mid — yellow
            [0.65, "#27ae60"],   # large — green
            [1.0,  "#1a5276"],   # very large — dark blue
        ],
        color_continuous_midpoint=df["market_cap_bn"].median(),
        hover_data={"ticker": True, "market_cap_bn": True},
        title="Fintech Public Companies — Market Capitalisation (USD Billions)",
        custom_data=["ticker", "market_cap_bn"],
    )

    fig.update_traces(
        texttemplate="<b>%{label}</b><br>$%{customdata[1]}B",
        textfont=dict(size=13, family="Arial"),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Ticker: %{customdata[0]}<br>"
            "Market Cap: $%{customdata[1]}B<br>"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        font=dict(family="Arial", size=12, color="white"),
        paper_bgcolor="#0d1117",
        plot_bgcolor="#0d1117",
        title=dict(
            text="Fintech Public Companies — Market Capitalisation (USD Billions)",
            font=dict(size=18, color="white"),
            x=0.01,
        ),
        margin=dict(t=60, l=10, r=10, b=10),
        coloraxis_showscale=False,
        height=750,
    )

    return fig


# -------------------------------------------------------------------
# Main
# -------------------------------------------------------------------

if __name__ == "__main__":
    print("Fetching market cap data from Yahoo Finance...\n")
    df = fetch_market_caps(FINTECH_UNIVERSE)

    if df.empty:
        print("No data fetched. Check your internet connection or ticker list.")
    else:
        print(f"\nFetched {len(df)} companies. Building treemap...\n")
        fig = build_treemap(df)

        # Save as interactive HTML
        output_path = "fintech_marketcap_treemap.html"
        fig.write_html(output_path)
        print(f"Saved to {output_path}")

        # Also show in browser
        fig.show()
