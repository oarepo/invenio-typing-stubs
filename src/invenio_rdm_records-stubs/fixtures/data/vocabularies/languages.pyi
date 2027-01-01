# Written by rpte-stubs. Put changes into stubs.toml, not here. 375a955e77248a2f
from collections.abc import Iterator

scope_map: dict[str, str]
type_map: dict[str, str]

def iter_languages() -> Iterator[dict[str, str | dict[str, str] | list[str]]]: ...
def create_yaml_languages() -> None: ...
