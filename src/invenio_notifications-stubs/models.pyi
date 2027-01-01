# Written by rpte-stubs. Put changes into stubs.toml, not here. b7c43b78351832c0
from dataclasses import dataclass
from typing import Any

type _JSON = dict[str, Any]

@dataclass
class Notification:
    type: str
    context: _JSON

    def dumps(self) -> dict[str, Any]: ...

@dataclass
class Recipient:
    data: dict

    def dumps(self) -> dict[str, dict[str, Any]]: ...
