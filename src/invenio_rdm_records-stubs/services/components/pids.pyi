# Written by rpte-stubs. Put changes into stubs.toml, not here. da8ff8feed1a585e
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_drafts_resources.services.records.uow import ParentRecordCommitOp as ParentRecordCommitOp
from invenio_i18n import lazy_gettext as _
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService
from invenio_records_resources.services.uow import TaskOp as TaskOp

from ..errors import ValidationErrorWithMessageAsList as ValidationErrorWithMessageAsList
from ..pids.tasks import register_or_update_pid as register_or_update_pid

type _JSON = dict[str, Any]

OPTIONAL_DOI_TRANSITIONS: dict[str, dict[str, Any]]

def validate_optional_doi(
    draft: RDMDraft,
    previous_published_record: RDMRecord | None,
    errors: list[dict[str, Any]] | None = None,
    transitions_config: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]: ...

class PIDsComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def _validate_optional_doi(self, *args: Any, **kwargs: Any) -> dict[str, Any]: ...
    def _find_changed_pids_to_discard_from_source(
        self, source_pids: dict[str, dict[str, str]], dest_pids: dict[str, dict[str, str]]
    ) -> dict[str, dict[str, str]]: ...
    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: RDMDraft | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
    def update_draft(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: RDMDraft | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
    def delete_draft(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None, force: bool = False
    ) -> None: ...
    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
    def new_version(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None
    ) -> None: ...
    def edit(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
    def delete_record(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: RDMRecord | None = None,
        uow: UnitOfWork | None = None,
    ) -> None: ...
    def restore_record(
        self, identity: Identity, record: RDMRecord | None = None, uow: UnitOfWork | None = None
    ) -> None: ...

class ParentPIDsComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: RDMDraft | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
    def delete_record(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: RDMRecord | None = None,
        uow: UnitOfWork | None = None,
    ) -> None: ...
    def restore_record(
        self, identity: Identity, record: RDMRecord | None = None, uow: UnitOfWork | None = None
    ) -> None: ...
