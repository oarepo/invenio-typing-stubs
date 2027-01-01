# Written by rpte-stubs. Put changes into stubs.toml, not here. 1f7fd35d9b81fd09
from collections.abc import Callable
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_requests.services.schemas import RequestEventSchema
from marshmallow import Schema
from marshmallow.fields import Field, List, String
from marshmallow_utils import fields as utils_fields

from ..proxies import current_requests as current_requests

def is_uuid(value: str) -> None: ...

class RequestsCommentsSanitizedHTML(utils_fields.SanitizedHTML):
    tags: list[str] | None
    attrs: dict[str, list[str]] | None

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...

class EventType:
    type_id: str
    payload_schema: dict[str, Field] | Callable[[], dict[str, Field]] | None
    payload_required: bool
    allow_children: bool
    payload: dict[str, str]

    def __init__(self, payload: dict[str, str] | None = None) -> None: ...
    def __eq__(self, other: object) -> bool: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @classmethod
    def _create_marshmallow_schema(cls) -> type[RequestEventSchema]: ...
    @classmethod
    def marshmallow_schema(cls) -> type[RequestEventSchema]: ...

class LogEventType(EventType):
    type_id: str

    def payload_schema() -> dict[str, String]: ...

class ReviewersUpdatedType(EventType):
    type_id: str

    def payload_schema() -> dict[str, List | String]: ...

class FileDetailsSchema(Schema):
    file_id: String

class CommentEventType(EventType):
    type_id: str
    allow_children: bool

    def payload_schema() -> dict[str, List | String]: ...

    payload_required: bool
