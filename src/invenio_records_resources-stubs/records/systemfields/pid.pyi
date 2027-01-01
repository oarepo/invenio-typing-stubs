# Written by rpte-stubs. Put changes into stubs.toml, not here. 4fd93b3051189f40
from typing import Any, overload

from invenio_db import db as db
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier
from invenio_pidstore.providers.base import BaseProvider
from invenio_pidstore.resolver import Resolver as Resolver
from invenio_records.api import Record as _Record
from invenio_records.systemfields import (
    ModelField as ModelField,
    RelatedModelField as RelatedModelField,
    RelatedModelFieldContext as RelatedModelFieldContext,
)
from invenio_records_resources.records.api import Record

from ..api import PersistentIdentifierWrapper as PersistentIdentifierWrapper
from ..providers import ModelPIDProvider as ModelPIDProvider
from ..resolver import ModelResolver as ModelResolver

class PIDFieldContext(RelatedModelFieldContext):
    def resolve(self, pid_value: str, registered_only: bool = True, with_deleted: bool = False) -> Any: ...

class PIDField(RelatedModelField):
    _provider: type[BaseProvider]
    _pid_type: str | None
    _object_type: str
    _resolver_cls: type[Resolver]

    def __init__(
        self,
        key: str = "id",
        provider: type[BaseProvider] | None = None,
        pid_type: str | None = None,
        object_type: str = "rec",
        resolver_cls: type[Resolver] | None = None,
        delete: bool = True,
        create: bool = True,
        context_cls: type[PIDFieldContext] = ...,
    ) -> None: ...
    def create(self, record: Record) -> PersistentIdentifier: ...
    def delete(self, record: Record) -> None: ...
    def post_create(self, record: Any) -> None: ...
    def post_delete(self, record: Any, force: bool = False) -> None: ...
    @staticmethod
    def load_obj(field: PIDField, record: Record) -> PersistentIdentifier | None: ...
    @staticmethod
    def dump_obj(field: PIDField, record: Record, pid: PersistentIdentifier) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> PIDFieldContext: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> PersistentIdentifier: ...  # type: ignore

class ModelPIDFieldContext(PIDFieldContext):
    def resolve(self, pid_value: str, registered_only: bool = True) -> Any: ...
    def create(self, record: Record) -> None: ...
    def session_merge(self, record: _Record) -> None: ...

class ModelPIDField(ModelField):
    _provider: type[ModelPIDProvider]
    _resolver_cls: type[ModelResolver]
    _context_cls: type[ModelPIDFieldContext]

    def __init__(
        self,
        model_field_name: str = "pid",
        provider: type[ModelPIDProvider] = ...,
        resolver_cls: type[ModelResolver] = ...,
        context_cls: type[ModelPIDFieldContext] = ...,
    ) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> ModelPIDFieldContext: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> PersistentIdentifierWrapper: ...
