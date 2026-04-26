"""
Fintech Market Cap Treemap — Static Data Version
=================================================
Uses approximate market caps (as of early 2025) to render the treemap
without needing a live internet connection.  Run fintech_marketcap_treemap.py
locally for live Yahoo Finance data.
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

# Approximate market caps in USD billions, early 2025
STATIC_DATA = [
    # Payments Networks
    ("Payments Networks", "V",        "Visa",             580.0),
    ("Payments Networks", "MA",       "Mastercard",       470.0),
    ("Payments Networks", "AXP",      "Amex",             190.0),
    ("Payments Networks", "FI",       "Fiserv",            85.0),
    ("Payments Networks", "PYPL",     "PayPal",            70.0),
    ("Payments Networks", "ADYEN.AS", "Adyen",             45.0),
    ("Payments Networks", "SQ",       "Block",             40.0),
    ("Payments Networks", "FIS",      "FIS",               38.0),
    ("Payments Networks", "GPN",      "Global Payments",   10.0),
    ("Payments Networks", "WU",       "Western Union",      4.0),
    ("Payments Networks", "FLYW",     "Flywire",            1.5),
    # Banking and Lending
    ("Banking and Lending", "MELI",   "MercadoLibre",     100.0),
    ("Banking and Lending", "NU",     "Nubank",            60.0),
    ("Banking and Lending", "AFRM",   "Affirm",            10.0),
    ("Banking and Lending", "SOFI",   "SoFi",               8.0),
    ("Banking and Lending", "UPST",   "Upstart",            2.0),
    ("Banking and Lending", "LC",     "LendingClub",        1.5),
    ("Banking and Lending", "DAVE",   "Dave",               0.5),
    ("Banking and Lending", "ML",     "MoneyLion",          0.3),
    # Brokers and Wealth
    ("Brokers and Wealth", "SCHW",    "Schwab",           120.0),
    ("Brokers and Wealth", "IBKR",    "Interactive Brokers", 50.0),
    ("Brokers and Wealth", "TW",      "Tradeweb",          25.0),
    ("Brokers and Wealth", "HOOD",    "Robinhood",         15.0),
    ("Brokers and Wealth", "MKTX",    "MarketAxess",        8.0),
    # Exchanges and Market Infrastructure
    ("Exchanges and Market Infrastructure", "ICE",  "ICE / NYSE",  80.0),
    ("Exchanges and Market Infrastructure", "CME",  "CME Group",   80.0),
    ("Exchanges and Market Infrastructure", "NDAQ", "Nasdaq",      40.0),
    ("Exchanges and Market Infrastructure", "CBOE", "CBOE",        20.0),
    # Market Data and Financial Information
    ("Market Data and Financial Information", "INTU", "Intuit",    170.0),
    ("Market Data and Financial Information", "SPGI", "S&P Global", 150.0),
    ("Market Data and Financial Information", "MCO",  "Moody's",    80.0),
    ("Market Data and Financial Information", "MSCI", "MSCI",       45.0),
    ("Market Data and Financial Information", "BR",   "Broadridge",  20.0),
    ("Market Data and Financial Information", "FDS",  "FactSet",     15.0),
    ("Market Data and Financial Information", "MORN", "Morningstar", 13.0),
    # Digital Assets
    ("Digital Assets", "MSTR",    "MicroStrategy",  80.0),
    ("Digital Assets", "COIN",    "Coinbase",        50.0),
    ("Digital Assets", "GLXY.TO", "Galaxy Digital",   6.0),
    ("Digital Assets", "MARA",    "Marathon Digital",  5.0),
    ("Digital Assets", "RIOT",    "Riot Platforms",    3.0),
    # Enterprise Fintech
    ("Enterprise Fintech", "ADP",  "ADP",         110.0),
    ("Enterprise Fintech", "PAYX", "Paychex",      50.0),
    ("Enterprise Fintech", "PAYC", "Paycom",       12.0),
    ("Enterprise Fintech", "PCTY", "Paylocity",     7.0),
    ("Enterprise Fintech", "BILL", "Bill.com",      5.0),
    ("Enterprise Fintech", "NCNO", "nCino",          3.0),
    # Insurance and Pensions
    ("Insurance and Pensions", "OSCR", "Oscar Health",   2.0),
    ("Insurance and Pensions", "LMND", "Lemonade",       1.5),
    ("Insurance and Pensions", "ROOT", "Root",           1.0),
    ("Insurance and Pensions", "CLOV", "Clover Health",  0.5),
]


def build_treemap(df: pd.DataFrame) -> go.Figure:
    fig = px.treemap(
        df,
        path=["sector", "name"],
        values="market_cap_bn",
        color="market_cap_bn",
        color_continuous_scale=[
            [0.0,  "#c0392b"],
            [0.15, "#e67e22"],
            [0.35, "#f1c40f"],
            [0.65, "#27ae60"],
            [1.0,  "#1a5276"],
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
            text=(
                "Fintech Public Companies — Market Capitalisation (USD Billions)"
                "<br><sup style='color:#888'>Approximate figures, early 2025"
                " — run fintech_marketcap_treemap.py for live data</sup>"
            ),
            font=dict(size=18, color="white"),
            x=0.01,
        ),
        margin=dict(t=70, l=10, r=10, b=10),
        coloraxis_showscale=False,
        height=750,
    )

    return fig


if __name__ == "__main__":
    df = pd.DataFrame(STATIC_DATA, columns=["sector", "ticker", "name", "market_cap_bn"])
    print(f"Building treemap for {len(df)} companies across {df['sector'].nunique()} sectors...")

    fig = build_treemap(df)

    output_path = "fintech_marketcap_treemap.html"
    fig.write_html(output_path)
    print(f"Saved to {output_path}")
