# Written by rpte-stubs. Put changes into stubs.toml, not here. 8d6830cc04b89678
from .customizations import RequestAction
from .ext import InvenioRequests
from .proxies import (
    current_event_type_registry,
    current_events_service,
    current_request_files_service,
    current_request_type_registry,
    current_requests,
    current_requests_resource,
    current_requests_service,
)

__version__: str

__all__ = (
    "InvenioRequests",
    "RequestAction",
    "__version__",
    "current_event_type_registry",
    "current_events_service",
    "current_request_files_service",
    "current_request_type_registry",
    "current_requests",
    "current_requests_resource",
    "current_requests_service",
)
