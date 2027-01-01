# Written by rpte-stubs. Put changes into stubs.toml, not here. 195e4537b380a760
from functools import partial

from flask_sqlalchemy.model import Model
from invenio_access import Permission as Permission, action_factory as action_factory
from invenio_access.permissions import _Need

from .models import Bucket as Bucket, MultipartObject as MultipartObject, ObjectVersion as ObjectVersion

LocationUpdate: partial[_Need]
BucketRead: partial[_Need]
BucketReadVersions: partial[_Need]
BucketUpdate: partial[_Need]
BucketListMultiparts: partial[_Need]
ObjectRead: partial[_Need]
ObjectReadVersion: partial[_Need]
ObjectDelete: partial[_Need]
ObjectDeleteVersion: partial[_Need]
MultipartRead: partial[_Need]
MultipartDelete: partial[_Need]
location_update_all: _Need
bucket_read_all: _Need
bucket_read_versions_all: _Need
bucket_update_all: _Need
bucket_listmultiparts_all: _Need
object_read_all: _Need
object_read_version_all: _Need
object_delete_all: _Need
object_delete_version_all: _Need
multipart_read_all: _Need
multipart_delete_all: _Need
_action2need_map: dict[str, partial[_Need]]

def permission_factory(obj: Model | None, action: str) -> Permission: ...
