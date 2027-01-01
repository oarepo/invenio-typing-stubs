# Written by rpte-stubs. Put changes into stubs.toml, not here. 120b0d57f8199f25
from collections.abc import Mapping, Sequence
from functools import partial
from types import SimpleNamespace
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community as Community
from invenio_communities.communities.services import facets as facets
from invenio_communities.communities.services.results import (
    CommunityFeaturedList as CommunityFeaturedList,
    CommunityItem as CommunityItem,
    CommunityListResult as CommunityListResult,
    FeaturedCommunityItem as FeaturedCommunityItem,
)
from invenio_i18n import lazy_gettext as _
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import FileServiceConfig as FileServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
    FromConfigSearchOptions as FromConfigSearchOptions,
    SearchOptionsMixin as SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.files.links import FileEndpointLink as FileEndpointLink
from invenio_records_resources.services.records.config import (
    RecordServiceConfig as RecordServiceConfig,
    SearchOptions as SearchOptionsBase,
)
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.links import pagination_endpoint_links as pagination_endpoint_links
from invenio_records_resources.services.records.params import (
    FacetsParam as FacetsParam,
    PaginationParam as PaginationParam,
    QueryStrParam as QueryStrParam,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter
from marshmallow.schema import Schema

from ...permissions import (
    CommunityPermissionPolicy as CommunityPermissionPolicy,
    can_perform_action as can_perform_action,
)
from ..schema import (
    CommunityFeaturedSchema as CommunityFeaturedSchema,
    CommunitySchema as CommunitySchema,
    TombstoneSchema as TombstoneSchema,
)
from .components import DefaultCommunityComponents as DefaultCommunityComponents
from .links import CommunityEndpointLink as CommunityEndpointLink, CommunityUIEndpointLink as CommunityUIEndpointLink
from .search_params import IncludeDeletedCommunitiesParam as IncludeDeletedCommunitiesParam, StatusParam as StatusParam
from .sort import CommunitiesSortParam as CommunitiesSortParam

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class SearchOptions(SearchOptionsBase, SearchOptionsMixin):
    sort_featured: dict[str, Any]
    facets: Mapping[str, Facet]
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

def children_allowed(
    record: Community | SimpleNamespace, _: dict[str, Identity | str | type[CommunityPermissionPolicy]]
) -> bool: ...

class CommunityServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    record_cls: type[Community]
    result_item_cls: type[CommunityItem]
    result_list_cls: type[CommunityListResult]
    indexer_queue_name: str
    search: type[SearchOptionsBase]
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
    permission_policy_cls: type[BasePermissionPolicy]
    file_links_item: Mapping[str, EndpointLink]
