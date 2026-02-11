from db.client import supabase

def get_analyst_ratings(ticker: str, firm=None):
    return supabase.table("analyst_ratings").select("*").execute().data
