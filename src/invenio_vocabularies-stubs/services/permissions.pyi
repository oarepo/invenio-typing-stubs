# Written by rpte-stubs. Put changes into stubs.toml, not here. b9be49fb8fc8755a
from invenio_records_permissions import RecordPermissionPolicy
from invenio_records_permissions.generators import Generator, SameAs

type _Permission = list[Generator] | SameAs

class PermissionPolicy(RecordPermissionPolicy):
    can_search: _Permission
    can_read: _Permission
    can_create: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_manage: _Permission
    can_list_vocabularies: _Permission
