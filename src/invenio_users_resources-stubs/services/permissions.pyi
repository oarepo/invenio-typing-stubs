# Written by rpte-stubs. Put changes into stubs.toml, not here. f53d6213f527b05a
from invenio_access import superuser_access as superuser_access
from invenio_records_permissions import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.generators import (
    AdminAction as AdminAction,
    AuthenticatedUser as AuthenticatedUser,
    SystemProcess as SystemProcess,
)
from invenio_records_permissions.policies.base import _Generators
from invenio_users_resources.permissions import user_management_action as user_management_action

from .generators import (
    AdministrationGroupAction as AdministrationGroupAction,
    AdministrationUserAction as AdministrationUserAction,
    DenyAll as DenyAll,
    GroupsEnabled as GroupsEnabled,
    IfGroupNotManaged as IfGroupNotManaged,
    IfPublicEmail as IfPublicEmail,
    IfPublicUser as IfPublicUser,
    IfSuperAdmin as IfSuperAdmin,
    PreventSelf as PreventSelf,
    ProtectedGroupIdentifiers as ProtectedGroupIdentifiers,
    Self as Self,
)

UserManager: AdministrationUserAction
GroupManager: AdministrationGroupAction
SuperAdmin: AdminAction

class UsersPermissionPolicy(BasePermissionPolicy):
    can_create: _Generators
    can_read: _Generators
    can_search: _Generators
    can_update: _Generators
    can_delete: _Generators
    can_read_email: _Generators
    can_read_details: _Generators
    can_read_all: _Generators
    can_read_user_groups: _Generators
    can_manage: _Generators
    can_search_all: _Generators
    can_read_system_details: _Generators
    can_impersonate: _Generators
    can_manage_groups: _Generators

class GroupsPermissionPolicy(BasePermissionPolicy):
    _can_manage_existing: list[IfSuperAdmin | ProtectedGroupIdentifiers]
    _can_any: list[SystemProcess | GroupsEnabled]
    can_read: _Generators
    can_search: _Generators
    can_create: _Generators
    can_update: _Generators
    can_delete: _Generators

class DomainPermissionPolicy(BasePermissionPolicy):
    can_create: _Generators
    can_read: _Generators
    can_search: _Generators
    can_update: _Generators
    can_delete: _Generators
