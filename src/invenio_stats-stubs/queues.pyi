# Written by rpte-stubs. Put changes into stubs.toml, not here. 4533b6757e73e071
from kombu.entity import Exchange

def declare_queues() -> list[dict[str, Exchange | str]]: ...
