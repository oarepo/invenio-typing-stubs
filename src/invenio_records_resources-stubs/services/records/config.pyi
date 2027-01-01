# Written by rpte-stubs. Put changes into stubs.toml, not here. 682472f0a8cc328a
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_indexer.api import RecordIndexer as RecordIndexer
from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_permissions.policies.records import RecordPermissionPolicy as RecordPermissionPolicy
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_search import RecordsSearchV2 as RecordsSearchV2
from marshmallow.schema import Schema

from ...records import Record as Record
from ..base import ServiceConfig as ServiceConfig
from .components import MetadataComponent as MetadataComponent
from .params import (
    FacetsParam as FacetsParam,
    PaginationParam as PaginationParam,
    QueryParser as QueryParser,
    QueryStrParam as QueryStrParam,
    SortParam as SortParam,
)
from .results import (
    RecordBulkItem as RecordBulkItem,
    RecordBulkList as RecordBulkList,
    RecordItem as RecordItem,
    RecordList as RecordList,
)

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

class SearchOptions:
    search_cls: type[RecordsSearchV2]
    query_parser_cls: _QueryParser | None
    suggest_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    facets: Mapping[str, Facet]
    pagination_options: Mapping[str, int]
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class RecordServiceConfig(ServiceConfig):
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[RecordItem]
    result_list_cls: type[RecordList]
    result_bulk_item_cls: type[RecordBulkItem]
    result_bulk_list_cls: type[RecordBulkList]
    record_cls: type[Record]
    indexer_cls: type[RecordIndexer]
    indexer_queue_name: str
    index_dumper: Dumper | None
    relations: Mapping[str, list[str]]
    search: type[SearchOptions]
    schema: type[Schema] | None
    links_item: _Links
    links_search: _Links
    components: Sequence[type[BaseServiceComponent]]
