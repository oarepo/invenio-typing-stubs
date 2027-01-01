# Written by rpte-stubs. Put changes into stubs.toml, not here. 036fd20da7e0bd9a
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import Dumper as Dumper, SearchDumperExt as SearchDumperExt
from invenio_records_resources.records.api import FileRecord

from .api import File as File

type _JSON = dict[str, Any]

class CustomFieldsDumperExt(SearchDumperExt):
    _fields_var: str
    key: str

    def __init__(self, fields_var: str, key: str = "custom_fields") -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...

class PartialFileDumper(Dumper):
    def dump(self, record: Record, data: _JSON) -> dict[str, Any]: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> FileRecord: ...
