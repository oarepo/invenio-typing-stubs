# Written by rpte-stubs. Put changes into stubs.toml, not here. 5a05caeb07bc851e
from invenio_records_permissions.generators import AnyUser as AnyUser
from invenio_records_permissions.policies.base import _Generators
from invenio_records_permissions.policies.records import RecordPermissionPolicy as RecordPermissionPolicyBase

class RecordPermissionPolicy(RecordPermissionPolicyBase):
    can_create: _Generators
    can_new_version: _Generators
    can_edit: _Generators
    can_publish: _Generators
    can_read_draft: _Generators
    can_update_draft: _Generators
    can_delete_draft: _Generators
    can_manage_files: _Generators
