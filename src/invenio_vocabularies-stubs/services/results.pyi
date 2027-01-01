# Written by rpte-stubs. Put changes into stubs.toml, not here. fbe4a8c14d28ec42
from typing import Any

from invenio_records_resources.proxies import current_service_registry as current_service_registry
from invenio_records_resources.services import RecordServiceConfig as RecordServiceConfig
from invenio_records_resources.services.records.results import RecordList as RecordList
from invenio_search import current_search_client as current_search_client

from ..proxies import current_service as current_service

type _JSON = dict[str, Any]

class VocabularyTypeList(RecordList):
    @property
    def total(self) -> int: ...
    @property
    def custom_vocabulary_names(self) -> list[str]: ...
    def to_dict(self) -> _JSON: ...
    def _custom_vocabulary_statistics(self) -> dict[str, int]: ...
    def _generic_vocabulary_statistics(self) -> dict[str, int]: ...
