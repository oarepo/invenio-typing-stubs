# Written by rpte-stubs. Put changes into stubs.toml, not here. 8971e5ba2f48ee9c
from typing import Any

from invenio_records_resources.services.custom_fields import BaseCF
from marshmallow.fields import Nested

class MeetingCF(BaseCF):
    @property
    def field(self) -> Nested: ...
    @property
    def mapping(self) -> dict[str, dict[str, dict[str, dict[str, dict[str, str]] | str]] | str]: ...

MEETING_NAMESPACE: dict[str, str]
MEETING_CUSTOM_FIELDS: list[MeetingCF]
MEETING_CUSTOM_FIELDS_UI: dict[str, Any]
