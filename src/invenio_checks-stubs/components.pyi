# Written by rpte-stubs. Put changes into stubs.toml, not here. eab6cce02302fd79
from collections.abc import Callable
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community as Community
from invenio_communities.members.records.api import Member
from invenio_db import db as db
from invenio_db.uow import ModelDeleteOp as ModelDeleteOp, UnitOfWork
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_drafts_resources.services.records.service import RecordService
from invenio_records_resources.services.errors import ValidationErrorGroup as ValidationErrorGroup
from invenio_records_resources.services.records.service import RecordService as _RecordService

from .api import ChecksAPI as ChecksAPI
from .models import CheckRun as CheckRun

type _JSON = dict[str, Any]

def toggle_on_feature_flag(config_key: str) -> Callable[[type[ServiceComponent]], type[ServiceComponent]]: ...

class ChecksComponent(ServiceComponent):
    service: RecordService  # type: ignore

    def read_draft(
        self, identity: Identity, draft: Draft | None = None, errors: list[dict[str, Any]] | None = None, **kwargs: Any
    ) -> None: ...
    def update_draft(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Draft | None = None,
        errors: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def new_version(
        self, identity: Identity, draft: Draft | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
    def edit(
        self, identity: Identity, draft: Draft | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
    def publish(
        self, identity: Identity, draft: Draft | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
    def delete_draft(
        self,
        identity: Identity,
        draft: Draft | None = None,
        record: Record | None = None,
        force: bool = False,
        **kwargs: Any,
    ) -> None: ...
    def submit_record(
        self, identity: Identity, data: _JSON | None = None, record: Draft | None = None, **kwargs: Any
    ) -> None: ...
    def _get_record_communities(self, record_or_draft: Draft) -> set[str]: ...

class CommunityChecksComponent(ServiceComponent):
    service: _RecordService

    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

class CommunityMemberChecksComponent(ServiceComponent):
    service: _RecordService

    def _rerun_membership_checks(
        self, member: Member | None, uow: UnitOfWork, deleted_member_id: int | None = None
    ) -> None: ...
    def accept_member_request(self, identity: Identity, record: Member | None = None, **kwargs: Any) -> None: ...
    def members_update(self, identity: Identity, record: Member | None = None, **kwargs: Any) -> None: ...
    def members_delete(self, identity: Identity, record: Member | None = None, **kwargs: Any) -> None: ...
