# Written by rpte-stubs. Put changes into stubs.toml, not here. 004c1b0fcfe46114
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_indexer.api import RecordIndexer
from invenio_records_resources.services import RecordServiceConfig, SearchOptions
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.queryparser import QueryParser
from marshmallow.schema import Schema

from ...communities.records.api import Community
from ..records import Member
from ..records.api import ArchivedMemberRequest
from . import facets

type _Link = ExternalLink | EndpointLink | ConditionalLink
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
    permission_policy_cls: FromConfig
    search: type[MemberSearchOptions]
    search_public: type[PublicSearchOptions]
    search_invitations: type[InvitationsSearchOptions]
    links_item: _Links
    links_search: _Links
    links_search_public: _Links
    links_search_invitations: _Links
    links_search_membership_requests: _Links
    components: Sequence[type[BaseServiceComponent]]
