# Copyright 2026 SecretoftheUniverse.com LLC. Licensed under the Apache License, Version 2.0.
# SPDX-License-Identifier: Apache-2.0
"""Massive namespace router: obb.massive.* / /api/v1/massive/...

Mirror commands over the massive fetchers, GENERATED rather than hand-written.
For every key in massive_provider.fetcher_dict that has a row in MIRRORS, one
command is registered at the standard path under the massive prefix, with model
"Massive" + <standard model>. That model is a second key for the very same
fetcher (see openbq_massive/__init__.py), so the command's only provider is
massive and its rows, errors and HTTP statuses are identical to the standard
command with provider=massive. No data code lives here.

Why a static table and not openbb_core's CommandMap: this module is imported BY
openbb's extension loader (RouterLoader.from_extensions). Calling CommandMap()
here re-enters that lru_cache'd loader from a half-initialised state and loads
every extension a second time. The table has no import-time dependency on any
other extension, and tests/test_massive_router.py pins it to the real
CommandMap after load, so a wrong or missing row fails CI. The standard routes
carry no widget_config, so the sub-category has to live here anyway.

Massive-specific keys (no standard path) are served from SPECIFIC: the same
generated command, bound to the key itself, at a path chosen here.
"""

from openbb_core.app.model.command_context import CommandContext
from openbb_core.app.model.obbject import OBBject
from openbb_core.app.provider_interface import (
    ExtraParams,
    ProviderChoices,
    StandardParams,
)
from openbb_core.app.query import Query as OBBQuery
from openbb_core.app.router import Router

from openbq_massive import massive_provider

# standard model -> (standard path, widget subCategory)
MIRRORS: dict[str, tuple[str, str]] = {
    "EquityHistorical": ("/equity/price/historical", "Price"),
    "EquityQuote": ("/equity/price/quote", "Price"),
    "EquityNBBO": ("/equity/price/nbbo", "Price"),
    "MarketSnapshots": ("/equity/market_snapshots", "Price"),
    "EquityInfo": ("/equity/profile", "Profile"),
    "EquitySearch": ("/equity/search", "Search"),
    "EquityPeers": ("/equity/compare/peers", "Profile"),
    "IncomeStatement": ("/equity/fundamental/income", "Fundamental"),
    "BalanceSheet": ("/equity/fundamental/balance", "Fundamental"),
    "CashFlowStatement": ("/equity/fundamental/cash", "Fundamental"),
    "FinancialRatios": ("/equity/fundamental/ratios", "Fundamental"),
    "HistoricalDividends": ("/equity/fundamental/dividends", "Fundamental"),
    "HistoricalSplits": ("/equity/fundamental/historical_splits", "Fundamental"),
    "CompanyFilings": ("/equity/fundamental/filings", "Fundamental"),
    "ShortVolume": ("/equity/shorts/short_volume", "Ownership"),
    "ShareStatistics": ("/equity/ownership/share_statistics", "Ownership"),
    "InsiderTrading": ("/equity/ownership/insider_trading", "Ownership"),
    "Form13FHR": ("/equity/ownership/form_13f", "Ownership"),
    "CalendarDividend": ("/equity/calendar/dividend", "Calendar"),
    "CalendarIpo": ("/equity/calendar/ipo", "Calendar"),
    "CalendarSplits": ("/equity/calendar/splits", "Calendar"),
    "EtfHistorical": ("/etf/historical", "Price"),
    "EtfSearch": ("/etf/search", "Search"),
    "EtfInfo": ("/etf/info", "Reference"),
    "EtfHoldings": ("/etf/holdings", "Reference"),
    "CryptoHistorical": ("/crypto/price/historical", "Price"),
    "CryptoSearch": ("/crypto/search", "Search"),
    "CurrencyHistorical": ("/currency/price/historical", "Price"),
    "CurrencyPairs": ("/currency/search", "Search"),
    "CurrencySnapshots": ("/currency/snapshots", "Price"),
    "AvailableIndices": ("/index/available", "Reference"),
    "IndexSearch": ("/index/search", "Search"),
    "IndexSnapshots": ("/index/snapshots", "Price"),
    "IndexHistorical": ("/index/price/historical", "Price"),
    "CompanyNews": ("/news/company", "News"),
    "OptionsChains": ("/derivatives/options/chains", "Options"),
    "OptionsUnusual": ("/derivatives/options/unusual", "Options"),
    "OptionsSnapshots": ("/derivatives/options/snapshots", "Options"),
    "FuturesHistorical": ("/derivatives/futures/historical", "Futures"),
    "FuturesInstruments": ("/derivatives/futures/instruments", "Futures"),
    "FuturesInfo": ("/derivatives/futures/info", "Futures"),
}

