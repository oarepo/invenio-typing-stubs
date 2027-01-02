# Written by rpte-stubs. Put changes into stubs.toml, not here. 071721d03089a8db
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import BaseCF as BaseCF
from marshmallow.fields import Nested
from marshmallow_utils.fields import EDTFLevel2DateString as EDTFLevel2DateString, StrippedHTML as StrippedHTML

class ThesisCF(BaseCF):
    @property
    def field(self) -> Nested: ...
    @property
    def mapping(self) -> dict[str, dict[str, dict[str, str]] | str]: ...

THESIS_NAMESPACE: dict[str, None]
THESIS_CUSTOM_FIELDS: list[ThesisCF]
THESIS_CUSTOM_FIELDS_UI: dict[
    str, LazyString | list[dict[str, str | dict[str, LazyString | str | dict[str, LazyString | str]]]]
]
