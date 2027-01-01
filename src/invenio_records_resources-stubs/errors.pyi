# Written by rpte-stubs. Put changes into stubs.toml, not here. 03f7f04145f81e95
from collections.abc import Generator
from typing import Any

from marshmallow.exceptions import ValidationError

def _iter_errors_dict(
    message_node: dict[int | str, Any] | list[str], fieldpath: str = ""
) -> Generator[dict[str, Any], None, None]: ...
def validation_error_to_list_errors(exception: ValidationError) -> list[dict[str, Any]]: ...
