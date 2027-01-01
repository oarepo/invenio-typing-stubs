# Written by rpte-stubs. Put changes into stubs.toml, not here. 69c6304cb9fc1e15
from functools import partial
from typing import Any, Self

from flask_principal import Identity
from invenio_records_resources.services.errors import QuerystringValidationError as QuerystringValidationError
from invenio_records_resources.services.records.queryparser.transformer import (
    FieldValueMapper,
    RestrictedTerm,
    RestrictedTermValue,
    SearchFieldTransformer,
)
from invenio_search.engine import dsl as dsl
from luqum.visitor import TreeTransformer
from opensearch_dsl.query import Query
from werkzeug.utils import cached_property

class QueryParser:
    identity: Identity
    tree_transformer_cls: type[SearchFieldTransformer] | None
    extra_params: dict[str, Any]
    mapping: dict[str, RestrictedTerm | RestrictedTermValue | str]
    _allow_list: list[str] | None
    _fields: list[str]

    def __init__(
        self,
        identity: Identity | None = None,
        extra_params: dict[str, Any] | None = None,
        tree_transformer_cls: type[TreeTransformer] | None = None,
    ) -> None: ...
    @property
    def allow_list(self) -> set[FieldValueMapper | str]: ...
    @cached_property
    def fields(self) -> list[str]: ...
    @classmethod
    def factory(
        cls, tree_transformer_cls: type[TreeTransformer] | None = None, **extra_params: Any
    ) -> partial[Self]: ...
    def parse(self, query_str: str) -> Query: ...
