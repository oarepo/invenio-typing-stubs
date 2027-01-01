# Written by rpte-stubs. Put changes into stubs.toml, not here. c6dc1aae078a3f0e
from typing import Any

from invenio_records.dumpers import SearchDumperExt as SearchDumperExt
from invenio_records_resources.references import EntityGrant as EntityGrant
from invenio_requests.records.api import Request

type _JSON = dict[str, Any]

class GrantTokensDumperExt(SearchDumperExt):
    grants_field: str
    fields: tuple[str, str, str, str]

    def __init__(self, *fields: str) -> None: ...
    def dump(self, request: Request, data: _JSON) -> None: ...
    def load(self, data: _JSON, request_cls: type[Request]) -> None: ...
