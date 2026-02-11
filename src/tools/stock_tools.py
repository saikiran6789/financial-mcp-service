from db.client import supabase

def get_stock_price_history(ticker: str, limit: int = 30):
    return supabase.table("stock_prices").select("*").limit(limit).execute().data

def screen_stocks(min_revenue=None, sector=None):
    return []
