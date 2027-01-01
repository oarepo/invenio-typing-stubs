# Written by rpte-stubs. Put changes into stubs.toml, not here. 20d0245202a279b6
from invenio_records_permissions import BasePermissionPolicy
from invenio_records_permissions.generators import Generator, SameAs

type _Permission = list[Generator] | SameAs

class PagesPermissionPolicy(BasePermissionPolicy):
    can_create: _Permission
    can_read: _Permission
    can_search: _Permission
    can_update: _Permission
    can_delete: _Permission
