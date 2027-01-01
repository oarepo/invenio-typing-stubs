# Written by rpte-stubs. Put changes into stubs.toml, not here. b60dfb6728eb4737
from invenio_administration.generators import Administration as Administration
from invenio_records_permissions import RecordPermissionPolicy as RecordPermissionPolicy
from invenio_records_permissions.generators import (
    AnyUser as AnyUser,
    AuthenticatedUser as AuthenticatedUser,
    Disable as Disable,
    IfConfig as IfConfig,
    SameAs as SameAs,
    SystemProcess as SystemProcess,
    SystemProcessWithoutSuperUser as SystemProcessWithoutSuperUser,
)
from invenio_records_permissions.policies.base import _Generators

from .generators import (
    Commenter as Commenter,
    Creator as Creator,
    IfLocked as IfLocked,
    Receiver as Receiver,
    Reviewers as Reviewers,
    Status as Status,
    Topic as Topic,
)

class PermissionPolicy(RecordPermissionPolicy):
    can_create: _Generators
    can_search: _Generators
    can_search_user_requests: _Generators
    can_read: _Generators
    can_update: _Generators
    can_manage_access_options: _Generators
    can_action_delete: _Generators
    can_action_submit: _Generators
    can_action_cancel: _Generators
    can_action_expire: _Generators
    can_action_accept: _Generators
    can_action_decline: _Generators
    can_lock_request: _Generators
    can_update_comment: _Generators
    can_delete_comment: _Generators
    can_create_comment: _Generators
    can_reply_comment: _Generators
    can_unused: _Generators
    can_manage_files: _Generators
    can_read_files: _Generators
