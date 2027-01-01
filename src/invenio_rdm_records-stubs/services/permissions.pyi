# Written by rpte-stubs. Put changes into stubs.toml, not here. 19a477f48288f8c3
from collections.abc import Mapping

from invenio_administration.generators import Administration as Administration
from invenio_communities.generators import CommunityCurators as CommunityCurators
from invenio_records_permissions.generators import (
    AnyUser as AnyUser,
    AuthenticatedUser as AuthenticatedUser,
    Disable as Disable,
    IfConfig as IfConfig,
    SameAs as SameAs,
    SystemProcess as SystemProcess,
)
from invenio_records_permissions.policies.base import _Generators
from invenio_records_permissions.policies.records import RecordPermissionPolicy as RecordPermissionPolicy
from invenio_records_resources.services.files.generators import IfTransferType as IfTransferType
from invenio_records_resources.services.files.transfer import (
    LOCAL_TRANSFER_TYPE as LOCAL_TRANSFER_TYPE,
    MULTIPART_TRANSFER_TYPE as MULTIPART_TRANSFER_TYPE,
)
from invenio_requests.services.generators import IfLocked as IfLocked, Receiver as Receiver, Status as Status
from invenio_requests.services.permissions import PermissionPolicy as RequestPermissionPolicy
from invenio_users_resources.services.permissions import UserManager as UserManager

from ..requests.access import GuestAccessRequest as GuestAccessRequest
from .generators import (
    AccessGrant as AccessGrant,
    CommunityInclusionReviewers as CommunityInclusionReviewers,
    GuestAccessRequestToken as GuestAccessRequestToken,
    IfAtLeastOneCommunity as IfAtLeastOneCommunity,
    IfCreate as IfCreate,
    IfDeleted as IfDeleted,
    IfExternalDOIRecord as IfExternalDOIRecord,
    IfNewRecord as IfNewRecord,
    IfOneCommunity as IfOneCommunity,
    IfRecordDeleted as IfRecordDeleted,
    IfRequestType as IfRequestType,
    IfRestricted as IfRestricted,
    RecordCommunitiesAction as RecordCommunitiesAction,
    RecordOwners as RecordOwners,
    RequestReviewers as RequestReviewers,
    ResourceAccessToken as ResourceAccessToken,
    SecretLinks as SecretLinks,
    SubmissionReviewer as SubmissionReviewer,
)

class RDMRecordPermissionPolicy(RecordPermissionPolicy):
    NEED_LABEL_TO_ACTION: Mapping[str, str]
    can_manage_internal: _Generators
    can_manage: _Generators
    can_curate: _Generators
    can_review: _Generators
    can_preview: _Generators
    can_view: _Generators
    can_authenticated: _Generators
    can_all: _Generators
    can_query_stats: _Generators
    can_search: _Generators
    can_read: _Generators
    can_read_deleted: _Generators
    can_read_deleted_files: _Generators
    can_media_read_deleted_files: _Generators
    can_read_files: _Generators
    can_extract_file_metadata: _Generators
    can_get_content_files: _Generators
    can_create: _Generators
    can_search_revisions: _Generators
    can_search_drafts: _Generators
    can_read_draft: _Generators
    can_draft_read_files: _Generators
    can_update_draft: _Generators
    can_draft_create_files: _Generators
    can_draft_set_content_files: _Generators
    can_draft_get_content_files: _Generators
    can_draft_commit_files: _Generators
    can_draft_update_files: _Generators
    can_draft_delete_files: _Generators
    can_draft_extract_file_metadata: _Generators
    can_draft_get_file_transfer_metadata: _Generators
    can_draft_update_file_transfer_metadata: _Generators
    can_manage_files: _Generators
    can_manage_record_access: _Generators
    can_pid_create: _Generators
    can_pid_register: _Generators
    can_pid_update: _Generators
    can_pid_discard: _Generators
    can_pid_delete: _Generators
    can_pid_manage: _Generators
    can_edit: _Generators
    can_delete_draft: _Generators
    can_new_version: _Generators
    can_publish: _Generators
    can_lift_embargo: _Generators
    can_add_community: _Generators
    can_remove_community_from_record_: _Generators
    can_remove_community_from_record: _Generators
    can_remove_record: _Generators
    can_bulk_add: _Generators
    can_draft_media_create_files: _Generators
    can_draft_media_read_files: _Generators
    can_draft_media_set_content_files: _Generators
    can_draft_media_get_content_files: _Generators
    can_draft_media_commit_files: _Generators
    can_draft_media_update_files: _Generators
    can_draft_media_delete_files: _Generators
    can_draft_media_extract_file_metadata: _Generators
    can_media_read_files: _Generators
    can_media_extract_file_metadata: _Generators
    can_media_get_content_files: _Generators
    can_media_create_files: _Generators
    can_media_set_content_files: _Generators
    can_media_commit_files: _Generators
    can_media_update_files: _Generators
    can_media_delete_files: _Generators
    can_delete: _Generators
    can_delete_files: _Generators
    can_purge: _Generators
    can_manage_quota: _Generators
    can_update: _Generators
    can_create_files: _Generators
    can_set_content_files: _Generators
    can_commit_files: _Generators
    can_update_files: _Generators
    can_get_file_transfer_metadata: _Generators
    can_update_file_transfer_metadata: _Generators
    can_moderate: _Generators

guest_token: IfRequestType
guest_token_locked: IfRequestType

class RDMRequestsPermissionPolicy(RequestPermissionPolicy):
    can_read: _Generators
    can_update: _Generators
    can_action_submit: _Generators
    can_action_cancel: _Generators
    can_create_comment: _Generators
    can_reply_comment: _Generators
    can_update_comment: _Generators
    can_delete_comment: _Generators
    can_manage_access_options: _Generators
