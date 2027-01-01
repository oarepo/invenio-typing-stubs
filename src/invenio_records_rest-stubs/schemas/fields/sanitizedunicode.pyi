# Written by rpte-stubs. Put changes into stubs.toml, not here. 69ed8453a72bbd50
from typing import Any

from .trimmedstring import TrimmedString as TrimmedString

class SanitizedUnicode(TrimmedString):
    UNWANTED_CHARACTERS: set[str]

    def is_valid_xml_char(self, char: str) -> bool: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...
