# Written by rpte-stubs. Put changes into stubs.toml, not here. 50516adead12f024
from collections.abc import Iterator
from typing import Any, Mapping

from invenio_records_resources.records.api import FileRecord
from invenio_records_resources.records.transfer import TransferFieldData
from marshmallow import Schema, post_dump, pre_load
from marshmallow.fields import UUID, Boolean, Dict, Integer, Nested, String
from marshmallow_oneofschema import OneOfSchema
from marshmallow_utils.fields.generated import GenMethod as _GenMethod
from marshmallow_utils.fields.links import Links as _Links2
from marshmallow_utils.fields.tzdatetime import TZDateTime as _TZDateTime

from ...proxies import current_transfer_registry as current_transfer_registry

class BaseTransferSchema(Schema):
    type_: String

    class Meta:
        unknown: str

class TransferTypeSchemas(Mapping):
    def __getitem__(self, transfer_type: str) -> type[BaseTransferSchema]: ...
    def __iter__(self) -> Iterator[str]: ...
    def __len__(self) -> int: ...

class TransferSchema(OneOfSchema):
    type_field: str
    type_field_remove: bool
    type_schemas: TransferTypeSchemas

    def get_obj_type(self, obj: dict[str, Any] | TransferFieldData) -> str: ...

class FileAccessSchema(Schema):
    class Meta:
        unknown: str

    hidden: Boolean

class FileSchema(Schema):
    class Meta:
        unknown: str

    created: _TZDateTime
    updated: _TZDateTime
    mimetype: String
    version_id: UUID
    file_id: UUID
    bucket_id: UUID
    metadata: Dict
    access: Nested
    links: _Links2
    key: String
    storage_class: String
    checksum: String
    size: Integer
    transfer: Nested
    status: _GenMethod

    def dump_status(self, obj: FileRecord) -> str: ...
    @post_dump(pass_original=True)
    def dump_file_fields(self, obj: dict[str, Any], original: Any, **kwargs: Any) -> dict[str, Any]: ...

class InitFileSchemaMixin(Schema):
    class Meta:
        unknown: str

    key: String
    storage_class: String
    checksum: String
    size: Integer
    transfer: Nested

    @pre_load
    def _fill_initial_transfer(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
