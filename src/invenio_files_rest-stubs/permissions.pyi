# Written by rpte-stubs. Put changes into stubs.toml, not here. be2ca9bcdf84083e
from functools import partial

from invenio_access import Permission
from invenio_access.permissions import _Need

from .models import Bucket, MultipartObject, ObjectVersion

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

def permission_factory(obj: Bucket | MultipartObject | ObjectVersion | None, action: str) -> Permission: ...
