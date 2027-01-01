# Written by rpte-stubs. Put changes into stubs.toml, not here. 0f8fdd8779a04b0e
from invenio_administration.generators import Administration as Administration
from invenio_records_permissions import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.generators import SystemProcess as SystemProcess
from invenio_records_permissions.policies.base import _Generators

class OAIPMHServerPermissionPolicy(BasePermissionPolicy):
    can_read: _Generators
    can_create: _Generators
    can_delete: _Generators
    can_update: _Generators
    can_read_format: _Generators
