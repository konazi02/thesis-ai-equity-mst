# universe.py

from typing import Dict, Any

def get_universe() -> Dict[str, Dict[str, Any]]:
    """
    Canonical mapping of company NAME -> dict(ticker, sector, country).
    For non-US firms, prefer USD listings/ADRs when available to reduce FX noise.
    """
    return {
        # US mega/large caps
        "NVIDIA CORPORATION":                 {"ticker": "NVDA",   "sector": "Information Technology", "country": "USA"},
        "MICROSOFT CORPORATION":              {"ticker": "MSFT",   "sector": "Information Technology", "country": "USA"},
        "APPLE INC.":                         {"ticker": "AAPL",   "sector": "Information Technology", "country": "USA"},
        "ALPHABET INC.":                      {"ticker": "GOOGL",  "sector": "Communication Services", "country": "USA"},
        "AMAZON.COM, INC.":                   {"ticker": "AMZN",   "sector": "Consumer Discretionary", "country": "USA"},
        "META PLATFORMS, INC.":               {"ticker": "META",   "sector": "Communication Services", "country": "USA"},
        "BROADCOM INC.":                      {"ticker": "AVGO",   "sector": "Information Technology", "country": "USA"},
        "BERKSHIRE HATHAWAY INC.":            {"ticker": "BRK.A",  "sector": "Financials",              "country": "USA"},  # Yahoo uses BRK.A
        "TESLA, INC.":                        {"ticker": "TSLA",   "sector": "Consumer Discretionary", "country": "USA"},
        "JPMORGAN CHASE & CO.":               {"ticker": "JPM",    "sector": "Financials",              "country": "USA"},
        "WALMART INC.":                       {"ticker": "WMT",    "sector": "Consumer Staples",        "country": "USA"},
        "VISA, INC.":                         {"ticker": "V",      "sector": "Financials",              "country": "USA"},
        "ELI LILLY AND COMPANY":              {"ticker": "LLY",    "sector": "Health Care",             "country": "USA"},
        "ORACLE CORPORATION":                 {"ticker": "ORCL",   "sector": "Information Technology",  "country": "USA"},
        "MASTERCARD, INC.":                   {"ticker": "MA",     "sector": "Financials",              "country": "USA"},
        "NETFLIX, INC.":                      {"ticker": "NFLX",   "sector": "Communication Services",  "country": "USA"},
        "EXXON MOBIL CORPORATION":            {"ticker": "XOM",    "sector": "Energy",                  "country": "USA"},
        "JOHNSON & JOHNSON":                  {"ticker": "JNJ",    "sector": "Health Care",             "country": "USA"},
        "COSTCO WHOLESALE CORPORATION":       {"ticker": "COST",   "sector": "Consumer Staples",        "country": "USA"},
        "THE HOME DEPOT, INC.":               {"ticker": "HD",     "sector": "Consumer Discretionary",  "country": "USA"},
        "BANK OF AMERICA CORPORATION":        {"ticker": "BAC",    "sector": "Financials",              "country": "USA"},
        "PALANTIR TECHNOLOGIES INC.":         {"ticker": "PLTR",   "sector": "Information Technology",  "country": "USA"},
        "ABBVIE INC.":                        {"ticker": "ABBV",   "sector": "Health Care",             "country": "USA"},
        "PROCTER & GAMBLE COMPANY":           {"ticker": "PG",     "sector": "Consumer Staples",        "country": "USA"},
        "CHEVRON CORPORATION":                {"ticker": "CVX",    "sector": "Energy",                  "country": "USA"},
        "THE COCA-COLA COMPANY":              {"ticker": "KO",     "sector": "Consumer Staples",        "country": "USA"},
        "GE AEROSPACE":                        {"ticker": "GE",     "sector": "Industrials",             "country": "USA"},
        "ASML HOLDING N.V.":                  {"ticker": "ASML",   "sector": "Information Technology",  "country": "Netherlands"},
        "T-MOBILE US, INC.":                  {"ticker": "TMUS",   "sector": "Communication Services",  "country": "USA"},
        "UNITEDHEALTH GROUP INC.":            {"ticker": "UNH",    "sector": "Health Care",             "country": "USA"},
        "CISCO SYSTEMS, INC.":                {"ticker": "CSCO",   "sector": "Information Technology",  "country": "USA"},
        "AMD (ADVANCED MICRO DEVICES)":       {"ticker": "AMD",    "sector": "Information Technology",  "country": "USA"},
        "WELLS FARGO & COMPANY":              {"ticker": "WFC",    "sector": "Financials",              "country": "USA"},
        "PHILIP MORRIS INTERNATIONAL, INC.":  {"ticker": "PM",     "sector": "Consumer Staples",        "country": "USA"},
        "SALESFORCE.COM, INC.":               {"ticker": "CRM",    "sector": "Information Technology",  "country": "USA"},
        "MORGAN STANLEY":                     {"ticker": "MS",     "sector": "Financials",              "country": "USA"},
        "ABBOTT LABORATORIES":                {"ticker": "ABT",    "sector": "Health Care",             "country": "USA"},
        "AMERICAN EXPRESS COMPANY":           {"ticker": "AXP",    "sector": "Financials",              "country": "USA"},
        "IBM":                                {"ticker": "IBM",    "sector": "Information Technology",  "country": "USA"},
        "LINDE PLC":                          {"ticker": "LIN",    "sector": "Materials",               "country": "Ireland"},
        "MCDONALD'S CORPORATION":             {"ticker": "MCD",    "sector": "Consumer Discretionary",  "country": "USA"},
        "HSBC HOLDINGS PLC":                  {"ticker": "HSBC",   "sector": "Financials",              "country": "UK"},
        # Non-US — favor ADRs/USD when practical
        "SAP SE":                             {"ticker": "SAP",    "sector": "Information Technology",  "country": "Germany"},
        "LVMH":                               {"ticker": "LVMUY",  "sector": "Consumer Discretionary",  "country": "France"},   # ADR
        "HERMÈS INTERNATIONAL":               {"ticker": "HESAY",  "sector": "Consumer Discretionary",  "country": "France"},   # ADR
        "L'ORÉAL":                            {"ticker": "LRLCY",  "sector": "Consumer Staples",        "country": "France"},   # ADR
        "ROCHE HOLDING AG":                   {"ticker": "RHHBY",  "sector": "Health Care",             "country": "Switzerland"},  # ADR
        "NOVO NORDISK A/S":                   {"ticker": "NVO",    "sector": "Health Care",             "country": "Denmark"},  # ADR
        "TOYOTA MOTOR CORPORATION":           {"ticker": "TM",     "sector": "Consumer Discretionary",  "country": "Japan"},    # ADR
        "ASTRAZENECA PLC":                    {"ticker": "AZN",    "sector": "Health Care",             "country": "UK"},       # ADR
        "NOVARTIS AG":                        {"ticker": "NVS",    "sector": "Health Care",             "country": "Switzerland"}, # ADR
        "NESTLÉ S.A.":                        {"ticker": "NSRGY",  "sector": "Consumer Staples",        "country": "Switzerland"}, # ADR
        "SIEMENS AG":                         {"ticker": "SIEGY",  "sector": "Industrials",             "country": "Germany"},  # ADR
    }
