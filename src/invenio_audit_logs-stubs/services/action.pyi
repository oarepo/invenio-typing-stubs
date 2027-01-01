# Written by rpte-stubs. Put changes into stubs.toml, not here. a37dbd1f05f91af1
from collections.abc import Mapping
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from marshmallow.fields import Field

from .schema import AuditLogSchema as AuditLogSchema, MetadataSchema as MetadataSchema

class AuditLogAction:
    context: list[Any]
    id: str | None
    resource_type: str | None
    metadata_schema: Mapping[str, Field] | None
    metadata_required: bool
    message_template: LazyString | str | None

    @classmethod
    def build(cls, identity: Identity, resource_id: str, **kwargs: Any) -> dict[str, Any] | None: ...
    def resolve_context(self, data: dict[str, Any], **kwargs: Any) -> None: ...
    @classmethod
    def marshmallow_schema(cls) -> type[AuditLogSchema]: ...
    def render_message(self, data: dict[str, Any]) -> str: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
