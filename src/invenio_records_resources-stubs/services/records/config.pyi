# Written by rpte-stubs. Put changes into stubs.toml, not here. 294bb98f72d4abde
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_indexer.api import RecordIndexer
from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.records import RecordPermissionPolicy
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_search import RecordsSearchV2
from marshmallow.schema import Schema

from ...records import Record
from ..base import ServiceConfig
from .params import QueryParser
from .results import RecordBulkItem, RecordBulkList, RecordItem, RecordList

type _Link = ExternalLink | EndpointLink | ConditionalLink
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
    params_interpreters_cls: list[partial[ParamInterpreter] | type[ParamInterpreter]]

class RecordServiceConfig(ServiceConfig):
    service_id: str
    permission_policy_cls: type[RecordPermissionPolicy]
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
