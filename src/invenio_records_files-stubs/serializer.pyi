# Written by rpte-stubs. Put changes into stubs.toml, not here. 41214ad500b4a6ae
from typing import Any

from invenio_files_rest.serializer import (
    Bucket as Bucket,
    BucketSchema as BucketSchema,
    ObjectVersion as ObjectVersion,
    ObjectVersionSchema as ObjectVersionSchema,
)
from marshmallow import post_dump

class RecordObjectVersionSchema(ObjectVersionSchema):
    def dump_links(self, o: ObjectVersion) -> dict[str, str]: ...
    @post_dump(pass_many=True)
    def wrap(self, data: dict[str, Any] | list[dict[str, Any]], many: bool) -> dict[str, Any]: ...

class RecordBucketSchema(BucketSchema):
    def dump_links(self, o: Bucket) -> dict[str, str]: ...

serializer_mapping: dict[type[Bucket | ObjectVersion], type[RecordBucketSchema | RecordObjectVersionSchema]]
