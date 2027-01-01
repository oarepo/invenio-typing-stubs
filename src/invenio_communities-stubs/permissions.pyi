# Written by rpte-stubs. Put changes into stubs.toml, not here. 3fe5ef790b98a080
from types import SimpleNamespace
from typing import Any

from invenio_administration.generators import Administration as Administration
from invenio_communities.communities.records.api import Community
from invenio_records_permissions.generators import (
    AnyUser as AnyUser,
    AuthenticatedUser as AuthenticatedUser,
    Disable as Disable,
    IfConfig as IfConfig,
    SameAs as SameAs,
    SystemProcess as SystemProcess,
)
from invenio_records_permissions.policies import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.policies.base import _Generators
from invenio_records_resources.services.base.links import _LinkKeys
from invenio_users_resources.services.generators import GroupsEnabled as GroupsEnabled
from invenio_users_resources.services.permissions import UserManager as UserManager

from .generators import (
    AllowedMemberTypes as AllowedMemberTypes,
    AuthenticatedUserButNotCommunityMember as AuthenticatedUserButNotCommunityMember,
    CommunityCurators as CommunityCurators,
    CommunityManagers as CommunityManagers,
    CommunityManagersForRole as CommunityManagersForRole,
    CommunityMembers as CommunityMembers,
    CommunityOwners as CommunityOwners,
    CommunitySelfMember as CommunitySelfMember,
    IfCommunityAllowsMembershipRequests as IfCommunityAllowsMembershipRequests,
    IfCommunityDeleted as IfCommunityDeleted,
    IfRecordSubmissionPolicyClosed as IfRecordSubmissionPolicyClosed,
    IfRestricted as IfRestricted,
    ReviewPolicy as ReviewPolicy,
)

type _LinkContext = _LinkKeys | dict[str, Any]

class CommunityPermissionPolicy(BasePermissionPolicy):
    can_create: _Generators
    can_read: _Generators
    can_read_deleted: _Generators
    can_update: _Generators
    can_delete: _Generators
    can_purge: _Generators
    can_manage_collections: _Generators
    can_rename: _Generators
    can_manage_access: _Generators
    can_create_restricted: _Generators
    can_search: _Generators
    can_search_user_communities: _Generators
    can_search_requests: _Generators
    can_submit_record: _Generators
    can_include_directly: _Generators
    can_members_add: _Generators
    can_members_manage: _Generators
    can_members_update: _Generators
    can_members_bulk_update: _Generators
    can_members_delete: _Generators
    can_members_bulk_delete: _Generators
    can_members_search: _Generators
    can_members_search_public: _Generators
    can_members_invite: _Generators
    can_invite_owners: _Generators
    can_search_invites: _Generators
    can_request_membership: _Generators
    can_search_membership_requests: _Generators
    can_featured_search: _Generators
    featured_managers: list[Administration | SystemProcess]
    can_featured_list: _Generators
    can_featured_create: _Generators
    can_featured_update: _Generators
    can_featured_delete: _Generators
    can_moderate: _Generators
    can_set_theme: _Generators
    can_delete_theme: _Generators
    can_manage_children: _Generators
    can_manage_parent: _Generators

def can_perform_action(community: Community | SimpleNamespace, context: _LinkContext) -> bool: ...
