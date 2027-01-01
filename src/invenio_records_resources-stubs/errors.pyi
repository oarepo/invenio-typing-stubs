# Written by rpte-stubs. Put changes into stubs.toml, not here. 645d5f0452a76278
from collections.abc import Iterator
from typing import Any

from marshmallow.exceptions import ValidationError

def _iter_errors_dict(
    message_node: dict[int | str, Any] | list[str], fieldpath: str = ""
) -> Iterator[dict[str, Any]]: ...
def validation_error_to_list_errors(exception: ValidationError) -> list[dict[str, Any]]: ...
