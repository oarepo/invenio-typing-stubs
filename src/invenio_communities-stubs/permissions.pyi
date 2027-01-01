# Written by rpte-stubs. Put changes into stubs.toml, not here. 4a13e46dd21c4886
from types import SimpleNamespace
from typing import Any

from invenio_administration.generators import Administration
from invenio_communities.communities.records.api import Community
from invenio_records_permissions.generators import Generator, SameAs, SystemProcess
from invenio_records_permissions.policies import BasePermissionPolicy
from invenio_records_resources.services.base.links import _LinkKeys

type _LinkContext = _LinkKeys | dict[str, Any]
type _Permission = list[Generator] | SameAs

class CommunityPermissionPolicy(BasePermissionPolicy):
    can_create: _Permission
    can_read: _Permission
    can_read_deleted: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_purge: _Permission
    can_manage_collections: _Permission
    can_rename: _Permission
    can_manage_access: _Permission
    can_create_restricted: _Permission
    can_search: _Permission
    can_search_user_communities: _Permission
    can_search_requests: _Permission
    can_submit_record: _Permission
    can_include_directly: _Permission
    can_members_add: _Permission
    can_members_manage: _Permission
    can_members_update: _Permission
    can_members_bulk_update: _Permission
    can_members_delete: _Permission
    can_members_bulk_delete: _Permission
    can_members_search: _Permission
    can_members_search_public: _Permission
    can_members_invite: _Permission
    can_invite_owners: _Permission
    can_search_invites: _Permission
    can_request_membership: _Permission
    can_search_membership_requests: _Permission
    can_featured_search: _Permission
    featured_managers: list[Administration | SystemProcess]
    can_featured_list: _Permission
    can_featured_create: _Permission
    can_featured_update: _Permission
    can_featured_delete: _Permission
    can_moderate: _Permission
    can_set_theme: _Permission
    can_delete_theme: _Permission
    can_manage_children: _Permission
    can_manage_parent: _Permission

def can_perform_action(community: Community | SimpleNamespace, context: _LinkContext) -> bool: ...
