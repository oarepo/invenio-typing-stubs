# Written by rpte-stubs. Put changes into stubs.toml, not here. e0b49dc64cc3a0c5
from collections.abc import Mapping
from typing import Any

from invenio_records_resources.services import EndpointLink as EndpointLink
from invenio_requests.customizations import RequestType as RequestType
from invenio_requests.services.events.config import request_event_anchor as request_event_anchor

class BaseRequest(RequestType):
    links_item: Mapping[str, Any]

class ReviewRequest(BaseRequest):
    block_publish: bool
