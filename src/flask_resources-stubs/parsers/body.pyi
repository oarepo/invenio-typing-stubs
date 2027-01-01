# Written by rpte-stubs. Put changes into stubs.toml, not here. 128bbe27b068b8b7
from typing import Any

from flask_resources.deserializers.base import DeserializerMixin
from flask_resources.deserializers.json import JSONDeserializer

class RequestBodyParser:
    deserializer: JSONDeserializer

    def __init__(self, deserializer: DeserializerMixin) -> None: ...
    def parse(self) -> dict[str, Any] | list[dict[str, Any]] | None: ...
