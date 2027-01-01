# Written by rpte-stubs. Put changes into stubs.toml, not here. aaf715442edfac74
from collections import defaultdict
from collections.abc import Callable, KeysView
from functools import partial
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.views import MethodView
from flask.wrappers import Response as _Response
from invenio_db import db as db
from invenio_i18n import gettext as _
from invenio_indexer.api import RecordIndexer as RecordIndexer
from invenio_pidstore import current_pidstore as current_pidstore
from invenio_pidstore.fetchers import FetchedPID
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier
from invenio_records.api import Record as Record
from invenio_rest import ContentNegotiatedMethodView as ContentNegotiatedMethodView
from invenio_rest.decorators import require_content_types as require_content_types
from invenio_search import RecordsSearch as RecordsSearch
from invenio_search.engine import search as search_engine
from opensearch_dsl.query import Query
from opensearchpy.exceptions import RequestError
from werkzeug.datastructures.structures import MultiDict
from werkzeug.wrappers.response import Response

from ._compat import wrap_links_factory as wrap_links_factory
from .errors import (
    InvalidDataRESTError as InvalidDataRESTError,
    InvalidQueryRESTError as InvalidQueryRESTError,
    JSONSchemaValidationError as JSONSchemaValidationError,
    PatchJSONFailureRESTError as PatchJSONFailureRESTError,
    PIDResolveRESTError as PIDResolveRESTError,
    RecordConflictRESTError as RecordConflictRESTError,
    SearchPaginationRESTError as SearchPaginationRESTError,
    SuggestMissingContextRESTError as SuggestMissingContextRESTError,
    SuggestNoCompletionsRESTError as SuggestNoCompletionsRESTError,
    UnhandledSearchError as UnhandledSearchError,
    UnsupportedMediaRESTError as UnsupportedMediaRESTError,
)
from .links import default_links_factory as default_links_factory
from .proxies import current_records_rest as current_records_rest
from .query import es_search_factory as es_search_factory
from .utils import obj_or_import_string as obj_or_import_string

def search_query_parsing_exception_handler(error: RequestError) -> Response: ...
def create_error_handlers(blueprint: _Blueprint, error_handlers_registry: defaultdict | None = None) -> _Blueprint: ...
def create_blueprint_from_app(app: Flask) -> _Blueprint: ...
def create_blueprint(endpoints: dict[str, dict[str, Any]]) -> _Blueprint: ...
def create_url_rules(
    endpoint: str,
    list_route: str | None = None,
    item_route: str | None = None,
    pid_type: str | None = None,
    pid_minter: str | None = None,
    pid_fetcher: str | None = None,
    read_permission_factory_imp: str | Callable[..., Any] | None = None,
    create_permission_factory_imp: str | Callable[..., Any] | None = None,
    update_permission_factory_imp: str | Callable[..., Any] | None = None,
    delete_permission_factory_imp: str | Callable[..., Any] | None = None,
    list_permission_factory_imp: str | Callable[..., Any] | None = None,
    record_class: type[Record] | None = None,
    record_serializers: dict[str, str] | None = None,
    record_serializers_aliases: dict[str, str] | None = None,
    record_loaders: dict[str, str | Callable[[], Any]] | None = None,
    search_class: type[RecordsSearch] | None = None,
    indexer_class: type[RecordIndexer] | None = ...,
    search_serializers: dict[str, str] | None = None,
    search_serializers_aliases: dict[str, str] | None = None,
    search_index: str | None = None,
    default_media_type: str | None = None,
    max_result_window: int | None = None,
    use_options_view: bool = True,
    search_factory_imp: str | None = None,
    links_factory_imp: Callable[..., dict[str, str]] | None = None,
    suggesters: dict[str, dict[str, Any]] | None = None,
    default_endpoint_prefix: bool | None = None,
    search_query_parser: Callable[[str | None], Query] | None = None,
) -> list[dict[str, Callable[..., _Response] | str]]: ...
def pass_record(f: Callable[..., _Response | tuple[str, int]]) -> Callable[..., _Response | tuple[str, int]]: ...
def verify_record_permission(permission_factory: Callable[..., Any], record: Record | None) -> None: ...
def need_record_permission(
    factory_name: str,
) -> Callable[[Callable[..., _Response | tuple[str, int]]], Callable[..., _Response | tuple[str, int]]]: ...
def _validate_pagination_args(args: dict[str, int]) -> None: ...
def use_paginate_args(
    default_size: Callable[[RecordsListResource], int] | int = 25,
    max_results: Callable[[RecordsListResource], int] | int = 10000,
) -> Callable[[Callable[..., _Response]], Callable[..., _Response]]: ...

