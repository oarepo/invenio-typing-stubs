# Written by rpte-stubs. Put changes into stubs.toml, not here. 112c499cc8fcd72f
from typing import Any

from invenio_records_rest.schemas.fields.generated import GenFunction
from marshmallow.utils import _Missing

def pid_from_context(*args: Any, **kwargs: Any) -> _Missing | str: ...

class PersistentIdentifier(GenFunction):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
