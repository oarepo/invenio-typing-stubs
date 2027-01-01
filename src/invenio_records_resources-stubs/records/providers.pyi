# Written by rpte-stubs. Put changes into stubs.toml, not here. 4e3244ba2607c275
from typing import Any

from invenio_records_resources.records.api import Record

class ModelPIDProvider:
    @classmethod
    def create(cls, pid_value: str, record: Record, model_field_name: str, **kwargs: Any) -> None: ...
