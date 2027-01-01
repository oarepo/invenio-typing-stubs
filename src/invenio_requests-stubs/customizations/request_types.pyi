# Written by rpte-stubs. Put changes into stubs.toml, not here. 5c34d4cb10f4b8de
from collections.abc import Mapping, Sequence
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Need
from invenio_notifications.services.builders import NotificationBuilder
from invenio_records_resources.references.entity_resolvers.base import EntityProxy, _NeedsKeys
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.references import (
    EntityReferenceBaseSchema as EntityReferenceBaseSchema,
    MultipleEntityReferenceBaseSchema as MultipleEntityReferenceBaseSchema,
)
from invenio_requests.customizations.actions import RequestAction
from invenio_requests.records.api import Request
from invenio_requests.services.schemas import RequestSchema
from marshmallow.fields import Field
from marshmallow.schema import Schema

from ..notifications.builders import (
    CommentRequestEventCreateNotificationBuilder as CommentRequestEventCreateNotificationBuilder,
    CommentRequestEventReplyNotificationBuilder as CommentRequestEventReplyNotificationBuilder,
)
from ..proxies import current_requests as current_requests
from .actions import (
    AcceptAction as AcceptAction,
    CancelAction as CancelAction,
    CreateAction as CreateAction,
    DeclineAction as DeclineAction,
    DeleteAction as DeleteAction,
    ExpireAction as ExpireAction,
    SubmitAction as SubmitAction,
)
from .states import RequestState as RequestState

type _Fields = Mapping[str, Field]
type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]
type _NeedsContext = _NeedsKeys | dict[str, Any]

class RequestType:
    type_id: str
    name: LazyString | str
    available_statuses: dict[str, RequestState]
    create_action: str
    delete_action: str
    available_actions: Mapping[str, type[RequestAction]]
    creator_can_be_none: bool
    receiver_can_be_none: bool
    topic_can_be_none: bool
    files_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]

    @classmethod
    def allowed_reviewers_ref_types(cls) -> list[str]: ...
    @classmethod
    def reviewers_can_be_none(cls) -> bool: ...
    @classmethod
    def locking_enabled(cls) -> bool: ...

    allowed_topic_ref_types: Sequence[str]
    resolve_topic_needs: bool
    allowed_files_ref_types: list[str]
    payload_schema: _Fields | None
    payload_schema_cls: type[Schema] | None
    comment_notification_builder: type[NotificationBuilder]
    reply_notification_builder: type[CommentRequestEventReplyNotificationBuilder]
    needs_context: _NeedsContext | None
    links_item: _Links

    @classmethod
    def entity_needs(cls, entity: EntityProxy) -> list[Need | tuple] | set[Need | tuple]: ...
    @classmethod
    def _create_payload_cls(cls) -> None: ...
    @classmethod
    def _create_marshmallow_schema(cls) -> type[Schema]: ...
    @classmethod
    def marshmallow_schema(cls) -> type[RequestSchema]: ...
    def generate_request_number(self, request: Request, **kwargs: Any) -> str: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
