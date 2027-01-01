# Written by rpte-stubs. Put changes into stubs.toml, not here. 9dda1e4490303306
from typing import Any

from marshmallow_utils.fields.sanitizedhtml import SanitizedHTML
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

from .base import BaseListCF

class KeywordCF(BaseListCF):
    def __init__(self, name: str, field_cls: type[_SanitizedUnicode] = ..., **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...

class TextCF(KeywordCF):
    _use_as_filter: bool

    def __init__(
        self,
        name: str,
        field_cls: type[SanitizedHTML | _SanitizedUnicode] = ...,
        use_as_filter: bool = False,
        **kwargs: Any,
    ) -> None: ...
    @property
    def mapping(self) -> dict[str, Any]: ...
