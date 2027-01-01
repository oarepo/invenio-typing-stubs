# Written by rpte-stubs. Put changes into stubs.toml, not here. 1740e062a29c0fcd
from collections.abc import Callable
from typing import Any

from invenio_records_resources.services import ConditionalLink as ConditionalLink, LinksTemplate as LinksTemplate
from invenio_requests import current_requests_service as current_requests_service
from invenio_requests.services.requests.results import RequestItem

from ..services.review.links import RecordEndpointLinkFromRequest as RecordEndpointLinkFromRequest

def request_next_link(**kwargs: Any) -> Callable[[Callable[..., RequestItem]], Callable[..., RequestItem]]: ...