# Massive-specific model -> (path, widget subCategory). No standard command exists for these, so
# the path is ours; tests/test_massive_router.py fails on a key with no row.
SPECIFIC: dict[str, tuple[str, str]] = {
    "MassivePreviousDayBar": ("/equity/price/previous_day", "Price"),
    "MassiveDailyMarketSummary": ("/equity/price/daily_market_summary", "Price"),
    "MassiveDailyTickerSummary": ("/equity/price/daily_ticker_summary", "Price"),
    "MassiveTrades": ("/equity/price/trades", "Price"),
    "MassiveLastTrade": ("/equity/price/last_trade", "Price"),
    "MassiveUnifiedSnapshot": ("/snapshot", "Price"),
    "MassiveSma": ("/technical/sma", "Technical"),
    "MassiveEma": ("/technical/ema", "Technical"),
    "MassiveRsi": ("/technical/rsi", "Technical"),
    "MassiveMacd": ("/technical/macd", "Technical"),
    "MassiveTickerTypes": ("/reference/ticker_types", "Reference"),
    "MassiveTickerEvents": ("/reference/ticker_events", "Reference"),
    "MassiveMarketStatus": ("/reference/market_status", "Reference"),
    "MassiveMarketHolidays": ("/reference/market_holidays", "Reference"),
    "MassiveExchanges": ("/reference/exchanges", "Reference"),
    "MassiveConditionCodes": ("/reference/condition_codes", "Reference"),
    "MassiveReferenceDividends": ("/reference/dividends", "Reference"),
    "MassiveReferenceSplits": ("/reference/splits", "Reference"),
    "MassiveShortInterest": ("/equity/shorts/short_interest", "Shorts"),
    "MassiveTenKSections": ("/equity/fundamental/ten_k_sections", "Filings"),
    "MassiveEightKText": ("/equity/fundamental/eight_k_text", "Filings"),
    "MassiveEightKDisclosures": ("/equity/fundamental/eight_k_disclosures", "Filings"),
    "MassiveRiskFactors": ("/equity/fundamental/risk_factors", "Filings"),
    "MassiveRiskCategories": ("/equity/fundamental/risk_categories", "Filings"),
    "MassiveDisclosureCategories": ("/equity/fundamental/disclosure_categories", "Filings"),
    "MassiveForm3": ("/equity/ownership/form_3", "Ownership"),
    "MassiveInsiderHoldings": ("/equity/ownership/insider_holdings", "Ownership"),
    "MassiveInsiderActivity": ("/equity/ownership/insider_activity", "Ownership"),
    "MassiveEtfFundFlows": ("/etf/fund_flows", "ETF Global"),
    "MassiveEtfAnalytics": ("/etf/analytics", "ETF Global"),
    "MassiveEtfTaxonomies": ("/etf/taxonomies", "ETF Global"),
    "MassiveFuturesSchedules": ("/derivatives/futures/schedules", "Futures"),
    "MassiveFuturesSnapshot": ("/derivatives/futures/snapshot", "Futures"),
    "MassiveFuturesTrades": ("/derivatives/futures/trades", "Futures"),
    "MassiveFuturesQuotes": ("/derivatives/futures/quotes", "Futures"),
    "MassiveFuturesMarketStatus": ("/derivatives/futures/market_status", "Futures"),
    "MassiveFuturesExchanges": ("/derivatives/futures/exchanges", "Futures"),
    "MassiveCurrencyConversion": ("/currency/conversion", "Currency"),
    "MassiveForexLastQuote": ("/currency/last_quote", "Currency"),
    "MassiveCryptoSnapshot": ("/crypto/snapshot", "Crypto"),
    "MassiveCryptoLastTrade": ("/crypto/last_trade", "Crypto"),
    "MassiveCryptoTrades": ("/crypto/trades", "Crypto"),
}

router = Router(prefix="", description="Massive provider namespace (obb.massive.*).")


def _register(model: str, path: str, sub_category: str) -> None:
    """Register one generated command for fetcher key `model` at `path`."""

    # The signature is the standard command shape: Router.command's
    # SignatureInspector validates these four annotations and injects the
    # Massive<Std> model's provider/params into them. The body must reference NO
    # closure variable: a referenced free variable would show up in locals()
    # and be passed on to Query.
    async def mirror(
        cc: CommandContext,
        provider_choices: ProviderChoices,
        standard_params: StandardParams,
        extra_params: ExtraParams,
    ) -> OBBject:
        return await OBBject.from_query(OBBQuery(**locals()))

    # operationId = module + __name__, and the Python interface keys on the
    # path, so every generated function needs its own name.
    mirror.__name__ = mirror.__qualname__ = path.strip("/").replace("/", "_")
    mirror.__doc__ = (
        f"Massive {path}: Massive data (provider=massive), in the massive namespace."
    )
    router.command(
        mirror,
        model=model,
        path=path,
        widget_config={"category": "Massive", "subCategory": sub_category, "source": ["Massive"]},
    )


for _std_model in list(massive_provider.fetcher_dict):
    if _std_model in MIRRORS:
        _register(f"Massive{_std_model}", *MIRRORS[_std_model])
    elif _std_model in SPECIFIC:
        _register(_std_model, *SPECIFIC[_std_model])
