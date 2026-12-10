# Copyright 2026 SecretoftheUniverse.com LLC. Licensed under the Apache License, Version 2.0.
# SPDX-License-Identifier: Apache-2.0

def test_provider_identity():
    from openbq_massive import massive_provider

    assert massive_provider.name == "massive"
    # credentials=["api_key"] becomes the field massive_api_key
    assert massive_provider.credentials == ["massive_api_key"]


def test_entry_points_declared():
    import pathlib
    import tomllib

    cfg = tomllib.loads(pathlib.Path("pyproject.toml").read_text())
    eps = cfg["project"]["entry-points"]
    assert eps["openbb_provider_extension"]["massive"] == "openbq_massive:massive_provider"
    assert eps["openbb_core_extension"]["massive"] == "openbq_massive.massive_router:router"
