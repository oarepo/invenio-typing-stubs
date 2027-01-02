# Written by rpte-stubs. Put changes into stubs.toml, not here. 73f84523b4bf4d6a
from collections.abc import Callable
from typing import Any, overload, type_check_only

from _typeshed import Incomplete
from flask_principal import AnonymousIdentity, Identity
from flask_sqlalchemy.model import Model
from invenio_access.permissions import system_identity as system_identity
from invenio_pidstore.models import PersistentIdentifier
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.errors import validation_error_to_list_errors as validation_error_to_list_errors
from invenio_records_resources.records.api import FileRecord, PersistentIdentifierWrapper, Record
from invenio_records_resources.services.base.service import Service
from invenio_records_resources.services.files.service import FileService
from marshmallow import Schema, pre_load
from marshmallow.fields import Constant, Integer, String
from marshmallow.schema import Schema as _Schema
from marshmallow_utils.context import context_schema as context_schema
from marshmallow_utils.fields import Links as Links, TZDateTime as TZDateTime
from marshmallow_utils.links import LinksFactory
from opensearch_dsl.response.hit import Hit
from opensearch_dsl.utils import HitMeta
from typing_extensions import TypedDict

type _JSON = dict[str, Any]
type _SchemaContext = _SchemaKeys | dict[str, Any]

@type_check_only
class _SchemaKeys(TypedDict, total=False, extra_items=Any):
    identity: Identity | AnonymousIdentity
    field_permission_check: Callable[..., bool]

class BaseRecordSchema(Schema):
    id: String
    created: TZDateTime
    updated: TZDateTime
    links: Links
    revision_id: Integer

    @pre_load
    def clean(self, input_data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

class BaseGhostSchema(Schema):
    is_ghost: Constant

class ServiceSchemaWrapper:
    _schema_cls: type[_Schema]
    schema: _Schema
    _permission_policy_cls: type[BasePermissionPolicy]

    def __init__(self, service: Service, schema: type[_Schema]) -> None: ...
    def _build_context(
        self,
        base_context: dict[
            str,
            Incomplete
            | Callable[..., Incomplete]
            | Identity
            | Model
            | int
            | PersistentIdentifier
            | FileRecord
            | PersistentIdentifierWrapper
            | Record
            | FileService
            | LinksFactory
            | Hit
            | HitMeta
            | str
            | tuple,
        ],
    ) -> dict[
        str,
        Incomplete
        | Callable[..., Incomplete]
        | Identity
        | Model
        | int
        | PersistentIdentifier
        | FileRecord
        | PersistentIdentifierWrapper
        | Record
        | FileService
        | LinksFactory
        | Hit
        | HitMeta
        | str
        | tuple,
    ]: ...
    @overload
    def load(
        self, data: Any, schema_args: None = None, context: _SchemaContext | None = None, raise_errors: bool = True
    ) -> tuple[_JSON, list[_JSON]]: ...
    @overload
    def load(
        self, data: Any, schema_args: _JSON, context: _SchemaContext | None = None, raise_errors: bool = True
    ) -> tuple[_JSON | list[_JSON], list[_JSON]]: ...
    def dump(
        self, data: Any, schema_args: _JSON | None = None, context: _SchemaContext | None = None
    ) -> dict[str, Any]: ...
