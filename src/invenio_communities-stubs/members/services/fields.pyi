# Written by rpte-stubs. Put changes into stubs.toml, not here. 7d0c4de9f94ed304
from typing import Any

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from marshmallow import fields

from ...proxies import current_roles as current_roles
from ...roles import Role as Role

class RoleField(fields.Str):
    default_error_messages: dict[str, LazyString]
    roles: Incomplete

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Role: ...
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> str | None: ...
