# Written by rpte-stubs. Put changes into stubs.toml, not here. 340f2ad3b240dc73
from collections.abc import Mapping
from typing import Any

from invenio_communities.subcommunities.services.request import (
    SubCommunityInvitationRequest as SubCommunityInvitationRequest,
    SubCommunityRequest as SubCommunityRequest,
)
from invenio_records_resources.services import EndpointLink as EndpointLink
from invenio_requests.services.events.config import request_event_anchor as request_event_anchor

class RDMSubCommunityRequest(SubCommunityRequest):
    links_item: Mapping[str, Any]

class RDMSubCommunityInvitationRequest(SubCommunityInvitationRequest):
    links_item: Mapping[str, Any]
