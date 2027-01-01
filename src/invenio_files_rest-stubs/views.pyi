# Written by rpte-stubs. Put changes into stubs.toml, not here. 2b941c3e3b2eefb6
from collections.abc import Callable
from functools import partial
from tempfile import SpooledTemporaryFile
from typing import Any, NoReturn
from uuid import UUID

from flask.blueprints import Blueprint as _Blueprint
from flask.typing import RouteCallable
from flask.wrappers import Response
from flask_principal import Denial
from invenio_access.permissions import Permission
from invenio_db import db as db
from invenio_rest import ContentNegotiatedMethodView as ContentNegotiatedMethodView
from invenio_rest.errors import FieldError as FieldError
from marshmallow.exceptions import ValidationError as _ValidationError
from marshmallow.fields import UUID as _UUID, Integer, Raw
from marshmallow.utils import _Missing
from webargs.flaskparser import FlaskParser as FlaskParserBase
from werkzeug.datastructures.file_storage import FileStorage
from werkzeug.wsgi import LimitedStream

from .errors import (
    DuplicateTagError as DuplicateTagError,
    ExhaustedStreamError as ExhaustedStreamError,
    FileSizeError as FileSizeError,
    InvalidTagError as InvalidTagError,
    MissingQueryParameter as MissingQueryParameter,
    MultipartInvalidChunkSize as MultipartInvalidChunkSize,
    RESTUnprocessableEntity as RESTUnprocessableEntity,
)
from .models import (
    Bucket as Bucket,
    MultipartObject as MultipartObject,
    ObjectVersion as ObjectVersion,
    ObjectVersionTag as ObjectVersionTag,
    Part as Part,
)
from .proxies import current_files_rest as current_files_rest, current_permission_factory as current_permission_factory
from .serializer import json_serializer as json_serializer
from .signals import file_deleted as file_deleted, file_downloaded as file_downloaded, file_uploaded as file_uploaded
from .tasks import merge_multipartobject as merge_multipartobject, remove_file_data as remove_file_data

class FlaskParser(FlaskParserBase):
    def handle_error(self, error: _ValidationError, *args: Any, **kwargs: Any) -> None: ...

webargs_parser: FlaskParser

@webargs_parser.use_kwargs({}, location="query")
def just_to_test_webargs_version() -> None: ...

use_kwargs_from_query: partial[Callable[[Callable[..., Any]], Callable[..., Any]]]
use_kwargs_from_headers: partial[Callable[[Callable[..., Any]], Callable[..., Any]]]
use_kwargs_from_form: partial[Callable[[Callable[..., Any]], Callable[..., Any]]]
use_kwargs_from_files: partial[Callable[[Callable[..., Any]], Callable[..., Any]]]
use_kwargs_from_json: partial[Callable[[Callable[..., Any]], Callable[..., Any]]]
blueprint: _Blueprint

def as_uuid(value: str) -> UUID: ...
def minsize_validator(value: int) -> None: ...
def invalid_subresource_validator(value: str) -> NoReturn: ...
def validate_tag(key: str, value: str) -> bool: ...
def parse_header_tags() -> dict[str, str] | None: ...
def default_partfactory(
    part_number: int | None = None,
    content_length: int | None = None,
    content_type: str | None = None,
    content_md5: str | None = None,
) -> tuple[int, int, LimitedStream, None, None, None]: ...
def stream_uploadfactory(
    content_md5: str | None = None, content_length: int | None = None, content_type: str | None = None
) -> tuple[LimitedStream, int, None, dict[str, str] | None]: ...
def ngfileupload_partfactory(
    part_number: int | None = None, content_length: int | None = None, uploaded_file: FileStorage | None = None
) -> tuple[int, int, SpooledTemporaryFile, str, None, None]: ...
def ngfileupload_uploadfactory(
    content_length: int | None = None, content_type: str | None = None, uploaded_file: FileStorage | None = None
) -> tuple[SpooledTemporaryFile, int, None, None]: ...
def pass_bucket(f: Callable[..., Response | None]) -> Callable[..., Response | None]: ...
def pass_multipart(with_completed: bool = False) -> Callable[[Callable[..., Response]], Callable[..., Response]]: ...
def ensure_input_stream_is_not_exhausted(f: Callable[..., Response]) -> Callable[..., Response]: ...
def check_permission(permission: None | Denial | Permission, hidden: bool = True) -> None: ...
def need_permissions(
    object_getter: Callable[..., Bucket | MultipartObject | ObjectVersion | None], action: str, hidden: bool = True
) -> Callable[[Callable[..., Response | None]], Callable[..., Response | None]]: ...

