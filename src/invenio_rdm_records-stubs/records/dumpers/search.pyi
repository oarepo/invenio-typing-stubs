# Written by rpte-stubs. Put changes into stubs.toml, not here. e0424f0f5c40d884
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumper as BaseSearchDumper

from ...utils import simple_deepcopy as simple_deepcopy

class SearchDumper(BaseSearchDumper):
    def _copy_record(self, record: Record) -> dict[str, Any]: ...
    def _copy_data(self, data: dict[str, Any]) -> dict[str, Any]: ...
