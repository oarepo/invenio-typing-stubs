# Written by rpte-stubs. Put changes into stubs.toml, not here. bbf985830c8e56b0
from typing import Any

from flask_principal import Identity
from invenio_i18n import gettext as _
from invenio_search.api import RecordsSearchV2

from ....pagination import Pagination as Pagination
from ...errors import QuerystringValidationError as QuerystringValidationError
from .base import ParamInterpreter as ParamInterpreter

type _JSON = dict[str, Any]

class PaginationParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
