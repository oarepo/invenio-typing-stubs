# Written by rpte-stubs. Put changes into stubs.toml, not here. 0efc5a776de531b7
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_audit_logs.services.results import AuditLogItem, AuditLogList
from invenio_indexer.api import RecordIndexer
from invenio_records.dumpers.base import Dumper
from invenio_records_resources.services import EndpointLink
from invenio_records_resources.services.base import ServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_records_resources.services.records.config import SearchOptions as SearchOptionsBase
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser import QueryParser
from marshmallow.schema import Schema

from ..records import AuditLog

type _JSON = dict[str, Any]
type _Link = ExternalLink | EndpointLink | ConditionalLink
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

class ActionParam(ParamInterpreter):
    def apply(self, identity: Identity, search: Incomplete, params: _JSON) -> Incomplete: ...

class UserIdParam(ParamInterpreter):
    def apply(self, identity: Identity, search: Incomplete, params: _JSON) -> Incomplete: ...

class AuditLogSearchOptions(SearchOptionsBase):
    sort_default: str
    sort_default_no_query: str
    query_parser_cls: _QueryParser | None
    sort_options: Mapping[str, Mapping[str, Any]]
    facets: Mapping[str, Facet]
    pagination_options: Mapping[str, int]
    params_interpreters_cls: list[partial[ParamInterpreter] | type[ParamInterpreter]]

class AuditLogServiceConfig(ServiceConfig, ConfiguratorMixin):
    enabled: FromConfig
    disabled_actions: FromConfig
    service_id: str
    permission_policy_cls: FromConfig
    search: type[AuditLogSearchOptions]
    schema: type[Schema] | None
    record_cls: type[AuditLog]
    indexer_cls: type[RecordIndexer]
    indexer_queue_name: str
    index_dumper: Dumper | None
    components: Sequence[type[BaseServiceComponent]]
    links_item: _Links
    links_search: _Links
    result_item_cls: type[AuditLogItem]
    result_list_cls: type[AuditLogList]
