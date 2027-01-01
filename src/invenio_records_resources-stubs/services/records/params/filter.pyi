# Written by rpte-stubs. Put changes into stubs.toml, not here. 54ffdd114a26d7e0
from functools import partial
from typing import Any, Self

from flask_principal import Identity
from invenio_records_resources.services.records.config import SearchOptions
from invenio_records_resources.services.records.params import ParamInterpreter as ParamInterpreter
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class FilterParam(ParamInterpreter):
    param_name: str
    field_name: str

    def __init__(self, param_name: str, field_name: str, config: type[SearchOptions]) -> None: ...
    @classmethod
    def factory(cls, param: str | None = None, field: str | None = None) -> partial[Self]: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
