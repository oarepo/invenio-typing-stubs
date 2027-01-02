# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ae1c6e497dafa65
from typing import Any

from marshmallow import fields

from ..html import sanitize_unicode as sanitize_unicode

class SanitizedUnicode(fields.String):
    UNWANTED_CHARACTERS: set[str]

    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Any: ...
