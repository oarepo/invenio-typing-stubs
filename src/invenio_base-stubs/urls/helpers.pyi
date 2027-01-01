# Written by rpte-stubs. Put changes into stubs.toml, not here. 92b0575d6cc5a9d9
from uuid import UUID

from _typeshed import Incomplete

def invenio_url_for(
    endpoint: str,
    *,
    _method: str | None = None,
    _anchor: str | None = None,
    **values: bool | dict[Incomplete, Incomplete] | int | list[str] | str | UUID,
) -> str: ...
