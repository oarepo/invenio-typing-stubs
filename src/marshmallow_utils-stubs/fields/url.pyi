# Written by rpte-stubs. Put changes into stubs.toml, not here. 943756e806a24ace
from typing import Any, Pattern

from _typeshed import Incomplete
from marshmallow.fields import String
from marshmallow.types import StrSequenceOrSet
from marshmallow.validate import Validator

class URLValidator(Validator):
    class RegexMemoizer:
        _memoized: dict[Incomplete, Incomplete]

        def __init__(self) -> None: ...
        def _regex_generator(self, relative: bool, absolute: bool, require_tld: bool) -> Pattern: ...
        def __call__(self, relative: bool, absolute: bool, require_tld: bool) -> Pattern: ...

    _regex: URLValidator.RegexMemoizer
    default_message: str
    default_schemes: set[str]
    relative: bool
    absolute: bool
    error: str
    schemes: set[str]
    require_tld: bool

    def __init__(
        self,
        *,
        relative: bool = False,
        absolute: bool = True,
        schemes: StrSequenceOrSet | None = None,
        require_tld: bool = True,
        error: str | None = None,
    ) -> None: ...
    def _repr_args(self) -> str: ...
    def _format_error(self, value: Any) -> str: ...
    def __call__(self, value: str) -> str: ...

class URL(String):
    default_error_messages: dict[str, str]
    relative: bool
    absolute: bool
    require_tld: bool

    def __init__(
        self,
        *,
        relative: bool = False,
        absolute: bool = True,
        schemes: StrSequenceOrSet | None = None,
        require_tld: bool = True,
        **kwargs: Any,
    ) -> None: ...
