# Written by rpte-stubs. Put changes into stubs.toml, not here. 8fc701451d48de9a
from collections.abc import Collection
from typing import Any

from invenio_administration.permissions import administration_access_action as administration_access_action
from invenio_records_permissions.generators import Generator as Generator

type _Needs = Collection[Any]

class Administration(Generator):
    def __init__(self) -> None: ...
    def needs(self, **kwargs: Any) -> _Needs: ...
