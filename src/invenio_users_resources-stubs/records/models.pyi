# Written by rpte-stubs. Put changes into stubs.toml, not here. f1e1bccb5aab3701
from abc import ABC, abstractmethod
from collections.abc import Sequence
from datetime import datetime
from ipaddress import IPv4Address
from typing import Any

from flask_sqlalchemy.model import Model
from invenio_accounts.models import Domain, Role, User
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_accounts.utils import DomainStatus as DomainStatus
from invenio_db import db as db

class AggregateMetadata(ABC):
    _properties: Sequence[str]
    _set_properties: Sequence[str]
    _data: dict[str, Any] | None

    def __init__(self, model_obj: Model | None = None, **kwargs: Any) -> None: ...
    @property
    @abstractmethod
    def model_obj(self) -> Any | None: ...
    def from_kwargs(self, kwargs: dict[str, Any]) -> None: ...
    def from_model(self, model_obj: Model) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
    def __setattr__(self, name: str, value: bool | Model | int | str | None) -> None: ...
    @property
    def is_deleted(self) -> bool: ...
    @property
    def json(self) -> dict[str, bool | datetime | dict[str, Any] | int | IPv4Address | str | None]: ...
    @property
    def data(self) -> dict[str, bool | datetime | int | str | None]: ...

class UserAggregateModel(AggregateMetadata):
    _properties: Sequence[str]
    _set_properties: Sequence[str]
    _model_obj: User | None

    def from_model(self, user: User) -> None: ...
    @property
    def model_obj(self) -> User: ...

class GroupAggregateModel(AggregateMetadata):
    _properties: Sequence[str]
    _set_properties: Sequence[str]
    _model_obj: Role | None

    @property
    def model_obj(self) -> Role: ...

class DomainAggregateModel(AggregateMetadata):
    _properties: Sequence[str]
    _set_properties: Sequence[str]
    _model_obj: Domain | None

    def from_model(self, domain: Domain) -> None: ...
    @property
    def model_obj(self) -> Domain: ...
