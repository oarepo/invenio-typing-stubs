# Written by rpte-stubs. Put changes into stubs.toml, not here. e051acf321c8be0e
from collections.abc import Mapping, Sequence
from functools import partial
from types import SimpleNamespace
from typing import Any

from invenio_records.dumpers.base import Dumper
from invenio_records_resources.services import EndpointLink, RecordServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin,
    FromConfigSearchOptions,
    SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink, _LinkKeys
from invenio_records_resources.services.records.config import SearchOptions
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser import CompositeSuggestQueryParser, QueryParser
from luqum.tree import Word
from marshmallow.schema import Schema
from opensearch_dsl.query import Bool
from werkzeug.local import LocalProxy

from ...records.api import UserAggregate
from ..permissions import UsersPermissionPolicy
from .results import UserItem, UserList
from .search_params import ModerationFilterParam

type _Link = ExternalLink | EndpointLink | ConditionalLink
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
    params_interpreters_cls: list[partial[ParamInterpreter] | type[ParamInterpreter]]

class AdminUserSearchOptions(UserSearchOptions):
    pagination_options: Mapping[str, int]
    query_parser_cls: _QueryParser | None
    params_interpreters_cls: list[partial[ModerationFilterParam] | type[ParamInterpreter]]

class UsersServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    permission_policy_cls: type[UsersPermissionPolicy]
    result_item_cls: type[UserItem]
    result_list_cls: type[UserList]
    search: type[UserSearchOptions]
    search_all: FromConfigSearchOptions
    service_id: str
    record_cls: type[UserAggregate]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    components: Sequence[type[BaseServiceComponent]]
