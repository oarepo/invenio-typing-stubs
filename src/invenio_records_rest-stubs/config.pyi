# Written by rpte-stubs. Put changes into stubs.toml, not here. 8a0ccc50682e575b
from collections.abc import Callable
from typing import Any

from opensearchpy.exceptions import RequestError
from werkzeug.wrappers.response import Response

from .utils import allow_all, check_search, deny_all

RECORDS_REST_ENDPOINTS: dict[str, dict[str, Any]]
RECORDS_REST_DEFAULT_LOADERS: dict[str, Callable[[], Any | None]]
RECORDS_REST_SORT_OPTIONS: dict[str, dict[str, dict[str, Any]]]
RECORDS_REST_DEFAULT_SORT: dict[str, dict[str, str]]
RECORDS_REST_FACETS: dict[str, dict[str, dict[str, Any]]]
RECORDS_REST_FACETS_POST_FILTERS_PROPAGATE: bool

RECORDS_REST_DEFAULT_CREATE_PERMISSION_FACTORY = deny_all
RECORDS_REST_DEFAULT_LIST_PERMISSION_FACTORY = allow_all
RECORDS_REST_DEFAULT_READ_PERMISSION_FACTORY = check_search
RECORDS_REST_DEFAULT_UPDATE_PERMISSION_FACTORY = deny_all
RECORDS_REST_DEFAULT_DELETE_PERMISSION_FACTORY = deny_all

RECORDS_REST_SEARCH_ERROR_HANDLERS: dict[str, Callable[[RequestError], Response] | str]
RECORDS_REST_DEFAULT_RESULTS_SIZE: int
