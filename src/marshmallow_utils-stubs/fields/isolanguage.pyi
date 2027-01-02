# Written by rpte-stubs. Put changes into stubs.toml, not here. 1a4f9348a710f480
from typing import Any

from .sanitizedunicode import SanitizedUnicode as SanitizedUnicode

def _(x: str) -> str: ...
def validate_iso639_3(value: str) -> None: ...

class ISOLangString(SanitizedUnicode):
    def __init__(self, validate: Any = ..., *args: Any, **kwargs: Any) -> None: ...
