# Written by rpte-stubs. Put changes into stubs.toml, not here. 40591a2c8d515141
from typing import Any

from _typeshed import Incomplete
from invenio_communities.members.records.api import Member
from invenio_i18n import lazy_gettext as _
from invenio_users_resources.proxies import (
    current_groups_service as current_groups_service,
    current_users_service as current_users_service,
)
from marshmallow import Schema, validates_schema
from marshmallow.fields import Boolean, Integer, List, Method, Nested, String
from marshmallow_utils.context import context_schema as context_schema
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode, TZDateTime as TZDateTime

from .fields import RoleField as RoleField

class MemberEntitySchema(Schema):
    type: String
    id: String
    is_current_user: Boolean

class MembersSchema(Schema):
    members: List

class RequestSchema(Schema):
    id: String
    status: String
    is_open: Boolean
    expires_at: String
    type: Method

    def serialize_request_type(
        self, member_request: dict[str, bool | str], context: dict[str, Incomplete] | None = None
    ) -> str: ...

class AddBulkSchema(MembersSchema, Schema):
    role: RoleField
    visible: Boolean
    group_notification_enabled: Boolean

class InviteBulkSchema(AddBulkSchema):
    message: SanitizedUnicode

class UpdateBulkSchema(MembersSchema, Schema):
    role: RoleField
    visible: Boolean
    group_notification_enabled: Boolean

    @validates_schema
    def validate_schema(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class DeleteBulkSchema(MembersSchema): ...

class RequestMembershipSchema(Schema):
    message: SanitizedUnicode

class PublicDumpSchema(Schema):
    id: String
    member: Method

    def get_member(self, obj: Member) -> dict[str, str]: ...
    def get_user_member(self, user: dict[str, Any]) -> dict[str, str]: ...
    def get_group_member(self, group: dict[str, str]) -> dict[str, str]: ...

class MemberDumpSchema(PublicDumpSchema):
    role: String
    visible: Boolean
    group_notification_enabled: Boolean
    is_current_user: Method
    permissions: Method
    created: TZDateTime
    updated: TZDateTime
    revision_id: Integer

    def is_self(self, obj: Member) -> bool: ...
    def get_current_user(self, obj: Member) -> bool: ...
    def get_permissions(self, obj: Member) -> dict[str, bool]: ...

class InvitationDumpSchema(MemberDumpSchema):
    request: Nested
    permissions: Method

    def get_permissions(self, obj: Member) -> dict[str, bool]: ...

class MembershipRequestDumpSchema(MemberDumpSchema):
    request: Nested
    permissions: Method

    def get_permissions(self, obj: Member) -> dict[str, bool]: ...
