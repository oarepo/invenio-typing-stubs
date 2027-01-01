# Written by rpte-stubs. Put changes into stubs.toml, not here. 1c63e8a39249b125
from collections.abc import Generator

from invenio_records_resources.references.entity_resolvers.base import EntityResolver
from invenio_requests.customizations.event_types import CommentEventType, LogEventType, ReviewersUpdatedType
from invenio_requests.customizations.request_types import RequestType
from invenio_users_resources.entity_resolvers import GroupResolver, UserResolver

class TypeRegistry:
    _registered_types: dict[str, EntityResolver | CommentEventType | LogEventType | ReviewersUpdatedType | RequestType]

    def __init__(
        self, types: list[CommentEventType | LogEventType | ReviewersUpdatedType | GroupResolver | UserResolver]
    ) -> None: ...
    def register_type(
        self,
        type_: EntityResolver | CommentEventType | LogEventType | ReviewersUpdatedType | RequestType,
        force: bool = False,
    ) -> None: ...
    def lookup(
        self, type_id: str, quiet: bool = False, default: str | None = None
    ) -> CommentEventType | LogEventType | RequestType: ...
    def __iter__(self) -> Generator[EntityResolver | RequestType, None, None]: ...
