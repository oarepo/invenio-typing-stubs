# Written by rpte-stubs. Put changes into stubs.toml, not here. 8a1833e8a14b1379
from abc import ABC, abstractproperty
from collections.abc import Callable
from typing import Any

from invenio_records_resources.records.api import Record
from marshmallow.fields import Field
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode

class BaseCF(ABC):
    name: str
    _field_args: dict[str, Any]

    def __init__(self, name: str, field_args: dict[str, Any] | None = None) -> None: ...
    @property
    @abstractproperty
    def mapping(self) -> dict[str, Any]: ...
    @property
    @abstractproperty
    def field(self) -> Field: ...
    @property
    def ui_field(self) -> SanitizedUnicode: ...
    def dump(self, record: dict[str, Any] | Record, cf_key: str = "custom_fields") -> None: ...
    def load(self, record: dict[str, Any] | Record, cf_key: str = "custom_fields") -> None: ...

class BaseListCF(BaseCF):
    _multiple: bool
    _field_cls: type[SanitizedUnicode]

    def __init__(self, name: str, field_cls: type[SanitizedUnicode], multiple: bool = False, **kwargs: Any) -> None: ...
    @property
    def field(self) -> Field: ...

def ensure_no_field_cls(func: Callable[..., None]) -> Callable[..., None]: ...
