# Written by rpte-stubs. Put changes into stubs.toml, not here. f47c6926db8b5657
from typing import Any

from idutils import is_issn as is_issn
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import BaseCF as BaseCF
from marshmallow.fields import Nested
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

class JournalCF(BaseCF):
    @property
    def field(self) -> Nested: ...
    @property
    def mapping(self) -> dict[str, dict[str, dict[str, dict[str, dict[str, str]] | str]] | str]: ...

JOURNAL_NAMESPACE: dict[str, None]
JOURNAL_CUSTOM_FIELDS: list[JournalCF]
JOURNAL_CUSTOM_FIELDS_UI: dict[str, Any]
