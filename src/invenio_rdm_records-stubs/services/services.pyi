# Written by rpte-stubs. Put changes into stubs.toml, not here. 80399c8a39f751c8
from typing import Any, Never

from flask_principal import Identity
from flask_sqlalchemy.model import Model
from invenio_access.permissions import system_identity as system_identity, system_user_id as system_user_id
from invenio_accounts.models import User as User
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.resources.records.errors import DraftNotCreatedError as DraftNotCreatedError
from invenio_drafts_resources.services.records import RecordService as RecordService
from invenio_drafts_resources.services.records.uow import ParentRecordCommitOp as ParentRecordCommitOp
from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.records.models import RDMRecordQuota as RDMRecordQuota, RDMUserQuota as RDMUserQuota
from invenio_rdm_records.requests.file_modification import FileModification as FileModification
from invenio_rdm_records.requests.quota_increase import QuotaIncrease as QuotaIncrease
from invenio_rdm_records.requests.record_deletion import RecordDeletion as RecordDeletion
from invenio_rdm_records.services.access.service import RecordAccessService
from invenio_rdm_records.services.config import RDMRecordServiceConfig
from invenio_rdm_records.services.files.service import RDMFileService
from invenio_rdm_records.services.pids.service import PIDsService
from invenio_rdm_records.services.pids.tasks import register_or_update_pid as register_or_update_pid
from invenio_rdm_records.services.results import RDMDraftItem, RDMRecordItem, RDMRecordList, RDMRecordRevisionsList
from invenio_rdm_records.services.review.service import ReviewService
from invenio_records_resources.services import (
    LinksTemplate as LinksTemplate,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
)
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
from invenio_records_resources.services.uow import (
    RecordCommitOp as RecordCommitOp,
    RecordIndexDeleteOp as RecordIndexDeleteOp,
    RecordIndexOp as RecordIndexOp,
    TaskOp as TaskOp,
    unit_of_work as unit_of_work,
)
from invenio_requests.proxies import current_requests_service as requests_service
from invenio_requests.services.requests.results import RequestItem
from invenio_requests.services.results import EntityResolverExpandableField as EntityResolverExpandableField
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

from ..records.systemfields.deletion_status import RecordDeletionStatusEnum as RecordDeletionStatusEnum
from .errors import (
    CommunityRequiredError as CommunityRequiredError,
    DeletionStatusException as DeletionStatusException,
    EmbargoNotLiftedError as EmbargoNotLiftedError,
    RecordDeletedException as RecordDeletedException,
)
from .results import ParentCommunitiesExpandableField as ParentCommunitiesExpandableField

type _JSON = dict[str, Any]

class RDMRecordService(RecordService):
    _access: RecordAccessService | None
    _pids: PIDsService
    _review: ReviewService | None
    _schema_tombstone: ServiceSchemaWrapper
    _schema_quota: ServiceSchemaWrapper
    _schema_user_quota: ServiceSchemaWrapper
    config: RDMRecordServiceConfig  # type: ignore

    def __init__(
        self,
        config: RDMRecordServiceConfig,
        files_service: RDMFileService | None = None,
        draft_files_service: RDMFileService | None = None,
        access_service: RecordAccessService | None = None,
        pids_service: PIDsService | None = None,
        review_service: ReviewService | None = None,
    ) -> None: ...
    @property
    def access(self) -> RecordAccessService: ...
    @property
    def pids(self) -> PIDsService: ...
    @property
    def review(self) -> ReviewService: ...
    @property
    def expandable_fields(self) -> list[ParentCommunitiesExpandableField | EntityResolverExpandableField]: ...
    @property
    def schema_tombstone(self) -> ServiceSchemaWrapper: ...
    @property
    def schema_quota(self) -> ServiceSchemaWrapper: ...
    @property
    def schema_user_quota(self) -> ServiceSchemaWrapper: ...
    def lift_embargo(self, identity: Identity, _id: str, uow: UnitOfWork | None = None) -> None: ...
    def scan_expired_embargos(self, identity: Identity) -> RDMRecordList: ...
    def oai_result_item(self, identity: Identity, oai_record_source: dict[str, Any]) -> RDMRecordItem: ...
    def delete_record(
        self,
        identity: Identity,
        id_: str,
        data: _JSON,
        expand: bool = False,
        uow: UnitOfWork | None = None,
        revision_id: int | None = None,
    ) -> RDMRecordItem: ...
    def request_deletion(
        self, identity: Identity, id_: str, data: _JSON | None = None, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> RequestItem: ...
    def file_modification(
        self, identity: Identity, id_: str, data: _JSON | None = None, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> RequestItem: ...
    def update_tombstone(
        self, identity: Identity, id_: str, data: _JSON, expand: bool = False, uow: UnitOfWork | None = None
    ) -> RDMRecordItem: ...
    def cleanup_record(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> Never: ...
    def restore_record(
        self, identity: Identity, id_: str, expand: bool | dict[str, Any] = False, uow: UnitOfWork | None = None
    ) -> RDMRecordItem: ...
    def mark_record_for_purge(
        self, identity: Identity, id_: str, expand: bool = False, uow: UnitOfWork | None = None
    ) -> RDMRecordItem: ...
    def unmark_record_for_purge(
        self, identity: Identity, id_: str, expand: bool = False, uow: UnitOfWork | None = None
    ) -> RDMRecordItem: ...
    def purge_record(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> Never: ...
    def publish(
        self, identity: Identity, id_: str, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RDMRecordItem: ...
    def search(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> RDMRecordList: ...
    def search_drafts(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> RDMRecordList: ...
    def search_versions(
        self,
        identity: Identity,
        id_: str,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RDMRecordList: ...
    def scan_versions(
        self,
        identity: Identity,
        id_: str,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        permission_action: str = "read_deleted",
        **kwargs: Any,
    ) -> RDMRecordList: ...
    def read(
        self, identity: Identity, id_: str, expand: bool = False, include_deleted: bool = False
    ) -> RDMRecordItem: ...
    def read_draft(self, identity: Identity, id_: str, expand: bool = False) -> RDMDraftItem: ...
    def update_draft(
        self,
        identity: Identity,
        id_: str,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
    ) -> RDMDraftItem: ...
    def _update_quota(self, record: Model, quota_size: int, max_file_size: int, notes: str | None = None) -> None: ...
    def set_quota(
        self, identity: Identity, id_: str, data: _JSON, files_attr: str = "files", uow: UnitOfWork | None = None
    ) -> bool: ...
    def set_user_quota(self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork | None = None) -> bool: ...
    def quota_increase(
        self, identity: Identity, id_: str, data: _JSON = ..., uow: UnitOfWork | None = None, **kwargs: Any
    ) -> RequestItem: ...
    def search_revisions(self, identity: Identity, id_: str) -> RDMRecordRevisionsList: ...
    def read_revision(
        self, identity: Identity, id_: str, revision_id: int, include_previous: bool = False
    ) -> RDMRecordRevisionsList: ...
    def read_latest(self, identity: Identity, id_: str, expand: bool = False) -> RDMRecordItem: ...
    def create(
        self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RDMDraftItem: ...
    def edit(
        self, identity: Identity, id_: str, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RDMDraftItem: ...
    def new_version(
        self, identity: Identity, id_: str, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RDMDraftItem: ...
