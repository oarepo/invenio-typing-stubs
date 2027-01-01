# Written by rpte-stubs. Put changes into stubs.toml, not here. 11159c8b5d85653f
from typing import Any

from invenio_pidstore.errors import PIDAlreadyExists as PIDAlreadyExists
from invenio_records_resources.records.api import Record

class ModelPIDProvider:
    @classmethod
    def create(cls, pid_value: str, record: Record, model_field_name: str, **kwargs: Any) -> None: ...
