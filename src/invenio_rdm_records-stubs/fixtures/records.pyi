# Written by rpte-stubs. Put changes into stubs.toml, not here. c429fd7d0f234102
from typing import Any

from invenio_access.permissions import system_user_id as system_user_id

from .fixture import FixtureMixin as FixtureMixin

class RecordsFixture(FixtureMixin):
    def create(self, entry: dict[str, dict[str, Any]]) -> None: ...
