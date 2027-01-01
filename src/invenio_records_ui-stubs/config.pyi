# Written by rpte-stubs. Put changes into stubs.toml, not here. b909933fed3aa6cd
from collections.abc import Callable
from typing import Literal

from _typeshed import Incomplete
from invenio_records.api import Record

RECORDS_UI_TOMBSTONE_TEMPLATE: str
RECORDS_UI_DEFAULT_PERMISSION_FACTORY: str | Callable[[Record], Incomplete] | None
RECORDS_UI_LOGIN_ENDPOINT: str
RECORDS_UI_ENDPOINTS: dict[str, dict[str, str]]
RECORDS_UI_EXPORT_FORMATS: dict[str, dict[str, Literal[False] | dict[str, int | str | Incomplete]]]
