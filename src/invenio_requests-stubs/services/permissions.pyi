# Written by rpte-stubs. Put changes into stubs.toml, not here. d36762cd53696a5d
from invenio_records_permissions import RecordPermissionPolicy
from invenio_records_permissions.generators import Generator, SameAs

type _Permission = list[Generator] | SameAs

class PermissionPolicy(RecordPermissionPolicy):
    can_create: _Permission
    can_search: _Permission
    can_search_user_requests: _Permission
    can_read: _Permission
    can_update: _Permission
    can_manage_access_options: _Permission
    can_action_delete: _Permission
    can_action_submit: _Permission
    can_action_cancel: _Permission
    can_action_expire: _Permission
    can_action_accept: _Permission
    can_action_decline: _Permission
    can_lock_request: _Permission
    can_update_comment: _Permission
    can_delete_comment: _Permission
    can_create_comment: _Permission
    can_reply_comment: _Permission
    can_unused: _Permission
    can_manage_files: _Permission
    can_read_files: _Permission
