# Written by rpte-stubs. Put changes into stubs.toml, not here. 1e5eb98d0d755e86
from typing import Self
from uuid import UUID

from flask_sqlalchemy.query import Query
from invenio_accounts.models import Role as Role, User as User
from invenio_db import db as db
from invenio_records.models import RecordMetadataBase as RecordMetadataBase
from invenio_requests.records.models import RequestMetadata as RequestMetadata
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.schema import CheckConstraint as _CheckConstraint, Column, Index as _Index

from ...communities.records.models import CommunityMetadata as CommunityMetadata

class BaseMemberModel(RecordMetadataBase):
    id: InstrumentedAttribute[UUID]

    @declared_attr
    def community_id(cls) -> Column: ...

    role: InstrumentedAttribute[str]
    visible: InstrumentedAttribute[bool]

    @declared_attr
    def user_id(cls) -> Column: ...
    @declared_attr
    def group_id(cls) -> Column: ...
    @declared_attr
    def request_id(cls) -> Column: ...

    active: InstrumentedAttribute[bool]
    group_notification_enabled: InstrumentedAttribute[bool | None]

    @classmethod
    def query_memberships(
        cls, user_id: int | None = None, group_ids: list[str] | None = None, active: bool = True
    ) -> Query | list[tuple[UUID, str]]: ...
    @classmethod
    def count_members(cls, community_id: UUID, role: str | None = None, active: bool = True) -> int: ...

class MemberModel(db.Model, BaseMemberModel):
    __tablename__: str
    __table_args__: tuple[_Index, _Index, _CheckConstraint]

class ArchivedMemberRequestModel(db.Model, BaseMemberModel):
    __tablename__: str

    @classmethod
    def from_member_model(cls, member_model: MemberModel) -> Self: ...

ArchivedInvitationModel = ArchivedMemberRequestModel
