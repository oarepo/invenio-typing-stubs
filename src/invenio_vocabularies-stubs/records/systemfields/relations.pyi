# Written by rpte-stubs. Put changes into stubs.toml, not here. 972645a88d58f89f
from typing import Any

from invenio_records.api import Record
from invenio_records.systemfields import RelationsField
from invenio_records_resources.records.systemfields.relations import PIDRelation
from werkzeug.utils import cached_property

class CustomFieldsRelation(RelationsField):
    _fields_var: str

    def __init__(self, fields_var: str) -> None: ...
    @cached_property
    def _fields(self) -> dict[str, PIDRelation]: ...
    def __set__(self, instance: Record, values: dict[str, Any]) -> None: ...
