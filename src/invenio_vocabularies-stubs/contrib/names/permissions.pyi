# Written by rpte-stubs. Put changes into stubs.toml, not here. c50dc02a93d8a700
from invenio_records_permissions.generators import (
    AuthenticatedUser as AuthenticatedUser,
    SystemProcess as SystemProcess,
)
from invenio_records_permissions.policies.base import _Generators
from invenio_vocabularies.services.generators import IfTags as IfTags
from invenio_vocabularies.services.permissions import PermissionPolicy as PermissionPolicy

class NamesPermissionPolicy(PermissionPolicy):
    can_search: _Generators
    can_read: _Generators
