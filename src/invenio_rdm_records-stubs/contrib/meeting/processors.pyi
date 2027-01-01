# Written by rpte-stubs. Put changes into stubs.toml, not here. 65da981307c06419
from typing import Any

from flask_resources.serializers import DumperMixin as DumperMixin

class MeetingDublinCoreDumper(DumperMixin):
    def post_dump(
        self, data: dict[str, list[str]], original: Any | None = None, **kwargs: Any
    ) -> dict[str, list[str]]: ...

class MeetingCSLDumper(DumperMixin):
    def post_dump(self, data: dict[str, Any], original: Any | None = None, **kwargs: Any) -> dict[str, Any]: ...
