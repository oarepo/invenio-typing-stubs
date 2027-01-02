# Written by rpte-stubs. Put changes into stubs.toml, not here. 2d85280e75ae9e14
from collections.abc import Iterable
from typing import Any

from edtf.parser.parser_classes import Date as _Date, DateAndTime as _DateAndTime, EDTFObject, Interval as _Interval
from marshmallow import fields
from marshmallow.validate import Validator

class EDTFValidator(Validator):
    default_message: str
    _types: list[type[_Date | _DateAndTime | _Interval]]
    _chronological_interval: bool
    _error: str

    def __init__(
        self,
        types: Iterable[type[EDTFObject | Any]] = ...,
        chronological_interval: bool = True,
        error: str | None = None,
    ) -> None: ...
    def _format_error(self, value: Any, e: EDTFObject | None) -> str: ...
    def __call__(self, value: str) -> str: ...

class EDTFDateString(fields.Str):
    def __init__(self, **kwargs: Any) -> None: ...

class EDTFDateTimeString(fields.Str):
    def __init__(self, **kwargs: Any) -> None: ...

class EDTFLevel2DateString(fields.Str):
    def __init__(self, **kwargs: Any) -> None: ...
