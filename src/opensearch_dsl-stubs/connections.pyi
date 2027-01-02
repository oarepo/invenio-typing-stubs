# Written by rpte-stubs. Put changes into stubs.toml, not here. b42bb3ece2185f29
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from opensearchpy.client import OpenSearch as _OpenSearch

from .serializer import serializer as serializer

type _Client = _OpenSearch | str

class Connections(object):
    _kwargs: dict[Incomplete, Incomplete]
    _conns: dict[Incomplete, Incomplete]

    def __init__(self) -> None: ...
    def configure(self, **kwargs: Any) -> None: ...
    def add_connection(self, alias: str, conn: _OpenSearch) -> None: ...
    def remove_connection(self, alias: str) -> None: ...
    def create_connection(self, alias: str = "default", **kwargs: Any) -> _OpenSearch: ...
    def get_connection(self, alias: _Client = "default") -> _OpenSearch: ...

connections: Connections
configure: Callable[..., None]
add_connection: Callable[[str, _OpenSearch], None]
remove_connection: Callable[[str], None]
create_connection: Callable[..., _OpenSearch]
get_connection: Callable[..., _OpenSearch]
