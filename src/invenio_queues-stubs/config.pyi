# Written by rpte-stubs. Put changes into stubs.toml, not here. 3b763a13c086b8ce
from kombu.entity import Exchange

from .utils import get_connection_pool as get_connection_pool

QUEUES_BROKER_URL: str | None

QUEUES_CONNECTION_POOL = get_connection_pool

QUEUES_DEFINITIONS: list[dict[str, str | Exchange]]
