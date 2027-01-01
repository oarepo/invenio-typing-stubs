# Written by rpte-stubs. Put changes into stubs.toml, not here. dd43c84fba77e80a
from collections.abc import Callable
from typing import Any

from flask.wrappers import Response
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record

from ..schemas import RecordSchemaJSONV1 as RecordSchemaJSONV1
from .json import JSONSerializer as JSONSerializer
from .response import record_responsify as record_responsify, search_responsify as search_responsify

json_v1: JSONSerializer
json_v1_response: Callable[
    [PersistentIdentifier, Record, int, dict[str, str] | None, Callable[..., dict[str, str]] | None], Response
]
json_v1_search: Callable[
    [
        Callable[..., PersistentIdentifier],
        dict[str, Any],
        int,
        dict[str, str] | None,
        dict[str, str] | None,
        Callable[..., dict[str, str]] | None,
    ],
    Response,
]
