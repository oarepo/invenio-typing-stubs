# Written by rpte-stubs. Put changes into stubs.toml, not here. 54ebb01e0afbb565
from typing import Any, Self
from uuid import UUID

from flask_principal import Identity
from invenio_records.dumpers import SearchDumper
from invenio_records.systemfields import ModelField, RelationsField
from invenio_records_resources.records.api import Record
from invenio_records_resources.records.systemfields import IndexField

from .models import ArchivedMemberRequestModel, MemberModel

relations_dumper: SearchDumper

class MemberMixin:
    community_id: ModelField
    user_id: ModelField
    group_id: ModelField
    request_id: ModelField
    role: ModelField
    visible: ModelField
    active: ModelField
    group_notification_enabled: ModelField
    relations: RelationsField
    index: IndexField

    @classmethod
    def get_memberships_from_group_ids(cls, identity: Identity, group_ids: list[str]) -> list[tuple[str, str]]: ...
    @classmethod
    def get_memberships(cls, identity: Identity) -> list[tuple[str, str]]: ...
    @classmethod
    def get_member_by_request(cls, request_id: UUID) -> Self: ...
    @classmethod
    def get_members(cls, community_id: UUID, members: list[dict[str, str]] | None = None) -> list[Member]: ...
    @classmethod
    def has_members(cls, community_id: UUID, role: str | None = None) -> int: ...
    @classmethod
    def get_pending_request_id(cls, user_id: int | None, community_id: str) -> UUID | None: ...

class Member(Record, MemberMixin):
    model_cls: type[MemberModel]
    dumper: SearchDumper
    metadata: dict[str, Any] | None
    index: IndexField

class ArchivedMemberRequest(Record, MemberMixin):
    model_cls: type[ArchivedMemberRequestModel]
    dumper: SearchDumper
    metadata: None
    index: IndexField

    @classmethod
    def create_from_member(cls, member: Member) -> ArchivedMemberRequest: ...

ArchivedInvitation = ArchivedMemberRequest
