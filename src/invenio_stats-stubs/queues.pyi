# Written by rpte-stubs. Put changes into stubs.toml, not here. d9146c8386b2c300
from kombu.entity import Exchange

from .proxies import current_stats as current_stats

def declare_queues() -> list[dict[str, Exchange | str]]: ...
