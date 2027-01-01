# Written by rpte-stubs. Put changes into stubs.toml, not here. 66142e7e26299f93
from collections.abc import Mapping, Sequence
from functools import partial
from types import SimpleNamespace
from typing import Any

from invenio_accounts.utils import DomainStatus as DomainStatus
from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    EndpointLink as EndpointLink,
    RecordServiceConfig as RecordServiceConfig,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
    FromConfigSearchOptions as FromConfigSearchOptions,
    SearchOptionsMixin as SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink, _LinkKeys
from invenio_records_resources.services.records.config import SearchOptions as SearchOptions
from invenio_records_resources.services.records.params import (
    FacetsParam as FacetsParam,
    PaginationParam as PaginationParam,
    QueryStrParam as QueryStrParam,
    SortParam as SortParam,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser import (
    CompositeSuggestQueryParser as CompositeSuggestQueryParser,
    FieldValueMapper as FieldValueMapper,
    QueryParser as QueryParser,
    SearchFieldTransformer as SearchFieldTransformer,
)
from luqum.tree import Word
from marshmallow.schema import Schema
from opensearch_dsl.query import Bool
from werkzeug.local import LocalProxy

from ...proxies import current_users_service as current_users_service
from ...records.api import UserAggregate as UserAggregate
from ..common import EndpointLinkWithId as EndpointLinkWithId, vars_func_set_querystring as vars_func_set_querystring
from ..params import FixedPagination as FixedPagination
from ..permissions import UsersPermissionPolicy as UsersPermissionPolicy
from ..schemas import UserSchema as UserSchema
from .results import UserItem as UserItem, UserList as UserList
from .search_params import ModerationFilterParam as ModerationFilterParam

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

def can_manage(obj: UserAggregate | SimpleNamespace | LocalProxy, ctx: _LinkContext) -> bool: ...
def can_manage_groups(obj: UserAggregate | SimpleNamespace | LocalProxy, ctx: _LinkContext) -> bool: ...
def word_domain_status(node: Word) -> Word: ...

class UserSuggestQueryParser(CompositeSuggestQueryParser):
    def parse(self, query_str: str) -> Bool: ...

PUBLIC_SEARCH_ALLOW_LIST: list[str]
PUBLIC_SEARCH_MAPPING: dict[str, str]

class UserSearchOptions(SearchOptions, SearchOptionsMixin):
    pagination_options: Mapping[str, int]
    query_parser_cls: _QueryParser | None
    suggest_parser_cls: _QueryParser | None
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class AdminUserSearchOptions(UserSearchOptions):
    pagination_options: Mapping[str, int]
    query_parser_cls: _QueryParser | None
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class UsersServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[UserItem]
    result_list_cls: type[UserList]
    search: type[SearchOptions]
    search_all: type[SearchOptions]
    service_id: str
    record_cls: type[UserAggregate]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    components: Sequence[type[BaseServiceComponent]]
