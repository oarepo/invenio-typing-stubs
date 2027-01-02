# Written by rpte-stubs. Put changes into stubs.toml, not here. 33d267d3c20ed4bd
from typing import Any

from invenio_records_resources.services.records.schema import BaseRecordSchema as BaseRecordSchema
from invenio_requests.proxies import current_requests as current_requests
from invenio_requests.records.api import RequestEvent
from marshmallow import Schema, fields
from marshmallow.fields import UUID, Boolean, Dict, Integer, List, Method, Nested, String
from marshmallow_utils import fields as utils_fields
from marshmallow_utils.context import context_schema as context_schema
from marshmallow_utils.fields import Links as Links
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode
from marshmallow_utils.fields.tzdatetime import TZDateTime

from ..customizations.event_types import CommentEventType as CommentEventType, EventType as EventType

class EventTypeMarshmallowField(fields.Str):
    def _serialize(self, value: Any, attr: str | None, data: RequestEvent, **kwargs: Any) -> str: ...

class RequestEventSchema(BaseRecordSchema):
    type: EventTypeMarshmallowField
    created_by: Dict
    permissions: Method
    parent_id: String
    children: List

    def get_permissions(self, obj: RequestEvent) -> dict[str, bool]: ...

class RequestFileSchema(Schema):
    id: UUID
    key: String
    checksum: String
    mimetype: String
    size: Integer
    metadata: Dict
    links: Links

class RequestSchema(BaseRecordSchema):
    type: String
    title: SanitizedUnicode
    description: SanitizedUnicode
    number: String
    status: String
    is_closed: Boolean
    is_open: Boolean
    expires_at: TZDateTime
    is_expired: Boolean
    last_reply: Nested
    last_activity_at: TZDateTime

    class Meta:
        unknown: str

class GenericRequestSchema(RequestSchema):
    created_by: Dict
    receiver: Dict
    topic: Dict
