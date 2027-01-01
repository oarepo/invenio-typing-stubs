# Written by rpte-stubs. Put changes into stubs.toml, not here. b045c845860ea119
from typing import Any

from .fixture import FixtureMixin

class UsersFixture(FixtureMixin):
    def _get_password(self, email: str, entry: dict[str, Any]) -> str: ...
    def create(self, entry: dict[str, Any]) -> None: ...
