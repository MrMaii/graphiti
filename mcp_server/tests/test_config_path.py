import os
from pathlib import Path

from graphiti_mcp_server import _configure_config_path


def test_config_path_environment_is_preserved_without_cli_override(monkeypatch):
    env_config = Path('/deploy/config.yaml')
    default_config = Path('/app/config/config.yaml')
    monkeypatch.setenv('CONFIG_PATH', str(env_config))

    _configure_config_path(None, default_config)

    assert Path(os.environ['CONFIG_PATH']) == env_config


def test_config_path_cli_override_wins(monkeypatch):
    cli_config = Path('/cli/config.yaml')
    monkeypatch.setenv('CONFIG_PATH', '/deploy/config.yaml')

    _configure_config_path(cli_config, Path('/app/config/config.yaml'))

    assert Path(os.environ['CONFIG_PATH']) == cli_config
