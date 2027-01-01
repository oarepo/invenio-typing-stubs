# Written by rpte-stubs. Put changes into stubs.toml, not here. 99d4fad659e7fdd6
from typing import Any

from flask_principal import Identity
from invenio_records_resources.records.api import Record

from ..base import EndpointLink as EndpointLink, Link as Link

class RecordLink(Link):
    @staticmethod
    def vars(record: Record, vars: dict[str, Identity | str]) -> None: ...

class RecordEndpointLink(EndpointLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def vars(record: Record, vars: dict[str, Identity | str]) -> None: ...

def pagination_links(tpl: str) -> dict[str, Link]: ...
def pagination_endpoint_links(endpoint: str, params: list[str] | None = None) -> dict[str, EndpointLink]: ...
