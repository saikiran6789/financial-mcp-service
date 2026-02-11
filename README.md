**MCP Financial Server**

This project is an MCP-compliant financial data server built using Python and Supabase PostgreSQL. It exposes financial tools that can be consumed by MCP-compatible clients like Cursor.

**What This Project Does**

Implements MCP server using FastMCP

Connects to Supabase PostgreSQL

Exposes 8 financial tools

Uses environment variables for security

Includes database schema + seed script

**Database Tables**

companies

financial_reports

stock_prices

analyst_ratings

All tables use UUID primary keys and proper foreign keys.

**Tools Implemented**

get_company_profile

search_companies

get_financial_report

compare_companies

get_stock_price_history

get_analyst_ratings

screen_stocks

get_sector_overview

**Setup**

Clone repo

Install dependencies

Create .env:

SUPABASE_URL=your_url
SUPABASE_SERVICE_ROLE_KEY=your_key
MCP_TRANSPORT=stdio


Run:

python src/index.py

**Dummy Data**

Database seeded using seed_script.py with:

20 companies

240 financial reports

500+ stock prices

40 analyst ratings

**Security**

No hardcoded secrets

Uses .env

Parameterized Supabase queries

Service role key not committed
