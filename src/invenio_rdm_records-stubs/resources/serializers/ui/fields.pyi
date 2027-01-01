# Written by rpte-stubs. Put changes into stubs.toml, not here. 896db1c93a6edc26
from typing import Any

from invenio_i18n import get_locale as get_locale, gettext as _
from marshmallow import fields

from ....records.systemfields.access.field.record import AccessStatusEnum as AccessStatusEnum

class UIAccessStatus(object):
    access_status: AccessStatusEnum

    def __init__(self, access_status: str) -> None: ...
    @property
    def id(self) -> str: ...
    @property
    def title(self) -> str: ...
    @property
    def icon(self) -> str: ...

class UIObjectAccessStatus(UIAccessStatus):
    record_access_dict: dict[str, Any]
    has_files: bool

    def __init__(self, record_access_dict: dict[str, Any], has_files: bool) -> None: ...
    @property
    def description(self) -> str: ...
    @property
    def embargo_date(self) -> str | None: ...
    @property
    def message_class(self) -> str: ...

class AccessStatusField(fields.Raw):
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> dict[str, str | None]: ...
