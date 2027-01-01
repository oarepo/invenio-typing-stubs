# Written by rpte-stubs. Put changes into stubs.toml, not here. 2c99cbabaf522f9e
from typing import Any

from invenio_records_resources.services.custom_fields import BaseCF
from marshmallow.fields import Nested

class JournalCF(BaseCF):
    @property
    def field(self) -> Nested: ...
    @property
    def mapping(self) -> dict[str, dict[str, dict[str, dict[str, dict[str, str]] | str]] | str]: ...

JOURNAL_NAMESPACE: dict[str, None]
JOURNAL_CUSTOM_FIELDS: list[JournalCF]
JOURNAL_CUSTOM_FIELDS_UI: dict[str, Any]
