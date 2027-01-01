# Written by rpte-stubs. Put changes into stubs.toml, not here. 78bc127a34760613
from collections.abc import Mapping
from typing import Any, Never

from invenio_records_permissions.generators import Generator

from ..generators import SameAs
from .base import BasePermissionPolicy

type _Permission = list[Generator] | SameAs

@staticmethod
def _unknwon_generator(class_name: str) -> Never: ...
def obj_or_import_string(value: Any, default: Any | None = None) -> Any: ...

class RecordPermissionPolicy(BasePermissionPolicy):
    NEED_LABEL_TO_ACTION: Mapping[str, str]
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission
    can_read_files: _Permission
    can_update_files: _Permission
    can_read_deleted_files: _Permission
    can_create_or_update_many: _Permission
    original_action: str

    def __init__(self, action: str, **over: Any) -> None: ...

def get_record_permission_policy() -> type[RecordPermissionPolicy]: ...
