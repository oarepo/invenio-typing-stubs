# Written by rpte-stubs. Put changes into stubs.toml, not here. 39f69bf8f98fdd73
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_indexer.api import RecordIndexer
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    RecordServiceConfig as RecordServiceConfig,
    SearchOptions as SearchOptions,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.components import MetadataComponent as MetadataComponent
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.links import pagination_endpoint_links as pagination_endpoint_links
from invenio_records_resources.services.records.queryparser import (
    QueryParser as QueryParser,
    SearchFieldTransformer as SearchFieldTransformer,
)
from marshmallow.schema import Schema

from ...communities.records.api import Community as Community
from ...permissions import CommunityPermissionPolicy as CommunityPermissionPolicy
from ..records import Member as Member
from ..records.api import ArchivedMemberRequest as ArchivedMemberRequest
from . import facets as facets
from .components import CommunityMemberCachingComponent as CommunityMemberCachingComponent
from .links import (
    MemberRequestActionsEndpointLinks as MemberRequestActionsEndpointLinks,
    MemberRequestCommunityDashboardEndpointLink as MemberRequestCommunityDashboardEndpointLink,
)
from .schemas import MemberEntitySchema as MemberEntitySchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

class PublicSearchOptions(SearchOptions):
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    query_parser_cls: _QueryParser | None

class InvitationsSearchOptions(SearchOptions):
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    facets: Mapping[str, Facet]

class MemberSearchOptions(PublicSearchOptions):
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    facets: Mapping[str, Facet]
    query_parser_cls: _QueryParser | None

class MemberServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    service_id: str
    community_cls: type[Community]
    record_cls: type[Member]
    schema: type[Schema] | None
    indexer_queue_name: str
    relations: Mapping[str, list[str]]
    archive_cls: type[ArchivedMemberRequest]
    archive_indexer_cls: type[RecordIndexer]
    archive_indexer_queue_name: str
    permission_policy_cls: type[BasePermissionPolicy]
    search: type[SearchOptions]
    search_public: type[PublicSearchOptions]
    search_invitations: type[InvitationsSearchOptions]
    links_item: _Links
    links_search: _Links
    links_search_public: _Links
    links_search_invitations: _Links
    links_search_membership_requests: _Links
    components: Sequence[type[BaseServiceComponent]]
