# Written by rpte-stubs. Put changes into stubs.toml, not here. 4f929937fac5181e
from invenio_records_permissions import RecordPermissionPolicy as RecordPermissionPolicy
from invenio_records_permissions.generators import AnyUser as AnyUser, SystemProcess as SystemProcess
from invenio_records_permissions.policies.base import _Generators
from invenio_vocabularies.services.generators import IfTags as IfTags

class PermissionPolicy(RecordPermissionPolicy):
    can_search: _Generators
    can_read: _Generators
    can_create: _Generators
    can_update: _Generators
    can_delete: _Generators
    can_manage: _Generators
    can_list_vocabularies: _Generators
