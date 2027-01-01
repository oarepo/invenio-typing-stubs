# Written by rpte-stubs. Put changes into stubs.toml, not here. c04297cc21d8df22
from invenio_records_permissions import BasePermissionPolicy
from invenio_records_permissions.generators import Generator, SameAs

type _Permission = list[Generator] | SameAs

class BannersPermissionPolicy(BasePermissionPolicy):
    can_create: _Permission
    can_read: _Permission
    can_search: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_disable: _Permission
