# Written by rpte-stubs. Put changes into stubs.toml, not here. 240f50cf48b3636e
from typing import Any

from flask_principal import Identity

class DummyResultList:
    hits: list[dict[str, str]]

    def __init__(self, hits: list[dict[str, str]]) -> None: ...

class DummyExpandingService:
    _type: str

    def __init__(self, type: str) -> None: ...
    def read(self, identity: Identity, id_: str, **kwargs: Any) -> dict[str, str]: ...
    def read_many(self, identity: Identity, ids: list[str]) -> DummyResultList: ...
