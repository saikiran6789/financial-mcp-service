from db.client import supabase

def get_financial_report(ticker: str, fiscal_year=None, fiscal_quarter=None):
    q = supabase.table("financial_reports").select("*")
    if fiscal_year: q = q.eq("fiscal_year", fiscal_year)
    if fiscal_quarter: q = q.eq("fiscal_quarter", fiscal_quarter)
    return q.execute().data

def compare_companies(tickers, metrics=None):
    return {"tickers": tickers, "metrics": metrics}
