# Written by rpte-stubs. Put changes into stubs.toml, not here. e07c25868c7d1ad5
from collections.abc import Callable

from invenio_access.permissions import Permission
from invenio_files_rest.ext import _FilesRESTState
from invenio_files_rest.models import Bucket, MultipartObject, ObjectVersion

current_files_rest: _FilesRESTState
current_permission_factory: Callable[[Bucket | MultipartObject | ObjectVersion | None, str], Permission]
