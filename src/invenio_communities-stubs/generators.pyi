# Written by rpte-stubs. Put changes into stubs.toml, not here. ad30a96d09028b75
from collections import namedtuple
from collections.abc import Callable, Collection, Iterable
from functools import partial
from typing import Any
from uuid import UUID

from flask_principal import Identity, UserNeed as UserNeed
from invenio_access.permissions import (
    any_user as any_user,
    authenticated_user as authenticated_user,
    system_process as system_process,
)
from invenio_communities.communities.records.api import Community
from invenio_communities.communities.records.systemfields.access import (
    MembersVisibilityEnum,
    RecordSubmissionPolicyEnum,
    VisibilityEnum,
)
from invenio_communities.members.records.api import Member
from invenio_records.dictutils import dict_lookup as dict_lookup
from invenio_records_permissions.generators import (
    AnyUser,
    AuthenticatedUser,
    ConditionalGenerator as ConditionalGenerator,
    Disable,
    Generator as Generator,
)
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

from .communities.records.systemfields.deletion_status import CommunityDeletionStatusEnum as CommunityDeletionStatusEnum
from .proxies import current_roles as current_roles

type _Branch = Iterable[Generator]
type _Needs = Collection[Any]

_Need = namedtuple("Need", ["method", "value", "role"])

CommunityRoleNeed: partial[_Need]

class IfRestrictedBase(Generator):
    field_getter: Callable[
        [dict[str, Any] | Community], str | VisibilityEnum | MembersVisibilityEnum | RecordSubmissionPolicyEnum | None
    ]
    field_name: str
    then_value: str
    else_value: str
    then_: _Branch
    else_: _Branch

    def __init__(
        self,
        field_getter: Callable[
            [dict[str, Any] | Community],
            str | VisibilityEnum | MembersVisibilityEnum | RecordSubmissionPolicyEnum | None,
        ],
        field_name: str,
        then_value: str,
        else_value: str,
        then_: _Branch,
        else_: _Branch,
    ) -> None: ...
    def generators(
        self, record: dict[str, Any] | Community | None
    ) -> list[CommunityMembers | IfRestricted | AnyUser | AuthenticatedUser]: ...
    def needs(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...
    def excludes(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...
    def make_query(self, generators: _Branch, **kwargs: Any) -> Query | None: ...
    def query_filter(self, **kwargs: Any) -> Query | None: ...

class IfRestricted(IfRestrictedBase):
    def __init__(self, field: str, then_: _Branch, else_: _Branch) -> None: ...

class ReviewPolicy(Generator):
    closed_: list[Disable]
    open_: list[CommunityCurators]
    members_: list[CommunityMembers]

    def __init__(
        self, closed_: list[Disable], open_: list[CommunityCurators], members_: list[CommunityMembers]
    ) -> None: ...
    def _generators(self, record: Any, **kwargs: Any) -> _Branch: ...
    def needs(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...
    def excludes(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...

class IfRecordSubmissionPolicyClosed(IfRestrictedBase):
    def __init__(self, then_: _Branch, else_: _Branch) -> None: ...

class IfCommunityDeleted(Generator):
    then_: _Branch
    else_: _Branch

    def __init__(self, then_: _Branch, else_: _Branch) -> None: ...
    def generators(self, record: Community | None) -> _Branch: ...
    def needs(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...
    def excludes(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...
    def make_query(self, generators: _Branch, **kwargs: Any) -> Query | None: ...
    def query_filter(self, **kwargs: Any) -> Query | None: ...

class IfCommunityAllowsMembershipRequests(ConditionalGenerator):
    def _condition(self, record: Community | None = None, **kwargs: Any) -> bool: ...

class AuthenticatedUserButNotCommunityMember(Generator):
    def needs(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...
    def excludes(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...

class CommunityRoles(Generator):
    def roles(self, **kwargs: Any) -> Any: ...
    def communities(self, identity: Identity) -> list[str]: ...
    def needs(
        self,
        record: Any | None = None,
        community_id: str | UUID | None = None,
        namespace_id: str | None = None,
        **kwargs: Any,
    ) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class CommunityMembers(CommunityRoles):
    def roles(self, **kwargs: Any) -> list[str]: ...
    def communities(self, identity: Identity) -> list[str]: ...

class CommunityCurators(CommunityRoles):
    def roles(self, **kwargs: Any) -> list[str]: ...

class CommunityManagers(CommunityRoles):
    def roles(self, **kwargs: Any) -> list[str]: ...

class CommunityManagersForRole(CommunityRoles):
    def roles(self, role: str | None = None, member: Member | None = None, **kwargs: Any) -> list[str]: ...

class CommunityOwners(CommunityRoles):
    def roles(self, **kwargs: Any) -> list[str]: ...
    def communities(self, identity: Identity) -> list[str]: ...

class CommunitySelfMember(Generator):
    def needs(self, member: Member | None = None, **kwargs: Any) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class AllowedMemberTypes(Generator):
    allowed_member_types: tuple[str, ...]

    def __init__(self, *allowed_member_types: str) -> None: ...
    def needs(self, **kwargs: Any) -> _Needs: ...
    def excludes(self, member_types: set[str] | None = None, **kwargs: Any) -> _Needs: ...
