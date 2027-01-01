# Written by rpte-stubs. Put changes into stubs.toml, not here. ac10d3323ff83461
from typing import Any

from flask_resources.deserializers.json import JSONDeserializer

class RequestBodyParser:
    deserializer: JSONDeserializer

    def __init__(self, deserializer: JSONDeserializer) -> None: ...
    def parse(self) -> dict[str, Any] | list[dict[str, Any]] | None: ...
