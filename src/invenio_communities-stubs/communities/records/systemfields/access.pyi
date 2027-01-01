# Written by rpte-stubs. Put changes into stubs.toml, not here. 9f4c25bf6b63ad1b
from enum import Enum, unique
from typing import Any, Self, overload

from _typeshed import Incomplete
from invenio_communities.communities.records.api import Community
from invenio_records.systemfields import SystemField as SystemField

class AccessEnumMixin:
    @classmethod
    def validate(cls, level: AccessEnumMixin | str) -> bool: ...
    def __str__(self) -> str: ...

@unique
class VisibilityEnum(AccessEnumMixin, Enum):
    PUBLIC = "public"
    RESTRICTED = "restricted"

@unique
class MembersVisibilityEnum(AccessEnumMixin, Enum):
    PUBLIC = "public"
    RESTRICTED = "restricted"

@unique
class MemberPolicyEnum(AccessEnumMixin, Enum):
    OPEN = "open"
    CLOSED = "closed"

@unique
class RecordSubmissionPolicyEnum(AccessEnumMixin, Enum):
    OPEN = "open"
    CLOSED = "closed"

@unique
class ReviewPolicyEnum(AccessEnumMixin, Enum):
    OPEN = "open"
    CLOSED = "closed"
    MEMBERS = "members"

class CommunityAccess:
    errors: list[Incomplete]
    _visibility: VisibilityEnum | str
    _members_visibility: MembersVisibilityEnum | str
    _member_policy: MemberPolicyEnum | str
    _record_submission_policy: RecordSubmissionPolicyEnum | str
    _review_policy: ReviewPolicyEnum | str

    def __init__(
        self,
        visibility: str | None = None,
        members_visibility: str | None = None,
        member_policy: str | None = None,
        record_submission_policy: str | None = None,
        review_policy: str | None = None,
    ) -> None: ...
    @classmethod
    def validate_visibility_level(cls, level: VisibilityEnum | str) -> bool: ...
    @classmethod
    def validate_members_visibility_level(cls, level: MembersVisibilityEnum | str) -> bool: ...
    @classmethod
    def validate_member_policy_level(cls, level: MemberPolicyEnum | str) -> bool: ...
    @classmethod
    def validate_record_submission_policy_level(cls, level: RecordSubmissionPolicyEnum | str) -> bool: ...
    @classmethod
    def validate_review_policy_level(cls, level: ReviewPolicyEnum | str) -> bool: ...
    @property
    def visibility(self) -> VisibilityEnum | str: ...
    @visibility.setter
    def visibility(self, value: VisibilityEnum | str) -> None: ...
    @property
    def members_visibility(self) -> MembersVisibilityEnum | str: ...
    @members_visibility.setter
    def members_visibility(self, value: MembersVisibilityEnum | str) -> None: ...
    @property
    def visibility_is_public(self) -> bool: ...
    @property
    def visibility_is_restricted(self) -> bool: ...
    @property
    def member_policy(self) -> MemberPolicyEnum | str: ...
    @member_policy.setter
    def member_policy(self, value: MemberPolicyEnum | str) -> None: ...
    @property
    def member_policy_is_open(self) -> bool: ...
    @property
    def record_submission_policy(self) -> RecordSubmissionPolicyEnum | str: ...
    @record_submission_policy.setter
    def record_submission_policy(self, value: RecordSubmissionPolicyEnum | str) -> None: ...
    @property
    def review_policy(self) -> ReviewPolicyEnum | str: ...
    @review_policy.setter
    def review_policy(self, value: ReviewPolicyEnum | str) -> None: ...
    def dump(self) -> dict[str, str]: ...
    def refresh_from_dict(self, access_dict: dict[str, str]) -> None: ...
    @classmethod
    def from_dict(cls, access_dict: dict[str, str]) -> CommunityAccess: ...
    def __repr__(self) -> str: ...

class CommunityAccessField(SystemField):
    access_obj_class: type[CommunityAccess]
    _access_obj_class: type[CommunityAccess]

    def __init__(self, key: str = "access", access_obj_class: type[CommunityAccess] | None = None) -> None: ...
    def _from_dict(self, instance: Community, data: dict[str, str]) -> None: ...
    def obj(self, instance: Community) -> CommunityAccess: ...
    def set_obj(self, record: Community, obj: dict[str, str] | CommunityAccess) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[Community] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: Community, owner: type[Community] | None = ...) -> CommunityAccess: ...
    def __set__(self, record: Community, obj: dict[str, str] | CommunityAccess) -> None: ...
    def pre_commit(self, record: Any) -> None: ...
