# Written by rpte-stubs. Put changes into stubs.toml, not here. 16b8196bdd2237db
from typing import Any, Self
from uuid import UUID

from flask_principal import Identity
from invenio_accounts.models import Role as Role, User as User
from invenio_db import db as db
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records.dumpers.relations import RelationDumperExt as RelationDumperExt
from invenio_records.systemfields import (
    ModelField as ModelField,
    ModelRelation as ModelRelation,
    RelationsField as RelationsField,
)
from invenio_records_resources.records.api import Record as Record
from invenio_records_resources.records.systemfields import IndexField as IndexField
from invenio_requests.records.api import Request as Request
from invenio_users_resources.records.api import GroupAggregate as GroupAggregate, UserAggregate as UserAggregate

from ..errors import InvalidMemberError as InvalidMemberError
from .dumpers import RequestTypeDumperExt as RequestTypeDumperExt
from .models import ArchivedMemberRequestModel as ArchivedMemberRequestModel, MemberModel as MemberModel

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
