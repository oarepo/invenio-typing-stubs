# Written by rpte-stubs. Put changes into stubs.toml, not here. 4a5b92aee9813d9d
from typing import Any

from marshmallow import fields

from ..html import strip_html as strip_html

class StrippedHTML(fields.String):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Any: ...
    def _serialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...
