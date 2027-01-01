# Written by rpte-stubs. Put changes into stubs.toml, not here. 31b6839c9684d6f1
from typing import Any, Mapping

from _typeshed import Incomplete
from invenio_records_rest.schemas.fields import PersistentIdentifier as PersistentIdentifier
from invenio_rest.serializer import BaseSchema as Schema
from marshmallow import fields, post_load, validates_schema
from marshmallow.fields import Raw, String
from marshmallow.utils import _Missing

from ..utils import marshmallow_major_version as marshmallow_major_version

class StrictKeysMixin(Schema):
    @validates_schema(pass_original=True)
    def check_unknown_fields(
        self, data: dict[str, Any], original_data: Mapping[str, Any] | list[Mapping[str, Any]], **kwargs: Any
    ) -> None: ...

class RecordSchemaJSONV1(Schema):
    id: String
    metadata: Raw
    links: Raw
    created: String
    updated: String

class Nested(fields.Nested):
    def _validate_missing(self, value: dict[str, str] | list[dict[Incomplete, Incomplete]] | _Missing) -> None: ...

class OriginalKeysMixin(Schema):
    @post_load(pass_original=True)
    def load_unknown_fields(
        self, data: dict[str, Any], original_data: Mapping[str, Any] | list[Mapping[str, Any]]
    ) -> dict[str, Any]: ...

class RecordMetadataSchemaJSONV1(OriginalKeysMixin):
    pid: PersistentIdentifier

    def get_pid_field(self) -> str: ...
    @post_load()
    def inject_pid(self, data: dict[str, Any]) -> dict[str, Any]: ...
