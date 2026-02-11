from db.client import supabase

def get_sector_overview(sector: str):
    res = supabase.table("companies").select("market_cap").eq("sector", sector).execute().data
    return {"count": len(res)}
