# Written by rpte-stubs. Put changes into stubs.toml, not here. 64808e92e0aeb287
from collections.abc import Generator

scope_map: dict[str, str]
type_map: dict[str, str]

def iter_languages() -> Generator[dict[str, str | dict[str, str] | list[str]], None, None]: ...
def create_yaml_languages() -> None: ...
