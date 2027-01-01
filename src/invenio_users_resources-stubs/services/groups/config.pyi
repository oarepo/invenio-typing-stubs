# Written by rpte-stubs. Put changes into stubs.toml, not here. f6fdc931606e64cf
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    RecordServiceConfig as RecordServiceConfig,
    SearchOptions as SearchOptions,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import ConfiguratorMixin as ConfiguratorMixin
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params import (
    FacetsParam as FacetsParam,
    PaginationParam as PaginationParam,
    QueryStrParam as QueryStrParam,
    SortParam as SortParam,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser import QueryParser as QueryParser
from marshmallow.schema import Schema

from ...records.api import GroupAggregate as GroupAggregate
from ..common import EndpointLinkWithId as EndpointLinkWithId
from ..permissions import GroupsPermissionPolicy as GroupsPermissionPolicy
from ..schemas import GroupSchema as GroupSchema
from . import facets as groups_facets
from .results import GroupItem as GroupItem, GroupList as GroupList

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

class GroupSearchOptions(SearchOptions):
    pagination_options: Mapping[str, int]
    query_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    facets: Mapping[str, Facet]
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class GroupsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[GroupItem]
    result_list_cls: type[GroupList]
    search: type[SearchOptions]
    service_id: str
    record_cls: type[GroupAggregate]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    components: Sequence[type[BaseServiceComponent]]
