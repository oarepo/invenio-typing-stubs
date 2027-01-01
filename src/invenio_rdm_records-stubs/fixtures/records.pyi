# Written by rpte-stubs. Put changes into stubs.toml, not here. ba29a75649ae1aa0
from typing import Any

from .fixture import FixtureMixin

class RecordsFixture(FixtureMixin):
    def create(self, entry: dict[str, dict[str, Any]]) -> None: ...
