# Written by rpte-stubs. Put changes into stubs.toml, not here. 7b8564330ebf41e8
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    EndpointLink as EndpointLink,
    RecordEndpointLink as RecordEndpointLink,
    RecordServiceConfig as RecordServiceConfig,
    SearchOptions as SearchOptions,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfigSearchOptions as FromConfigSearchOptions,
    SearchOptionsMixin as SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_records_resources.services.records.params import (
    FacetsParam as FacetsParam,
    PaginationParam as PaginationParam,
    QueryStrParam as QueryStrParam,
    SortParam as SortParam,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser import QueryParser as QueryParser
from marshmallow.schema import Schema

from ...records.api import DomainAggregate as DomainAggregate
from ..common import vars_func_set_querystring as vars_func_set_querystring
from ..permissions import DomainPermissionPolicy as DomainPermissionPolicy
from ..schemas import DomainSchema as DomainSchema
from .components import DomainComponent as DomainComponent

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

class DomainsSearchOptions(SearchOptions, SearchOptionsMixin):
    pagination_options: Mapping[str, int]
    query_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class DomainsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    permission_policy_cls: type[BasePermissionPolicy]
    search: type[SearchOptions]
    service_id: str
    record_cls: type[DomainAggregate]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    components: Sequence[type[BaseServiceComponent]]
