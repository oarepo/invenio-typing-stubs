# Written by rpte-stubs. Put changes into stubs.toml, not here. ac762a06e183cb50
from collections.abc import Collection, Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_audit_logs.services.results import AuditLogItem, AuditLogList
from invenio_i18n import lazy_gettext as _
from invenio_indexer.api import RecordIndexer as RecordIndexer
from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    EndpointLink as EndpointLink,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base import ServiceConfig as ServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_records_resources.services.records.config import SearchOptions as SearchOptionsBase
from invenio_records_resources.services.records.facets import TermsFacet as TermsFacet
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params import (
    FacetsParam as FacetsParam,
    PaginationParam as PaginationParam,
    QueryStrParam as QueryStrParam,
    SortParam as SortParam,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter as ParamInterpreter
from invenio_records_resources.services.records.queryparser import QueryParser as QueryParser
from marshmallow.schema import Schema

from ..proxies import current_audit_logs_actions_registry as current_audit_logs_actions_registry
from ..records import AuditLog as AuditLog
from . import results as results
from .permissions import AuditLogPermissionPolicy as AuditLogPermissionPolicy
from .schema import AuditLogSchema as AuditLogSchema

type _JSON = dict[str, Any]
type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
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
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class AuditLogServiceConfig(ServiceConfig, ConfiguratorMixin):
    enabled: bool
    disabled_actions: Collection[str]
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    search: type[SearchOptionsBase]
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
