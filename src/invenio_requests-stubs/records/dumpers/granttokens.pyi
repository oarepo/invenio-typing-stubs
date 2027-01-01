# Written by rpte-stubs. Put changes into stubs.toml, not here. 9abc607eef131653
from typing import Any

from invenio_records.dumpers import SearchDumperExt
from invenio_requests.records.api import Request

type _JSON = dict[str, Any]

class GrantTokensDumperExt(SearchDumperExt):
    grants_field: str
    fields: tuple[str, str, str, str]

    def __init__(self, *fields: str) -> None: ...
    def dump(self, request: Request, data: _JSON) -> None: ...
    def load(self, data: _JSON, request_cls: type[Request]) -> None: ...
