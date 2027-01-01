# Written by rpte-stubs. Put changes into stubs.toml, not here. 92fd7c3ed34cd8ee
from functools import partial
from typing import Any, Self

from flask_principal import Identity
from invenio_records_resources.services.records.params import ParamInterpreter as ParamInterpreter
from invenio_search.api import RecordsSearchV2
from invenio_search.engine import dsl as dsl
from invenio_users_resources.services.users.config import AdminUserSearchOptions

type _JSON = dict[str, Any]

class ModerationFilterParam(ParamInterpreter):
    param_name: str
    field_name: str

    def __init__(self, param_name: str, field_name: str, config: type[AdminUserSearchOptions]) -> None: ...
    @classmethod
    def factory(cls, param: str | None = None, field: str | None = None) -> partial[Self]: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
