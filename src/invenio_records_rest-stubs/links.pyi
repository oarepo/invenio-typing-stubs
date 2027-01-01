# Written by rpte-stubs. Put changes into stubs.toml, not here. 817d2e1a25e3774a
from collections.abc import Callable
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record

def default_links_factory(pid: PersistentIdentifier, record: Record | None = None, **kwargs: Any) -> dict[str, str]: ...
def default_links_factory_with_additional(
    additional_links: dict[str, str],
) -> Callable[[PersistentIdentifier, Any], dict[str, str]]: ...
