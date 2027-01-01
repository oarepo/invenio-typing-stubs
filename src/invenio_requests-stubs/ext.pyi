# Written by rpte-stubs. Put changes into stubs.toml, not here. 60a69bb4c9fb3bdf
from typing import type_check_only

from flask.app import Flask
from invenio_base.utils import entry_points as entry_points
from invenio_requests.services.schemas import RequestEventSchema, RequestSchema

from . import config as config
from .notifications.jinja import get_notification_user_name as get_notification_user_name
from .registry import TypeRegistry as TypeRegistry
from .resources import (
    RequestCommentsResource as RequestCommentsResource,
    RequestCommentsResourceConfig as RequestCommentsResourceConfig,
    RequestFilesResource as RequestFilesResource,
    RequestFilesResourceConfig as RequestFilesResourceConfig,
    RequestsResource as RequestsResource,
    RequestsResourceConfig as RequestsResourceConfig,
)
from .services import (
    RequestEventsService as RequestEventsService,
    RequestEventsServiceConfig as RequestEventsServiceConfig,
    RequestFilesService as RequestFilesService,
    RequestFilesServiceConfig as RequestFilesServiceConfig,
    RequestsService as RequestsService,
    RequestsServiceConfig as RequestsServiceConfig,
    UserModerationRequestService as UserModerationRequestService,
)

@type_check_only
class _ServiceConfigs:
    requests: RequestsServiceConfig
    request_events: RequestEventsServiceConfig
    request_files: RequestFilesServiceConfig

class InvenioRequests:
    requests_service: RequestsService
    requests_resource: RequestsResource
    request_events_service: RequestEventsService
    request_files_service: RequestFilesService
    _schema_cache: dict[str, type[RequestSchema]]
    _events_schema_cache: dict[str, type[RequestEventSchema]]
    user_moderation_requests_service: UserModerationRequestService
    request_events_resource: RequestCommentsResource
    request_files_resource: RequestFilesResource
    request_type_registry: TypeRegistry
    event_type_registry: TypeRegistry
    entity_resolvers_registry: TypeRegistry

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def service_configs(self, app: Flask) -> type[_ServiceConfigs]: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resources(self, app: Flask) -> None: ...
    def init_registry(self, app: Flask) -> None: ...

def register_entry_point(registry: TypeRegistry, ep_name: str, app: Flask | None = None) -> None: ...
def finalize_app(app: Flask) -> None: ...
def api_finalize_app(app: Flask) -> None: ...
def init(app: Flask) -> None: ...
