# Written by rpte-stubs. Put changes into stubs.toml, not here. 65efb317406d419e
from invenio_records_permissions.generators import Generator, SameAs
from invenio_records_permissions.policies.records import RecordPermissionPolicy as RecordPermissionPolicyBase

type _Permission = list[Generator] | SameAs

class RecordPermissionPolicy(RecordPermissionPolicyBase):
    can_create: _Permission
    can_new_version: _Permission
    can_edit: _Permission
    can_publish: _Permission
    can_read_draft: _Permission
    can_update_draft: _Permission
    can_delete_draft: _Permission
    can_manage_files: _Permission
