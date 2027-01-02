# Written by rpte-stubs. Put changes into stubs.toml, not here. 961cab14af296a65
from collections.abc import Iterator
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_rdm_records.records.systemfields.access.grants import Grant, Grants
from invenio_rdm_records.secret_links.models import SecretLink
from invenio_rdm_records.services.access.service import RecordAccessService
from invenio_rdm_records.services.results import GrantSubjectExpandableField
from invenio_records_resources.services.base.results import (
    ServiceItemResult as ServiceItemResult,
    ServiceListResult as ServiceListResult,
)
from invenio_records_resources.services.records.results import FieldsResolver as FieldsResolver
from marshmallow.schema import Schema
from marshmallow_utils.links import LinksFactory as LinksFactory

type _JSON = dict[str, Any]

def _current_host() -> str | None: ...

class SecretLinkItem(ServiceItemResult):
    _errors: Incomplete | None
    _identity: Identity
    _links_config: dict[str, type[Schema]] | None
    _link: SecretLink
    _service: RecordAccessService
    _data: dict[str, Any] | None

    def __init__(
        self,
        service: RecordAccessService,
        identity: Identity,
        link: SecretLink,
        errors: Incomplete | None = None,
        links_config: dict[str, type[Schema]] | None = None,
    ) -> None: ...
    @property
    def id(self) -> str: ...
    @property
    def data(self) -> _JSON: ...
    def to_dict(self) -> _JSON: ...

class SecretLinkList(ServiceListResult):
    _service: RecordAccessService
    _identity: Identity
    _links_config: dict[str, type[Schema]] | None

    def __init__(
        self,
        service: RecordAccessService,
        identity: Identity,
        results: list[SecretLink],
        links_config: dict[str, type[Schema]] | None = None,
    ) -> None: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[dict[str, str]]: ...
    @property
    def results(self) -> Iterator[dict[str, str]]: ...
    def to_dict(self) -> _JSON: ...

class GrantItem(ServiceItemResult):
    _errors: list[dict[str, Any]] | None
    _identity: Identity
    _grant: Grant
    _service: RecordAccessService
    _expand: bool
    _fields_resolver: FieldsResolver
    _data: dict[str, Any] | None

    def __init__(
        self,
        service: RecordAccessService,
        identity: Identity,
        grant: Grant,
        errors: list[dict[str, Any]] | None = None,
        expandable_fields: list[GrantSubjectExpandableField] | None = None,
        expand: bool = False,
    ) -> None: ...
    @property
    def data(self) -> _JSON: ...
    def to_dict(self) -> _JSON: ...

class GrantList(ServiceListResult):
    _service: RecordAccessService
    _identity: Identity
    _fields_resolver: FieldsResolver
    _expand: bool

    def __init__(
        self,
        service: RecordAccessService,
        identity: Identity,
        results: Grants | list[Grant],
        expandable_fields: list[GrantSubjectExpandableField] | None = None,
        expand: bool = False,
    ) -> None: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[dict[str, Any]]: ...
    @property
    def results(self) -> Iterator[dict[str, Any]]: ...
    def to_dict(self) -> _JSON: ...
