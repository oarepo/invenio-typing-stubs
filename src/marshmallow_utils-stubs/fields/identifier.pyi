# Written by rpte-stubs. Put changes into stubs.toml, not here. 21b543c385aade8b
from marshmallow.fields import List

class IdentifierSet(List):
    default_error_messages: dict[str, str]

    def _validate(self, value: list[dict[str, str]]) -> None: ...

class IdentifierValueSet(List):
    default_error_messages: dict[str, str]

    def _validate(self, value: list[dict[str, str]]) -> None: ...
