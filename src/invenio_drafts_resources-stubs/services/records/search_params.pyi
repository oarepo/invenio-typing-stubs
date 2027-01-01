# Written by rpte-stubs. Put changes into stubs.toml, not here. 31d7e60d920284ec
from functools import partial
from typing import Any, Self

from flask_principal import Identity
from invenio_drafts_resources.services.records.config import SearchOptions
from invenio_records_resources.services.records.params.base import ParamInterpreter as ParamInterpreter
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class AllVersionsParam(ParamInterpreter):
    field_name: str

    def __init__(self, field_name: str, config: type[SearchOptions]) -> None: ...
    @classmethod
    def factory(cls, field: str) -> partial[Self]: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
