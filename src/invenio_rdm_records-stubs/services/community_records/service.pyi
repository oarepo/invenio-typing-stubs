# Written by rpte-stubs. Put changes into stubs.toml, not here. fe04a84661c6c8ac
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.services.config import RDMCommunityRecordsConfig
from invenio_records_resources.services import RecordService, ServiceSchemaWrapper
from invenio_records_resources.services.records.results import RecordList
from opensearch_dsl.query import QueryString, Term

type _JSON = dict[str, Any]

class CommunityRecordsService(RecordService):
    _community_record_schema: ServiceSchemaWrapper
    config: RDMCommunityRecordsConfig  # type: ignore

    def __init__(self, config: RDMCommunityRecordsConfig) -> None: ...
    @property
    def community_record_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def community_cls(self) -> type[Community]: ...
    def search(
        self,
        identity: Identity,
        community_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        extra_filter: QueryString | Term | None = None,
        scan: bool = False,
        scan_params: dict[str, Incomplete] | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def _remove(
        self, community: Community, record: RDMRecord, identity: Identity
    ) -> list[dict[str, LazyString | str]]: ...
    def delete(
        self,
        identity: Identity,
        community_id: str,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
    ) -> list[dict[str, LazyString | str]]: ...
