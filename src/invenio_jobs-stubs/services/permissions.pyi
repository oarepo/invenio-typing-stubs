# Written by rpte-stubs. Put changes into stubs.toml, not here. 9b7ed79e2b81621b
from invenio_administration.generators import Administration as Administration
from invenio_records_permissions.generators import Disable as Disable, SystemProcess as SystemProcess
from invenio_records_permissions.policies import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.policies.base import _Generators

class TasksPermissionPolicy(BasePermissionPolicy):
    can_search: _Generators
    can_read: _Generators

class JobPermissionPolicy(BasePermissionPolicy):
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators

class RunPermissionPolicy(BasePermissionPolicy):
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators
    can_stop: _Generators

class JobLogsPermissionPolicy(BasePermissionPolicy):
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators
