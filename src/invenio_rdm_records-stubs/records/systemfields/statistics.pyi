# Written by rpte-stubs. Put changes into stubs.toml, not here. 5947bfbfd449b268
from typing import Any, Self, overload

from invenio_rdm_records.records.api import RDMRecord
from invenio_records.systemfields import SystemField as SystemField
from invenio_search.proxies import current_search_client as current_search_client
from invenio_search.utils import build_alias_name as build_alias_name

from ..stats import Statistics as Statistics

class RecordStatisticsField(SystemField):
    def _get_record_stats(self, record: RDMRecord) -> dict[str, dict[str, float | int]]: ...
    @overload
    def __get__(self, record: None, owner: type[RDMRecord] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: RDMRecord, owner: type[RDMRecord] | None = ...) -> dict[str, dict[str, float | int]]: ...
    def pre_commit(self, record: Any, **kwargs: Any) -> None: ...
    def pre_dump(self, record: Any, data: Any, **kwargs: Any) -> None: ...
