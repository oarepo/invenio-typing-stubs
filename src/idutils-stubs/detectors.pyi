# Written by rpte-stubs. Put changes into stubs.toml, not here. 51c39cca07202236
from collections.abc import Callable

from _typeshed import Incomplete

IDUTILS_PID_SCHEMES: list[tuple[str, Callable[..., Incomplete]]]
IDUTILS_SCHEME_FILTER: list[tuple[str, list[str]]]

def detect_identifier_schemes(val: str) -> list[str]: ...
