# Copyright 2026 SecretoftheUniverse.com LLC. Licensed under the Apache License, Version 2.0.
# SPDX-License-Identifier: Apache-2.0

"""Tests for the snapshots, quotes and trades family (mocked HTTP)."""

from datetime import datetime, timezone

import pytest

from openbq_massive.models.nbbo import MassiveEquityNBBOFetcher
from openbq_massive.models.movers import MassiveMarketMoversFetcher
from openbq_massive.models.quote import MassiveEquityQuoteFetcher
from openbq_massive.models.snapshots import (
    MassiveCryptoSnapshotFetcher,
    MassiveMarketSnapshotsFetcher,
)
from openbq_massive.models.trades import MassiveLastTradeFetcher, MassiveTradesFetcher
from tests.conftest import run_async

AAPL = {
    "ticker": "AAPL",
    "day": {"o": 119.62, "h": 120.53, "l": 118.81, "c": 120.42, "v": 28727868},
    "prevDay": {"c": 119.49},
    "lastTrade": {"p": 120.47, "s": 236, "t": 1605195918306274000, "x": 10},
    "todaysChange": 0.98,
    "todaysChangePerc": 0.82,
    "updated": 1605195918306274000,
}


def _run(fetcher, params, creds):
    return run_async(fetcher.fetch_data, params, creds)


def test_equity_quote_merges_nbbo_and_snapshot(mock_http, massive_credentials):
    nbbo = {"results": {"P": 127.98, "S": 7, "T": "AAPL", "X": 19, "p": 127.96,
                        "s": 1, "x": 11, "t": 1617827221349730300, "q": 5}}  # fmt: skip
    mock_http(nbbo, {"ticker": AAPL})
    (q,) = _run(MassiveEquityQuoteFetcher, {"symbol": "aapl"}, massive_credentials)
    assert (q.symbol, q.bid, q.ask, q.bid_size, q.ask_size) == ("AAPL", 127.96, 127.98, 1, 7)
    assert (q.bid_exchange, q.ask_exchange) == ("11", "19")
    assert q.sip_timestamp == datetime.fromtimestamp(1617827221.3497303, tz=timezone.utc)
    assert (q.last_price, q.prev_close, q.open, q.volume) == (120.47, 119.49, 119.62, 28727868)
    assert q.change == 0.98 and q.change_percent == pytest.approx(0.0082)


def test_market_snapshots(mock_http, massive_credentials):
    calls = mock_http({"count": 1, "tickers": [AAPL]})
    (s,) = _run(MassiveMarketSnapshotsFetcher, {}, massive_credentials)
    assert calls[0]["url"].endswith("/v2/snapshot/locale/us/markets/stocks/tickers")
    assert (s.symbol, s.close, s.prev_close, s.change) == ("AAPL", 120.42, 119.49, 0.98)
    assert s.change_percent == pytest.approx(0.0082)


def test_market_movers_direction(mock_http, massive_credentials):
    calls = mock_http({"tickers": [AAPL, {"ticker": "NOPRICE"}]})
    rows = _run(MassiveMarketMoversFetcher, {"direction": "losers"}, massive_credentials)
    assert calls[0]["url"].endswith("/stocks/losers")
    assert len(rows) == 1  # row without a price cannot satisfy the required field
    m = rows[0]
    assert (m.symbol, m.price, m.change) == ("AAPL", 120.47, 0.98)
    assert m.change_percent == pytest.approx(0.0082)


def test_equity_nbbo(mock_http, massive_credentials):
    page = {"results": [{"ask_exchange": 0, "ask_price": 102.8, "ask_size": 3,
                         "bid_exchange": 11, "bid_price": 102.7, "bid_size": 60,
                         "sip_timestamp": 1517562000065321200}]}  # fmt: skip
    calls = mock_http(page)
    (n,) = _run(MassiveEquityNBBOFetcher, {"symbol": "AAPL", "limit": 1}, massive_credentials)
    assert calls[0]["url"].endswith("/v3/quotes/AAPL")
    assert (n.ask, n.ask_size, n.ask_exchange, n.bid, n.bid_size, n.bid_exchange) == (
        102.8, 3, "0", 102.7, 60, "11",
    )  # fmt: skip


def test_trades(mock_http, massive_credentials):
    page = {"results": [{"price": 10.5, "size": 100, "exchange": 4, "conditions": [12],
                         "id": "9", "sip_timestamp": 1517562000065321200}]}  # fmt: skip
    calls = mock_http(page)
    (t,) = _run(MassiveTradesFetcher, {"symbol": "AAPL", "limit": 5}, massive_credentials)
    assert calls[0]["url"].endswith("/v3/trades/AAPL")
    assert (t.symbol, t.price, t.size, t.exchange, t.conditions) == ("AAPL", 10.5, 100, 4, [12])
    assert t.timestamp.year == 2018


def test_last_trade(mock_http, massive_credentials):
    mock_http({"results": {"T": "AAPL", "p": 129.85, "s": 25, "x": 4, "c": [37], "t": 1617901342969834000}})
    (t,) = _run(MassiveLastTradeFetcher, {"symbol": "AAPL"}, massive_credentials)
    assert (t.symbol, t.price, t.size, t.exchange, t.conditions) == ("AAPL", 129.85, 25, 4, [37])


def test_crypto_snapshot_ms_timestamps(mock_http, massive_credentials):
    row = {"ticker": "X:BTCUSD", "day": {"o": 1, "h": 3, "l": 0.5, "c": 2, "v": 10},
           "prevDay": {"c": 1.5}, "lastTrade": {"p": 2.1, "s": 0.5, "t": 1605292686010, "x": 17},
           "todaysChange": 0.5, "todaysChangePerc": 33.3, "updated": 1605330008999}  # fmt: skip
    calls = mock_http({"tickers": [row]})
    (s,) = _run(MassiveCryptoSnapshotFetcher, {"symbol": "BTC-USD"}, massive_credentials)
    assert calls[0]["params"] == {"tickers": "X:BTCUSD"}
    assert (s.symbol, s.price, s.prev_close) == ("BTC-USD", 2.1, 1.5)
    assert s.timestamp == datetime.fromtimestamp(1605292686.010, tz=timezone.utc)


def test_doc_endpoints_declared():
    assert "rest/stocks/snapshots/top-market-movers" in MassiveMarketMoversFetcher.doc_endpoints
    assert "rest/crypto/snapshots/full-market-snapshot" in MassiveCryptoSnapshotFetcher.doc_endpoints
