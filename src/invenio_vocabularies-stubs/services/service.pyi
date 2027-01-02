# Written by rpte-stubs. Put changes into stubs.toml, not here. e17e512b626b2ef5
from typing import Any

from flask_principal import Identity
from invenio_cache import current_cache as current_cache
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import LinksTemplate as LinksTemplate, RecordService as RecordService
from invenio_records_resources.services.base.utils import map_search_params as map_search_params
from invenio_records_resources.services.records.results import RecordList
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper as ServiceSchemaWrapper
from invenio_records_resources.services.uow import unit_of_work as unit_of_work
from invenio_search.engine import dsl as dsl
from invenio_vocabularies.services.config import VocabulariesServiceConfig, VocabularyTypesServiceConfig
from invenio_vocabularies.services.results import VocabularyTypeList
from opensearch_dsl.query import Query

from ..records.models import VocabularyType as VocabularyType
from .tasks import process_datastream as process_datastream

type _JSON = dict[str, Any]

class VocabularyTypeService(RecordService):
    config: VocabularyTypesServiceConfig | type[VocabularyTypesServiceConfig]  # type: ignore

    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> Any: ...
    def search(self, identity: Identity, params: _JSON | None = None) -> VocabularyTypeList: ...

class VocabulariesService(RecordService):
    config: VocabulariesServiceConfig | type[VocabulariesServiceConfig]  # type: ignore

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
        extra_filter: Query | str | None = "",
        **kwargs: Any,
    ) -> RecordList: ...
    def read_many(
        self, identity: Identity, type: str, ids: list[str], fields: list[str] | None = None, **kwargs: Any
    ) -> RecordList: ...
    def launch(self, identity: Identity, data: _JSON) -> bool: ...
