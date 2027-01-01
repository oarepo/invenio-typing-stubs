# Written by rpte-stubs. Put changes into stubs.toml, not here. aa2464200a2e3119
from invenio_records_permissions.generators import Generator, SameAs
from invenio_records_permissions.policies import BasePermissionPolicy

type _Permission = list[Generator] | SameAs

class AuditLogPermissionPolicy(BasePermissionPolicy):
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_create_or_update_many: _Permission
