"""Data helpers: download public futures prices from Yahoo Finance and cache them locally.

Prices are continuous front-month futures as published by Yahoo Finance.
They roll from one contract to the next, so small jumps can appear on roll dates.
"""
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(exist_ok=True)


def load_prices(tickers: dict, start: str = "2015-01-01", refresh: bool = False) -> pd.DataFrame:
    """Return a DataFrame of daily closing prices, one column per name.

    tickers: {"name": "yahoo_ticker"}, e.g. {"WTI": "CL=F"}.
    The result is cached in data/<name>.csv so the notebook also runs offline.
    """
    frames = {}
    for name, ticker in tickers.items():
        path = DATA_DIR / f"{name}.csv"
        if path.exists() and not refresh:
            s = pd.read_csv(path, index_col=0, parse_dates=True).iloc[:, 0]
        else:
            import yfinance as yf
            df = yf.download(ticker, start=start, progress=False, auto_adjust=False)
            if df.empty:
                raise RuntimeError(f"No data downloaded for {ticker}")
            close = df["Close"]
            s = close.iloc[:, 0] if isinstance(close, pd.DataFrame) else close
            s.name = name
            s.to_csv(path)
        frames[name] = s.rename(name)
    out = pd.concat(frames.values(), axis=1).dropna()
    return out[out.index >= start]


def load_fred(series_id: str, refresh: bool = False) -> pd.Series:
    """Download a series from FRED (Federal Reserve Bank of St. Louis) and cache it in data/.

    Example: PCOPPUSDM = global price of copper (IMF), USD per metric ton, monthly.
    """
    path = DATA_DIR / f"FRED_{series_id}.csv"
    if path.exists() and not refresh:
        df = pd.read_csv(path, index_col=0, parse_dates=True)
    else:
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
        df = pd.read_csv(url, index_col=0, parse_dates=True, na_values=".")
        df.to_csv(path)
    s = pd.to_numeric(df.iloc[:, 0], errors="coerce").dropna()
    s.name = series_id
    return s
