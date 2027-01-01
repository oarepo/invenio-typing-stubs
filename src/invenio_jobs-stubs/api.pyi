# Written by rpte-stubs. Put changes into stubs.toml, not here. 5f2af3d4cef61a6b
from typing import Any, Self

class AttrDict(dict):
    __dict__: Self

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
