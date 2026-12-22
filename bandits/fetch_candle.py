import json

import yfinance as yf


def fetch_candle(symbol="^GSPC"):
    df = yf.download(symbol, period="5d", interval="1d", auto_adjust=False, progress=False)
    if df.empty:
        return {"error": "No data returned"}
    
    if hasattr(df.columns, 'droplevel'):
        df.columns = df.columns.droplevel(0)
    
    last = df.iloc[-1]
    prev = df.iloc[-2] if len(df) > 1 else None
    
    o, h, l, c, v = (float(last[col]) for col in ["Open", "High", "Low", "Close", "Volume"])
    change = c - float(prev["Close"]) if prev is not None else 0.0
    change_pct = (change / float(prev["Close"]) * 100) if prev is not None else 0.0
    
    candle = {
        "symbol": symbol,
        "date": str(df.index[-1].date()),
        "open": round(o, 2),
        "high": round(h, 2),
        "low": round(l, 2),
        "close": round(c, 2),
        "volume": int(v),
        "change": round(change, 2),
        "change_pct": round(change_pct, 2),
        "body": round(abs(c - o), 2),
        "range": round(h - l, 2),
        "upper_wick": round(h - max(o, c), 2),
        "lower_wick": round(min(o, c) - l, 2),
        "bullish": c >= o,
    }
    return candle

if __name__ == "__main__":
    result = fetch_candle()
    print(json.dumps(result, indent=2))
