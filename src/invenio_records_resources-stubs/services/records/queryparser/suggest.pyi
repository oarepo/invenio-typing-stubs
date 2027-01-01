# Written by rpte-stubs. Put changes into stubs.toml, not here. 721d504b727cd6d5
from functools import partial
from typing import Any, Self

from flask_principal import Identity
from invenio_search.engine import dsl as dsl
from luqum.visitor import TreeTransformer
from opensearch_dsl.query import Bool, MultiMatch

from .query import QueryParser as QueryParser

class SuggestQueryParser(QueryParser):
    def __init__(
        self, identity: Identity | None = None, extra_params: dict[str, list[str]] | None = None, **kwargs: Any
    ) -> None: ...
    def parse(self, query_str: str) -> MultiMatch: ...

class CompositeSuggestQueryParser(QueryParser):
    filter_field: str | None
    clauses: list[dict[str, Any]]

    def __init__(
        self,
        identity: Identity | None = None,
        extra_params: dict[str, Any] | None = None,
        clauses: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    @classmethod
    def factory(
        cls,
        tree_transformer_cls: type[TreeTransformer] | None = None,
        clauses: list[dict[str, Any]] | None = None,
        filter_field: str | None = None,
        **extra_params: Any,
    ) -> partial[Self]: ...
    def parse(self, query_str: str) -> Bool: ...
    def extract_subtypes(self, query_str: str) -> tuple[list[str], str]: ...
