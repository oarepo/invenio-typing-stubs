# Written by rpte-stubs. Put changes into stubs.toml, not here. 8c78f88f6d3eff92
from invenio_administration.generators import Administration as Administration
from invenio_records_permissions import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.generators import AnyUser as AnyUser, SystemProcess as SystemProcess
from invenio_records_permissions.policies.base import _Generators

class PagesPermissionPolicy(BasePermissionPolicy):
    can_create: _Generators
    can_read: _Generators
    can_search: _Generators
    can_update: _Generators
    can_delete: _Generators
