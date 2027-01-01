# Written by rpte-stubs. Put changes into stubs.toml, not here. c6dde8e55d4a25b8
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_records.dumpers.base import Dumper
from invenio_records_resources.services import EndpointLink, RecordServiceConfig, SearchOptions
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin,
    FromConfigSearchOptions,
    SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser import QueryParser
from marshmallow.schema import Schema

from ...records.api import DomainAggregate
from ..permissions import DomainPermissionPolicy

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

class DomainsSearchOptions(SearchOptions, SearchOptionsMixin):
    pagination_options: Mapping[str, int]
    query_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    params_interpreters_cls: list[partial[ParamInterpreter] | type[ParamInterpreter]]

class DomainsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    permission_policy_cls: type[DomainPermissionPolicy]
    search: FromConfigSearchOptions
    service_id: str
    record_cls: type[DomainAggregate]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    components: Sequence[type[BaseServiceComponent]]
