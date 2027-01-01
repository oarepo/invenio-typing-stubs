# Written by rpte-stubs. Put changes into stubs.toml, not here. 72cb6bee0f90f7df
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from marshmallow import Schema, pre_load
from marshmallow.fields import Constant, Method
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

from ....services.schemas.fields import SanitizedHTML as SanitizedHTML

def _list_value(lst: list[dict[str, Any] | str] | None) -> dict[str, Any] | str | None: ...

class ROCrateSchema(Schema):
    class Meta:
        unknown: str

    error_messages: dict[str, LazyString]
    LIST_VALUE_FIELDS: list[str]

    @pre_load
    def list_to_value(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

    resource_type: Constant
    title: _SanitizedUnicode
    description: SanitizedHTML
    publication_date: Method

    def load_publication_date(self, value: str) -> str: ...

    creators: Method

    def load_creators(self, value: list[dict[str, Any]]) -> list[dict[str, Any]]: ...

    rights: Method

    def load_rights(self, value: dict[str, Any]) -> list[dict[str, dict[str, str]]]: ...

    subjects: Method

    def load_subjects(self, value: list[str]) -> list[dict[str, str]]: ...
