# Written by rpte-stubs. Put changes into stubs.toml, not here. 16585377c48d58fd
from collections.abc import Callable
from typing import Any

from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError

def groups_enabled(group_subject_type: str, **kwargs: Any) -> Callable[[Callable[..., Any]], Callable[..., Any]]: ...
