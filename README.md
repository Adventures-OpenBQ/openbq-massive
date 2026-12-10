# openbq-massive

Provider extension for [Massive](https://massive.com) (formerly Polygon.io) market data, for ODP 5.0 (openbb-core 2.x). It adds a `massive` provider to the standard OpenBB routes and an `obb.massive.*` namespace that mirrors those routes.

## Install

```
pip install -e .
```

Requires Python 3.10+ and `openbb-core>=2.0.1,<3`.

## Credential

Set `MASSIVE_API_KEY` in the environment, or the OpenBB credential `massive_api_key`. `.env.example` shows the variable with no value. The key is sent only as an `Authorization: Bearer` header and never appears in a URL.

## Usage

```python
obb.massive.equity.price.historical("AAPL")                      # mirror route
obb.equity.price.historical("AAPL", provider="massive")          # standard route
```

Each mirror route is the standard route restricted to Massive: same rows, errors and HTTP statuses as `provider="massive"`. Massive-specific fetchers (no standard model) have no mirror route and are reached through the fetcher key.

## Endpoints

Standard fetchers (41), generated from `massive_provider.fetcher_dict` and `MIRRORS`:

| Standard model | Massive endpoint (docs path) | obb.massive route |
|---|---|---|
| EquityHistorical | `rest/stocks/aggregates/custom-bars`, `rest/indices/aggregates/custom-bars`, `rest/options/aggregates/custom-bars` | `/equity/price/historical` |
| EtfHistorical | `rest/stocks/aggregates/custom-bars`, `rest/indices/aggregates/custom-bars`, `rest/options/aggregates/custom-bars` | `/etf/historical` |
| CryptoHistorical | `rest/crypto/aggregates/custom-bars` | `/crypto/price/historical` |
| CurrencyHistorical | `rest/forex/aggregates/custom-bars` | `/currency/price/historical` |
| IndexHistorical | `rest/indices/aggregates/custom-bars` | `/index/price/historical` |
| FuturesHistorical | `rest/futures/aggregates` | `/derivatives/futures/historical` |
| EquityQuote | `rest/stocks/snapshots/single-ticker-snapshot`, `rest/stocks/trades-quotes/last-quote` | `/equity/price/quote` |
| MarketSnapshots | `rest/stocks/snapshots/full-market-snapshot` | `/equity/market_snapshots` |
| EquityNBBO | `rest/stocks/trades-quotes/quotes` | `/equity/price/nbbo` |
| EquityInfo | `rest/stocks/tickers/ticker-overview` | `/equity/profile` |
| EquitySearch | `rest/stocks/tickers/all-tickers` | `/equity/search` |
| EquityPeers | `rest/stocks/tickers/related-tickers` | `/equity/compare/peers` |
| CurrencyPairs | `rest/forex/tickers/all-tickers` | `/currency/search` |
| CurrencySnapshots | `rest/forex/snapshots/full-market-snapshot` | `/currency/snapshots` |
| CryptoSearch | `rest/crypto/tickers/all-tickers` | `/crypto/search` |
| AvailableIndices | `rest/indices/tickers/all-tickers` | `/index/available` |
| IndexSearch | `rest/indices/tickers/all-tickers` | `/index/search` |
| IndexSnapshots | `rest/indices/snapshots/indices-snapshot` | `/index/snapshots` |
| IncomeStatement | `rest/stocks/fundamentals/income-statements` | `/equity/fundamental/income` |
| BalanceSheet | `rest/stocks/fundamentals/balance-sheets` | `/equity/fundamental/balance` |
| CashFlowStatement | `rest/stocks/fundamentals/cash-flow-statements` | `/equity/fundamental/cash` |
| FinancialRatios | `rest/stocks/fundamentals/ratios` | `/equity/fundamental/ratios` |
| ShortVolume | `rest/stocks/fundamentals/short-volume` | `/equity/shorts/short_volume` |
| ShareStatistics | `rest/stocks/fundamentals/float` | `/equity/ownership/share_statistics` |
| HistoricalDividends | `rest/stocks/corporate-actions/dividends` | `/equity/fundamental/dividends` |
| CalendarDividend | `rest/stocks/corporate-actions/dividends` | `/equity/calendar/dividend` |
| HistoricalSplits | `rest/stocks/corporate-actions/splits` | `/equity/fundamental/historical_splits` |
| CalendarSplits | `rest/stocks/corporate-actions/splits` | `/equity/calendar/splits` |
| CalendarIpo | `rest/stocks/corporate-actions/ipos` | `/equity/calendar/ipo` |
| CompanyNews | `rest/stocks/news` | `/news/company` |
| CompanyFilings | `rest/stocks/filings/index` | `/equity/fundamental/filings` |
| InsiderTrading | `rest/stocks/filings/form-4` | `/equity/ownership/insider_trading` |
| Form13FHR | `rest/stocks/filings/13-f-filings` | `/equity/ownership/form_13f` |
| EtfHoldings | `rest/partners/etf-global/constituents` | `/etf/holdings` |
| EtfInfo | `rest/partners/etf-global/profiles` | `/etf/info` |
| EtfSearch | `rest/partners/etf-global/profiles` | `/etf/search` |
| OptionsChains | `rest/options/snapshots/option-chain-snapshot` | `/derivatives/options/chains` |
| OptionsUnusual | `rest/options/unusual-options-activity/unusual-trades` | `/derivatives/options/unusual` |
| OptionsSnapshots | `rest/options/contracts/all-contracts`, `rest/options/contracts/contract-overview` | `/derivatives/options/snapshots` |
| FuturesInstruments | `rest/futures/products` | `/derivatives/futures/instruments` |

Massive-specific fetchers (44), no standard model:

| Key | Massive endpoint (docs path) |
|---|---|
| MassivePreviousDayBar | `rest/stocks/aggregates/previous-day-bar`, `rest/options/aggregates/previous-day-bar`, `rest/indices/aggregates/previous-day-bar`, `rest/forex/aggregates/previous-day-bar`, `rest/crypto/aggregates/previous-day-bar` |
| MassiveDailyMarketSummary | `rest/stocks/aggregates/daily-market-summary`, `rest/forex/aggregates/daily-market-summary`, `rest/crypto/aggregates/daily-market-summary` |
| MassiveDailyTickerSummary | `rest/stocks/aggregates/daily-ticker-summary`, `rest/crypto/aggregates/daily-ticker-summary`, `rest/indices/aggregates/daily-ticker-summary`, `rest/options/aggregates/daily-ticker-summary` |
| MarketMovers | `rest/stocks/snapshots/top-market-movers` |
| MassiveTrades | `rest/stocks/trades-quotes/trades` |
| MassiveLastTrade | `rest/stocks/trades-quotes/last-trade` |
| MassiveCryptoSnapshot | `rest/crypto/snapshots/full-market-snapshot` |
| MassiveTickerTypes | `rest/stocks/tickers/ticker-types`, `rest/forex/tickers/ticker-types` |
| MassiveTickerEvents | `rest/stocks/corporate-actions/ticker-events` |
| MassiveMarketStatus | `rest/stocks/market-operations/market-status`, `rest/options/market-operations/market-status`, `rest/crypto/market-operations/market-status`, `rest/forex/market-operations/market-status`, `rest/indices/market-operations/market-status` |
| MassiveMarketHolidays | `rest/stocks/market-operations/market-holidays`, `rest/options/market-operations/market-holidays`, `rest/crypto/market-operations/market-holidays`, `rest/forex/market-operations/market-holidays`, `rest/indices/market-operations/market-holidays` |
| MassiveExchanges | `rest/stocks/market-operations/exchanges`, `rest/options/market-operations/exchanges`, `rest/crypto/market-operations/exchanges`, `rest/forex/market-operations/exchanges` |
| MassiveConditionCodes | `rest/stocks/market-operations/condition-codes`, `rest/options/market-operations/condition-codes`, `rest/crypto/market-operations/condition-codes` |
| MassiveShortInterest | `rest/stocks/fundamentals/short-interest` |
| MassiveReferenceDividends | `rest/stocks/corporate-actions/reference-dividends` |
| MassiveReferenceSplits | `rest/stocks/corporate-actions/reference-splits` |
| MassiveTenKSections | `rest/stocks/filings/10-k-sections` |
| MassiveEightKText | `rest/stocks/filings/8-k-text` |
| MassiveEightKDisclosures | `rest/stocks/filings/8-k-disclosures` |
| MassiveRiskFactors | `rest/stocks/filings/risk-factors` |
| MassiveRiskCategories | `rest/stocks/filings/risk-categories` |
| MassiveDisclosureCategories | `rest/stocks/filings/disclosure-categories` |
| MassiveForm3 | `rest/stocks/filings/form-3` |
| MassiveInsiderHoldings | `rest/stocks/filings/insider-holdings` |
| MassiveInsiderActivity | `rest/stocks/filings/insider-activity` |
| MassiveEtfFundFlows | `rest/partners/etf-global/fundflows` |
| MassiveEtfAnalytics | `rest/partners/etf-global/analytics` |
| MassiveEtfTaxonomies | `rest/partners/etf-global/taxonomies` |
| MassiveFuturesSchedules | `rest/futures/schedules` |
| MassiveFuturesSnapshot | `rest/futures/snapshots/contracts-snapshot` |
| MassiveFuturesTrades | `rest/futures/trades-quotes/trades` |
| MassiveFuturesQuotes | `rest/futures/trades-quotes/quotes` |
| MassiveFuturesMarketStatus | `rest/futures/market-operations/market-status` |
| MassiveFuturesExchanges | `rest/futures/market-operations/exchanges` |
| MassiveCurrencyConversion | `rest/forex/currency-conversion` |
| MassiveCryptoLastTrade | `rest/crypto/trades/last-trade` |
| MassiveForexLastQuote | `rest/forex/quotes/last-quote` |
| MassiveSma | `rest/stocks/technical-indicators/simple-moving-average` |
| MassiveEma | `rest/stocks/technical-indicators/exponential-moving-average` |
| MassiveRsi | `rest/stocks/technical-indicators/relative-strength-index` |
| MassiveMacd | `rest/stocks/technical-indicators/moving-average-convergence-divergence` |
| MassiveUnifiedSnapshot | `rest/stocks/snapshots/unified-snapshot`, `rest/crypto/snapshots/unified-snapshot`, `rest/forex/snapshots/unified-snapshot`, `rest/indices/snapshots/unified-snapshot`, `rest/options/snapshots/unified-snapshot` |
| MassiveCryptoTrades | `rest/crypto/trades/trades` |
| MassiveMarketMovers | `rest/stocks/snapshots/top-market-movers` |

`EtfHistorical` is served by the equity bars fetcher.

## Entitlements

The key this was built against is entitled to Stocks and to ETF Global constituents, fund flows, profiles and taxonomies. It gets 403 on ETF Global analytics, the options chain snapshot, indices bars and snapshots, crypto trades, and forex quotes / last quote. Those calls surface as `UnauthorizedError` carrying Massive's message. Your plan may differ.

## Known deviations

- Short interest is Massive-specific (`MassiveShortInterest`): `EquityShortInterest` requires five fields Massive does not return.
- `OptionsSnapshots` carries contract reference data and no prices.
- `Form13FHR` needs the manager CIK as the symbol.
- Non-basic Massive endpoints are excluded; the exclusions (alternative/economy data, non-ETF-Global partner feeds, options analytics/exposure and trades/quotes, non-stock indicators, ticker overviews and single-ticker snapshots, forex historical quotes) are listed with reasons in `tests/test_endpoint_coverage.py`, which fails if any other documented endpoint is uncovered.

## Tests

Offline (mocked HTTP only):

```
.venv/bin/pytest -q
.venv/bin/python scripts/smoke.py
```

Live, against the real API (the env file contains `MASSIVE_API_KEY=op://Private/Massive/MASSIVE_API_KEY`; `tests/test_network.py` is added in a later task):

```
op run --env-file=<file> -- .venv/bin/pytest tests/test_network.py -m network -v
```

## Licence

Apache-2.0, see `LICENSE` and `NOTICE`.
