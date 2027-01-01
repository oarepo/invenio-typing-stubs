# Written by rpte-stubs. Put changes into stubs.toml, not here. cd67e3c9b1fd0c48
from typing import Any

from invenio_requests.customizations.request_types import RequestType
from invenio_requests.services.requests.components import (
    RequestCommentFileCleanupComponent,
    RequestCommentFileValidationComponent,
)
from invenio_users_resources.entity_resolvers import GroupResolver, UserResolver

from .customizations import CommentEventType, LogEventType, ReviewersUpdatedType
from .services.permissions import PermissionPolicy

REQUESTS_PERMISSION_POLICY = PermissionPolicy

REQUESTS_REGISTERED_TYPES: list[RequestType]
REQUESTS_REGISTERED_EVENT_TYPES: list[CommentEventType | LogEventType | ReviewersUpdatedType]
REQUESTS_ENTITY_RESOLVERS: list[GroupResolver | UserResolver]
REQUESTS_ROUTES: dict[str, str]
REQUESTS_SEARCH: dict[str, list[str]]
REQUESTS_SORT_OPTIONS: dict[str, dict[str, Any]]
REQUESTS_FACETS: dict[str, dict[str, Any]]
REQUESTS_TIMELINE_PAGE_SIZE: int
REQUESTS_TIMELINE_REFRESH_INTERVAL: int
REQUESTS_MODERATION_ROLE: str
REQUESTS_USER_MODERATION_SEARCH: dict[str, list[str]]
REQUESTS_USER_MODERATION_SORT_OPTIONS: dict[str, dict[str, Any]]
REQUESTS_USER_MODERATION_FACETS: dict[str, dict[str, Any]]
REQUESTS_REVIEWERS_ENABLED: bool
REQUESTS_REVIEWERS_MAX_NUMBER: int
REQUESTS_LOCKING_ENABLED: bool
REQUESTS_COMMENT_PREVIEW_LIMIT: int
REQUESTS_FILES_DEFAULT_QUOTA_SIZE: int
REQUESTS_FILES_DEFAULT_MAX_FILE_SIZE: int
REQUESTS_EVENTS_SERVICE_COMPONENTS: list[
    type[RequestCommentFileCleanupComponent | RequestCommentFileValidationComponent]
]
REQUESTS_COMMENTS_ALLOWED_EXTRA_HTML_TAGS: list[str]
REQUESTS_COMMENTS_ALLOWED_EXTRA_HTML_ATTRS: dict[str, list[str]]
