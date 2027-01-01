# Written by rpte-stubs. Put changes into stubs.toml, not here. 759b85ea4b4f63dc
from invenio_administration.generators import Administration as Administration
from invenio_records_permissions.generators import SystemProcess as SystemProcess
from invenio_records_permissions.policies import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.policies.base import _Generators

class CheckConfigPermissionPolicy(BasePermissionPolicy):
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators

class CheckRunPermissionPolicy(BasePermissionPolicy):
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators
    can_stop: _Generators
