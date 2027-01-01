# Written by rpte-stubs. Put changes into stubs.toml, not here. d1e0887526d14c12
from invenio_administration.generators import Administration as Administration
from invenio_records_permissions.generators import Disable as Disable, SystemProcess as SystemProcess
from invenio_records_permissions.policies import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.policies.base import _Generators

class AuditLogPermissionPolicy(BasePermissionPolicy):
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators
    can_create_or_update_many: _Generators
