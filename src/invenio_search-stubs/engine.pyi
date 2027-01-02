# Written by rpte-stubs. Put changes into stubs.toml, not here. f50361fa582ec992
from collections.abc import Callable

from _typeshed import Incomplete
from opensearchpy.client import OpenSearch

ES: str
OS: str

import opensearch_dsl as opensearch_dsl

SearchEngine: Incomplete | type[OpenSearch]
SEARCH_DISTRIBUTION: str

import opensearch_dsl as dsl
import opensearchpy as search

def check_search_version(distribution: str, version: int | Callable[[int], bool]) -> bool: ...
def check_es_version(version: int | Callable[[int], bool]) -> bool: ...
def check_os_version(version: int | Callable[[int], bool]) -> bool: ...
def uses_es7() -> bool: ...

__all__ = (
    "ES",
    "OS",
    "SEARCH_DISTRIBUTION",
    "SearchEngine",
    "check_es_version",
    "check_os_version",
    "check_search_version",
    "dsl",
    "search",
    "uses_es7",
)
