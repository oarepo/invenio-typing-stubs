# Written by rpte-stubs. Put changes into stubs.toml, not here. 586f9532e5160609
from collections.abc import Callable, Generator, Mapping
from types import SimpleNamespace
from typing import Any

from _typeshed import Incomplete
from flask_principal import AnonymousIdentity, Identity
from flask_sqlalchemy.model import Model
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.pagination import Pagination
from invenio_records_resources.records.api import FileRecord, Record
from opensearch_dsl.response.hit import Hit
from typing_extensions import NotRequired, TypedDict
from uritemplate.template import URITemplate as _URITemplate
from werkzeug.local import LocalProxy

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]

class _LinkKeys(TypedDict, extra_items=Any):
    identity: Identity | AnonymousIdentity
    ui: NotRequired[str]
    api: NotRequired[str]
    args: NotRequired[dict[str, Any]]
    action: NotRequired[str]
    permission_policy_cls: NotRequired[type[BasePermissionPolicy]]

def _unpack_dict(data: dict[str, Incomplete]) -> Generator[tuple[str, Incomplete], None, None]: ...
def preprocess_vars(vars: dict[str, Identity | str]) -> dict[str, Identity | str]: ...

class LinksTemplate:
    _links: dict[str, ExternalLink | ConditionalLink | EndpointLink]
    _context: dict[str, Any]

    def __init__(self, links: _Links | None = None, context: dict[str, Any] | None = None) -> None: ...
    @property
    def context(self) -> dict[str, Any]: ...
    def expand(
        self,
        identity: Identity,
        obj: FileRecord
        | dict
        | dict[str, bool | int | str]
        | Model
        | Pagination
        | FileRecord
        | Record
        | Hit
        | SimpleNamespace
        | LocalProxy,
    ) -> dict[str, Any]: ...

class ExternalLink:
    _uritemplate: _URITemplate
    _when_func: Callable[[Record, _LinkContext], bool]

    def __init__(
        self, uritemplate: str, when: Callable[..., bool] | None = None, vars: Callable[..., None] | None = None
    ) -> None: ...
    def should_render(self, obj: Record, ctx: _LinkContext) -> bool: ...
    @staticmethod
    def vars(obj: Record, vars: dict[str, Identity | str]) -> None: ...
    def expand(self, obj: Record, context: _LinkContext) -> str: ...

class Link(ExternalLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...

class EndpointLink:
    _endpoint: str
    _when_func: (
        Callable[
            [
                Record
                | dict
                | dict[str, int | str]
                | Model
                | Pagination
                | FileRecord
                | Record
                | Hit
                | SimpleNamespace
                | LocalProxy,
                dict[str, Any],
            ],
            bool,
        ]
        | None
    )
    _params: list[str]
    _anchor_func: Callable[
        [
            Record
            | dict
            | dict[str, int | str]
            | Model
            | Pagination
            | FileRecord
            | Record
            | Hit
            | SimpleNamespace
            | LocalProxy,
            dict[str, Any],
        ],
        str | None,
    ]

    def __init__(
        self,
        endpoint: str,
        when: Callable[..., bool] | None = None,
        vars: Callable[..., None] | None = None,
        params: list[str] | None = None,
        anchor: Callable[..., str] | str | None = None,
    ) -> None: ...
    def should_render(
        self,
        obj: Record
        | dict
        | dict[str, int | str]
        | Model
        | Pagination
        | FileRecord
        | Record
        | Hit
        | SimpleNamespace
        | LocalProxy,
        context: _LinkContext,
    ) -> bool: ...
    @staticmethod
    def vars(
        obj: Record
        | dict
        | dict[str, int | str]
        | Model
        | Pagination
        | FileRecord
        | Record
        | Hit
        | SimpleNamespace
        | LocalProxy,
        vars: dict[str, Any],
    ) -> None: ...
    def expand(
        self,
        obj: Record
        | dict
        | dict[str, int | str]
        | Model
        | Pagination
        | FileRecord
        | Record
        | Hit
        | SimpleNamespace
        | LocalProxy,
        context: _LinkContext,
    ) -> str: ...
    def set_anchor(
        self,
        anchor: Callable[
            [
                Record
                | dict
                | dict[str, int | str]
                | Model
                | Pagination
                | FileRecord
                | Record
                | Hit
                | SimpleNamespace
                | LocalProxy,
                dict[str, Any],
            ],
            str | None,
        ],
    ) -> None: ...

class ConditionalLink:
    _condition: Callable[[Record, _LinkContext], bool]
    _if_link: EndpointLink | ExternalLink
    _else_link: EndpointLink | ExternalLink

    def __init__(
        self,
        cond: Callable[[Record, _LinkContext], bool] | None = None,
        if_: EndpointLink | ExternalLink | None = None,
        else_: EndpointLink | ExternalLink | None = None,
    ) -> None: ...
    def should_render(self, obj: Record, ctx: _LinkContext) -> bool: ...
    def expand(self, obj: Record, ctx: _LinkContext) -> str: ...

class NestedLinks:
    links: dict[str, EndpointLink]
    load_key: str
    dump_key: str
    context_func: Callable[[Identity, Record, str, FileRecord], dict[str, str]]

    def __init__(
        self,
        links: dict[str, EndpointLink],
        key: str | None = None,
        load_key: str | None = None,
        dump_key: str | None = None,
        context_func: Callable[[Identity, Record, str, FileRecord], dict[str, str]] | None = None,
    ) -> None: ...
    def context(self, identity: Identity, record: Record, key: str, value: FileRecord) -> dict[str, str]: ...
    def expand(self, identity: Identity, record: Record, data: dict[str, Any]) -> None: ...
