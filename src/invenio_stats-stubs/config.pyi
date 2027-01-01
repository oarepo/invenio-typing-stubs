# Written by rpte-stubs. Put changes into stubs.toml, not here. a53656db4a79b614
from typing import Any

from kombu.entity import Exchange as _Exchange

from .utils import default_permission_factory as default_permission_factory

STATS_REGISTER_RECEIVERS: bool
STATS_EVENTS: dict[str, dict[str, Any]]
STATS_AGGREGATIONS: dict[str, dict[str, Any]]
STATS_QUERIES: dict[str, dict[str, Any]]

STATS_PERMISSION_FACTORY = default_permission_factory

STATS_MQ_EXCHANGE: _Exchange
STATS_REGISTER_INDEX_TEMPLATES: bool
STATS_EVENTS_UTC_DATETIME_ENABLED: bool
