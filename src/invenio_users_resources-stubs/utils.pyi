# Written by rpte-stubs. Put changes into stubs.toml, not here. 61ec81affe8cb62c
from werkzeug.routing import BaseConverter
from werkzeug.routing.map import Map

class UserIDConverter(BaseConverter):
    special_value: str

    def __init__(self, map: Map, special_value: str | None = None) -> None: ...
    def to_python(self, value: str) -> str: ...
    def to_url(self, value: int | str) -> str: ...
