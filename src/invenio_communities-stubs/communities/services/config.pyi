# Written by rpte-stubs. Put changes into stubs.toml, not here. a1b0c84259825a60
from collections.abc import Mapping, Sequence
from functools import partial
from types import SimpleNamespace
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.communities.services import facets
from invenio_communities.communities.services.results import (
    CommunityFeaturedList,
    CommunityItem,
    CommunityListResult,
    FeaturedCommunityItem,
)
from invenio_records_resources.services import FileServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin,
    FromConfig,
    FromConfigSearchOptions,
    SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.config import RecordServiceConfig, SearchOptions as SearchOptionsBase
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from marshmallow.schema import Schema

from ...permissions import CommunityPermissionPolicy
from ..schema import CommunityFeaturedSchema, TombstoneSchema
from .links import CommunityEndpointLink

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _Links = Mapping[str, _Link]

class SearchOptions(SearchOptionsBase, SearchOptionsMixin):
    sort_featured: dict[str, Any]
    facets: Mapping[str, Facet]
    params_interpreters_cls: list[partial[ParamInterpreter] | type[ParamInterpreter]]

def children_allowed(
    record: Community | SimpleNamespace, _: dict[str, Identity | str | type[CommunityPermissionPolicy]]
) -> bool: ...

class CommunityServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_policy_cls: FromConfig
    record_cls: type[Community]
    result_item_cls: type[CommunityItem]
    result_list_cls: type[CommunityListResult]
    indexer_queue_name: str
    search: FromConfigSearchOptions
    schema: type[Schema] | None
    schema_featured: type[CommunityFeaturedSchema]
    schema_tombstone: type[TombstoneSchema]
    result_list_cls_featured: type[CommunityFeaturedList]
    result_item_cls_featured: type[FeaturedCommunityItem]
    links_item: _Links
    action_link: CommunityEndpointLink
    links_search: _Links
    links_featured_search: _Links
    links_user_search: _Links
    links_community_requests_search: _Links
    links_subcommunities_search: _Links
    available_actions: list[dict[str, str]]
    components: Sequence[type[BaseServiceComponent]]

class CommunityFileServiceConfig(FileServiceConfig, ConfiguratorMixin):
    record_cls: type[Community]
    permission_policy_cls: FromConfig
    file_links_item: Mapping[str, EndpointLink]
