# Written by rpte-stubs. Put changes into stubs.toml, not here. 450f507cb8b18f8c
from invenio_records_permissions.generators import Generator, SameAs
from invenio_records_permissions.policies import BasePermissionPolicy

type _Permission = list[Generator] | SameAs

class CheckConfigPermissionPolicy(BasePermissionPolicy):
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission

class CheckRunPermissionPolicy(BasePermissionPolicy):
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_stop: _Permission
