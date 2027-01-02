# Written by rpte-stubs. Put changes into stubs.toml, not here. d2c4915b27f62bdd
from typing import Any

from invenio_files_rest.serializer import (
    Bucket as Bucket,
    BucketSchema as BucketSchema,
    ObjectVersion as ObjectVersion,
    ObjectVersionSchema as ObjectVersionSchema,
)
from marshmallow import post_dump
from marshmallow_utils.context import context_schema as context_schema

class RecordObjectVersionSchema(ObjectVersionSchema):
    def dump_links(self, o: ObjectVersion) -> dict[str, str]: ...
    @post_dump(pass_many=True)
    def wrap(self, data: dict[str, Any] | list[dict[str, Any]], many: bool) -> dict[str, Any]: ...

class RecordBucketSchema(BucketSchema):
    def dump_links(self, o: Bucket) -> dict[str, str]: ...

serializer_mapping: dict[type[Bucket | ObjectVersion], type[RecordBucketSchema | RecordObjectVersionSchema]]
