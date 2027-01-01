# Written by rpte-stubs. Put changes into stubs.toml, not here. c6c170ab1f1189af
from functools import partial
from typing import Any, Self

from flask_principal import Identity
from invenio_records_resources.services.records.params import FilterParam, ParamInterpreter
from invenio_requests.services.requests.config import RequestSearchOptions
from invenio_search.api import RecordsSearchV2
from opensearch_dsl.query import Bool

type _JSON = dict[str, Any]

class ReferenceFilterParam(FilterParam):
    _match_cache: dict[str, bool]

    def __init__(self, param_name: str, field_name: str, config: type[RequestSearchOptions]) -> None: ...
    def _is_valid(self, ref_type: str, ref_id: str) -> bool: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...

class IsOpenParam(ParamInterpreter):
    field_name: str

    def __init__(self, field_name: str, config: type[RequestSearchOptions]) -> None: ...
    @classmethod
    def factory(cls, field: str) -> partial[Self]: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...

class SharedOrMyRequestsParam(ParamInterpreter):
    def _generate_my_requests_query(self, identity: Identity) -> Bool: ...
    def _generate_shared_with_me_query(self, identity: Identity) -> Bool: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
