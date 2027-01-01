# Written by rpte-stubs. Put changes into stubs.toml, not here. 1af55b85a15a5351
from invenio_records_permissions.generators import Generator, SameAs
from invenio_vocabularies.services.permissions import PermissionPolicy

type _Permission = list[Generator] | SameAs

class NamesPermissionPolicy(PermissionPolicy):
    can_search: _Permission
    can_read: _Permission
