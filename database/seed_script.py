import os
import random
from datetime import date, timedelta
from faker import Faker
from supabase import create_client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

fake = Faker()

# Supabase client
supabase = create_client(
    os.environ["SUPABASE_URL"],
    os.environ["SUPABASE_SERVICE_ROLE_KEY"]
)

# -----------------------------
# 1. Insert Companies (20)
# -----------------------------
companies = []
for _ in range(20):
    companies.append({
        "ticker": fake.unique.lexify("????").upper(),
        "name": fake.company(),
        "sector": random.choice(["Technology", "Healthcare", "Finance"]),
        "industry": fake.bs(),
        "market_cap": random.randint(10_000_000_000, 3_000_000_000_000),
        "country": "US",
        "founded_year": random.randint(1960, 2015),
        "ceo": fake.name(),
        "employees": random.randint(500, 200_000),
        "description": fake.text(max_nb_chars=200),
    })

company_rows = supabase.table("companies").insert(companies).execute().data
print(f"Inserted {len(company_rows)} companies")

# -----------------------------
# 2. Financial Reports
# 20 companies × 3 years × 4 quarters = 240 rows
# -----------------------------
reports = []
for company in company_rows:
    for year in [2022, 2023, 2024]:
        for quarter in ["Q1", "Q2", "Q3", "Q4"]:
            revenue = random.uniform(20_000, 120_000)
            reports.append({
                "company_id": company["id"],
                "fiscal_year": year,
                "fiscal_quarter": quarter,
                "revenue": round(revenue, 2),
                "net_income": round(revenue * random.uniform(0.08, 0.30), 2),
                "eps": round(random.uniform(0.5, 8.0), 4),
                "gross_margin": round(random.uniform(30, 75), 2),
                "operating_margin": round(random.uniform(10, 45), 2),
                "debt_to_equity": round(random.uniform(0.1, 2.5), 3),
                "free_cash_flow": round(revenue * random.uniform(0.05, 0.25), 2),
                "report_date": f"{year}-12-31",
            })

supabase.table("financial_reports").insert(reports).execute()
print(f"Inserted {len(reports)} financial reports")

# -----------------------------
# 3. Stock Prices
# ~25 trading days × 20 companies = 500+ rows
# -----------------------------
prices = []
start_date = date(2024, 10, 1)

for company in company_rows:
    base_price = random.uniform(50, 500)
    for i in range(30):
        current_date = start_date + timedelta(days=i)
        if current_date.weekday() >= 5:
            continue

        open_price = base_price * random.uniform(0.98, 1.02)
        close_price = open_price * random.uniform(0.98, 1.02)

        prices.append({
            "company_id": company["id"],
            "date": current_date.isoformat(),
            "open": round(open_price, 2),
            "high": round(max(open_price, close_price), 2),
            "low": round(min(open_price, close_price), 2),
            "close": round(close_price, 2),
            "volume": random.randint(5_000_000, 80_000_000),
        })

        base_price = close_price

supabase.table("stock_prices").insert(prices).execute()
print(f"Inserted {len(prices)} stock prices")

# -----------------------------
# 4. Analyst Ratings (2 per company = 40)
# -----------------------------
ratings = []
for company in company_rows:
    for _ in range(2):
        ratings.append({
            "company_id": company["id"],
            "analyst_firm": random.choice([
                "Goldman Sachs",
                "Morgan Stanley",
                "JP Morgan",
                "Barclays"
            ]),
            "rating": random.choice(["Buy", "Hold", "Sell"]),
            "previous_rating": random.choice(["Buy", "Hold"]),
            "target_price": round(random.uniform(80, 600), 2),
            "rating_date": date.today().isoformat(),
        })

supabase.table("analyst_ratings").insert(ratings).execute()
print(f"Inserted {len(ratings)} analyst ratings")

print("✅ Supabase database seeded successfully")
