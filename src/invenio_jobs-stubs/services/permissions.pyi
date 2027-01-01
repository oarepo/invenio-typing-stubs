# Written by rpte-stubs. Put changes into stubs.toml, not here. fc46494b98119287
from invenio_records_permissions.generators import Generator, SameAs
from invenio_records_permissions.policies import BasePermissionPolicy

type _Permission = list[Generator] | SameAs

class TasksPermissionPolicy(BasePermissionPolicy):
    can_search: _Permission
    can_read: _Permission

class JobPermissionPolicy(BasePermissionPolicy):
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission

class RunPermissionPolicy(BasePermissionPolicy):
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_stop: _Permission

class JobLogsPermissionPolicy(BasePermissionPolicy):
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission
