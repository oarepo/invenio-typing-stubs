# Written by rpte-stubs. Put changes into stubs.toml, not here. ac593c76482d3383
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from invenio_files_rest.serializer import json_serializer as json_serializer
from invenio_files_rest.views import BucketResource as BucketResource, ObjectResource as ObjectResource
from invenio_pidstore.models import PersistentIdentifier
from invenio_records_files.api import Record
from invenio_records_rest.views import pass_record as pass_record

from .serializer import serializer_mapping as serializer_mapping

def create_blueprint_from_app(app: Flask) -> _Blueprint: ...
def pass_bucket_id(f: Callable[..., Response | None]) -> Callable[..., Response | None]: ...

class RecordBucketResource(BucketResource):
    def get(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> Response: ...
    def head(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> None: ...

class RecordObjectResource(ObjectResource):
    def get(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> Response: ...
    def put(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> Response: ...
    def delete(self, pid: PersistentIdentifier, record: Record, **kwargs: Any) -> Response: ...
