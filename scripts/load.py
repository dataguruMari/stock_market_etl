from sqlalchemy import create_engine
from config.db_config import get_connection_url

def load_data(df):
    if df.empty:
        print("⚠️ No data to load.")
        return

    engine = create_engine(get_connection_url())

    with engine.connect() as conn:
        df.to_sql("stock_data", conn, if_exists="append", index=False)
        print("✅ Data loaded successfully!")
