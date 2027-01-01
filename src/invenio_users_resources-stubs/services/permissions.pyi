# Written by rpte-stubs. Put changes into stubs.toml, not here. e74378456f759675
from invenio_records_permissions import BasePermissionPolicy
from invenio_records_permissions.generators import AdminAction, Generator, SameAs, SystemProcess

from .generators import (
    AdministrationGroupAction,
    AdministrationUserAction,
    GroupsEnabled,
    IfSuperAdmin,
    ProtectedGroupIdentifiers,
)

type _Permission = list[Generator] | SameAs

UserManager: AdministrationUserAction
GroupManager: AdministrationGroupAction
SuperAdmin: AdminAction

class UsersPermissionPolicy(BasePermissionPolicy):
    can_create: _Permission
    can_read: _Permission
    can_search: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_read_email: _Permission
    can_read_details: _Permission
    can_read_all: _Permission
    can_read_user_groups: _Permission
    can_manage: _Permission
    can_search_all: _Permission
    can_read_system_details: _Permission
    can_impersonate: _Permission
    can_manage_groups: _Permission

class GroupsPermissionPolicy(BasePermissionPolicy):
    _can_manage_existing: list[IfSuperAdmin | ProtectedGroupIdentifiers]
    _can_any: list[SystemProcess | GroupsEnabled]
    can_read: _Permission
    can_search: _Permission
    can_create: _Permission
    can_update: _Permission
    can_delete: _Permission

class DomainPermissionPolicy(BasePermissionPolicy):
    can_create: _Permission
    can_read: _Permission
    can_search: _Permission
    can_update: _Permission
    can_delete: _Permission
