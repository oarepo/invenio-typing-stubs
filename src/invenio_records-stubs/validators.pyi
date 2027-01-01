# Written by rpte-stubs. Put changes into stubs.toml, not here. 5c3fa832c9064e0e
from collections.abc import Callable
from typing import Any

from jsonschema import TypeChecker
from jsonschema.protocols import Validator

PartialDraft4Validator: type[Validator]

def _generate_legacy_type_checks(
    types: dict[str, tuple[type[list], type[tuple]]],
) -> dict[str, Callable[[TypeChecker, Any], bool]]: ...
def _create_validator(
    schema: dict[str, str],
    base_validator_cls: type[Validator] | None = None,
    custom_checks: dict[str, tuple[type[list], type[tuple]]] | None = None,
) -> type[Validator]: ...
