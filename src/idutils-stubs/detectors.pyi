# Written by rpte-stubs. Put changes into stubs.toml, not here. 8172f99a951468dd
from collections.abc import Callable

from _typeshed import Incomplete

from . import validators as validators
from .proxies import custom_schemes_registry as custom_schemes_registry
from .schemes import IDUTILS_PID_SCHEMES as _IDUTILS_PID_SCHEMES, IDUTILS_SCHEME_FILTER as _IDUTILS_SCHEME_FILTER

IDUTILS_PID_SCHEMES: list[tuple[str, Callable[..., Incomplete]]]
IDUTILS_SCHEME_FILTER: list[tuple[str, list[str]]]

def detect_identifier_schemes(val: str) -> list[str]: ...
