# Written by rpte-stubs. Put changes into stubs.toml, not here. f8da7d1881b00f64
from typing import Any

from idutils import is_isbn as is_isbn
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import BaseCF as BaseCF
from marshmallow.fields import Nested
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

class ImprintCF(BaseCF):
    @property
    def field(self) -> Nested: ...
    @property
    def mapping(self) -> dict[str, dict[str, dict[str, dict[str, dict[str, str]] | str]] | str]: ...

IMPRINT_NAMESPACE: dict[str, None]
IMPRINT_CUSTOM_FIELDS: list[ImprintCF]
IMPRINT_CUSTOM_FIELDS_UI: dict[str, Any]
