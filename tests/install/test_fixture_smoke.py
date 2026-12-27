"""Smoke test that the tmp_arq0n_home fixture works."""

from __future__ import annotations

from pathlib import Path

from arq0n.core import config as config_mod


def test_fixture_redirects_default_config_dir(tmp_arq0n_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_DIR == tmp_arq0n_home
    assert tmp_arq0n_home.exists()
    assert (tmp_arq0n_home / ".state").exists()
    assert (tmp_arq0n_home / ".state" / "models").exists()


def test_fixture_redirects_config_path(tmp_arq0n_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_PATH == tmp_arq0n_home / "config.toml"
