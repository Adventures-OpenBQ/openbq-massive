# Copyright 2026 SecretoftheUniverse.com LLC. Licensed under the Apache License, Version 2.0.
# SPDX-License-Identifier: Apache-2.0

"""Massive provider module for OpenBB."""

from openbb_core.provider.abstract.provider import Provider

massive_provider = Provider(
    name="massive",
    website="https://massive.com",
    description=(
        "Massive market-data APIs: US stocks, options, indices, forex and crypto "
        "aggregates, snapshots, reference data, corporate actions, fundamentals "
        "and news, served over a single REST API with Bearer-token auth."
    ),
    credentials=["api_key"],
    fetcher_dict={},
    repr_name="Massive",
)

__all__ = ["massive_provider"]
