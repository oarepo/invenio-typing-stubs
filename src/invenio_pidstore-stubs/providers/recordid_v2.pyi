# Written by rpte-stubs. Put changes into stubs.toml, not here. 5cf5cc5033adabfd
from typing import Any, Self
from uuid import UUID

from ..models import PIDStatus as PIDStatus
from .base import BaseProvider as BaseProvider

class RecordIdProviderV2(BaseProvider):
    pid_type: str
    pid_provider: str | None
    default_status_with_obj: PIDStatus
    default_status: PIDStatus

    @classmethod
    def generate_id(cls, options: dict[str, bool | int] | None = None) -> str: ...
    @classmethod
    def create(
        cls,
        object_type: str | None = None,
        object_uuid: str | UUID | None = None,
        options: dict[str, bool | int] | None = None,
        **kwargs: Any,
    ) -> Self: ...
