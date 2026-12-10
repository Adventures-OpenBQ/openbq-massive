# Copyright 2026 SecretoftheUniverse.com LLC. Licensed under the Apache License, Version 2.0.
# SPDX-License-Identifier: Apache-2.0

"""Massive provider module for OpenBB."""

from openbb_core.provider.abstract.provider import Provider

from openbq_massive.models.aggregates_extra import (
    MassiveDailyMarketSummaryFetcher,
    MassiveDailyTickerSummaryFetcher,
    MassivePreviousDayBarFetcher,
)
from openbq_massive.models.crypto_historical import MassiveCryptoHistoricalFetcher
from openbq_massive.models.currency_historical import MassiveCurrencyHistoricalFetcher
from openbq_massive.models.equity_historical import MassiveEquityHistoricalFetcher
from openbq_massive.models.futures_historical import MassiveFuturesHistoricalFetcher
from openbq_massive.models.index_historical import MassiveIndexHistoricalFetcher
from openbq_massive.models.movers import MassiveMarketMoversFetcher
from openbq_massive.models.nbbo import MassiveEquityNBBOFetcher
from openbq_massive.models.quote import MassiveEquityQuoteFetcher
from openbq_massive.models.snapshots import (
    MassiveCryptoSnapshotFetcher,
    MassiveMarketSnapshotsFetcher,
)
from openbq_massive.models.trades import MassiveLastTradeFetcher, MassiveTradesFetcher

massive_provider = Provider(
    name="massive",
    website="https://massive.com",
    description=(
        "Massive market-data APIs: US stocks, options, indices, forex and crypto "
        "aggregates, snapshots, reference data, corporate actions, fundamentals "
        "and news, served over a single REST API with Bearer-token auth."
    ),
    credentials=["api_key"],
    fetcher_dict={
        "EquityHistorical": MassiveEquityHistoricalFetcher,
        "EtfHistorical": MassiveEquityHistoricalFetcher,
        "CryptoHistorical": MassiveCryptoHistoricalFetcher,
        "CurrencyHistorical": MassiveCurrencyHistoricalFetcher,
        "IndexHistorical": MassiveIndexHistoricalFetcher,
        "FuturesHistorical": MassiveFuturesHistoricalFetcher,
        "MassivePreviousDayBar": MassivePreviousDayBarFetcher,
        "MassiveDailyMarketSummary": MassiveDailyMarketSummaryFetcher,
        "MassiveDailyTickerSummary": MassiveDailyTickerSummaryFetcher,
        "EquityQuote": MassiveEquityQuoteFetcher,
        "MarketSnapshots": MassiveMarketSnapshotsFetcher,
        "MarketMovers": MassiveMarketMoversFetcher,
        "EquityNBBO": MassiveEquityNBBOFetcher,
        "MassiveTrades": MassiveTradesFetcher,
        "MassiveLastTrade": MassiveLastTradeFetcher,
        "MassiveCryptoSnapshot": MassiveCryptoSnapshotFetcher,
    },
    repr_name="Massive",
)

__all__ = ["massive_provider"]
