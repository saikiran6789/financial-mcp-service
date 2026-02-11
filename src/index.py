from mcp.server.fastmcp import FastMCP

from tools.company_tools import get_company_profile, search_companies
from tools.financial_tools import get_financial_report, compare_companies
from tools.stock_tools import get_stock_price_history, screen_stocks
from tools.analyst_tools import get_analyst_ratings
from tools.sector_tools import get_sector_overview

mcp = FastMCP("financial-mcp-server")
print("MCP server starting...")

mcp.tool()(get_company_profile)
mcp.tool()(search_companies)
mcp.tool()(get_financial_report)
mcp.tool()(compare_companies)
mcp.tool()(get_stock_price_history)
mcp.tool()(get_analyst_ratings)
mcp.tool()(screen_stocks)
mcp.tool()(get_sector_overview)

if __name__ == "__main__":
    mcp.run()