need_location_permission: partial[Callable[[Callable[..., Response | None]], Callable[..., Response | None]]]
need_bucket_permission: partial[Callable[[Callable[..., Response | None]], Callable[..., Response | None]]]

class LocationResource(ContentNegotiatedMethodView):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def post(self) -> Response: ...

class BucketResource(ContentNegotiatedMethodView):
    get_args: dict[str, Raw]

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def multipart_listuploads(self, bucket: Bucket) -> Response: ...
    def listobjects(self, bucket: Bucket, versions: _Missing | str) -> Response: ...
    def get(
        self, bucket: Bucket | None = None, versions: _Missing | str = ..., uploads: _Missing | str = ...
    ) -> Response: ...
    def head(self, bucket: Bucket | None = None, **kwargs: Any) -> None: ...

class ObjectResource(ContentNegotiatedMethodView):
    delete_args: dict[str, Raw | _UUID]
    get_args: dict[str, Raw | _UUID]
    post_args: dict[str, Raw | _UUID]
    put_args: dict[str, _UUID]
    multipart_init_args: dict[str, Integer]
    multipart_init_json_args: dict[str, Integer]

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def check_object_permission(obj: ObjectVersion) -> None: ...
    @classmethod
    def get_object(cls, bucket: Bucket, key: str, version_id: UUID | None) -> ObjectVersion: ...
    def create_object(self, bucket: Bucket, key: str) -> Response: ...
    def delete_object(self, bucket: Bucket, obj: ObjectVersion, version_id: UUID | None) -> Response: ...
    @staticmethod
    def send_object(
        bucket: Bucket,
        obj: ObjectVersion,
        expected_chksum: str | None = None,
        logger_data: dict[str, str | UUID] | None = None,
        restricted: bool = True,
        as_attachment: bool = False,
    ) -> Response: ...
    def multipart_listparts(self, multipart: MultipartObject) -> Response: ...
    def multipart_init(
        self,
        bucket: Bucket,
        key: str,
        query_size: int | None = None,
        query_part_size: int | None = None,
        json_size: int | None = None,
        json_part_size: int | None = None,
    ) -> Response: ...
    def multipart_uploadpart(self, multipart: MultipartObject) -> Response: ...
    def multipart_complete(self, multipart: MultipartObject) -> Response: ...
    def multipart_delete(self, multipart: MultipartObject) -> Response: ...
    def get(
        self,
        bucket: Bucket | None = None,
        key: str | None = None,
        version_id: UUID | None = None,
        upload_id: UUID | None = None,
        uploads: str | None = None,
        download: str | None = None,
    ) -> Response: ...
    def post(
        self,
        bucket: Bucket | None = None,
        key: str | None = None,
        uploads: _Missing | str = ...,
        upload_id: UUID | None = None,
    ) -> Response: ...
    def put(self, bucket: Bucket | None = None, key: str | None = None, upload_id: UUID | None = None) -> Response: ...
    def delete(
        self,
        bucket: Bucket | None = None,
        key: str | None = None,
        version_id: UUID | None = None,
        upload_id: UUID | None = None,
        uploads: str | None = None,
    ) -> Response: ...

location_view: RouteCallable
bucket_view: RouteCallable
object_view: RouteCallable
