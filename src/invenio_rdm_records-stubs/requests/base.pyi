# Written by rpte-stubs. Put changes into stubs.toml, not here. 8db9c63b405e5d32
from collections.abc import Mapping

from invenio_records_resources.services import EndpointLink
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_requests.customizations import RequestType

class BaseRequest(RequestType):
    links_item: Mapping[str, ConditionalLink | EndpointLink | ExternalLink]

class ReviewRequest(BaseRequest):
    block_publish: bool
