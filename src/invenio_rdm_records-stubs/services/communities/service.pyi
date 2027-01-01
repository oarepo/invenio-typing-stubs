# Written by rpte-stubs. Put changes into stubs.toml, not here. d9c9132be29a2703
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import AnonymousIdentity as AnonymousIdentity, Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_communities.communities.services.results import CommunityListResult
from invenio_communities.proxies import current_communities as current_communities
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records.uow import ParentRecordCommitOp as ParentRecordCommitOp
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError, PIDUnregistered as PIDUnregistered
from invenio_rdm_records.records.api import RDMDraft, RDMParent, RDMRecord
from invenio_rdm_records.services.config import RDMRecordCommunitiesConfig
from invenio_records_resources.services import (
    RecordIndexerMixin as RecordIndexerMixin,
    Service as Service,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
)
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
from invenio_records_resources.services.records.results import RecordItem
from invenio_records_resources.services.uow import (
    IndexRefreshOp as IndexRefreshOp,
    RecordIndexOp as RecordIndexOp,
    unit_of_work as unit_of_work,
)
from invenio_requests import (
    current_request_type_registry as current_request_type_registry,
    current_requests_service as current_requests_service,
)
from invenio_requests.resolvers.registry import ResolverRegistry as ResolverRegistry
from invenio_requests.services.requests.results import RequestItem
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Bool, Query

from ...notifications.builders import (
    CommunityInclusionSubmittedNotificationBuilder as CommunityInclusionSubmittedNotificationBuilder,
)
from ...proxies import (
    current_rdm_records as current_rdm_records,
    current_rdm_records_service as current_rdm_records_service,
)
from ...requests import CommunityInclusion as CommunityInclusion, CommunitySubmission as CommunitySubmission
from ..errors import (
    CannotRemoveCommunityError as CannotRemoveCommunityError,
    CommunityAlreadyExists as CommunityAlreadyExists,
    InvalidAccessRestrictions as InvalidAccessRestrictions,
    OpenRequestAlreadyExists as OpenRequestAlreadyExists,
    RecordCommunityMissing as RecordCommunityMissing,
    RecordSubmissionClosedCommunityError as RecordSubmissionClosedCommunityError,
)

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
        self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork | None = None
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
        self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork | None = None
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
    def set_default(self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork | None = None) -> RDMParent: ...
    def bulk_add(
        self,
        identity: Identity,
        community_id: str,
        record_ids: list[str],
        set_default: bool = False,
        uow: UnitOfWork | None = None,
    ) -> list[dict[str, LazyString | str]]: ...
    def get_record_requests(self, identity: Identity, record: RecordItem) -> dict[str, str]: ...
