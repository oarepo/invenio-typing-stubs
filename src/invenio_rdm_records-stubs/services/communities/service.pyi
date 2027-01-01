# Written by rpte-stubs. Put changes into stubs.toml, not here. cd17a005ef0b83b7
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_communities.communities.services.results import CommunityListResult
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMDraft, RDMParent, RDMRecord
from invenio_rdm_records.services.config import RDMRecordCommunitiesConfig
from invenio_records_resources.services import RecordIndexerMixin, Service, ServiceSchemaWrapper
from invenio_records_resources.services.records.results import RecordItem
from invenio_requests.services.requests.results import RequestItem
from opensearch_dsl.query import Bool, Query

type _JSON = dict[str, Any]

class RecordCommunitiesService(Service, RecordIndexerMixin):
    _schema: ServiceSchemaWrapper
    _communities_schema: ServiceSchemaWrapper
    config: RDMRecordCommunitiesConfig  # type: ignore

    def __init__(self, config: RDMRecordCommunitiesConfig) -> None: ...
    @property
    def schema(self) -> ServiceSchemaWrapper: ...
    @property
    def communities_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def record_cls(self) -> type[RDMRecord]: ...
    @property
    def draft_cls(self) -> type[RDMDraft]: ...
    def _exists(self, community_id: str, record: RDMRecord) -> str | None: ...
    def _include(
        self,
        identity: Identity,
        community_id: str,
        comment: dict[str, dict[str, str]] | None,
        require_review: bool,
        record: RDMRecord,
        uow: UnitOfWork,
    ) -> RequestItem: ...
    def add(
        self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork
    ) -> tuple[list[dict[str, Any]], list[dict[str, LazyString | str]]]: ...
    def _remove(
        self,
        identity: Identity,
        community: dict[str, str],
        record: RDMRecord,
        valid_data: dict[str, list[dict[str, str]]],
        errors: list[dict[str, LazyString | str]],
        uow: UnitOfWork,
    ) -> None: ...
    def remove(
        self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork
    ) -> tuple[list[dict[str, str]], list[dict[str, LazyString | str]]]: ...
    def search(
        self,
        identity: Identity,
        id_: str,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> CommunityListResult: ...
    @staticmethod
    def _get_excluded_communities_filter(record: RDMRecord, identity: Identity, id_: str) -> Bool: ...
    def search_suggested_communities(
        self,
        identity: Identity,
        id_: str,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        by_membership: bool = False,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> CommunityListResult: ...
    def set_default(self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork) -> RDMParent: ...
    def bulk_add(
        self,
        identity: Identity,
        community_id: str,
        record_ids: list[str],
        set_default: bool = False,
        uow: UnitOfWork | None = None,
    ) -> list[dict[str, LazyString | str]]: ...
    def get_record_requests(self, identity: Identity, record: RecordItem) -> dict[str, str]: ...
