# Written by rpte-stubs. Put changes into stubs.toml, not here. 0393042280891cdc
from typing import Any

from invenio_records_rest.schemas.fields.generated import GenFunction as GenFunction
from marshmallow.utils import _Missing
from marshmallow_utils.context import context_schema as context_schema

def pid_from_context(*args: Any, **kwargs: Any) -> _Missing | str: ...

class PersistentIdentifier(GenFunction):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
