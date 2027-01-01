# Written by rpte-stubs. Put changes into stubs.toml, not here. ab019f44b43e76bb
from collections.abc import Mapping

from invenio_communities.subcommunities.services.request import SubCommunityInvitationRequest, SubCommunityRequest
from invenio_records_resources.services import EndpointLink
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink

class RDMSubCommunityRequest(SubCommunityRequest):
    links_item: Mapping[str, ConditionalLink | EndpointLink | ExternalLink]

class RDMSubCommunityInvitationRequest(SubCommunityInvitationRequest):
    links_item: Mapping[str, ConditionalLink | EndpointLink | ExternalLink]
