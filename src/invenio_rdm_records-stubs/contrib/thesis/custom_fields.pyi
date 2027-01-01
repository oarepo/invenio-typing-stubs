# Written by rpte-stubs. Put changes into stubs.toml, not here. 1b539102680831b7
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import BaseCF as BaseCF
from marshmallow.fields import Nested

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
