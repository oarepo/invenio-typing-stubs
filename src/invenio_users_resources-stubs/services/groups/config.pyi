# Written by rpte-stubs. Put changes into stubs.toml, not here. 394abe88e303a949
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_records.dumpers.base import Dumper
from invenio_records_resources.services import RecordServiceConfig, SearchOptions
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import ConfiguratorMixin
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser import QueryParser
from marshmallow.schema import Schema

from ...records.api import GroupAggregate
from ..permissions import GroupsPermissionPolicy
from .results import GroupItem, GroupList

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

class GroupSearchOptions(SearchOptions):
    pagination_options: Mapping[str, int]
    query_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    facets: Mapping[str, Facet]
    params_interpreters_cls: list[partial[ParamInterpreter] | type[ParamInterpreter]]

class GroupsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    permission_policy_cls: type[GroupsPermissionPolicy]
    result_item_cls: type[GroupItem]
    result_list_cls: type[GroupList]
    search: type[GroupSearchOptions]
    service_id: str
    record_cls: type[GroupAggregate]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    components: Sequence[type[BaseServiceComponent]]
