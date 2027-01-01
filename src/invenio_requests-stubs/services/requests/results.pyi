# Written by rpte-stubs. Put changes into stubs.toml, not here. ef871bd34a0ab24e
from collections.abc import Iterator
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.records.facets.response import FacetsResponse
from invenio_records_resources.services.records.results import (
    ExpandableField,
    MultiFieldsResolver as MultiFieldsResolver,
    RecordItem as RecordItem,
    RecordList as RecordList,
)
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_requests.records.api import Request
from invenio_requests.services.requests.service import RequestsService
from opensearch_dsl.response.hit import Hit
from werkzeug.local import LocalProxy

type _JSON = dict[str, Any]

class RequestItem(RecordItem):
    _data: dict[str, Any] | None
    _identity: Identity
    _request: Request
    _record: Request
    _service: RequestsService
    _schema: ServiceSchemaWrapper
    _fields_resolver: MultiFieldsResolver
    _expand: bool

    def __init__(
        self,
        service: RequestsService,
        identity: Identity,
        request: Request,
        errors: list[dict[str, Any]] | None = None,
        links_tpl: LinksTemplate | None = None,
        schema: ServiceSchemaWrapper | None = None,
        expandable_fields: list[ExpandableField] | None = None,
        expand: bool = False,
    ) -> None: ...
    @property
    def id(self) -> str: ...
    def __getitem__(self, key: str) -> bool | dict[str, Any] | str: ...
    @property
    def links(self) -> dict[str, Any]: ...
    @links.setter
    def links_tpl(self, links_tpl: LinksTemplate) -> None: ...
    @property
    def _obj(self) -> Request: ...
    @property
    def data(self) -> _JSON: ...
    @property
    def errors(self) -> list[_JSON]: ...
    def to_dict(self) -> _JSON: ...
    def has_permissions_to(self, actions: list[str]) -> dict[str, bool]: ...

class RequestList(RecordList):
    _identity: Identity
    _results: Iterator[Hit] | FacetsResponse
    _service: RequestsService | LocalProxy
    _params: dict[str, Any]
    _links_tpl: LinksTemplate | None
    _links_item_tpl: LinksTemplate
    _fields_resolver: MultiFieldsResolver
    _expand: bool

    def __init__(
        self,
        service: RequestsService | LocalProxy,
        identity: Identity,
        results: Iterator[Hit] | FacetsResponse,
        params: _JSON | None = None,
        links_tpl: LinksTemplate | None = None,
        links_item_tpl: LinksTemplate | None = None,
        expandable_fields: list[ExpandableField] | None = None,
        expand: bool = False,
    ) -> None: ...
    @property
    def hits(self) -> Iterator[_JSON]: ...
    def to_dict(self) -> _JSON: ...
