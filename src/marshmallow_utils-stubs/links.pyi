# Written by rpte-stubs. Put changes into stubs.toml, not here. 5831eafd9ac150c5
from collections.abc import Callable, Iterator
from typing import Any

from _typeshed import Incomplete
from marshmallow.schema import Schema as _Schema
from uritemplate import URITemplate

type _JSON = dict[str, Any]

def _unpack_dict(data: _JSON) -> Iterator[Incomplete]: ...

class LinksFactory:
    _config: dict[str, type[_Schema]]

    def __init__(
        self, host: Callable[[], str] | str | None = None, config: dict[str, type[_Schema]] | None = None
    ) -> None: ...
    def get_schema(self, namespace: str, context: _JSON | None) -> _Schema | None: ...
    @property
    def host(self) -> str | None: ...
    def create_link(self, template: URITemplate, vars: _JSON) -> str: ...
    @staticmethod
    def preprocess_vars(vars: _JSON) -> _JSON: ...
    @staticmethod
    def base_url(scheme: str = "https", host: str | None = None, rendered_path: str = "/") -> str: ...
