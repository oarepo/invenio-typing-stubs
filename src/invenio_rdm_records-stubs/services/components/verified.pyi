# Written by rpte-stubs. Put changes into stubs.toml, not here. 2818de320e98c20d
from collections.abc import Callable
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService
from invenio_records_resources.services.uow import TaskOp as TaskOp
from invenio_requests.tasks import request_moderation as request_moderation

class BaseHandler:
    def update_draft(
        self,
        identity: Identity,
        data: dict[str, Any] | None = None,
        record: RDMDraft | None = None,
        errors: list[dict[str, Any]] | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def delete_draft(
        self,
        identity: Identity,
        draft: RDMDraft | None = None,
        record: RDMRecord | None = None,
        force: bool = False,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def edit(
        self,
        identity: Identity,
        draft: RDMDraft | None = None,
        record: RDMRecord | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def new_version(
        self,
        identity: Identity,
        draft: RDMDraft | None = None,
        record: RDMRecord | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def publish(
        self,
        identity: Identity,
        draft: RDMDraft | None = None,
        record: RDMRecord | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def post_publish(
        self,
        identity: Identity,
        record: RDMRecord | None = None,
        is_published: bool = False,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...

class UserModerationHandler(BaseHandler):
    @property
    def enabled(self) -> bool: ...
    def run(self, identity: Identity, record: RDMRecord | None = None, uow: UnitOfWork | None = None) -> None: ...
    def publish(
        self,
        identity: Identity,
        draft: RDMDraft | None = None,
        record: RDMRecord | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...

class ContentModerationComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def handler_for(action) -> Callable[..., None]: ...

    update_draft: Callable[..., None]
    delete_draft: Callable[..., None]
    edit: Callable[..., None]
    publish: Callable[..., None]
    post_publish: Callable[..., None]
    new_version: Callable[..., None]
