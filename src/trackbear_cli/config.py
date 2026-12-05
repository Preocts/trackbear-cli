"""Manage a stateful configuration."""

from __future__ import annotations

import dataclasses
import functools
import json
import logging
import pathlib

# TODO: We eventually want this to land in the user home directory
_FILEPATH = pathlib.Path.cwd() / "trackbear-cli.json"
_DEFAULT_CONFIG = {
    "auth_token": "",
}

logger = logging.getLogger("trackbear-cli")


@functools.cache
def get_config() -> Config:
    """Get a loaded config. Cached response."""
    config = Config()
    config.load()
    return config


@dataclasses.dataclass(slots=True)
class Config:
    """Manage a stateful configuration."""

    auth_token: str = ""

    def __post_init__(self) -> None:
        self._validate_values()

    def _validate_values(self) -> None:
        """Validates all loaded values of the config, raises ValueError when needed."""
        # TODO: Replace this with attrs or pydantic
        if not isinstance(self.auth_token, str):  # pyright:ignore[reportUnnecessaryIsInstance]
            msg = "The TrackBear Auth token must be a string value."
            raise ValueError(msg)

    # TODO: This should eventually know if state has changed and noop whenever possible
    def load(self) -> None:
        """Load the configuration from disk."""
        if not _FILEPATH.exists():
            logger.info("No configuration found. Creating an empty configuration.")
            json.dump(_DEFAULT_CONFIG, _FILEPATH.open("w", encoding="UTF-8"), indent=2)

        config_dict = json.load(_FILEPATH.open())

        for key in _DEFAULT_CONFIG.keys():
            setattr(self, key, config_dict[key])

        self._validate_values()

    def save(self) -> None:
        """Save the configuration to disk."""
        self._validate_values()

        json.dump(self, _FILEPATH.open("w", encoding="utf-8"), indent=2, default=dataclasses.asdict)
