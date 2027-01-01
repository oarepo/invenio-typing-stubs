# Written by rpte-stubs. Put changes into stubs.toml, not here. 019a9283fb4e83b9
from collections.abc import Iterator
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_oaiserver.query import query_string_parser as query_string_parser
from invenio_search import current_search as current_search, current_search_client as current_search_client
from invenio_search.engine import search as search
from invenio_search.utils import build_index_name as build_index_name

def _build_percolator_index_name(index: str) -> str: ...
def _new_percolator(spec: str, search_pattern: str) -> None: ...
def _delete_percolator(spec: str, search_pattern: str) -> None: ...
def create_percolate_query(
    percolator_ids: list[str] | None = None,
    documents: list[dict[str, Any]] | None = None,
    document_search_ids: list[str] | None = None,
    document_search_indices: list[str] | None = None,
) -> dict[str, dict[str, dict[str, list[dict[str, dict[str, Any]]]]]]: ...
def percolate_query(
    percolator_index: str,
    percolator_ids: list[str] | None = None,
    documents: list[dict[str, Any]] | None = None,
    document_search_ids: list[str] | None = None,
    document_search_indices: list[str] | None = None,
) -> Iterator[dict[str, Any]]: ...
def sets_search_all(records: list[dict[str, Any]]) -> list[list[str]]: ...
def find_sets_for_record(record: dict[str, Any]) -> list[str]: ...
