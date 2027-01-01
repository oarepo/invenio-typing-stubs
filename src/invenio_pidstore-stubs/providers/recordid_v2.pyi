# Written by rpte-stubs. Put changes into stubs.toml, not here. 7955d8527c3ae408
from typing import Any, Self
from uuid import UUID

from ..models import PIDStatus
from .base import BaseProvider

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
        object_uuid: UUID | None = None,
        options: dict[str, bool | int] | None = None,
        **kwargs: Any,
    ) -> Self: ...
