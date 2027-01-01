# Written by rpte-stubs. Put changes into stubs.toml, not here. e2125bb8ec63cd4a
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import BaseCF as BaseCF
from marshmallow.fields import Nested

from ...services.schemas.metadata import (
    _valid_url as _valid_url,
    record_related_identifiers_schemes as record_related_identifiers_schemes,
)

class MeetingCF(BaseCF):
    @property
    def field(self) -> Nested: ...
    @property
    def mapping(self) -> dict[str, dict[str, dict[str, dict[str, dict[str, str]] | str]] | str]: ...

MEETING_NAMESPACE: dict[str, str]
MEETING_CUSTOM_FIELDS: list[MeetingCF]
MEETING_CUSTOM_FIELDS_UI: dict[str, Any]
