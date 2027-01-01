# Written by rpte-stubs. Put changes into stubs.toml, not here. e5a062b8903e4f38
from typing import Any

from invenio_i18n import gettext as _

class OAIPMHError(Exception):
    description: str

    def __init__(self, description: str, *args: Any) -> None: ...

class OAIPMHSetDoesNotExistError(OAIPMHError):
    def __init__(self, query_arguments: dict[str, int]) -> None: ...

class OAIPMHSetIDDoesNotExistError(OAIPMHError):
    def __init__(self, id: int) -> None: ...

class OAIPMHSetSpecAlreadyExistsError(OAIPMHError):
    def __init__(self, spec: str) -> None: ...

class OAIPMHSetNotEditable(OAIPMHError):
    def __init__(self, id: int) -> None: ...
