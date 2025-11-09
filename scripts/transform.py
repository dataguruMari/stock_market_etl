import pandas as pd

def transform_data(raw_data):
    if not raw_data:
        return pd.DataFrame()  # return empty if API failed
    
    df = pd.DataFrame([{
        "symbol": raw_data.get("symbol"),
        "open": raw_data.get("open"),
        "close": raw_data.get("close"),
        "high": raw_data.get("high"),
        "low": raw_data.get("low"),
        "volume": raw_data.get("volume"),
        "date": raw_data.get("from")
    }])

    df.fillna(0, inplace=True)
    return df
