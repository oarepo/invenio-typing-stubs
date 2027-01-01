# Written by rpte-stubs. Put changes into stubs.toml, not here. 1be0fc4f35a85a27
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumper as BaseSearchDumper

class SearchDumper(BaseSearchDumper):
    def _copy_record(self, record: Record) -> dict[str, Any]: ...
    def _copy_data(self, data: dict[str, Any]) -> dict[str, Any]: ...
