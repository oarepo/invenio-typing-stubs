# Written by rpte-stubs. Put changes into stubs.toml, not here. 12bacbefbdcb6474
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records import RecordService as RecordService
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier
from invenio_rdm_records.services.config import RDMRecordServiceConfig
from invenio_rdm_records.services.pids.manager import PIDManager
from invenio_rdm_records.services.results import RDMDraftItem, RDMRecordItem
from invenio_records_resources.services.errors import (
    PermissionDeniedError as PermissionDeniedError,
    RecordPermissionDeniedError as RecordPermissionDeniedError,
)
from invenio_records_resources.services.uow import RecordCommitOp as RecordCommitOp, unit_of_work as unit_of_work
from invenio_requests.services.results import EntityResolverExpandableField as EntityResolverExpandableField

from ...utils import ChainObject as ChainObject
from ..results import ParentCommunitiesExpandableField as ParentCommunitiesExpandableField

class PIDsService(RecordService):
    manager_cls: type[PIDManager]
    config: RDMRecordServiceConfig  # type: ignore

    def __init__(self, config: RDMRecordServiceConfig, manager_cls: type[PIDManager]) -> None: ...
    @property
    def expandable_fields(self) -> list[ParentCommunitiesExpandableField | EntityResolverExpandableField]: ...
    @property
    def _manager(self) -> PIDManager: ...
    @property
    def pid_manager(self) -> PIDManager: ...
    @property
    def parent_pid_manager(self) -> PIDManager: ...
    def resolve(self, identity: Identity, id_: str, scheme: str, expand: bool = False) -> RDMRecordItem: ...
    def create(
        self,
        identity: Identity,
        id_: str,
        scheme: str,
        provider: str | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
    ) -> RDMDraftItem: ...
    def update(
        self, identity: Identity, id_: str, scheme: str, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RDMRecordItem: ...
    def reserve(
        self, identity: Identity, id_: str, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RDMDraftItem: ...
    def register_or_update(
        self,
        identity: Identity,
        id_: str,
        scheme: str,
        parent: bool = False,
        uow: UnitOfWork | None = None,
        expand: bool = False,
    ) -> RDMRecordItem: ...
    def discard(
        self,
        identity: Identity,
        id_: str,
        scheme: str,
        provider: str | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
    ) -> RDMDraftItem: ...
    def invalidate(self, *args: Any, **kwargs: Any) -> Any: ...
