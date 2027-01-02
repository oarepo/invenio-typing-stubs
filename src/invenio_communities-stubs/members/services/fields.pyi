# Written by rpte-stubs. Put changes into stubs.toml, not here. 8a4081245b750189
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_communities.roles import RoleRegistry
from invenio_i18n import lazy_gettext as _
from marshmallow import fields

from ...proxies import current_roles as current_roles
from ...roles import Role as Role

class RoleField(fields.Str):
    default_error_messages: dict[str, LazyString]
    roles: RoleRegistry

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Role: ...
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> str | None: ...
