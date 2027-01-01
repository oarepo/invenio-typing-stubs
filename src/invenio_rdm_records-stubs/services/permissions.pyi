# Written by rpte-stubs. Put changes into stubs.toml, not here. 38ff335be3df94a5
from collections.abc import Mapping

from invenio_records_permissions.generators import Generator, SameAs
from invenio_records_permissions.policies.records import RecordPermissionPolicy
from invenio_requests.services.permissions import PermissionPolicy as RequestPermissionPolicy

from .generators import IfRequestType

type _Permission = list[Generator] | SameAs

class RDMRecordPermissionPolicy(RecordPermissionPolicy):
    NEED_LABEL_TO_ACTION: Mapping[str, str]
    can_manage_internal: _Permission
    can_manage: _Permission
    can_curate: _Permission
    can_review: _Permission
    can_preview: _Permission
    can_view: _Permission
    can_authenticated: _Permission
    can_all: _Permission
    can_query_stats: _Permission
    can_search: _Permission
    can_read: _Permission
    can_read_deleted: _Permission
    can_read_deleted_files: _Permission
    can_media_read_deleted_files: _Permission
    can_read_files: _Permission
    can_extract_file_metadata: _Permission
    can_get_content_files: _Permission
    can_create: _Permission
    can_search_revisions: _Permission
    can_search_drafts: _Permission
    can_read_draft: _Permission
    can_draft_read_files: _Permission
    can_update_draft: _Permission
    can_draft_create_files: _Permission
    can_draft_set_content_files: _Permission
    can_draft_get_content_files: _Permission
    can_draft_commit_files: _Permission
    can_draft_update_files: _Permission
    can_draft_delete_files: _Permission
    can_draft_extract_file_metadata: _Permission
    can_draft_get_file_transfer_metadata: _Permission
    can_draft_update_file_transfer_metadata: _Permission
    can_manage_files: _Permission
    can_manage_record_access: _Permission
    can_pid_create: _Permission
    can_pid_register: _Permission
    can_pid_update: _Permission
    can_pid_discard: _Permission
    can_pid_delete: _Permission
    can_pid_manage: _Permission
    can_edit: _Permission
    can_delete_draft: _Permission
    can_new_version: _Permission
    can_publish: _Permission
    can_lift_embargo: _Permission
    can_add_community: _Permission
    can_remove_community_from_record_: _Permission
    can_remove_community_from_record: _Permission
    can_remove_record: _Permission
    can_bulk_add: _Permission
    can_draft_media_create_files: _Permission
    can_draft_media_read_files: _Permission
    can_draft_media_set_content_files: _Permission
    can_draft_media_get_content_files: _Permission
    can_draft_media_commit_files: _Permission
    can_draft_media_update_files: _Permission
    can_draft_media_delete_files: _Permission
    can_draft_media_extract_file_metadata: _Permission
    can_media_read_files: _Permission
    can_media_extract_file_metadata: _Permission
    can_media_get_content_files: _Permission
    can_media_create_files: _Permission
    can_media_set_content_files: _Permission
    can_media_commit_files: _Permission
    can_media_update_files: _Permission
    can_media_delete_files: _Permission
    can_delete: _Permission
    can_delete_files: _Permission
    can_purge: _Permission
    can_manage_quota: _Permission
    can_update: _Permission
    can_create_files: _Permission
    can_set_content_files: _Permission
    can_commit_files: _Permission
    can_update_files: _Permission
    can_get_file_transfer_metadata: _Permission
    can_update_file_transfer_metadata: _Permission
    can_moderate: _Permission

guest_token: IfRequestType
guest_token_locked: IfRequestType

class RDMRequestsPermissionPolicy(RequestPermissionPolicy):
    can_read: _Permission
    can_update: _Permission
    can_action_submit: _Permission
    can_action_cancel: _Permission
    can_create_comment: _Permission
    can_reply_comment: _Permission
    can_update_comment: _Permission
    can_delete_comment: _Permission
    can_manage_access_options: _Permission
