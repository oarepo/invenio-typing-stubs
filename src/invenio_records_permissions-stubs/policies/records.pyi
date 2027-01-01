# Written by rpte-stubs. Put changes into stubs.toml, not here. daeb644c75da7281
from collections.abc import Mapping
from typing import Any, Never

from invenio_records_permissions.policies.base import _Generators

from ..errors import UnknownGeneratorError as UnknownGeneratorError
from ..generators import (
    AnyUser as AnyUser,
    AnyUserIfPublic as AnyUserIfPublic,
    Disable as Disable,
    RecordOwners as RecordOwners,
    SameAs as SameAs,
    SystemProcess as SystemProcess,
)
from .base import BasePermissionPolicy as BasePermissionPolicy

@staticmethod
def _unknwon_generator(class_name: str) -> Never: ...
def obj_or_import_string(value: Any, default: Any | None = None) -> Any: ...

class RecordPermissionPolicy(BasePermissionPolicy):
    NEED_LABEL_TO_ACTION: Mapping[str, str]
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators
    can_read_files: _Generators
    can_update_files: _Generators
    can_read_deleted_files: _Generators
    can_create_or_update_many: _Generators
    original_action: str

    def __init__(self, action: str, **over: Any) -> None: ...

def get_record_permission_policy() -> type[RecordPermissionPolicy]: ...
