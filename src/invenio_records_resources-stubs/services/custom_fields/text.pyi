# Written by rpte-stubs. Put changes into stubs.toml, not here. ffcf2f5f6cf5319b
from typing import Any

from marshmallow.fields import String
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

from .base import BaseListCF as BaseListCF
from .mappings import KeywordMapping as KeywordMapping, TextMapping as TextMapping

class KeywordCF(BaseListCF):
    def __init__(self, name: str, field_cls: type[SanitizedUnicode] = ..., **kwargs: Any) -> None: ...
    @property
    def mapping(self) -> dict[str, str]: ...

class TextCF(KeywordCF):
    _use_as_filter: bool

    def __init__(
        self, name: str, field_cls: type[String] = ..., use_as_filter: bool = False, **kwargs: Any
    ) -> None: ...
    @property
    def mapping(self) -> dict[str, Any]: ...
