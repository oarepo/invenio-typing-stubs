# Written by rpte-stubs. Put changes into stubs.toml, not here. 4bfde6ed3184b67a
from typing import Any, Never

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import RecordService
from invenio_records_resources.services.records.results import RecordList
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_vocabularies.services.config import VocabulariesServiceConfig, VocabularyTypesServiceConfig
from invenio_vocabularies.services.results import VocabularyTypeList
from opensearch_dsl.query import Term

from ..records.models import VocabularyType

type _JSON = dict[str, Any]

class VocabularyTypeService(RecordService):
    config: type[VocabularyTypesServiceConfig]  # type: ignore

    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> Never: ...
    def search(self, identity: Identity, params: _JSON | None = None) -> VocabularyTypeList: ...

class VocabulariesService(RecordService):
    config: type[VocabulariesServiceConfig]  # type: ignore

    @property
    def task_schema(self) -> ServiceSchemaWrapper: ...
    def create_type(
        self, identity: Identity, id: str, pid_type: str, uow: UnitOfWork | None = None
    ) -> VocabularyType: ...
    def search(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def read_all(
        self,
        identity: Identity,
        fields: list[str],
        type: str,
        cache: bool = True,
        extra_filter: Term | str | None = "",
        **kwargs: Any,
    ) -> RecordList: ...
    def read_many(
        self, identity: Identity, type: str, ids: list[str], fields: list[str] | None = None, **kwargs: Any
    ) -> RecordList: ...
    def launch(self, identity: Identity, data: _JSON) -> bool: ...
