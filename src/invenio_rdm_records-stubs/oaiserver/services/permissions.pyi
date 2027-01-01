# Written by rpte-stubs. Put changes into stubs.toml, not here. 124437a807f0ad07
from invenio_records_permissions import BasePermissionPolicy
from invenio_records_permissions.generators import Generator, SameAs

type _Permission = list[Generator] | SameAs

class OAIPMHServerPermissionPolicy(BasePermissionPolicy):
    can_read: _Permission
    can_create: _Permission
    can_delete: _Permission
    can_update: _Permission
    can_read_format: _Permission
