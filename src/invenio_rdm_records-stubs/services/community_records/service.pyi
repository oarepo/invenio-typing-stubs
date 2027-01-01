# Written by rpte-stubs. Put changes into stubs.toml, not here. 9f4936f6ef995d2f
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.services.config import RDMCommunityRecordsConfig
from invenio_records_resources.services import (
    LinksTemplate as LinksTemplate,
    RecordService as RecordService,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
)
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
from invenio_records_resources.services.records.results import RecordList
from invenio_records_resources.services.uow import unit_of_work as unit_of_work
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

from ...proxies import current_record_communities_service as current_record_communities_service
from ...records.systemfields.deletion_status import RecordDeletionStatusEnum as RecordDeletionStatusEnum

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
        extra_filter: Query | None = None,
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
