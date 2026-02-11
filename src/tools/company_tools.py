from db.client import supabase

def get_company_profile(identifier: str):
    identifier = identifier.strip()

    res = (
        supabase
        .table("companies")
        .select("*")
        .or_(f"ticker.eq.{identifier},name.ilike.%{identifier}%")
        .limit(1)
        .execute()
    )

    if not res.data:
        return {"error": "Company not found"}

    company = res.data[0]

    return {
        "company": company,
        "summary": {
            "ticker": company.get("ticker"),
            "market_cap": company.get("market_cap"),
            "employees": company.get("employees"),
        },
    }


def search_companies(
    sector: str | None = None,
    industry: str | None = None,
    country: str | None = None,
    min_market_cap: int | None = None,
    max_market_cap: int | None = None,
):
    query = supabase.table("companies").select("*")

    if sector:
        query = query.eq("sector", sector)
    if industry:
        query = query.eq("industry", industry)
    if country:
        query = query.eq("country", country)
    if min_market_cap:
        query = query.gte("market_cap", min_market_cap)
    if max_market_cap:
        query = query.lte("market_cap", max_market_cap)

    res = query.execute()
    return {"companies": res.data}
