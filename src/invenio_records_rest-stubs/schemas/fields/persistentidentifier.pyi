# Written by rpte-stubs. Put changes into stubs.toml, not here. cc6e9491d03d48a9
from typing import Any

from invenio_records_rest.schemas.fields.generated import GenFunction as GenFunction
from marshmallow.utils import _Missing

def pid_from_context(*args: Any, **kwargs: Any) -> _Missing | str: ...

class PersistentIdentifier(GenFunction):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
