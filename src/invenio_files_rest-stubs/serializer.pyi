# Written by rpte-stubs. Put changes into stubs.toml, not here. c4ce3cbb4c446766
from collections.abc import Generator, Iterable, Mapping
from typing import Any

from celery.result import ResultBase
from flask.wrappers import Response
from flask_sqlalchemy.model import Model
from invenio_rest.serializer import BaseSchema as InvenioRestBaseSchema
from marshmallow import post_dump
from marshmallow.fields import UUID, Boolean, DateTime, Integer, Method, String
from marshmallow.utils import _Missing
from werkzeug.datastructures import Headers

from .models import Bucket as Bucket, MultipartObject, ObjectVersion as ObjectVersion, Part

class BaseSchema(InvenioRestBaseSchema):
    created: DateTime
    updated: DateTime
    links: Method

    def dump_links(self, o: dict[str, str] | Part | str) -> _Missing: ...

class BucketSchema(BaseSchema):
    id: UUID
    size: Integer
    quota_size: Integer
    max_file_size: Integer
    locked: Boolean

    def dump_links(self, o: Bucket) -> dict[str, str]: ...

class ObjectVersionSchema(BaseSchema):
    key: String
    version_id: UUID
    is_head: Boolean
    mimetype: String
    size: Integer
    checksum: String
    delete_marker: Boolean
    tags: Method

    def dump_tags(self, o: ObjectVersion) -> dict[str, str]: ...
    def dump_links(self, o: ObjectVersion) -> dict[str, str]: ...
    @post_dump(pass_many=True)
    def wrap(self, data: dict[str, Any] | list[dict[str, Any]], many: bool) -> dict[str, Any]: ...

class MultipartObjectSchema(BaseSchema):
    _endpoint: str
    id: UUID
    bucket: UUID
    key: String
    completed: Boolean
    size: Integer
    part_size: Integer
    last_part_number: Integer
    last_part_size: Integer

    def dump_links(self, o: MultipartObject) -> dict[str, str]: ...

class PartSchema(BaseSchema):
    part_number: Integer
    start_byte: Integer
    end_byte: Integer
    checksum: String
    links: Method | None

    @post_dump(pass_many=True)
    def wrap(self, data: dict[str, int | str] | list[dict[str, int | str | None]], many: bool) -> dict[str, Any]: ...

serializer_mapping: dict[
    type[Bucket | MultipartObject | ObjectVersion | Part],
    type[BucketSchema | MultipartObjectSchema | ObjectVersionSchema | PartSchema],
]

def schema_from_context(
    context: dict[str, bool | Model | str | type[Bucket | MultipartObject | ObjectVersion | Part]],
    serializer_mapping: dict[str | type[Bucket | MultipartObject | ObjectVersion | Part], type[BaseSchema]],
) -> tuple[type[BaseSchema], bool]: ...
def _format_args() -> dict[str, Any]: ...
def wait_for_taskresult(
    task_result: ResultBase, content: str, interval: float, max_rounds: int
) -> Generator[str | bytes, None, None]: ...
def json_serializer(
    data: dict[str, str] | Model | list[MultipartObject | ObjectVersion | Part] | str | None = None,
    code: int = 200,
    headers: Mapping[str, str] | Iterable[tuple[str, str]] | Headers | None = None,
    context: dict[str, bool | Model | str | type[Bucket | MultipartObject | ObjectVersion | Part]] | None = None,
    etag: str | None = None,
    task_result: ResultBase | None = None,
    serializer_mapping: dict[str | type[Bucket | MultipartObject | ObjectVersion | Part], type[BaseSchema]] = ...,
    view_name: str | None = None,
) -> Response: ...
