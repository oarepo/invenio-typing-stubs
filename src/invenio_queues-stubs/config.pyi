# Written by rpte-stubs. Put changes into stubs.toml, not here. 5e4899d255191664
from kombu.entity import Exchange

from .utils import get_connection_pool

QUEUES_BROKER_URL: str | None

QUEUES_CONNECTION_POOL = get_connection_pool

QUEUES_DEFINITIONS: list[dict[str, str | Exchange]]
