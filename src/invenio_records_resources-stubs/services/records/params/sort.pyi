# Written by rpte-stubs. Put changes into stubs.toml, not here. 5ac37311e789f656
from typing import Any

from flask_principal import Identity
from invenio_i18n import gettext as _
from invenio_search.api import RecordsSearchV2

from .base import ParamInterpreter as ParamInterpreter

type _JSON = dict[str, Any]

class SortParam(ParamInterpreter):
    def _default_sort(self, params: _JSON, options: dict[str, dict[str, Any]]) -> str: ...
    def _handle_empty_query(self, params: _JSON, options: dict[str, dict[str, Any]]) -> str: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
    def _compute_sort_fields(self, params: _JSON) -> list[str]: ...
