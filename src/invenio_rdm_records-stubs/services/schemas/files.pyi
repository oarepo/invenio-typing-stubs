# Written by rpte-stubs. Put changes into stubs.toml, not here. 6fc86c37b4c0c8eb
from collections.abc import Mapping
from typing import Any

from invenio_rdm_records.records.api import RDMFileDraft, RDMFileRecord
from invenio_records_resources.records.systemfields.files.manager import FilesManager
from invenio_vocabularies.services.schema import VocabularyRelationSchema as VocabularySchema
from marshmallow import Schema, pre_load
from marshmallow.fields import Boolean, Dict, Integer, List, Nested, String
from marshmallow.utils import _Missing
from marshmallow_utils.fields import NestedAttribute as NestedAttribute, SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

class MetadataSchema(Schema):
    page: Integer
    type: String
    language: String
    encoding: String
    charset: String
    previewer: String
    width: Integer
    height: Integer

class AccessSchema(Schema):
    hidden: Boolean

class ProcessorSchema(Schema):
    type: String
    status: String
    source_file_id: String
    props: Dict

class FileSchema(Schema):
    id: String
    checksum: String
    ext: String
    size: Integer
    mimetype: String
    storage_class: String
    key: SanitizedUnicode
    metadata: Nested
    access: Nested
    processor: Nested

class FilesSchema(Schema, FieldPermissionsMixin):
    field_dump_permissions: Mapping[str, str]
    enabled: Boolean
    default_preview: SanitizedUnicode
    order: List
    count: Integer
    total_bytes: Integer
    entries: Dict

    @pre_load
    def clean(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    def get_attribute(
        self, obj: FilesManager, attr: str, default: _Missing
    ) -> bool | dict[str, RDMFileDraft | RDMFileRecord] | int | list[str] | _Missing: ...

class MediaFileSchema(FileSchema):
    language: Nested
