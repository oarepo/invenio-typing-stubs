# Written by rpte-stubs. Put changes into stubs.toml, not here. 7e65a3d95b4b09da
from collections.abc import Collection
from typing import Any

from invenio_records_permissions.generators import Generator

type _Needs = Collection[tuple[Any, ...]]

class Administration(Generator):
    def __init__(self) -> None: ...
    def needs(self, **kwargs: Any) -> _Needs: ...
