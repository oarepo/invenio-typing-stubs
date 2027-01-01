# Written by rpte-stubs. Put changes into stubs.toml, not here. 171e2a46c7e3413e
from typing import Any

from jsonref import JsonRef

def resolve_schema(schema: dict[str, Any]) -> dict[str, Any]: ...
def _merge_dicts(first: dict[str, Any], second: dict[str, Any] | JsonRef) -> dict[str, Any]: ...