class RecordsListOptionsResource(MethodView):
    view_name: str
    search_index: str
    max_result_window: int
    default_media_type: str
    item_media_types: KeysView[str]
    search_media_types: KeysView[str]

    def __init__(
        self,
        search_index: str | None = None,
        max_result_window: int | None = None,
        default_media_type: str | None = None,
        search_media_types: KeysView[str] | None = None,
        item_media_types: KeysView[str] | None = None,
    ) -> None: ...
    def get(self) -> _Response: ...

class RecordsListResource(ContentNegotiatedMethodView):
    view_name: str
    pid_type: str
    minter: Callable[[UUID, dict[str, Any]], PersistentIdentifier]
    pid_fetcher: Callable[[str | UUID, dict[str, Any]], FetchedPID]
    read_permission_factory: Callable[[Record], Incomplete] | None
    create_permission_factory: Callable[[dict[str, Any] | None], Incomplete] | None
    list_permission_factory: Callable[[None], Incomplete]
    search_class: type[RecordsSearch]
    max_result_window: int
    search_factory: partial[tuple[RecordsSearch, MultiDict | dict[str, Any]]]
    item_links_factory: Callable[..., dict[str, str]] | None
    loaders: dict[str, Callable[[], dict[str, Any] | list[dict[str, Any]] | None]]
    record_class: type[Record]
    indexer_class: type[RecordIndexer] | None
    search_query_parser: Callable[[str | None], Query] | None

    def __init__(
        self,
        minter_name: str | None = None,
        pid_type: str | None = None,
        pid_fetcher: str | None = None,
        read_permission_factory: Callable[[Record], Incomplete] | None = None,
        create_permission_factory: Callable[[dict[str, Any] | None], Incomplete] | None = None,
        list_permission_factory: Callable[[None], Incomplete] | None = None,
        search_class: type[RecordsSearch] | None = None,
        record_serializers: dict[str, Callable[..., _Response]] | None = None,
        record_loaders: dict[str, Callable[[], dict[str, Any] | list[dict[str, Any]] | None]] | None = None,
        search_serializers: dict[str, Callable[..., _Response]] | None = None,
        default_media_type: str | None = None,
        max_result_window: int | None = None,
        search_factory: Callable[
            [RecordsListResource, RecordsSearch, Callable[[str | None], Query] | None],
            tuple[RecordsSearch, MultiDict | dict[str, Any]],
        ]
        | None = None,
        item_links_factory: Callable[..., dict[str, str]] | None = None,
        record_class: type[Record] | None = None,
        indexer_class: type[RecordIndexer] | None = None,
        search_query_parser: Callable[[str | None], Query] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def get(self, pagination: dict[str, Any] | None = None, **kwargs: Any) -> _Response: ...
    def post(self, **kwargs: Any) -> _Response: ...

class RecordResource(ContentNegotiatedMethodView):
    view_name: str
    search_class: type[RecordsSearch] | None
    read_permission_factory: Callable[..., Any] | None
    update_permission_factory: Callable[..., Any] | None
    delete_permission_factory: Callable[..., Any] | None
    links_factory: Callable[..., dict[str, str]] | None
    loaders: dict[str, Callable[[], Any | None]]
    indexer_class: type[RecordIndexer] | None

    def __init__(
        self,
        read_permission_factory: Callable[..., Any] | None = None,
        update_permission_factory: Callable[..., Any] | None = None,
        delete_permission_factory: Callable[..., Any] | None = None,
        default_media_type: str | None = None,
        links_factory: Callable[..., dict[str, str]] | None = None,
        loaders: dict[str, Callable[[], Any | None]] | None = None,
        search_class: type[RecordsSearch] | None = None,
        indexer_class: type[RecordIndexer] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def delete(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> tuple[str, int]: ...
    def get(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> _Response: ...
    def patch(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> _Response: ...
    def put(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> _Response: ...

class SuggestResource(MethodView):
    view_name: str
    suggesters: dict[str, dict[str, Any]]
    search_class: type[RecordsSearch]

    def __init__(
        self, suggesters: dict[str, dict[str, Any]], search_class: type[RecordsSearch] | None = None, **kwargs: Any
    ) -> None: ...
    def get(self, **kwargs: Any) -> _Response: ...
